"""Generate the technology mirror for Stellaris Duo (build step 1, units 1.5 and 1.6).

Reads the vanilla technology files and data/bound_techs.csv (from gen_bound_techs.py) and writes
stellaris_duo/common/scripted_effects/duo_tech_mirror_generated.txt with four scripted effects:

  duo_mirror_to_scholar        scope: the Scholar.      Gives every tech the Industrialist holds and
  duo_mirror_to_industrialist  scope: the Industrialist. the receiver lacks, if the receiver may hold it.
  duo_mirror_repeatable_to_industrialist  scope: the Scholar, from on_tech_increased. Gives the
                               repeatable just researched to the Industrialist (one level).
  duo_industrialist_bound_options  scope: the Industrialist. Adds each tech the Industrialist may
                               hold and the Scholar may not (bound to the Industrialist's path,
                               or forbidden by the Scholar's) as a permanent research option.
  duo_audit_to_scholar, duo_audit_to_industrialist  debug: count (variable duo_audit_miss) the
                               techs the mirror should have given but the receiver lacks.
  duo_mark_industrialist_options, duo_forward_research_options  research-option forwarding
                               (unit 4.4), see option_forwarding_effects.
Also writes common/scripted_triggers/duo_research_triggers_generated.txt (the research block).

"May hold" per receiver, by broad type (regular, hive, machine) and the table's status:
  shared   -> can_research_technology (the engine's potential test; refusing it would log an error)
  bound    -> can_research_technology and one of the binding requirements
  excluded -> can_research_technology and none of the excluding requirements (user decision
              2026-12-03: the mirror skips techs a path forbids)
  crisis, n/a -> never mirrored
Each status also inherits the exclusions of the tech's prerequisites (class Exclusions).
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


class Exclusions:
    """Path exclusions, inherited through prerequisites (follow-on fix, 2026-12-03).

    A tech whose prerequisite a path forbids is out of reach for that path in vanilla, even when
    the tech itself is shared. So a receiver may hold it only if it holds the prerequisite or is
    not forbidden the prerequisite: OR = { has_technology = X <X's exclusion> }. The prerequisite
    itself may have been granted by script (some origins get a forbidden tech that way), which
    the has_technology branch allows for. Bound prerequisites are not inherited here: the
    binding table's chain test (chain_from) already covers them.
    """

    def __init__(self, rows, techs):
        self.rows = {r['tech']: r for r in rows}
        self.techs = techs
        self.memo = {}

    def own(self, key, p):
        row = self.rows.get(key)
        if not row or row['%s_status' % p] != 'excluded':
            return []
        atoms = split_atoms(row['%s_excluded_for' % p])
        return ['NOR = { %s }' % ' '.join(atoms)] if atoms else []

    def inherited(self, key, p):
        if (key, p) in self.memo:
            return self.memo[(key, p)]
        self.memo[(key, p)] = []  # cycle guard
        parts = []
        if key in self.techs:
            for x in prerequisites(self.techs[key][0]):
                xp = self.own(x, p) + self.inherited(x, p)
                if xp:
                    parts.append('OR = { has_technology = %s %s }' % (x, ' '.join(xp)))
        self.memo[(key, p)] = parts
        return parts


EXCL = None  # set in main()


def profile_condition(row, profile):
    """Return None for 'never', [] for 'no extra condition', or a list of trigger lines."""
    status = row['%s_status' % profile]
    inherited = EXCL.inherited(row['tech'], profile) if EXCL else []
    if status == 'shared':
        return inherited
    if status == 'bound':
        atoms = split_atoms(row['%s_requires_one_of' % profile])
        if not atoms:
            return None
        return (['OR = { %s }' % ' '.join(atoms)] if len(atoms) > 1 else atoms) + inherited
    if status == 'excluded':
        atoms = split_atoms(row['%s_excluded_for' % profile])
        own = ['NOR = { %s }' % ' '.join(atoms)] if atoms else []
        return own + inherited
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


# The quarterly report (TESTPLAN A4, parked item 20): each tech given sets a flag on the receiver,
# listed and cleared by the report event duo_report.1.
GIVE = ('give_technology = { tech = %s message = no } set_country_flag = duo_q_%s '
        'change_variable = { which = duo_q_count value = 1 }')


def mirror_effect(name, giver, rows, techs, action=GIVE):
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
        act = action.replace('%s', key)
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
                         'if = { limit = { can_research_technology = %s } give_technology = { tech = %s message = no } '
                         'change_variable = { which = duo_q_rep value = 1 } } } }'
                         % (key, key, key))
            n += 1
    lines.append('}')
    return lines, n


def bound_options_effect(rows, techs):
    """Industrialist scope. Every tech the Industrialist may hold and the Scholar may not, as a
    permanent research option once the Industrialist holds the prerequisites: techs bound to the
    Industrialist's path (unit 1.6), and techs the Scholar's path forbids, directly or through a
    prerequisite (Parked item 4, option B, decided 2026-12-03). The Industrialist cannot draw
    research options, so without this a tech the Scholar's path forbids would reach neither."""
    lines = ['duo_industrialist_bound_options = {']
    n = 0
    for row in rows:
        key = row['tech']
        if key not in techs or is_repeatable(techs[key][0]):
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


def option_forwarding_effects(rows, techs):
    """Unit 4.4 (Confirmed defaults: "Any research option the Industrialist holds, from debris or
    events, is copied to the Scholar as a permanent option. This is checked monthly."; Assumptions
    after round 8: option forwarding skips bound techs).

      duo_mark_industrialist_options  Industrialist scope, once at pairing: flags the options the
                                      game drew before the pairing, which are not pickups.
      duo_forward_research_options    Scholar scope, monthly: each option the Industrialist holds,
                                      not flagged, that the Scholar may hold (so not a tech bound
                                      to the Industrialist) becomes a permanent Scholar option."""
    mark = ['duo_mark_industrialist_options = {']
    fwd = ['duo_forward_research_options = {']
    n = 0
    for row in rows:
        key = row['tech']
        if key not in techs or is_repeatable(techs[key][0]):
            continue
        cond = receiver_condition(row)
        if cond is None:
            continue
        extra = (' ' + ' '.join(cond)) if cond else ''
        mark.append('\tif = { limit = { has_tech_option = %s } set_country_flag = duo_preopt_%s }' % (key, key))
        fwd.append('\tif = { limit = { NOT = { has_technology = %s } NOT = { has_tech_option = %s } '
                   'event_target:duo_industrialist = { has_tech_option = %s NOT = { has_country_flag = duo_preopt_%s } } '
                   'can_research_technology = %s%s } add_research_option = %s }'
                   % (key, key, key, key, key, extra, key))
        n += 1
    return mark + ['}', ''] + fwd + ['}', ''], n


def unbound_research_triggers(rows, techs):
    """Industrialist scope, one trigger per field: it is researching a tech that is not one of its
    own options (Parked item 9, option (c), decided 2026-12-03). The role popup says the
    Industrialist "researches only the technologies bound to its own path"; the options the game
    draws before the popup, and any option from an event, are blocked by zero research speed in
    that field while they are being researched (duo_update_research_block)."""
    by_row = {r['tech']: r for r in rows}
    out = []
    for field in ('physics', 'society', 'engineering'):
        lines = ['duo_industrialist_researching_unbound_%s = {' % field, '\tOR = {']
        n = 0
        for key in sorted(techs):
            block = techs[key][0]
            area = pdx.get(block, 'area')
            if area is None or pdx.unquote(str(area)) != field:
                continue
            row = by_row.get(key)
            cond = receiver_condition(row) if row and not is_repeatable(block) else None
            if cond:
                cond_s = ' '.join(cond)
                lines.append('\t\tAND = { is_researching_technology = %s NOT = { AND = { %s '
                             'event_target:duo_scholar = { NOT = { %s } } } } }' % (key, cond_s, cond_s))
            else:
                lines.append('\t\tis_researching_technology = %s' % key)
            n += 1
        lines += ['\t}', '}', '']
        out += lines
    return out


def report_files(rows, techs):
    """The quarterly report: the event duo_report.1 (its description lists each flagged tech by the
    tech's own localisation key, so no game text is copied), the effect duo_q_clear, and one
    localisation line per tech ("bullet, tech name" by reference)."""
    keys = []
    for row in rows:
        key = row['tech']
        if key in techs and not is_repeatable(techs[key][0]) and receiver_condition(row) is not None:
            keys.append(key)
    ev = ['# Generated by tools/gen_mirror.py. Do not edit by hand.', '',
          'namespace = duo_report', '',
          '# duo_report.1  Quarterly report of the techs the partner passed on (TESTPLAN A4, parked',
          '# item 20). Scope: the receiver, a human player. Fired by duo.10 every third month. The',
          '# description lists every tech flagged since the last report; the option clears the flags.',
          'country_event = {',
          '	id = duo_report.1',
          '	title = duo_report.1.name',
          '	desc = {',
          '		trigger = {',
          '			text = duo_report.1.intro']
    for k in keys:
        ev.append('			success_text = { text = duo_q_%s has_country_flag = duo_q_%s }' % (k, k))
    ev += ['			success_text = { text = duo_report.1.repeatables check_variable = { which = duo_q_rep value > 0 } }',
           '		}', '	}',
           '	picture = GFX_evt_physics_research',
           '	is_triggered_only = yes',
           '	option = {',
           '		name = duo_report.1.a',
           '		hidden_effect = { duo_q_clear = yes }',
           '	}', '}', '']
    eff = ['# Generated by tools/gen_mirror.py. Do not edit by hand.', '',
           '# Clears the quarterly report flags and counters. Scope: a Duo empire.',
           'duo_q_clear = {']
    for k in keys:
        eff.append('	remove_country_flag = duo_q_%s' % k)
    # duo_q_report_open: set when the popup fires, so no second report stacks on an unanswered one
    # (M1, 2026-12-05: a player away for a year found five reports, each listing the same techs).
    eff += ['	set_variable = { which = duo_q_count value = 0 }',
            '	set_variable = { which = duo_q_rep value = 0 }',
            '	remove_country_flag = duo_q_report_open', '}', '']
    loc = ['l_english:']
    for k in keys:
        # The game puts each success_text on its own line; "•" is not in the font (shown as "?").
        loc.append(' duo_q_%s:0 "- $%s$"' % (k, k))
    return ev, eff, loc, len(keys)


def main():
    vanilla, repo = sys.argv[1], sys.argv[2]
    res = pdx.InlineResolver(vanilla)
    techs = techgates.load_techs(vanilla, res)
    with open(os.path.join(repo, 'data', 'bound_techs.csv'), newline='', encoding='utf-8') as f:
        rows = sorted(csv.DictReader(f), key=lambda r: r['tech'])
    global EXCL
    EXCL = Exclusions(rows, techs)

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
    lines, counts['option_forwarding'] = option_forwarding_effects(rows, techs)
    out += lines

    path = os.path.join(repo, 'stellaris_duo', 'common', 'scripted_effects', 'duo_tech_mirror_generated.txt')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print(path)
    tpath = os.path.join(repo, 'stellaris_duo', 'common', 'scripted_triggers', 'duo_research_triggers_generated.txt')
    os.makedirs(os.path.dirname(tpath), exist_ok=True)
    with open(tpath, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# Generated by tools/gen_mirror.py. Do not edit by hand.', '']
                          + unbound_research_triggers(rows, techs)))
    print(tpath)
    ev, eff, loc, counts['report_techs'] = report_files(rows, techs)
    for rel, lines, bom in ((('events', 'duo_report_events_generated.txt'), ev, False),
                            (('common', 'scripted_effects', 'duo_report_effects_generated.txt'), eff, False),
                            (('localisation', 'english', 'duo_report_generated_l_english.yml'), loc, True)):
        rpath = os.path.join(repo, 'stellaris_duo', *rel)
        os.makedirs(os.path.dirname(rpath), exist_ok=True)
        with open(rpath, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as f:
            f.write('\n'.join(lines))
        print(rpath)
    for k, v in counts.items():
        print('%-28s %d' % (k, v))


if __name__ == '__main__':
    main()
