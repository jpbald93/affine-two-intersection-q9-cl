"""Problem 9.2 exploration: line-flag system at the open {36,37} pairs (A = 26,30,32,36,37), with bounds, mod-3/Marshall rows
and neighbouring-parameter rows; LP with HiGHS."""
import sys, os, time, numpy as np, highspy
sys.path.insert(0, os.environ.get('CLQ', '/home/claude/clq'))
from fractions import Fraction as F
import cert_flags, mod3_ext, degree_ext, certify, system
MODE = 'pg3test:40+41+26+30+32+36+37'
DROP = ('G3', 'G4', 'LM3')   # placeholder, set after inspecting labels
def build(r, L):
    smx = cert_flags.flag_system(MODE, r, L, with_bounds=True)
    smx = degree_ext.extend(mod3_ext.extend(smx), MODE)
    return smx
def solve(smx, obj=None, maximize=True, drop=(), tl=600):
    rows = [rw for rw in smx['rows'] if not rw[3].startswith(drop)] if drop else smx['rows']
    sm = dict(smx, rows=rows)
    h, scale = certify.lp(sm); h.setOptionValue('time_limit', float(tl))
    if obj:
        idx = {nm: i for i, (nm, _, _) in enumerate(sm['vars'])}
        c = np.zeros(len(sm['vars']))
        for nm, w in obj.items(): c[idx[nm]] = w
        h.changeColsCost(len(c), np.arange(len(c), dtype=np.int32), c)
        h.changeObjectiveSense(highspy.ObjSense.kMaximize if maximize else highspy.ObjSense.kMinimize)
    t = time.time(); h.run()
    st = h.modelStatusToString(h.getModelStatus())
    sol = list(h.getSolution().col_value) if st == 'Optimal' else None
    return st, (h.getInfo().objective_function_value if sol else None), sol, round(time.time() - t, 1)

def build_small(r, L):
    """Sys_9 (points, solids, planes; no line flags) with bounds, mod-3/Marshall and neighbour rows"""
    import pg4_classify as pc, system, bounds_ext
    q = 9; X = pc.feasible_list(q, MODE)
    S = sorted(set(x for x in X if r in pc.residues(q, x)) | set(pc.trivial_types(q, r)))
    kmin, kmax = pc.krange(q, r, S)
    sm = system.build(q, r, S, kmin, kmax, L, force_nontrivial=L in pc.trivial_sizes(q, r))
    sm = bounds_ext.extend(sm)
    return degree_ext.extend(mod3_ext.extend(sm), MODE)
