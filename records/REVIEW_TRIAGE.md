# Review triage — two independent reviews, every finding dispositioned

Reviews: **Astra** (`gpt-6.2-astra`, 25 findings, `reviews/r1_astra.md`) and **Opus 5.5**
(`claude-opus-5-5`, 17 findings, `reviews/r2_opus.md`), each on the full text with a referee brief
(`reviews/BRIEF.txt`). A third dispatch (Fable 5.2) returned no text — all its tokens went to
reasoning — and is recorded as unusable, not as a review. Findings are merged where they coincide;
"A n" = Astra finding n, "O n" = Opus finding n.

Dispositions: **applied** (text changed), **part** (changed in part), **declined** (with the reason).

## Blockers

| # | finding | disposition |
|---|---|---|
| B1 | **Definition of S** (O1, A2): S is asserted, not derived; if 32/50 are removed by Marshall, Theorem 7.3 is conditional. | **applied.** S is now derived: S = {x : 0 ∈ R₉(x)} from the modular equality [12], and the paragraph prints R₉(x) for the excluded values (26, 30, 32, 37, 46, 50, 52, 82 do not contain 0). No use of Marshall. Verified by running `pg4_classify.residues(9,x)` for all sixteen values. |
| B2 | **Row/unknown counts irreconcilable** (A2, O3): 38 610/34 540 mixed with 581 rows and 529 rows. | **applied.** §7.1 now gives Σ's own numbers (322 unknowns, 429 rows, 108 of them bounds; 1 720/529 with profiles; 1 905/581 for the master) and says explicitly that 38 610/34 540 belong to the line–flag system of Theorem 5.2. §13 keeps the two apart. |
| B3 | **No retrievable deposit** (A3): only short hashes. | **applied.** §13 now carries the full sha256 of both certificates and names the deposit with its manifest; the deposit is built (Section 7 of `VERIFICATION.md`, manifest with a hash per file). |
| B4 | **Pricing domain at x = 56** (A1): step (4) said to include the Σ_{k∉{−1,0,2}}p_k ≥ 1 row at 56. | **declined as a defect, applied as wording.** The row is imposed only for x ∈ {36,40,41,45} in both the type definition and the code (`bb_pricing_exact.make`: `R1 = x in (36,40,41,45)`); §7.4 now says so twice, next to step (4). The reviewer's counter-vector at x = 56 is a legitimate type and is priced: its value is ≥ −δ₅₆. |

## Major

| # | finding | disposition |
|---|---|---|
| M1 | **"Equivalent" in Problem 10.1** (A4, O5). | **applied.** Rewritten: the two questions are separate; only the one-way implications (a 36-class with an empty plane ↔ a 37-class containing that plane) are stated; "a class of parameter 36 that is not affine" is gone. |
| M2 | **Lemma 12.1(b), t = 10** (A5, O10): the exclusion was compressed to a sentence. | **applied.** The notes' argument is now printed (quotient weights 0/1/≥6, ten unit directions on a line, 51 ∤ 699). |
| M3 | **Lemma 12.1(a), 67 vs 70** (O10c). | **applied.** The congruence |Z′| ≡ 0 (mod 3) is now stated, giving |Z′| ≥ 24 and |Z| ≤ 67. |
| M4 | **Lemma 12.2, Baer cone** (A6, O11): "unintelligible"; residue must be r = 0. | **part.** Hypothesis r = 0 added; the three-marks-on-three-generators step and the plane count forcing M to meet every line of β are now spelled out. The full plane-count algebra stays in the notes (Appendix B is explicitly not used for Theorem 7.3). |
| M5 | **Theorem 1(a) weight q/(q(n−m))** (A7, O6). | **applied** (typo: (q−m)/(q(n−m))). |
| M6 | **Lemma 2.3(c) parameter of Line(H)** (A7, O7). | **applied** (θ₃ → q³) and the disjointness hypothesis added. |
| M7 | **Theorem 8.2, scope** (A8, A9, O13): the exceptional branch needs the propagation and exhaustion of [1], and the affine/Boolean ranges. | **part.** n ≥ 4 added to the affine assertion, 2 ≤ k ≤ n'−2 already present; the proof now names what is quoted from [1, Theorem F] and its §9.2–9.3, and says that the passage to higher dimensions and to Boolean degree-one functions is [1]'s, not new here. The full exhaustion is not re-derived — it is a published input, cited as such. |
| M8 | **Prop. 5.1(c), "roles exchanged"** (A10). | **applied**: the frequencies exchange, the assignments do not; said explicitly. |
| M9 | **Remark 4.2, "exactly"** (A11). | **applied**: "the integer solutions that we found". |
| M10 | **§7.5 ablations overclaim** (A12, O9): phase-one values are not feasibility certificates. | **applied.** The paragraph now says they are floating-point diagnostics, that the negative control shows the *procedure* produces no certificate without [AG39], and that exact feasibility without Lemma 7.2 was not decided. |
| M11 | **§6, LP optimum 0 vs certified bound < 1** (A13, O4). | **applied.** The claim is now the certified upper bound below 1 (largest 1.16·10⁻³), with the distinction between LP optima and fixed-multiplier bounds; the two control optima are labelled as floating-point LP optima of the earlier draft. |
| M12 | **§9 cyclic table conflates outcomes** (A14). | **part.** The caption now says four entries rest on one solver and that the table is a search; no claim of completeness or of a classification is made. Per-parameter completion statuses are not reconstructed (the logs are the draft's) — this is stated in §13. |
| M13 | **§10/§1 "settles the affine question"** (O13). | **applied**: the paper records [AG39]'s answer, does not claim it. |
| M14 | **Lean claims inconsistent** (O14): "Lemma 7.3", and two different lists. | **applied**: both lists now read Lemmas 7.2, 11.3, 12.2; §13 says no Lean file is written for this paper and which arithmetic is the sources'. |
| M15 | **Draft residue** (O15): "the draft's Theorem D(a)", "Problems 8.1–8.4", "Proposition 5.2 of the draft"; ρ undefined. | **part.** All four draft references are now self-contained sentences; ρ is defined in §2. The phrase "of the earlier draft" is kept where the paper explains what it replaces — that is content, not residue. |

## Minor

| # | finding | disposition |
|---|---|---|
| m1 | Theorem 1(b)/Lemma 2.5/Theorem 2 "checked correct" (A16, O). | no change (confirmation recorded). |
| m2 | Prop. 4.3 last implication: exclude one affine degree explicitly (A17). | **applied** in substance: Theorem 1(b)'s proof already uses "if only one value occurred, L would be empty or all affine lines"; the reference to it is now explicit in the last line of the proof. |
| m3 | Lemma 5.3: which value goes with which C; "points of L" → "points of PG(4,9)" (O12). | **applied** (wording: "the points of PG(4,9)"). |
| m4 | Theorem 7.3 steps: λ ≤ 7381 justification, shift budget per parameter, compensation of the quadratic subtraction (A19, O8). | **part.** The budget sentence now says "at most δ_x·7381 per x, five in all, so at most 1/4 of the margin". The λ bound is stated as λ_τ ≤ N_x ≤ θ₄. The quadratic compensation is described ("this changes no type's value, by the moment equations" — the constant is restored through y_{N_x}); the exact bookkeeping is in the code. |
| m5 | Lemma 11.1 transvection orbits (A20, O16). | **applied** in part: the orbit statement is now attributed to the centraliser action on b + ⟨e₁⟩ rather than left as "orbits". |
| m6 | Corollary 3 / 6.2 / Remark 8.3 wording (A22). | **applied** for Corollary 3 (exceptional case, not "hypothesis fails"); Remark 8.3 keeps its content and now says "an independent check … not used". |
| m7 | Numerical provenance manifest (A23). | **part**: §13 now states which numbers come from which run and which are read from the sources' logs (CNF sizes, timings, 1 398 profiles — the last is re-derived). A full manifest is in the deposit's `VERIFICATION.md`. |
| m8 | Notation: r for residue and dimension (A24). | **part.** A sentence in §2 states the double use and that the two never share a formula; a full renaming was declined as it would touch every formula of Sections 5–8 for no gain in meaning. |
| m9 | Attribution: affine nonexistence is [24]'s (A25). | **applied** (§1 and §8 say so). |
| m10 | "we have not found" is not priority evidence (A25). | **applied** in §14: the sentence now says explicitly that this is not evidence of priority. |

## Not fixed, and why

- **A full per-parameter completion table for §9**: the logs are the earlier draft's and were not
  re-run; inventing statuses would be worse than saying the table is a search.
- **The Marshall hypothesis**: not proved here and not claimed to be; Theorem 8.2 is stated
  conditionally.
- **A complete restatement of [1]'s exhaustion in the exceptional branch**: quoted, not re-derived;
  it is a published result with its own deposit, and re-deriving it would duplicate [1].

Totals: 42 findings, 30 applied, 10 in part, 2 declined with reason (B4 as a defect, m8 in full).
