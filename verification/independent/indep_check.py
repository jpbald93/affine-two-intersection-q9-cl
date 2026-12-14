#!/usr/bin/env python3
"""Independent Farkas check of the Theorem 5.1 certificates on the independently built master.

indep_master.build gives the small system (points, solids, planes) from the definitions; this
script adds the plane-profile rows (notes, Lemma 2.1) and the link rows (notes, 5.1) with its own
code, compares the row multiset with the reference builder's, and checks the shifted Farkas
inequality in rational arithmetic only.

usage: CLQ=... P92=... python3 indep_check.py L cert.json
"""
import sys, os, json
from fractions import Fraction as F
from math import gcd, lcm
import indep_master as im

def profiles(V, rows, C):
    """Lemma 2.1 (r = 0, q = 9): ten solid parameters through a plane of type j sum to C + 9j."""
    for j in range(10):
        target = int(C) + 9 * j
        S = SORTED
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
            nm = f'y{j}_' + '.'.join(map(str, p))
            V[nm] = (0, 10 ** 12); names.append((nm, p))
        rows.append((f'P_M{j}', {nm: F(1) for nm, _ in names} | {f'M{j}': F(-1)}, F(0), F(0)))
        for xi, x in enumerate(S):
            if f'e{x}_{j}' not in V: continue
            co = {nm: F(p[xi]) for nm, p in names if p[xi]}; co[f'e{x}_{j}'] = F(-1)
            rows.append((f'P_e{x}_{j}', co, F(0), F(0)))
    return V, rows

def master(V, rows, cols, r=0):
    link = {}
    lam = []
    for i, (x, p) in enumerate(cols):
        nm = f'lam{i}'
        V[nm] = (0, V[f'N{x}'][1]); lam.append((nm, x, p))
    for x in sorted({x for x, _ in cols}):
        ks = sorted(k for k in range(-9, 12) if 0 <= 10 * k - r + x <= 91)
        for k in ks:
            co = {f'a{k}_{x}': F(1)}
            for nm, xx, p in lam:
                if xx == x and p.get(k, 0): co[nm] = F(-p[k])
            rows.append((f'link_a{k}_{x}', co, F(0), F(0)))
            link[(x, k)] = f'link_a{k}_{x}'
        co = {f'N{x}': F(1)}
        for nm, xx, p in lam:
            if xx == x: co[nm] = F(-1)
        rows.append((f'link_N{x}', co, F(0), F(0)))
        link[(x, 'N')] = f'link_N{x}'
    return V, rows, link

def canon(co, lo, hi):
    items = sorted((nm, F(v)) for nm, v in co.items() if v != 0)
    if not items: return None
    L = 1
    for _, v in items: L = lcm(L, v.denominator)
    ints = [(nm, int(v * L)) for nm, v in items]
    g = 0
    for _, v in ints: g = gcd(g, abs(v))
    g = g or 1
    sgn = 1 if ints[0][1] > 0 else -1
    ints = [(nm, v * sgn // g) for nm, v in ints]
    sc = lambda t: None if t is None else F(t) * L * sgn / g
    return (tuple(ints), sc(lo), sc(hi))

if __name__ == '__main__':
    L = int(sys.argv[1]); cert = sys.argv[2]
    cj = json.load(open(cert))
    cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cj['cols']]
    S = sorted(set(x for x, _ in cols) | {0, 1, 80, 81})
    global SORTED; SORTED = S
    # reference master, built exactly as the certificate was produced
    sys.path.insert(0, os.environ['CLQ']); sys.path.insert(0, os.environ['P92'])
    import dw5, exact_dw4 as E
    sm = dw5.build(0, L)
    msys, link_ref = E.master(cols)
    vnames = [v[0] for v in msys['vars']]
    REF = [({vnames[j]: c for j, c in co.items()}, lo, hi) for co, lo, hi, lab in msys['rows']]
    # per-solid bounds from the published certified files (PI_BOUNDS)
    import glob
    BND = {}
    for x in S:
        fn = os.path.join(os.environ['PI_BOUNDS'], f'bounds_q9_x{x}_n{(x) % 10}.json')
        if not os.path.exists(fn): continue
        d = json.load(open(fn)); o = {}
        for key, (lo, hi) in d['bounds'].items():
            t, v = key.strip('()').split(', '); o[(t.strip("'"), int(v))] = (lo, hi)
        BND[x] = o
    # my build
    V, rows = im.build(9, 0, L, S, bounds=BND)
    V, rows = profiles(V, rows, F(L, 820))
    V, rows, link = master(V, rows, cols)
    mine = {}
    for lab, co, lo, hi in rows:
        c = canon(co, lo, hi); mine[c] = mine.get(c, 0) + 1
    theirs = {}
    for co, lo, hi in REF:
        c = canon(co, lo, hi); theirs[c] = theirs.get(c, 0) + 1
    print(f'L={L}: rows mine {sum(mine.values())}, reference {sum(theirs.values())}, '
          f'unknowns mine {len(V)}, reference {len(vnames)}')
    onlym = [k for k in mine if mine[k] > theirs.get(k, 0)]
    onlyt = [k for k in theirs if theirs[k] > mine.get(k, 0)]
    print('canonical rows only in mine:', len(onlym), '| only in reference:', len(onlyt))
    for k in onlyt[:3]: print('   ref-only x%d:' % theirs[k], str(k)[:200])
    for k in onlym[:3]: print('   mine-only x%d:' % mine[k], str(k)[:200])
    # multipliers by canonical row
    y = {int(i): F(v) for i, v in cj['y'].items()}
    delta = {int(x): F(v) for x, v in cj['delta'].items()}
    __import__('json')
    reflab = {}
    for i, (co, lo, hi) in enumerate(REF):
        reflab.setdefault(msys['rows'][i][3], []).append(i)
    ys = dict(y)
    for x, d in delta.items():
        i = reflab[f'link_N{x}'][0]
        ys[i] = ys.get(i, F(0)) + d
    # multiplier on MY row for reference row i: y_i * s, where REF row = s * my row (exact ratio)
    myrows = {}
    for lab, co, lo, hi in rows:
        myrows.setdefault(canon(co, lo, hi), (co, lo, hi))
    LB = F(0); z = {}; bad = None
    for i, yi in ys.items():
        if yi == 0: continue
        co, lo, hi = REF[i]
        c = canon(co, lo, hi)
        if c not in myrows:
            bad = ('reference row not in my system', i); break
        mco, mlo, mhi = myrows[c]
        sh = [nm for nm in co if nm in mco]
        if not sh:
            bad = ('no shared variable', i); break
        nm0 = sh[0]
        sc = F(co[nm0]) / F(mco[nm0])           # REF row = sc * my row
        yv = yi * sc
        b = mlo if yv > 0 else mhi
        if b is None:
            bad = ('no bound on the side the multiplier needs', i); break
        LB += yv * b
        for nm, cc in mco.items():
            z[nm] = z.get(nm, F(0)) + yv * cc
    UB = F(0)
    for nm, zj in z.items():
        if zj == 0: continue
        lo, hi = V[nm]
        if zj > 0:
            if hi is None: bad = ('unbounded above', nm); break
            UB += zj * F(hi)
        else:
            if lo is None: bad = ('unbounded below', nm); break
            UB += zj * F(lo)
    print(f'  shifted certificate, multipliers on {sum(1 for v in ys.values() if v)} rows: '
          f'LB - UB = {LB - UB} ->', 'INFEASIBLE (certificate valid)' if LB > UB else 'NOT CERTIFIED', bad or '')
