"""Minimal parser for Paradox (Clausewitz) script files, as used by Stellaris.

A parsed block is a list of entries. Each entry is a tuple (key, op, value):
  - key:   str, or None for a bare list item such as the items in `prerequisites = { a b }`
  - op:    '=', '<', '>', '<=', '>=', '!=', '==' (None for bare items)
  - value: str, or a list (a nested block)

Also provides:
  - load_scripted_variables(root): the @variables from common/scripted_variables
  - expand_inline(text, params): parameter substitution for common/inline_scripts
  - InlineResolver: replaces `inline_script = ...` entries with the parsed script content

Usage: python -I tools/pdx.py <file>   (prints top-level keys, a smoke test)
"""
import os
import re
import sys

OPS = ('<=', '>=', '!=', '==', '=', '<', '>')
COLOR_WORDS = {'rgb', 'hsv', 'hsv360', 'hex'}


def tokenize(text):
    tokens = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in ' \t\r\n﻿':
            i += 1
        elif c == '#':
            while i < n and text[i] != '\n':
                i += 1
        elif c in '{}':
            tokens.append(c)
            i += 1
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == '\\':
                    j += 1
                j += 1
            tokens.append(text[i:j + 1])
            i = j + 1
        elif c in '<>=!':
            two = text[i:i + 2]
            if two in ('<=', '>=', '!=', '=='):
                tokens.append(two)
                i += 2
            else:
                tokens.append(c)
                i += 1
        elif c == '@' and i + 1 < n and text[i + 1] == '[':
            j = text.find(']', i)
            j = n - 1 if j < 0 else j
            tokens.append(text[i:j + 1])
            i = j + 1
        else:
            j = i
            while j < n and text[j] not in ' \t\r\n{}=<>!#"':
                j += 1
            if j == i:  # lone char we do not understand; skip it
                i += 1
                continue
            tokens.append(text[i:j])
            i = j
    return tokens


def unquote(s):
    if isinstance(s, str) and len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return s[1:-1]
    return s


def parse_tokens(tokens):
    pos = 0

    def block():
        nonlocal pos
        out = []
        while pos < len(tokens):
            t = tokens[pos]
            if t == '}':
                pos += 1
                return out
            if t == '{':  # anonymous block inside a list
                pos += 1
                out.append((None, None, block()))
                continue
            nxt = tokens[pos + 1] if pos + 1 < len(tokens) else None
            if nxt in OPS:
                key = unquote(t)
                op = nxt
                pos += 2
                if pos >= len(tokens):
                    break
                v = tokens[pos]
                if v == '{':
                    pos += 1
                    out.append((key, op, block()))
                else:
                    pos += 1
                    if v in COLOR_WORDS and pos < len(tokens) and tokens[pos] == '{':
                        pos += 1
                        out.append((key, op, [('__color__', '=', v)] + block()))
                    else:
                        out.append((key, op, unquote(v)))
            else:
                pos += 1
                out.append((None, None, unquote(t)))
        return out

    return block()


def parse_text(text):
    return parse_tokens(tokenize(text))


def read_text(path):
    with open(path, 'r', encoding='utf-8-sig', errors='replace') as f:
        return f.read()


def parse_file(path):
    return parse_text(read_text(path))


def iter_files(folder, ext='.txt'):
    for dirpath, _dirs, files in os.walk(folder):
        for name in sorted(files):
            if name.endswith(ext):
                yield os.path.join(dirpath, name)


def get(block, key, default=None):
    for k, _op, v in block:
        if k == key:
            return v
    return default


def get_all(block, key):
    return [v for k, _op, v in block if k == key]


def load_scripted_variables(root):
    """@name = value pairs from common/scripted_variables (global script constants)."""
    out = {}
    folder = os.path.join(root, 'common', 'scripted_variables')
    if os.path.isdir(folder):
        for path in iter_files(folder):
            for k, _op, v in parse_file(path):
                if isinstance(k, str) and k.startswith('@') and isinstance(v, str):
                    out[k] = v
    return out


def local_variables(block):
    return {k: v for k, _op, v in block if isinstance(k, str) and k.startswith('@') and isinstance(v, str)}


def resolve_number(value, variables):
    """Turn '100', '@tier2weight1' into a float, or None."""
    seen = 0
    while isinstance(value, str) and value.startswith('@') and value in variables and seen < 10:
        value = variables[value]
        seen += 1
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


_COND = re.compile(r'\[\[(!?)(\w+)\](.*?)\]', re.S)
_PARAM = re.compile(r'\$(\w+)(?:\|([^$]*))?\$')


def expand_inline(text, params):
    """Apply inline-script parameters: [[P] text ], [[!P] text ], $P$ and $P|default$."""
    prev = None
    while prev != text:  # conditional blocks can nest; repeat until stable
        prev = text

        def cond(m):
            neg, name, body = m.group(1), m.group(2), m.group(3)
            present = name in params
            return body if (present != bool(neg)) else ''
        text = _COND.sub(cond, text)

    def param(m):
        name, default = m.group(1), m.group(2)
        if name in params:
            return params[name]
        return default if default is not None else m.group(0)
    return _PARAM.sub(param, text)


class InlineResolver:
    def __init__(self, root):
        self.folder = os.path.join(root, 'common', 'inline_scripts')
        self.cache = {}

    def _raw(self, script):
        script = unquote(script).replace('\\', '/')
        if script not in self.cache:
            path = os.path.join(self.folder, *script.split('/')) + '.txt'
            self.cache[script] = read_text(path) if os.path.isfile(path) else None
        return self.cache[script]

    def resolve(self, block, depth=0):
        """Return a copy of block with every inline_script entry replaced by its content."""
        if depth > 8:
            return block
        out = []
        for k, op, v in block:
            if k == 'inline_script':
                if isinstance(v, str):
                    script, params = v, {}
                else:
                    script = get(v, 'script')
                    params = {kk: vv for kk, _o, vv in v if kk not in ('script', None) and isinstance(vv, str)}
                raw = self._raw(script) if script else None
                if raw is None:
                    out.append(('__missing_inline__', '=', str(script)))
                    continue
                out.extend(self.resolve(parse_text(expand_inline(raw, params)), depth + 1))
            elif isinstance(v, list):
                out.append((k, op, self.resolve(v, depth)))
            else:
                out.append((k, op, v))
        return out


if __name__ == '__main__':
    blk = parse_file(sys.argv[1])
    for k, op, v in blk:
        print(k, op, '{...}' if isinstance(v, list) else v)
