# Layers 10 and 11 — definition bridges, and name/line anchors

## Layer 10: every object of this paper and the object it is a version of

| this paper | source object | bridge |
|---|---|---|
| set of type (m,n) of AG(r,q) | same (draft §1; TS81 via Durante §2.2) | identical definition: every line meets it in m or n points, both occurring |
| L_X | draft's L_X | identical: affine lines meeting X in n points |
| weight c_P, parameter C | [CL8, §2] | c_P = ((q+1)k_P − r)/(q(q+1)); C = Σc_P; |L| = θ₃C in PG(4,q) |
| residue r | [CL8, Lemma 2.2] | r ∈ {0,…,q}, m_π ≡ r (mod q+1) |
| index k_P, plane type j_π | [CL8, Lemma 2.3] | q(q+1)c_P = (q+1)k_P − r; c(π) = j_π + r/(q+1) |
| solid parameter x_T | [CL8, §2] | x_T = c(T) ∈ ℤ |
| system Σ | [CL8, Definition 3.4] | (E1)–(E6) with the moment identities of Lemmas 3.1–3.3 and Table 1 |
| solid type τ | notes §5.1 | integer vector with the three moments, the per-solid bounds, and Σ_{k∉{−1,0,2}}p_k ≥ 1 |
| λ_τ, link rows | notes §5.1 (∗) | a_{k,x} = Σ_τ p_k(τ)λ_τ, N_x = Σ_τ λ_τ |
| plane profile y_{j,p} | notes Lemma 2.1 | ten solid parameters through a plane of type j sum to C + 9j + 9r/10 |
| certificate | notes §5.2 | (types T₀, multipliers y as fractions, shifts δ) |
| A₉ | [CL8, §9.2] | {x ∈ {26,30,32,36,37} : PG(3,9) has a class with parameter x or 82−x} |
| twelve classes | draft Table 1 | the prime-order subgroups of AΓL(3,9), representatives fixed |
| β (Baer cone) | notes Lemma 7.1 | vertex V over a Baer subplane of PG(2,3) |

No object of the paper is a re-definition: each is either identical to the source's or a restriction
of it stated with its extra hypothesis (solid type adds Lemma 7.2's row; A₉ fixes the candidate list).

## Layer 11: every citation and cross-reference resolves

Citations. [1] is the published CL8 paper (deposit hash `f962d9ef`, DOI 10.5281/zenodo.24984961) and
every reference to its sections is to v1.2.4's numbering: Theorem F (§9.3), Remark 9.1(2) (§9.2),
Definition 3.4 (§3), Lemmas 2.2, 2.3, 3.1–3.3, 9.2, §9.1 (the line–flag system and the bound
display). The notes' "Theorem 11.3" was mapped to Theorem F (see LAYER13). [24] is [AG39]
(`jpbald93/ag39-type36-lean`, release of 2026-12-11, PIN.md gives the Lean pin) and is cited where its
theorem is used: Lemma 7.2, Theorem 11.2, Corollary 6.2, §1, §8. [16] is Marshall's record
10.5281/zenodo.24903085. [10] is Durante EJC 21(4) (2014) #P4.13, quoted for TS81's theorem,
Prop. 11 and Cor. 12; [18] Penttila–Royle DCC 6 (1995); [12] Gavrilyuk–Metsch; [22] Ball–Blokhuis–
Mazzocca (the [BBM] of the notes); [23] Beutelspacher and Heim; [25] Sziklai–Szőnyi–Weiner.

Internal cross-references. Every "Lemma n.m", "Theorem n.m", "§n.m" in the text was checked against
the section it names; the build script compiles with no undefined reference (the paper uses no \ref
labels — the numbers are literal). The one reference that was wrong in the draft, "Lemma 12.2(b)" in
the ablation table, is now "Lemma 12.1(b)".

Statements used before they are proved: none — each numbered statement is proved where it first
appears, and the only forward reference is Theorem 7.3, announced in §1 and proved in §7.
