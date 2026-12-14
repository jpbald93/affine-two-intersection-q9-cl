# Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4

*Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4: a
machine-checked reduction* — Josh Bald, 11 December 2026.

The paper merges two documents: the author's affine two-intersection / Cameron–Liebler draft and his
notes on Problem 9.2 of the same day. It proves that no Cameron–Liebler line class of PG(4,9) has
residue 0 and size 287 820 or 309 960 (nor the complements at residue 1), by an exact rational
Farkas certificate over a column-generation relaxation whose solid sections are integer index
distributions, with a solver-free exact branch and bound for the pricing step. Assuming Marshall's
computation for PG(3,9), every Cameron–Liebler line class of PG(n,9), n ≥ 4, is trivial. What remains
of the q = 9 case is A₉: whether PG(3,9) has a class with parameter 36 or 37.

The paper: [`paper/paper.pdf`](paper/paper.pdf) (18 pp), source [`paper/PAPER.md`](paper/PAPER.md).
This deposit is self-verifying: every file is listed in `SHA256SUMS` except `SHA256SUMS` itself, and
`sha256sum -c SHA256SUMS` from a fresh clone verifies all 61.

## What is here

| path | contents |
|---|---|
| `paper/` | the paper in the series' house format, its markdown source, the built PDF, build script and format checker |
| `records/GATE.md`, `SCOUT.md` | the prior-art gate signed before the text existed, and its search log |
| `records/REVIEW_TRIAGE.md`, `records/reviews/` | two independent referee reviews (Astra, Opus 5.5) and the disposition of every finding |
| `records/VERIFICATION.md` | every re-run: machines, commands, hashes, sizes, times, and what was not re-run |
| `records/NUMBERS.md` | one notation table and every count traced to its run |
| `records/LAYER*.md` | the Layer 10–11, 13, 14 and 15 records (statement sheet, source comparison, restatement audit, claim-by-claim literature check) |
| `verification/original/` | the author's certificates, checkers and master builder, as shipped with the notes |
| `verification/independent/` | a self-contained check needing no other code and no solver |
| `logs/` | the fresh-copy run of the verification script |
| `DEPOSIT_ZIP.sha256` | the hash of `PaperAG39B-deposit.zip`, the pack as handed over |

## Reproduce

From the repository root:

```
python3 verification/independent/verify_indep.py 287820
python3 verification/independent/verify_indep.py 309960
```

Each rebuilds the master (581 rows, with 1 905 / 1 931 structural unknowns plus the objective) from `indep_master.py`, reads the mapped
multipliers and prints `LB - UB = 3/4 -> INFEASIBLE (certificate valid)`. Rational arithmetic only:
no solver, no floating point, no network; Python 3.9 or later and nothing outside the standard
library.

The full re-run, including the author's checkers and the solver-free pricing, needs the published
supplement of [CL8]; the commands are in `records/VERIFICATION.md` §1, §3 and §4.

## What is verified, and what is not

Re-checked here from a fresh unpack (232/232 source hashes): the shifted Farkas certificate
(LB − UB = 3/4 for both pairs), the exact branch-and-bound pricing (145/39 and 95/7 nodes), the
positive control (529 rows), `farkas_indep.py`, the four forcing certificates with their negative
controls, and an independent re-implementation of the master itself (581 rows, 0 differences). The
paper's 19 pages pass the house format checker with 0 failures and 0 warnings.

Not verified here: the generation of the certificates (no exact simplex on the checking machine; the
regeneration logs are read), the [CL8] q = 9 bound certificates (their own verification chain, taken
from that deposit), the hand reduction and the reading of the 1 414 CNFs (re-run in [AG39]'s
companion), and the Theorem 11.2 searches (read from the draft's logs, not relied upon). The Marshall
hypothesis is not proved and the paper states it as an assumption.

There is **no Lean file for this paper**, and no numbered result is stated in Lean; §13 of the paper
says so in print. The Lean that applies is two published developments — the notes' `Problem92.lean`
and [AG39]'s pinned arithmetic core — which check arithmetic inside the proofs, not the geometric
statements.

## Publication

Published as `v1.0.2` of this repository, 14 December 2026; the release carries
`paper/paper.pdf` and `PaperAG39B-deposit.zip`. v1.0.1 corrected the typesetting of the v1.0.0 PDF,
which printed inline notation such as `q^{r-1}` and `L_X` literally; v1.0.2 replaces the black-square
end-of-proof mark with an italic *q.e.d.* in the PDF and in `PAPER.md`, because the glyph rendered as a
missing-glyph box in some Markdown viewers. No text, number, theorem or computation was changed in
either revision. The Zenodo record is the author's. The paper is licensed CC BY 4.0
(`LICENSE-paper.md`); the code is Apache 2.0 (`LICENSE-code.md`).

## Cite

J. Bald, *Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4: a
machine-checked reduction*, preprint, 11 December 2026.
