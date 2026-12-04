"""Measure how evenly a galaxy's starting empires are spaced, from Stellaris save files.

Usage: python -I tools/spacing_stats.py <save.sav> [<save.sav> ...] [--csv out.csv] [--detail]

For each save it reads the systems (position, hyperlanes, flags, initializer) and finds the
home systems: regular empires (flag `empire_home_system`, without nomadic empires, whose
initializer names contain "nomad"), fallen empires (initializer `fallen_<n>` or
`fallen_machine`) and marauders (flag `marauder_capital_<n>`). Then it reports:

- nearest-neighbour straight-line distance between regular homes (min, mean, max);
- claimable space: every system goes to the nearest regular home by hyperlane jumps
  (fallen empire and marauder systems block nothing here); systems per empire, min/max and
  the ratio max/min;
- the jump distance from each fallen empire and marauder home to the nearest regular home.

Only derived numbers are printed; nothing from the save is copied out.
"""
import collections
import math
import re
import statistics
import sys
import zipfile


def read_gamestate(path):
    with zipfile.ZipFile(path) as z:
        return z.read('gamestate').decode('utf-8', 'replace')


def top_block(g, key):
    i = g.find('\n' + key + '=\n{')
    if i < 0:
        return ''
    j = g.find('\n}', i + 1)
    return g[i:j]


ENTRY = re.compile(r'\n\t(\d+)=\n\t\{(.*?)\n\t\}', re.S)
COORD = re.compile(r'coordinate=\s*\{\s*x=(-?[\d.]+)\s*y=(-?[\d.]+)')
TO = re.compile(r'\bto=(\d+)')
FLAGS = re.compile(r'\n\t\tflags=\s*\{(.*?)\n\t\t\}', re.S)
INIT = re.compile(r'\n\t\tinitializer="([^"]+)"')
HYPER = re.compile(r'\n\t\thyperlane=\s*\{(.*?)\n\t\t\}', re.S)


def systems(g):
    out = {}
    for m in ENTRY.finditer(top_block(g, 'galactic_object')):
        sid, body = int(m.group(1)), m.group(2)
        c = COORD.search(body)
        h = HYPER.search(body)
        f = FLAGS.search(body)
        ini = INIT.search(body)
        out[sid] = {
            'x': float(c.group(1)), 'y': float(c.group(2)),
            'lanes': [int(t) for t in TO.findall(h.group(1))] if h else [],
            'flags': set(re.findall(r'(\w+)=\d+', f.group(1))) if f else set(),
            'init': ini.group(1) if ini else '',
        }
    return out


def galaxy_info(g):
    b = top_block(g, 'galaxy')
    shape = re.search(r'\n\tshape="?([\w]+)', b)
    tmpl = re.search(r'\n\ttemplate="?([\w]+)', b)
    clustered = re.search(r'\n\t(player_locations|clustered)=("?[\w]+"?)', b)
    return (shape.group(1) if shape else '?', tmpl.group(1) if tmpl else '?',
            clustered.group(0).strip() if clustered else '?')


def bfs(sys_, sources):
    """Multi-source BFS by jumps; returns {system: (dist, owner)}; ties keep the first owner."""
    best = {}
    q = collections.deque()
    for s in sources:
        best[s] = (0, s)
        q.append(s)
    while q:
        s = q.popleft()
        d, o = best[s]
        for t in sys_[s]['lanes']:
            if t in sys_ and t not in best:
                best[t] = (d + 1, o)
                q.append(t)
    return best


def jumps_from(sys_, start):
    dist = {start: 0}
    q = collections.deque([start])
    while q:
        s = q.popleft()
        for t in sys_[s]['lanes']:
            if t in sys_ and t not in dist:
                dist[t] = dist[s] + 1
                q.append(t)
    return dist


def analyse(path):
    g = read_gamestate(path)
    S = systems(g)
    # fallen empire homes: initializers fallen_<n> or fallen_machine (their colonies, orbitals and
    # holy worlds use fallen_col_*, fallen_orbitals_*, fallen_holy_* and the like)
    fe = [s for s, v in S.items() if re.match(r'fallen_(\d+|machine)$', v['init'])]
    # nomadic empires (4.x) start in a home system too, but claim little space; counted apart
    nomads = [s for s, v in S.items() if 'empire_home_system' in v['flags'] and 'nomad' in v['init']]
    homes = [s for s, v in S.items() if 'empire_home_system' in v['flags'] and s not in fe and s not in nomads]
    mar = [s for s, v in S.items() if any(f.startswith('marauder_capital') for f in v['flags'])]
    shape, tmpl, place = galaxy_info(g)
    res = {'save': path.replace('\\', '/').split('/')[-1], 'systems': len(S), 'shape': shape,
           'template': tmpl, 'placement': place, 'regular': len(homes), 'nomads': len(nomads), 'fallen': len(fe),
           'marauders': len(mar), 'fe_sys': fe, 'mar_sys': mar}
    if len(homes) < 2:
        return res
    nn = []
    for a in homes:
        nn.append(min(math.hypot(S[a]['x'] - S[b]['x'], S[a]['y'] - S[b]['y']) for b in homes if b != a))
    res['nn_min'], res['nn_mean'], res['nn_max'] = min(nn), statistics.mean(nn), max(nn)
    res['nn_cv'] = statistics.pstdev(nn) / statistics.mean(nn)
    own = bfs(S, homes)
    count = collections.Counter(o for _, o in own.values())
    sizes = [count.get(h, 0) for h in homes]
    res['space_min'], res['space_max'] = min(sizes), max(sizes)
    res['space_ratio'] = max(sizes) / max(1, min(sizes))
    res['space_cv'] = statistics.pstdev(sizes) / statistics.mean(sizes)
    for label, group in (('fe', fe), ('mar', mar)):
        js = []
        for s in group:
            d = jumps_from(S, s)
            js.append(min(d.get(h, 999) for h in homes))
        res[label + '_jumps'] = js
    # straight-line share: every system goes to the nearest regular home as the crow flies
    eu = collections.Counter()
    for s, v in S.items():
        eu[min(homes, key=lambda h: (S[h]['x'] - v['x']) ** 2 + (S[h]['y'] - v['y']) ** 2)] += 1
    esizes = [eu.get(h, 0) for h in homes]
    res['eu_min'], res['eu_max'] = min(esizes), max(esizes)
    res['eu_cv'] = statistics.pstdev(esizes) / statistics.mean(esizes)
    # radius of each home from the galaxy centre, to see rim/core bias
    res['home_r'] = sorted(round(math.hypot(S[h]['x'], S[h]['y'])) for h in homes)
    res['detail'] = [(h, round(math.hypot(S[h]['x'], S[h]['y'])), round(nn[i]), sizes[i], esizes[i], len(S[h]['lanes']))
                     for i, h in enumerate(homes)]
    return res


def main(argv):
    csv = None
    if '--csv' in argv:
        k = argv.index('--csv')
        csv = argv[k + 1]
        argv = argv[:k] + argv[k + 2:]
    rows = [analyse(p) for p in argv if p != '--detail']
    keys = ['save', 'systems', 'shape', 'placement', 'regular', 'nomads', 'fallen', 'marauders',
            'nn_min', 'nn_mean', 'nn_max', 'nn_cv', 'space_min', 'space_max', 'space_ratio',
            'space_cv', 'eu_min', 'eu_max', 'eu_cv', 'fe_jumps', 'mar_jumps', 'home_r']
    detail = '--detail' in argv
    for r in rows:
        print(' '.join('%s=%s' % (k, (round(r[k], 2) if isinstance(r.get(k), float) else r.get(k)))
                       for k in keys if k in r))
        if detail and 'detail' in r:
            print('  home (system, radius, nearest home, systems by jumps, systems by distance, lanes):', r['detail'])
            print('  fallen empire capitals:', r['fe_sys'], 'marauder capitals:', r['mar_sys'])
    num = [r for r in rows if 'nn_cv' in r]
    if num:
        print('SUMMARY n=%d nn_min_mean=%.1f nn_cv_mean=%.3f space_ratio_mean=%.2f space_cv_mean=%.3f eu_cv_mean=%.3f' % (
            len(num), statistics.mean(r['nn_min'] for r in num), statistics.mean(r['nn_cv'] for r in num),
            statistics.mean(r['space_ratio'] for r in num), statistics.mean(r['space_cv'] for r in num),
            statistics.mean(r['eu_cv'] for r in num)))
    if csv:
        with open(csv, 'w', encoding='utf-8') as f:
            f.write(','.join(keys) + '\n')
            for r in rows:
                f.write(','.join('"%s"' % r.get(k, '') for k in keys) + '\n')


if __name__ == '__main__':
    main(sys.argv[1:])
