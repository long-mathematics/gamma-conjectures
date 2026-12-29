# Strong modified Gamma I for sections of flag varieties and products

29 December 2026. Proposed proof developed with AI assistance. Independent review remains open.

## Full result for flag factors

[The real matrix transform](perron.md) gives a proposed proof of a positive simple strictly rightmost eigenvalue, Gamma I in the rightmost sense, and the strong modified conjecture for **all** smooth regular positive-dimensional nef complete intersections in products of flags with ample residual class. This includes every parabolic type and both spin degrees. If every residual coefficient is at least two it also gives Property $\mathcal O$.

The proof uses [the saddle of the inverse fundamental matrix](matrix.md) and [a one-equation monodromy argument](descent.md). It does not need simultaneous grading of the monomials in the Lie-theoretic mirror. The [phase calculation](phase.md) bounds the shifted spectrum at complex weights.

For [one flag of Picard rank one](rank-one.md), the original Property $\mathcal O$ and Gamma I also follow when the residual coefficient equals one. The argument combines a [joint divisor test](symbols.md) with positivity on the variety of lines. The [38 examples](diagonal.log) check the residue block used here, including some in which other blocks would fail a stronger test.

The [coupled proof](coupled.md) treats products of arbitrary Picard-rank-one flags at all ones, including equations involving several factors. It uses [one more quantum power](factors.md) in each factor and the angular inequalities for [products of projective spaces](../products/peripheral.md). The [direct comparison](coupled.log) covers 698 examples independently of those inequalities.

For flags with several omitted nodes, the [two bounds on the spectral loss](multinode.md) give the original conjectures whenever each column contributing to the scalar shift contains a degree at least three or two degrees at least two. This estimate holds at arbitrary positive ambient weights. The [fiber calculation](fibers.md) also permits one quadratic and arbitrary linear slots on every nonprojective forgetting fiber. All linear slots are allowed outside projective spaces, quadrics and $\operatorname{Gr}(2,5)$ or its dual. At all ones the [shared row calculation](mixed.md) also allows linear equations on these last two Grassmannians. The [57 finite fiber checks](fiber_bounds.log) accompany the uniform bounds. With a linear shift the extension to all positive weights [fails near projective contractions](linear-boundary.md), including a Hirzebruch surface at weights $(1,1/1000)$.

## The positive chart argument

The following approach also allows arbitrary smooth projective toric factors under the stated positivity conditions. Its degree restrictions on flag types apply to this method.

Let $X$ be a product of smooth projective toric varieties and complex flag varieties $G^\vee/P^\vee$ of simple groups, allowing just one factor. Let $\iota:Y\to X$ be the smooth connected zero locus of a regular section of a sum of $l$ nef line bundles. Write
$$
 N=\dim X,\quad n=N-l>0,\quad \xi_j=c_1(L_j),\quad
 \rho=c_1(X),\quad H=\rho-\sum_j \xi_j .
$$
Require $H$ ample on $X$. Then both $X$ and $Y$ are Fano.

The following list specifies the degrees allowed on each factor. A line bundle can involve several factors at once.

* On toric factors, type A, B and C flags of **any** parabolic type, type D flags with at most one spin node omitted, complete flags in **any** type, and Picard number one flags in **any** type, there is no further condition.
* The [chain criterion](chains.md) gives the same freedom whenever deleting one omitted node leaves only type A chains attached at their ends among the components still containing omitted nodes. In particular it includes type D and E flags omitting the trivalent node, and type F flags omitting either endpoint of the double edge.
* On each remaining flag factor write $r_i,d_{ij}$ for the coefficients of $\rho,\xi_j$ in the fundamental divisor basis indexed by the omitted nodes. Require $d_{ij}/r_i=d_{kj}/r_k$ for every $j$ whenever $i,k$ both touch the same connected component of the Levi diagram. This includes bundles proportional on that factor to its anticanonical divisor. When no Levi component touches two omitted nodes the condition is empty. One may replace this condition by [a more general linear feasibility test](chains.md#a-linear-degree-test-for-every-root-system).

**Claim.** Take any real ambient parameter $\tau\in H^2(X,\mathbb R)$ and its pullback $\tau_Y$. Let $T_Y(\tau_Y)$ be the inverse radius of the regularized scalar quantum period with weights $e^{\tau_Y\cdot\beta}$. It is strictly positive, and for some $\epsilon>0$ and finite $M$,
$$
 \|e^{T_Y(\tau_Y)/z} S_Y(\tau_Y,z)z^{-\mu_Y} z^{c_1(Y)}\widehat\Gamma_Y\|
       = O(|z|^{-M}),\qquad |\arg z|<\pi/2+\epsilon,\quad z\to0. \tag{1}
$$
We use the real lift of the divisor parameter and the branch from positive $z$. This gives both parts of [GHIKLS, Conjecture 5.14](https://arxiv.org/pdf/2405.16979v4#page=22) at zero, hence also [their Conjecture 5.21](https://arxiv.org/pdf/2405.16979v4#page=25). Whenever $T_Y$ is a simple strictly rightmost eigenvalue, the principal class is $[\widehat\Gamma_Y]$. No ordering or multiplicity of the other eigenvalues of $Y$ is assumed.

For example one may take the flags of a line in a three-plane in $\mathbb C^6$ and cut with line bundles of bidegrees $(2,1)$ and $(0,3)$. Here $(r_1,r_2)=(3,5)$, the residual bidegree is $(1,1)$, and the degree ratios on this partial flag need not agree. For a general section smoothness follows from generation and connectedness from successive general hyperplane sections, first for the very ample summand and then for the projection to the Grassmannian, whose image has dimension greater than one.

## Construction and proof map

Use the normalization
$$
 s_X=S_X(\tau,z)z^{-\mu_X}z^{\rho}\widehat\Gamma_X,\qquad
 Z_{X,\phi}=z^{N/2}(\phi,s_X)_X,\qquad
 P_X(t;\tau)=\operatorname{rk} J_X(\tau+\rho\log t,1).
$$
Here $J=S^{-1}1$, the rank takes the cohomological degree zero part, and $\mu_X$ acts by $k-N/2$ in degree $2k$. Write $P_X=\sum_\beta g_\beta e^{\tau\cdot\beta}t^{\rho\cdot\beta}$. Set $d_j(\beta)=\xi_j\cdot\beta$ and
$$
 c=\sum_{H\cdot\beta=1}g_\beta e^{\tau\cdot\beta}\prod_j d_j(\beta)!.
$$
The two sides of the proof use different integral transforms. One computes the rate from the series. The other bounds every component of the Gamma section on the required complex sector.

1. [Quantum Lefschetz with one varying primary insertion](lefschetz.md) gives the scalar identity
$$
 e^{ct}P_Y(t;\tau_Y)=t^l\int_{h>0}
        e^{-t\sum h_j}P_X(t;\tau+\textstyle\sum \xi_j\log h_j)\,dh, \tag{2}
$$
and a vector identity, with $\mathcal H$ a bent Hankel contour,
$$
 e^{-c/z}Z_{Y,V_\phi(-z)}
 =\frac{1}{(2\pi i z)^l}
  \int_{\mathcal H^l}e^{\sum h_j/z}
        Z_{X,\phi}(\tau+\textstyle\sum \xi_j\log h_j,z)\,dh . \tag{3}
$$
The vectors $V_\phi$ for a suitable choice of $\phi$ form a polynomial basis of ambient classes with polynomial inverse. These pairings detect the entire Gamma section even when the cohomology of $X$ is not generated by divisors.

2. [The ambient calculation](flags.md), including [type A paths](type-a.md) and [the signed flag extension](classical.md), supplies a common phase
$$
 W(y,h)=\sum_\nu \alpha_\nu e^{b_\nu\cdot y}h^{a_\nu},\qquad
 \alpha_\nu>0,\quad a_{\nu j}\ge0,\quad
 \max_\nu \sum_j a_{\nu j}<1. \tag{4}
$$
Every column has a positive entry and $0$ is interior to the convex hull of the $b_\nu$ in $\mathbb R^N$. For positive $h$, the exponential rate of the integrand's period in (2) is $\min_y W(y,h)$. The shifted $Z_{X,\phi}$ in (3) is an integral over $\mathbb R^N$ with exponential $e^{-W(y,h)/z}$ and a finite sum of Laurent monomials, allowing real powers of $h$.

3. [The saddle calculation](transfer.md) proves
$$
 T_Y(\tau_Y)=\min_{y}\max_{h>0}\left(W(y,h)-\sum_j h_j\right)-c. \tag{5}
$$
It also applies the [deformation at the two imaginary edges](../toric-sections/sector.md) to (3), proving (1).

The [extension by anticanonical scaling](scaling.md) also allows factors for which a strong estimate and scalar growth are known without a Laurent mirror. All these arguments require the residual class ample on the ambient variety. They do not settle arbitrary Fano sections, the full modified conjecture or Gamma II.

## Adversarial checks

The [finite check](check.py) uses products of elementary matrices on exterior powers to test the path grading for all 1,013 nontrivial partial flag types in vector spaces of dimensions two through ten. It tests a second calculation of the scalar shift and period transform on a quadric Grassmannian section. The [signed flag check](trails.py) propagates maximum losses in each color over a superset of weight paths through rank seven. It checks 1,852 minors. There are 56 type D cases where the degree maxima in this test require the weaker bound (14). The [chain check](chains.py) also verifies a [four-term obstruction on each side of a Laurent relation in type D](chains.md#a-genuine-obstruction-to-the-method-in-one-positive-chart). See the [transcript](check.log). The optional separate [type E₈ run](e8.log) checks all 128 branching-node types with `python3 sections/chains.py --e8`. The path counts are dynamic-program counts of a superset and include no assertion that every path contributes. The calculations are controls for the proofs. Key analytic checks are normal convergence with a primary insertion, the sign of $c$, uniformity near the positive saddle, and the continuation **past** the imaginary axis. Key geometric checks are the class of the restricted tangent vectors and nondegeneracy of the ambient pairing for nef sections.
