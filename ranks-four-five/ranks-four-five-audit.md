# Gamma Conjecture II for symplectic flags of ranks four and five

**Automated audit · 15 December 2026 · Christopher D. Long, submitting contributor**

The proposed theorem covers all 46 nonempty symplectic partial flag types in ambient dimensions 8 and 10 and the point. Its scope includes the seven nonprojective maximal quotients. The general all-rank Grassmannian problem remains open in this work. The proof does not identify the individual central columns at a prescribed smoothing.

The manuscript, proof development, programs and audit used ChatGPT. No human verification, formal proof, peer review or assurance of priority is claimed. Computational tests do not verify the analytic comparison theorem. The earlier complete-flag manuscript has a Hexagon receipt. The ordinary argument needed here is included because the receipt alone does not provide a publicly readable proof.

## Mathematical checks

1. **Order and normalization.** For inverse ray θ the GGI phase is −θ−π/2. The ordered heights then equal Re(exp(iθ)u). The half-turn is in the first argument. It gives the Euler matrix with objects ordered by decreasing height. The reference construction reverses the increasing Bruhat refinement. The verifier independently encloses the half-turn identity in every case.
2. **Projective descent.** The scaled-product exponent is bounded below by the number of extra vertical markings after forgetting them on the projected moduli space. The leading product is horizontal on each fiber character with the divisor logarithm translated by the lifted phase times the first Chern class. The line window contains zero. After undoing selection, the untwisted copy pushes down to the base. This gives integral classes only. The proof obtains exceptional objects by separate exact mutations inside each maximal quotient.
3. **Two-plane transfer.** The highest summand argument uses the homogeneous projectivization of the same bundle, including the dual case. The table of maximal subbundles accounts for constant planes, planes containing a distinguished line, and planes inside the high space. A degree loss raises dimension by the rank. The potentially contributing case with exactly two high summands has excess over the evaluation image because a degree-one plane meets the fixed high plane. The divisor alone can have repeated sums. The second Chern insertion separates those pairs by their products.
4. **Analytic limits.** The vertical sector proof uses a Mellin integral and an integrable remainder after removing the Fourier off-diagonal first correction. The Satake determinant uses the sign change of the vertical Novikov parameter and the sine quotient. The phase lift, including its base multiplier, stays inside the grading. The group prefix is identified using log-free extraction. Compact convergence alone is insufficient for the next step. The proof uses the projected first variation on the entire repeated group and a forward-invariant cone on a uniform tail. These analytic estimates and the use of general stable maps in the scaled product deserve independent review.
5. **Exterior continuation.** Only simple, nonzero eigenvalues are used as starting poles. The complementary resolvent stays bounded nearby, even at a multiple zero. Metric skewness fixes the line component in the recursion. Polynomial growth at infinity controls the Laplace tail. The proof obtains an exact integer by continuity and the integral lattice before any numerical rounding.
6. **Transport.** The endpoint 256 exp(iφ) is reached through u + 80 exp(iφ). All eigenvalues lie inside modulus 25. The Taylor step ratios are below 0.37 and the grading matrix norm is below 40. The post-truncation factor is at most 0.37(1+40/391). At infinity the corresponding bound starts at 48(141+48.5)/(255·75). Both are below one half. The odd-dimensional half-integer correction appears in both the initial rows and the recursion.
7. **Central lattices.** The projection is the identity minus the two mutually annihilating Euler projections. A candidate completion is tested for unimodularity and upper unitriangularity. The positive symmetric part gives finite coordinate bounds for all norm-one vectors. The closure under right mutations, with signs normalized after each step, equals the complete ordered enumeration. The final integer comparison replays the row word followed by the inverse column word on the identity.
8. **Independent cross-checks.** A separate C++ summation evaluated the Weyl dimension polynomial on every pair of individual weights with signed overflow checking. All 17,280 resulting matrix entries agree after the reference basis change. This checks the Levi compression while sharing the input characters. A separate enumeration covered 15 and 31 nonempty dimension sets. In each case the product of cohomology dimensions from the tower equals the Weyl coset count.

## Numerical evidence

| (n,k) | Exterior columns | Zero multiplicity | Central lists modulo signs | Right | Left |
|---|---:|---:|---:|---:|---:|
| (4,2) | 21 | 3 | 16 | 72 | 0 |
| (4,3) | 30 | 2 | 2 | 371 | 1 |
| (4,4) | 15 | 1 | 1 | 91 | 0 |
| (5,2) | 36 | 4 | 125 | 200 | 5 |
| (5,3) | 80 | 0 | 1 | 735 | 32 |
| (5,4) | 77 | 3 | 16 | 189 | 115 |
| (5,5) | 30 | 2 | 2 | 117 | 0 |

The signed words have 1,928 steps in total before any change inside a central group. The new deterministic completion can change the word. In particular the four-plane case in dimension ten takes 304 steps. The test compares each final column up to sign.

## Reference audit

All 41 citation commands resolve to 22 bibliography entries. All 35 internal references resolve and the 19 labels are unique. For each of the 18 versioned arXiv entries, the abstract page and PDF were retrieved and the downloaded PDF hash matched the copy checked here. The version identifiers on the PDFs were checked. The other four entries were checked against two journal scans, the software release and the prior Hexagon deposit.

| Source | Checked passage and use |
|---|---|
| [1. Buch and Mihalcea](https://arxiv.org/abs/1303.6013v1) | Theorem 8.1 supplies both length tests and the coroot coefficient for the divisor. |
| [2. Chow](https://arxiv.org/abs/2501.13221v3) | Theorem 1.3 gives Gamma I for flag varieties. |
| [3. Cotti and Varchenko](https://arxiv.org/abs/2409.09657v1) | Equation (7.19), Proposition 7.14 and Theorem 7.16 give the determinant, signed pairing and equivariant divisor action. |
| [4. Cruz Morales, Mellit, Perrin and Smirnov](https://arxiv.org/abs/1705.01819v1) | Proposition 4.3 gives the nonreduced factor. Theorems 6.4 and 7.3 concern regularity and the local unfolding, the latter under convergence. |
| [5. Fulton and Pandharipande](https://arxiv.org/abs/alg-geom/9608011v2) | Theorems 2 and 3 give dimensions and boundary control for convex targets. |
| [6. Galkin, Golyshev and Iritani](https://arxiv.org/abs/1404.6407v4) | Conjecture 4.6.1, Propositions 2.3.1 and 2.5.1, Lemmas 2.4.4, 2.5.4 and 3.4.6, (2.5.6), Sections 2.6 and 4.3–4.5, Remark 4.6.3, Sections 5–6 and Remark 6.2.6. Checked calibration, equal-value compression, Laplace contour, Euler form, wall crossings and power sums. |
| [7. Guseva and Novikov](https://arxiv.org/abs/2505.13005v1) | Theorem 1.2 establishes fullness and vector-bundle realization for the Kuznetsov–Polishchuk collection in type C. The citation uses the title of the arXiv version. |
| [8. Hu, Ke, Li and Su](https://arxiv.org/abs/2606.07418v1) | Theorems 1.1 and 1.4 concern global Gamma-I and del Pezzo surfaces. |
| [9. Iritani](https://arxiv.org/abs/0903.1463v3) | Definition 2.9 and Proposition 2.10 specify the framing and pairing conventions. |
| [10. Iritani and Koto](https://arxiv.org/abs/2307.03696v4) | Theorem 1.7 gives a formal projective bundle decomposition. The manuscript proves its analytic estimates separately. |
| [11. Johansson](https://arxiv.org/abs/1611.02831v1) | Arb midpoint-radius arithmetic used for rigorous enclosures. |
| [12. Kapranov](https://www.math.ucdavis.edu/~egorskiy/InformalAG/f20/Kapranov.pdf) | Original Inventiones paper, volume 92, pp. 479–508, Theorem 3.4, compared with entry 14. |
| [13. Kuznetsov and Polishchuk](https://arxiv.org/abs/1110.5607v2) | Theorem 1.2 gives an exceptional collection of expected length for maximal parabolics of types B, C and D. |
| [14. Kuznetsov and Smirnov](https://arxiv.org/abs/1802.08097v3) | Theorem 3.1 states the dual tautological Schur functor convention and allowed inclusion orders. |
| [15. Leung and Li](https://arxiv.org/abs/1007.1683v1) | Theorem 1.2 concerns a filtration of small quantum cohomology for the full flag. |
| [16. Li, Liu, Yu and Zhang](https://arxiv.org/abs/2610.28418v1) | Theorem 1.2 establishes large-radius convergence and generic semisimplicity for general flag varieties. |
| [17. X. Li](https://arxiv.org/abs/2610.13331v1) | Theorem 1.1 gives specified-phase Gamma II data for a particular quadric projective bundle. |
| 18. Long | Title, version 2612.02702v1, Sections 2–4 and the projective sector argument checked against the exact submitted source and Hexagon receipt. Cited as a submitted manuscript. |
| [19. Orlov](https://www.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf) | Theorem 2.6 gives the projective bundle semiorthogonal decomposition, up to a common twist. |
| [20. python-flint](https://pypi.org/project/python-flint/0.8.0/) | Version 0.8.0 and release metadata checked. |
| [21. Samokhin and van der Kallen](https://arxiv.org/abs/2407.13653v5) | Section 2.5, Definitions 3.1–3.2, Lemma 3.3, Proposition 6.1, Theorem 7.6, triangle (25), Theorems 13.1, 14.5 and 14.7. Checked negative Borel, projection cone, order, fullness and pullback. |
| [22. Tarasov and Varchenko](https://arxiv.org/abs/1901.02990v1) | Section 4 gives the equivariant projective-space solutions and Gamma normalization for comparison. |


## Archive verification

All seven direct phase computations finished successfully using Python 3.12.16, python-flint 0.8.0, NumPy 2.3.5 and SymPy 1.14.0. The two 80-dimensional cases used a local wrapper around the same computational functions to log the individual transports. The final verified outputs agree with the archive on all 289 exterior columns, 16,664 integer coordinates, every central completion and every signed word. The earlier three-plane draft replay was interrupted, as was a preliminary lower-precision trial. The complete runs with the submitted precision schedule passed. A second, integer-only replay from a clean extraction reproduced the certificate JSON exactly as data.

The local client compiled the three-file archive at commit d86427903bd753e7f81f24cd87d35cc43e47352c. The ZIP SHA-256 is a586d0a31ae0a3c165d736070ffbb3c366fcbf8ba59e86feba1e3ef68e06011d. Its 17 pages were checked visually and the client render matched the local build on every page at 100 dpi. The final LaTeX pass had no unresolved or duplicate references. Only the TeX source, Python verifier and integer certificates are in the archive.

## Hexagon private preview

The approved bundle SHA-256 is e1431b5683e6fd533d8b4547379923898dfc6e97778d63c9da8dac68e1dfec12. The server reported a matching ZIP and three matching source hashes. The static preview check returned no warnings. The contributor name agreed. The draft response normalized the contributor ORCID field to null, as documented by the local client. The approved metadata includes ORCID 0009-0002-7614-381X. The server preview succeeded, with no final-pass reference warnings. Extracted text matched the local PDF and every rendered page matched at 100 dpi.

## Submission record

[Hexagon 2612.02741v1](https://hexagonmath.org/abs/2612.02741) was submitted on 15 December 2026 in New York. The status on the initial check after processing was under review.

| Item | SHA-256 |
|---|---|
| anc/certificates.json | 59d0db0da589a0e9edf315d26fa07972ad292eb1dc2806df7d43315cf714c570 |
| anc/flags45.py | 8f996a8f878423142c7efa2f33381f6651ade60ed927c213ed00ef456aa520a9 |
| ranks-four-five/main.tex | f7e612f9f8e0bdf369577aa5bad3829d1f593bb6d53c26e9b5cddfd7cd4889be |
| Local PDF | 075eedab1bc2e556f9de8444b47edbd568e62d57276ca9e6e24547a552e30626 |
| Server preview | d22dfa61e0ae4f007c0d852dc7d879b4b9e8c0356768e6c90e641c42ab90e01b |
| Hexagon source tree | e3c9de6e6cfd9c4ac03e1c55e8f331306df97b63270d7501cb3391630a598508 |
