# Tests with missing multidegrees

The [program](faces.py) and [transcript](faces.log) check the formulas in [the vertical note](vertical.md) and [the face calculation](faces.md). The tests separate the geometry of the curves from the computation in the finite algebras.

## Four exceptional curves and six lines

Use a $(1,2)$ equation in $\mathbb P^1\times\mathbb P^2$. It is the graph of a pencil of conics with four general base points, hence the blowup of those four points. On the divisor lattice let $h$ be the line and $e_a$ the exceptional classes. The two ambient divisors are $H=2h-\sum e_a$ and $h$.

The curves of degree $(1,0)$ are the four exceptional curves. Those of degree $(0,1)$ are the strict transforms of the six lines through pairs of points, the components of the three reducible conics in the pencil. An ambient coordinate of degree one excludes multiple covers and splittings into several positive components. These are smooth rational curves of square $-1$, unobstructed and rigid. Thus on divisors the two-point operators are the sums of $C\otimes C$ over the respective classes, where $(a\otimes b)x=(b\cdot x)a$.

The direct intersection calculation gives
$$
 Z_1+\mathrm{id}=h\otimes h,\qquad
 Z_2+2\,\mathrm{id}=h\otimes H+H\otimes h+H\otimes H.
$$
These are precisely (14). The first map has exceptional one-dimensional fibers over four points even though its relative dimension is zero. In the second formula the last term comes from the base class of the equation in the middle coefficient.

## Incidence over an elliptic blowup

Consider
$$
 K=(2,4,4),\qquad d=\begin{pmatrix}1&2&0\\0&1&1\end{pmatrix}.
$$
The first equation on the first two factors gives the blowup of $\mathbb P^3$ in a smooth intersection of two quadrics, an elliptic curve by adjunction. The second equation is incidence with a hyperplane in the second projective three-space. Thus $Y$ is a $\mathbb P^2$-bundle over the blowup. The blowup formula gives six even and two odd classes before this projective bundle, so $Y$ has eighteen even and six odd classes. The dimensions and differences also follow from the [Hodge calculation](hodge.md).

At all ones the full box has dimension 32. Its shifted Euler polynomial has a factor $(v+3)^4$ of exact multiplicity four at $-3$, leaving degree 28. This exceeds 24, so [(9)](spectrum.md) would be false here. The face formula gives just $a_{\{1,2,3\}}=1$ and $a_{\{1\}}=-4$ as nonzero coefficients. Indeed $h_{\{1,2\}}=8$, $h_{\{2,3\}}=12$, $h_{\{1,3\}}=8$ and the singletons have their ambient dimensions. Consequently the full box polynomial should be divided by
$$
                    ((v+c)(v+c-q_1))^4,\qquad c=q_1+2q_2.
$$
This cancels a second factor at $-2$ at all ones.

For an independent check on odd classes write $\gamma$ for either class of degree three pulled up from the blowup. Then $\gamma,H_3\gamma,H_3^2\gamma$ generate its three copies, where $H_3$ is the relative hyperplane. Here the first two vertical bases in (14) are the incidence flag and $\mathbb P^1\times\mathbb P^3$, both even. Thus the degree-preserving terms of $M_1$ and $M_2$ vanish on odd classes. Their classical terms vanish too by the blowup description, since both divisors are pulled back from the blowup with no odd cohomology above degree three. Hence both operators are nilpotent there.

In $M_3$ a nonclassical term must have positive third degree and anticanonical degree at least three, with equality only for $e_3$. On odd cohomology higher degrees are impossible by dimension. The two-point evaluation in class $e_3$ is the relative diagonal of the base pulled back to the pair of fibers. More explicitly the image is the fiber product of the projective bundle with itself. The source is smooth over the base in vertical degree one, and two distinct points of the fiber determine a unique line, giving its fundamental cycle with coefficient one. Thus $M_3$ takes $H_3^2\gamma$ to $q_3\gamma$ and the other two vectors to their ordinary hyperplane multiples. Since the nilpotents commute with $M_3$, the odd polynomial is
$$
                       ((v+c)^3-27q_3)^2 .
$$
The Hodge-difference calculation gives one cubic in each of differences $1$ and $-1$. The program checks this at five parameter choices, including three boundary specializations.

## A family of toric projective bundles

In $\mathbb P^{m-1}\times(\mathbb P^1)^l$ use $l\ge2$, $m\ge 2l$, with one $(1,1)$ equation between the first factor and each leaf. Index the first factor by 0. For general coefficients, the $2l$ linear forms on the first factor are independent. After a coordinate change the projective vector in the first factor has one pair of entries proportional to the perpendicular pair of coordinates on each leaf and $m-2l$ free entries. Therefore $Y$ is the projectivization of lines in
$$
          \bigoplus_{i=1}^l\mathcal O(-H_i)\oplus
                  \mathcal O^{m-2l}
$$
over the product of the leaves. The same argument works after retaining only $k$ leaves. If the first factor is included the total dimension of cohomology is $2^k(m-k)$ and otherwise it is $2^k$. Hence in addition to the full box the only nonzero $a_V$ are $-2$ for the $l$ complements of $\{0,i\}$.

There is a separate toric calculation. Write $z$ for the fiber hyperplane and $y_i$ for the unshifted leaf divisors. In these coordinates the toric Jacobian algebra is
$$
              y_i^2=q_i(z-y_i),\qquad
              z^{m-2l}\prod_{i=1}^l(z-y_i)=q_0.
$$
Indeed the two leaf divisors have class $y_i$, the coordinate of the associated summand vanishes on a divisor of class $z-y_i$, and the free coordinates have class $z$. On the mirror torus the divisor monomials have multiplicative relations prescribed by these class rows. The critical equations for their sum put their values in the linear row space of this same class matrix, by logarithmic differentiation. This gives the displayed relations. For $q_i\ne0$ every represented divisor value is invertible by the relations, so clearing Laurent factors adds no solutions. The sum is $(m-l)z+\sum_i y_i$. Use the Fano toric mirror isomorphism in [GHIKLS, Proposition 2.7 and §7, in particular the proof of Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=11). For the boundary use polynomial continuation. The relations are monic with pairwise coprime leading powers $y_i^2,z^{m-l}$ for graded lexicographic order with $z$ first, so the rectangular basis works over the full parameter ring.

The code constructs the commuting matrices in these unshifted coordinates by separate division. Their Euler polynomial agrees with the face formula for seven pairs $(l,m)$ and four choices of parameters per pair. When $m=2l$ and all $q_i=1$, $z=0$ and all $y_i=-1$ give a genuine solution. Thus all shifted coordinates can vanish even in the toric example, and dropping the whole joint origin would lose an eigenvalue.
