"""Positive control at q = 9 for the master construction: the trivial classes Star(P) (r=0, L=820) and the complement
of Line(H) (r=0, L=597780) of PG(4,9). Their counts (n_k, N_x, M_j, a_kx, e_xj, b_kj and the plane-profile variables
y_{j,p}) are computed by hand from the geometry and must satisfy every row of system.build (+ bounds_ext + plane profiles)."""
import sys, re
import os; sys.path.insert(0, os.environ.get('CLQ', '/home/claude/clq')); sys.path.insert(0, os.environ.get('P92', '/home/claude/p92'))
from fractions import Fraction as F
import pg4_classify as pc, system, bounds_ext, ext
q = 9; r = 0
X = pc.feasible_list(q, 'pg3test:40+41+26+30+32+36+37')
S = sorted(set(x for x in X if r in pc.residues(q, x)) | set(pc.trivial_types(q, r)))
kmin, kmax = pc.krange(q, r, S)
def check(L, vals, prof):
    sm = system.build(q, r, S, kmin, kmax, L, force_nontrivial=False)
    sm = bounds_ext.extend(sm); sm = ext.add_profiles(sm, L // 820)
    names = [v[0] for v in sm['vars']]; idx = {nm: i for i, nm in enumerate(names)}
    missing = [nm for nm in list(vals) + list(prof) if nm not in idx]
    if missing: print('  MISSING variables', missing); return False
    v = [F(0)]*len(names)
    for nm, val in list(vals.items()) + list(prof.items()): v[idx[nm]] = F(val)
    bad = 0
    for j, (nm, lo, hi) in enumerate(sm['vars']):
        if not (lo <= v[j] <= hi): bad += 1; print('  bound violated', nm, v[j], lo, hi)
    for co, lo, hi, lab in sm['rows']:
        s = sum(c*v[j] for j, c in co.items())
        if (lo is not None and s < lo) or (hi is not None and s > hi):
            bad += 1
            if bad < 10: print('  row violated', lab, s, lo, hi)
    print(f'  L={L}: {len(sm["rows"])} rows, {len(names)} vars, violations {bad}')
    return bad == 0
def pname(j, p):  # profile variable name: y{j}_counts over S in order
    return f'y{j}_' + '.'.join(str(p.count(x)) for x in S)
# Star(P): P index 9, others 0; solids through P x=1 (820), others x=0 (6561); planes through P j=1 (7462), others j=0
star = {'n9': 1, 'n0': 7380, 'N1': 820, 'N0': 6561, 'M1': 7462, 'M0': 605242 - 7462,
        'a9_1': 820, 'a0_1': 820*819, 'a0_0': 6561*820,
        'e1_1': 820*91, 'e1_0': 820*729, 'e0_0': 6561*820,
        'b9_1': 7462, 'b0_1': 7380*91, 'b0_0': 7380*(7462 - 91)}
star_prof = {pname(1, [1]*10): 7462, pname(0, [1] + [0]*9): 605242 - 7462}
# complement of Line(H): index 0 on H, 1 off H; H has x=0, other solids x=81; planes in H j=0, others j=9
cl = {'n0': 820, 'n1': 6561, 'N0': 1, 'N81': 7380, 'M0': 820, 'M9': 605242 - 820,
      'a0_0': 820, 'a0_81': 7380*91, 'a1_81': 7380*729,
      'e0_0': 820, 'e81_0': 7380, 'e81_9': 7380*819,
      'b0_0': 820*91, 'b0_9': 820*7371, 'b1_9': 6561*7462}
cl_prof = {pname(0, [0] + [81]*9): 820, pname(9, [81]*10): 605242 - 820}
# name format check
sm0 = system.build(q, r, S, kmin, kmax, 820, force_nontrivial=False)
print('sample names:', [v[0] for v in sm0['vars'] if v[0][0] in 'abe'][:6])
ok1 = check(820, star, star_prof); ok2 = check(597780, cl, cl_prof)
print('VERDICT', 'POSITIVE CONTROL PASSED' if ok1 and ok2 else 'FAILED')
