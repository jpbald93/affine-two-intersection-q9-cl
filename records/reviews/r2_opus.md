# Referee report: affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4

Findings are ordered roughly by importance. I checked the following and found them correct; they are not listed below:

- Lemma 2.5.
- Theorem 1 (apart from the weight typo in item 6).
- The quotient argument and the count s(s±1)/2 in Theorem 2.
- Proposition 4.3: the weights 4/15, −1/15, −2/5, the parameter 36, the degree 0 at P₀, the plane sizes 26/35 and the degrees 26/56.
- Proposition 5.1: the indices, the solid parameters 36/45 and 37/46/82, the plane types 3/6/9, and the line counts 295 282, 309 960 and 605 242.
- Lemma 5.3: the congruence c ≡ 1 (mod 3) for r = 0 and r = 1, and the Bose–Burton step.
- The arithmetic of Lemma 7.2: p₀ = 91 for x ∈ {36, 45} and 82 for x ∈ {40, 41}.
- The counts in Lemma 12.1, namely (t−1)(t−6) and t² − 61t + 546.
- The order and orbit counts of Lemma 11.1.

---

**1. BLOCKER — §7, definition of S; Theorem 7.3; abstract.**
- **What is wrong.** S = {0, 1, 36, 40, 41, 45, 56, 80, 81} is asserted without justification.
  - It omits 26, 30, 32, 37, 46, 50 and 52, yet keeps 56 = 82 − 26.
  - It keeps 80 and 81 but not 2 or 82.
- **Why it matters.** Presumably a residue-0 condition removes some of these, but the condition is never stated. Remark 8.4 says that without Marshall, [1] cannot exclude parameter 32 (or 50). If dropping 32/50 from S uses Marshall, then Theorem 7.3 is conditional, contrary to the abstract and §1.
- **Fix.** State the lemma that produces S at r = 0, with the source of every exclusion. Either show that 32/50 are excluded independently of [16], or make Theorem 7.3 conditional on [16].

**2. MAJOR — Admissible-list inconsistencies across §§5, 6, 7, 8.**
- The lists differ:
  - §5 uses A = {26, 30, 36, 37}.
  - Theorem 6.1 uses {26, 30, 36, 37, 40, 41}.
  - §7 uses {26, 30, 32, 36, 37, 40, 41}.
  - Lemma 8.1 uses A = {26, 30, 32, 36/37}.
- [1, Remark 9.1(2)] is invoked as leaving exactly four pairs, but the paper never says for which A.
- Lemma 8.1 also omits the case where A₉ contains neither 36 nor 37.
- **Fix.** Fix one list. State precisely the hypothesis under which [1, Rem. 9.1(2)] yields the four pairs, and check that Theorem 7.3's S covers it.

**3. MAJOR — Row and unknown counts are irreconcilable (§7.1, §7.6, §13).**
- §7.1 gives 38 610 unknowns and 34 540, 34 571 or 34 679 rows for Σ, described as having "no line flags".
- §7.6 says "all 529 rows of Σ".
- §13 says "581 rows… including 108 bound rows" for the master.
- §13 also attributes 38 610 / 34 540 to the line-flag system, and gives 37 974 / 35 178 on the independent builder.
- "Reconciled in Section 13" is false.
- **Fix.** Give a table: system → unknowns, rows, which builder.

**4. MAJOR — Theorem 6.1 vs §13 numbers.**
- Theorem 6.1 claims bounds below 10⁻³. §13's regenerated bounds include 1.2·10⁻³, and §13 only claims "below 1". Below 1 suffices for the integrality argument, so state that threshold.
- The negative-control figures conflict. The text gives 5353.5 (N₄₀ = 0) and "above 10⁶". §13 gives 2 155 974.901, 4 172 846.487 and 27 122 470.675.
- "N₄₁ = N₅₆ = 0" is presumably a typo for N₄₁ = 0.
- Distinguish LP optima from bounds obtained with fixed multipliers.

**5. MAJOR — Problem 10.1 paragraph: false equivalence.**
- "By Lemma 2.3(c) the two questions are equivalent to the existence of a class with parameter 36 and a plane without class lines" is not supported.
  - Complementation sends 36 ↔ 46 and 37 ↔ 45, not 36 ↔ 37.
  - A 37-class need not contain Line(H) for any plane H.
  - A 36-class need not have an empty plane.
- "What remains is the case of a class of parameter 36 that is not affine" ignores non-affine 37-classes.
- **Fix.** Restate as the existence of a class with parameter 36 or 37, with only the one-way implications.

**6. MINOR — Theorem 1(a) statement.**
- The weight on X is printed as q/(q(n−m)). It should be (q−m)/(q(n−m)), as in the proof.

**7. MINOR — Lemma 2.3(c) proof.**
- θ₂/(q+1) − θ₃/(q(q+1)) ≠ 1.
- The second term should be q³/(q(q+1)), the number of points off H.

**8. MINOR — Theorem 7.3, steps (2)–(3): logic correct but under-stated.**
- (a) The bound λ_τ ≤ 7381 is not justified. It should be: λ_τ ≤ N_x ≤ θ₄ = 7381, valid in the full master.
- (b) The shift budget gives total cost 5·(1/20) = 1/4 over the five x ∈ X, hence 3/4. Say so.
- (c) The shift also changes the N_x column and the T₀ columns. Give the sign conventions.
- (d) Subtracting α + βk + γk² changes every type's value by the same constant α·820 + β·9x + γ·Q, not by zero. Say how it is compensated.
- (e) Step (4) is legitimate (a finite index range from lo/hi, exact vertex enumeration, then integer branching), but the index range per x should be printed.

**9. MINOR — §7.6 positive control.**
- Star(P) and the complement of Line(H) are at different values of L (820 and 597 780), not at the pairs.
- This shows only that the code admits genuine classes. It does not show that "the system excludes the two pairs by arithmetic". Soften.

**10. MAJOR — Lemma 12.1(b).**
- (a) "The case t = 10 is excluded by a quotient-line count" is not a proof; give it.
- (b) Spell out the use of Beutelspacher–Heim. Beutelspacher's bound is q² + q√q + 1 = 109, i.e. t ≥ 6, so excluding t = 6, 7, 8 needs Heim's characterisation; state exactly which result is used.
- (c) In (a), |Z′| ≥ 21 gives |Z| ≤ 70. The bound 67 needs |Z′| ≡ 0 (mod 3) together with the non-existence of 21; say so.
- (d) The citation [BBM] should be [22]; "Beutelspacher–Heim" should be [23].

**11. MAJOR (appendix) — Lemma 12.2.**
- The t = 9 argument ("three index-3 points on each of three cone lines…") is unintelligible.
- Since Lemma 12.1(b) already gives t ∈ {0, 9} ∪ [51, 181], the conclusion should be t ≥ 51 once t = 9 is properly excluded.
- Table 7.5 cites "Lemma 12.2(b)", which does not exist.

**12. MINOR — Lemma 5.3.**
- {n₂, n₋₁} = {3240, 3321} should state which value goes with which C.
- The hypothesis "points of L have only indices" should read "points of PG(4,9)".

**13. MAJOR — Claim/evidence alignment.**
- §1 says "settles the affine question in dimension three". That is [AG39], not this paper.
- §1's "no certificate can" is correct only for the stated system; it is fine as Theorem 5.2 states it.
- Several items are not reproduced in §13:
  - the CNF sizes (254 072 / 1 243 610) in §4.1;
  - the 1398 profile multisets;
  - the CP-SAT/HiGHS timings.
- Theorem 8.2's passage from PG(4,9) to PG(n,9), n ≥ 4, and to Grassmann and AG statements is delegated wholly to [1, Theorem F]. Cite the exact statement (induction on hyperplane sections, Filmus).

**14. MINOR — Lean claims are mutually inconsistent.**
- §13 says "No Lean file is written", yet cites Problem92.lean.
- §13 says the Lean arithmetic covers Lemmas 7.2, 7.3 and Theorem 11.2. The Acknowledgements say Lemmas 7.2, 11.3 and 12.1.
- "Lemma 7.3" does not exist; 7.3 is a theorem.

**15. MINOR — Draft residue.**
- References to "the draft's Theorem D(a)", "Problem 8.1–8.4", "Proposition 5.2 of the draft" and "the notes' Section 1 / Lemma 2.1 / §5.1" must be removed or made self-contained.
- ρ is undefined in §2.
- Short hashes such as `875a485` are not adequate identifiers; give full hashes and a DOI.

**16. MINOR — Theorem 11.2 / Lemma 11.1.**
- The proof sketch for transvection orbits ("the centraliser acts with orbits…") should be justified.
- Since the theorem is vacuous given [AG39], consider moving the catalogue to supplementary material.

**17. MINOR — Remark 8.3.**
- The argument is correct: with P ∉ X, each plane section gives 30 + 3d ∈ {36, 45}, so d ∈ {2, 5}. It also gives non-existence in AG(4,9) from Marshall alone.
- Say explicitly that this is conditional on [16], and note that it duplicates the role of [AG39] only for n ≥ 4.