# Layer 14 — restatement audit (statement by statement, paper against its sources)

The audit asks, for each numbered statement: does the paper state what the source proves, with the
same hypotheses and the same conclusion? Rows marked **S** were written from the source text alone
before the paper's sentence was read; rows marked **C** are the comparison. Only the substantive
differences are listed; the rest are identical in hypothesis and conclusion.

| statement | audit |
|---|---|
| Thm 1(a) | S: X of type (m,n), r ≥ 3 ⟹ L_X class, no lines at infinity, parameter (|X|−mq^{r−1})/(n−m), weights (q−m)/(q(n−m)), −m/(q(n−m)), 0. C: the draft's printed weight differs (q/(q(n−m))); the paper uses the proof's. |
| Thm 1(b) | S: class, no lines at infinity, exactly two affine weights ⟹ X of type (m,n), L = L_X. C: same; the paper adds the one-value exclusion argument, which the draft leaves implicit. |
| Thm 2 | S: q = s², X of type ((q−s)/2,(q+s)/2), size (q^r±s^r)/2 ⟹ parameter (q^{r−1}±s^{r−1})/2; quotient set of the same type. C: same; "x lines", not "n lines". |
| Cor. 3 | S: q = 9, r = 3 ⟹ 36, 37, 45, 46. C: same; wording "exceptional case of [1, Thm F]" instead of "hypothesis fails". |
| Prop. 5.1 | S: the forced counts at (0,287820)/(0,309960) and their complements. C: same, with (c) saying the frequencies exchange. |
| Thm 5.2 | S: the counts of Prop. 5.1 are a solution of the counting system at all four pairs ⟹ no certificate over that system alone excludes them. C: same, with the system named explicitly (rows + bound display + Lemma 9.2 rows). |
| Lemma 5.3 | S: three indices ⟹ H solid, X (3,6), L = L_X or L_X ∪ Line(H). C: same. |
| Thm 6.1 | S: no 40/41 (r = 0), no 41/42 (r = 1) ⟹ L_X or L_X ∪ Line(H). C: same. |
| Lemma 7.1 | S: ten solid parameters through a plane of type j sum to C+9j+9r/10. C: same. |
| Lemma 7.2 | S: r = 0, x ∈ {36,40,41,45}, assuming [AG39] ⟹ an index outside {−1,0,2}. C: same; the residues of the indices used are 0. |
| Thm 7.3 | S: the master (Σ + profiles + types) is infeasible ⟹ no class at (0,287820) or (0,309960). C: same; the paper separates the certificate (steps 1–3) from the solver-free pricing proof (step 4). |
| Thm 8.2 | S: Marshall + [1, Thm F, Rem 9.1(2)] + Thm 7.3 ⟹ triviality for PG(n,9), n ≥ 4. C: same; the two further assertions are attributed to [1]. |
| Lemma 11.1 | S: twelve prime-order classes. C: same. |
| Thm 11.2 | S: no non-trivial stabiliser. C: same, stated as a corollary of [AG39]. |
| Lemma 11.3 | S: five planar exclusions and two counts. C: same. |
| Lemma 12.1 | S: planar sizes 10, 13, 91, 28–67; solid sizes 91+3t, t ∈ {0,9} ∪ [51,181]. C: same, with the t = 10 argument restored. |
| Lemma 12.2 | S: p₃ ≥ 10. C: same, r = 0 stated. |

Two statements were **not** taken on trust and were recomputed here: the identity of Theorem 2's
parameter (arithmetic, `NUMBERS.md` §2) and the q = 9 enumeration of Remark 4.1 (the four pairs, by
the counts of Proposition 5.1, which the certificate's columns reproduce: n_{−1} = 3321, n₀ = 820,
n₂ = 3240 at 287 820).

What the audit does not cover: the published inputs [1] and [AG39] themselves. Their statements are
taken as printed, with their own verification sections, and are not re-audited here.
