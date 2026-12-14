"""Solver-free proof of the pricing step by exact branch and bound (rational arithmetic only).
For each x in DWX: every integer solid type tau (moment equations, per-solid bounds, R1 for x in {36,40,41,45})
that is not one of the listed columns T0 satisfies sum_k y_k p_k + y_N >= -delta_x.
Bounding: exact LP minimum by enumeration of basic solutions (lp_pricing_exact.py). Branching: on a fractional
coordinate of an optimal vertex; an integral optimal vertex in T0 is excluded by lexicographic splitting."""
import sys, os, json, itertools, time
from fractions import Fraction as F
os.environ.setdefault('NOEXT', '1'); os.environ.setdefault('PSR', '0'); os.environ.setdefault('EXTRA', '0'); os.environ.setdefault('BC', '0')
L = int(sys.argv[1]); cj = json.load(open(sys.argv[2])); XS = [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
NODELIM = int(os.environ.get('NODELIM', '200000'))
sys.argv = [sys.argv[0], str(L), 'bbcheck']
import exact_dw4 as E
cols = [(int(x), {int(k): int(v) for k, v in p.items()}) for x, p in cj['cols']]
cols = [(x, {k: p.get(k, 0) for k in E.KS[x]}) for x, p in cols]
y = {int(i): F(v) for i, v in cj['y'].items()}; delta = {int(x): F(v) for x, v in cj['delta'].items()}
msys, link = E.master(cols)
def solve(M, b):
    n = len(M); A = [list(row) + [bi] for row, bi in zip(M, b)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None: return None
        A[c], A[piv] = A[piv], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]; A[r] = [a - f*bb for a, bb in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]
def make(x):
    ks = E.KS[x]; s2 = F(9, 10)*(91*x - x*x); R1 = x in (36, 40, 41, 45)
    rows = [[F(1)]*len(ks), [F(k) for k in ks], [F(k*k) for k in ks]]; rhs = [F(820), F(9*x), s2]
    if R1:
        rows = [r + [F(0)] for r in rows]; rows.append([F(0) if k in (-1, 0, 2) else F(1) for k in ks] + [F(-1)]); rhs.append(F(1))
    return ks, R1, rows, rhs
def lp_min(ks, R1, rows, rhs, c, LO, HI):
    m = len(rows); nv = len(LO); best = None; arg = None
    for B in itertools.combinations(range(nv), m):
        N = [j for j in range(nv) if j not in B]
        MB = [[rows[i][j] for j in B] for i in range(m)]
        choices = [[LO[j]] + ([HI[j]] if HI[j] is not None and HI[j] != LO[j] else []) for j in N]
        for ch in itertools.product(*choices):
            b = [rhs[i] - sum(rows[i][j]*v for j, v in zip(N, ch)) for i in range(m)]
            xb = solve(MB, b)
            if xb is None: continue
            if not all(LO[j] <= v and (HI[j] is None or v <= HI[j]) for j, v in zip(B, xb)): continue
            vals = dict(zip(N, ch)); vals.update(zip(B, xb))
            val = sum(c[j]*vals[j] for j in range(nv))
            if best is None or val < best: best, arg = val, [vals[j] for j in range(nv)]
    return best, arg
allok = True
for x in (XS or E.DWX):
    t0 = time.time()
    ks, R1, rows, rhs = make(x); lo, hi = E.BND[x]
    yk = {k: y.get(link[(x, k)], F(0)) for k in ks}; yN = y.get(link[(x, 'N')], F(0))
    c = [yk[k] for k in ks] + ([F(0)] if R1 else []); thr = -delta[x] - yN      # need sum c p >= thr
    known = {tuple(p[k] for k in ks) for xx, p in cols if xx == x}
    nk = len(ks)
    stack = [([F(lo[k]) for k in ks] + ([F(0)] if R1 else []), [F(hi[k]) for k in ks] + ([None] if R1 else []))]
    nodes = 0; bad = None; inT0 = 0
    while stack:
        LO, HI = stack.pop(); nodes += 1
        if nodes > NODELIM: bad = 'node limit'; break
        if any(HI[j] is not None and LO[j] > HI[j] for j in range(len(LO))): continue
        best, arg = lp_min(ks, R1, rows, rhs, c, LO, HI)
        if best is None or best >= thr: continue
        frac = [j for j in range(nk) if arg[j].denominator != 1]
        if frac:
            j = max(frac, key=lambda j: abs(arg[j] - round(arg[j])))
            fl = arg[j].numerator // arg[j].denominator
            H1 = list(HI); H1[j] = F(fl); L2 = list(LO); L2[j] = F(fl + 1)
            stack.append((LO, H1)); stack.append((L2, HI)); continue
        tau = tuple(int(arg[j]) for j in range(nk))
        if tau not in known: bad = ('violator', dict(zip(ks, tau)), float(best - thr)); break
        inT0 += 1
        # exclude tau: lexicographic split
        for i in range(nk):
            if i > 0:
                pass
            Lx, Hx = list(LO), list(HI)
            for i2 in range(i): Lx[i2] = Hx[i2] = F(tau[i2])
            if F(tau[i]) - 1 >= LO[i]:
                H1 = list(Hx); H1[i] = F(tau[i] - 1); stack.append((list(Lx), H1))
            if HI[i] is None or F(tau[i]) + 1 <= HI[i]:
                L2 = list(Lx); L2[i] = F(tau[i] + 1); stack.append((L2, list(Hx)))
    ok = bad is None; allok &= ok
    print(f'x={x}: nodes {nodes}, T0 points excluded {inT0}, {time.time()-t0:.0f}s ->', 'OK' if ok else f'FAIL {bad}', flush=True)
print('VERDICT', 'PRICING PROVED (exact B&B, rational arithmetic)' if allok else 'NOT PROVED', f'(L={L})')
