# Hu’s special correlator for even-dimensional intersections of two quadrics

**Christopher D. Long · 15 December 2026 · Hexagon 2612.02387**

This is the automated audit of the submitted version. The submission records primarily AI-generated text and no human verification. The submission identifier records a deposit. It does not establish moderation, publication or independent review.

## Audit conclusion

The automated audit found no remaining substantive error in the revised argument. The manuscript gives a proposed proof of Hu’s Conjecture 1.5 in the real plane marking. For $n\ge3$ it deduces $2C_n=2(-1)^{n-1}(-1)^n C_{n-1}$. The fourfold input $C_2=1/2$ is Hu’s theorem. The surface computation sums the sixteen line classes separately. In dimensions 4, 6 and 8 the values are $1/2,-1/2,1/2$. These checks and the algebraic calculations below do not constitute human review, formal verification or independent confirmation of the higher-dimensional virtual-class arguments.

The paper addresses the special correlator. The proposed application to Gamma Conjecture II for intersections of two quadrics requires its own audit. No general Gamma Conjecture II result follows from the correlator alone.

## Main checks and revisions

| Point | Finding in the submitted text |
|---|---|
| Coordinate orientation, Lemmas 2 and 3 | The plane identities generate the even-sum lattice. Unimodularity and the degree-one plane give determinant four. A degree-one gluing class determines the parity of the specialized coordinate frame. Both choices of ruling affect the last two signs together. This fixes the factor $+2$ in (6). |
| First degeneration, Proposition 4 | Counting all connected pieces on the quadric side in (7) forces exactly one simple contact of degree one. The ordinary labels are ordered. The degree-one incidence spaces have the dimensions of the pushed virtual cycles. Beauville gives $A_n=-\int R_1^2=2(-1)^{n-1}$. |
| Normal-cone comparisons, Lemma 5 | The excess for the cap equals $(k-c)(2n-3)+b+(2n-2)(a-\ell)$. Only an empty cap for $c=0$ or one simple fiber for $c=1$ survives. The second degeneration preserves the three divisor degrees in (10). |
| Concentration, Lemma 6 | The earlier argument by cutting a graph at an extremal flag has been replaced. Fan–Lee’s Theorem 3.5 separates the principal parts at zero and away from zero. Reversing one present sign and the omitted output sign annihilates every nonconstant input monomial on the two outer sections. This avoids assuming a transverse ordinary fiber product at a node. |
| Degree, Proposition 7 | Extra markings preserve the primary vanishing for $b<d$ by flat pullback of the virtual class. The remaining vertical class has degrees $(0,1,0)$ and is indecomposable. |
| Exceptional fiber, equations (16)–(18) | The one-marked fiber space is the exceptional divisor. The normal and cotangent classes give $(t+H)/(-z-t+H)$. The first correction after evaluating at $z=\psi$ is $(\psi-2H)/t$. The vertex’s opposite weights cancel its linear correction, and $s-2-2d=1$. |

For a human referee the most useful independent checks are the integral lift across the double locus in Lemma 3, the application of Fan–Lee with the inverse Euler pairing in (15), and the two equivariant signs in (16). In particular, testing only the value in dimension four does not check the induction.

## Literature and citation checks

The links below identify the exact versions used for numbering. All nine arXiv records were opened and compared to the bibliography. The locations cited for the substantive inputs were checked against the papers.

| Source | Role |
|---|---|
| [Argüz, Bousseau, Pandharipande and Zvonkine](https://arxiv.org/abs/2109.13323v3) | Section 2.1, Definition 2.2 and (2.5) for numerical degrees. Theorem 5.3 and its small-monodromy proof for general reconstruction. |
| [Beauville](https://arxiv.org/abs/alg-geom/9501008) | Equations (2.2) and (4.1) for the primitive line product and the factor two. |
| [Behrend](https://arxiv.org/abs/alg-geom/9601011) | Proof of Axiom IV for forgetting markings and virtual pullback. |
| [Fan and Lee](https://arxiv.org/abs/1607.00740v3) | Section 1.2, Proposition 2.10, Definition 2.12, Convention 3.1, Remarks 3.3–3.4, Theorem 3.5 and Section 3.2 for the polarization, pairing, twisted vertex and nonzero-pole recursion. |
| [Graber and Pandharipande](https://arxiv.org/abs/alg-geom/9708001v2) | Virtual localization. |
| [Gubarevich](https://arxiv.org/abs/2512.18875v2) | Revision of 29 November 2026. Theorem 1.1, Remark 1.2 and (1.3) explain the vanishing in a different basis. Sections 2, 5 and 6 treat the degeneration, specialized classes and contact bounds. |
| [Hu](https://arxiv.org/abs/2109.11469v2) | Conjecture 1.5, Theorems 1.6 and 4.6, (15), Notation 7.3 and Lemmas 7.4–7.6 for the question, base value, reconstruction and real plane marking. |
| [Li](https://arxiv.org/abs/math/0110113) | Section 3.2, Theorem 3.15, Corollary 3.16 and page 35, footnote 15, for degeneration and empty sides. |
| [Maulik and Pandharipande](https://arxiv.org/abs/math/0412503v2) | Section 0.5.4 for the first degeneration and Section 3.1, proof of Lemma 1, for the horizontal blowup. |

Gubarevich’s v2 announces work with Dimitri Zvonkine on this same question and lists it as in preparation under [GZ]. I did not locate a public text of that joint work in the literature search. The submission attributes the announcement to v2, uses no theorem from the announced work and makes no priority claim. Compare the two arguments when a public text is available.

## Production checks

- The local pdfLaTeX run produced ten US Letter pages in Hexagon style, with one-inch margins and matching title and author metadata. The final run had no undefined references, missing characters or box warnings. The pages were inspected visually.
- The first cloud pass generated the usual unresolved citations. The second cloud pass completed with zero warnings. The text extracted from each of the ten downloaded preview pages matched the corresponding local page exactly. All 83 links resolved to valid page destinations or the verified arXiv records. These included 30 citation links, 36 equation links and 9 external links.
- Exact finite tests checked the dimension and sign identities through $n=100$, the contact inequalities for quadric degree and cap base degree through 10, and parity under simultaneous reversal of the final pair of signs in odd ranks 5 through 17. These tests concern the bookkeeping.
- The submitted source ZIP contains only main.tex and can be compiled by running pdfLaTeX twice. The local PDF is the author build. Hexagon compiles its own PDF.

### SHA-256 records

The digests below identify the submitted TeX and the locally compiled PDF.

| Object | Digest |
|---|---|
| main.tex | b54ed7312298fea6429af814f4c84802c89d4d7bd50850ab3838ab8e43122578 |
| Local PDF | 40a39ccfa5b60b24c2999d478f919a8a46eceea88fd0eff50dbf930e600403c5 |
