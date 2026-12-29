# Loss of the modulus bound near a projective contraction

29 December 2026. Proposed result for review.

This concerns a possible extension of [the real parameter estimate](multinode.md) to **all** positive weights with a linear shift. The usual all-ones Property $\mathcal O$ is a different assertion. The example also distinguishes a modulus requirement from the [modified Gamma conjectures](perron.md).

## Statement

Take a smooth positive-dimensional complete intersection $Y$ in a flag product $X$ as in [the real transform](perron.md). Suppose forgetting node $i$ is a projective space fibration $\pi:X\to B$ with fiber $\mathbb P^{K-1}$, $K\ge2$, and primitive relative hyperplane $D_i$. All other fundamental divisors come from $B$. Require that exactly $K-1$ equations have positive degree at $i$, each of degree one there. Allow arbitrary other entries subject to the same nef and ample residual hypotheses.

The equations of degree zero at $i$ give a smooth base $B'$, which we take connected. Assume the remaining linear system on the fibers has full rank $K-1$ over a dense open subset of $B'$. Assume also that somewhere it has rank $K-2$ and meets that rank stratum transversely. In particular $Y\to B'$ is birational. Higher corank loci elsewhere are allowed.

Set the ambient weight at $i$ to one and send all other weights to zero through positive values. Then

* the limiting Euler spectrum on $Y$ has **exactly** the two distinct values $0,-1$,
* the simple positive rightmost value $T$ tends to zero and the spectral radius tends to one,
* throughout a sufficiently small positive neighborhood of this boundary point the principal class is the Gamma line, and the rightmost value is strictly smaller than the spectral radius.

The local negative eigenvalue agrees with [Iritani, Remark 5.21](https://arxiv.org/pdf/2307.13555v3#page=62) for an ordinary blow-up with smooth codimension-two center. We prove it locally on the clean rank-drop stratum, without a global blow-up assumption.

## Restricting the possible limits

At zero other weights the ambient quantum product uses only maps in fibers. It is linear over the ordinary cohomology of $B$. Indeed multiplication by each pulled-back divisor is classical by the divisor equation, and in general all evaluations give the same map to $B$, so base classes can be passed through the product. Modulo the ideal of positive-degree base classes the product is the quantum product of $\mathbb P^{K-1}$. In this case it follows directly by local triviality. A vertical moduli space is locally the product of the base with that of the fiber. The fiber is convex and the horizontal tangent on a map is trivial, so genus-zero virtual integration is the ordinary one on this family. Leray–Hirsch identifies the quotient, and the base ideal is nilpotent.

In particular the ambient hyperplane has eigenvalues satisfying $x_i^K=Q_i$ at any remaining weight $Q_i$, by the projective space relation. The scalar line coefficient $g_i$ of [the joint test](symbols.md#a-scalar-coefficient-of-a-divisor-power) is one. The residual coefficient is one at $i$, and the scalar shift tends to $1$.

All small divisor matrices on $Y$ are polynomial in the ambient weights. Only bounded anticanonical degrees contribute by the dimension constraint, and all ambient degrees are nonnegative with strictly positive residual coefficients. Thus any eigenvalue at the boundary is a limit from the positive locus. The simultaneous shifted divisor characters in [the joint test](symbols.md) are bounded there by the same polynomial observation. Pass to a convergent subsequence. All induced ambient weights except $Q_i$ tend to zero. Every other shifted divisor coordinate therefore tends to zero, since the corresponding ambient divisor becomes a classical positive-degree base multiplication. The limiting weight is
$$
                    Q_i=\prod_{j:d_{ji}=1}L_j(x)=x_i^{K-1}.
$$
Spectral continuity and the fiber relation now give $x_i^K=x_i^{K-1}$, and the limiting Euler value is $x_i-1$. These are the stated two possibilities. Zero must occur because the positive rightmost value has nonnegative limits.

## Detecting the negative value

Write $A$ for small Euler multiplication at the boundary point. Over a small analytic polydisk $U$ in $B'$ around the transverse point, row and column operations reduce the equations to $K-2$ independent coordinates and a final equation $a z_0+b z_1=0$ on a projective line. Transversality makes $a,b$ part of a local coordinate system on $U$. This is the blow-up of $U$ along $a=b=0$. Denote its exceptional divisor by $E$ and a fiber over the center by $f$. Then
$$
             c_1(Y)\cdot f=1,\qquad E\cdot f=-1 .
$$
The inverse image of this polydisk retracts onto a fiber $f$, by contracting the center directions and scaling the two normal coordinates. Write $\rho(\alpha)$ for the degree-zero coefficient of a class and $m(\alpha)=\int_f\alpha$.

We claim
$$
              \rho(A\alpha)=0,\qquad m(A\alpha)=\rho(\alpha)-m(\alpha).       \tag{44}
$$
The classical term gives exactly the first contribution $\rho(\alpha)$ to the second formula. Each positive-degree contribution at this parameter is vertical. The two-point correspondence after the divisor equation is supported over the rank drops. In particular it gives no degree-zero output. Restricted over $U$, it factors through the restriction of the input to the inverse image of $U$. Indeed both evaluations lie over the same base point. Restriction to an open set commutes with proper pushforward, and the virtual class restricts to the open moduli problem. Hence only the degree-zero and degree-two parts of the input can affect the restriction. The unit has no quantum corrections. For an input of codimension one, an output of codimension one requires anticanonical degree one. All such maps meeting the inverse image of $U$ are degree one on exceptional fibers.

For degree one the two evaluations give the fundamental correspondence $E\times_{U\cap\{a=b=0\}} E$ with multiplicity one. Indeed on an exceptional line the tangent of $Y$ restricts as $\mathcal O(2)\oplus\mathcal O(-1)\oplus\mathcal O^{\dim Y-2}$. The open locus with distinct marked images is unobstructed, has the expected dimension and maps isomorphically to the complement of the diagonal. Over equal images the contracted bubble contributes no component of that dimension. The divisor factor is one. Pushing the input through the correspondence gives $m(\alpha)[E]$, of integral $-m(\alpha)$ on $f$. This proves (44), including for classes outside the ambient image.

Consequently $\rho-m$ is a nonzero left eigenvector with eigenvalue $-1$. Continuity gives the limits and strict modulus inequality. The simple rightmost assertion and Gamma line on the positive locus follow from [the real theorem](perron.md).

## Examples

In $\operatorname{Fl}(1,2;\mathbb C^n)$, $n\ge3$, require the line to be contained in a fixed hyperplane. This is a smooth divisor of bidegree $(1,0)$ with residual coefficients $(1,n-1)$. Forgetting the line gives the blow-up of $\operatorname{Gr}(2,n)$ along $\operatorname{Gr}(2,n-1)$. Indeed the hyperplane functional restricts to the tautological plane and vanishes transversely on that center. This gives failures of the positive-weight modulus extension in every even dimension at least two.

More generally take $\operatorname{Fl}(1,k;\mathbb C^n)$ with $2\le k<n$ and require the line to lie in a fixed subspace of codimension $k-1$. The section is a smooth Grassmann bundle over the projectivization of that subspace, and the residual coefficients are $(1,n-1)$. The projection of a varying $k$-plane to the fixed $(k-1)$-dimensional quotient has generic rank $k-1$. At a $k$-plane with two-dimensional kernel the derivative from the Grassmannian tangent space surjects onto the maps from the kernel to the one-dimensional cokernel. This proves the required transversality. For $k\ge3$ and $n\ge k+2$ a kernel of dimension three also occurs. The proof on the open set applies unchanged.


### A check at fixed positive weights

For $n=3,k=2$ the surface is the first Hirzebruch surface. The two degrees are tested by $H-E$ and $H$, with $H$ the pullback of a line on the plane and $E$ exceptional. Their dual curve classes are the exceptional curve and a ruling fiber. Give them weights $1,t$. With rays $(1,0),(0,1),(-1,-1),(1,1)$ the [toric description](../toric-list/README.md#mathematical-reduction) gives
$$
                  W=x+y+t/(xy)+xy .
$$
Indeed the two primitive relations are the sum of the first two rays equal to the fourth and the sum of the last two equal to zero. The log critical equations imply $x=y=z$,
$$
             z^3(1+z)=t,\qquad W=3z+2z^2 .
$$
Set $t=1/1000$. The positive root is less than $1/10$, so the positive critical value is less than $0.32$. It is the only possible positive real Euler eigenvalue. The negative real root lies between $-1.001$ and $-1$ and gives a value less than $-0.998$. The remaining two roots are nonreal conjugates. Their real parts are greater than $-0.05$ by the sum of the four roots, so their values are nonreal as well. Thus the simple rightmost value is strictly smaller in modulus than the negative value at this explicit positive pair. At all ones this surface satisfies Property $\mathcal O$ by [the toric census](../toric-list/).
