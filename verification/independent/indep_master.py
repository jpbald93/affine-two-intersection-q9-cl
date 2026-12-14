#!/usr/bin/env python3
"""Independent re-implementation of the q = 9 master system of Theorem 5.1 of the notes.

Written from the DEFINITIONS, not from any existing builder:
  * [CL8] v1.2.4, Section 2 (theta_d, rho, c_P, index k_P, plane type j_phi),
    Definition 3.4 (the system Sigma_q), Lemma 3.1 (global moments), Lemma 3.2 (local
    moments), Lemma 3.3 (inside solids and planes), Table 1 (trivial solid sections);
  * the note's Lemma 2.1 (plane profiles: the ten solid parameters through a plane of
    type j sum to C + 9j + 9r/10);
  * the note's Section 5.1 (solid types, the link rows a_{k,x} = sum_tau p_k(tau) lam_tau,
    N_x = sum_tau lam_tau).

It builds the same variable set and the same equations, and can compare the result row by
row with a reference system (label -> (coefficients, lo, hi)) supplied by the caller.
Exact integer / Fraction arithmetic only.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def theta(q, d):
    return (q ** (d + 1) - 1) // (q - 1)

def build(q, r, L, S, K=None, J=None, bounds=None):
    t1, t2, t3, t4 = (theta(q, d) for d in (1, 2, 3, 4))
    NL = t4 * t3 // (q + 1)            # lines, and planes, of PG(4,q)
    rho = (q ** 4 - 1) * (q ** 3 - 1) // ((q ** 2 - 1) * (q - 1))   # planes through a point
    C = F(L, t3)
    S1 = C
    S2 = F(t3 * C - C * C, t3 - 1)

    def c(k):
        return F((q + 1) * k - r, q * (q + 1))
    def g(j):
        return F(j) + F(r, q + 1)
    def sigma(k):
        return F(t3 - 1) * c(k) + C

    if K is None:
        ks = set()
        for x in S:
            for k in range(-(q + 1), q + 2):
                if 0 <= (q + 1) * k - r + x <= t2:
                    ks.add(k)
        K = list(range(min(ks), max(ks) + 1))
    if J is None:
        J = [j for j in range(q + 2) if (q + 1) * j + r <= t2]

    V = {}          # name -> (lo, hi)
    V['z_obj'] = (0, 10 ** 12)
    for k in K: V[f'n{k}'] = (0, t4)
    for x in S: V[f'N{x}'] = (0, t4)
    for j in J: V[f'M{j}'] = (0, NL)
    A = [(k, x) for k in K for x in S if 0 <= (q + 1) * k - r + x <= t2]
    B = [(k, j) for k in K for j in J if 0 <= k + j <= q + 1]
    E = [(x, j) for x in S for j in J]
    for k, x in A: V[f'a{k}_{x}'] = (0, t4 * t3)
    for k, j in B: V[f'b{k}_{j}'] = (0, t4 * t2)
    for x, j in E: V[f'e{x}_{j}'] = (0, t4 * t3)

    rows = []       # (label, {name: coeff}, lo, hi)
    def row(label, co, lo, hi):
        co = {n: F(v) for n, v in co.items() if v != 0}
        rows.append((label, co, None if lo is None else F(lo), None if hi is None else F(hi)))

    # (E1) point, solid, plane counts and the two point moments
    row('points', {f'n{k}': 1 for k in K}, t4, t4)
    row('solids', {f'N{x}': 1 for x in S}, t4, t4)
    row('planes', {f'M{j}': 1 for j in J}, NL, NL)
    T1 = (r * NL + q * L) / t3                    # sum of k_P over all points
    assert T1 == int(T1)
    row('pt1', {f'n{k}': k for k in K}, int(T1), int(T1))
    T2 = F(r * r * NL + 2 * r * q * L + q * q * L) - F(int(T1)) ** 2
    T2 = T2 / (t3 - 1)
    assert T2.denominator == 1
    row('pt2', {f'n{k}': k * k for k in K}, int(T2), int(T2))

    # (E2) global moments, Lemma 3.1(b)-(d)
    row('sol1', {f'N{x}': x for x in S}, t3 * C, t3 * C)
    row('sol2', {f'N{x}': x * x for x in S}, q ** 3 * S2 + t2 * C * C, q ** 3 * S2 + t2 * C * C)
    alpha = t3 - t2 * t3 + (q + 1) * (t3 - 1)
    row('sol3', {**{f'N{x}': x ** 3 for x in S}, **{f'n{k}': -alpha * c(k) ** 3 for k in K}},
        t2 * t3 * C + (q + 1) * (C ** 3 - t3 * C), t2 * t3 * C + (q + 1) * (C ** 3 - t3 * C))
    row('pl1', {f'M{j}': g(j) for j in J}, rho * C, rho * C)
    row('pl2', {f'M{j}': g(j) ** 2 for j in J}, (rho - t2) * S2 + t2 * C * C, (rho - t2) * S2 + t2 * C * C)
    beta = rho - t2 * t3 + t3 - 1
    row('pl3', {**{f'M{j}': g(j) ** 3 for j in J}, **{f'n{k}': -beta * c(k) ** 3 for k in K}},
        t2 * t3 * C + C ** 3 - t3 * C, t2 * t3 * C + C ** 3 - t3 * C)
    row('sol4', {**{f'N{x}': x ** 4 for x in S}, **{f'M{j}': -q * g(j) ** 4 for j in J},
                 **{f'n{k}': -q ** 6 * c(k) ** 4 for k in K}},
        -q ** 3 * t3 * C + C ** 4, -q ** 3 * t3 * C + C ** 4)

    # (E3) pair counts
    for k in K:
        row(f'a-count{k}', {**{f'a{k}_{x}': 1 for x in S if (k, x) in A}, f'n{k}': -t3}, 0, 0)
    for k in K:
        row(f'b-count{k}', {**{f'b{k}_{j}': 1 for j in J if (k, j) in B}, f'n{k}': -rho}, 0, 0)

    # (E4) local moments (Lemma 3.2), multiplied by n_k
    for k in K:
        sg = sigma(k)
        ax = {f'a{k}_{x}': (q + 1) * k - r + x for x in S if (k, x) in A}
        bj = {f'b{k}_{j}': k + j for j in J if (k, j) in B}
        row(f'loc-sol1-{k}', {**ax, f'n{k}': -t2 * sg}, 0, 0)
        row(f'loc-sol2-{k}', {n: v * v for n, v in ax.items()} | {f'n{k}': -(t2 * sg + (q + 1) * sg * (sg - 1))}, 0, 0)
        row(f'loc-pl1-{k}', {**bj, f'n{k}': -t2 * sg}, 0, 0)
        row(f'loc-pl2-{k}', {n: v * v for n, v in bj.items()} | {f'n{k}': -(t2 * sg + sg * (sg - 1))}, 0, 0)
        co = {n: v ** 3 for n, v in ax.items()}
        co[f'n{k}'] = -(t2 * sg + 3 * (q + 1) * sg * (sg - 1) + sg * (sg - 1) * (sg - 2))
        for j in J:
            if (k, j) in B:
                xj = k + j
                co[f'b{k}_{j}'] = -q * xj * (xj - 1) * (xj - 2)
        row(f'loc3-{k}', co, 0, 0)

    # (E5) inside solids and planes (Lemma 3.3)
    for x in S:
        row(f'in-sol0-{x}', {**{f'a{k}_{x}': 1 for (k, xx) in A if xx == x}, f'N{x}': -t3}, 0, 0)
        row(f'in-sol1-{x}', {**{f'a{k}_{x}': c(k) for (k, xx) in A if xx == x}, f'N{x}': -x}, 0, 0)
        row(f'in-sol2-{x}', {**{f'a{k}_{x}': q * (q + 1) * c(k) ** 2 for (k, xx) in A if xx == x},
                             f'N{x}': -(t2 * x - x * x)}, 0, 0)
        row(f'e-count{x}', {**{f'e{x}_{j}': 1 for j in J}, f'N{x}': -t3}, 0, 0)
        row(f'e1-{x}', {**{f'e{x}_{j}': g(j) for j in J}, f'N{x}': -t2 * x}, 0, 0)
        co = {f'e{x}_{j}': g(j) ** 2 for j in J}
        for (k, xx) in A:
            if xx == x:
                co[f'a{k}_{x}'] = -q * q * c(k) ** 2
        co[f'N{x}'] = -(q + 1) * x * x
        row(f'e2-{x}', co, 0, 0)
        co = {f'e{x}_{j}': g(j) ** 3 for j in J}
        for (k, xx) in A:
            if xx == x:
                co[f'a{k}_{x}'] = q ** 3 * c(k) ** 3
        co[f'N{x}'] = -(q * t2 * x + x ** 3)
        row(f'e3-{x}', co, 0, 0)
    for j in J:
        m = (q + 1) * j + r
        row(f'in-pl0-{j}', {**{f'b{k}_{j}': 1 for (k, jj) in B if jj == j}, f'M{j}': -t2}, 0, 0)
        row(f'in-pl1-{j}', {**{f'b{k}_{j}': c(k) for (k, jj) in B if jj == j}, f'M{j}': -g(j)}, 0, 0)
        row(f'in-pl2-{j}', {**{f'b{k}_{j}': q * c(k) ** 2 for (k, jj) in B if jj == j},
                            f'M{j}': -(m - g(j) ** 2)}, 0, 0)
        row(f'e-pl{j}', {**{f'e{x}_{j}': 1 for x in S}, f'M{j}': -(q + 1)}, 0, 0)

    # (E6b) per-solid bound display: [CL8] 9.1, bounds certified over Pi_9(x, nu).
    #   Every solid of parameter x is a class of PG(3,9); the number p_u of its points of in-degree
    #   u = (q+1)k - r + x lies in [lo_u, hi_u], so lo_u N_x <= a_{k,x} <= hi_u N_x (same for planes).
    if bounds is not None:
        triv = {0, 1, 2, q * q - 1, q * q, q * q + 1}
        for x in S:
            if x in triv or x not in bounds:
                continue
            B = bounds[x]
            allowed_u = {v for (t, v) in B if t == 'n'}
            for (t, v), (lo, hi) in sorted(B.items()):
                if t == 'n':
                    if (v + r - x) % (q + 1):
                        continue
                    k = (v + r - x) // (q + 1); nm = f'a{k}_{x}'
                else:
                    if (v - r) % (q + 1):
                        continue
                    j = (v - r) // (q + 1); nm = f'e{x}_{j}'
                if nm not in V:
                    continue
                rows.append((f'Bhi_{nm}', {nm: F(1), f'N{x}': F(-hi)}, None, F(0)))
                if lo > 0:
                    rows.append((f'Blo_{nm}', {nm: F(1), f'N{x}': F(-lo)}, F(0), None))
            for k in K:
                nm = f'a{k}_{x}'
                if nm in V and (q + 1) * k - r + x not in allowed_u:
                    rows.append((f'Bzero_{nm}', {nm: F(1)}, F(0), F(0)))
    # (E6) trivial solid sections, [CL8] Table 1 (q=9): (index -> count, plane type -> count)
    TRIV = {}
    if r == 1:
        TRIV[1] = ({1: t2, 0: q ** 3}, {q: 1, 0: q ** 3 + q ** 2 + q})
        TRIV[2] = ({q: 1, 1: t2, 0: q ** 3 - 1}, {1: t2, q: 1, 0: q ** 3 - 1})
        TRIV[q * q] = ({1 - q: 1, 1: t3 - 1}, {q - 1: t2, q: q ** 3})
        TRIV[q * q + 1] = ({1: t3}, {q: t3})
    else:
        TRIV[0] = ({0: t3}, {0: t3})
        TRIV[1] = ({q: 1, 0: t3 - 1}, {1: t2, 0: q ** 3})
        TRIV[q * q] = ({1: q ** 3, 0: t2}, {0: 1, q: t3 - 1})
        TRIV[q * q - 1] = ({1 - q: 1, 0: t2, 1: q ** 3 - 1}, {0: 1, q - 1: t2, q: q ** 3 - 1})
    for x in S:
        if x not in TRIV: continue
        pk, pj = TRIV[x]
        for k in K:
            if (k, x) not in A: continue
            row(f'triv-pt{x}-{k}', {f'a{k}_{x}': 1, f'N{x}': -pk.get(k, 0)}, 0, 0)
        for j in J:
            row(f'triv-pl{x}-{j}', {f'e{x}_{j}': 1, f'N{x}': -pj.get(j, 0)}, 0, 0)
    return V, rows


def compare(V, rows, ref_var_names, ref_rows, tol=0):
    """ref_rows: list of (label, {name: coeff}, lo, hi) with integer coefficients.
    Compare row sets label by label; return a list of differences."""
    mine = {}
    for label, co, lo, hi in rows:
        mine.setdefault(label, []).append((co, lo, hi))
    probs = []
    seen = 0
    for label, co, lo, hi in ref_rows:
        if label not in mine:
            probs.append(('missing in mine', label)); continue
        # take the first unused candidate with the same label
        cand = mine[label].pop(0); seen += 1
        mco, mlo, mhi = cand
        # scale: find a common factor
        keys = set(co) | set(mco)
        num = None; ok = True
        for nm in keys:
            a = F(co.get(nm, 0)); b = F(mco.get(nm, 0))
            if a == 0 and b == 0: continue
            if a == 0 or b == 0: ok = False; break
            r0 = b / a
            if num is None: num = r0
            elif r0 != num: ok = False; break
        if not ok or num is None:
            probs.append(('coefficients differ', label)); continue
        if lo is not None and (num * lo != mlo): probs.append(('lo differs', label, float(num * lo), float(mlo)))
        if hi is not None and (num * hi != mhi): probs.append(('hi differs', label, float(num * hi), float(mhi)))
    extra = [lab for lab, lst in mine.items() if lst]
    if extra: probs.append(('rows only in mine', extra[:10], sum(len(v) for v in mine.values() if v)))
    return probs, seen
