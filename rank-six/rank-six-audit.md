# Gamma Conjecture II for symplectic flags of rank six

**Automated audit of the proposed proof · 16 December 2026**

Theorem 1 concerns 63 nonempty dimension sets. Theorem 2 reduces arbitrary insertions to the maximal quotient of largest dimension, conditional on Gamma II there. Corollary 3 adds ranks one through five, including the two earlier ranks by explicit citation. The 120 rank and dimension-set pairs include previously known cases. No claim of priority, human verification, peer review or formal verification is made. The [separate research note](../sector-blocks/) on repeated nonzero values is outside the submission.

## Mathematical review

1. **Normalization.** The inverse ray has angle $-\phi-\pi/2$ for phase $\phi$. The half-turn is on the first factor. A right mutation fixes the second class and subtracts its Euler multiple from the first. Semiorthonormality determines new lines by left orthogonality. The inference from small enclosures to exact classes uses ordinary integrality and continuity across the tame perturbation. Merely rounding would fail to give a proof.
2. **Vertical comparison.** Checked the Mellin residue, Hessian determinant, vanishing Fourier diagonal after subtracting the base trace, Volterra kernel on the lifted sector, signed Satake parameter and sine quotient. The coefficient algebra has finite dimension. Uniform bounds before specialization control its Taylor coefficients. The logarithmic translation must be inside the base grading. These analytic steps merit independent review.
3. **Horizontal comparison.** Check the base degree of the output dual before using the projected moduli dimension. The leading lifts use a balanced splitting via the homogeneous line projection. For degree loss $e>0$ the excess codimension is $e(|h-k|+e)$. The highest lift has multiplicity one, and the sign of the wrapped Schur alternant is positive. On $\mathrm{Gr}(3,6)$ the first two elementary symmetric coordinates can agree on distinct triples, requiring higher degree separators.
4. **Growth.** The proof extracts the log-free boundary term for an entire equal-value group, differentiates the compact limit after projection to that whole group and then uses the uniform invariant cone on the tail. Pointwise convergence by itself would not suffice. Downward projective comparison recovers integral indices only. Object realization in rank six uses independent comparisons directly on each quotient.
5. **Sector.** The nonzero small poles are simple on the five nonprojective maximal quotients of rank six. An odd number of sectors can split one group at the middle ray. It must first rotate internally. Keeping each forward ray within a cone of width at most $\pi$ excludes inactive poles. After undoing the two sweeps, move the center past the lower entries before reuniting the split group. A translated list need not itself be a list at a single phase.
6. **Reference.** Checked the negative Borel convention, pairing against the relative Schubert modules, descent to the quotient and the reversed Bruhat refinement. The two reference computations for the four intermediate quotients agree. They share the raw characters and indexing, so this agreement alone cannot prove the geometric identification.
7. **Errors.** At infinity the ratio at order 201 for the four intermediate cases is bounded by $63(264.5)/(255\cdot112)<3/5$. Twice the last norm is safe. At order 141 the corresponding Lagrangian and low-rank bounds are below one half. The first outgoing step solves the pole row last. Every subsequent truncation ratio is below one half, including the first omitted order. The odd-dimensional half shift enters both the initial rows and the recursion.
8. **Completion.** The central block is pinned down only up to internal mutation. The positive integral forms for two and four planes have respectively 15 and 30 roots up to sign, giving 1,296 and 31,250 ordered bases, each a single orbit. The Lagrangian missing line admits a separate outgoing check. The comparison checks all ordered columns up to sign. A common Gram matrix alone would not suffice.

## Reproduction record

Use the commands in §7 of the [paper](rank-six.pdf). Python 3.12, assertions on, with the [pinned dependencies](../requirements.txt). No saved numerical transports are needed. The ancillary copies differ from the repository programs only in import paths and one descriptive docstring. The low-rank verifier is new.

| Variety | Direct nonzero transports | Columns after rotation | Central | Letters |
|---|---:|---:|---:|---:|
| IG(2,12) | 5 | 55 | 5 | 748 |
| IG(3,12) | 16 | 160 | 0 | 5,125 |
| IG(4,12) | 26 | 234 | 6 | 11,975 |
| IG(5,12) | 24 | 192 | 0 | 6,273 |
| LG(6,12) | 63 | 63 | 1 | 215 |
| LG(2,4) | 3 | 3 | 1 | 1 |
| IG(2,6) | 10 | 10 | 2 | 10 |
| LG(3,6) | 8 | 8 | 0 | 2 |

The two- and three-plane analytic runs recomputed all stages. For four and five planes a fresh parallel run computes the reference, endpoint and ray components concurrently using the same routines. The worker handoff checks decimal containment. A staged computation also agreed. The exact Weyl character calculation checked both the Euler and twist matrices on all four quotients. The Lagrangian run regenerated the certificate byte for byte and the zero-column calculation recovered the 32nd coordinate vector up to sign at position 31. The small verifier checks the complete computed records, including mutation words. An independent dimension count compared the Grassmannian tower with the Weyl group index for each of the 120 pairs.

## References and format

All 58 citation commands resolve to 20 entries. All 46 internal references resolve and the 19 labels are unique. All 16 arXiv abstract pages and versioned PDFs were retrieved. Each PDF matched the hash of the copy used for the audit. The Kapranov scan matched the reviewed file and the Python package release was checked against the PyPI metadata. The two earlier Hexagon v1 PDFs agree with the local submitted texts apart from the server identifier. These are submitted manuscripts. This audit checks source identification and cited passages, without independently proving the cited results.

| Reference | Checked passage and use |
|---|---|

| [1. Buch and Mihalcea](https://arxiv.org/abs/1303.6013v1) | Theorem 8.1 supplies both length tests and the coroot coefficient for the divisor. |
| [2. Chow](https://arxiv.org/abs/2501.13221v3) | Theorem 1.3 gives Gamma I for flag varieties. |
| [3. Cotti and Varchenko](https://arxiv.org/abs/2409.09657v1) | Equation (7.19), Proposition 7.14 and Theorem 7.16 give the determinant, signed pairing and equivariant divisor action. |
| [4. Fulton and Pandharipande](https://arxiv.org/abs/alg-geom/9608011v2) | Theorems 2 and 3 give dimensions and boundary control for convex targets. |
| [5. Galkin, Golyshev and Iritani](https://arxiv.org/abs/1404.6407v4) | Conjecture 4.6.1, Propositions 2.3.1 and 2.5.1, Lemmas 2.4.4, 2.5.4 and 3.4.6, (2.5.6), Sections 2.6 and 4.3–4.5, Remark 4.6.3, Sections 5–6 and Remark 6.2.6. Checked calibration, equal-value compression, Laplace contour, Euler form, wall crossings and power sums. See also Proposition 2.6.4, Corollary 2.6.6 and Theorems 1.3.1–1.3.2. |
| [6. Guseva and Novikov](https://arxiv.org/abs/2505.13005v1) | Theorem 1.2 establishes fullness and vector-bundle realization for the Kuznetsov–Polishchuk collection in type C. The citation uses the title of the arXiv version. Theorem 2.6 supplies the symplectic Borel–Bott–Weil formula for the character check. |
| [7. Hu and Ke](https://arxiv.org/abs/2103.15143v1) | Theorem 1.1 also gives the smooth quadric threefold case. |
| [8. Hu, Ke, Li and Su](https://arxiv.org/abs/2606.07418v1) | Theorems 1.1 and 1.4 concern global Gamma-I and del Pezzo surfaces. |
| [9. Iritani](https://arxiv.org/abs/0903.1463v3) | Definition 2.9 and Proposition 2.10 specify the framing and pairing conventions. |
| [10. Iritani and Koto](https://arxiv.org/abs/2307.03696v4) | Theorem 1.7 gives a formal projective bundle decomposition. The manuscript proves its analytic estimates separately. |
| [11. Johansson](https://arxiv.org/abs/1611.02831v1) | Arb midpoint-radius arithmetic used for rigorous enclosures. |
| [12. Kapranov](https://www.math.ucdavis.edu/~egorskiy/InformalAG/f20/Kapranov.pdf) | Original Inventiones paper, volume 92, pp. 479–508, Theorem 3.4, compared with entry 14. |
| [13. Kuznetsov and Polishchuk](https://arxiv.org/abs/1110.5607v2) | Theorem 1.2 gives an exceptional collection of expected length for maximal parabolics of types B, C and D. |
| [14. Kuznetsov and Smirnov](https://arxiv.org/abs/1802.08097v3) | Theorem 3.1 states the dual tautological Schur functor convention and allowed inclusion orders. |
| [15. Li, Liu, Yu and Zhang](https://arxiv.org/abs/2610.28418v1) | Theorem 1.2 establishes large-radius convergence and generic semisimplicity for general flag varieties. |
| [16. Long](https://hexagonmath.org/abs/2612.02702) | Theorems 1–2 and Proposition 4. Complete flags, refinements and sector estimate. |
| [17. Long](https://hexagonmath.org/abs/2612.02741) | Theorem 1, Proposition 2, Lemmas 3–4, Corollary 5, Lemma 6 and §§2–5. Ordinary comparison, integrality, specialization, reference and endpoint formulas. |
| [18. python-flint](https://pypi.org/project/python-flint/0.8.0/) | Version 0.8.0 and release metadata checked. |
| [19. Samokhin and van der Kallen](https://arxiv.org/abs/2407.13653v5) | Section 2.5, Definitions 3.1–3.2, Lemma 3.3, Proposition 6.1, Theorem 7.6, triangle (25), Theorems 13.1, 14.5 and 14.7. Checked negative Borel, projection cone, order, fullness and pullback. |
| [20. Tarasov and Varchenko](https://arxiv.org/abs/1901.02990v1) | Section 4 gives the equivariant projective-space solutions and Gamma normalization for comparison. |

The clean three-pass pdfLaTeX build gave 16 US Letter pages with one-inch margins, matching author and title metadata and no undefined references, missing glyphs or box warnings. All pages were rendered and inspected. The audit does not replace independent review of the analytic and categorical arguments.
