# Gamma Conjecture II for complete symplectic flags

**Automated mathematical and bibliographic audit · 15 December 2026**

Hexagon received [2612.02702v1](https://hexagonmath.org/abs/2612.02702) at 03:52:04 UTC on 16 December 2026, corresponding to 15 December in New York. The receipt confirms deposit. It carries no judgment on mathematical correctness.

The paper gives a proposed proof for complete symplectic flags and the consecutive flags of dimensions one through k in every rank. Theorem 2 also gives equivariant classes on arbitrary symplectic partial flags. The last paragraph of Section 5 identifies the remaining categorical issue. There is no implication from equality of K-theory spans alone to descent of the corresponding derived subcategories.

The argument and audit were developed with ChatGPT. No independent human verification or formal proof is claimed. These checks assess the specific arguments and cited sources. They cannot guarantee correctness, completeness of the literature search or priority.

## Proof checks

1. **Normalization.** With inverse variable t, the two comparison rays have arguments θ and θ+π. Their sector in z is centered at −θ−π/2. The height in GGI is therefore Re(exp(iθ)u). The half-turn in t gives the first-argument dual in the Euler form. The text now checks both regularity conditions in GGI Proposition 2.3.1 using the divisor recursion. The modified Todd pushforward includes the factor (2πi) to the negative relative dimension.
2. **Equivariant parameters.** The ordinary argument is obtained by setting m to zero. For higher orders the coefficient grading acts on both sides of the calibration. Even complex codimension of Sp-invariants makes the coefficient involution trivial and excludes a first-order equivariant contribution at infinity. The proof supplies a compact set avoiding the cyclic determinant and applies Cauchy estimates to the finite coefficients. Independent review should check the uniformity of this use of reconstruction and the bounded transport for changes of homogeneous lifts.
3. **Growth spaces and crossings.** On a separated cut the integral equation has a uniform small tail operator. For the individual columns the Borel equation uses the differences u_j−u_i. The two opposite differences cannot lie on the same ray. Keeping the actual crossing direction at every coefficient order avoids inferring a mutation word from its numerical specialization.
4. **Horizontal scaling.** For fiber powers i and j and output power k′, subtracting the relative virtual dimension from the total degree of the three fiber conditions gives i+j−k′−(rp+c)·α. This agrees with the exponent from the transported product. The general source curve is smooth by convexity and the boundary dimension. A lift by the highest summand exists over the open set of constant splitting type. Generic smoothness applied to the map of Hom schemes forces all gaps from that summand to be at most one. The top lines form a projective space whose linear evaluation has coefficient one. The phase multiplier is exp(−ℓ_j c·β).
5. **Vertical solution.** The Mellin contour shift yields the scalar equation, and the residue at the small roots gives the initial Gamma factor. The Hessian in logarithmic variables is the identity plus the all-ones matrix, of determinant r. The Fourier diagonal of the first correction vanishes. The argument keeps the phase lift in the multiplier exp(ℓ_j c) and hence translates the base logarithm to L−ℓ_j c. The new fundamental divisor and the relative hyperplane differ by a base divisor, accounted for explicitly in Sections 3 and 3.3.
6. **Limit inside a group.** The ordinary compressed first variation has the simple base spectrum. The proof uses compact convergence to identify that variation, then a forward-invariant cone to obtain the required estimate on the entire infinite ray. This last step is essential because limits on compact sets alone give no decay at infinity. The uniform estimates on the scaled strip and the compressed operator at positive coefficient order merit particular independent scrutiny.
7. **Algebraicity and objects.** Selecting entries by successive mutations preserves the required prefix spans. Inverting this selection upstairs recovers an untwisted block whose pushforward gives algebraic classes on the base. The upper unitriangular Euler form recovers the coefficients over the representation ring. The upward induction for the consecutive flags uses Orlov and mutations of actual full collections. Arbitrary jumps use descent of classes only.
8. **Fixed reference.** The paper uses the negative Borel, reversed exceptional order, and right cosets for the fiber Weyl group. The argument for the projection triangle uses derived vanishing against each later relative Schubert module, which persists through summands. It does not assume generators of a thick subcategory span its Grothendieck group. The two-dimensional degree layer has norm equation p²+q²−pq[Λ^(2k)S]=1. The exterior character is nonconstant for 1≤k<n, forcing a signed coordinate vector. The partial-flag projection keeps the invariant columns and kills the complementary columns before taking determinants.
9. **Finite tests.** The pinned Python environment replayed both complete-deformation test groups. The type C calculations cover ranks two through four and every consecutive truncation, up to 384 labels, modulo 1,000,003. The type A₂ test is a separate regression check. Neither test proves the all-rank induction or estimates for the quantum connection.

## Reference checks

All 41 citation commands resolve to 19 bibliography entries. All 64 cross-reference commands resolve and all 25 labels are unique. I compared author lists, titles, identifiers and the passages used with the cited versions. For all 18 arXiv entries, both abstract and PDF returned HTTP 200 and the versioned PDF matched the SHA-256 of the inspected copy. The other entry uses the author's scan of the English journal article. The PDF link list matches the bibliography.

| Entry and source | Checked passage and role |
|---|---|
| [1. Chow](https://arxiv.org/abs/2501.13221v3) | Theorem 1.3 concerns Gamma I on flag varieties. |
| [2. Cotti](https://arxiv.org/abs/2510.05500v1) | Theorem 1.1 computes the vertical characteristic polynomial. |
| [3. Cotti and Varchenko](https://arxiv.org/abs/1909.06582v3) | Theorem 10.15 identifies equivariant projective-space Stokes bases. |
| [4. Cotti and Varchenko](https://arxiv.org/abs/2409.09657v1) | Theorem 9.19 relates Grassmannian solutions to equivariant collections. |
| [5. Edidin and Graham](https://arxiv.org/abs/math/9905081v2) | Theorem 3.1 supplies completed equivariant Riemann–Roch, proper covariance and the smooth formula. |
| [6. Fulton and Pandharipande](https://arxiv.org/abs/alg-geom/9608011v2) | Theorems 2 and 3 give the dimension and boundary assertions for convex targets. |
| [7. Galkin, Golyshev and Iritani](https://arxiv.org/abs/1404.6407v4) | Theorems 1.3.1–2, Proposition 2.3.1, §§2.4–2.6, Lemma 3.4.6, §§4.2–4.5, Conjecture 4.6.1, Remark 4.6.3 and §5 establish the comparison conventions, earlier cases and mutation rules. |
| [8. Givental](https://arxiv.org/abs/alg-geom/9603021v2) | Theorem 3.1 gives equivariant WDVV under the homogeneity hypothesis of §2. |
| [9. Hinault, Yu, Zhang and Zhang](https://arxiv.org/abs/2411.02266v2) | Theorems 1.8 and 1.10 specify uniqueness data for formal projective bundle decompositions. |
| [10. Hu, Ke, Li and Su](https://arxiv.org/abs/2606.07418v1) | Theorem 3.10 is the strategy via global Gamma-I under additional hypotheses. |
| [11. Iritani](https://arxiv.org/abs/math/0506236v4) | Proposition 5.8 gives the reconstruction estimate used by Li, Liu, Yu and Zhang. |
| [12. Iritani](https://arxiv.org/abs/0903.1463v3) | Definition 2.9 and Proposition 2.10 give the K-group framing. The manuscript specifies the argument order for the Euler pairing using [7]. |
| [13. Iritani and Koto](https://arxiv.org/abs/2307.03696v4) | Theorem 1.7 gives a formal decomposition after base change. The analytic growth comparison needs its own proof. |
| [14. Leung and Li](https://arxiv.org/abs/1007.1683v1) | Theorem 1.2 uses a filtration on small quantum cohomology. The text specifies the irreducible fiber context. |
| [15. Li, Liu, Yu and Zhang](https://arxiv.org/abs/2610.28418v1) | Theorem 1.2, Propositions 3.1–3.3 and formula (3.4) give ordinary convergence, generic semisimplicity, and reconstruction bounds. Extending the parameter estimate to a product of circles is an argument of the manuscript. |
| [16. X. Li](https://arxiv.org/abs/2610.13331v1) | Theorem 1.1 treats the specified projective bundle over a three-dimensional quadric. |
| [17. Orlov](https://www.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf) | Theorem 2.6 and Lemma 2.5 give the projective bundle decomposition, with simultaneous twisting for other windows. The translation is volume 41 (1993), 133–141. |
| [18. Samokhin and van der Kallen](https://arxiv.org/abs/2407.13653v5) | §2.5, Definitions 3.1–2, Lemma 3.3, Proposition 6.1, Theorem 7.6, Propositions 9.22–23, Remarks 9.24–25, triangle (25), Lemma 11.2 and Theorems 13.1, 14.5 and 14.7 support the reference construction. The filtered comparison and mutation word are new arguments here. |
| [19. Tarasov and Varchenko](https://arxiv.org/abs/1901.02990v1) | §4 and Theorem 7.1 give the equivariant projective-space solution and Stokes context. |

## Build and archive

The local client compiled just the single committed TeX file with pdfLaTeX. The bibliography is embedded. The final log had no undefined references, duplicate labels or overfull boxes. All 18 pages were rendered for inspection. Hexagon reported zero static warnings and a successful private compile. Cross-reference warnings from the first passes had cleared by the third server pass. The private server and local PDFs had identical extracted text and identical grayscale page renders at a 520-pixel long edge.

| Item | Value |
|---|---|
| Manuscript commit | 30e7a2742d401aa6d6d7901f6cff2c31c74397a5 |
| Source SHA-256 | ef8894bc29ad739a55230649c71e1488c8b98af3e6fb4199af2cec4fe4fb75e7 |
| ZIP SHA-256 | 52f86e9b0196fddd886a2a071a64b422be76ebb670b5af452b8ced5854a24685 |
| Approved bundle SHA-256 | 2a31181ee380f4050e773f0dff7f4b83040134c5aa768054545dd5bfe0b6d84f |
| Local PDF SHA-256 | 5d42b311980826d760f2d6817546807b049e80cc9c81efb9ee7baa17e33e35fd |
| Server preview SHA-256 | 8292195c86a177fadc7ce1395fb276a86b149d77b9814aff7a872ab247c9c5ed |
