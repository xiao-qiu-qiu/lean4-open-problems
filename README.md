<div align="center">

<img src="assets/banner.svg" alt="Lean 4 Open Problems" width="100%" />

<br />

[![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0-3B82F6?style=for-the-badge)](https://github.com/leanprover/lean4/releases/tag/v4.36.0)
[![Repositories](https://img.shields.io/badge/Unconditional_Proofs-57-10B981?style=for-the-badge)](#full-catalog-57-unconditional-formalizations)
[![Axioms](https://img.shields.io/badge/Axioms-propext_%7C_Classical.choice_%7C_Quot.sound-6366F1?style=for-the-badge)](#30-second-offline-kernel-verification)
[![Zero Sorry](https://img.shields.io/badge/Sorry-0-059669?style=for-the-badge)](#30-second-offline-kernel-verification)
[![License](https://img.shields.io/badge/License-Apache--2.0-64748B?style=for-the-badge)](LICENSE)

<p>
  <b>A curated portal of 57 machine-verified Lean 4.36.0 repositories</b> settling, refuting, or sharpening open problems and conjectures across analytic number theory, combinatorics, geometry, ergodic theory, and harmonic analysis.
</p>

<p>
  <a href="README_zh.md"><b>中文总览 (README_zh.md)</b></a> ·
  <a href="#featured-highlights-top-10"><b>Featured Highlights</b></a> ·
  <a href="#30-second-offline-kernel-verification"><b>30-Second Offline Replay</b></a> ·
  <a href="#full-catalog-57-unconditional-formalizations"><b>Full Catalog (57)</b></a> ·
  <a href="#ai-contribution--academic-integrity-statement"><b>AI Contribution</b></a>
</p>

</div>

---

## Featured Highlights (Top 10)

Every entry below compiles unconditionally in **Lean 4.36.0** with **zero `sorry`**, **zero custom axioms**, and ships a binary-free offline `.jsonl` export verified by empty-environment `leanchecker --from-export`.

| # | Repository | Target Problem / Venue | Kind | Core Formalized Result |
|---:|---|---|---|---|
| 1 | **[jacobsthal-superlogarithmic-lean](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean)** ([v2.0.0](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean/releases/tag/v2.0.0)) | Jacobsthal's function $h(k)$ (sharpening OpenAI Thm 1.1) | **Record / Effective** | Unconditional superlogarithmic saving $h(k) \ll k^2 \exp(-c(\log\log k)^2)$; `v2.0.0` eliminates non-effective Siegel's theorem with an explicit exponent |
| 2 | **[root-sieve-lean](https://github.com/xiao-qiu-qiu/root-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/root-sieve-lean/releases/tag/v1.0.0)) | Irreducible polynomial root sieves ($n^2+1$ & general) and number-field norms | **Superlog Record** | 488 inputs end-to-end (including Landau's prime ideal theorem & Perron shift): superlogarithmic saving $Ck^2\exp(-c(\log\log k)^2)$ for root sieves and fixed number-field norms |
| 3 | **[chan-squarefull-variance-lean](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean/releases/tag/v1.0.0)) | T. H. Chan, *Illinois J. Math.* (2023), Conj. 1 (with [transition curve](https://github.com/xiao-qiu-qiu/squarefull-transition-lean) & [cubefull variance](https://github.com/xiao-qiu-qiu/cubefull-variance-lean) trilogy) | **Full Closure / Trilogy** | Unconditional proof over the full conjectured range $X^\varepsilon \le H \le X^{1/4-\varepsilon}$ (previously conditional on RH/LH); companions formalize the critical wave curve ($O(P^{-1/40})$) and cubefull variance up to $T^{7/16-\varepsilon}$ with critical drift |
| 4 | **[large-dim-sieve-lean](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean/releases/tag/v1.0.0)) | Large-dimension lower sieve under one-sided upper dimension & unweighted $R_1$ | **Sieve Theorem** | 77 modules unconditionally reaching sifting limit $2\kappa + O(1/\kappa)$, yielding $O_k(N^{2k+(C+1)/k})$ for large-dimension $k$-class coverings |
| 5 | **[dimension-two-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean/releases/tag/v1.0.0)) | Dimension-2 lower sieve (paired with [3D](https://github.com/xiao-qiu-qiu/dimension-three-sieve-lean) & [4D](https://github.com/xiao-qiu-qiu/dimension-four-sieve-lean) record trilogy) | **Record Trilogy** | 2D limit strictly $< 4.210$ (improving DHR $4.266$ & Martin $4.27$); companion 3D ($< 6.390$) and 4D ($< 8.391$) records with field-uniform ideal gap bounds |
| 6 | **[signed-ising-tree-lean](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean/releases/tag/v1.0.0)) | Critical IID factors for periodic signed Ising models on covering trees | **Full Characterization** | 219 modules / 2,391 theorems: exact characterization of weak approximation, equivariant FIID at criticality $\lambda_2 \le 1$, and rigid-edge cycle obstructions |
| 7 | **[poisson-sharp-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean/releases/tag/v1.0.0)) | Metric Poissonian pair correlations (paired with [high-dim](https://github.com/xiao-qiu-qiu/poisson-pair-correlations-lean) & [BCGW Q1.7 refutation](https://github.com/xiao-qiu-qiu/poisson-counter-mppc-lean)) | **Sharp Threshold** | Sharp 1D logarithmic-power sufficiency ($E_N \ll N^3 \exp(-12\sqrt{\ell\log\ell})/L$, yielding all $C>1$); companions refute BCGW Question 1.7 and establish the $A=2$ phase transition |
| 8 | **[moving-targets-ds-lean](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean/releases/tag/v1.0.0)) | Hauke–Ramírez Conj. 1 & Allen–Ramírez Conj. 2 (with [dual case](https://github.com/xiao-qiu-qiu/dual-moving-targets-lean)) | **Full Closure** | 102 modules replacing KMY inputs with an elementary closed-walk trace, proving high-dim moving-target Duffin–Schaeffer counting & zero-one laws for $(1,2)$ and $(2,1)$ |
| 9 | **[prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean/releases/tag/v1.0.0)) | Consecutive large prime gap chains (paired with [coloured chains](https://github.com/xiao-qiu-qiu/coloured-prime-gap-chains-lean)) | **Sharp Record** | 147 modules (recompiling classical BV & quantitative linear sieve): sharpens $\kappa=4$ to $3.999$, reducing single/double gaps to 4 / 26 nodes with positive lower density |
| 10 | **[exceptional-slope-lean](https://github.com/xiao-qiu-qiu/exceptional-slope-lean)** ([v1.0.0](https://github.com/xiao-qiu-qiu/exceptional-slope-lean/releases/tag/v1.0.0)) | Jiang–Polyanskii, *Forum Math. Sigma* 13 (2025), Prob. 5.4 | **Full Closure** | 57 modules / 1,431 theorems (including ADE root classification & Weyl orbits): closes **all 27 remaining cases** and all $p \ge 3$ with $k_p(2) = p^2/(p-1)^2$ |

---

## 30-Second Offline Kernel Verification

You do **not** need to download or build Mathlib (10+ GB) to audit any theorem in this collection. Every repository's GitHub Release ships a **binary-free, cross-platform `*-4.36.0-kernel.zip`** containing the standalone Lean kernel export (`.jsonl`), source files, `Audit.lean`, and `verify/replay.py`.

1. Install official **Lean 4.36.0** (`commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and Python 3.10+.
2. Download & unzip any repository's `*-4.36.0-kernel.zip` from its Release page.
3. Run from the extracted root:

```bash
python -I -B verify/replay.py --bin /path/to/lean-4.36.0/bin
```

`replay.py` checks the SHA-256 of the `.jsonl` export, inspects its theorem signatures and axioms, and replays the entire closure in an **empty working directory with `LEAN_PATH` unset** via `leanchecker --from-export`, verifying:
- Transitive axioms strictly $\subseteq \{\texttt{propext},\,\texttt{Classical.choice},\,\texttt{Quot.sound}\}$
- Zero `sorry`, zero `admit`, zero custom `axiom`, zero `native_decide`, zero `unsafe`
- `Lean default kernel accepts the solution` · `leanchecker exit 0`

---

## Full Catalog (57 Unconditional Formalizations)

> *All 57 repositories in the five tables have a Lean 4.36.0 proof over locked Mathlib (`fc4f59e5`). In `artin-sparse-pools-lean`, `Artin.short_window` also uses `lsernau/grh-lean` and Goldbach's `GrhProgressionError`. The release includes the explicit reduction `Artin.short_window_of_ap`.*

<details open>
<summary><b>1. Analytic Number Theory, Sieves & Prime Gaps (17 repositories)</b></summary>

| Repository | Summary |
|---|---|
| [jacobsthal-superlogarithmic-lean](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean) | Superlogarithmic saving $h(k) \ll k^2 \exp(-c(\log\log k)^2)$; `v2.0.0` removes non-effective Siegel's theorem |
| [prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/prime-gap-chains-lean) | Consecutive large prime gap chains & sharp finite-difference boxes (4 nodes / 26 nodes / $7.998 k^2$) |
| [coloured-prime-gap-chains-lean](https://github.com/xiao-qiu-qiu/coloured-prime-gap-chains-lean) | Full-length coloured chains of large prime gaps and exponentially many frequent residue words |
| [root-sieve-lean](https://github.com/xiao-qiu-qiu/root-sieve-lean) | Superlogarithmic gap upper bounds for polynomial root sieves ($n^2+1$ & general irreducible) and fixed number-field norms |
| [artin-sparse-pools-lean](https://github.com/xiao-qiu-qiu/artin-sparse-pools-lean) | Average Artin primitive-root theorem over arbitrary polynomial-size sparse prime pools at short base scales (`v2.0.0` adds short-window corollary) |
| [dimension-two-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-two-sieve-lean) | Dimension-2 lower sieve strictly below $4.210$ (improving DHR $4.266$ and Martin $4.27$) with in-kernel certificate |
| [dimension-three-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-three-sieve-lean) | Dimension-3 lower sieve strictly below $6.390$ (balanced & one-sided) and field-uniform cubic ideal gaps |
| [dimension-four-sieve-lean](https://github.com/xiao-qiu-qiu/dimension-four-sieve-lean) | Dimension-4 lower sieve strictly below $8.391$ and field-uniform quartic ideal gaps |
| [large-dim-sieve-lean](https://github.com/xiao-qiu-qiu/large-dim-sieve-lean) | Large-dimension lower sieve at level $2\kappa + O(1/\kappa)$ under one-sided upper dimension and unweighted remainder $R_1$ |
| [ostmann-windows-lean](https://github.com/xiao-qiu-qiu/ostmann-windows-lean) | Quantitative finite-window discrepancy lower bounds for sumsets $A+B$ near the primes |
| [erdos-460-greedy-lean](https://github.com/xiao-qiu-qiu/erdos-460-greedy-lean) | Erdős #460. Part (ii) is false for both scans. Simultaneous oscillation, sharp prefix losses and a common unbounded loss on full intervals. [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-460-greedy-lean/releases/tag/v1.0.0) |
| [erdos-950-prime-peaks-lean](https://github.com/xiao-qiu-qiu/erdos-950-prime-peaks-lean) | Erdős #950. Proportional simultaneous peaks, limsup at least 2 and prime-pattern recovery over a quadratic range. [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-950-prime-peaks-lean/releases/tag/v1.0.0) |
| [erdos-367-powerful-parts-lean](https://github.com/xiao-qiu-qiu/erdos-367-powerful-parts-lean) | Erdős #367. Quadratic bound exactly through length two, logarithmic gains and unbounded factors at every even threshold above two. [v1.0.0](https://github.com/xiao-qiu-qiu/erdos-367-powerful-parts-lean/releases/tag/v1.0.0) |
| [reduced-residues-poisson-lean](https://github.com/xiao-qiu-qiu/reduced-residues-poisson-lean) | Two-sided Poisson error for every interval length and modulus. Exact criteria for convergence and for a positive variance-to-mean ratio. [v1.0.0](https://github.com/xiao-qiu-qiu/reduced-residues-poisson-lean/releases/tag/v1.0.0) |
| [chan-squarefull-variance-lean](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean) | Chan’s first conjecture on squarefull variance, unconditionally for the full range of real windows. [v1.0.0](https://github.com/xiao-qiu-qiu/chan-squarefull-variance-lean/releases/tag/v1.0.0) |
| [squarefull-transition-lean](https://github.com/xiao-qiu-qiu/squarefull-transition-lean) | Squarefull variance at the transition scale, with a two-term centering, moving windows and an explicit frequency series. [v1.0.0](https://github.com/xiao-qiu-qiu/squarefull-transition-lean/releases/tag/v1.0.0) |
| [cubefull-variance-lean](https://github.com/xiao-qiu-qiu/cubefull-variance-lean) | For continuous cube-root sampling with fixed BV weights and $T,H\to\infty$, two-term centered moment limits for $H\le T^{7/16-\varepsilon}$ ($\varepsilon>0$ fixed) and a one-term centered mean-square law for $H/T^{2/5}\to v\in[0,\infty)$. [v1.0.0](https://github.com/xiao-qiu-qiu/cubefull-variance-lean/releases/tag/v1.0.0) |

</details>

<details>
<summary><b>2. Additive Combinatorics, Ergodic Theory & Harmonic Analysis (11 repositories)</b></summary>

| Repository | Summary |
|---|---|
| [locality-gap-lean](https://github.com/xiao-qiu-qiu/locality-gap-lean) | Punctured-grid refutation of van Hintum–Keevash (*Adv. Math.* 2026) Conjecture 12.4 |
| [bohr-null-gap-lean](https://github.com/xiao-qiu-qiu/bohr-null-gap-lean) | Hartman-uniform mean at maximal distance $2$ from every FS-mean (refuting Griesmer *FMS* 2026 Q10.5) |
| [atomless-fibonacci-lean](https://github.com/xiao-qiu-qiu/atomless-fibonacci-lean) | Atomless rational Fibonacci-positive measure with zero-Hausdorff-dimension spectrum (Petrov–Scott *FMS* 2026 Prob. 10.5) |
| [bernoulli-concentration-lean](https://github.com/xiao-qiu-qiu/bernoulli-concentration-lean) | Settling Beker (*BLMS* 2024) Question 3.2: $\ge c_p n^2$ distinct consecutive sums whp |
| [unrestricted-asymmetric-lean](https://github.com/xiao-qiu-qiu/unrestricted-asymmetric-lean) | Density counterexamples refuting all 4 assertions of Kousek (*FMS* 2026) Questions 7.8–7.9 |
| [condition-p-ergodic-lean](https://github.com/xiao-qiu-qiu/condition-p-ergodic-lean) | Positive chain expansions answering Donoso–Maass–Saavedra-Araya (*BLMS* 2025) Questions 1–2 under Condition (P) |
| [shrinking-targets-ergodic-lean](https://github.com/xiao-qiu-qiu/shrinking-targets-ergodic-lean) | Answering Saavedra-Araya (*IMRN* 2026) Question 3 on shrinking-target ergodic averages |
| [interval-schur-lean](https://github.com/xiao-qiu-qiu/interval-schur-lean) | Exact interval Schur number $I(4)=41 < 45=S(4)$, refuting ACOS (*Combinatorica* 2025) Conjecture 6.4 |
| [sumset-thresholds-lean](https://github.com/xiao-qiu-qiu/sumset-thresholds-lean) | Six-element counterexample family refuting Granville–Shakan–Walker (*Combinatorica* 2023 §2) threshold inequality |
| [restricted-sumsets-three-lean](https://github.com/xiao-qiu-qiu/restricted-sumsets-three-lean) | Matching-deletion restricted sumsets: finite-box limits for all $k\ge 2$, $32/55$ upper bound, critical-line classification, $9/16$ construction |
| [convex-doubling-lean](https://github.com/xiao-qiu-qiu/convex-doubling-lean) | Settling *Combinatorica* 2026 convex small-doubling $\Theta(\sqrt{n})$ threshold and exact $1\le K<2$ formula |

</details>

<details>
<summary><b>3. Extremal, Structural & Probabilistic Combinatorics (12 repositories)</b></summary>

| Repository | Summary |
|---|---|
| [rothschild-balance-lean](https://github.com/xiao-qiu-qiu/rothschild-balance-lean) | Two-colour Erdős–Rothschild integer optimization for all $k\ge 3$ (Pikhurko–Staden *FMS* 2024 Conj. 1.14) |
| [ramsey-turan-phase-lean](https://github.com/xiao-qiu-qiu/ramsey-turan-phase-lean) | Exact generalized Ramsey–Turán periodicity threshold limit $T(s)/s \to c_\star \in (2.73623, 2.73624)$ (*FMS* 2025 §5) |
| [cyclic-factor-minimizer-lean](https://github.com/xiao-qiu-qiu/cyclic-factor-minimizer-lean) | Disproving Draganić–Keevash–Müyesser (*IMRN* 2025) $C_4$-factor minimizer conjecture + exact global regular reduction |
| [cycle-cover-cut-lean](https://github.com/xiao-qiu-qiu/cycle-cover-cut-lean) | 12-vertex strongly connected digraph refuting Lo–Patel–Yıldız (*FMS* 2025) Conjecture 9.2 + sharp cut thresholds |
| [matroid-connection-lean](https://github.com/xiao-qiu-qiu/matroid-connection-lean) | Linear vertical-connectivity hitting time and $O_P(1)$ window in random matroids (Gao–Mausberg–Nelson *JCTB* 2026) |
| [norm-graph-concentration-lean](https://github.com/xiao-qiu-qiu/norm-graph-concentration-lean) | Second-moment concentration settling projective norm graph Conjecture 2 (*FMS* 2026) |
| [dense-independent-trees-lean](https://github.com/xiao-qiu-qiu/dense-independent-trees-lean) | Exact depth-3 IST threshold $d^2/(n\log n)=2$ and $d=n-3$ 4-cycle classification ($e^{-1/8}$ limit, *RSA* 2026 Conj. 5.2) |
| [simultaneous-sidorenko-lean](https://github.com/xiao-qiu-qiu/simultaneous-sidorenko-lean) | Infinite planar bipartite family with simultaneous exact homomorphism density prescription in a single regular step graphon |
| [two-component-flows-lean](https://github.com/xiao-qiu-qiu/two-component-flows-lean) | Minimal 4-vertex, 2-arc refutation of two-component submodular flow integrality/TDI extension (*Combinatorica* 2024 §6) |
| [monotone-triple-lean](https://github.com/xiao-qiu-qiu/monotone-triple-lean) | Quadratic lower bound $g(n,3) \ge n^2/2 - O(n^{3/2})$ refuting linear growth (*Combinatorica* 2024) + sharp threshold $n+2$ |
| [local-irregular-extremal-lean](https://github.com/xiao-qiu-qiu/local-irregular-extremal-lean) | Exact locally irregular edge maxima & extremal classification across non-triangular bands and linear wedges (*JCTB* 2026) |
| [ordered-matrix-removal-lean](https://github.com/xiao-qiu-qiu/ordered-matrix-removal-lean) | Quantitative induced removal lemmas for ordered binary matrices (doubly exponential general; singly exponential single-exceptional-column) |

</details>

<details>
<summary><b>4. Geometry, Rigidity, Spherical Codes & Discrete Analysis (8 repositories)</b></summary>

| Repository | Summary |
|---|---|
| [exceptional-slope-lean](https://github.com/xiao-qiu-qiu/exceptional-slope-lean) | Exact two-distance slopes at $\lambda=2$, closing all 27 remaining cases of Jiang–Polyanskii (*FMS* 2025) Problem 5.4 |
| [volume-rigidity-flex-lean](https://github.com/xiao-qiu-qiu/volume-rigidity-flex-lean) | Apex-metric volume flex refuting CJT (*Combinatorica* 2026) Conj. 22 for all $d\ge 7$ and LNPR (*FMS* 2025) Hall Conj. 4.1–4.2 |
| [bipyramid-resonance-lean](https://github.com/xiao-qiu-qiu/bipyramid-resonance-lean) | Convex simplicial bipyramid resonance refuting CJT (*Combinatorica* 2026 §5.2) infinitesimal rigidity for all $d\ge 4$ |
| [open-angle-gap-lean](https://github.com/xiao-qiu-qiu/open-angle-gap-lean) | Linear modularity gap refuting spherical code Conjecture 2.6 (*Combinatorica* 2025) for a countable nonclosed angle set |
| [diamond-norm-lean](https://github.com/xiao-qiu-qiu/diamond-norm-lean) | Two-colour solution to Ivan–Leader–Walters (*FMS* 2026) Question 5 (minimal norm 2, dimension 3, cube side 5) |
| [coded-boolean-fourier-lean](https://github.com/xiao-qiu-qiu/coded-boolean-fourier-lean) | Odd cyclically invariant Boolean functions violating the square-root degree bound with power gain |
| [small-square-directions-lean](https://github.com/xiao-qiu-qiu/small-square-directions-lean) | Exact minimum direction counts (14 / 16 / 24) for 4- and 5-point prime-field square grids |
| [signed-ising-tree-lean](https://github.com/xiao-qiu-qiu/signed-ising-tree-lean) | Critical IID factor criterion and deterministic-edge cycle obstruction for periodic signed Ising models on regular trees |

</details>

<details>
<summary><b>5. Diophantine Problems, Pair Correlations & Number-Field Lattices (9 repositories)</b></summary>

| Repository | Summary |
|---|---|
| [moving-targets-ds-lean](https://github.com/xiao-qiu-qiu/moving-targets-ds-lean) | Moving-target Duffin–Schaeffer theorem in dimension $k\ge 2$ (Hauke–Ramírez Conj. 1 & Allen–Ramírez Conj. 2 $(1,2)$) |
| [dual-moving-targets-lean](https://github.com/xiao-qiu-qiu/dual-moving-targets-lean) | Moving-target counting law in dual dimension two, completing Allen–Ramírez Conjecture 2 $(2,1)$ |
| [polynomial-moving-targets-lean](https://github.com/xiao-qiu-qiu/polynomial-moving-targets-lean) | 1D monotone moving-target Khintchine divergence for arbitrary finite polynomial families (including all algebraic irrational leading coeffs) |
| [poisson-counter-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-counter-mppc-lean) | Refutation of the sufficiency direction of Bloom–Chow–Gafni–Walker Fundamental Question 1.7 |
| [poisson-sharp-mppc-lean](https://github.com/xiao-qiu-qiu/poisson-sharp-mppc-lean) | Sharp $C>1$ logarithmic power threshold for 1D metric Poissonian pair correlation of distinct integer sequences |
| [poisson-pair-correlations-lean](https://github.com/xiao-qiu-qiu/poisson-pair-correlations-lean) | High-dimensional metric Poisson pair correlations ($C>1$ threshold, $C=1$ counterexample, near-diagonal $A=2$ phase transition) |
| [number-field-moats-lean](https://github.com/xiao-qiu-qiu/number-field-moats-lean) | Uniform connected-component bounds for bounded-step walks on full Minkowski lattices of arbitrary number fields |
| [square-progression-roles-lean](https://github.com/xiao-qiu-qiu/square-progression-roles-lean) | One square in all three positions of primitive progressions, pairwise gap gcd 24 and sharp exponent 7/8. [v1.0.0](https://github.com/xiao-qiu-qiu/square-progression-roles-lean/releases/tag/v1.0.0) |
| [ordered-square-gaps-lean](https://github.com/xiao-qiu-qiu/ordered-square-gaps-lean) | Sharp leading and second coefficients for the third and fourth smallest primitive square-progression differences. Bounds at ranks five and eight. [v1.0.0](https://github.com/xiao-qiu-qiu/ordered-square-gaps-lean/releases/tag/v1.0.0) |

</details>

<details>
<summary><b>Bonus: Conditional Formalization (1 repository)</b></summary>

| Repository | Summary |
|---|---|
| [erdos-936-abc-lean4](https://github.com/xiao-qiu-qiu/erdos-936-abc-lean4) | Conditional Lean 4 proofs of Erdős Problem #936 (all 4 parts) and Brocard finiteness (#398) from the classical `abc` conjecture |

</details>

---

## Verification Architecture & Quality Gates

Rather than trusting unverified AI-written text, every repository in this collection passes a strict multi-stage verification pipeline:

1. **Prior-Art & Method Gate**: Multi-reviewer internal mathematical audit, exact integer/rational Python replay scripts, and literature checks (with dozens of prior-art collisions and unclosed attempts explicitly discarded rather than published).
2. **Native-Statement Lean 4.36.0 Formalization**: Top-level theorems are stated using native Lean/Mathlib concepts (verified via `Audit.lean`), preventing vacuous or custom-definition loopholes.
3. **Static Anti-Cheating & Hygiene Scan**: Automated verification of zero `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or `partial` in proof code, and zero bundled binaries in published kernel archives.
4. **Empty-Environment Kernel Replay**: Every standalone `.jsonl` export is verified by official `leanchecker --from-export` in an empty directory with `LEAN_PATH` unset.

---

## AI Contribution & Academic Integrity Statement

The project uses **human–AI collaboration**. The credits below describe work across the collection. Each repository records its own contributors, imported results and verification scope.

- **Core Mathematical Proofs & Lean 4 Formalization**: Developed **primarily by AI systems** (`GPT-6.3-Astra` via Dots and Codex) over locked Lean 4.36.0 / Mathlib.
- **Auditing, Verification Packaging & Documentation**: Assisted by **Gemini 4 Neon** (via Antigravity) for independent anti-cheating audits, binary-free cross-platform offline verification kits, manuscript compilation, bilingual documentation, and repository curation.
- **Human Orchestration & Verification**: The repository maintainer directed problem selection, workflow orchestration, independent machine verification (including multi-machine third-party replays), and academic integrity review.
- **No Unchecked Priority Claims**: Machine verification guarantees **100% logical soundness** of every formalized statement relative to Lean 4's kernel and the three standard axioms; it does not replace external peer review or guarantee literature priority if an independent concurrent proof exists. Corrections, literature pointers, and discussions are warmly welcomed via GitHub Issues.
