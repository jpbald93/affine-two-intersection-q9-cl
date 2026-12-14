# Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4: a machine-checked reduction

*Final version, 2026-12-11. The proofs and computations are those of the author's affine paper of 11 December 2026 and of his notes on Problem 9.2 of the same day, merged into one paper. Every certificate of both documents was re-checked from a fresh unpack for this version, and the searches were read rather than re-run; the two inputs the main theorem rests on are pinned at the certificate hashes `875a485` (287 820) and `fe101c1` (309 960) and the paper's numbers come from the run recorded in Section 13.*

## Abstract

A set of type (m,n) in AG(r,q) is a set of points meeting every line in m or in n points, both numbers occurring. We show that such a set is the same thing as a Cameron–Liebler line class of PG(r,q) with no line at infinity and exactly two weights on the affine points, with parameter (|X| − m $q^{r-1}$)/(n − m); that a class with two affine weights conversely determines its set; and that the n-secants through a point at infinity form, in the quotient space, a set of the same type. For q = 9 the Cameron–Liebler problem in PG(n,9), n ≥ 4, reduces, after the classification of the trivial and the known classes, to four pairs (residue, size) of PG(4,9). A class at one of them would be, once solid sections of parameter 40 and 41 are excluded, the class of 6-secants of a set of type (3,6) in AG(4,9); no such set exists, by the author's earlier theorem. The remaining case is closed here by an exact rational Farkas certificate over a column-generation relaxation whose solid sections are integer index distributions, with a solver-free exact branch and bound for the pricing step. Hence no Cameron–Liebler line class of PG(4,9) has size 287 820 or 309 960 at residue 0, nor their complements at residue 1; and, assuming Marshall's computation for PG(3,9), every Cameron–Liebler line class of PG(n,9), n ≥ 4, is trivial. What remains of the q = 9 case is A₉ itself: whether PG(3,9) has a line class with parameter 36 or 37.

## 1. Introduction

A set X of points of AG(r,q) is of type (m,n) with respect to lines if 0 ≤ m < n ≤ q, every line
meets X in exactly m or exactly n points, and both numbers occur. For r ≥ 3, Tallini Scafati [21]
showed that if both numbers are proper then q = s² is an odd square and {m,n} = {(q−s)/2, (q+s)/2},
with |X| = ($q^r$ ± $s^r$)/2 (we quote this through Durante [10, §2.2]); for r ≥ 3 the only sets with
m = 0 or n = q are a point and its complement [10, Prop. 11, Cor. 12]. Non-trivial examples in
dimension r ≥ 3 are not known. In affine planes they are rare: the sets of type (3,6) of AG(2,9)
were classified by Penttila and Royle [18], and an infinite family in AG(2,$3^{2e}$) arises from the
Cameron–Liebler line classes of Rodgers [19] and Feng–Momihara–Xiang [11].

A set L of lines of PG(3,q) is a Cameron–Liebler line class with parameter x if every line spread
contains exactly x lines of L; equivalently its characteristic vector lies in the span of the point
pencils [5, 17], and this second form is the definition in PG(r,q). Besides the trivial classes
there are infinite families in PG(3,q) with x = (q² ± 1)/2 [4, 11, 7, 14, 6, 2], and the existence
problem for other parameters is open; it is settled for q ≤ 5 [13]. Line classes of AG(r,q) were
introduced in [9, 8], and Ihringer [15, §4] attaches weights to a two-intersection set to obtain a
Boolean degree-one function, remarking that affine sets are treated the same way. In PG(r,q), r ≥ 4,
only trivial classes are known, and the author showed in [1] that there are no others for q = 7, 8.
For q = 9 the method of [1] gives:

> **([1, Theorem F], using Marshall's computation [16].)** Every Cameron–Liebler line class of
> PG(n,9), n ≥ 4, is trivial unless PG(3,9) has a class with parameter 36 or 46 and a class with
> parameter 37 or 45.

In that case exactly four pairs (residue, size) of PG(4,9) survive — (0, 287 820), (0, 309 960) and
their complements (1, 295 282), (1, 317 422) [1, Remark 9.1(2)] — and [1, §9] notes that a geometric
realisation of the integer solutions there would consist of a solid without class lines and a set of
type (3,6) in AG(4,9). The present paper connects the two problems, records the affine answer in dimension three (which is
[AG39]'s theorem, not a new result here), and closes the four pairs.

**Theorem 7.3.** There is no Cameron–Liebler line class of PG(4,9) with (r, |L|) = (0, 287 820) or
(0, 309 960), and hence none with (1, 295 282) or (1, 317 422).

**Theorem 8.2.** Assume Marshall's theorem [16]: PG(3,9) contains no set of type (2,5) with respect
to lines. Then every Cameron–Liebler line class of PG(n,9), n ≥ 4, is trivial; every Boolean
degree-one function on the Grassmann graph of k-spaces of PG(n',9), n' ≥ 5, is trivial; and every Cameron–Liebler line class of AG(n,9), n ≥ 4, is empty, the set of lines through a point, its complement, or the set of all lines.

The tools are these. In Section 3 a set of type (m,n) of AG(r,q) is identified with a line class of
PG(r,q) having no line at infinity and exactly two affine weights (§3, Theorems 1 and 2): this is the
affine form of Ihringer's device, with an explicit converse. Section 4 gives the parameter formula
and the quotient construction: the n-secants through a point at infinity form a set of the same type
in AG(r−1,q), which for q = 9, r = 3 turns a hypothetical (3,6)-set of AG(3,9) into line classes of
PG(3,9) with parameters 36, 37, 45, 46 and so into the hypothesis of [1, Theorem F]. Section 5 shows
that the counting system of [1] alone cannot exclude the four pairs — its integer solutions include
the counts a (3,6)-set would force — and Section 6 shows that once solid sections of parameter 40
and 41 are excluded the class is the 6-secant class of such a set. Section 7 proves Theorem 7.3: the
four pairs are empty, because the relaxation in which every solid section is an integer index
distribution is infeasible, and the infeasibility is certified exactly, without floating point and
without an external solver. Section 8 deduces Theorem 8.2. Section 9 records what cyclic searches
say about PG(3,9), Section 10 states what remains open, and the two appendices carry the
classification of the twelve prime-order classes of AΓL(3,9) with the planar catalogues, and the
solid-level analysis of sets meeting every line in 1 (mod 3) points.

The affine theorem of [AG39] is an input: it enters through Lemma 7.2, and without it the relaxation
of Section 7 is feasible (Section 7.4). Its three-line use is worth stating at the outset, because
it is the only place where the dimension-three affine result is needed: in a solid of parameter 36
or 45 the points of index −1, 0, 2 alone would form a plane and a set of type (3,6) in the affine
solid, and there is none.

## 2. Preliminaries

Let $\theta_d$ = ($q^{d+1}$−1)/(q−1), the number of points of PG(d,q); a point of PG(r,q) lies on $\theta_{r-1}$
lines and on ρ = (q⁴−1)(q³−1)/((q²−1)(q−1)) planes, and a plane lies in q+1 solids (for PG(4,q);
in general a plane of PG(r,q) lies in $\theta_{r-3}$ solids). Throughout, r is both the dimension of the affine space AG(r,q) and the residue of a class; the two
never occur in the same formula, and in the projective sections the dimension is written n or 4, so no
ambiguity arises. For a set L of lines let $u_P$ be the number of lines of L through the point P; Star(P) is the set of all lines through P and Line(U) the set of all
lines contained in a subspace U.

**Lemma 2.1.** A set L of lines of PG(r,q), r ≥ 3, is a Cameron–Liebler line class if and only if
there are rational weights $c_P$ with $\sum_{P\in \ell }$ $c_P$ = $\chi_L$(ℓ) for every line ℓ. The weights are unique;
with x = $\sum_P$ $c_P$, |L| = $x\theta_{r-1}$, $u_P$ = ($\theta_{r-1}$−1)$c_P$ + x, and $\sum_P$ $c_P^{2}$ = x($\theta_{r-1}$−x)/($\theta_{r-1}$−1).

*Proof.* The first statement is the definition. Let N be the point–line incidence matrix; then
$N^TN$ = ($\theta_{r-1}$−1)I + J is non-singular, which gives uniqueness. Summing $\chi_L$ = Nc over all lines gives
|L| = $\theta_{r-1}$x; summing the line sums through P gives $u_P$ = $\theta_{r-1}c_P$ + $\sum_{Q\ne P}$ $c_Q$; and
|L| = $\sum_\ell$ $\chi_L$(ℓ)² = $c^T$ $N^T$ N c = ($\theta_{r-1}$−1)Σ $c_P^{2}$ + x². *q.e.d.*

In PG(4,q) this reads |L| = θ₃C with C = Σ $c_P$; a solid T has parameter $x_T$ = c(T) = $\sum_{P\in T}c_P$ ∈ ℤ;
a plane π contains $m_\pi$ = (q+1)c(π) lines of L; a point P lies on $\sigma_P$ = (θ₃−1)$c_P$ + C lines of L; and
for P ∈ T, P ∈ π,

  $s_P^T$ = q(q+1)$c_P$ + $x_T$,   $n_P^\pi$ = q $c_P$ + c(π).

**Lemma 2.2 (residue and index).** (a) There is r ∈ {0,…,q} with $m_\pi$ ≡ r (mod q+1) for every plane π,
and C + qr/(q+1) ∈ ℤ. (b) For every point P there is $k_P$ ∈ ℤ with q(q+1)$c_P$ = (q+1)$k_P$ − r; for
P ∈ π, $n_P^\pi$ = $k_P$ + $j_\pi$ ∈ [0, q+1], where $j_\pi$ = ($m_\pi$ − r)/(q+1) ∈ ℤ.

*Proof.* [1, Lemmas 2.2 and 2.3]. *q.e.d.*

We call r the residue, $k_P$ the index of P and $j_\pi$ the type of π; a plane of type j has weight sum
c(π) = j + r/(q+1) and j ≥ 0.

**Lemma 2.3.** Let L be a class of PG(r,q), r ≥ 3, and H a hyperplane. (a) If L has no line in H, its
weights vanish on H and every point of H has degree x. (b) Line(H) is a class, with weight 1/(q+1) on
H and −1/(q(q+1)) elsewhere; unions and differences of disjoint classes are classes. (c) For r = 3, if L is disjoint from Line(H), the parameter of L ∪ Line(H) is x + 1, that of the
complement is q² + 1 − x, and a duality maps L to a class with the same parameter, exchanging point
degrees and plane degrees.

*Proof.* (a) The weights restricted to H have all line sums 0, and r−1 ≥ 2, so they vanish by the
non-singularity of Lemma 2.1; then $u_P$ = x. (b) A line of H has q+1 points of H, a line not in H one
point of H and q others, so the weight sums are 1 and 0. (c) The parameter of Line(H) is
θ₂/(q+1) − q³/(q(q+1)) = 1, that of all lines is q²+1. *q.e.d.*

**Lemma 2.4.** A set of affine lines of AG(r,q) is a class in the sense of [9, 8] (its characteristic
vector is a linear combination of affine point pencils) if and only if it is a line class of PG(r,q),
and then its weights vanish on H∞.

*Proof.* Extending affine weights by 0 on H∞ keeps every affine line sum and gives sum 0 on the lines
of H∞; conversely Lemma 2.3(a). *q.e.d.*

**Lemma 2.5 (counting a two-intersection set).** Let X be a set of points of AG(r,q), every line
meeting it in m or in n points. Then

  |X|² − |X|(1 + $\theta_{r-1}$(m+n−1)) + mn $q^{r-1}\theta_{r-1}$ = 0.  (1)

*Proof.* $\sum_\ell$ (|ℓ∩X|−m)(|ℓ∩X|−n) = 0 over the $q^{r-1}\theta_{r-1}$ affine lines, with $\sum_\ell$|ℓ∩X| = $\theta_{r-1}$|X|
and $\sum_\ell$|ℓ∩X|(|ℓ∩X|−1) = |X|(|X|−1). *q.e.d.*

## 3. Affine sets are line classes with two weights

**Theorem 1.** Let r ≥ 3, let H∞ be a hyperplane of PG(r,q) and AG(r,q) = PG(r,q) ∖ H∞.

(a) If X is a set of type (m,n) in AG(r,q), the set $L_X$ of affine lines meeting X in n points is a
line class of PG(r,q) with no line in H∞, with parameter

  x = (|X| − m $q^{r-1}$)/(n − m),

and with weight (q−m)/(q(n−m)) on X, −m/(q(n−m)) on the other affine points and 0 on H∞.

(b) Conversely, if L is a line class with no line in H∞ whose weights take exactly two values on the
affine points, then the affine points of larger weight form a set X of type (m,n) and L = $L_X$.

*Proof.* (a) Put α = (q−m)/(q(n−m)), β = −m/(q(n−m)) and $c_P$ = α on X, β on AG(r,q) ∖ X, 0 on H∞. An
affine line ℓ has one point at infinity and q affine points, k ∈ {m,n} of them in X, so
$\sum_{P\in \ell }c_P$ = kα + (q−k)β = (k−m)/(n−m), which is 1 for k = n and 0 for k = m; a line of H∞ has sum 0.
By Lemma 2.1, $L_X$ is a class, with parameter α|X| + β($q^r-$|X|) = (|X|−$mq^{r-1}$)/(n−m).

(b) By Lemma 2.3(a) the weights vanish on H∞; let α > β be the two affine values and X the affine
points of weight α. An affine line with k points in X has sum kα + (q−k)β ∈ {0,1}, so k takes at most
two values m < n, with k = n exactly on the lines of L. If only one value occurred, L would be empty
or all affine lines; by uniqueness its weights would then be 0, respectively 1/q, on every affine
point, contradicting the two values. Hence X is of type (m,n) and L = $L_X$. *q.e.d.*

**Remark 3.1.** (1) The complement AG(r,q) ∖ X has type (q−n, q−m), and its class is the set of affine
lines not in $L_X$. (2) A point P ∈ H∞ has degree x, and the $q^{r-1}$ affine lines through it partition
AG(r,q); if t of them meet X in n points then nt + m($q^{r-1}$−t) = |X|, so t = x — the count of
Theorem 1 seen directly. (3) For r = 3 the degrees on X, on the other affine points and on H∞ are
x + (q+1)(q−m)/(n−m), x − (q+1)m/(n−m) and x; in general replace q+1 by $\theta_{r-2}$. (4) The first half of
Theorem 1 is the affine form of the device of [15, §4]; the converse is the part we have not found in
the literature, and it is two lines from Lemma 2.1 and Lemma 2.3(a).

## 4. Sizes, the parameter, and a quotient

**Theorem 2.** Let r ≥ 3, q = s² an odd square, and X a set of type ((q−s)/2, (q+s)/2) in AG(r,q)
with |X| = ($q^r$ ± $s^r$)/2. Then $L_X$ has parameter ($q^{r-1}$ ± $s^{r-1}$)/2, and for every P ∈ H∞ the x
lines of $L_X$ through P, viewed as points of the quotient space AG(r,q)/P ≅ AG(r−1,q), form a set of
the same type.

*Proof.* Let q = s² and (m,n) = ((q−s)/2,(q+s)/2). The two roots of (1) are ($q^r$ ± $s^r$)/2, a direct
check; and x = (|X| − $mq^{r-1}$)/s = (($q^r$ ± $s^r$) − (q−s)$q^{r-1}$)/(2s) = ($q^{r-1}$ ± $s^{r-1}$)/2.

For the quotient, fix P ∈ H∞ and let T be the set of lines of $L_X$ through P, as points of
AG(r,q)/P. A line of the quotient is an affine plane π through P, partitioned by the q affine lines
of π through P. The section Y = π ∩ X is of type (m,n) in π: a set meeting every line of AG(2,q) in
the same number k of points has k ∈ {0,q}, and 0 < m < n < q. By (1) for r = 2, which reads
|Y|² − q²|Y| + q²(q²−1)/4 = 0, |Y| = (q² ± q)/2. The number of lines of $L_X$ through P inside π is
(|Y| − mq)/s = (±q + sq)/(2s) = s(s±1)/2, which is n or m. So T meets every line of the quotient in m
or n points, and both occur, since a set meeting every line of AG(r−1,q), r−1 ≥ 2, in one fixed
number of points meets it in 0 or q. *q.e.d.*

For q = 9 we have s = 3, (m,n) = (3,6), |X| ∈ {351,378} and x ∈ {36,45} when r = 3. **Corollary 3.**
A set of type (3,6) in AG(3,9) gives line classes of PG(3,9) with parameters 36, 37, 45 and 46: $L_X$
and $L_X$ ∪ Line(H∞), and their complements. So 36 and 37 would both be realised: this is the exceptional case of [1, Theorem F], and the four pairs of [1, Remark 9.1(2)] would be the only ones left.

*Proof.* Theorem 2 with r = 3 gives parameter 36 (351 points) or 45 (378); Lemma 2.3(c) adds
Line(H∞) (37, 46) and takes complements (45, 46 and 37, 36). *q.e.d.*

**Remark 4.1.** A direct enumeration of 0 ≤ m < n ≤ 9, 1 ≤ |X| ≤ 728 under (1), the integrality of
the two affine degrees and of the number of n-lines, and x ∈ {36,45}, leaves only (3,6,351) and
(3,6,378); this is an independent check of Tallini Scafati's restriction at q = 9. For 351 points every
plane section has 36 or 45 points, and the nine planes of a parallel class partition X, so each
parallel class has six sections with 36 points and three with 45. In $L_X$ the affine planes have
degrees 30 and 60 and the plane at infinity degree 0; the points have degree 56 on X, 26 off it and
36 on H∞. The planar sections are those of [18].

**Remark 4.2.** Counting alone does not force the affine structure: in the counting relaxation of
[1, §6] for a class of parameter 36 with a plane without class lines, the certified linear-programming
bounds still allow point degrees other than 26, 36 and 56. The integer solutions of that relaxation that we found have the degree distributions of the dual of $L_X$ and of $L_X$ ∪ Line(H∞) for |X| = 351
(Section 5).

### 4.1 A projective form

**Proposition 4.3.** AG(3,9) contains a set of type (3,6) if and only if PG(3,9) contains a point P₀
and a set Z of points not containing P₀ such that every line through P₀ meets Z in exactly 3 points
and every other line meets Z in 2 or 5 points. Such a Z has 273 points, and every plane not through
P₀ meets it in 26 or 35 points.

*Proof.* Let X be of type (3,6) with 351 points (replace X by its complement if |X| = 378). Apply a
duality δ, let P₀ = $\pi \infty^\delta$ and let Z be the set of images of the 273 affine planes that meet X in 45
points. A line through P₀ is the image of a line ℓ ⊂ π∞; the planes through ℓ are π∞ and a parallel
class, three of whose planes meet X in 45 points. Any other line is the image of an affine line ℓ
meeting X in k ∈ {3,6} points; the ten planes through ℓ are affine and $\sum_{\sigma \supset \ell }$|σ∩X| = 9k + 351, so if
s of them have 45 points then 360 + 9s = 9k + 351 and s = k−1 ∈ {2,5}.

Conversely let P₀ and Z be as stated. The lines through P₀ partition the other points, so
|Z| = 91·3 = 273. Put c = 4/15 on Z, c = −1/15 on the other points ≠ P₀, and $c_{P_{0}}$ = −2/5. A line
through P₀ has weight sum −2/5 + (4·3−6)/15 = 0; another line with k points in Z has sum
(5k−10)/15 ∈ {0,1}. By Lemma 2.1 the lines of sum 1 form a class L′ with parameter
273·4/15 − 546/15 − 2/5 = 36, in which P₀ has degree 90·(−2/5) + 36 = 0. A plane σ does not contain P₀ meets Z in a
set of type (2,5) of PG(2,9); counting points and pairs on its 91 lines gives |σ∩Z|² − 61|σ∩Z| + 910 = 0,
so |σ∩Z| ∈ {26,35}, and the degree of σ in L′ is (50|σ∩Z| − 910)/15 ∈ {26,56}. By Lemma 2.3(c) the
dual of L′ is a class with parameter 36, no line in the plane $P_{0}^\delta$, and exactly two degrees, 26 and
56, elsewhere; by Theorem 1 the points of degree 56 form a set of type (3,6) in AG(3,9). *q.e.d.*

So a set of type (3,6) in AG(3,9) is a pointed version of the sets of type (2,5) that Marshall
excluded [16]: the 91 lines through P₀ meet Z in 3 points instead of 2 or 5. Marshall's search does
not cover it, but his encoding applies with this one change; the corresponding CNF (254 072
variables, 1 243 610 clauses) is in the author's package and was not solved. It is not needed here:
[AG39] settles the affine question unrestricted.

## 5. Counting cannot exclude the pairs

Let A₉ = {x ∈ {26,30,32,36,37} : PG(3,9) has a line class with parameter x or 82−x}. Let L be a class of
PG(4,9) at one of the four pairs. We use the conventions of [1, §§3, 9]: a class
of PG(4,9) with |L| = θ₃C has residue r ≡ 10C (mod 10), a point P has index $k_P$ with
$c_P$ = ($10k_P$ − r)/90, a solid section with parameter x gives the point P inside it the degree
$10k_P$ − r + x, a plane has type j if its weight sum is j + r/10, and a line of type t is the
multiset of the indices of its ten points, with $\sum_{P\in \ell }k_P$ = r + $9\chi_L$(ℓ).

**Proposition 5.1.** Let X be a set of type (3,6) in AG(4,9) = PG(4,9) ∖ H with |X| = 3240, and put
X̄ = AG(4,9) ∖ X.

(a) $L_X$ has 287 820 lines, parameter C = 351 and residue 0; the indices are 2 on X, −1 on X̄ and 0 on
H. Its solid sections are H (parameter 0) and, in each of the 820 parallel classes of affine solids,
six solids meeting X in 351 points (parameter 36) and three meeting it in 378 points (parameter 45).
Every affine plane meets X in 36 points (type j = 3) or 45 points (j = 6); the planes of H have j = 0.

(b) $L_X$ ∪ Line(H) has 295 282 lines and residue 1; the indices are 2, −1 and 1, the solid parameters
82 (H), 37 and 46, and the planes of H have j = 9.

(c) For |X| = 3321 the same holds with 309 960 and 317 422 lines, the *frequencies* of 351 and 378, of 36 and 45 (of 37 and 46), and of the plane types 3 and 6
exchanged — the assignments stay as in (a): 351 points still give parameter 36 and 378 give 45.

*Proof.* The sizes are those of Theorem 2 with r = 4 (|X| = (6561 ± 81)/2), and |$L_X$| = xθ₃ = 351·820.
The weights 2/9, −1/9, 0 of Theorem 1 give the indices; for (b) add the weights of Line(H) (Lemma
2.3(b)), 1/10 on H and −1/90 elsewhere, which gives r = 1 and indices 2, −1, 1. Every affine solid S
meets X in a set of type (3,6) of S ∖ H ≅ AG(3,9), so |S∩X| ∈ {351,378}, and $L_X$ ∩ Line(S) = $L_{S\cap X}$
has parameter 36 or 45 (Theorem 2). The nine solids of a parallel class partition X, so
351a + 378(9−a) = 3240 and a = 6. Planes: as in Section 4, |π∩X| ∈ {36,45}, with weight sums
(3|π∩X| − 81)/9 ∈ {3,6}. In (b) every affine solid gains the 91 lines of its plane at infinity, and H
gains all its lines. *q.e.d.*

The 62 non-zero unknowns of the resulting counts — the numbers of points of each index, solids of
each parameter and planes of each type, and the three kinds of incident pairs — are written down in
the verification package (`ag4_point.py`) and evaluated in exact rational arithmetic on two
implementations of the line–flag system of [1, §9.1] for A = {26,30,36,37} at all four pairs,
including the bound display and the rows of [1, Lemma 9.2]. No row and no bound is violated at any of
the four pairs (Section 13). As controls, for A = {26,30,36} and A = {26,30,37} the same counts are
not solutions: the parameter 45 (respectively 36) is not admitted, and [1, Lemma 9.2(a)] forbids a
plane without class lines in a solid of parameter 36 when 37 is not admitted — which agrees with the
certificates of [1] for those sets.

**Theorem 5.2.** No certificate over the counting system of [1, §9.1] alone — its rows, its bound
display and the rows of [1, Lemma 9.2] — excludes the four pairs.

*Proof.* The counts of Proposition 5.1 are a non-negative integer solution of that system at each of
the four pairs, as evaluated in Section 13; a certificate would exclude every solution. *q.e.d.*

Theorem 5.2 is the precise form of Theorem D(a) of the author's earlier draft, which this paper replaces. It is not in contradiction with Theorem
7.3: what excludes the pairs is the integrality of the solid types together with [AG39], neither of
which the counting system can express — the solid types of Section 7 are distributions inside a
solid, and [AG39] enters through Lemma 7.2. The two statements are about different systems, and that
difference is what Section 7 supplies.

**Lemma 5.3.** Let L be a class of PG(4,9) at one of the four pairs, and put $k_H$ = r. If the points of
L have only the indices −1, $k_H$ and 2, then the points of index $k_H$ form a solid H, the points of
index 2 form a set X of type (3,6) in AG(4,9) = PG(4,9) ∖ H, and L = $L_X$ if r = 0, L = $L_X$ ∪ Line(H) if
r = 1.

*Proof.* The numbers $n_{-1}$, $n_{k_H}$, n₂ satisfy Σ $n_k$ = θ₄, Σ $c_k$ $n_k$ = C and Σ $c_k^{2}$ $n_k$ = C(θ₃−C)/(θ₃−1)
(Lemma 2.1), with $c_k$ = (10k−r)/90; this gives $n_{k_H}$ = 820 and {n₂, $n_{-1}$} = {3240, 3321}. A line with
a, b, c points of index 2, −1, $k_H$ has a+b+c = 10 and index sum 2a − b + $k_H$ c = 3a + (1+$k_H$)c − 10 ∈
{r, r+9}; in both cases this forces c ≡ 1 (mod 3), in particular c ≥ 1. So the 820 = θ₃ points of
index $k_H$ meet every line, and by the theorem of Bose and Burton [3] they form a hyperplane H. A line
of H has c = 10, a = 0 and index sum $10k_H$, so it lies in L exactly when r = 1. Every other line has
c = 1, hence a ∈ {3,6}, and it lies in L exactly when a = 6. *q.e.d.*

This makes precise the remark in [1, §9] on its integer solutions at these pairs.

## 6. Excluding solid sections of parameter 40 and 41

The linear relaxation alone does not force three indices. It does once the solid parameters next to
(q²±1)/2 are excluded.

**Theorem 6.1.** Let L be a line class of PG(4,9) whose solid sections have parameters as in [1,
Theorem F] with 36 and 37 both admitted — that is, in {26, 30, 36, 37, 40, 41}, their complements, and
the trivial values — at one of the four pairs. If no solid section of L has parameter 40 or 41 (for
r = 0), respectively 41 or 42 (for r = 1), then L = $L_X$, respectively L = $L_X$ ∪ Line(H), for a set X
of type (3,6) in AG(4,9) = PG(4,9) ∖ H.

*Proof.* Every such class gives a non-negative integer solution of the line–flag system with the bound
display and the rows of [1, Lemma 9.2], now with N₄₀ = N₄₁ = 0 (respectively N₄₁ = N₄₂ = 0). For this
system every non-negative integer solution has $\sum_{k\notin\{-1,k_H,2\}}$ $n_k$ = 0 once an exact upper bound below 1 is certified for that sum — and exact weak duality certifies one at each of the four pairs (the largest, 1.16·10⁻³, is still far below 1): the multipliers are the floating-point
duals of a scaled simplex solve, taken as exact dyadic rationals, and the bound
$\sum_i$ $y_i$·$\mathrm{side}_i$ + $\mathrm{max\_box}$(e − $A^T$ y)·z is evaluated in rational arithmetic. The multipliers are stored
(one file per pair and implementation), and the same script with `CHECK=file` rebuilds the system and
re-evaluates the bound from the stored multipliers without any solver; as a control, the same
multipliers give bounds above 10⁶ when the exclusion is dropped. Since the $n_k$ are integers,
$n_k$ = 0 for k ∉ {−1, $k_H$, 2}, and Lemma 5.3 applies. *q.e.d.*

Both exclusions are needed, on the evidence of two recorded controls of the earlier draft: with only
N₄₀ = 0 the floating-point optimum is 5353.5, and with N₄₁ = N₅₆ = 0 (the second control) it is 5412.9.
These are optima of the relaxed linear programs, not bounds obtained with fixed multipliers. For r = 1 the excluded parameters are the complements of those for r = 0, as they should be,
since the classes of residue 1 are the complements of those of residue 0.

**Corollary 6.2.** Assume [16]. If AG(3,9) contains no set of type (3,6), then [1, Theorem F] holds
with its hypothesis replaced by: no class of PG(4,9) at the four pairs has a solid section with
parameter 40, 41 or 42. In other words, the case left open by [1] splits into Problem 10.1 and the
question whether a class at these pairs can have such a section.

*Proof.* If 36 and 37 are not both realised, [1, Theorem F] applies. Otherwise only the four pairs
survive [1, Remark 9.1(2)]; a class there without such sections is $L_X$ or $L_X$ ∪ Line(H) by Theorem
6.1, and X restricts to a set of type (3,6) in an affine solid, which does not exist by [AG39]. *q.e.d.*

**Remark 6.3.** Without the exclusion the relaxation does not force three indices. At (0, 287 820),
maximising $\sum_{k\notin\{-1,0,2\}}$ $n_k$ over the line–flag system gives 5412.9 (floating point), with the
indices −2, −1, 0, 1, 3 and solid parameters 0, 36, 40, 45, 81 in the optimum; adding a solid without
class lines does not change it, and each of $n_{-3}$, $n_{-2}$, n₁, n₃, n₄ can be positive. In every such
optimum the solids of parameter 40 or 41 carry the other indices, and Theorem 6.1 shows that this is
the only way out. Integer searches with CP-SAT (on the point, solid and plane part of the system) and
HiGHS (on the whole system, with the point, solid and plane unknowns integer) for a solution with
another index found none, but did not finish within 40 and 95 minutes; they are reported as
unfinished searches, not as evidence.

## 7. The four pairs are empty

Throughout this section r = 0, L ∈ {287 820, 309 960}, C = L/820 ∈ {351, 378}, and S = {0, 1, 36, 40,
41, 45, 56, 80, 81} is the set of admissible solid parameters. It is the set of x with 0 ∈ R₉(x), where $R_q$(x) ⊆ {0,…,q} is
the residue set of the modular equality of Gavrilyuk and Metsch [12] (C(x,2) + m(m−x) ≡ 0 mod q+1 for a
plane with m lines of the class): R₉(x) contains 0 exactly for x = 0, 1, 36, 40, 41, 45, 56, 80, 81, and
0 ∉ R₉(x) for x = 26, 30, 32, 37, 46, 50, 52, 82. The solid section of a class of residue 0 with
parameter x is a class of PG(3,9) with residue x mod 10, so the modular equality alone removes the
others; Marshall's theorem is not used to form S. A non-trivial class of PG(3,9) has x or 82 − x in
{26, 30, 32, 36, 37, 40, 41} [1, §9].

### 7.1 The system

We take the system Σ of [1, §9.1] on points, solids and planes — no line flags — for q = 9, residue 0
and the size L, with the admissible solid parameters S, the unknowns $n_k$ (points by index), $N_x$
(solids by parameter), $M_j$ (planes by type), $a_{k,x}$, $e_{x,j}$ and $b_{k,j}$ (the three kinds of incident
pairs), their moment rows, and the certified per-solid bounds $\mathrm{lo}_{k,x}N_x$ ≤ $a_{k,x}$ ≤ $\mathrm{hi}_{k,x}N_x$ of
[1, §9.1]. At (0, 287 820) it has 322 unknowns and 429 rows, of which 108 rows are the bound display; with
the plane profiles of §7.2 it has 1 720 unknowns and 529 rows; the master relaxation of §7.4 adds one
column per solid type (185 for 287 820, 109 for 309 960) and 52 link rows, giving 1 905 unknowns and
581 rows. These are not the numbers of the line–flag system of Theorem 5.2 (38 610 unknowns, 34 540
rows plus the Lemma 9.2 rows); Section 13 keeps the two apart.

### 7.2 Plane profiles

**Lemma 7.1.** For a plane π of type j the parameters of the ten solids through π sum to
C + 9j + 9r/10.

*Proof.* $\sum_{T\supset \pi }$ $x_T$ = $\sum_{T\supset \pi }$ $\sum_{P\in T}$ $c_P$ = 10c(π) + (C − c(π)) = C + 9c(π), and c(π) = j + r/10. *q.e.d.*

We keep, for every j, a variable $y_{j,p}$ ≥ 0 for each multiset p of ten admissible solid parameters
with the right sum, and the rows $\sum_p$ $y_{j,p}$ = $M_j$ and $\sum_p$ $\mathrm{mult}_x$(p) $y_{j,p}$ = $e_{x,j}$. At
(0, 287 820) there are 1398 such multisets; the count and the rows are re-derived independently in
Section 13.

### 7.3 Solids with indices −1, 0, 2 only

**Lemma 7.2.** Let r = 0 and let T be a solid with parameter x ∈ {36, 40, 41, 45}. Assuming [AG39], T
contains a point of index outside {−1, 0, 2}.

*Proof.* With $c_k$ = k/9 the in-solid identities $\sum_{P\in T}c_P$ = x and $90\Sigma_{P\in T}c_P^{2}$ = 91x − x² determine
$p_{-1}$, p₀, p₂; they give p₀ = 820 + (1/2)(9x − (9/10)(91x − x²)), which is 91 for x ∈ {36,45} and 82 for
x ∈ {40,41}. A line of T with u points of index 0 and t of index 2 has index sum 3t + u − 10 ∈ {0,9},
so u ∈ {1,4,7,10}: the index-0 points meet every line. For x ∈ {40,41} this contradicts Bose–Burton
[3]; for x ∈ {36,45} they form a plane π, every line not in π has 3t − 9 ∈ {0,9}, so the index-2
points form a set of type (3,6) in T ∖ π ≅ AG(3,9), contradicting [AG39]. *q.e.d.*

### 7.4 Solid types and the master relaxation

For x ∈ X = {36, 40, 41, 45, 56} a **solid type** is an integer vector $(p_k)_{k}$ with

  $\sum_k$ $p_k$ = 820,  $\sum_k$ k $p_k$ = 9x,  $\sum_k$ k² $p_k$ = (9/10)(91x − x²),  $\mathrm{lo}_{k,x}$ ≤ $p_k$ ≤ $\mathrm{hi}_{k,x}$,

and, for x ∈ {36,40,41,45}, $\sum_{k\notin\{-1,0,2\}}$ $p_k$ ≥ 1 (Lemma 7.2). The three equations hold in every
solid: with $w_P$ = $k_P$/9 the solid's parameter is $\sum_{P\in T}w_P$, the in-solid degree of P is $90w_P$ + x,
and counting ordered pairs of meeting lines of the class inside T (each line of a class of parameter
x of PG(3,9) meets 10x + 80 others) gives $\sum_{P\in T}w_P^{2}$ = (91x − x²)/90. So the index distribution of
every solid of parameter x ∈ X is a solid type, and the numbers $\lambda_\tau$ ≥ 0 of solids of type τ satisfy

  $a_{k,x}$ = $\sum_\tau$ $p_k$(τ) $\lambda_\tau$,   $N_x$ = $\sum_\tau$ $\lambda_\tau$.   (∗)

The **master relaxation** is Σ + the plane profiles + (∗) with λ ≥ 0 and one column per type τ, the
columns bounded by 0 ≤ $\lambda_\tau$ ≤ 7381.

**Theorem 7.3.** For L = 287 820 and L = 309 960 the master relaxation is infeasible. Hence PG(4,9)
has no Cameron–Liebler line class with (r,|L|) = (0, 287 820) or (0, 309 960).

*Proof.* The certificate has four parts.

(1) For a finite list T₀ of types (185 for L = 287 820, 109 for L = 309 960) the restricted master is
infeasible: an exact rational Farkas certificate y exists, and a check in rational arithmetic — the
function of [1] and a separate re-implementation — gives LB − UB = 1, where LB = $\sum_i$ $y_i$·(row bound)
and UB is the maximum of ($A^T$ y)·v over the variable box.

(2) Shift y on the row $N_x$ = $\sum_\tau$ $\lambda_\tau$ by $\delta_x$ = 1/(20·7381). This costs at most $\delta_x$·7381 per x; the
shifted certificate still has LB − UB = 3/4, checked exactly.

(3) A column τ ∉ T₀ enters UB with coefficient −$\sum_k$ $y_{k,x}p_k$(τ) − $y_{N_x}$ − $\delta_x$. For every x ∈ X we
prove $\sum_k$ $y_{k,x}p_k$(τ) + $y_{N_x}$ ≥ −$\delta_x$ for all types: subtract from $y_{k,x}$ the best quadratic
α + βk + γk² (this changes no type's value, by the moment equations), round the coefficients down to
integers after scaling (valid since $p_k$ ≥ 0) and minimise exactly with an integer solver. New
violators found on the way were added to T₀ and steps 1–3 repeated. An independent run of the same
minimisation in floating point gives the same minima, and a rerun of the whole procedure from an
empty list of types certifies again.

(4) The pricing claim of step 3 is also proved without a solver, by an exact branch and bound in
rational arithmetic: the bound at a node is the exact minimum of the linear relaxation (real $p_k$ in
the node's box, the three moment equations, and $\sum_{k\notin\{-1,0,2\}}$ $p_k$ ≥ 1), computed by enumerating all
basic solutions with rational arithmetic; branching is on a fractional coordinate of a minimising
vertex. The relaxation alone suffices for most x; integrality is needed for x = 36 and 56 at
L = 287 820 (145 and 39 nodes) and for x = 45 and 56 at L = 309 960 (95 and 7 nodes); about a minute
in total. No listed type had to be excluded.

So every column has non-positive coefficient or lies in T₀, the certificate holds for the full
master, and the master is infeasible. *q.e.d.*

With step 4 the verification uses no floating point and no external solver: only the construction of
the master and rational arithmetic. The certificates (types, y as exact fractions, δ) are
`cert_dw_0_287820.json` and `cert_dw_0_309960.json`; a checker rebuilds the master from [1]'s code,
verifies the shifted Farkas inequality exactly and re-runs the pricing. The branch and bound of step 4
is the proof of the pricing; the integer solver of step 3 and its floating-point cross-check are how
the multipliers and T₀ were found and are not part of the verification.

### 7.5 What the certificate needs

Ablations with the floating-point column generation (phase-one value at convergence):

| ingredients | L = 287 820 | L = 309 960 |
|---|---|---|
| Σ + profiles + types (as in Theorem 7.3) | 0.0011 | 0.0021 |
| same + the ternary blocking row of Lemma 12.1(b) per solid | 0.063 | 0.032 |
| without the plane profiles | 5·10⁻¹² | — |
| without Lemma 7.2 for x ∈ {36,45} (i.e. without [AG39]) | 2·10⁻¹⁰ | 6·10⁻¹¹ |
| without Lemma 7.2 at all | 2·10⁻¹¹ | −1·10⁻¹² |
| without the per-solid bounds | 2·10⁻⁴ | 1·10⁻¹¹ |

These are floating-point diagnostics, not proofs: a phase-one value near zero means only that the
floating-point procedure did not converge to a certificate. What they show is which ingredients the
*documented* proof uses. The exact certificates were produced for the first line, whose ingredients
are [1] (system, admissible parameters of PG(3,9), per-solid bounds), Lemma 7.1 and Lemma 7.2
(Bose–Burton and [AG39]); the rows of Lemma 12.1 are not among them, and neither are Marshall's rows
nor the point-star or mod-3 rows. That the same procedure, run with Lemma 7.2 removed, stops at a
restricted master that its exact solver finds feasible is a negative control on the procedure: it
produces no certificate when the [AG39] input is removed, so the difference the certificate records is
that input. It is not a proof that the relaxation without Lemma 7.2 is feasible — the two sizes were
not decided exactly — and the paper does not claim that.

### 7.6 The system is not empty by construction

The trivial classes of PG(4,9) sit in the system. Star(P) has L = 820, P of index 9, the 820 solids
through P of parameter 1, a plane through P of type j = 1 with profile 1¹⁰, and a plane not through P
of type 0 with profile 1 0⁹; the complement of Line(H) has L = 597 780, index 0 on H and 1 elsewhere,
H of parameter 0, the other solids of parameter 81, the planes of H of type 0 and the others of type
9. Both satisfy all 529 rows of Σ with the bounds and the plane profiles exactly, by evaluation in
rational arithmetic (Section 13). This is the positive control: the system excludes the two pairs by
arithmetic, not by having no solutions at all.

## 8. Assuming Marshall: PG(n,9), n ≥ 4, is trivial

**Lemma 8.1.** Assume Marshall's theorem [16]. If A₉ does not contain both 36 and 37, then every
Cameron–Liebler line class of PG(n,9), n ≥ 4, is trivial.

*Proof.* This is [1, Theorem F] together with its residue analysis: for the two possible sets A =
{26,30,32,36} and A = {26,30,32,37}, the residues other than 0, 1, 5, 6 are impossible, r ∈ {5,6} is
refuted by the sieve and the certificates, and r ∈ {0,1} has no non-negative real solution for the
surviving pairs; see [1, §9.2–9.3]. *q.e.d.*

**Theorem 8.2.** Assume Marshall's theorem [16]. Then every Cameron–Liebler line class of PG(n,9),
n ≥ 4, is trivial; every Boolean degree-one function on the Grassmann graph of k-spaces of PG(n',9),
n' ≥ 5, 2 ≤ k ≤ n'−2, is trivial; and every Cameron–Liebler line class of AG(n,9) is empty, the set
of lines through a point, its complement, or the set of all lines.

*Proof.* If A₉ does not contain both 36 and 37, Lemma 8.1 applies. If it does, [1, Remark 9.1(2)]
leaves exactly the pairs (0,287 820), (0,309 960), (1,295 282) and (1,317 422); Theorem 7.3 excludes
the first two, and the last two are their complements (Lemma 2.3(b), with |L| = 605 242 − L). In both
cases every class of PG(n,9), n ≥ 4, is trivial, and the two further statements are derived from that
in [1, Theorem F] (Filmus's propagation and the affine dictionary of [8]). *q.e.d.*

**Remark 8.3.** The notes' Section 1 gives an independent route to a part of this, using Marshall
alone: if a set of type (3,6) existed in AG(n,9), n ≥ 4, the 6-secant directions at an affine point
outside it would form a set of type (2,5) in PG(n−1,9), which does not exist; hence AG(n,9) has no
such set without [AG39]. That route does not touch the four pairs — it produces no class at them —
and it is recorded as an independent check of Corollary 6.2's hypothesis, not used in Theorem 8.2.

**Remark 8.4.** Theorem 8.2 removes the condition on 36 and 37 from [1, Theorem F] and leaves the
Marshall hypothesis. Without Marshall, [1] still leaves the possibility that PG(3,9) has a class of
parameter 32 (or 50); whether it does is open.

## 9. Classes of PG(3,9) invariant under a cyclic group

Let G = ⟨g⟩ be a cyclic group of collineations of PG(3,9). By Lemma 2.1 the weights of a
G-invariant class are G-invariant, so they are constant on point orbits, and the class is a union of
line orbits. With $u_i$ the degree on the i-th point orbit and $s_j$ ∈ {0,1} for the j-th line orbit, the
class exists if and only if the integer system

  $u_i$ ≡ ν (mod 10),  0 ≤ $u_i$ ≤ 91,
  $\sum_i$ $B_{ij}$($u_i$ − x) = 90 $s_j$  for every line orbit j,
  $\sum_j$ |$O_j$| $s_j$ = 91x

is solvable, where $B_{ij}$ is the number of points of the i-th orbit on a line of the j-th orbit. We
used two families of groups: the subgroups of order at least 4 of a Singer cycle of PG(3,9) (order
820), and the subgroups of order at least 13 of the group v ↦ ωv, ω a primitive element of GF(729),
acting on AG(3,9) and fixing π∞ (order 728); for each parameter x both admissible residues ν were
run. Every solution returned is checked directly from the definition. As controls, the searches find
the known classes with x = 40 [19, 11] and x = 41 [4]. The models solved with a mixed-integer solver
give the same answer for every Singer subgroup and for the multiplicative subgroups of order at least
52; for the orders 28, 26, 14 and 13 the solver reached its time limit. A third check uses no solver:
a short exhaustive enumeration of the same integer system, assigning the orbit values one at a time
and pruning by the possible range of each line-orbit sum and by the size condition, finishes in
seconds for 11 of the 21 groups and reproduces the table there, including the control solutions; for
the larger orbit systems it did not finish within 4 minutes (Section 13 records this as a search, not
a proof).

| group | order | point orbits | line orbits | outcome |
|---|---|---|---|---|
| mult.1 | 728 | 3 | 12 | none |
| mult.2 | 364 | 4 | 22 | none |
| mult.4 | 182 | 6 | 42 | x = 40, 41 found |
| mult.7 | 104 | 15 | 84 | none |
| mult.8 | 91 | 10 | 82 | x = 40, 41 found |
| mult.13 | 56 | 27 | 156 | none |
| mult.14 | 52 | 22 | 154 | none |
| mult.26 | 28 | 40 | 286 | none |
| mult.28 | 26 | 36 | 294 | x = 40, 41 found |
| mult.52 | 14 | 66 | 546 | x = 40, 41 found |
| mult.56 | 13 | 64 | 574 | x = 40, 41 found |
| Singer1 | 820 | 1 | 10 | none |
| Singer2 | 410 | 2 | 20 | none |
| Singer4 | 205 | 4 | 38 | none |
| Singer5 | 164 | 5 | 46 | none |
| Singer10 | 82 | 10 | 92 | none |
| Singer20 | 41 | 20 | 182 | x = 41 found |
| Singer41 | 20 | 41 | 410 | none |
| Singer82 | 10 | 82 | 820 | none |
| Singer164 | 5 | 164 | 1 558 | none |
| Singer205 | 4 | 205 | 1 886 | none |

: Cyclic groups of PG(3,9): orbit counts and outcome for the parameters x ∈ {26,30,32,36,37} and
x = 40, 41. "none" means the integer system is infeasible. No group tested admits a class with
parameter 26, 30, 32, 36 or 37. Four entries (mult.26, Singer164, Singer205 and one residue of
mult.56) rest on one solver; the headline does not use this table.

## 10. What remains open: A₉

**Problem 10.1.** Does PG(3,9) have a Cameron–Liebler line class with parameter 36? Does it have one with parameter 37?

A positive answer gives the last non-trivial line classes of PG(3,9) and completes the q = 9 case
apart from Marshall; a negative answer completes it outright. The two questions are not equivalent: a class with parameter 36 that has a plane without class
lines gives, on adding Line(H), one with parameter 37 (Lemma 2.3), and a class with parameter 37 that
contains all lines of a plane gives one with parameter 36; but a class with parameter 36 need not have
such a plane, and nothing here decides whether all of them do. By Theorem 1 and Corollary 3 a set of
type (3,6) in AG(3,9) would produce both; by [AG39] there is no such set, so no answer to Problem 10.1
comes from the affine side.

This is the same question that the author's earlier draft put as four separate problems; in this paper
it is one problem, because the first two of them are answered ([AG39] and Theorem 7.3) and the last two
are the two halves of 10.1.

## 11. Appendix A: the twelve prime-order classes of AΓL(3,9)

Every non-trivial group of collineations of AG(3,9) contains an element of prime order, so a set with
non-trivial stabiliser has one whose order is prime. The collineation group is AΓL(3,9); write its
elements as g(v) = $Av^\sigma$ + b with A ∈ GL(3,9), σ ∈ Aut(GF(9)) = {1, a ↦ a³} and b ∈ GF(9)³.

**Lemma 11.1.** Every subgroup of prime order of AΓL(3,9) is conjugate to the group generated by one
of the twelve maps of Table 2.

*Proof.* |AΓL(3,9)| = 2·9³·|GL(3,9)| and |GL(3,9)| = 728·720·648 = 2¹⁰·3⁶·5·7·13, so the primes are
2, 3, 5, 7, 13, and for p ∈ {5,7,13} the Sylow p-subgroups have order p and are conjugate. Let g have
order 2: since 2 is prime to the characteristic, the midpoint (v+g(v))/2 is fixed, so after a
translation g(v) = $Av^\sigma$. If σ = 1 then A² = I and A is conjugate to diag(±1,±1,±1): three classes,
by the dimension of the (−1)-eigenspace. If σ ≠ 1 then $AA^\sigma$ = I, so A = C($C^\sigma$)⁻¹ for some C (Hilbert's
Theorem 90 for GL₃), and conjugating by v ↦ Cv turns g into v ↦ $v^\sigma$. Let g have order 3: then
g ∈ AGL(3,9), A³ = I, so N = A−I satisfies N³ = 0, and A is I, a transvection or a regular unipotent
element. If A = I, g is a translation and GL(3,9) is transitive on non-zero vectors. If A = J₃ is
regular unipotent, g³(v) = v + N²b, so g has order 3 only if b ∈ ker N² = Im N, and then g has a
fixed point and is conjugate to v ↦ J₃v. If A is a transvection we may take Nv = v₃e₁; conjugating by
translations changes b by Im N = ⟨e₁⟩, and the centraliser of N acts on b + ⟨e₁⟩ with orbits {0},
{b₃ = 0 ≠ b₂} and {b₃ ≠ 0}, which gives the remaining classes. *q.e.d.*

| p | generator | fixed points | orbits on points | orbits on lines | outcome |
|---|---|---|---|---|---|
| 2 | v ↦ −v | 1 | 365 | 3 731 | none: point reflection on the planes through 0 |
| 2 | diag(−1,−1,1) | 9 | 369 | 3 731 | none: point reflection on the planes v₃ = c |
| 2 | diag(−1,1,1) | 81 | 405 | 3 771 | none: reflection on the planes containing e₁ |
| 2 | v ↦ v³ (Baer) | 27 | 378 | 3 744 | none: the 13 planes over GF(3) through 0 |
| 3 | v ↦ v + e₁ | 0 | 243 | 2 511 | none: translation on the planes containing e₁ |
| 3 | v ↦ v + v₃e₁ | 81 | 297 | 2 565 | none: translation on the planes v₃ = c ≠ 0 |
| 3 | v ↦ v + v₃e₁ + e₂ | 0 | 243 | 2 511 | none: translation on the planes v₃ = c |
| 3 | v ↦ v + v₃e₁ + e₃ | 0 | 243 | 2 457 | none: translation on the quotient by e₁ |
| 3 | v ↦ J₃v | 9 | 249 | 2 463 | none: transvection on the quotient by e₁ |
| 5 | B ⊕ 1 | 9 | 153 | 1 475 | none: B on the planes v₃ = c |
| 7 | v ↦ m₁₀₄v | 1 | 105 | 1 053 | none (two solvers) |
| 13 | v ↦ m₅₆v | 1 | 57 | 567 | none (two solvers) |

: Representatives of the subgroups of prime order of AΓL(3,9) and the outcome of the search for
invariant sets of type (3,6); m is a primitive element of GF(729) acting on GF(9)³ and B ∈ GL(2,9)
has order 5.

**Theorem 11.2.** A set of type (3,6) in AG(3,9), if one exists, is fixed by no non-trivial
collineation of AG(3,9).

*Proof.* By Lemma 11.1 a non-trivial stabiliser contains a conjugate of one of the twelve maps, and
none of the twelve fixes such a set. Nine classes are excluded locally: a fixed plane or a fixed
direction carries an invariant planar set, and the planar sets of type (3,6) of AG(2,9) admit no
symmetry of the five kinds that occur there (Lemma 11.3); the Baer involution is excluded by a join
over the 13 planes defined over GF(3) through a fixed point; orders 7 and 13 by two solvers each. *q.e.d.*

*This theorem is a corollary of [AG39]: the computation of [AG39] is unrestricted, so no set exists
and every statement about its stabiliser is vacuous. The catalogue is kept because it classifies the
prime-order subgroups of AΓL(3,9) and shows that no symmetry-restricted search could have decided
the question; the paper claims no priority for it.*

**Lemma 11.3.** No set of type (3,6) in AG(2,9) is invariant under a point reflection v ↦ −v, a
reflection (x,y) ↦ (−x,y), a translation, a transvection (x,y) ↦ (x+y,y), or a linear map of order
5. The invariant sets under the Baer involution (x,y) ↦ (x³,y³) number 432 + 432 (sizes 36 and 45),
and under (x,y) ↦ (x+y,y+1) they number 108 + 108.

*Proof.* For a point reflection there is a hand proof: the ten lines through the centre f are
invariant and the other points on them come in pairs, so all of them meet Y in an odd number of
points (if f ∈ Y) or all in an even number (if f ∉ Y); then |Y| = 1 + 10·2 = 21 or |Y| = 10·6 = 60, and
neither is 36 or 45. The other statements are exhaustive computations over the orbits of the map on
the 81 points, done twice, by CP-SAT with all solutions enumerated and by a separate depth-first
enumerator in C; the counts agree. *q.e.d.*

The two planar (3,6)-sets of AG(2,9) are Penttila and Royle's [18], with automorphism groups of
orders 2 and 3; Lemma 11.3 is a finite check on that list and a recomputation, not a new
classification. Finally, the planar statement of the earlier draft reads as a positive result: the planar
(3,6)-sets of AG(2,9) have automorphism groups of orders 2 and 3, which is an independent check of
[18]'s two classes.

## 12. Appendix B: sets meeting every line in 1 (mod 3) points

This appendix records the solid-level analysis of the notes that is not needed for Theorem 7.3. It is
kept because the lemmas are proved and because they show where the solid types of a class at the
four pairs have to sit.

**Lemma 12.1.** (a) A set of PG(2,9) meeting every line in 1 (mod 3) points has 10, 13, 91 or between
28 and 67 points. (b) A set Z of PG(3,9) meeting every line in 1 (mod 3) points has |Z| = 91 + 3t
with t ∈ {0,9} ∪ [51,181], or Z = PG(3,9); for t = 0 it is a plane and for t = 9 a Baer cone.

*Proof.* (a) Write |Z∩ℓ| = 1 + $3u_\ell$ and |Z| = 10 + 3t. Counting incidences and pairs gives
Σ $u_\ell$ = 3 + 10t and Σ $u_\ell ^{2}$ = 9 + 3t + t², so $\sum_\ell$ $u_\ell$($u_{\ell-1}$) = (t−1)(t−6) ≥ 0: t ∉ [2,5]. The
complement Z′ meets every line in 0 (mod 3) points; if Z′ ≠ ∅ the ten lines through a point of Z′
give |Z′| ≥ 21, with equality only for a maximal arc of degree 3, which does not exist [22]; and
|Z′| ≡ 0 (mod 3) since 91 ≡ 1 and |Z| ≡ 1 (mod 3), so |Z′| ≥ 24 and |Z| ≤ 67. So |Z| ≤ 67 or |Z| = 91. (b) The same count in PG(3,9) gives $\sum_\ell$ $u_\ell$($u_{\ell-1}$) = t² − 61t + 546, negative
for 11 ≤ t ≤ 50. A set containing a plane π and a point R ∉ π has at least 91 + 1 + 2·91 points, so for
1 ≤ t ≤ 10 Z contains no plane and by the blocking-set bounds of Beutelspacher and Heim [23] t ≥ 9 (Beutelspacher's bound alone gives
t ≥ 6; the values 6, 7, 8 are excluded by Heim's characterisation of non-planar blockers), with a Baer
cone for t = 9. Let t = 10 and P ∉ Z. The 91 lines through P carry weights $u_\ell$ ∈ {0,1,2,3} summing to 10, and a plane
σ containing P meets Z in 10 + $3\sum_{\ell\subset\sigma,\,P\in\ell}u_\ell$ points, so by (a) every line of the quotient plane at P has
weight 0, 1 or at least 6. A quotient point of weight w ≥ 2 would force all ten lines through it to
weight ≥ 6, i.e. 9w + 10 ≥ 60; so all weights are 0 or 1, and at a point of weight 1 the excesses of
the ten lines through it are 0 or at least 5 and sum to 9, so one line carries all the weight. Thus
every P ∉ Z lies in exactly one plane meeting Z in 40 points, and such a plane has 51 points outside Z;
51 would divide |PG(3,9) ∖ Z| = 699, which is false. A non-empty complement has at least 183 points, and
183 only for a set of type (0,3), whose plane sections would be maximal arcs. *q.e.d.*

**Lemma 12.2.** Let r = 0, x ∈ {36,45}, and let T be a solid of PG(4,9) with parameter x whose indices
lie in {−1,0,2,3}. Then T has at least 10 points of index 3.

*Proof.* The moments give p₃ = t and p₀ = 91 + 2t, and the 91 + 3t points Z of index 0 or 3 meet every
line in 1, 4, 7 or 10 points. By Lemma 7.2 t ≠ 0, and by the ternary blocking lemma t ∉ [1,8]; for
t = 9 the set Z has 118 points, contains no plane, and is a Baer cone with vertex V over a Baer
subplane, and nine points of index 3 lie three apiece on three cone lines, whose base points form a set M of three points in the Baer subplane β ≅ PG(2,3); the plane count of the notes then forces M to meet every line of β, which three points cannot do. *q.e.d.*

Lemma 12.1 is presumably close to known results on small blocking sets meeting every line in 1 (mod
p) points (Sziklai, Szőnyi, Weiner); we have not found the statement in the literature and claim no
priority. It is not used in Theorem 7.3.

## 13. Verification

The numbers of this paper were produced by the following runs, on the author's second machine (a
32-core Linux host), from a **fresh copy** of the two archives, whose 232 recorded file hashes all
verify. The certificate files are pinned at sha256 `875a48561d3d5dfa9336cea6df22a60a7738922526e234d8a985c07e4d38f7b4`
(287 820) and `fe101c1bb5969ec62efd8d829f0df1132310fe11f41eeed5202557a14f4635c1` (309 960). The
certificates, the checker, the independent master (`indep_master.py`, `indep_check.py`) and the run
logs are in the deposit that accompanies this paper; its manifest lists a sha256 for every file.

**Theorem 7.3.** A stand-alone checker rebuilds the master from [1]'s code, verifies the shifted
Farkas inequality in exact rational arithmetic and re-runs the pricing: both pairs are certified
infeasible, with LB − UB = 3/4 in each. The pricing step is then proved again with no solver at all,
by the exact branch and bound of Theorem 7.3(4): 145 and 39 nodes at 287 820 (x = 36, 56), 1 node at
x = 40, 41, 45; 95 and 7 nodes at 309 960 (x = 45, 56), 1 node otherwise; about 70 seconds in total.
A second, separate implementation of the Farkas inequality gives the same 3/4. The positive control
holds: Star(P) and the complement of Line(H) satisfy all 529 rows of the system, the bounds and the
plane profiles exactly.

The master itself was re-implemented for this version, from the definitions of [1, §2, Definition 3.4,
Lemmas 3.1–3.3, Table 1] and the notes' Lemma 2.1 and §5.1, by a program that shares no code with
[1]'s builder: the two systems are **identical as sets of rows** — 581 rows at (0, 287 820) and 581 at
(0, 309 960), including 108 bound rows and 1 398 profile columns, with zero row differences — and the
same stored multipliers give the same LB − UB = 3/4 on the re-implemented system. The per-solid bounds
are the published certified ones, not re-derived here.

**Theorem 6.1.** The four stored forcing certificates were re-checked from their multipliers with no
solver: exact bounds 3.064 249·10⁻⁶, 4.569 264·10⁻⁶, 1.772 720·10⁻⁴ and 4.895 332·10⁻⁷ on
$\sum_{k\notin\{-1,k_H,2\}}$ $n_k$ at the four pairs, each below 1; the negative controls reproduce 4 172 846.487
and 27 122 470.675 without the exclusion and 2 155 974.901 with only N₄₀ = 0. The four certificates
stored against the supplement's own builder were generated when that builder carried 108 more rows;
at the published [1] builder they no longer match, so they were regenerated (exact bounds 3.7·10⁻⁶,
4.7·10⁻⁵, 1.9·10⁻⁴, 1.2·10⁻³) and the conclusion is unchanged.

**Theorem 5.2.** The 62 counts of Proposition 5.1 were evaluated in exact arithmetic on two
implementations of the line–flag system, at all four pairs, and no row and no bound is violated; the
controls A = {26,30,36} and {26,30,37} are not solutions. The counts of the system are 38 610
unknowns with 34 540 rows (34 571 with the 31 Lemma 9.2 rows `eval_theirs.py` adds; 34 679 with the
108 Lemma 9.2(c) pair rows, which is the draft's printed number) on the supplement builder, and
37 974 unknowns with 35 178 rows on the independent one.

**Not verified here.** The generation of the certificates (the machine has no exact simplex; the
regeneration logs are read, the stored certificates are checked); the per-solid bound certificates of
1. for q = 9, taken from its deposit; the hand reduction from a set of type (2,5) to [1]'s case list
and the reading of its 1 414 formulas (re-run in [AG39]'s companion, cited here); and the Theorem 11.2
searches, whose two-method confirmations are read off the draft's logs and which the paper does not
rely on. The cyclic table of Section 9 is a search: four of its entries rest on one solver, and no
statement of this paper depends on it.

**Collections.** No Lean file is written for this paper. The arithmetic core of the notes
(`Problem92.lean`: the profile sum, the solid second moment, the planar counts and the t = 10
contradiction) compiles with Lean 4.25 and Mathlib and is the author's; the arithmetic core of
[AG39] is formalised and pinned there. Every numbered statement of this paper is a geometric or
combinatorial statement about line classes, and none is stated in Lean; the two Lean developments
check arithmetic used in the proofs of Lemma 7.2, Lemma 7.3 and Theorem 11.2, not those statements
themselves.

## 14. Prior art and limitations

The affine dictionary of Theorem 1 is the affine form of Ihringer's device [15, §4], and its
first half is not new; the converse (b) is two lines from Lemma 2.1 and we have not found it printed.
The types and sizes of Theorem 2 are Tallini Scafati's [21], quoted through Durante [10]; the
parameter formula is arithmetic on them. The quotient construction of Theorem 2 we have not found in
the literature — Tallini Scafati's own papers were not obtainable here, and a referee may trace it
there. Theorem 11.2 is a corollary of [AG39] and is claimed as nothing more; the planar catalogue of
Lemma 11.3 is Penttila and Royle's [18]. Lemma 12.1 is adjacent to the Sziklai–Szőnyi–Weiner
literature on mod-p blocking sets, which we searched by title and abstract only.

The main theorem is new as far as our searches go: [1, Remark 9.1(2)] leaves exactly these four
pairs open, Marshall's theorem is about PG(3,9), and the note that they are open is the author's own.
The proofs are computer-assisted, and the division of labour is stated in Section 13: the master, the
Farkas inequality and the pricing are exact and were independently rebuilt; the input bounds and the
generation of the multipliers are not; and the Marshall hypothesis is not proved here.

Two limitations of the result itself. Theorem 8.2 is conditional on Marshall's computation, which
has been re-run but not refereed, and on the hand reduction in [16] and [1]. And it says nothing
about A₉: whether PG(3,9) has a class with parameter 36 or 37 is exactly the question that remains,
and it is a finite but large search, not a corollary of anything here.

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking
scripts, to run the prior-art searches, the numerical checks and the verification battery, and to
draft this paper. The research idea, the choice of problem and the direction of the work were the
author's, and the assistant worked under the author's direction throughout. The author reviewed the
paper, checked each numbered statement against its informal counterpart by hand, and takes
responsibility for all content. Every formalised statement is checked by the Lean kernel; where a
numbered result has no Lean formalisation, the paper says so in its verification section.

In this paper every numbered result is of that second kind: none is stated in Lean. The Lean
developments cited check arithmetic inside the proofs of Lemmas 7.2, 11.3 and 12.2 and the arithmetic core of [AG39]; Section 13 says which statements rest on the prose and on the computations
recorded there.

## References

1. J. Bald, *Cameron–Liebler line classes of PG(n,7) and PG(n,8): exact certificates and a Lean 4
arithmetic core*, preprint, 2026, December version (deposit `f962d9ef`), doi:10.5281/zenodo.24984961.

2. J. Bald, *Cameron–Liebler line classes with parameter (q²−1)/2 for every q ≡ 1 (mod 4), and affine
two-intersection sets in AG(2, $p^{2e}$)*, Zenodo preprint, 2026.

3. R. C. Bose, R. C. Burton, *A characterization of flat spaces in a finite geometry and the
uniqueness of the Hamming and the MacDonald codes*, J. Combin. Theory 1 (1966) 96–104.

4. A. A. Bruen, K. Drudge, *The construction of Cameron–Liebler line classes in PG(3,q)*, Finite
Fields Appl. 5 (1999) 35–45.

5. P. J. Cameron, R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear
Algebra Appl. 46 (1982) 91–102.

6. A. Cossidente, F. Pavese, *New Cameron–Liebler line classes with parameter (q²+1)/2*, J.
Algebraic Combin. 49 (2019) 193–208.

7. J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, *A new family of tight sets in Q⁺(5,q)*, Des.
Codes Cryptogr. 78 (2016) 655–678.

8. J. D'haeseleer, F. Ihringer, J. Mannaert, L. Storme, *Cameron–Liebler k-sets in AG(n,q)*,
Electron. J. Combin. 28(4) (2021) #P4.11.

9. J. D'haeseleer, J. Mannaert, L. Storme, A. Švob, *Cameron–Liebler line classes in AG(3,q)*,
Finite Fields Appl. 67 (2020) 101706.

10. N. Durante, *On sets with few intersection numbers in finite projective and affine spaces*,
Electron. J. Combin. 21(4) (2014) #P4.13.

11. T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q²−1)/2*, J.
Combin. Theory Ser. A 134 (2015) 1–19.

12. A. L. Gavrilyuk, K. Metsch, *A modular equality for Cameron–Liebler line classes*, J. Combin.
Theory Ser. A 127 (2014) 156–168.

13. A. L. Gavrilyuk, I. Matkin, *Cameron–Liebler line classes in PG(3,5)*, J. Combin. Des. 26 (2018)
97–111.

14. A. L. Gavrilyuk, I. Matkin, T. Penttila, *Derivation of Cameron–Liebler line classes*, Des. Codes
Cryptogr. 86 (2018) 231–236.

15. F. Ihringer, *The classification of Boolean degree 1 functions in high-dimensional finite vector
spaces*, arXiv:2312.03975 (version of May 2024).

16. L. Marshall, *No set of type (2,5) in PG(3,9)*, Zenodo, doi:10.5281/zenodo.24903085 (2026), not
peer reviewed.

17. T. Penttila, *Cameron–Liebler line classes in PG(3,q)*, Geom. Dedicata 37 (1991) 245–252.

18. T. Penttila, G. F. Royle, *Sets of type (m,n) in the affine and projective planes of order nine*,
Des. Codes Cryptogr. 6 (1995) 229–245.

19. M. Rodgers, *Cameron–Liebler line classes*, Des. Codes Cryptogr. 68 (2013) 33–37.

20. M. Tallini Scafati, *On k-sets of kind (m,n) of a finite projective or affine space*, Ann.
Discrete Math. 14 (1982) 39–56.

21. M. Tallini Scafati, *I k-insiemi di tipo (m,n) di uno spazio affine $A_{r,q}$*, Rend. Mat. (7) 1
(1981) 63–80.

22. S. Ball, A. Blokhuis, F. Mazzocca, *Maximal arcs in Desarguesian planes of odd order do not
exist*, Combinatorica 17 (1997) 31–41.

23. A. Beutelspacher, *Blocking sets and partial spreads in finite projective spaces*, Geom.
Dedicata 9 (1980) 425–449; U. Heim, *Proper blocking sets in projective spaces*, Discrete Math. 174
(1997) 167–176.

24. J. Bald, *There is no set of type (3,6) in AG(3,9)*, preprint, 2026, repo
`jpbald93/ag39-type36-lean`, release of 11 December 2026 [AG39].

25. P. Sziklai, T. Szőnyi, Zs. Weiner, *On small blocking sets and their linearity*, J. Combin.
Theory Ser. A 115 (2008) 1167–1182.
