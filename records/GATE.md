---
paper: PaperAG39B
gate_version: 1
claims_frozen_at: 2026-12-11T22:05:00Z
prior_art_started_at: 2026-12-11T22:05:30Z
prior_art_finished_at: 2026-12-11T22:42:00Z
formalization_started_at: null
decision: REFRAME
---

# GATE — PaperAG39B: affine two-intersection sets and the q = 9 CL classes

Paper: *Affine two-intersection sets and the q = 9 Cameron–Liebler line classes in PG(n,9), n ≥ 4* —
the merger of Josh Bald's affine draft v5 (14 pp, 2026-12-11) and his Problem 9.2 notes v2 (10 pp,
2026-12-11). The merge itself was decided by Josh on 2026-12-11 (task #40, message 17903948) on the
grouping plan `work/grouping/Paper grouping plan (AG(3,9), affine draft, Problem 9.2).pdf`; its
decisions are not reopened here.

Timing: the gate was run on the claim sheet before this paper's text, build or Lean file existed. The
two source documents and their archives existed beforehand — they are the object under review, and
the timing is disclosed, not retro-fitted. No Lean file is planned for this paper: the arithmetic core
of the notes (`Problem92.lean`) is Josh's and is re-checked, not extended, so `formalization_started_at`
stays null; layer 13 is a blind restatement of the paper's statements, recorded in `LAYER13.md`.

Sources read in the gate (locators in `SCOUT.md`): [CL8] v1.2.4 (paper, supplement, `PAPER.md`
§§2–3, 9, 9.1, 9.2 and Remark 9.1); [AG39] as published (`jpbald93/ag39-type36-lean`, tag v1.0.0,
PIN.md); Durante, EJC 21(4) (2014) #P4.13, §2.2 (Tallini Scafati 1981/1982); Ihringer,
arXiv:2312.03975 (v3, May 2024), §4; D'haeseleer–Ihringer–Mannaert–Storme, EJC 28(4) (2021) #P4.11,
Thm 1, 2, 27; Penttila–Royle, DCC 6 (1995) 229–245; Marshall, Zenodo 10.5281/zenodo.24903085;
Bald, Zenodo record 24786628 (2026-12-03, affine planes).

## Claim sheet (frozen)

One row per statement the paper will assert. "Mine" = the paper may claim it; "cited" = the paper
states it as a known result; "instance" = stated as an application of a known device, no first-ness.

| id | claim (with hypotheses) | relies on | role |
|---|---|---|---|
| A1 | X of type (m,n) in AG(r,q), r ≥ 3 ⟹ L_X = {affine lines meeting X in n points} is a CL class of PG(r,q) with no line in H∞, parameter (|X| − m q^{r−1})/(n−m), weights q(n−m) on X etc. | Lemma 2.1 | instance |
| A2 | Conversely a class with no line in H∞ and exactly two affine weights is L_X, X of type (m,n) | Lemmas 2.1, 2.2(a) | mine (elementary) |
| B1 | q = s², X of type ((q−s)/2,(q+s)/2), |X| = (q^r ± s^r)/2 ⟹ parameter (q^{r−1} ± s^{r−1})/2 | Tallini Scafati (cited) | cited |
| B2 | the n-secants through P ∈ H∞ form, in AG(r,q)/P, a set of the same type | — | mine |
| C1 | a set of type (3,6) in AG(3,9) has trivial stabiliser in AΓL(3,9) | [AG39] | corollary of [AG39] |
| D1 | a set X of type (3,6) in AG(4,9) forces the counts of Table 2, a non-negative integer solution of the line–flag system at all four pairs | — | mine (computation) |
| D2 | no certificate over the counting system alone excludes the pairs | — | mine (reworded per the plan) |
| T1 | **Theorem 5.1.** No CL line class of PG(4,9) with (r,|L|) = (0,287820) or (0,309960), hence none at the complements | [CL8] system + bounds, plane profiles, [AG39] | mine (main) |
| N1 | Assumption Marshall ⟹ every CL line class of PG(n,9), n ≥ 4, is trivial | T1 + [CL8, Thm F, Rem. 9.1(2)] | mine (corollary) |
| P1 | Proposition 4.3: (3,6) set in AG(3,9) ⟺ pointed set Z (273 points, 3 per line through P₀, 2 or 5 otherwise) | Lemma 2.1 | mine |
| P2 | Proposition 5.2: the planar invariants (no invariant planar (3,6) set under five maps; counts under the Baer involution) | Penttila–Royle | recomputation |
| L73 | Lemma 7.3: sets of PG(2,9)/PG(3,9) meeting every line in 1 (mod 3) points — sizes 10,13,91 or 28–67 / 91+3t with t ∈ {0,9} ∪ [51,181] | — | appendix, prior-art sensitive |

## Verdicts

Locator = a source actually read, or the exact query and where it was run (SCOUT.md carries the queries).

| id | verdict | locator | consequence |
|---|---|---|---|
| A1 | `EXISTS-PARTIAL` | Ihringer arXiv:2312.03975v3 §4 puts the two weights on a projective two-intersection set and remarks that affine sets are treated the same way; DMSS20 Thm 1/2/27 give the AG↔PG dictionary for CL k-sets | state as the affine form of a known device; no first-ness |
| A2 | `EXISTS-PARTIAL` | no printed statement found (searches in SCOUT.md §2); the argument is two lines from [CL8, Lemma 2.1] and Lemma 2.2(a) | claim as an elementary converse, not as a theorem of the literature |
| B1 | `EXISTS-PARTIAL` | types and sizes are Tallini Scafati's, quoted through Durante EJC 2014 §2.2; the parameter formula is one line of arithmetic | cite; do not claim |
| B2 | `NONE-FOUND` | searches for the quotient construction (SCOUT.md §2, queries 3–4) found nothing; TS81 and her 1982 survey were not consulted | claim, with the gap recorded; a referee may trace it to TS81 |
| C1 | `EXISTS-FULL` | [AG39] (published, tag v1.0.0) proves no (3,6) set in AG(3,9) by an unrestricted 29-instance search; triviality of the stabiliser follows | **reframe**: state as a corollary of [AG39] in Appendix A, no first-ness, out of the abstract |
| D1 | `NONE-FOUND` | computation; re-run here (VERIFICATION §3) | mine |
| D2 | `NONE-FOUND` | as D1 | mine, worded as the plan requires |
| T1 | `NONE-FOUND` | [CL8] v1.2.4 Remark 9.1(2) leaves exactly these pairs open; Marshall's theorem is about PG(3,9), not PG(4,9) | mine (main theorem) |
| N1 | `NONE-FOUND` | [CL8, Theorem F] carries the hypothesis "A₉ does not contain both 36 and 37"; nothing found that removes it | mine (headline corollary) |
| P1 | `NONE-FOUND` | the pointed analogue of Marshall's encoding; his search does not cover it | mine |
| P2 | `EXISTS-PARTIAL` | Penttila–Royle DCC 6 (1995) classify the planar (3,6) sets of AG(2,9) (two classes, Aut 2 and 3), so most of Prop. 5.2 is a finite check on their list | recomputation, cited |
| L73 | `EXISTS-PARTIAL` | the notes themselves say "presumably close to known results on small blocking sets meeting every line in 1 (mod p) points (Sziklai, Szőnyi, Weiner)"; no matching printed statement found in the searches (SCOUT.md §2, queries 5–6) | appendix only, with the literature pointer and the gap stated |

## Decision

`REFRAME`. Two rows are not ours as stated:

1. **C1** is `EXISTS-FULL` through [AG39]. The paper states it as *Corollary A.2 of [AG39]*, keeps the
   classification in Appendix A with the honest sentence the plan fixes (the [AG39] computation is
   unrestricted, so the catalogue is not needed for the theorem; it is kept because it classifies the
   prime-order subgroups of AΓL(3,9)), and removes Theorem C from the abstract and from "what is new".
2. **P2/L73** carry prior art: the planar catalogue is Penttila–Royle's and Lemma 7.3 is adjacent to the
   Sziklai–Szőnyi–Weiner literature. Both go to the appendix; the paper claims no first-ness for either.

The main claims (T1, N1), the converse A2, the quotient B2 and the pointed form P1 are `NONE-FOUND` or
`EXISTS-PARTIAL` with a named gap, and may be claimed. No row of this paper is `EXISTS-FULL` except C1,
which is demoted. The paper's "what is new" sentence is fixed by this table.

## Gaps (what the gate did not cover)

- Tallini Scafati 1981 (Rend. Mat. 7) and her 1982 survey (Ann. Discrete Math. 14) — not obtainable
  here; B1 is quoted through Durante and B2's novelty is therefore bounded by that gap.
- The Sziklai–Szőnyi–Weiner line of work was searched by title and abstract only; no full text was read,
  so L73's relation to it is stated as "close to" and nothing is claimed.
- MathSciNet/zbMATH were not queried directly (no subscription on this computer); the searches were
  arXiv, Semantic Scholar, Google Scholar snippets via web search, and the published papers named above.
