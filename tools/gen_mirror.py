"""Generate the technology mirror for Stellaris Duo (build step 1, units 1.5 and 1.6).

Reads the vanilla technology files and data/bound_techs.csv (from gen_bound_techs.py) and writes
stellaris_duo/common/scripted_effects/duo_tech_mirror_generated.txt with four scripted effects:

  duo_mirror_to_scholar        scope: the Scholar.      Gives every tech the Industrialist holds and
  duo_mirror_to_industrialist  scope: the Industrialist. the receiver lacks, if the receiver may hold it.
  duo_mirror_repeatable_to_industrialist  scope: the Scholar, from on_tech_increased. Gives the
                               repeatable just researched to the Industrialist (one level).
  duo_industrialist_bound_options  scope: the Industrialist. Adds each tech bound to the
                               Industrialist's own path as a permanent research option.
  duo_audit_to_scholar, duo_audit_to_industrialist  debug: count (variable duo_audit_miss) the
                               techs the mirror should have given but the receiver lacks.

"May hold" per receiver, by broad type (regular, hive, machine) and the table's status:
  shared   -> can_research_technology (the engine's potential test; refusing it would log an error)
  bound    -> can_research_technology and one of the binding requirements
  excluded -> can_research_technology and none of the excluding requirements (user decision
              2026-12-03: the mirror skips techs a path forbids)
  crisis, n/a -> never mirrored
Repeatables are left out of the has_technology scan and mirrored one level at a time.

Usage: python gen_mirror.py <vanilla_root> <repo_root>
"""
import csv
import os
import sys

import pdx
import techgates

PROFILES = ('regular', 'hive', 'machine')
PROFILE_TRIGGER = {
    'regular': 'is_gestalt = no',
    'hive': 'is_hive_empire = yes',
    'machine': 'is_machine_empire = yes',
}
SKIP_ATOM_KEYS = {'has_crisis_level', 'has_menace_perk'}


def atom_to_trigger(atom):
    key, _, value = atom.partition('=')
    key, value = key.strip(), value.strip()
    if key == 'granted by perk':
        return 'has_ascension_perk = %s' % value
    if key == 'has_trait':
        return 'species = { has_trait = %s }' % value
    if key in SKIP_ATOM_KEYS:
        return None
    return '%s = %s' % (key, value)


def split_atoms(cell):
    out = []
    for a in (cell or '').split(';'):
        a = a.strip()
        if a:
            t = atom_to_trigger(a)
            if t:
                out.append(t)
    return sorted(set(out))


def profile_condition(row, profile):
    """Return None for 'never', [] for 'no extra condition', or a list of trigger lines."""
    status = row['%s_status' % profile]
    if status == 'shared':
        return []
    if status == 'bound':
        atoms = split_atoms(row['%s_requires_one_of' % profile])
        if not atoms:
            return None
        return ['OR = { %s }' % ' '.join(atoms)] if len(atoms) > 1 else atoms
    if status == 'excluded':
        atoms = split_atoms(row['%s_excluded_for' % profile])
        if not atoms:
            return []
        return ['NOR = { %s }' % ' '.join(atoms)]
    return None


def receiver_condition(row):
    """Trigger lines (in receiver scope) beyond can_research_technology, or None if never."""
    conds = {p: profile_condition(row, p) for p in PROFILES}
    distinct = {repr(c) for c in conds.values()}
    if len(distinct) == 1:
        c = conds['regular']
        return None if c is None else c
    branches = []
    for p in PROFILES:
        c = conds[p]
        if c is None:
            continue
        branches.append('AND = { %s %s }' % (PROFILE_TRIGGER[p], ' '.join(c)))
    if not branches:
        return None
    return ['OR = { %s }' % ' '.join(branches)]


def is_repeatable(block):
    lv = pdx.get(block, 'levels')
    return lv is not None and str(lv).strip() == '-1'


def prerequisites(block):
    pre = pdx.get(block, 'prerequisites')
    out = []
    if isinstance(pre, list):
        for k, _op, v in pre:
            val = v if k is None else k
            if isinstance(val, str):
                out.append(pdx.unquote(val))
    return out


def mirror_effect(name, giver, rows, techs, action='give_technology = { tech = %s message = no }'):
    lines = ['%s = {' % name]
    n = 0
    for row in rows:
        key = row['tech']
        if key not in techs or is_repeatable(techs[key][0]):
            continue
        cond = receiver_condition(row)
        if cond is None:
            continue
        extra = (' ' + ' '.join(cond)) if cond else ''
        act = action % key if '%s' in action else action
        lines.append('\tif = { limit = { NOT = { has_technology = %s } %s = { has_technology = %s } '
                     'can_research_technology = %s%s } %s }'
                     % (key, giver, key, key, extra, act))
        n += 1
    lines.append('}')
    return lines, n


def repeatable_effect(techs):
    lines = ['duo_mirror_repeatable_to_industrialist = {']
    n = 0
    for key in sorted(techs):
        if is_repeatable(techs[key][0]):
            lines.append('\tif = { limit = { last_increased_tech = %s } event_target:duo_industrialist = { '
                         'if = { limit = { can_research_technology = %s } give_technology = { tech = %s message = no } } } }'
                         % (key, key, key))
            n += 1
    lines.append('}')
    return lines, n


def bound_options_effect(rows, techs):
    """Industrialist scope. A tech bound to a path the Industrialist holds and the Scholar does not."""
    lines = ['duo_industrialist_bound_options = {']
    n = 0
    for row in rows:
        key = row['tech']
        if key not in techs or is_repeatable(techs[key][0]):
            continue
        if not any(row['%s_status' % p] == 'bound' for p in PROFILES):
            continue
        cond = receiver_condition(row)
        if not cond:
            continue
        pre = ' '.join('has_technology = %s' % p for p in prerequisites(techs[key][0]))
        cond_s = ' '.join(cond)
        lines.append('\tif = { limit = { NOT = { has_technology = %s } NOT = { has_tech_option = %s } '
                     'can_research_technology = %s %s %s event_target:duo_scholar = { NOT = { %s } } } '
                     'add_research_option = %s }'
                     % (key, key, key, cond_s, pre, cond_s, key))
        n += 1
    lines.append('}')
    return lines, n


def main():
    vanilla, repo = sys.argv[1], sys.argv[2]
    res = pdx.InlineResolver(vanilla)
    techs = techgates.load_techs(vanilla, res)
    with open(os.path.join(repo, 'data', 'bound_techs.csv'), newline='', encoding='utf-8') as f:
        rows = sorted(csv.DictReader(f), key=lambda r: r['tech'])

    out = ['# Generated by tools/gen_mirror.py from the vanilla technology files and data/bound_techs.csv.',
           '# Do not edit by hand: re-run the generator after a game patch or a change to the table.', '']
    counts = {}
    for name, giver in (('duo_mirror_to_scholar', 'event_target:duo_industrialist'),
                        ('duo_mirror_to_industrialist', 'event_target:duo_scholar')):
        lines, counts[name] = mirror_effect(name, giver, rows, techs)
        out += lines + ['']
    # Audit (debug): count techs the receiver should hold from its partner but lacks.
    for name, giver in (('duo_audit_to_scholar', 'event_target:duo_industrialist'),
                        ('duo_audit_to_industrialist', 'event_target:duo_scholar')):
        lines, _n = mirror_effect(name, giver, rows, techs,
                                  action='change_variable = { which = duo_audit_miss value = 1 }')
        out += lines + ['']
    lines, counts['repeatables'] = repeatable_effect(techs)
    out += lines + ['']
    lines, counts['bound_options'] = bound_options_effect(rows, techs)
    out += lines + ['']

    path = os.path.join(repo, 'stellaris_duo', 'common', 'scripted_effects', 'duo_tech_mirror_generated.txt')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print(path)
    for k, v in counts.items():
        print('%-28s %d' % (k, v))


if __name__ == '__main__':
    main()
