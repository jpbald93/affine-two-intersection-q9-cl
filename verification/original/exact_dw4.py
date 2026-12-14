"""Exact certification of the DW infeasibility.
1. restricted master (small system + profiles + PS + lambda columns + link rows) -> exact Farkas certificate (SoPlex -X)
2. Farkas pricing with CP-SAT (exact integer arithmetic): every valid solid type tau must satisfy
   sum_k y_{link(k,x)} p_k(tau) + y_{N(x)} >= 0; violators are added as columns and the loop repeats.
Rules in the pricing = dw3.price with the env flags (default here: EXTRA=0, BC=0, no bb: base rules + G)."""
import sys, os, pickle, time
os.environ.setdefault('EXTRA', '0'); os.environ.setdefault('BC', '0')
sys.path.insert(0, os.environ.get('CLQ', '/home/claude/clq')); sys.path.insert(0, os.environ.get('P92', '/home/claude/p92'))
from fractions import Fraction as F
import dw5 as dw3, marshall_ext, system, soplex_logged
from ortools.sat.python import cp_model
r = 0; L = int(sys.argv[1]); TAG = sys.argv[2] if len(sys.argv) > 2 else f'xdw_{L}'
DWX = (36, 40, 41, 45, 56)
sm = dw3.build(r, L)
names = [v[0] for v in sm['vars']]; idx = {nm: i for i, nm in enumerate(names)}
KS = {x: sorted(int(nm[1:].split('_')[0]) for nm in idx if nm[0] == 'a' and nm.endswith(f'_{x}')) for x in DWX}
BND = {x: dw3.per_solid_bounds(sm, x, KS[x]) for x in DWX}
NHI = {x: sm['vars'][idx[f'N{x}']][2] for x in DWX}
def master(cols):
    vars_ = list(sm['vars']); rows = list(sm['rows']); lam = []
    for j, (x, p) in enumerate(cols):
        vars_.append((f'lam{j}', 0, NHI[x])); lam.append(len(vars_) - 1)
    link = {}
    for x in DWX:
        for k in KS[x]:
            co = {idx[f'a{k}_{x}']: 1}
            for j, (xx, p) in enumerate(cols):
                if xx == x and p.get(k, 0): co[lam[j]] = -p[k]
            rows.append((co, 0, 0, f'link_a{k}_{x}')); link[(x, k)] = len(rows) - 1
        co = {idx[f'N{x}']: 1}
        for j, (xx, p) in enumerate(cols):
            if xx == x: co[lam[j]] = -1
        rows.append((co, 0, 0, f'link_N{x}')); link[(x, 'N')] = len(rows) - 1
    return dict(sm, vars=vars_, rows=rows), link
def cpsat_model(x):
    ks = KS[x]; lo, hi = BND[x]
    m = cp_model.CpModel()
    p = {k: m.NewIntVar(int(lo[k]), int(hi[k]), f'p{k}') for k in ks}
    m.Add(sum(p.values()) == 820); m.Add(sum(k*p[k] for k in ks) == 9*x)
    s2 = F(9, 10)*(91*x - x*x); assert s2.denominator == 1
    m.Add(sum(k*k*p[k] for k in ks) == int(s2))
    def atleast1(excl):
        m.Add(sum(p[k] for k in ks if k not in excl) >= 1)
    R1X = {'all': (36, 40, 41, 45), '4041': (40, 41), 'none': ()}[os.environ.get('R1', 'all')]
    if x in R1X: atleast1({-1, 0, 2})
    if os.environ.get('MP', '1') == '1':
        for a, b in marshall_ext.marshall_pairs(9, r, ks): atleast1({a, b})
    if os.environ.get('MB', '1') == '1':
        B = sum(p[k] for k in ks if (k - r) % 3)
        z = m.NewBoolVar('z'); m.Add(B == 0).OnlyEnforceIf(z.Not()); m.Add(B >= 92).OnlyEnforceIf(z)
    A = {c: sum(p[k] for k in ks if (k - r) % 3 == c) for c in (0, 1, 2)}
    if dw3.G_ON:
        for c in (1, 2):
            other = 3 - c; sup = A[0] + A[other]
            e = m.NewBoolVar(f'e{c}')
            m.Add(sup == 91).OnlyEnforceIf(e.Not()); m.Add(A[other] == 0).OnlyEnforceIf(e.Not())
            m.Add(sup >= 118).OnlyEnforceIf(e)
    assert not dw3.EXTRA_RULES and not dw3.BC_ON
    return m, p
def price(x, y, link, cols, delta):
    """minimise sum_k y_k p_k + y_N over valid types (CP-SAT, coefficients floor(D y_k)); certified if the minimum is
    >= -delta.  Returns (violators, status) with status 'ok'/'no types' when certified."""
    ks = KS[x]; yk = {k: y.get(link[(x, k)], F(0)) for k in ks}; yN = y.get(link[(x, 'N')], F(0))
    # reduce modulo the in-solid moment identities (valid types have sum p = 820, sum k p = 9x, sum k^2 p = s2):
    # y_k -> y_k - (al + be k + ga k^2), y_N -> y_N + 820 al + 9x be + s2 ga leaves every type's value unchanged
    import numpy as _np
    s2 = F(9, 10)*(91*x - x*x)
    Am = _np.array([[1.0, k, k*k] for k in ks]); bv = _np.array([float(yk[k]) for k in ks])
    if any(bv):
        sol = _np.linalg.lstsq(Am, bv, rcond=None)[0]
        al, be, ga = (F(float(v)).limit_denominator(10**15) for v in sol)
        yk = {k: yk[k] - (al + be*k + ga*k*k) for k in ks}; yN = yN + 820*al + 9*x*be + s2*ga
    mx = max([abs(v) for v in yk.values()] + [abs(yN), F(1, 10**30)])
    D = F(10**12) / mx
    Y = {k: (yk[k]*D).__floor__() for k in ks}
    thr = (-yN - delta)*D           # sufficient: sum Y_k p_k >= thr  (since p_k >= 0 and y_k >= Y_k/D)
    m, p = cpsat_model(x)
    m.Minimize(sum(int(Y[k])*p[k] for k in ks))
    found = []; known = {tuple(sorted(pp.items())) for xx, pp in cols if xx == x}
    for it in range(int(os.environ.get('PITER', '200'))):
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 900; s.parameters.num_workers = 2
        st = s.Solve(m)
        if st == cp_model.INFEASIBLE: return found, ('no types' if not found and it == 0 else 'done') if not found else 'more'
        if st != cp_model.OPTIMAL: return found, f'cpsat status {s.StatusName(st)}'
        val = int(round(s.ObjectiveValue())); bound = s.BestObjectiveBound()
        if F(val) >= thr:
            return found, ('ok' if not found else 'more') + f' min {val} thr {float(thr):.6g}'
        tau = {k: s.Value(p[k]) for k in ks}
        exact = sum(yk[k]*tau[k] for k in ks) + yN
        key = tuple(sorted(tau.items()))
        if exact < 0 and key not in known: found.append({k: v for k, v in tau.items()})
        bs = []
        for k in ks:
            b1 = m.NewBoolVar(''); b2 = m.NewBoolVar('')
            m.Add(p[k] <= tau[k] - 1).OnlyEnforceIf(b1); m.Add(p[k] >= tau[k] + 1).OnlyEnforceIf(b2); bs += [b1, b2]
        m.AddBoolOr(bs)
        if len(found) >= 8: return found, 'more'
    return found, 'iteration limit'
if __name__ == '__main__':
    src = pickle.load(open(sys.argv[3], 'rb')) if len(sys.argv) > 3 else {'cols': []}
    cols = list(src['cols'])
    print('start cols', len(cols), flush=True)
    for rnd in range(60):
        msys, link = master(cols)
        lo = [v[1] for v in msys['vars']]; hi = [v[2] for v in msys['vars']]
        t0 = time.time()
        st, y = soplex_logged.farkas_plain(msys, lo, hi, f'{TAG}_r{rnd}', tl=3000)
        print(f'round {rnd}: cols {len(cols)} soplex {st} ({time.time()-t0:.0f}s)', flush=True)
        if st != 'cert': print('restricted master not certified infeasible:', st); break
        ok, margin = system.check_farkas(msys, y); print('  check_farkas', ok, float(margin), flush=True)
        # shift y_N(x) by delta_x; costs at most delta_x * NHI[x] of the margin
        delta = {x: margin / (4 * len(DWX) * NHI[x]) for x in DWX}
        y2 = dict(y)
        for x in DWX: y2[link[(x, 'N')]] = y2.get(link[(x, 'N')], F(0)) + delta[x]
        ok2, margin2 = system.check_farkas(msys, y2); print('  shifted certificate', ok2, float(margin2), flush=True)
        assert ok2
        pickle.dump({'cols': cols, 'y': y, 'y_shifted': y2, 'link': link, 'delta': delta}, open(f'/home/claude/p92/{TAG}_cert_r{rnd}.pkl', 'wb'))
        new = []; allok = True
        for x in DWX:
            f, msg = price(x, y, link, cols, delta[x]); print(f'  price x={x}: {msg}; new {len(f)}', flush=True)
            new += [(x, t) for t in f]
            if not (msg.startswith('ok') or msg in ('no types', 'done')): allok = False
        if allok and not new:
            print('CERTIFIED: restricted master infeasible (exact Farkas, shifted) and every valid solid type tau of every x in',
                  DWX, 'has sum y_k p_k + y_N >= -delta_x (CP-SAT)', flush=True); break
        if not new and not allok: print('STUCK: no new columns but some pricing not certified', flush=True); break
        cols = cols + new
