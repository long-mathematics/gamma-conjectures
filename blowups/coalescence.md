# Semisimple inputs with coalescing Euler values

This is a proposed extension of [the blowup comparison](collection.md) for independent review. We keep its notation. The issue is to recover individual Gamma classes when the gap separating two rates tends to zero even after scaling.

**Claim.** Suppose $X,Y,Z$ satisfy the same Fano, proportionality and connected center conditions. Suppose the small quantum algebras of $X$ at $L$ and $Z$ at $i^*L$ are semisimple, allowing equal Euler eigenvalues. Assume Gamma II on their connected germs. Then the small quantum algebra of $Y$ at $L_\epsilon$ is semisimple for sufficiently small $\epsilon>0$, and Gamma II holds at a nearby tame point by mutations from a blowup collection. Finding the tame point may require nonzero bulk.

## 1. Convergence on the blowup side

Use the algebra isomorphism given by the differential in [Iritani, Theorem 5.18 and §5.9](https://arxiv.org/pdf/2307.13555v3#page=58). Set the exceptional weight to one, horizontal variables to $Q_h$ and blowup bulk to zero. Ampleness and homogeneity justify these substitutions coefficientwise as in [the finite-order argument](README.md#finite-truncation-of-the-formal-comparison). The differential remains invertible as its constant term is invertible. Work over the Laurent series field allowing fractional powers of $h$ needed for $s$.

Transport the actual formal **products** on the targets by $h^{d_X}$ on $X$ and $h^{s d_Z}$ on the copies of $Z$, with $d$ the codimension operator. This removes the horizontal powers on curve weights by the dimension axiom, replacing the bulk by $h^{d_X-1}\tau$ or $h^{s(d_Z-1)}\varsigma$, respectively. Discard unit components before scaling. As in (19), the limiting products are the small ones at $L$ and at $L_k$, respectively. The latter are isomorphic to that at $i^*L$ by grading. The products after scaling are well-defined at each order since higher bulk entries have positive order, divisor terms exponentiate and both targets are Fano. Thus each trace pairing has determinant nonzero at the limit. Over the Laurent field the small algebra on $Y$ has nondegenerate trace pairing too. There the determinant is an ordinary polynomial in $h$, so this algebra is semisimple for all sufficiently small nonzero $h$. The trace pairing uses multiplication by arbitrary elements.

At such an $h$ the formal Frobenius manifold on $Y$ converges by [Cotti, Theorem 5.1](https://arxiv.org/pdf/2011.04498v4#page=23). The data are even by the input collections and the blowup formula. Fano degree and the divisor equation define the formal product at the given small logarithm. In fact the multiplication matrices are jointly analytic near $h=0$ and blowup bulk $b=0$. Their coefficients at bulk order $j$ are polynomials in $h$ of degree at most $C(j+1)$, by the dimension axiom and domination of $p^*c$ by a multiple of $c_1(Y)$ on effective curves. On a fixed disc around one nonzero small $h$ they have a common geometric bound in $j$ by convergence including divisors. Taylor estimates about the center of this disc and the linear degree bound give a geometric bound on any fixed bounded $h$ disc, as required.

## 2. A tame arc and arbitrary power accuracy

Choose an integer $M>4(1+s)(1+\dim X)$ and set
$$
                      h=\epsilon,\qquad b=\epsilon^M v .
$$
Choose a constant vector $v$ so the Euler discriminant is not identically zero on this arc. Indeed the discriminant is analytic by §1 and nonzero somewhere since semisimple germs have independent canonical coordinates. Substitution gives a nonzero series with polynomial coefficients in $v$, by injectivity on monomials. Avoid the zero set of its first nonzero coefficient. This yields a tame arc for all sufficiently small $\epsilon>0$.

Along it the actual eigenvalues are convergent Puiseux series. Take $\theta$ near zero as in [the original orders](collection.md#orders-and-statements-to-be-proved), avoiding ties between distinct limiting values both in the coarse groups and the input spectra. Also avoid the finitely many directions where the leading coefficient of a **difference** of actual eigenvalues projects to zero. The projected gaps on either ray are then at least $c_0\epsilon^g$ for some $c_0>0$ and finite $g>0$. The order stabilizes.

Write $F=X$ or $Z$ according to the group, and let $p_0=1$ or $s$, respectively. Use the corresponding row $D_N$ of the formal decomposition, truncated in $h,b,z$ to total degree $N$. On its target take the corresponding bulk polynomial $\zeta_N$ in $h,b$ to degree $N$ with scalar part $a_N$. Compare with the actual analytic target at
$$
        L_F+\nu_N,\qquad
        \nu_N=\epsilon^{p_0(d_F-1)}(\zeta_N-a_N 1)-H_F .
$$
Here $(L_F,H_F)=(L,0)$ on $X$ and $(L_k,i\theta_{j_0}\rho)$ on $Z$ as in [(17)](satellite.md). The divisor adjustment chooses the correct lift. The scalar was removed before scaling and $\nu_N\to0$ by the choice of $M$. Denote the Euler matrix there by $A_F^N$.

Fix $P>g+2$. For sufficiently large $N$ the actual Euler spectrum in this group on $Y$, after subtraction of $a_N$ and division by $\epsilon^{p_0}$, is
$$
                        \operatorname{Spec}(A_F^N+O(\epsilon^P)).       \tag{26}
$$
Also on the assigned ray, with $x=\epsilon^{p_0}t$, the group equation under the transformation $e^{t a_N}\epsilon^{p_0\mu_F}D_N$ is
$$
          \partial_x G=(-A_F^N+\mu_F/x+R_\epsilon(x))G,
     \qquad \sup_{|x|\ge x_0}\|R_\epsilon(x)\|\le C\epsilon^P .         \tag{27}
$$
For $F=X$ use representatives of the middle quotient as in (24). In (26) use the ordinary Riesz summand. Here are the estimates.

* All coarse gaps persist for $(h,b)$ small. The same translated-ray graphs, bounded inverses before grading and cut spaces apply by continuation in $b$. In particular (23) holds with the bulk, as does (24) with $|b|$ added to the small quantities. Its proof uses the **unscaled** base target Euler polynomial with nilpotent value at $(0,0)$.
* The time residual in the formal intertwining, evaluated using the unscaled formal target matrix truncated to order $N$ and the genuine analytic matrix on $Y$, vanishes to total order $N+1$. Thus the error and the quotient correction before scaling are $O((|h|+|b|+|z|)^{N+1})$. At $z=0$ use the restricted Riesz isomorphism. For (27) use the restricted graph isomorphism. The loss from the derivative and grading is at most $\epsilon^{-p_0(1+\dim F)}$.
* After grading, the unscaled target Euler polynomial centered at $a_N$ and divided by $\epsilon^{p_0}$ differs from $A_F^N$ by $O(\epsilon^P)$. Indeed compute coefficientwise in a common fractional power of $\epsilon$, which exists by proportionality. Before substitution the terms omitted from the formal matrix have total order at least $N+1$ in $(h,b)$, so after substitution they have order at least $N+1$ before the same bounded grading loss. The scaled formal product is precisely the product at the scaled bulk by homogeneity and the divisor equation. Replacing the scaled bulk by the indicated polynomial changes no coefficient through order $P$ if $N$ is sufficiently large, since a bulk entry loses at most $p_0$ orders. The actual scaled target with this polynomial is convergent in the fractional parameter. Agreement of jets suffices.

Taking $(N+1)\min(1,s)$ larger than $P+(1+s)(2+\dim X)$ suffices for these bounds. The scalar exponential cancels on the two sides of the transformed equation. The comparisons hold as well on the opposite ray for each of the final groups.

## 3. Compact normalization after moving the bulk

At any fixed nonzero $x$ on the chosen ray use (22) or the base limit (5) at $b=0$, now with the scalar shift removed. For the base $e^{t a_N}$ has limit $e^{x\sigma}$, cancelling $e^{-x\sigma}$ in (5).

The same limit holds after moving to $b=\epsilon^M v$. Indeed transport along the bulk segment costs $I+O_x(\epsilon^{M-p_0})$ by joint convergence and the parameter equations. The change of scalar exponential is a factor $1+O_x(\epsilon^{M-p_0})$ and $D_N$ changes by $O_x(\epsilon^M)$. For the middle quotient transport the representative, then project back to the kernel of the new positive Riesz projector along the positive cut. This extra correction has relative norm $O_x(\epsilon^M+\epsilon^{M-p_0})$ by the bounded graph projection, analytic dependence of the Riesz projector and the original kernel condition. The resulting representative is correct since the positive cut is flat. Undoing and restoring the target grading costs at most $\epsilon^{-p_0\dim F}$ by the uniform inverse bound before grading. All these errors vanish by the choice of $M$. Thus at fixed $x$ the limiting matrix is the full calibrated input matrix up to the single nonzero scalar $\kappa_k$ in the center case.

## 4. Identifying the individual indices across a shrinking gap

Near the limiting target point choose the normalized idempotents analytically. They and their inverse matrix remain uniformly bounded by semisimplicity. From (26) each true scaled eigenvalue lies within $O(\epsilon^P)$ of an eigenvalue of $A_F^N$, by the diagonal resolvent estimate in this basis. Distinct true values have projected separations at least $c_0\epsilon^g$ even before dividing by the small scale. Hence this matching is a bijection with the same projected order. In particular the target is tame at the perturbed parameter. The lift for each target and its GGI phase are the ones in [the two orders](collection.md#orders-and-statements-to-be-proved).

Write $U$ for the diagonal of the target eigenvalues at this perturbed parameter. By [GGI, Proposition 2.5.1 and Lemma 2.5.4](https://arxiv.org/pdf/1404.6407v4#page=12), its normalized fundamental solution in the inverse variable $x$ is
$$
                         P_\epsilon(x)e^{-x U},
$$
where $P_\epsilon$ and its inverse are uniformly bounded on the chosen tail, and $P_\epsilon(x)\to P_0(x)$ for fixed $x$. Here the phase is chosen admissible at the semisimple **limit**, which means separating only the distinct limiting values. To recall uniformity, the regular Laplace germs in Lemma 2.5.4 are jointly holomorphic at an entire collision of labels. The contour of (2.5.6) can be tilted a little to either side inside a fixed gap from the other limiting points, with the initial segment still in that holomorphic neighborhood. At infinity the flat equation has coefficient $O(1/|\lambda|)$ uniformly there, giving a common polynomial bound. Taking the Laplace integral on a tilted contour on each of the two boundary rays gives the normalized idempotents plus $O(1/|x|)$ uniformly. This also bounds the inverse. The marking is constant under analytic continuation in this neighborhood. In particular it can be realized by an exceptional collection at a nearby tame parameter by the Gamma II hypothesis. Labels that coincide at the limit can be selected in the order on our tame arc. Equivalently fix one sufficiently small arc parameter, realize its marked basis by mutations, and use local constancy along the arc.

In (27) put $G=P_\epsilon(x)V$. With $x=e^{i\psi}R$ this gives
$$
                 V'=(-e^{i\psi}U+O(\epsilon^P))V
$$
in $R$, where $\psi=\theta$ or $\theta+\pi$. At a cut midway between two consecutive projected **target** eigenvalues the diagonal exponential kernels have bounds $e^{-c_1\epsilon^g |R-S|}$ for a fixed $c_1>0$. Apply the [two-kernel equation](../flag-bundles/limits.md#exponential-cuts) after weighting by the cut. Its integral operator on bounded functions has norm $O(\epsilon^{P-g})$. At the fixed start of the tail the space of initial values is therefore a graph of norm $O(\epsilon^{P-g})$ over precisely the designated coordinate subspace. The midpoint also lies in the corresponding true gap by the matching estimate.

The restricted cut in the group has the expected dimension by the fixed-parameter graph argument of [the original comparison](collection.md#isolating-a-group-on-its-own-ray). For the middle quotient take the whole cut modulo the positive groups, using the bounded representative map. Each such solution satisfies the boundedness condition after transformation, since the scalar exponential translates the cut and the remaining factors are bounded at fixed $\epsilon$ on the ray. Its initial values therefore exhaust the graph by dimension. The framed subspaces are constant along the sufficiently small arc by transport, including the quotient identifications. By §3 their limits at fixed $x$ are precisely the declared target index subspaces, since right multiplication of the target fundamental matrix by the diagonal exponential leaves each coordinate flag unchanged. This proves the three prefix and suffix comparisons even for cuts *inside* a collision.

Apply [the same two orders of mutations](collection.md#sorting-actual-objects). This proves the claim.

## A family with collisions on both sides

Let a smooth $Q^d$ of dimension $d\ge2$ be a transverse linear section of $Q^{d+r}$ of codimension $r\ge2$. Write $H$ for the ambient hyperplane class. Its blowup along this section is Fano since $H-E$ gives the linear projection and
$$
             c_1(Y)=(d+1)H+(r-1)(H-E)
$$
is ample by the graph embedding. We have $s=(d+r)/d$. Apply [Hu and Ke, Theorem 6.1 and Corollary 6.3](https://arxiv.org/pdf/2103.15143v1) and take $L=0$. For even $d,r$ both small input algebras have a repeated zero Euler value. The argument identifies all the nearby marked classes. The blowup at a point of an even-dimensional quadric of dimension $n\ge2$ also works, using $c_1(Y)=H+(n-1)(H-E)$.

A nonreduced local factor in either small algebra is a separate issue. The uniform diagonalization in §4 uses semisimplicity of the limiting targets. The [comparison on a slowly growing time scale](germs.md) addresses this case by a different argument.
