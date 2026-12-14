"""Dantzig-Wolfe / column generation for solid types on the small system (points, solids, planes) at r = 0.
Per-solid constraints in the pricing IP: in-solid moments (integer), per-solid degree bounds (bounds_ext), R1, Marshall
pairs, mod-3 blocking (|B cap T| in {0} u [92, 820]); optional BB: if A1 = 0 or A2 = 0 then A0 in {91, 118} u [244, 634] u {820} (1 mod 3 sets)."""
import sys, os, time, numpy as np, highspy
sys.path.insert(0, os.environ.get('CLQ', '/home/claude/clq')); sys.path.insert(0, os.environ.get('P92', '/home/claude/p92'))
from fractions import Fraction as F
import base, ext, marshall_ext
INF = highspy.kHighsInf
LINECHECK = __import__('os').environ.get('LINECHECK', '1') == '1'
EXTRA_RULES = os.environ.get('EXTRA', '1') == '1'
BC_ON = os.environ.get('BC', '1') == '1'
BC_T = int(os.environ.get('BCT', '51'))
G_ON = os.environ.get('G', '1') == '1'
CHECK_CACHE = {}
def build(r=0, L=287820, use_lines=False):
    if use_lines: sm = base.build(r, L)
    elif os.environ.get('NOEXT', '0') == '1':
        import pg4_classify as pc, system as _system, bounds_ext
        q = 9; X = pc.feasible_list(q, base.MODE)
        S = sorted(set(x for x in X if r in pc.residues(q, x)) | set(pc.trivial_types(q, r)))
        kmin, kmax = pc.krange(q, r, S)
        sm = _system.build(q, r, S, kmin, kmax, L, force_nontrivial=L in pc.trivial_sizes(q, r))
        sm = bounds_ext.extend(sm)
    else: sm = base.build_small(r, L)
    if os.environ.get('PROF', '1') == '1': sm = ext.add_profiles(sm, L // 820)
    if os.environ.get('PSR', '1') == '1': sm = ext.add_PS(sm)
    drop = tuple(d for d in os.environ.get('DROPROWS', '').split(',') if d)
    if drop: sm = dict(sm, rows=[rw for rw in sm['rows'] if not rw[3].startswith(drop)])
    return sm
class Master:
    def __init__(self, sm, DWX):
        self.sm = sm; self.names = [v[0] for v in sm['vars']]; self.idx = {nm: i for i, nm in enumerate(self.names)}
        self.h = highspy.Highs(); h = self.h; h.setOptionValue('output_flag', False)
        nv = len(sm['vars'])
        h.addVars(nv, np.array([float(v[1]) for v in sm['vars']]), np.array([float(v[2]) for v in sm['vars']]))
        self.nrows = 0; self.art = []
        def addrow(co, lo, hi):
            mx = max(abs(float(c)) for c in co.values()) or 1.0
            ii = np.array(list(co.keys()), dtype=np.int32); vv = np.array([float(c)/mx for c in co.values()])
            h.addRow(-INF if lo is None else float(lo)/mx, INF if hi is None else float(hi)/mx, len(ii), ii, vv)
            rid = self.nrows; self.nrows += 1
            # artificials
            if lo is not None:   # allow row value up: +s
                h.addVar(0, INF); c = h.getNumCol() - 1; h.changeCoeff(rid, c, 1.0); self.art.append(c)
            if hi is not None:
                h.addVar(0, INF); c = h.getNumCol() - 1; h.changeCoeff(rid, c, -1.0); self.art.append(c)
            return rid
        for co, lo, hi, lab in sm['rows']: addrow(co, lo, hi)
        self.link = {}
        for x in DWX:
            ks = sorted(int(nm[1:].split('_')[0]) for nm in self.idx if nm[0] == 'a' and nm.endswith(f'_{x}'))
            rows = {k: addrow({self.idx[f'a{k}_{x}']: 1}, 0, 0) for k in ks}
            rows['N'] = addrow({self.idx[f'N{x}']: 1}, 0, 0)
            self.link[x] = (ks, rows)
        for c in self.art: h.changeColCost(c, 1.0)
        self.cols = []
    def add_col(self, x, p):
        ks, rows = self.link[x]; h = self.h
        h.addVar(0, INF); c = h.getNumCol() - 1
        for k, v in p.items():
            if v: h.changeCoeff(rows[k], c, -float(v))
        h.changeCoeff(rows['N'], c, -1.0); self.cols.append((x, p, c))
    def solve(self):
        h = self.h; h.run(); st = h.modelStatusToString(h.getModelStatus())
        return st, h.getInfo().objective_function_value
    def duals(self):
        return list(self.h.getSolution().row_dual)
def per_solid_bounds(sm, x, ks):
    names = [v[0] for v in sm['vars']]; lo = {k: 0 for k in ks}; hi = {k: 820 for k in ks}
    for co, rlo, rhi, lab in sm['rows']:
        if lab.startswith(('Blo_a', 'Bhi_a')) and lab.endswith(f'_{x}'):
            k = int(lab.split('_')[1][1:]); coef = {names[i]: c for i, c in co.items()}
            lam = -F(coef[f'N{x}'])
            if lab.startswith('Bhi'): hi[k] = min(hi[k], int(lam))
            else: lo[k] = max(lo[k], int(-(-lam // 1)))
    return lo, hi
def price(x, ks, pi, piN, lo, hi, r=0, bb=False):
    h = highspy.Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('mip_rel_gap', 0.0)
    n = len(ks); h.addVars(n, np.array([float(lo[k]) for k in ks]), np.array([float(hi[k]) for k in ks]))
    for i in range(n): h.changeColIntegrality(i, highspy.HighsVarType.kInteger)
    s2 = F(9, 10)*(91*x - x*x)
    for coef, rhs in (([1]*n, 820), (ks, 9*x), ([k*k for k in ks], s2)):
        h.addRow(float(rhs), float(rhs), n, np.arange(n, dtype=np.int32), np.array(coef, dtype=float))
    def atleast1(excl):
        ii = [i for i, k in enumerate(ks) if k not in excl]
        h.addRow(1, INF, len(ii), np.array(ii, dtype=np.int32), np.ones(len(ii)))
    R1X = {'all': (36, 40, 41, 45), '4041': (40, 41), 'none': ()}[os.environ.get('R1', 'all')]
    if x in R1X: atleast1({-1, 0, 2})
    if os.environ.get('MP', '1') == '1':
        for a, b in marshall_ext.marshall_pairs(9, r, ks): atleast1({a, b})
    # mod-3 blocking: B = #k not = r (mod 3) in {0} u [92, 820]
    ii = [i for i, k in enumerate(ks) if (k - r) % 3] if os.environ.get('MB', '1') == '1' else []
    h.addVar(0, 1); z = h.getNumCol() - 1; h.changeColIntegrality(z, highspy.HighsVarType.kInteger)
    h.addRow(-INF, 0, len(ii) + 1, np.array(ii + [z], dtype=np.int32), np.array([1.0]*len(ii) + [-820.0]))
    h.addRow(0, INF, len(ii) + 1, np.array(ii + [z], dtype=np.int32), np.array([1.0]*len(ii) + [-92.0]))
    # G1/G2 (GF(3) blocking): v = (k mod 3) - c has all line sums = -c (mod 3) in T, so for c = 1, 2 its support
    # {k != c mod 3} meets every line: A0 + A2 >= 91, A0 + A1 >= 91 (Bose-Burton); equality: the support is a plane pi and
    # the points of class 3-c... (A1 resp. A2) in pi meet every line of pi in 0 mod 3 points: 0 or >= 21 of them.
    cls_idx = {c: [i for i, k in enumerate(ks) if (k - r) % 3 == c] for c in (0, 1, 2)}
    for c in ((1, 2) if G_ON else ()):
        other = 3 - c          # support of v_c: classes 0 and (3-c)... v_c support = {k != c} = classes 0 and other
        sup = cls_idx[0] + cls_idx[other]
        h.addVar(0, 1); e1 = h.getNumCol() - 1; h.changeColIntegrality(e1, highspy.HighsVarType.kInteger)
        h.addVar(0, 1); f1 = h.getNumCol() - 1; h.changeColIntegrality(f1, highspy.HighsVarType.kInteger)
        h.addRow(91, INF, len(sup) + 1, np.array(sup + [e1], dtype=np.int32), np.array([1.0]*len(sup) + [-1.0]))      # sup >= 91 + e1
        h.addRow(-INF, 91, len(sup) + 1, np.array(sup + [e1], dtype=np.int32), np.array([1.0]*len(sup) + [-820.0]))   # sup <= 91 + 820 e1
        oth = cls_idx[other]
        # if supp = plane pi (e1 = 0): a line meeting pi in one point P has v-sum v(P) = -c, so w = 0 on pi: A_other = 0
        h.addRow(-INF, 0, len(oth) + 1, np.array(oth + [e1], dtype=np.int32), np.array([1.0]*len(oth) + [-820.0]))  # A_other <= 820 e1
        # G3: 92 <= |supp| <= 117 would contain a plane (Beutelspacher/Heim) plus <= 26 extra points E; for R in E the points
        # of pi off the <= |E|-1 lines RR' would all have v = -c - v(R), and a line of pi avoiding them gives v(R) = 0;
        # so those points block pi, |E| >= 11: |supp| not in [92, 101].   binary g: supp <= 91 + 820(1-g)... encode supp >= 102 g', with e1
        h.addVar(0, 1); g = h.getNumCol() - 1; h.changeColIntegrality(g, highspy.HighsVarType.kInteger)
        # if e1 = 1 (supp >= 92) then supp >= 102: supp >= 102 e1 - 0  (since supp >= 91 + e1 already; use supp - 102 e1 >= -11*0)
        h.addRow(0, INF, len(sup) + 1, np.array(sup + [e1], dtype=np.int32), np.array([1.0]*len(sup) + [-118.0]))
    # BC (Baer cone lemma): for x in {36, 45}, a solid whose indices lie in {-1,0,2,3} has p3 = t with A0 = 91 + 3t;
    # t = 0 is excluded by R1, 1 <= t <= 8 by the gap lemma, t = 9 (A0 = 118 a Baer cone) by the 4-cone-plane count. So t >= 10.
    if BC_ON and x in (36, 45) and 3 in ks:
        oth = [i for i, k in enumerate(ks) if k not in (-1, 0, 2, 3)]
        h.addVar(0, 1); ub = h.getNumCol() - 1; h.changeColIntegrality(ub, highspy.HighsVarType.kInteger)
        h.addRow(-INF, 0, len(oth) + 1, np.array(oth + [ub], dtype=np.int32), np.array([1.0]*len(oth) + [-820.0]))
        h.addRow(0, INF, len(oth) + 1, np.array(oth + [ub], dtype=np.int32), np.array([1.0]*len(oth) + [-1.0]))
        i3 = ks.index(3)
        h.addRow(BC_T, INF, 2, np.array([i3, ub], dtype=np.int32), np.array([1.0, float(BC_T)]))      # p3 >= 51 (1 - ub): t=10 quotient lemma, 11..50 counting
    # A1 = 0 and A0 = 91 (x in {36,45}): the index-0/3 points form a plane, and the moments force pure (3,6) (no -3, 3, 5):
    # excluded by [AG39].  So for x in {36,45}: A1 = 0  =>  A0 >= 118.
    # SC (x in {36,45}): support in {-2,0,1,4} and p0 = 91: signed configuration; a point of index -2 would have a
    # (1,4)-set of 16 (x=36) or 25 (x=45) points as star: impossible (sizes 13, 28).  With the gap lemma: p0 >= 118.
    if x in (36, 45) and EXTRA_RULES:
        A1 = [i for i, k in enumerate(ks) if (k - r) % 3 == 1]; A0 = [i for i, k in enumerate(ks) if (k - r) % 3 == 0]
        h.addVar(0, 1); u1 = h.getNumCol() - 1; h.changeColIntegrality(u1, highspy.HighsVarType.kInteger)   # u1 = 1 iff A1 > 0
        h.addRow(-INF, 0, len(A1) + 1, np.array(A1 + [u1], dtype=np.int32), np.array([1.0]*len(A1) + [-820.0]))
        h.addRow(0, INF, len(A1) + 1, np.array(A1 + [u1], dtype=np.int32), np.array([1.0]*len(A1) + [-1.0]))
        h.addRow(118, INF, len(A0) + 1, np.array(A0 + [u1], dtype=np.int32), np.array([1.0]*len(A0) + [118.0]))   # A0 >= 118 (1 - u1)
        oth = [i for i, k in enumerate(ks) if k not in (-2, 0, 1, 4)]
        if 0 in ks:
            h.addVar(0, 1); u2 = h.getNumCol() - 1; h.changeColIntegrality(u2, highspy.HighsVarType.kInteger)   # u2 = 1 iff other indices present
            h.addRow(-INF, 0, len(oth) + 1, np.array(oth + [u2], dtype=np.int32), np.array([1.0]*len(oth) + [-820.0]))
            h.addRow(0, INF, len(oth) + 1, np.array(oth + [u2], dtype=np.int32), np.array([1.0]*len(oth) + [-1.0]))
            i0 = ks.index(0)
            h.addRow(118, INF, 2, np.array([i0, u2], dtype=np.int32), np.array([1.0, 118.0]))   # p0 >= 118 (1 - u2)
    if bb:   # if A1 = 0 or A2 = 0 then A0 is a 1 (mod 3) set: |A0| in {91, 118} u [244, 634] u {820}
        for cls in (1, 2):
            h.addVar(0, 1); u = h.getNumCol() - 1; h.changeColIntegrality(u, highspy.HighsVarType.kInteger)   # u = 1 allows A_cls > 0
            jj = [i for i, k in enumerate(ks) if (k - r) % 3 == cls]
            h.addRow(-INF, 0, len(jj) + 1, np.array(jj + [u], dtype=np.int32), np.array([1.0]*len(jj) + [-820.0]))
            h.addRow(0, INF, len(jj) + 1, np.array(jj + [u], dtype=np.int32), np.array([1.0]*len(jj) + [-1.0]))    # A_cls >= u
            kk = [i for i, k in enumerate(ks) if (k - r) % 3 == 0]
            base = h.getNumCol()
            for _ in range(5): h.addVar(0, 1)          # a91, a118, abig, a820, (y continuous below)
            for b in range(base, base + 4): h.changeColIntegrality(b, highspy.HighsVarType.kInteger)
            a91, a118, abig, a820, y = base, base + 1, base + 2, base + 3, base + 4
            h.changeColBounds(y, 0, 634)
            h.addVar(0, 820); z = h.getNumCol() - 1
            # A0 = 91 a91 + 118 a118 + y + 820 a820 + z ; 244 abig <= y <= 634 abig ; z <= 820 u ; a91+a118+abig+a820+u = 1
            h.addRow(0, 0, len(kk) + 5, np.array(kk + [a91, a118, y, a820, z], dtype=np.int32), np.array([1.0]*len(kk) + [-91.0, -118.0, -1.0, -820.0, -1.0]))
            h.addRow(0, INF, 2, np.array([y, abig], dtype=np.int32), np.array([1.0, -244.0]))
            h.addRow(-INF, 0, 2, np.array([y, abig], dtype=np.int32), np.array([1.0, -634.0]))
            h.addRow(-INF, 0, 2, np.array([z, u], dtype=np.int32), np.array([1.0, -820.0]))
            h.addRow(1, 1, 5, np.array([a91, a118, abig, a820, u], dtype=np.int32), np.ones(5))
    import soltypes
    global CHECK_CACHE
    for attempt in range(int(__import__("os").environ.get("NG", "400"))):
        c = np.zeros(h.getNumCol()); c[:n] = [pi[k] for k in ks]
        h.changeColsCost(len(c), np.arange(len(c), dtype=np.int32), c)
        h.run(); st = h.modelStatusToString(h.getModelStatus())
        if st != 'Optimal': return st, None, None
        sol = h.getSolution().col_value
        p = {k: int(round(sol[i])) for i, k in enumerate(ks)}
        val = h.getInfo().objective_function_value + piN
        if not LINECHECK or val >= -1e-7: return st, val, p
        key = (x, tuple(sorted(p.items())))
        if key not in CHECK_CACHE: CHECK_CACHE[key] = soltypes.check(x, {k: v for k, v in p.items() if v})[0] == 'Optimal'
        if CHECK_CACHE[key]: return st, val, p
        # no-good: some k with p_k != p*_k  (binaries lo_k: p_k <= p*_k - 1, hi_k: p_k >= p*_k + 1)
        bins = []
        for i, k in enumerate(ks):
            for sgn in (-1, 1):
                h.addVar(0, 1); b = h.getNumCol() - 1; h.changeColIntegrality(b, highspy.HighsVarType.kInteger); bins.append(b)
                if sgn < 0:   # p_k <= p*_k - 1 + 820 (1 - b)  ->  p_k + 820 b <= p*_k - 1 + 820
                    h.addRow(-INF, p[k] - 1 + 820, 2, np.array([i, b], dtype=np.int32), np.array([1.0, 820.0]))
                else:         # p_k >= p*_k + 1 - 820 (1 - b) -> p_k - 820 b >= p*_k + 1 - 820
                    h.addRow(p[k] + 1 - 820, INF, 2, np.array([i, b], dtype=np.int32), np.array([1.0, -820.0]))
        h.addRow(1, INF, len(bins), np.array(bins, dtype=np.int32), np.ones(len(bins)))
    return 'nogood-limit', None, None
def run(r=0, L=287820, use_lines=False, bb=False, maxit=200, DWX=(36, 40, 41, 45, 56)):
    sm = build(r, L, use_lines); M = Master(sm, DWX)
    bnds = {x: per_solid_bounds(sm, x, M.link[x][0]) for x in DWX}
    for it in range(maxit):
        st, obj = M.solve(); d = M.duals(); added = 0; best = 0
        for x in DWX:
            ks, rows = M.link[x]
            # row scaling: linking rows were added with mx = 1, so duals are unscaled
            pi = {k: d[rows[k]] for k in ks}; piN = d[rows['N']]
            # reduced cost of column: -(sum_k pi_k*(-p_k) + piN*(-1)) = sum pi_k p_k + piN
            pst, rc, p = price(x, ks, pi, piN, *bnds[x], r=r, bb=bb)
            if p is not None and rc < -1e-7:
                M.add_col(x, p); added += 1; best = min(best, rc)
            elif p is None: print('  pricing', x, pst, flush=True)
        print(f'it {it} status {st} phase1 {obj:.6g} added {added} best rc {best:.3g} cols {len(M.cols)}', flush=True)
        if added == 0: break
    return M, obj
if __name__ == '__main__':
    bb = 'bb' in sys.argv; lines = 'lines' in sys.argv
    run(bb=bb, use_lines=lines)
