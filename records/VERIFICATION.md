# Verification — what was re-run here, where, and what it gave

All runs on **jack** (`jackagent@100.72.132.55`, gmktec, 32 cores, Python 3.14.4, numpy 2.5.5,
ortools 9.15.6755, highspy), from a **fresh copy** of the archives into `~/p2/`, on 2026-12-11
between 21:30Z and 22:40Z. Nothing was edited in the archives; the only changes are one hard-coded
path in `eval_indep.py`/`force_lp.py` (the missing `verified_bounds_q9.json`, §2) and the two
working copies of the independent builder (`AFM/PaperAG39B/indep_master.py`, `indep_check.py`).

## 0. Inputs and hashes

| file | sha256 |
|---|---|
| `affine-two-intersection-CL-draft.pdf` (v5, 14 pp, 369 856 B) | `82f43110fbeca9f94ff8bd3c85ae33b3209d71f4abd682d184be4f7202027a0a` |
| `problem92-notes.pdf` (v2, 10 pp, 279 963 B) | `ae9fd922f57ea1104d592e632cea202c499a365804ff8dfacb467fdcc6f3aad1` |
| `theorem51/cert_dw_0_287820.json` (67 011 B) | `875a48561d3d5dfa9336cea6df22a60a7738922526e234d8a985c07e4d38f7b4` |
| `theorem51/cert_dw_0_309960.json` (61 003 B) | `fe101c1bb5969ec62efd8d829f0df1132310fe11f41eeed5202557a14f4635c1` |
| `theorem51/verify_cert.py` | `ed6943868ad65030501f3013a3ccba974dcb16273d763ac8c3727c14d87ea506` |
| `theorem51/bb_pricing_exact.py` | `c0875f8495c421e7b8ed6b64fc2d7470b9eedf4a71bf956690076d4ce631a606` |
| `theorem51/farkas_indep.py` | `f62771e1d73492304b9dbd1fdcc5e2105927d38267792b4603eeed78aca396ae` |
| `theorem51/exact_dw4.py` (master builder) | `7085c868ba26bff787bc54d6bf61aeed8c37f7ecb03b6c8834f0f50da037cf74` |
| `problem92-notes/SHA256SUMS` | 232 files, **232/232 OK** on the fresh copy |

[CL8] v1.2.4 used as the published input: deposit `Paper-CLPG78-deposit-v1.2.4-published.zip`
(101 files), supplement `supplement-v10.zip`, `code/` and `pg3sys/certs/`.

## 1. The certificate and the solver-free pricing (the paper's main theorem)

`sh theorem51/run_verify.sh` on the fresh copy: **exit 0, 76.4 s total** (user 95.4 s).

| check | (0,287820) | (0,309960) |
|---|---|---|
| master | 581 rows, 1 905 unknowns, 185 columns | 581 rows, 1 931 unknowns, 109 columns |
| Farkas, unshifted | true, margin 1 | true, margin 1 |
| Farkas, shifted by δ_x | true, **LB − UB = 3/4** | true, **LB − UB = 3/4** |
| pricing (CP-SAT) at x ∈ {36,40,41,45,56} | all `ok`, 0 violators | all `ok`, 0 violators |
| exact B&B (rational, no solver) | x=36: **145 nodes, 39 s**; x=40,41: 1 node; x=45: 1; x=56: **39 nodes** → PRICING PROVED | x=36,40,41: 1 node; x=45: **95 nodes, 27 s**; x=56: **7 nodes** → PRICING PROVED |
| `farkas_indep.py` (second Farkas implementation) | LB − UB = 3/4 | LB − UB = 3/4 |

The node counts match the notes' §5.2 sentence ("145 and 39 nodes … 95 and 7") exactly. No listed
solid type had to be excluded in either B&B (T0 points excluded 0), so the pricing claim covers every
column outside the 185/109 stored ones.

**Positive control** (`posctrl_q9.py`): Star(P) (L = 820) and the complement of Line(H) (L = 597 780)
satisfy **all 529 rows** of the system, the bound display and the plane profiles exactly; 338 and 345
unknowns, 0 violations. This is the check that the system is not empty-of-solutions by construction.

**Not done, by design:** the certificates were **not regenerated** — jack has no SoPlex, and the point
of the certificate is that verification needs no solver. Verification is `check_farkas` +
`bb_pricing_exact` only.

## 2. The independent master (system, profiles, link rows)

`../indep_master.py` builds Σ₉ from the definitions: (E1)–(E5) of [CL8, Definition 3.4] with the moment
identities of Lemmas 3.1–3.3, the trivial sections (E6) from [CL8, Table 1], the bound display from the
certified per-solid bounds, the plane profiles of the notes' Lemma 2.1, and the link rows of the notes'
§5.1. `../indep_check.py` compares it with the reference builder and runs the Farkas check on **my**
rows.

| pair | rows mine / reference | unknowns | canonical rows differing | shifted certificate on my master |
|---|---|---|---|---|
| (0,287820) | 581 / 581 | 1 906 (incl. objective) / 1 905 | **0** | **LB − UB = 3/4** → infeasible |
| (0,309960) | 581 / 581 | 1 932 / 1 931 | **0** | **LB − UB = 3/4** → infeasible |

So the master is re-derived row for row, including the 108 bound rows, the 1 398 profile columns and
the link rows; the same stored multipliers give the same exact margin on the re-derived system.

Two provenance notes:

- The archive does **not** ship `/home/claude/indep9/verified_bounds_q9.json` (referenced by
  `eval_indep.py`, `force_lp.py`, `sigma_ip.py`, `scaled_lp.py`, `force_mip2.py`, `force_min.py`).
  I rebuilt it from [CL8] v1.2.4's published bound certificates (`pg3sys/certs/bounds_q9_x*_n*.json`,
  22 files), mapping the certificate families to the independent system's `('p',·)`/`('h',·)`.
  **Consequence: the bounds themselves are taken as published, not re-derived here.** Every other
  row is re-derived.
- `eval_indep.py` must run **without** `-I` (it does not insert its own path) and with the one path
  patched; `eval_theirs.py` must run **without** `-I` on this machine because ortools is installed in
  the user site (with `-I`, `-s` is implied and ortools disappears).

## 3. Theorem D(a): the counts solve the line–flag system at all four pairs

`eval_theirs.py` (the supplement's own builder + the Lemma 9.2 rows) and `eval_indep.py` (the second
implementation), exact rational arithmetic:

| pair | supplement system: unknowns / rows | independent system: unknowns / rows | outcome |
|---|---|---|---|
| (0,287820) | 38 610 / 34 571 | 37 974 / 35 178 | FEASIBLE (exact), 0 bound violations |
| (1,295282) | 39 364 / 35 507 | 38 728 / 36 103 | FEASIBLE (exact) |
| (0,309960) | 37 434 / 33 957 | 36 798 / 34 564 | FEASIBLE (exact) |
| (1,317422) | 34 974 / 32 032 | 34 338 / 32 628 | FEASIBLE (exact) |

Controls: for A = {26,30,36} and A = {26,30,37} the same counts are **NOT** a feasible point (the
independent run shows the violated `line-solid-moment` and `flag-lp` rows), as [CL8]'s certificates for
those sets require.

**Count reconciliation (step 4 of the brief).** The draft prints "34 679 rows and 38 610 unknowns" at
(0,287820). Re-run at v1.2.4 the supplement builder gives **38 610 unknowns** ✓ and **34 540 rows**
+ 31 Lemma 9.2 rows = **34 571**. The difference 108 is exactly the Lemma 9.2(c) pair rows
(9 values of x × 12 Marshall pairs) that `force_theirs.py` adds and `eval_theirs.py` does not:
34 571 + 108 = 34 679. So the draft's two numbers come from two different row sets, both of which the
counts satisfy. The independent implementation has its own counts (37 974 / 35 178; it adds the 108
pair rows and drops 562 unused point–plane–solid unknowns). Every number in the merged paper is taken
from this table, not from the draft.

## 4. Theorem 6.4: the forcing certificates

Stored multipliers, `CHECK=file`, no solver, exact weak duality (`force_lp.py` on the independent
system; `force_theirs.py` on the supplement system):

| pair | independent system, exact bound | stored? |
|---|---|---|
| (0,287820) | **3.064 249 · 10⁻⁶** | yes, re-checked |
| (0,309960) | **4.569 264 · 10⁻⁶** | yes, re-checked |
| (1,295282) | **1.772 720 · 10⁻⁴** | yes, re-checked |
| (1,317422) | **4.895 332 · 10⁻⁷** | yes, re-checked |

Each is a bound < 1 on Σ_{k∉{−1,k_H,2}} n_k, so every integer point of the system has that sum 0 —
which is what Theorem 6.4 needs. The stored negative controls reproduce the archived figures exactly:
**4 172 846.487** at (0,287820) without the exclusions and at (0,309960) **27 122 470.675**; with only
N₄₀ = 0, **2 155 974.901** — i.e. the exclusion is doing the work.

**The supplement-side certificates are stale.** Their stored `nrows` is 34 680 / 34 066 / 35 616 /
32 141 and the v1.2.4 builder now gives 34 572 / 33 958 / 35 508 / 32 033 (–108), so
`CHECK=file` rejects them ("certificate does not match this system"). I regenerated them at the
current builder (4 s each): exact bounds **3.74 · 10⁻⁶, 4.67 · 10⁻⁵, 1.93 · 10⁻⁴, 1.16 · 10⁻³**, all
< 1, and the optimum is the (3,6) configuration (n₋₁ = 3321, n₀ = 820, n₂ = 3240, N₃₆ = 4920,
N₄₅ = 2460, M₃ = 335 790, M₆ = 268 632). The supplement-side negative control (no exclusion) did not
finish in 7 minutes at the current builder and is **not** re-run; the independent one above is.

## 5. Two defects found in the inputs

1. **[CL8] v1.2.4, Table 1, last row** (residue 0, complement of Line(σ), x = q²): the plane
   distribution prints `j = q: θ₃`, but a solid has θ₃ = 820 planes and `j = 0: 1` is already there,
   so 1 + 820 = 821. The builder and the Lean theorem `triv_r0_xq2m1` use **θ₃ − 1 = 819**, and so
   does the system the certificates are checked in. Print typo in the published paper; to be reported
   to Josh (it does not affect any verdict: the row set used everywhere has 819).
2. **Citations in the notes.** "[CL8, Theorem 11.3]" does not exist in v1.2.4 — the statement intended
   is **Theorem F**; the four open pairs are **Remark 9.1(2)**. The merged paper cites v1.2.4 by name.
   The notes' new claim is exactly the removal of the 36/37 hypothesis from Theorem F, and this is not
   more than the published statement: Theorem F says "if A₉ does not contain both 36 and 37"; with both
   admitted, Remark 9.1(2) leaves the four pairs, which Theorem 5.1 kills, and complementation kills
   the other two. No overreach found.

## 6. What was not verified

- The **generation** of the certificates (SoPlex absent; two `exact_fresh_*` logs and the 14/18-round
  regeneration are read, not re-run).
- The **bound certificates** of [CL8] for q = 9 (taken from the deposit; their own verification chain
  is [CL8]'s `pi_bounds`/`check_bounds`, not re-run here — outside this paper's unit).
- The **hand reduction** from a (2,5)-set to [CL8]'s case list and the reading of the 1 414 CNFs
  (re-run in task #40; cited, not re-run here).
- The **Theorem C searches** (draft §5, 12 classes): not re-run, because Theorem C is a corollary of
  [AG39] in this paper and the appendix claims no first-ness. Their earlier two-method confirmations
  are read off the draft's logs and are not relied upon.
- The draft's §7 cyclic table (26, 30, 32, 36, 37 in PG(3,9)): the four single-solver entries are
  reported as such in the paper; not re-run.

## 7. The deposit

`deposit/` (zip `PaperAG39B-deposit.zip`) holds 61 files and `SHA256SUMS`; from a fresh unpack,
`sha256sum -c SHA256SUMS` verifies **61/61**, and inside it:

- `paper/` — the 18-page PDF, `paper.tex`, `PAPER.md`, the house build script and the format checker
  (`check_paper_format.py PAPER.md --pdf paper.pdf` → 0 failures, 0 warnings on the unpacked copy);
- `records/` — GATE, SCOUT, this file, NUMBERS, the layer records, REVIEW_TRIAGE and the two referee
  reports;
- `verification/original/` — the author's certificates and scripts, with the commands above;
- `verification/independent/` — a **self-contained** check that needs no other code and no solver:
  `python3 verify_indep.py 287820` and `… 309960` rebuild the master from `indep_master.py`, read the
  mapped multipliers (`cert_indep_*.json`) and print `LB - UB = 3/4 → INFEASIBLE (certificate valid)`
  for both pairs (22 bound files in `bounds/`, rational arithmetic only);
- `logs/` — the fresh-copy run of `run_verify.sh` and its run log.

The mapping step itself (`make_indep_cert.py`) needs the reference builder, so it is shipped for
transparency but is not part of the standalone check.


## 8. Typesetting correction (v1.0.1, 2026-12-13)

The v1.0.0 PDF printed the markdown source's inline notation literally: `L_X`, `c_P`, `q^{r−1}`
and the rest appeared with braces and underscores in the running text, because the source wrote them
outside math delimiters and the builder does not convert them. The source now wraps that notation in
math spans; the PDF is 18 pp, sha256
`105c454dce60f0ebd8557a2932bac442eae7c1efcbd7d3882a6474665c57d332`, and the format checker reports
0 failures and 0 warnings. No text, number, theorem or computation was changed in this correction;
only the typesetting of the same source. The v1.0.0 PDF (19 pp) was
`7db8e90fbe28fa11bd45fcffa7dffed4bc2c43e83b0afcf0efd14ad324279c88`.
