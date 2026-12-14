"""Independent re-implementation of the Farkas check (does not call system.check_farkas).
For y (row multipliers) and the master rows lo_i <= a_i.v <= hi_i with box bounds l_j <= v_j <= u_j:
  every feasible v gives  sum_i y_i a_i.v >= sum_{y_i>0} y_i lo_i + sum_{y_i<0} y_i hi_i  =: LB
  and                     sum_i y_i a_i.v = sum_j z_j v_j <= sum_{z_j>0} z_j u_j + sum_{z_j<0} z_j l_j =: UB,
so LB > UB means no feasible v. Also re-derives the shifted certificate from delta."""
import sys, os, json
from fractions import Fraction as F
L = int(sys.argv[1]); cj = json.load(open(sys.argv[2])); sys.argv = [sys.argv[0], str(L), 'indep']
import exact_dw4 as E
cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cj['cols']]
cols = [(x, {k: p.get(k, 0) for k in E.KS[x]}) for x, p in cols]
msys, link = E.master(cols)
y = {int(i): F(v) for i, v in cj['y'].items()}
for x, d in cj['delta'].items(): y[link[(int(x), 'N')]] = y.get(link[(int(x), 'N')], F(0)) + F(d)
rows, V = msys['rows'], msys['vars']
LB = F(0); z = {}
for i, yi in y.items():
    if yi == 0: continue
    co, lo, hi, lab = rows[i]
    b = lo if yi > 0 else hi
    assert b is not None, ('multiplier on a missing side', lab)
    LB += yi * F(b)
    for j, c in co.items(): z[j] = z.get(j, F(0)) + yi * c
UB = sum((zj * F(V[j][2]) if zj > 0 else zj * F(V[j][1])) for j, zj in z.items() if zj != 0)
print(f'L={L}: rows {len(rows)}, vars {len(V)}, LB - UB = {LB - UB} ->', 'INFEASIBLE (certificate valid)' if LB > UB else 'NOT a certificate')
