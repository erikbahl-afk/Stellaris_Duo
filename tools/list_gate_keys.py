"""Survey: which condition keys appear in technology gates, and how often.

Usage: python -I tools/list_gate_keys.py <ref_root>
"""
import collections
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdx
import techgates

root = sys.argv[1]
res = pdx.InlineResolver(root)
trig = techgates.load_scripted_triggers(root, res)
techs = techgates.load_techs(root, res)
pot = collections.Counter()
zero = collections.Counter()
for key, (blk, _f) in techs.items():
    p = pdx.get(blk, 'potential')
    if isinstance(p, list):
        for a in techgates.atoms(p, trig):
            pot[a[0]] += 1
    for m in techgates.zero_weight_modifiers(blk):
        for a in techgates.atoms(m, trig):
            zero[a[0]] += 1
print('techs', len(techs), 'scripted_triggers', len(trig))
print('--- potential keys')
for k, n in pot.most_common():
    print(n, k)
print('--- zero-weight keys')
for k, n in zero.most_common():
    print(n, k)
