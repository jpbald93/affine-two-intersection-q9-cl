#!/usr/bin/env python3
"""Map a certificate of the notes (row indices of the reference builder) onto the independent
master of indep_master.py, row by row, and write {label: multiplier} for the independent checker.

usage: CLQ=... P92=... PI_BOUNDS=... python3 make_indep_cert.py L cert.json out.json
"""
import sys, os, json, glob
from fractions import Fraction as F
import indep_master as im
import indep_check as ic

L = int(sys.argv[1]); cert = sys.argv[2]; out = sys.argv[3]
cj = json.load(open(cert))
cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cj['cols']]
S = sorted(set(x for x, _ in cols) | {0, 1, 80, 81})
ic.SORTED = S
BND = {}
for x in S:
    fn = os.path.join(os.environ['PI_BOUNDS'], f'bounds_q9_x{x}_n{x % 10}.json')
    if not os.path.exists(fn): continue
    d = json.load(open(fn)); o = {}
    for key, (lo, hi) in d['bounds'].items():
        t, v = key.strip('()').split(', '); o[(t.strip("'"), int(v))] = (lo, hi)
    BND[x] = o
sys.path.insert(0, os.environ['CLQ']); sys.path.insert(0, os.environ['P92'])
import dw5, exact_dw4 as E
sm = dw5.build(0, L)
msys, link_ref = E.master(cols)
vnames = [v[0] for v in msys['vars']]
REF = [({vnames[j]: c for j, c in co.items()}, lo, hi) for co, lo, hi, lab in msys['rows']]
reflab = {}
for i, r in enumerate(msys['rows']):
    reflab.setdefault(r[3], []).append(i)
V, rows = im.build(9, 0, L, S, bounds=BND)
V, rows = ic.profiles(V, rows, F(L, 820))
V, rows, link = ic.master(V, rows, cols)
# my rows by canonical form -> label
lab_by_c = {}
for lab, co, lo, hi in rows:
    lab_by_c.setdefault(ic.canon(co, lo, hi), lab)
y = {int(i): F(v) for i, v in cj['y'].items()}
delta = {int(x): F(v) for x, v in cj['delta'].items()}
ys = dict(y)
for x, d in delta.items():
    i = reflab[f'link_N{x}'][0]
    ys[i] = ys.get(i, F(0)) + d
out_y = {}
for i, yi in ys.items():
    if yi == 0: continue
    co, lo, hi = REF[i]
    c = ic.canon(co, lo, hi)
    if c not in lab_by_c: raise SystemExit(f'ref row {i} not in my master')
    mco = dict((nm, v) for nm, v in c[0])
    lab = lab_by_c[c]
    # scalar: REF row = sc * my row
    mine = next(r for r in rows if r[0] == lab)
    nm0 = next(nm for nm in co if nm in mine[1])
    sc = F(co[nm0]) / F(mine[1][nm0])
    out_y[lab] = out_y.get(lab, F(0)) + yi * sc
json.dump({'L': L, 'S': S, 'y': {k: str(v) for k, v in out_y.items()}}, open(out, 'w'))
print('wrote', out, len(out_y), 'non-zero multipliers')
