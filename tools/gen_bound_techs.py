"""Generate the bound-technology table (hook check unit 0.5).

Applies the binding rule from DESIGN.md ("Path-bound technologies"):
  - a chosen path binds: ascension perk, tradition, origin, civic, authority, species trait or class,
    written in `potential` or as a zero draw weight;
  - ethics bind only when they sit in `potential`;
  - situation (what an empire owns, has met or has found) never binds;
  - ship type is shared (round 8: both players pick the same ship type);
  - DLC checks are true (one host owns the DLC);
  - chains follow: a tech whose prerequisite is bound inherits the binding.

Each gate is evaluated as a boolean formula, once per broad empire type (regular, hive, machine),
because both players always share the broad type (round 2):
  - broad-type atoms (is_gestalt, is_machine_empire, auth_hive_mind, ...) take the profile's value;
  - path atoms are variables, false unless set;
  - situation atoms are wildcards: in `potential` they count as satisfied (most permissive),
    in a zero-weight modifier they count as not firing (least restrictive).

A tech is "bound" for a profile when an empire with no special path fails the gate, but some path
makes it pass; "excluded" when a no-path empire passes but some path makes it fail; "n/a" when no
path makes it pass (the tech does not exist for that broad type).

Also lists where the vanilla files grant each tech by script (perks, traditions, civics, events).

Output: data/bound_techs.csv and data/bound_techs_summary.md (derived facts only).
Usage: python -I tools/gen_bound_techs.py <ref_root> <out_dir>
"""
import collections
import csv
import itertools
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdx
import techgates

PROFILES = ('regular', 'hive', 'machine')

PATH_KEYS = {
    'has_ascension_perk', 'has_tradition', 'has_origin', 'has_valid_civic', 'has_civic', 'has_authority',
    'has_trait', 'is_archetype', 'has_psionic_species_trait', 'is_psionic_species', 'is_latent_psionic_species',
    'is_lithoid', 'is_organic_species', 'has_make_spiritualist_perk', 'is_individual_machine',
}
CRISIS_KEYS = {'has_crisis_level', 'has_menace_perk'}
SHIP_KEYS = {'country_uses_bio_ships', 'uses_ship_category', 'ship_category'}
TRUE_KEYS = {'host_has_dlc', 'has_ancrel', 'has_nemesis', 'has_infernals', 'exists', 'always'}
DLC_RE = re.compile(r'^has_\w+_dlc$')
OWN_SCOPES = {'owner_species', 'species', 'root', 'this', 'owner', 'from', 'founder_species'}
LOGIC_PASS = {'AND', 'hidden_trigger', 'custom_tooltip', 'limit'}


def broad_value(key, value, profile):
    """Value of an atom that only restates the broad type, or None if it is not such an atom."""
    yes = value == 'yes'
    gestalt = profile in ('hive', 'machine')
    table = {
        'is_gestalt': gestalt, 'is_machine_empire': profile == 'machine', 'is_hive_empire': profile == 'hive',
        'is_regular_empire': profile == 'regular', 'country_uses_consumer_goods': not gestalt,
        'country_uses_food': profile != 'machine', 'is_nomadic': False,
    }
    if key in table and value in ('yes', 'no'):
        return table[key] if yes else not table[key]
    if key == 'has_ethic' and value == 'ethic_gestalt_consciousness':
        return gestalt
    if key == 'has_authority' and value == 'auth_hive_mind':
        return profile == 'hive'
    if key == 'has_authority' and value == 'auth_machine_intelligence':
        return profile == 'machine'
    if key == 'is_country_type':
        return value == 'default'
    return None


class Evaluator:
    def __init__(self, triggers, profile, mode):
        self.triggers = triggers
        self.profile = profile
        self.mode = mode          # 'potential' or 'weight'
        self.paths = set()        # path literals seen
        self.assign = {}

    def literal_kind(self, key, value):
        if key in TRUE_KEYS or DLC_RE.match(key):
            return 'true'
        if broad_value(key, value, self.profile) is not None:
            return 'broad'
        if key in CRISIS_KEYS or key in PATH_KEYS:
            return 'path'
        if key == 'has_ethic':
            return 'path' if self.mode == 'potential' else 'wild'
        return 'wild'          # ship type, situation, anything unknown

    def ev(self, block, sat, pol=True, depth=0, stack=()):
        """AND over the entries of block. sat: what a wildcard literal does (True = satisfied)."""
        return all(self.entry(k, op, v, sat, pol, depth, stack) for k, op, v in block if k is not None)

    def entry(self, k, op, v, sat, pol, depth, stack):
        if depth > 14:
            return True
        if isinstance(v, list):
            if k in ('NOT',):
                return not self.ev(v, sat, not pol, depth + 1, stack)
            if k == 'NOR':
                return not any(self.entry(kk, oo, vv, sat, not pol, depth + 1, stack) for kk, oo, vv in v if kk)
            if k == 'OR':
                return any(self.entry(kk, oo, vv, sat, pol, depth + 1, stack) for kk, oo, vv in v if kk)
            if k == 'NAND':
                return not self.ev(v, sat, not pol, depth + 1, stack)
            if k in LOGIC_PASS:
                return self.ev(v, sat, pol, depth + 1, stack)
            if k in OWN_SCOPES:
                return self.ev(v, sat, pol, depth + 1, stack)
            return self.wild(sat, pol)   # other scopes, calc_true_if, parametrised triggers: situation
        if k in self.triggers and v in ('yes', 'no') and k not in stack:
            body, has_params, _f = self.triggers[k]
            if not has_params:
                r = self.ev(body, sat, pol if v == 'yes' else not pol, depth + 1, stack + (k,))
                return r if v == 'yes' else not r
            return self.wild(sat, pol)
        if k == 'always':
            return v == 'yes'
        kind = self.literal_kind(k, v)
        if kind == 'true':
            return True
        if kind == 'broad':
            return broad_value(k, v, self.profile)
        if kind == 'path' and op == '=':
            lit = (k, v)
            self.paths.add(lit)
            return self.assign.get(lit, False)
        return self.wild(sat, pol)

    @staticmethod
    def wild(sat, pol):
        return sat if pol else not sat

    def run(self, block, sat, assign=None):
        self.assign = assign or {}
        return self.ev(block, sat)


def single_flips(evalr, block, sat, base):
    """Path literals that, set true on their own, flip the result away from base."""
    flips = []
    for lit in sorted(evalr.paths):
        if evalr.run(block, sat, {lit: True}) != base:
            flips.append(lit)
    return flips


def analyse_gate(triggers, profile, block, where):
    """Return (state, requires, excludes): state in shared/bound/excluded/na."""
    e = Evaluator(triggers, profile, 'potential' if where == 'potential' else 'weight')
    if where == 'potential':
        base = e.run(block, True)
        if base:
            exc = single_flips(e, block, True, True)
            return ('excluded' if exc else 'shared'), [], exc
        req = single_flips(e, block, True, False)
        if req:
            return 'bound', req, []
        allp = {lit: True for lit in e.paths}
        if e.paths and e.run(block, True, allp):
            return 'bound', sorted(e.paths), []
        return 'na', [], []
    # zero-weight modifier: "fires" means weight 0
    fires = e.run(block, False)
    if fires:
        req = single_flips(e, block, False, True)
        return ('bound' if req else 'na_draw'), req, []
    exc = single_flips(e, block, False, False)
    return ('excluded' if exc else 'shared'), [], exc


PATH_GRANT_FOLDERS = {
    'common/ascension_perks': 'perk', 'common/traditions': 'tradition',
    'common/governments/civics': 'civic or origin',
}


def enclosing_key(lines, i):
    """Top-level object key that encloses line i (1-based): the last 'key = {' at column 0 above it."""
    for j in range(i - 1, -1, -1):
        m = re.match(r'^(\w+)\s*=\s*\{', lines[j])
        if m:
            return m.group(1)
    return '?'


def never_drawn(blk, weight):
    if weight == 0:
        return True
    wm = pdx.get(blk, 'weight_modifier')
    if isinstance(wm, list):
        f = pdx.get(wm, 'factor')
        if f is not None and pdx.resolve_number(f, {}) == 0:
            return True
    return False


def find_grants(root, tech_keys):
    """{tech: [(rel_path:line, kind, object_key)]}, where kind is perk/tradition/civic or origin/other."""
    grants = collections.defaultdict(list)
    words = ('give_technology', 'add_research_option', 'add_tech_progress')
    for folder in (os.path.join(root, 'common'), os.path.join(root, 'events')):
        for path in pdx.iter_files(folder):
            if os.sep + 'technology' + os.sep in path:
                continue
            text = pdx.read_text(path)
            if not any(w in text for w in words):
                continue
            lines = text.splitlines()
            for i, line in enumerate(lines, 1):
                window = ' '.join(lines[max(0, i - 3):i])
                if not any(w in window for w in words):
                    continue
                for tok in re.findall(r'\btech_\w+', line):
                    if tok in tech_keys:
                        rel = os.path.relpath(path, root).replace('\\', '/')
                        kind = next((v for f, v in PATH_GRANT_FOLDERS.items() if rel.startswith(f)), 'other')
                        obj = enclosing_key(lines, i) if kind != 'other' else ''
                        grants[tok].append((f'{rel}:{i}', kind, obj))
    return grants


def fmt(lits):
    return '; '.join(f'{k}={v}' for k, v in lits)


def main():
    root, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    res = pdx.InlineResolver(root)
    trig = techgates.load_scripted_triggers(root, res)
    techs = techgates.load_techs(root, res)
    variables = pdx.load_scripted_variables(root)
    grants = find_grants(root, set(techs))

    rows = {}
    for key, (blk, fname) in techs.items():
        weight = pdx.resolve_number(pdx.get(blk, 'weight'), variables)
        prereq = [e[2] for e in (pdx.get(blk, 'prerequisites') or []) if isinstance(e[2], str)]
        pot = pdx.get(blk, 'potential')
        zmods = techgates.zero_weight_modifiers(blk)
        per = {}
        for prof in PROFILES:
            state, req, exc, src, notes = 'shared', [], [], set(), set()
            if isinstance(pot, list):
                s, r, x = analyse_gate(trig, prof, pot, 'potential')
                if s == 'na':
                    state = 'n/a'
                    notes.add('potential never true for this type')
                elif s == 'bound':
                    state, req = 'bound', r
                    src.add('potential')
                elif s == 'excluded':
                    exc += x
                    src.add('potential')
            if state != 'n/a':
                for m in zmods:
                    s, r, x = analyse_gate(trig, prof, m, 'zero')
                    if s == 'bound':
                        state = 'bound'
                        req = sorted(set(req) | set(r))
                        src.add('weight 0')
                    elif s == 'na_draw':
                        notes.add('never drawn for this type (a zero-weight rule always fires)')
                    elif s == 'excluded':
                        exc += x
                        src.add('weight 0')
            if state == 'shared' and exc:
                state = 'excluded'
            # A tech that is never drawn exists only through what grants it. If every script grant comes
            # from a path object (perk, tradition, civic, origin), it is bound to those paths.
            if state in ('shared', 'excluded') and never_drawn(blk, weight):
                g = grants.get(key, [])
                path_g = [x for x in g if x[1] != 'other']
                if g and len(path_g) == len(g):
                    lits = sorted({('granted by ' + x[1].split()[0], x[2]) for x in path_g})
                    state, req = 'bound', lits
                    src.add('never drawn; granted only by a path')
                elif path_g:
                    notes.add('never drawn; granted by a path and by other content (review)')
                else:
                    notes.add('never drawn; granted by events or other content' if g else
                              'never drawn; no script grant found')
            if any(k in CRISIS_KEYS or v in ('ap_cosmogenesis', 'ap_become_the_crisis', 'ap_galactic_nemesis')
                   for k, v in req):
                state = 'crisis'
            per[prof] = {'state': state, 'req': req, 'exc': sorted(set(exc)), 'src': src, 'notes': notes,
                         'chain': []}
        rows[key] = {'area': pdx.get(blk, 'area', ''), 'tier': pdx.get(blk, 'tier', ''), 'file': fname,
                     'weight': '' if weight is None else f'{weight:g}', 'rare': pdx.get(blk, 'is_rare', 'no'),
                     'prereqs': prereq, 'per': per, 'grants': grants.get(key, [])}

    # chains, per profile
    for prof in PROFILES:
        changed = True
        while changed:
            changed = False
            for key, r in rows.items():
                me = r['per'][prof]
                if me['state'] == 'n/a':
                    continue
                for p in r['prereqs']:
                    pr = rows.get(p)
                    if not pr:
                        continue
                    pp = pr['per'][prof]
                    if pp['state'] in ('bound', 'crisis'):
                        new = set(pp['req']) - set(me['req'])
                        if new or me['state'] not in ('bound', 'crisis'):
                            me['req'] = sorted(set(me['req']) | set(pp['req']))
                            if me['state'] not in ('crisis',):
                                me['state'] = pp['state'] if pp['state'] == 'crisis' else 'bound'
                            me['src'].add('chain')
                            if p not in me['chain']:
                                me['chain'].append(p)
                            changed = True

    with open(os.path.join(out, 'bound_techs.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        head = ['tech', 'area', 'tier', 'base_weight', 'rare']
        for prof in PROFILES:
            head += [f'{prof}_status', f'{prof}_requires_one_of', f'{prof}_excluded_for', f'{prof}_source']
        head += ['chain_from', 'notes', 'granted_by_script', 'file']
        w.writerow(head)
        for key in sorted(rows):
            r = rows[key]
            line = [key, r['area'], r['tier'], r['weight'], r['rare']]
            chains, notes = set(), set()
            for prof in PROFILES:
                p = r['per'][prof]
                line += [p['state'], fmt(p['req']), fmt(p['exc']), ', '.join(sorted(p['src']))]
                chains |= set(p['chain'])
                notes |= {f'{prof}: {n}' for n in p['notes']}
            g = [x[0] + (f' ({x[2]})' if x[2] else '') for x in r['grants']]
            line += [' '.join(sorted(chains)), '; '.join(sorted(notes)),
                     ' '.join(g[:5]) + (f' (+{len(g) - 5} more)' if len(g) > 5 else ''), r['file']]
            w.writerow(line)

    with open(os.path.join(out, 'bound_techs_summary.md'), 'w', encoding='utf-8') as f:
        f.write('# Bound technologies: summary for veto\n\n')
        f.write('Generated by `tools/gen_bound_techs.py` from the 4.6.1 files; the full table is `bound_techs.csv`. '
                'Each tech is judged separately for a regular, a hive and a machine pair, since both players '
                'always share the broad type. "Bound" means only an empire on one of the listed paths may hold '
                'it. "Excluded" means an empire on a listed path may not hold it, so the mirror must not push it '
                'there. "n/a" means the tech does not exist for that type. Crisis techs are not handled in v1.\n\n')
        f.write('| Status | Regular | Hive | Machine |\n| --- | --- | --- | --- |\n')
        cnt = {prof: collections.Counter(r['per'][prof]['state'] for r in rows.values()) for prof in PROFILES}
        for s in ('shared', 'bound', 'excluded', 'crisis', 'n/a'):
            f.write(f"| {s} | {cnt['regular'][s]} | {cnt['hive'][s]} | {cnt['machine'][s]} |\n")
        for prof in PROFILES:
            f.write(f'\n## Bound for a {prof} pair\n\n| Tech | Requires one of | Source |\n| --- | --- | --- |\n')
            for key in sorted(rows, key=lambda k: (rows[k]['area'], k)):
                p = rows[key]['per'][prof]
                if p['state'] == 'bound':
                    f.write(f"| `{key}` | {fmt(p['req'])} | {', '.join(sorted(p['src']))} |\n")
            f.write(f'\n### Excluded for a path ({prof})\n\n| Tech | Excluded for |\n| --- | --- |\n')
            for key in sorted(rows):
                p = rows[key]['per'][prof]
                if p['state'] == 'excluded':
                    f.write(f"| `{key}` | {fmt(p['exc'])} |\n")
    print({prof: dict(cnt[prof]) for prof in PROFILES})


if __name__ == '__main__':
    main()
