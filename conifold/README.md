# Quantum periods and the conifold eigenvalue

30 December 2026. Proposed arguments for independent review, developed with AI assistance. These notes make no claim of independent verification or priority.

Let $X$ be a smooth complex Fano manifold of positive dimension, $G(t)$ its quantum period, and $\widehat G(x)=\sum_d a_d x^d$ its regularization, so $G(t)=\sum_d a_dt^d/d!$. We address [Galkin–Hu–Iritani–Ke–Li–Su, Conjecture 1.4](https://arxiv.org/pdf/2405.16979v4#page=5), which asks whether $T_{A,\mathrm{con}}$, the inverse convergence radius of $\widehat G$, is an eigenvalue of $c_1(X)\star_0$.

**Proposed answer.** Yes. The central geometric step expresses the one-point descendant through a general point as a sum of degrees of weighted projective cycles. This step gives both the sign and a sufficient lower bound. It does not require the largest modulus or largest real part of the spectrum to be the conifold value.

## Proof dependencies

| Goal | Route |
| --- | --- |
| Conifold eigenvalue | Read [the period note through equation (1)](period.md#the-evaluation-fiber), then [the lower bound and scalar row equation](radius.md). This is the shortest route. |
| Nonnegative **integral** regularized coefficients for every curve class | Continue from (1) to [the fixed loci of finite rotations](period.md#denominators-from-finite-rotations). The factorial cancels the poles of a weighted Hilbert series. |
| Positive real growth and concentration | Use integrality, the differential equation and the [regular singular theorem for a scalar $G$-function](growth.md). The operator may have a more complicated spectrum on the full cohomology. |
| Limit on individual supported degrees | [Attach a free curve](gluing.md) and estimate the resulting incidence locus by weighted degree. Apply this to the [leading Fourier sum](growth.md#growth-on-individual-supported-degrees). |
| Arbitrary positive weights | [Two proofs of the root limit](weights.md) use a rational column span and analytic specialization respectively. The latter also gives concentration at transcendental weights. |
| A rank test in Kähler moduli | The [simple rightmost eigenvalue is the conifold value](rank.md) exactly when the principal class has nonzero rank, for positive weights. Complex weights give a one-sided modulus obstruction. |
| Simple scalar conifold value | [Laplace residues](residue.md) give sharp scalar asymptotics and a two-path test for the strong modified conjecture even past faster eigenvalues. See [the numerical control](residue-test.md). |
| Curve classes at a simple conifold value | The [fluctuation formula](fluctuations.md) gives Gaussian fluctuations and the constant term in both the mean and the covariance. Any degeneracy forces poles in a rational idempotent norm. |
| Ends of a constant segment with a double root | For even cohomology, [Getzler’s relation and positivity](double.md) exclude a local algebra. In the [split case](switch.md) a switch must be transverse and produces a two-atom distribution. |
| Scope of the index | The [marked sphere argument](index.md) gives equality of the support gcd and the Fano index using a refinement of Hu–Wu. The spectral and averaged conclusions do not require this step. |

The first row and the second row share the weighted cycle formula. The elementary degree estimate in the first row avoids both integrality and the attachment construction. The results concern the scalar period. Identifying the flat section corresponding to the Gamma class in the [modified Gamma conjectures](https://arxiv.org/pdf/2405.16979v4#page=22) requires more information.

## Checks and failure modes

* **Virtual boundary.** A boundary with excess dimension cannot just be discarded. The proposed argument pushes it forward. In the case of degree-one tails, the naive dimension count can be an equality. The image of each attachment is constrained to the exceptional locus swept out by such curves. On a contracted marked component every tail must have degree at least two.
* **Stack factors.** The centered polynomial tuple records automorphisms on the smooth-source locus. Stack degrees, including the generic stabilizer, enter formula (1). Replacing these degrees by coarse intersection numbers would require a correction.
* **Zero terms.** The primitive numerator from the [counterexample to discrete Gamma I′](../discrete/bundles.md) is a different component of the vector series. Nonnegativity here concerns only the point functional. In particular scalar degree one still vanishes.
* **Analytic cancellation.** The scalar period can miss the largest eigenvalue entirely. A singularity of a matrix equation need not be a singularity of a chosen scalar solution. The proof uses the positive real singularity of the scalar to deduce a matrix singularity, in that direction.
* **Growth.** A nonzero trigonometric leading sum need not be uniformly bounded away from zero. The proof for individual degrees uses a bounded block of indices and the gluing inequality. The averaged growth argument avoids this extra step.

Run `python3 check.py` with assertions enabled and compare with [check.log](check.log). The [examples](examples.md) describe the fixtures. They test normalizations and numerical implications without deciding the geometric proof.
