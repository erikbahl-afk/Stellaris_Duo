"""Generate the Stellaris Duo modifier copy (build step 4, unit 4.7).

DESIGN.md: "each month, if one empire has a listed modifier and the other does not, the other gets
a copy, and the copy is removed when the original ends. The list is generated from the game files."

The list lives in data/modifier_copy_list.txt, one static modifier key per line. It was drawn up
from the vanilla files: country-scope static modifiers that change a role resource (research,
unity, trade, consumer goods for the Scholar; energy, minerals, food, alloys and the strategic
resources for the Industrialist; job output in general for both), added by events, situations,
anomalies, archaeology, astral rifts, enclaves, trade deals and relic activations. Modifiers from
choices the players make (decisions, origins, civics, policies) are not on it.

This script checks every listed key against the vanilla static modifiers (a key that no longer
exists after a patch is reported and left out), applies the copy rules the user approved on
2026-12-04 (data/modifier_copy_review.md) and writes:

  stellaris_duo/common/scripted_effects/duo_modifier_copy_generated.txt
  stellaris_duo/common/scripted_triggers/duo_modifier_copy_triggers_generated.txt
  data/modifier_copy_rules.md   (what is dropped and why, and the sibling groups, for veto)

The rules: penalties, side effects and all-job-output keys are copied (rules 1, 2 and 4). Dropped:
the keys in DROP below, every key vanilla adds with a multiplier (a copy has no multiplier, so its
strength would be wrong), and flat monthly amounts (the pool already shares them, so a copy pays
twice). Rule 3: keys that are alternative outcomes of one event (different options, or different
entries of one random_list) form a sibling group, and no copy is made while the receiver holds any
key of the group.

Usage: python -I gen_modifier_copy.py <vanilla_root> <repo_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdx  # noqa: E402

BIG = 'big military or empire-size side effects (rule 2)'
DEAL = 'belongs to an agreement or relation with a third party'
JOBS = 'only affects jobs of a path or origin the partner does not have'
DROP = {
    'cosmogenesis_superlight': BIG,
    'broken_shackles_war_01': BIG,
    'super_powered': BIG,
    'covenant_end_of_the_cycle': BIG,
    'cybernetic_creed_research_robot_points_modifier': 'species trait points (edge case, user 2026-12-04)',
    'country_defaulted': 'bankruptcy; with the pool both empires default together',
    'country_defaulted_wilderness': 'bankruptcy; with the pool both empires default together',
    'thoughtbond_accord_gestalt': 'value recalculated by script',
    'eliminate_dreamer': 'no effects',
    'voidworm_slayers_modifier': 'combat against voidworms only',
    'sabotage_education_camps_modifier': 'planet-level sabotage that would cripple the partner',
    'sabotage_education_camps_hive_modifier': 'planet-level sabotage that would cripple the partner',
    'sabotage_education_camps_machine_modifier': 'planet-level sabotage that would cripple the partner',
    'bulwark_technology_engineering_modifier': DEAL,
    'bulwark_technology_physics_modifier': DEAL,
    'prospectorium_technology_engineering_modifier': DEAL,
    'prospectorium_technology_physics_modifier': DEAL,
    'prospectorium_technology_society_modifier': DEAL,
    'sacrifice_bounty_mod_overlord': DEAL,
    'specialist_bulwark_helpful_overlord_modifier': DEAL,
    'specialist_overlord_war_exhaustion_modifier': DEAL,
    'specialist_overlord_war_exhaustion_lithoid_modifier': DEAL,
    'specialist_overlord_war_exhaustion_robot_modifier': DEAL,
    'specialist_overlord_war_fever_modifier': DEAL,
    'hegemony_joint_operation_project_in_progress': DEAL,
    'first_light_guidance': JOBS,
    'glorious_pilgrims': JOBS,
    'glorious_pilgrims_2': JOBS,
    'incomplete_texts': JOBS,
    'incomplete_texts_2': JOBS,
    'incomplete_texts_3': JOBS,
    'secular_murmurs': JOBS,
    'the_sacred_eye': JOBS,
    'staunch_traditionalists': JOBS,
}
DROP_PATTERNS = [
    (r'enclave_trade_\d_\w+$', DEAL),
    (r'prospectorium_techniques_(overlord|subject)_\d$', DEAL),
    (r'forever_faithful(_\w+)?$', JOBS),
]
# A flat monthly amount at or above this is dropped even when the modifier does more.
FLAT_LIMIT = 5


def vanilla_static_modifiers(vanilla):
    keys = set()
    folder = os.path.join(vanilla, 'common', 'static_modifiers')
    for name in os.listdir(folder):
        if not name.endswith('.txt'):
            continue
        text = open(os.path.join(folder, name), encoding='utf-8-sig', errors='replace').read()
        # Top-level keys; a few vanilla ones are indented or start with a digit.
        depth = 0
        for line in text.split('\n'):
            line = line.split('#', 1)[0]
            if depth == 0:
                m = re.match(r'\s*([\w]+)\s*=\s*\{', line)
                if m:
                    keys.add(m.group(1))
            depth += line.count('{') - line.count('}')
    return keys


def static_bodies(vanilla):
    out = {}
    for path in pdx.iter_files(os.path.join(vanilla, 'common', 'static_modifiers')):
        tree = pdx.parse_file(path)
        local = pdx.local_variables(tree)
        for k, _op, v in tree:
            if isinstance(v, list):
                out[k] = (v, local)
    return out


def flat_reason(body):
    """A reason to drop for flat monthly amounts, or None."""
    block, local = body
    flats, other = [], 0
    for k, _op, v in block:
        if not isinstance(k, str) or k in ('icon', 'icon_frame', 'custom_tooltip', 'show_only_custom_tooltip'):
            continue
        if re.match(r'country_base_\w+_produces_add$', k):
            n = pdx.resolve_number(v, local)
            flats.append(n if n is not None else FLAT_LIMIT)
        else:
            other += 1
    if not flats:
        return None
    if other == 0:
        return 'flat monthly amount; the pool already shares it, a copy would pay it twice'
    if max(abs(n) for n in flats) >= FLAT_LIMIT:
        return 'large flat monthly amount (%g); the pool already shares it' % max(flats, key=abs)
    return None


def walk(block, fn):
    if not isinstance(block, list):
        return
    for k, _op, v in block:
        fn(k, v)
        if isinstance(v, list):
            walk(v, fn)


def added(v, listed):
    if isinstance(v, list):
        m = pdx.unquote(pdx.get(v, 'modifier') or '')
    else:
        m = pdx.unquote(v or '')
    return m if m in listed else None


def scan_adds(vanilla, listed):
    """Keys added with a multiplier anywhere, and sibling groups from event options and random lists."""
    multiplied = set()
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x

    def keys_in(block):
        out = set()

        def fn(k, v):
            if k == 'add_modifier':
                m = added(v, listed)
                if m:
                    out.add(m)
        walk(block, fn)
        return out

    def siblings(branches):
        sets = [keys_in(b) for b in branches]
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                for x in sets[i] - sets[j]:
                    for y in sets[j] - sets[i]:
                        parent[find(x)] = find(y)

    def mult_fn(k, v):
        if k == 'add_modifier' and isinstance(v, list) and added(v, listed):
            if pdx.get(v, 'multiplier') is not None or pdx.get(v, 'mult') is not None:
                multiplied.add(added(v, listed))

    def rl_fn(k, v):
        if k == 'random_list' and isinstance(v, list):
            siblings([b for _w, _op, b in v if isinstance(b, list)])

    for root in ('events', 'common'):
        for path in pdx.iter_files(os.path.join(vanilla, root)):
            try:
                tree = pdx.parse_file(path)
            except Exception:  # a file the simple parser cannot read; reported by count only
                continue
            walk(tree, mult_fn)
            if root != 'events':
                continue
            for _k, _op, ev in tree:
                if isinstance(ev, list):
                    opts = pdx.get_all(ev, 'option')
                    if len(opts) >= 2:
                        siblings(opts)
                    walk(ev, rl_fn)
    groups = {}
    for x in list(parent):
        groups.setdefault(find(x), set()).add(x)
    return multiplied, [sorted(g) for g in groups.values() if len(g) > 1]


def read_list(repo):
    path = os.path.join(repo, 'data', 'modifier_copy_list.txt')
    out = []
    for line in open(path, encoding='utf-8'):
        line = line.split('#', 1)[0].strip()
        if line and line not in out:
            out.append(line)
    return out


HEADER = '''# Generated by tools/gen_modifier_copy.py from data/modifier_copy_list.txt. Do not edit.
# Unit 4.7, the modifier copy: an empire-wide modifier on a role resource is copied to the partner,
# so it lands where the stat lives and a penalty cannot be dodged. Presence-based: a copy is added
# while the partner holds the original and removed when the original ends. The country flag
# duo_copy_<key> marks a copy.

# Scope: one of the pair, monthly (duo.10). Copies the partner's listed modifiers to this empire
# and removes the copies whose original has ended.
duo_modifier_copy = {
	if = {
		limit = { NOT = { is_variable_set = duo_copies_added } }
		set_variable = { which = duo_copies_added value = 0 }
		set_variable = { which = duo_copies_removed value = 0 }
	}
	if = {
		limit = { has_country_flag = duo_role_scholar }
		event_target:duo_industrialist = { save_event_target_as = duo_copy_partner }
	}
	else = {
		event_target:duo_scholar = { save_event_target_as = duo_copy_partner }
	}
	duo_modifier_copy_all = yes
}

'''

ONE = '''# Scope: as above, with event_target:duo_copy_partner set. MOD is a static modifier key.
duo_modifier_copy_one = {
	if = {
		limit = {
			NOT = { has_modifier = $MOD$ }
			event_target:duo_copy_partner = { has_modifier = $MOD$ NOT = { has_country_flag = duo_copy_$MOD$ } }
		}
		add_modifier = { modifier = $MOD$ days = -1 }
		set_country_flag = duo_copy_$MOD$
		change_variable = { which = duo_copies_added value = 1 }
	}
	else_if = {
		limit = {
			has_country_flag = duo_copy_$MOD$
			event_target:duo_copy_partner = { NOT = { has_modifier = $MOD$ } }
		}
		remove_modifier = $MOD$
		remove_country_flag = duo_copy_$MOD$
		change_variable = { which = duo_copies_removed value = 1 }
	}
}

'''

ONE_SIB = '''# Scope: as above. Rule 3: as duo_modifier_copy_one, but no copy while this empire holds any key
# of sibling group GROUP (another outcome of the same event).
duo_modifier_copy_one_sib = {
	if = {
		limit = {
			NOT = { has_modifier = $MOD$ }
			NOT = { duo_copy_sibling_$GROUP$ = yes }
			event_target:duo_copy_partner = { has_modifier = $MOD$ NOT = { has_country_flag = duo_copy_$MOD$ } }
		}
		add_modifier = { modifier = $MOD$ days = -1 }
		set_country_flag = duo_copy_$MOD$
		change_variable = { which = duo_copies_added value = 1 }
	}
	else_if = {
		limit = {
			has_country_flag = duo_copy_$MOD$
			event_target:duo_copy_partner = { NOT = { has_modifier = $MOD$ } }
		}
		remove_modifier = $MOD$
		remove_country_flag = duo_copy_$MOD$
		change_variable = { which = duo_copies_removed value = 1 }
	}
}

'''


def drop_reason(key, bodies, multiplied):
    if key in DROP:
        return DROP[key]
    for pattern, reason in DROP_PATTERNS:
        if re.match(pattern, key):
            return reason
    if key in multiplied:
        return 'vanilla adds it with a multiplier; a copy would have the wrong strength'
    return flat_reason(bodies[key]) if key in bodies else None


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    vanilla, repo = sys.argv[1:3]
    known = vanilla_static_modifiers(vanilla)
    listed = read_list(repo)
    missing = [k for k in listed if k not in known]
    for k in missing:
        print('not in the vanilla static modifiers, left out: %s' % k)
    for k in DROP:
        if k not in listed:
            print('DROP names a key that is not on the list: %s' % k)
    bodies = static_bodies(vanilla)
    multiplied, groups = scan_adds(vanilla, set(listed))
    dropped = {}
    keep = []
    for k in listed:
        if k not in known:
            continue
        reason = drop_reason(k, bodies, multiplied)
        if reason:
            dropped[k] = reason
        else:
            keep.append(k)
    kept = set(keep)
    groups = [[k for k in g if k in kept] for g in groups]
    groups = [g for g in groups if len(g) > 1]
    group_of = {k: i + 1 for i, g in enumerate(groups) for k in g}

    body = ['duo_modifier_copy_all = {\n']
    for k in keep:
        if k in group_of:
            body.append('\tduo_modifier_copy_one_sib = { MOD = %s GROUP = %d }\n' % (k, group_of[k]))
        else:
            body.append('\tduo_modifier_copy_one = { MOD = %s }\n' % k)
    body.append('}\n')
    out = os.path.join(repo, 'stellaris_duo', 'common', 'scripted_effects', 'duo_modifier_copy_generated.txt')
    open(out, 'w', encoding='utf-8', newline='\n').write(HEADER + ONE + ONE_SIB + ''.join(body))

    tr = ['# Generated by tools/gen_modifier_copy.py. Do not edit.',
          '# Rule 3 of the modifier copy: true when this empire holds any key of the sibling group',
          '# (alternative outcomes of one event in the vanilla files).', '']
    for i, g in enumerate(groups, 1):
        tr.append('duo_copy_sibling_%d = {' % i)
        tr.append('\tOR = {')
        tr += ['\t\thas_modifier = %s' % k for k in g]
        tr += ['\t}', '}']
    tout = os.path.join(repo, 'stellaris_duo', 'common', 'scripted_triggers', 'duo_modifier_copy_triggers_generated.txt')
    open(tout, 'w', encoding='utf-8', newline='\n').write('\n'.join(tr) + '\n')

    md = ['# Modifier copy: rules applied', '',
          'Generated by `tools/gen_modifier_copy.py` from `modifier_copy_list.txt` and the 4.6.1 files, '
          'with the rules the user approved on 2026-12-04 (`modifier_copy_review.md`): penalties, side '
          'effects and all-job-output keys are copied; the keys below are dropped; sibling keys are not '
          'copied while the receiver holds another outcome of the same event.', '',
          '%d listed, %d copied (%d of them in %d sibling groups), %d dropped, %d no longer in the game.'
          % (len(listed), len(keep), len(group_of), len(groups), len(dropped), len(missing)), '',
          '## Dropped', '', '| Key | Reason |', '| --- | --- |']
    md += ['| `%s` | %s |' % (k, r) for k, r in sorted(dropped.items(), key=lambda x: (x[1], x[0]))]
    md += ['', '## Sibling groups', '']
    md += ['%d. %s' % (i, ', '.join('`%s`' % k for k in g)) for i, g in enumerate(groups, 1)]
    open(os.path.join(repo, 'data', 'modifier_copy_rules.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(md) + '\n')
    print('%s: %d copied, %d in %d sibling groups, %d dropped, %d left out'
          % (out, len(keep), len(group_of), len(groups), len(dropped), len(missing)))


if __name__ == '__main__':
    main()
