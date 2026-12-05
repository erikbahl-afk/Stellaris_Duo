"""Generate the job table and the per-role job lists (hook check unit 0.6).

For every job in common/pop_jobs: its economic category, base output and upkeep (produces/upkeep blocks
without a trigger), triggered output (job swaps and conditional lines, listed separately), and whether a
regular, hive or machine empire can fill it (its `possible` block evaluated per broad type, with
situation conditions counted as satisfied).

Roles, from DESIGN.md:
  Industrialist: energy, minerals, food, alloys, refined motes/gases/crystals
  Scholar:       physics/society/engineering research, unity, consumer goods
  Trade belongs to neither role (decided 2026-12-04) and counts as neutral.
  Rare resources made without a minerals upkeep count as extraction, which pays full in either empire
  (round 7); made with a minerals upkeep they count as refining, which is Industrialist work.
  Everything else (influence, zro, dark matter, living metal, nanites, ...) is neutral.

Output: data/jobs.csv and data/jobs_by_role.md (derived facts only).
Usage: python -I tools/gen_jobs.py <ref_root> <out_dir>
"""
import collections
import csv
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdx
import techgates
from gen_bound_techs import Evaluator, PROFILES

IND = {'energy', 'minerals', 'food', 'alloys'}
RARE = {'volatile_motes', 'exotic_gases', 'rare_crystals'}
SCH = {'physics_research', 'society_research', 'engineering_research', 'unity', 'consumer_goods'}


def amounts(block, variables):
    out = {}
    for k, _op, v in block:
        if k in (None, 'trigger', 'category', 'mult') or isinstance(v, list):
            continue
        n = pdx.resolve_number(v, variables)
        out[k] = n if n is not None else v
    return out


def read_resources(res, variables):
    base_p, base_u, trig_p, trig_u = {}, {}, [], []
    cat = pdx.get(res, 'category', '')
    for k, _op, v in res:
        if k not in ('produces', 'upkeep') or not isinstance(v, list):
            continue
        a = amounts(v, variables)
        if pdx.get(v, 'trigger') is not None:
            (trig_p if k == 'produces' else trig_u).append(a)
        else:
            tgt = base_p if k == 'produces' else base_u
            for r, n in a.items():
                if isinstance(n, float):
                    tgt[r] = tgt.get(r, 0) + n
                else:
                    tgt[r] = n
    return cat, base_p, base_u, trig_p, trig_u


def role_of(produces, upkeep):
    parts = set()
    for r, n in produces.items():
        if isinstance(n, float) and n <= 0:
            continue
        if r in IND:
            parts.add('industrialist')
        elif r in SCH:
            parts.add('scholar')
        elif r in RARE:
            parts.add('industrialist (refining)' if 'minerals' in upkeep else 'neutral (extraction)')
        else:
            parts.add('neutral')
    real = parts - {'neutral', 'neutral (extraction)'}
    if not parts:
        return 'no output'
    if len({p.split(' ')[0] for p in real}) > 1:
        return 'mixed'
    if real:
        return sorted(real)[0]
    return sorted(parts)[0]


def fmt(d):
    return ' '.join(f'{k} {v:g}' if isinstance(v, float) else f'{k} {v}' for k, v in sorted(d.items()))


def main():
    root, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    resolver = pdx.InlineResolver(root)
    trig = techgates.load_scripted_triggers(root, resolver)
    variables = pdx.load_scripted_variables(root)
    folder = os.path.join(root, 'common', 'pop_jobs')
    rows = []
    for path in pdx.iter_files(folder):
        fname = os.path.basename(path)
        block = pdx.parse_file(path)
        fvars = dict(variables)
        fvars.update(pdx.local_variables(block))
        for key, _op, job in block:
            if not isinstance(key, str) or key.startswith('@') or not isinstance(job, list):
                continue
            job = resolver.resolve(job)
            res = pdx.get(job, 'resources')
            if not isinstance(res, list):
                cat, bp, bu, tp, tu = '', {}, {}, [], []
            else:
                cat, bp, bu, tp, tu = read_resources(res, fvars)
            possible = pdx.get(job, 'possible')
            avail = {}
            for prof in PROFILES:
                if isinstance(possible, list):
                    avail[prof] = Evaluator(trig, prof, 'potential').run(possible, True)
                else:
                    avail[prof] = True
            if bp:
                role = role_of(bp, bu)
            elif tp:
                # no untriggered output: the job's variants decide (union of their outputs and upkeeps)
                up, uu = {}, dict(bu)
                for t in tp:
                    for r, n in t.items():
                        if isinstance(n, float) and n > 0:
                            up[r] = max(up.get(r, 0), n)
                for t in tu:
                    uu.update(t)
                role = role_of(up, uu)
                role = role + ' (variants)' if role != 'no output' else role
            else:
                role = 'no output'
            rows.append({
                'job': key, 'file': fname, 'pop_category': pdx.get(job, 'category', ''), 'econ_category': cat,
                'base_produces': bp, 'base_upkeep': bu, 'triggered_produces': tp, 'triggered_upkeep': tu,
                'role': role, 'avail': avail,
                'tags': ' '.join(e[2] for e in (pdx.get(job, 'tags') or []) if isinstance(e[2], str)),
            })

    with open(os.path.join(out, 'jobs.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['job', 'role', 'pop_category', 'econ_category', 'base_produces', 'base_upkeep',
                    'triggered_produces', 'triggered_upkeep', 'regular', 'hive', 'machine', 'tags', 'file'])
        for r in sorted(rows, key=lambda r: r['job']):
            w.writerow([r['job'], r['role'], r['pop_category'], r['econ_category'], fmt(r['base_produces']),
                        fmt(r['base_upkeep']), ' | '.join(fmt(t) for t in r['triggered_produces']),
                        ' | '.join(fmt(t) for t in r['triggered_upkeep']),
                        *('yes' if r['avail'][p] else 'no' for p in PROFILES), r['tags'], r['file']])

    with open(os.path.join(out, 'jobs_by_role.md'), 'w', encoding='utf-8') as f:
        f.write('# Jobs by role: lists for veto\n\n')
        f.write('Generated by `tools/gen_jobs.py` from the 4.6.1 files; the full table is `jobs.csv`. '
                'The role comes from each job\'s base output (lines without a trigger). Job swaps and '
                'conditional output are in the table, not here. "Mixed" jobs make resources of both roles; '
                'the penalty works per resource, so only the out-of-role part is cut. Ruler jobs that make '
                'unity in the Industrialist are exempt (round 6).\n\n')
        for prof in PROFILES:
            f.write(f'## {prof.capitalize()} pair\n\n')
            groups = collections.defaultdict(list)
            for r in rows:
                if r['avail'][prof]:
                    groups[r['role']].append(r)
            f.write('| Role | Jobs |\n| --- | --- |\n')
            for role in ('industrialist', 'industrialist (refining)', 'scholar', 'mixed', 'neutral (extraction)',
                         'neutral', 'no output'):
                js = sorted(groups.get(role, []) + groups.get(role + ' (variants)', []), key=lambda r: r['job'])
                if js:
                    f.write(f"| {role} ({len(js)}) | {', '.join(j['job'] for j in js)} |\n")
            f.write('\n')
        f.write('## Mixed jobs and what they make\n\n| Job | Base output | Base upkeep |\n| --- | --- | --- |\n')
        for r in sorted(rows, key=lambda r: r['job']):
            if r['role'].startswith('mixed'):
                f.write(f"| `{r['job']}` | {fmt(r['base_produces'])} | {fmt(r['base_upkeep'])} |\n")
    cnt = collections.Counter(r['role'] for r in rows)
    print(len(rows), dict(cnt))


if __name__ == '__main__':
    main()
