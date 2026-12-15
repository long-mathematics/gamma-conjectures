# Audit of Gamma Conjecture II for flag fibrations

**15 December 2026 · Research review for Christopher D. Long**

## Verdict

I found no decisive counterexample to the 37-page draft and no fatal error in the arguments I checked. I would retain its principal claims as **proposed proofs**. The two most delicate steps remain the simultaneous integral normalization of the Stokes transitions and the passage from scaled flat sections on bounded sets to ordered asymptotic subspaces on an infinite ray. They support different conclusions. Neither is needed for the new Schubert pushforward formula.

The revision has 59 pages. It includes four new test programs and a proof of a more general virtual pushforward formula than the point count that first motivated the calculations. The original source and PDF have been preserved. The review and calculations were performed by AI. There has been no human referee report, formal proof check or determination of priority. This review covers the flag-fibration manuscript. It does not re-audit the earlier special-correlator or two-quadric papers.

**The general Gamma Conjecture II is still unresolved by these arguments.** A semiorthonormal basis of the integral numerical group does not provide a full exceptional collection with those ordered classes. The obstruction constructed in Section 14 shows why this matters even for equivariant classes.

## What survived and what changed

Numbers and pages below refer to the revised PDF. Old numbers refer to the saved 37-page manuscript.

| Original | Revision | Finding and principal dependency |
|---|---|---|
| 1–2 | 1–3, pp. 2–5 | Replaced the arithmetic argument after the mirror comparison. A finite binomial polynomial recovers rational unipotent holonomy from an integral power. Transitivity suffices for integral Stokes entries. Identification of the lattice still uses a marked line and generation. |
| 3–5 | 4–6, pp. 6–12 | Retained the first-block comparison and the resulting numerical statement for every complex rational homogeneous space. The proof uses the full ordered filtration, including the signs fixed up to shifts. |
| Added | 7–9, pp. 13–14 | The leading algebra allows mixed base and fiber insertions and nonzero vertical parameters. The coefficient formula concerns primary invariants at equality in the base dimension bound. |
| 6–12 | 10–16, pp. 15–29 | Retained the one-ray transfer and its proposed categorical applications to type A partial flags, complete classical flags and complete flags of type \(G_2\). Repeated fiber values require individual directions, including the two half-spinor directions. |
| Added | 17–19, pp. 30–33 | Proposed convergence under analytic multiplicative twists, for suitable convex zero schemes, and for ordinary Grassmann bundles over a convergent even base with a nef divisor basis. This is the most ambitious new analytic assertion. |
| 13–16 | 20–23, pp. 33–38 | Expanded the virtual comparison. Separated formal generic semisimplicity, analytic convergence and categorical transfer. Removed the independent total-space convergence hypothesis by invoking 17–19. |
| Added | 24–26, pp. 39–43 | Virtual pushforward for arbitrary fiber Schubert insertions at the relative dimension bound, a direct proof of its point specialization, and numerical examples. These results are independent of both Stokes analysis and twist convergence. |
| Added | 27–32, pp. 43–50 | Determinantal blowups, two types of relative quadrics, associated flag bundles and a numerical converse. Proposition 31 gives convergence and a small semisimplicity implication only. The extremal line in 32 concerns a local scaling regime. |
| 17–21 | 33–39, pp. 51–55 | Reduced the example from a 60-object first block to 12. Extended it to relative rank-four flags and reduced the hypotheses in the projective-line test. No asymptotic analysis enters this part. |

## First result to have checked independently

I recommend **Proposition 20 and Theorems 24–25** as a self-contained review project. They have a short chain of dependencies, a geometric explanation for vanishing, and a coefficient that can be compared with classical Schubert calculus. The proposed contribution is the equality of cycles over the base map space. The cyclic shift in the Grassmannian and fixed-source point calculations belong to an established literature.

Let \(X=\operatorname{Gr}_Y(k,V)\) parametrize subspaces of a rank \(r\) bundle over a smooth connected projective complex variety. Put \(H=c_1(\det S^\vee)\), \(c=c_1(V)\), \(a=H\cdot\gamma\), \(\beta=\pi_*\gamma\), \(F=\operatorname{Gr}(k,r)\), and \(f=k(r-k)\). Use genus zero and let \(p\) project and stabilize an \(n\)-pointed map. Keep the base degree fixed, taking the union of lift components with these data. For constant base degree take at least three marks.

Take Schur lifts \(\widetilde u_i\) restricting to \(u_i\) in the fiber. Write \(D=f+ra+kc\cdot\beta\). If the sum of complex codimensions is smaller than \(D\), the pushforward is zero. At equality the proposed identity in rational Chow groups is

\[
p_*\left(\prod_i{\rm ev}_i^*\widetilde u_i\ \cap\ [M_X(\beta,a)]^{\rm vir}\right)
=\left(\int_F \delta^{-c\cdot\beta}\star_F u_1\star_F\cdots\star_F u_n\right)
[M_Y(\beta)]^{\rm vir}.
\]

Here \(\delta=c_k(S^\vee|_F)\), the powers and products use the small quantum ring at one, and integration takes the ordinary top component. The dimension constraint singles out the lift degree before the parameter is set to one. There is no Fano, parity, convergence or semisimplicity condition on \(Y\). The identity can be tested against classes on the stabilized base space. Cotangent lines upstairs can differ by boundary divisors. The statement does not supply an unrestricted descendant formula or the higher-codimension pushforwards.

### Checks of the argument

1. **Virtual comparison.** Twist negatively to embed the bundle into a trivial bundle and embed the base into a Grassmannian times a projective space. The ambient two-step flag bundle is homogeneous. Compare its pushforward first with the given base and then with an embedded rational curve of matching bidegree. The auxiliary embedding preserves positivity even when the Grassmannian degree is zero. The comparison uses obstruction theories for the two closed embeddings. It requires the normal cone maps to agree after stabilization. The revised proof gives the square-zero normal-component calculation and keeps degree components separate. It does not presume injectivity of the map on curve groups.
2. **Fixed source.** For nonzero base degree, pass to a balanced bundle on the test curve. Add two markings before imposing a source constraint. Three prescribed images of a smooth marked rational source determine a unique isomorphism. A component unstable on forgetting the map can carry at most two distinct images in this situation. Split off the two spare marks together. Their two base point divisors force projection degree one on that side. The other side contributes the fiber product, with the node pushed forward from the specified fiber. Remove the two spare divisors on the resulting three-point side. For fewer than three original marks use extra base divisors and the divisor equation before fixing the source.
3. **Boundary check.** Write \(c\cdot\beta=rj+t\) with \(0\le t<r\), then normalize the balanced bundle to \(\mathcal O(1)^t\oplus\mathcal O^{r-t}\). Set \(s=\min(k,t)\). A degree excess \(d>0\) above the minimal section degree includes any vertical bubbles. The evaluation plane meets the distinguished \(t\)-plane in dimension at least \(s-d\). If virtual dimension is at most \(f\), the difference between virtual dimension and the incidence dimension bound is exactly \(d(|k-t|+d)>0\). If virtual dimension exceeds \(f\), the pushforward vanishes directly. At excess zero the sections are unobstructed and evaluate to the maximal-intersection rectangle with multiplicity one.
4. **Sign and normalization.** For \(t\ge k\) the rectangle is \(((r-t)^k)\). For \(t<k\) it is \(((r-k)^t)\). In the second case the reduction of the alternant and the permutation of columns give sign \((-1)^{(k-t)(k-1+t)}=1\). Thus both give \(\delta^{-t}\). Four Plücker divisors on \(\operatorname{Gr}(2,4)\) with \(a=c\cdot\beta=0\) give the coefficient two. The zero-or-one rule is special to point conditions.

### A direct point calculation

For \(l\ge1\) selected point insertions and units elsewhere set \(m=(r-k)(l-1)-c\cdot\beta\). Equality in relative dimension requires \(a=km/r\). For integral \(a\), the scalar is one if \(r\mid m\) and zero otherwise. The independent part of the second proof starts **after** the common virtual comparison. Modify the balanced bundle at the marked fibers. The sum of its \(k\) largest new degrees is \(-kj'-\min(k,t')\) for \(m=rj'+t'\), \(0\le t'<r\). For positive remainder this is strictly less than \(-a\), ruling out even bubbled maps. At remainder zero the unique top subbundle stays saturated by omitting each condition in turn. The deformation sheaf with conditions imposed is \(\mathcal O(-1)^f\).

For \(Y=\mathbb P^2\), \(V=\mathcal O(-1)\oplus\mathcal O^3\), \(k=2\), use \(n=l=3d-1\) general point conditions.

| Plane degree \(d\) | Marks | \(m\) | \(a\) | Total invariant |
|---:|---:|---:|---:|---|
| 2 | 5 | 10 | 5 | Zero although the plane invariant is one |
| 4 | 11 | 24 | 12 | Equals the plane quartic invariant |

Integrality of the relative degree by itself cannot detect the first vanishing. The rank tests on these two examples check the actual unbalanced pullbacks on a smooth source. They do not check the moduli-space comparison.


## Where the remaining risk lies

### Numerical Gamma II

A common diagonal conjugation for both Stokes transitions is essential. Two unrelated integral presentations do not imply the needed integral squares. Proposition 1 uses the integral nearby and vanishing cycle maps before applying the complex Stokes formula. The identity diagonal on the first transition synchronizes the two bases. This is the first comparison to have a specialist check, including the Fourier kernel convention and the scalar twist.

Proposition 2 isolates the arithmetic that follows. If a loop has spectral permutation of order \(m\), the normalized rescaled holonomy \(B\) has integral \(m\)-th power. For unipotent \(B\) the finite binomial expansion of \((B^m)^{1/m}\) makes \(B\) rational. The one-traversal lattice equality then makes the diagonal ratios rational within each orbit. A rational number whose square is integral is an integer. This argument proves orbitwise integrality without a Gamma-I marking. To recover the full Gamma lattice on a complete flag one still uses transitivity, the structure-sheaf line and generation by line bundles. To reach general \(G/P\) one also needs the first-block comparison.

### Categorical transfer

The categorical construction has a separate proof. Each fiber column must have the stated leading direction on a common lifted ray. Its base logarithm must match the section operator on that direction. A sum of vectors in an eigenspace with repeated eigenvalue does not distinguish the columns. The spinor signs and the lift of the logarithm matter here. The diagnostic series test finite parameter values only.

The main analytic point to review is Lemma 10 together with Section 4. Convergence on bounded scaled intervals does not by itself control growth at infinity. At each cut the proof needs a bound uniform in the scale after projection, with a fixed positive gap in the central group. It must eliminate the other directions with the prescribed earlier span. A mistake there would affect both the ordering and the first-block argument. The fixed-source pushforwards and categorical counterexamples would remain independent.

Theorem 32 only recovers an equivalence of **numerical** assertions under its spanning, analyticity and semisimplicity hypotheses. The positive-ray statement uses small positive horizontal scale. It does not continue the spectral gap to the point with all Novikov variables equal to one.

### The new analytic theorem

Theorem 17 assumes even cohomology, a nef divisor basis, and a convergent big product near large radius. It permits a virtual twisting bundle and a multiplicative germ \(\prod_\rho\phi(h\rho)\), \(\phi(0)=1\). The proposed proof uses three steps.

- Use quantum Riemann–Roch formally, undo the twisted metric identification, and reverse the loop sign for the positive-\(z\) convention. If \(B=M^{-1}AM\) with \(A\) the logarithmic derivative of the twisting operator, the proposed evolution is \(\partial_h C_i=[B_0,C_i]-\partial_i C_{B_{-1}1}\). The test suite checks the first derivative for the total Chern class in degree one.
- Use the divisor equation and nilpotence of the classical commutator. Every interval of \(2\dim W+1\) steps in a nonzero word must contain a factor of positive parameter order. Division by total degree supplies a factorial denominator for the calibration and its inverse.
- Bound only the two loop coefficients needed for the evolution. Their convolution absorbs the factorial growth of the Bernoulli terms. A first-order analytic majorant closes the estimate. The large \(h\) statement allows the Novikov and primary radii to shrink with the chosen bounded \(h\)-disc.

This does not claim convergence of the full positive loop series. Corollary 18 needs a regular convex zero locus and surjectivity on cohomology. In Corollary 19 these follow from the embedding of the Grassmann bundle into a product after twisting. The representation case of Theorem 30 has an additional issue. Its ambient total space need not be convex, so it is important to verify the embedding obstruction theories and the graph construction separately.

**If Theorem 17 needs revision**, keep the original Grassmann transfer with both germs convergent. The branch with small semisimplicity somewhere uses Cotti independently. Formal generic semisimplicity transfer in the Fano setting uses the nonvanishing of a product of translated trace discriminants, with the Novikov specialization justified coefficient by coefficient. Neither that implication nor the virtual Schubert theorem needs analytic twisting.

### Categorical descent

On the complete flag of \(\mathbb C^4\) the pair of nonzero Hom groups at cohomological degrees three and four has equal six-dimensional representations. Its equivariant Euler characteristic is zero. Two mutations preserve the ordered equivariant classes and change which objects descend. The construction extends over a smooth connected projective base carrying a full exceptional collection, with the relative conclusion in ordinary \(K_0\). The example concerns realizations of a fixed list of classes. It does not rule out a good realization of a Gamma basis.

Proposition 38 uses connectedness and the classes of the structure sheaf and relative anticanonical bundle on the fibers to force nonzero ranks somewhere in both blocks. For classes already pulled back, no separate rank assumption remains. With a relative line bundle of degree one it classifies the first block up to twist. Semiorthogonality gives the zeroth power automatically, leaving powers \(1,\ldots,\dim Y\). The second-block objects must be dualized for the pushforward argument. Proposition 39 gives a different finite criterion for any parabolic projection. To go beyond the present cases, one needs to realize the appropriate classes so those derived vanishings actually hold.

## Reproduction and limits of the checks

The four original programs were run from the extracted source. Their output matched the saved log byte for byte. All eight programs in the revision were then run together and matched the revised log. Python 3.12.16 and mpmath 1.3.0 were used, with assertions enabled.

| Test | Evidence | Limit |
|---|---|---|
| Weight and determinant calculations | Ranks 4–30 across the two constructions, including the rank-four central characters | Tests the weight inputs, not equivalence of derived categories |
| Fiber characters | 8,166 exact cyclotomic reductions in ranks 2–12 | No sectorial estimate |
| Projective and spinor columns | Five lifted rays per rank 2–5, quadrics of dimensions 3–8 | High-precision diagnostics without certified errors |
| Twist flow | 66,240 exact degree-one comparisons, 2,812 nonzero, on projective spaces through dimension 12 | First derivative only, with some common Schubert input |
| Point conditions | 184,110 balanced splitting cases and two modular rank tests | Splitting inequalities and fixed-source incidence |
| General Schubert conditions | 41,650 rectangles, 562,275 excess-degree bounds, 196,428 signed shifts and a coefficient-two example | Integer identities, independent of virtual pullback |

The revised PDF was compiled with shell escape disabled. Its internal references resolved, and page extents and the opening guide were checked. The source package includes the run commands and recorded output.

## Primary reference guide

The manuscript contains the full bibliography. These are the most useful sources for an independent check. They supply ingredients or related work and do not certify the proposed extensions.

- [Galkin–Golyshev–Iritani](https://arxiv.org/abs/1404.6407) for the asymptotic basis, pairing, mutations and conjecture.
- [Chow on the mirror](https://arxiv.org/abs/2311.15523), [Chow on Gamma I](https://arxiv.org/abs/2501.13221), [D’Agnolo–Hien–Morando–Sabbah](https://doi.org/10.5802/aif.3323) and [Li–Liu–Yu–Zhang](https://arxiv.org/abs/2610.28418) for the homogeneous inputs.
- [Iritani on shifts](https://arxiv.org/abs/1411.6840), [Hu–Ke](https://arxiv.org/abs/2103.15143) and [Cotti](https://arxiv.org/abs/2011.04498) for the fiber and convergence arguments.
- [Manolache](https://arxiv.org/abs/0805.2065), especially Theorem 4.1, Corollary 4.9, Proposition 5.4 and the proof of Proposition 5.22. Compare the closed embeddings and the choice of degree components, rather than citing the last proposition as a general bundle formula.
- [Behrend](https://arxiv.org/abs/alg-geom/9601011), [Belkale on cyclic transformations](https://doi.org/10.1112/S0010437X03000241), [Belkale on the quantum Horn problem](https://arxiv.org/abs/math/0303013) and [Buch–Pandharipande](https://arxiv.org/abs/2112.14824) for virtual splitting, Grassmannian shifts and the fixed-source comparison.
- [Coates–Givental](https://arxiv.org/abs/math/0110142), [Iritani on quantum Lefschetz](https://arxiv.org/abs/math/0506236) and [Ciocan-Fontanine–Koto](https://arxiv.org/abs/2602.09602) for twist conventions, prior convergence results and partial flag bundles.

## Version record

| File | SHA-256 |
|---|---|
| Original gamma-flags-source.zip | 923b0cb3620eaca0c0515959f5db2c727b34405418a3caafa9dbd76b9e19c60d |
| Original main.tex | 750c11d91d413aa813bd873d6b22917aac91785d96f119169d209e1bca84be39 |
| Revised main.tex | 5b3d50d37557bbac18ddd95a6150919f06df7730f0b56145f6804d873fbf78d0 |
| Revised checks.txt | 99dd02c979c269f353b46240d8410621d91167110802dbcbae9dc6f4d98dbd61 |

