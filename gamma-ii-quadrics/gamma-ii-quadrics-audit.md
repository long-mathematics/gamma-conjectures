# Gamma Conjecture II for even-dimensional intersections of two quadrics

**Christopher D. Long · 15 December 2026 · Hexagon 2612.02391**

This is the automated audit of the submitted version. The submission records primarily AI-generated text and no human verification. The submission identifier records a deposit. It does not establish moderation, publication or independent review.

## What the paper claims

For a smooth complete intersection of two quadrics in $\mathbf P^{2n+2}$, $n\geq 2$, Theorem 1 assumes the following value in Hu's marked real primitive basis.

$$
\langle\varepsilon_1,\ldots,\varepsilon_{2n+3}\rangle^X_{0,\,2n+3,\,n}=(-1)^n/2.
$$

The conclusion identifies all $4n+4$ asymptotic classes, up to signs, with the Gamma-framed classes of a full exceptional collection at a semisimple point of the big quantum product.

- In dimension four Hu's Theorem 1.6 supplies the value $1/2$. Corollary 2 therefore uses no new enumerative hypothesis.
- In even dimensions at least six, applying the theorem requires a proof of the signed correlator. The companion submission **hexagon:2612.02387** proposes such a proof. Its correctness remains a separate question.
- Sanda and Shamoto identify a subspace associated with a repeated eigenvalue at the small point. The present argument seeks the individual asymptotic classes inside that subspace after deformation and an exceptional collection realizing all of them.
- The paper makes no claim for arbitrary Fano manifolds. The literature review does not establish priority.

## Proof audit

Two rounds of automated review treated the exterior flags, the analytic calculation and the derived category separately. No unresolved contradiction was identified in the revised argument. The review is fallible. There has been no human verification or proof-assistant certification.

| Part | Checks and revisions |
|---|---|
| §§1–2 | Fixed the normalization of the primitive pairing, distinguished the two sign conventions, compared the Laplace directions with the projection order, and justified transport of the exterior flags. |
| §3 | Checked the zero factor, the rescaled algebra and the two separation orders $t^2$ and $t^{(2n+3)/2}$. Distinguished the motion of individual Laplace contours from simultaneous changes elsewhere in the order. |
| §§4–5 | Checked the mirror series, Mellin contour and double-pole term. Justified the calibration on the primitive subspace via the differential equation in $z$. Added uniform control of the exterior component as $z$ and $t$ approach zero together. |
| §§6–7 | Replaced the unsupported identity $Q\partial_t e=0$ with $Q\partial_t e=Q(\partial_tQ)(1-Q)1=O(1)$. Accounted for the contributions in all three rows. Checked the terminal bound, the two limiting equations and the logarithmic constant. |
| §8 | For odd $n$, the chosen square root gives $\arg a=-\pi/4$, $\log(a/2)=-\pi i/4$ and $\ell=-1/2$. Verified the norm calculation $-(2n-1)/4+(2n+3)/4=1$ and the integral lattice argument. Checked the plane ideal class for the fourfold. |
| §9 | Checked the primitive projections, the identification of the $D_m$ lattice, the Euler matrix in (18), the sign choices and the twist and inverse mutations producing an exceptional collection. |

The most useful further expert review would examine Lemmas 7–8 and Proposition 9 together, especially the uniform estimates needed to transfer the boundary condition between scales. The passage from coalescing eigenvalues to labeled columns in Lemma 11 is the other priority.

### Supplemental tests

- Exact rational arithmetic for $2\leq n\leq24$ checked parity, sector inequalities, matching constants, Euler pairings and integrality formulas in the truncated polynomial ring.
- The residual calculation was tested over every subset of $m=7,9,11,13,15$ indices at twist parameter $h=3$, totaling 43,648 choices. This checks the numerical operations. The lift to exceptional objects uses the categorical argument.
- A numerical check of the Mellin expansion used $z=0.02$, $\Re w=-1/4$ and $|\Im w|\leq60$ for $n=2,3,4$. Approximate discrepancies were $8.4\cdot10^{-9}$, $6.4\cdot10^{-13}$ and $4.2\cdot10^{-17}$, respectively. This check has no certified tail or rounding bounds.
- These finite tests cannot prove analytic uniformity, recover Stokes data in all dimensions or certify the companion invariant.

## Reference checks

Numbers follow the submitted bibliography. All 13 entries are cited. The check focused on the precise results used, version information and the differences between the geometric settings.

| No. | Source | Use and verification |
|---|---|---|
| 1 | [Beilinson, 1978](https://www.mathnet.ru/eng/faa2009) | Journal record and the standard exceptional collection on projective space, used on the projective line. |
| 2 | [Bergh, Lunts and Schnürer](https://arxiv.org/abs/1601.04465v2) | Root stacks and the derived decomposition, Theorems 4.7 and 4.9. |
| 3 | [Galkin, Golyshev and Iritani](https://arxiv.org/abs/1404.6407v4) | Conjecture 4.6.1, pairing and calibrated solutions, §2.5 on Laplace contours, Proposition 3.4.8, (3.6.7), mutations and Remark 4.6.3. |
| 4 | [Givental](https://arxiv.org/abs/alg-geom/9701016v2) | Theorem 0.1 and remarks on the toric complete intersection mirror series. The index here exceeds one. |
| 5 | [Gubarevich, revision of 29 November 2026](https://arxiv.org/abs/2512.18875v2) | Theorem 1.1 and Remark 1.2. The vanishing uses a different orthogonal basis. The paper acknowledges the announcement of work with Zvonkine. |
| 6 | [J. Hu, Ke, Li and Su](https://arxiv.org/abs/2606.07418) | Theorem 1.4 supplies context for the del Pezzo case, outside the present dimension range. |
| 7 | [X. Hu](https://arxiv.org/abs/2109.11469v2) | Conjecture 1.5 and Theorem 1.6, the marking in §7.1, equations (15) and (18)–(21), Corollary 5.4 and Theorem 6.1. Hu uses the dimension where the manuscript uses twice the parameter. |
| 8 | [X. Hu and Ke](https://arxiv.org/abs/2103.15143) | Proposition 3.6 for the continuation argument and Theorem 6.1 for a single smooth quadric. |
| 9 | [Kuznetsov](https://arxiv.org/abs/math/0510670) | Theorem 5.5 and Corollary 5.7 on the pencil and the residual category. |
| 10 | [X. Li](https://arxiv.org/abs/2610.13331) | Author, title, identifier and geometric scope checked against indexed arXiv metadata and abstract. Direct full-text access was unavailable. This is a contextual reference to a quadric projective bundle. No proof step relies on it. |
| 11 | [Long, companion submission](../hu-special-correlator/hu-special-correlator.pdf) | Compared Theorem 1 in the companion manuscript and its Hexagon identifier 2612.02387. |
| 12 | [NIST DLMF §5.11](https://dlmf.nist.gov/5.11), [§10.31](https://dlmf.nist.gov/10.31) and [§10.40](https://dlmf.nist.gov/10.40) | Gamma asymptotics, the expansion of $K_0$ at zero and the behavior of the modified Bessel functions at infinity. |
| 13 | [Sanda and Shamoto, 2020](https://numdam.org/articles/10.5802/aif.3321/) | Journal record, Theorems 1.2 and 7.9, Corollary 7.7 and Proposition 7.8, with their complete-intersection scope. |

## Build and deposit verification

The PDF has 15 US-letter pages, one-inch margins, 11-point Latin Modern type and embedded title and author metadata. The pdfLaTeX source is self-contained, including the bibliography. The submitted source archive contains only main.tex. Local and Hexagon preview builds finished without final-pass warnings, missing characters, overfull boxes or unresolved references. Visual review covered all 15 pages. Page-by-page extracted text and the targets of 107 links matched between the two builds, including 14 distinct external URLs.

| Item | SHA-256 |
|---|---|
| Local PDF | d858666f83d5170d80efd32b98dd75ea459f55889ef57d064745290d16a89281 |
| Source main.tex | 1783bad77f84fca9533e8be04e676a593b042606b5e8b560cd65597e215d6994 |
