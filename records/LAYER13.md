# Layer 13 — statement sheet and blind comparison

This paper has **no Lean file of its own**, so layer 13 in the AFM sense (a blind re-formalisation of
the prose compared with the Lean statements) has nothing to compare against on our side. What it does
have is two published Lean developments that check arithmetic *inside* two of its proofs, and a set of
numbered statements that come from two source documents. The layer is therefore recorded in the two
parts that can be done honestly:

1. a **statement sheet**: every numbered statement of the paper, its form, and the object it is about;
2. a **source comparison**: each statement against the sentence of the source document it comes from
   (draft v5, notes v2, [CL8] v1.2.4, [AG39]), with any difference of hypothesis marked.

No comparison against a Lean statement is claimed: `Problem92.lean` (the notes') proves the profile
sum, the solid second moment, the planar counts and the t = 10 contradiction, and [AG39]'s Lean proves
its arithmetic core; neither states any theorem of this paper. Section 13 of the paper says so.

## Statement sheet

| statement | form | about |
|---|---|---|
| Lemma 2.1 | iff | line classes ↔ weights, uniqueness, three identities |
| Lemma 2.2 | existence | residue r, index k_P, plane type j_π |
| Lemma 2.3 | (a)(b)(c) | classes and a hyperplane; Line(H); parameter of union and complement |
| Lemma 2.4 | iff | affine classes ↔ projective classes without lines at infinity |
| Lemma 2.5 | quadratic | the size equation for a two-intersection set |
| Theorem 1 | (a)(b) | sets of type (m,n) ↔ classes with two affine weights |
| Remark 3.1 | (1)–(4) | complement, degree count, degrees, provenance |
| Theorem 2 | two assertions | parameter formula; quotient set of the same type |
| Corollary 3 | existence | 36, 37, 45, 46 from a (3,6)-set of AG(3,9) |
| Remark 4.1 | count | the q = 9 enumeration and the plane degrees |
| Remark 4.2 | negative | counting does not force the affine structure |
| Prop. 4.3 | iff | pointed form of the (3,6) problem |
| Prop. 5.1 | (a)(b)(c) | the forced counts at the four pairs |
| Theorem 5.2 | negative | no certificate over the counting system alone |
| Lemma 5.3 | implication | three indices ⟹ L_X or L_X ∪ Line(H) |
| Theorem 6.1 | implication | no 40/41 sections ⟹ L_X or L_X ∪ Line(H) |
| Cor. 6.2 | conditional | the split of the open case |
| Remark 6.3 | negative | without the exclusion the relaxation does not force three indices |
| Lemma 7.1 | identity | plane profiles |
| Lemma 7.2 | existence | a solid of parameter 36/40/41/45 has an index outside {−1,0,2} |
| Theorem 7.3 | infeasibility | the master relaxation is infeasible at both sizes |
| Lemma 8.1 | conditional | [1, Thm F] without 36/37, under Marshall |
| Theorem 8.2 | conditional | triviality for PG(n,9), n ≥ 4, and the two corollaries |
| Remark 8.3 | independent route | Marshall alone excludes (3,6) sets in AG(n,9), n ≥ 4 |
| Problem 10.1 | open | 36 and 37 in PG(3,9), two separate questions |
| Lemma 11.1 | classification | twelve prime-order classes of AΓL(3,9) |
| Theorem 11.2 | vacuous corollary | no non-trivial stabiliser (of [AG39]) |
| Lemma 11.3 | five + two counts | planar invariants |
| Lemma 12.1 | (a)(b) sizes | sets meeting every line in 1 (mod 3) points |
| Lemma 12.2 | lower bound | p₃ ≥ 10 in a solid with indices in {−1,0,2,3} |

## Source comparison

Every statement was read against its source sentence. Differences found and how they are recorded in
the paper:

| statement | source | difference |
|---|---|---|
| Theorem 1(a) | draft Thm A(a) | the draft prints the weight on X as q/(q(n−m)); the proof uses (q−m)/(q(n−m)). **The paper uses the proof's value**; the draft's printed weight is an error (found by both reviewers, A7/O6). |
| Theorem 1(b) | draft Thm A(b) | none. |
| Theorem 2 | draft Thm B | none in content; "the n lines through P" corrected to "the x lines through P" (the count is the parameter, not n). |
| Corollary 3 | draft §4 | "the hypothesis of [1, Theorem F] fails" is not what happens — the hypothesis is *satisfied* in its exceptional form; the paper says "the exceptional case". |
| Prop. 5.1(c) | draft Thm D(a) | the draft says "the roles of 351 and 378 … exchanged"; the assignments do not exchange, the frequencies do. Corrected. |
| Theorem 5.2 | draft Thm D(a) | the draft's "cannot be removed by that system, by any solver" is true only of the counting system; the paper restricts the quantifier and says which system. |
| Lemma 5.3 | draft Lemma 6.2 | none. |
| Theorem 6.1 | draft Thm 6.4 | none; the r = 1 exclusions 41, 42 are the complements of 40, 41. |
| Lemma 7.1 | notes Lemma 2.1 | none. |
| Lemma 7.2 | notes Lemma 4.1 | none; [AG39] is cited where the notes cite it. |
| Theorem 7.3 | notes Thm 5.1 | none; the proof's four steps are the notes' §5.2 verbatim in content, with the pricing step 4 identified as the proof and step 3 as generation. |
| Lemma 8.1 | [CL8] Thm F | the notes call it "Theorem 11.3", which does not exist in v1.2.4; it is Theorem F. |
| Theorem 8.2 | notes, opening | the notes say "removes the hypothesis on 36 and 37 from Theorem F"; that is exactly what it does, and no more. |
| Lemma 12.1 | notes Lemma 7.3 | none in content; the notes' "presumably close to known results" is kept in §14, and [22]/[23] are cited where the notes cite [BBM]/[2]. |
| Lemma 12.2 | notes Lemma 7.1 | none. |
| Theorem 11.2 | draft Thm C | the draft states it as a theorem; the paper states it as a corollary of [AG39] and says the computation is unrestricted. |

## What this layer does not establish

That the paper's prose and its computations say the same thing: that is layer 14 (restatement audit)
for the statements, and Section 13 for the computations. It establishes that no numbered statement of
the paper silently adds a hypothesis to, or drops one from, its source.
