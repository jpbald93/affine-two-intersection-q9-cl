# Numbers — one notation, one system, every count traced

Every number in `PAPER.md` comes from one of the rows below. Sources: **[R]** = re-run here
(VERIFICATION.md), **[C]** = computed from the definition in this note and checked against [CL8]'s
builder row for row, **[P]** = printed in [CL8] v1.2.4, **[D]** = draft v5, **[N]** = notes v2.

## 1. The ambient numbers (q = 9)

| quantity | value | how |
|---|---|---|
| θ₂, θ₃, θ₄ (points of PG(2,9), PG(3,9), PG(4,9)) | 91, 820, 7 381 | (q^{d+1}−1)/(q−1) |
| ρ (planes through a point of PG(4,9) = lines of PG(3,9)) | 7 462 | (q⁴−1)(q³−1)/((q²−1)(q−1)) |
| lines, and planes, of PG(4,9) | 605 242 | θ₄θ₃/(q+1) |
| affine points of AG(4,9), AG(3,9), AG(2,9) | 6 561, 729, 81 | q^r |
| a solid has | 820 points, 820 planes, 7 371 affine lines, 7 462 lines | θ₃, θ₃, q²(q²+q+1), θ₃θ₂/(q+1) |
| a plane has | 91 points, 91 lines, lies in 10 solids | θ₂, θ₂, q+1 |

## 2. The class at the four pairs (r = residue, C = L/820)

| pair | C | solid parameters (non-trivial) | index counts | solids | planes |
|---|---|---|---|---|---|
| (0, 287 820) | 351 | 36, 40, 41, 45, 56 | n₂ = 3 240, n₋₁ = 3 321, n₀ = 820 | N₀ 1, N₃₆ 4 920, N₄₅ 2 460 | M₀ 820, M₃ 335 790, M₆ 268 632 |
| (0, 309 960) | 378 | 36, 40, 41, 45, 56 | n₂ = 3 321, n₋₁ = 3 240, n₀ = 820 | N₀ 1, N₃₆ 2 460, N₄₅ 4 920 | M₀ 820, M₃ 268 632, M₆ 335 790 |
| (1, 295 282) | 351 + 1 | 37, 41, 42, 46, 57 (= 82−x complements) | n₂ = 3 240, n₋₁ = 3 321, n₁ = 820 | N₈₂ 1, N₃₇ 4 920, N₄₆ 2 460 | M₉ 820, M₃ 335 790, M₆ 268 632 |
| (1, 317 422) | 378 + 1 | as above | n₂ = 3 321, n₋₁ = 3 240, n₁ = 820 | N₈₂ 1, N₃₇ 2 460, N₄₆ 4 920 | M₉ 820, M₃ 268 632, M₆ 335 790 |

Complements: (1, 295 282) = 605 242 − 309 960 and (1, 317 422) = 605 242 − 287 820.
The (3,6) counts: a set of 351 points of AG(4,9) has 3 276 six-secants per affine solid (351 in each
of 9 parallel classes of solids: 6 of 351 and 3 of 378 points); 378 points give 4 095. [C]

## 3. The line–flag system and its rows

| object | value | source |
|---|---|---|
| supplement system at (0, 287 820), v1.2.4 | 38 610 unknowns, 34 540 rows | [R] |
| + the 31 Lemma 9.2 rows `eval_theirs.py` adds | 34 571 | [R] |
| + the 108 Lemma 9.2(c) pair rows (9 x × 12 pairs) | 34 679 (= the draft's printed number) | [R] |
| independent implementation | 37 974 unknowns, 35 178 rows | [R] |
| master system (small system + profiles + link rows) | 581 rows, 1 905 unknowns (287 820); 1 931 (309 960) | [R] |
| profile columns (Σ_j) | 1 398 at (0, 287 820) | [R] |
| columns in the certificate | 185 (287 820), 109 (309 960) | [R] |
| bound rows | 108 (47 upper `a`, 5 lower `a`, 50 upper `e`, 6 lower `e`) | [R] |
| admissible solid parameters S | {0, 1, 36, 40, 41, 45, 56, 80, 81} | [P] |
| non-trivial x for pricing | 36, 40, 41, 45, 56 | [P] |

## 4. The certificate and the pricing

| quantity | (0, 287 820) | (0, 309 960) |
|---|---|---|
| unshifted Farkas margin | 1 | 1 |
| shift δ_x | 1/(20 · 7 381) per x | same |
| shifted margin LB − UB | **3/4** | **3/4** |
| CP-SAT pricing | all x `ok` | all x `ok` |
| exact B&B nodes (x = 36, 40, 41, 45, 56) | 145, 1, 1, 1, 39 | 1, 1, 1, 95, 7 |
| B&B wall time | 39 s + 1 s + … = 42 s | 27 s + 2 s = 29 s |
| forcing bound Σ_{k∉{−1,0,2}} n_k (independent system) | ≤ 3.064 249 · 10⁻⁶ | ≤ 4.569 264 · 10⁻⁶ |
| forcing bound at (1, 295 282) / (1, 317 422) | 1.772 720 · 10⁻⁴ / 4.895 332 · 10⁻⁷ | |
| negative control, no exclusion | 4 172 846.487 | 27 122 470.675 |
| negative control, only N₄₀ = 0 | 2 155 974.901 | — |

The shifted margin 3/4 is `LB − UB` in the exact arithmetic of `farkas_indep.py` and of the
independent master. The CP-SAT minima are printed as `min −1.000000000379e12` etc. because the
pricing objective is scaled by D = 10¹²; the comparison with `thr` is the exact one.

## 5. What the notes count and what we count

| notes (v2) | merged paper | reconciliation |
|---|---|---|
| "185 resp. 109 solid types", T₀ | §7.4: 185 and 109 columns | [R] |
| "≈ 0.063 / 0.032 phase-one value" | not printed (floating point, not a proof) | dropped per the plan |
| "14 rounds and 384 types / 18 rounds and 488 types" | §11 (verification), as history | [N] |
| "145 and 39 nodes / 95 and 7 nodes" | §7.5 | [R] exact |
| "529 rows" positive control | §7.6 | [R] exact |
| Lemma 4.1 | Lemma 7.2 | same statement, [AG39] cited |
| Theorem 5.1 | Theorem 7.4 | same statement |
| Cor. 1.2 (Marshall-only route) | Remark 8.2 | kept as an independent route, not used |
