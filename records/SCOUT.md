# SCOUT — evidence log for the gate

Commands and sources behind `GATE.md`. Dates: 2026-12-11, 22:05Z–22:42Z.

## §0 Sources read

- **[CL8] v1.2.4** — `AFM/PaperCLPG78/PAPER.md` §§1–3, 9, 9.1, 9.2, 9.3, Remark 9.1, and the deposit
  `Paper-CLPG78-deposit-v1.2.4-published.zip` (paper + supplement-v10). Read in full for the
  definitions, the system and the q = 9 residue analysis.
- **[AG39]** — `AFM/PaperAG39/paper/PAPER.md` and `PIN.md`; the theorem is unrestricted (29 instances,
  no symmetry assumption).
- **Ihringer, arXiv:2312.03975v3** (May 2024) — abstract and §4 read; the two-weights device and the
  remark that affine sets are treated the same way are in §4.
- **D'haeseleer–Ihringer–Mannaert–Storme, EJC 28(4) (2021) #P4.11** — Theorems 1, 2, 27 read from the
  published PDF (the AG ↔ PG dictionary for CL k-sets). No two-intersection/weight equivalence there.
- **D'haeseleer–Mannaert–Storme–Švob, FFA 67 (2020) 101706** — cited through [CL8] and the draft; not
  read in full.
- **Durante, EJC 21(4) (2014) #P4.13, §2.2** — TS81's type restriction, Prop. 11, Cor. 12.
- **Penttila–Royle, DCC 6 (1995) 229–245** — through [AG39]'s use and the zbMATH review quoted there.
- **Marshall, Zenodo 10.5281/zenodo.24903085** — record and abstract.
- **Bald, Zenodo 24786628** (2026-12-03) — affine-plane two-intersection sets; read via the Zenodo API
  record. No overlap with r ≥ 3.

## §1 Queries run

1. `Cameron-Liebler line classes affine two-intersection sets equivalence two weights Ihringer` —
   hits: Ihringer's blog and paper, Rodgers arXiv:2006.16352, the AG(n,q) EJC paper. No statement of
   Theorem 1.
2. `Cameron-Liebler line classes PG(4,9) parameter 36 37 nonexistence 2026` — hits: De Beule–Mubayi
   non-existence (arXiv:2403.00519), the q ≡ 1 (mod 4) family, no q = 9 four-pair result.
3. `"two-intersection set" affine "Cameron-Liebler" quotient construction n-secants parallel class` —
   no quotient construction found.
4. `two-intersection sets AG(3,9) type (3,6) classification nonexistence 2026` — returns the author's
   own Zenodo preprint and generic material; nothing prior on the (3,6) question in AG(3,9) beyond
   [AG39] (which is the author's).
5. `Sziklai Szonyi Weiner sets meeting every line in 1 mod p points PG(3,q) blocking` — general
   blocking-set literature (Szőnyi's survey, Héger–Adriaensen "avoiding secants", De Beule et al.);
   no statement matching Lemma 12.1.
6. `"sets of type" OR "k-sets" "meeting every line in" "1 mod 3" points PG(2,9) PG(3,9)` — nothing.

## §2 Verdicts (as signed in GATE.md)

`EXISTS-PARTIAL`: Theorem 1(a), (b), 2 (parameter), 11.3, 12.1. `EXISTS-FULL`: Theorem 11.2 (through
[AG39]). `NONE-FOUND`: Theorem 2 (quotient), Prop. 4.3, Prop. 5.1, Thm 5.2, Lemma 5.3, Thm 6.1,
Lemma 7.2 (as a statement; [AG39] is the input), Thm 7.3, Thm 8.2, Lemma 12.2.

## §3 Gaps

- Tallini Scafati 1981 and 1982 not obtainable here.
- zbMATH/MathSciNet not queried directly.
- The Sziklai–Szőnyi–Weiner line read by abstract only.
- `Theorem 11.3` of the notes is `Theorem F` of [CL8] v1.2.4 (checked against the printed numbering).
