"""Shared code for reading technology gates out of the vanilla files.

A gate is a condition that keeps an empire from ever holding a tech:
  - a condition inside `potential` (hard gate), or
  - a condition under a `modifier` with `factor = 0` inside `weight_modifier` (soft gate),
  - a base `weight = 0` (the tech is never drawn; it is granted by events or other means).

Conditions are flattened to atoms (key, value, negated, scope_path), with scripted triggers
expanded and inline scripts resolved.
"""
import os
import pdx

LOGIC = {'AND', 'OR', 'NOT', 'NOR', 'NAND', 'hidden_trigger', 'custom_tooltip', 'if', 'else', 'else_if',
         'limit', 'calc_true_if'}


def load_scripted_triggers(root, resolver):
    out = {}
    folder = os.path.join(root, 'common', 'scripted_triggers')
    for path in pdx.iter_files(folder):
        text = pdx.read_text(path)
        for k, _op, v in pdx.parse_text(text):
            if isinstance(k, str) and isinstance(v, list):
                out[k] = (resolver.resolve(v), '$' in repr(v), os.path.basename(path))
    return out


def load_techs(root, resolver):
    """Return {tech_key: (block, file_name)} for top-level files in common/technology."""
    folder = os.path.join(root, 'common', 'technology')
    techs = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not (os.path.isfile(path) and name.endswith('.txt')):
            continue
        for k, _op, v in pdx.parse_file(path):
            if isinstance(k, str) and not k.startswith('@') and isinstance(v, list):
                techs[k] = (resolver.resolve(v), name)
    return techs


def atoms(block, triggers, negated=False, scope=(), depth=0, stack=()):
    """Flatten a trigger block into atoms. NOT/NOR flip negation; OR is kept as a marker in scope."""
    out = []
    if depth > 12:
        return out
    for k, op, v in block:
        if k is None:
            continue
        if k in ('NOT', 'NOR') and isinstance(v, list):
            out += atoms(v, triggers, not negated, scope + ((k,) if k == 'NOR' else ()), depth + 1, stack)
        elif k in ('OR', 'NAND') and isinstance(v, list):
            neg = (not negated) if k == 'NAND' else negated
            out += atoms(v, triggers, neg, scope + ('OR',), depth + 1, stack)
        elif k in LOGIC and isinstance(v, list):
            out += atoms(v, triggers, negated, scope, depth + 1, stack)
        elif k in LOGIC:
            continue
        elif isinstance(v, list):
            # a scope change such as owner_species = { ... } or any_owned_planet = { ... }
            out += atoms(v, triggers, negated, scope + (k,), depth + 1, stack)
        elif k in triggers and v in ('yes', 'no') and k not in stack:
            body, has_params, _f = triggers[k]
            neg = negated if v == 'yes' else not negated
            out.append((k, v, negated, scope, 'scripted'))
            if not has_params:
                out += atoms(body, triggers, neg, scope + ('st:' + k,), depth + 1, stack + (k,))
        else:
            out.append((k, v if op == '=' else f'{op}{v}', negated, scope, 'atom'))
    return out


def zero_weight_modifiers(tech_block):
    """Blocks of conditions under weight_modifier that set the factor to 0."""
    wm = pdx.get(tech_block, 'weight_modifier')
    found = []
    if not isinstance(wm, list):
        return found

    def walk(block):
        for k, _op, v in block:
            if k == 'modifier' and isinstance(v, list):
                f = pdx.get(v, 'factor')
                if f is not None and pdx.resolve_number(f, {}) == 0:
                    found.append([e for e in v if e[0] not in ('factor', 'add', 'weight')])
            elif isinstance(v, list) and k in ('inline_script',):
                walk(v)
    walk(wm)
    return found
