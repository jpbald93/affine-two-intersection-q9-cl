#!/usr/bin/env python3
"""Self-contained check of Theorem 7.3 on the independent master.

Needs only: this directory (indep_master.py), the certificate cert_indep_*.json, and the 22
per-solid bound files bounds_q9_x*_n*.json. No CL8 code, no solver, rational arithmetic only.

usage: python3 verify_indep.py 287820 [bounds_dir]
"""
import sys, os, json, glob
from fractions import Fraction as F
import indep_master as im

def profiles(V, rows, C, S):
    for j in range(10):
        target = int(C) + 9 * j
        profs = []
        def rec(i, left, s, cur):
            if i == len(S) - 1:
                if s + left * S[i] == target:
                    profs.append(tuple(cur + [left]))
                return
            for c in range(left + 1):
                if s + c * S[i] > target: break
                rec(i + 1, left - c, s + c * S[i], cur + [c])
        rec(0, 10, 0, [])
        ok = [p for p in profs if all(not c or V.get(f'e{x}_{j}', (0, 0))[1] != 0 for x, c in zip(S, p))]
        names = []
        for p in ok:
            nm = f'y{j}_' + '.'.join(map(str, p)); V[nm] = (0, 10 ** 12); names.append((nm, p))
        rows.append((f'P_M{j}', {nm: F(1) for nm, _ in names} | {f'M{j}': F(-1)}, F(0), F(0)))
        for xi, x in enumerate(S):
            if f'e{x}_{j}' not in V: continue
            co = {nm: F(p[xi]) for nm, p in names if p[xi]}; co[f'e{x}_{j}'] = F(-1)
            rows.append((f'P_e{x}_{j}', co, F(0), F(0)))
    return V, rows

def master(V, rows, cols):
    lam = []
    for i, (x, p) in enumerate(cols):
        nm = f'lam{i}'; V[nm] = (0, V[f'N{x}'][1]); lam.append((nm, x, p))
    for x in sorted({x for x, _ in cols}):
        for k in sorted(k for k in range(-9, 12) if 0 <= 10 * k + x <= 91):
            co = {f'a{k}_{x}': F(1)}
            for nm, xx, p in lam:
                if xx == x and p.get(k, 0): co[nm] = F(-p[k])
            rows.append((f'link_a{k}_{x}', co, F(0), F(0)))
        co = {f'N{x}': F(1)} | {nm: F(-1) for nm, xx, p in lam if xx == x}
        rows.append((f'link_N{x}', co, F(0), F(0)))
    return V, rows

if __name__ == '__main__':
    L = int(sys.argv[1])
    here = os.path.dirname(os.path.abspath(__file__))
    bdir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, 'bounds')
    cert = json.load(open(os.path.join(here, f'cert_indep_{L}.json')))
    S = sorted(cert['S'])
    BND = {}
    for x in S:
        fn = os.path.join(bdir, f'bounds_q9_x{x}_n{x % 10}.json')
        if not os.path.exists(fn): continue
        d = json.load(open(fn)); o = {}
        for key, (lo, hi) in d['bounds'].items():
            t, v = key.strip('()').split(', '); o[(t.strip("'"), int(v))] = (lo, hi)
        BND[x] = o
    cols_ref = json.load(open(os.path.join(here, f'cols_{L}.json')))
    cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cols_ref]
    V, rows = im.build(9, 0, L, S, bounds=BND)
    V, rows = profiles(V, rows, F(L, 820), S)
    V, rows, = master(V, rows, cols)
    bylab = {}
    for lab, co, lo, hi in rows: bylab[lab] = (co, lo, hi)
    y = {k: F(v) for k, v in cert['y'].items() if F(v) != 0}
    LB = F(0); z = {}
    for lab, yv in y.items():
        co, lo, hi = bylab[lab]
        b = lo if yv > 0 else hi
        if b is None: print(f'row {lab} has no bound on the side y needs'); sys.exit(2)
        LB += yv * b
        for nm, c in co.items(): z[nm] = z.get(nm, F(0)) + yv * c
    UB = F(0)
    for nm, zj in z.items():
        if zj == 0: continue
        lo, hi = V[nm]
        UB += zj * (hi if zj > 0 else lo)
    print(f'L = {L}: master {len(rows)} rows, {len(V)} unknowns, {sum(1 for v in y.values())} multipliers')
    print(f'  LB - UB = {LB - UB} ->', 'INFEASIBLE (certificate valid)' if LB > UB else 'NOT CERTIFIED')
    sys.exit(0 if LB > UB else 1)
