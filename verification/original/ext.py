"""Extra rows for Problem 9.2 at r = 0 (pairs (0,287820), (0,309960)).
P  (plane profiles): every plane of type j lies in 10 solids whose parameters sum to C + 9j (C = |L|/820; Lemma residue
   of [CL8]); variables y[j,profile] >= 0 with sum_profile y = M_j and sum_profile mult_x(profile) y = e_{x,j}.
R1 (AG(3,9) / Bose-Burton): a solid with parameter x whose points have indices only in {-1,0,2} has, by the in-solid
   moments, p0 = 820 + (9x - 0.9(91x - x^2))/2 points of index 0 (r = 0: c_k = k/9), and these meet every line in 1, 4, 7
   or 10 points (line index sums 0 or 9).  p0 = 91 for x in {36,45}: a plane (Bose-Burton), and the index-2 points form a
   set of type (3,6) in the affine solid: impossible (no (3,6)-set in AG(3,9)).  p0 = 82 < 91 for x in {40,41}: impossible
   (Bose-Burton).  Row: sum_{k not in {-1,0,2}} a[k,x] >= N_x."""
import itertools
from fractions import Fraction as F
def p0_of(x): return 820 + (F(9*x) - F(9, 10)*(91*x - x*x))/2
def add_profiles(smx, C):
    S = smx['S']; idx = {nm: i for i, (nm, _, _) in enumerate(smx['vars'])}
    vars_ = list(smx['vars']); rows = list(smx['rows'])
    js = sorted(int(nm[1:]) for nm in idx if nm[0] == 'M' and nm[1:].isdigit())
    nprof = 0
    for j in js:
        target = C + 9*j; profs = []
        def rec(i, left, s, cur):
            if i == len(S) - 1:
                if s + left*S[i] == target: profs.append(tuple(cur + [left]))
                return
            for c in range(left + 1):
                if s + c*S[i] > target: break
                rec(i + 1, left - c, s + c*S[i], cur + [c])
        rec(0, 10, 0, [])
        # drop profiles using a pair (x,j) whose flag variable does not exist or is fixed to 0
        ok = []
        for p in profs:
            if all(c == 0 or (f'e{x}_{j}' in idx and vars_[idx[f'e{x}_{j}']][2] != 0) for x, c in zip(S, p)): ok.append(p)
        ys = []
        for p in ok:
            nm = f'y{j}_' + '.'.join(map(str, p)); idx[nm] = len(vars_); vars_.append((nm, 0, 10**12)); ys.append((nm, p))
        nprof += len(ys)
        co = {idx[nm]: 1 for nm, p in ys}; co[idx[f'M{j}']] = -1; rows.append((co, 0, 0, f'P_M{j}'))
        for xi, x in enumerate(S):
            if f'e{x}_{j}' not in idx: 
                assert all(p[xi] == 0 for nm, p in ys); continue
            co = {idx[nm]: p[xi] for nm, p in ys if p[xi]}; co[idx[f'e{x}_{j}']] = -1; rows.append((co, 0, 0, f'P_e{x}_{j}'))
    out = dict(smx); out['vars'] = vars_; out['rows'] = rows; out['nprof'] = nprof
    return out
def add_R1(smx, xs=(36, 40, 41, 45)):
    idx = {nm: i for i, (nm, _, _) in enumerate(smx['vars'])}; rows = list(smx['rows'])
    for x in xs:
        if x not in smx['S']: continue
        p0 = p0_of(x); assert (x in (36, 45) and p0 == 91) or (x in (40, 41) and p0 == 82), (x, p0)
        ks = sorted(int(nm[1:].split('_')[0]) for nm in idx if nm[0] == 'a' and nm.endswith(f'_{x}'))
        co = {idx[f'a{k}_{x}']: 1 for k in ks if k not in (-1, 0, 2)}; co[idx[f'N{x}']] = -1
        rows.append((co, 0, None, f'R1_{x}'))
    out = dict(smx); out['rows'] = rows; return out
def add_PS(smx):
    """Point-star Marshall rows: at a point P of index k the lines of the class through P form a set K_P of the quotient
    PG(3,9); a plane of type j through P is a quotient line meeting K_P in k + j points (n_P^pi = k_P + j_pi).  If every
    plane through P had k + j in {2,5} (resp. {5,8}), K_P (resp. its complement) would meet every line of PG(3,9) in 2 or 5
    points; a constant intersection m is only possible for m in {0,10}, so K_P would be a set of type (2,5): impossible by
    Marshall [Mar26].  Rows: sum_{j: k+j not in {2,5}} b[k,j] >= n_k, and the same with {5,8}."""
    idx = {nm: i for i, (nm, _, _) in enumerate(smx['vars'])}; rows = list(smx['rows'])
    ks = sorted(int(nm[1:]) for nm in idx if nm[0] == 'n' and nm[1:].lstrip('-').isdigit())
    for k in ks:
        bs = {int(nm.split('_')[1]): idx[nm] for nm in idx if nm[0] == 'b' and nm[1:].split('_')[0] == str(k)}
        for bad in ({2, 5}, {5, 8}):
            co = {i: 1 for j, i in bs.items() if k + j not in bad}; co[idx[f'n{k}']] = -1
            rows.append((co, 0, None, f'PS_{k}_{min(bad)}'))
    out = dict(smx); out['rows'] = rows; return out
def add_G1(smx):
    """GF(3) blocking rows (r = 0): w = k mod 3 has line sums 0; for c in {1,2}, w - c has line sums -c != 0, so the
    points with k != c (mod 3) meet every line: in each solid at least 91 of them, in PG(4,9) at least 820 (Bose-Burton)."""
    assert smx['r'] == 0
    idx = {nm: i for i, (nm, _, _) in enumerate(smx['vars'])}; rows = list(smx['rows'])
    for x in smx['S']:
        ks = sorted(int(nm[1:].split('_')[0]) for nm in idx if nm[0] == 'a' and nm.endswith(f'_{x}'))
        for c in (1, 2):
            co = {idx[f'a{k}_{x}']: 1 for k in ks if k % 3 != c}; co[idx[f'N{x}']] = -91
            rows.append((co, 0, None, f'G1_{x}_{c}'))
    ks = sorted(int(nm[1:]) for nm in idx if nm[0] == 'n' and nm[1:].lstrip('-').isdigit())
    for c in (1, 2):
        rows.append(({idx[f'n{k}']: 1 for k in ks if k % 3 != c}, 820, None, f'G1g_{c}'))
    out = dict(smx); out['rows'] = rows; return out
