"""Stand-alone check of a DW infeasibility certificate (no SoPlex needed).
usage: env NOEXT=1 MP=0 MB=0 G=0 PSR=0 EXTRA=0 BC=0 python3 verify_cert.py L cert.json
cert.json: {"L":..., "cols": [[x, {k: p_k}], ...], "y": {row: "num/den"}, "delta": {x: "num/den"}}
1. rebuilds the master (small system [CL8] + bounds + plane profiles + one variable per listed solid type + link rows)
2. checks the shifted Farkas certificate exactly (rational arithmetic): LB > UB
3. for every x in DWX, proves with CP-SAT that every valid solid type tau satisfies sum_k y_k p_k + y_N >= -delta_x,
   i.e. no column outside the list can repair the certificate."""
import sys, os, json
os.environ.setdefault('EXTRA', '0'); os.environ.setdefault('BC', '0')
from fractions import Fraction as F
sys.argv_ = list(sys.argv); L = int(sys.argv[1]); cj = json.load(open(sys.argv[2]))
sys.argv = [sys.argv[0], str(L), 'verify']
import exact_dw4 as E
cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cj['cols']]
y = {int(i): F(v) for i, v in cj['y'].items()}; delta = {int(x): F(v) for x, v in cj['delta'].items()}
cols = [(x, {k: p.get(k, 0) for k in E.KS[x]}) for x, p in cols]
assert all(set(p) <= set(E.KS[x]) for x, p in cols)
msys, link = E.master(cols)
ok1, m1 = E.system.check_farkas(msys, y)
y2 = dict(y)
for x in E.DWX: y2[link[(x, 'N')]] = y2.get(link[(x, 'N')], F(0)) + delta[x]
ok2, m2 = E.system.check_farkas(msys, y2)
print('rows', len(msys['rows']), 'vars', len(msys['vars']), 'columns', len(cols))
print('Farkas (unshifted)', ok1, float(m1), ' shifted', ok2, float(m2))
allok = ok2
for x in E.DWX:
    f, msg = E.price(x, y, link, cols, delta[x])
    good = (msg.startswith('ok') or msg in ('no types', 'done')) and not f
    print(f'  pricing x={x}: {msg}; violators {len(f)}', 'OK' if good else 'FAIL'); allok &= good
print('VERDICT', 'CERTIFIED INFEASIBLE' if allok else 'NOT CERTIFIED', f'(r=0, L={L})')
