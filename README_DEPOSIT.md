# Deposit — Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4

Everything needed to re-check the paper's two computer-assisted results, and the records of the run
that produced its numbers.

## Layout

- `paper/` — `paper.pdf` (18 pp), `paper.tex`, `PAPER.md` (the source), the house build script and the
  format checker.
- `records/` — `GATE.md` (signed prior-art gate), `SCOUT.md` (its evidence log), `VERIFICATION.md`
  (every re-run: commands, machine, hashes, numbers), `NUMBERS.md` (one notation, every count traced),
  `LAYER13.md`, `LAYER14.md`, `LAYER15_CLAIMS.md`, `LAYERS_10_11.md`, `REVIEW_TRIAGE.md`, and the two
  referee reports in `records/reviews/`.
- `verification/original/` — the author's certificates (`cert_dw_0_287820.json`, `cert_dw_0_309960.json`),
  his checker (`verify_cert.py`), the second Farkas implementation (`farkas_indep.py`), the solver-free
  pricing (`bb_pricing_exact.py`), the positive control (`posctrl_q9.py`) and the master builder
  (`exact_dw4.py`, `dw5.py`, `base.py`, `ext.py`). Re-running these needs the published supplement of
  [CL8] (DOI 10.5281/zenodo.24984961, supplement v10) and its per-solid bound files; the commands are
  in `records/VERIFICATION.md` §1, §3, §4.
- `verification/independent/` — a **self-contained** check that needs no other code: `indep_master.py`
  (the master re-derived from the definitions), `verify_indep.py`, the mapped certificates
  `cert_indep_*.json`, the column lists `cols_*.json` and the 22 bound files in `bounds/`.
- `logs/` — the fresh-unpack run of `run_verify.sh`.

## The one command that needs nothing else

```
cd verification/independent
python3 verify_indep.py 287820
python3 verify_indep.py 309960
```

Each rebuilds the master (581 rows, 1 905 / 1 931 unknowns), reads the mapped multipliers and prints
`LB - UB = 3/4 -> INFEASIBLE (certificate valid)`. Rational arithmetic only: no Solver, no
floating point, no network. Python 3.9 or later; nothing outside the standard library.

## What the two results are

1. **Theorem 7.3.** No Cameron–Liebler line class of PG(4,9) with (r,|L|) = (0,287 820) or (0,309 960);
   none at the complements. The certificate is a shifted Farkas certificate over a column-generation
   master whose solid sections are integer index distributions; the pricing step is proved by an exact
   branch and bound (the author's `bb_pricing_exact.py`, run here: 145/39 nodes and 95/7 nodes).
2. **Theorem 5.2.** The counts a set of type (3,6) of AG(4,9) would force are a solution of the
   counting system at all four pairs — so no certificate over that system alone excludes them.

## Hashes

`SHA256SUMS` lists every file of this deposit. `shasum -a 256 -c SHA256SUMS` from the unpacked
root verifies all of them.
