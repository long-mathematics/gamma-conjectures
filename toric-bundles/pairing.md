# The Poincaré weight of a simple factor

Use [the small algebra](ring.md) at arbitrary complex divisor parameters. At a torus point $t_0$ suppose the base algebra has a one-dimensional direct factor with idempotent $p_Y$ and character $\chi$. It extends holomorphically near $t_0$: project multiplication by a base element separating that character from the others onto its isolated simple eigenvalue. Evaluate $g=\mathsf B(x+\Lambda)$ on the continued factor, writing $G_j(t)=\chi_t(g_j)$. Suppose
$$
        G(t_0)=0,\qquad J_0=\det\left(
          \frac{\partial G_j}{\partial\log t_k}(t_0)\right)\ne0 .
$$
This gives a one-dimensional factor of the quotient by the implicit function theorem. Equivalently the corresponding local quotient has zero maximal ideal modulo its square. Its idempotent $p_X$ satisfies
$$
                \int_X p_X=(p_X,p_X)_X
                     =\frac{1}{J_0}\int_Y p_Y.             \tag{20}
$$
The first equality uses the Frobenius property. There is no simplicity requirement on the Euler value on $X$. Other factors may be nonreduced. We give a proof to fix the normalization and the role of derivatives of the **varying** base product.

## An integral on a boundary

Let $d=\dim Y$ and $\operatorname{tr}_Y(\phi)=\int_Y\phi$. Regard $\mathcal A$ locally as the trivial vector bundle with fiber $V$ and with holomorphic multiplication (17). Outside the finite support of (18) choose smooth sections $r_j$ with $\sum r_j\circ g_j=1$. Such sections exist since the equation can be solved in each fiber there, extended locally by inverting an element close to $1$, then patched by a partition of unity. In formulas on sections use the fiber multiplication. Put
$$
 \Omega=d\log t_1\wedge\cdots\wedge d\log t_f,\qquad
 L(r)=\sum_j(-1)^{j-1}r_j\,
               \bar\partial r_1\wedge\cdots\widehat{\bar\partial r_j}
                              \cdots\wedge\bar\partial r_f .
$$
Integrate $\operatorname{tr}_Y(hL(r))\wedge\Omega$ on the outward oriented boundary of a compact region containing the support in its interior, for $h\in\mathcal A$. Divide by the scalar integral of $L(\bar z/|z|^2)\wedge dz_1\wedge\cdots\wedge dz_f$ on the unit sphere in $\mathbb C^f$. This denominator is nonzero: on the sphere one may use $\bar z$ and ordinary exterior derivatives since $dz_1\wedge\cdots\wedge dz_f$ is present, and Stokes gives $f$ times the integral of the constant volume form $d\bar z_1\wedge\cdots\wedge d\bar z_f\wedge dz_1\wedge\cdots\wedge dz_f$ on the ball. Call the normalized integral $I(h)$.

Here are the basic facts used in this construction.

* The form is closed away from the support. After wedging with $\Omega$ only $\bar\partial$ matters and the algebra structure is holomorphic. The $f$ entries of $\bar\partial r$ have zero product in exterior degree $f$ because $g\cdot\bar\partial r=0$ and $g\cdot r=1$. Indeed multiply their wedge by each $g_i$ first. This argument works over a commutative algebra with nilpotents.
* The integral is independent of the choice of $r$. Interpolate linearly between choices and repeat the closedness argument with $\bar\partial+d_{[0,1]}$ on the cylinder. The integral is also independent of the region by Stokes and is the sum over small boundaries around the finitely many support points.
* It kills the ideal of the $g_i$. In fact $g_i L(r)=(-1)^{i-1}\bigwedge_{j\ne i}\bar\partial r_j$ in increasing order, by the two identities on $r$. This gives an exact form after multiplying by a holomorphic section, taking trace and wedging with $\Omega$ if $f>1$. For $f=1$ the integrand extends over the region. The same proof applies to local holomorphic multiples on each small boundary and to each holomorphic direct factor there.
* On a scalar factor with a simple zero take $z=G(t)$ and $r=\bar z/|z|^2$. Shrinking the sphere gives precisely $h(t_0)$ on the factor times $\operatorname{tr}_Y(p_Y)/J_0$, since the sphere integral with constant coefficient has the stated normalization and its absolute integral stays bounded under scaling. For a representative of $p_X$, all other local contributions vanish. Indeed near any other factor its value has zero residue in the local residue field, so $1-p_X$ is invertible there and $p_X(1-p_X)$ is in the ideal. Here one uses holomorphic projections onto the clusters of a separating multiplication operator at the point. This works even at the same $t_0$.

We must still show that $I$ is the ordinary trace on the total space.

## Estimate at infinity

Write $y=\log|t|$, $R=e^{h_{\rm fan}(y)}$ with $h_{\rm fan}(y)=\max_i b_i\cdot y$ as in (3). Take the boundary $h_{\rm fan}(y)=\log R$, including the phase torus. Its piecewise smooth area in logarithmic coordinates is $O((\log R)^{f-1})$. Put $u=\mathsf B x$. For large $R$ we have $|u|\asymp R$. In fact on taking a subsequence with $y/\log R$ converging in the boundary of the dual polytope, the nonvanishing limits among $x_i/R$ are supported on rays of a common cone. At least one survives, and these rays are linearly independent. This rules out cancellation, uniformly in the phases.

For estimates at this boundary fix $R$ constant when taking derivatives, and identify a vector of codimension $j$ with $R^j$ times that vector. Under this change of coordinates the multiplication on the fixed vector space is cup product plus $O(R^{-(1-\kappa)})$ in structure constants and first logarithmic derivatives. Indeed the contribution of $\gamma\ne0$ acquires $R^{-\rho\cdot\gamma}$ and its Laurent monomial has modulus at most $C_\gamma R^{\kappa\rho\cdot\gamma}$ by (3). Only finitely many terms occur. The unit is fixed, the trace acquires $R^{-d}$ when read back, and in the new coordinates $g/R$ becomes $u/R+\mathsf B\Lambda$.

Choose, in the original algebra,
$$
                r_i=\bar u_i\left(\sum_j\bar u_j g_j\right)^{-1}.
$$
The inverse exists near the large boundary. In the rescaled algebra its denominator divided by $R^2$ is a positive scalar $|u|^2/R^2$ bounded away from zero plus a bounded positive-codimension term, with multiplication approaching cup product. The latter term is nilpotent in the cup algebra. Thus the inverse of the normalized denominator and its first logarithmic derivatives are uniformly bounded, by the finite geometric series for the limiting multiplication and a small perturbation. In these coordinates $r_i$ and its derivatives are $O(R^{-1})$.

For a polynomial test of total degree $k$ the original traced integrand is therefore $O(R^{k-d-f})$ in logarithmic coordinates. Thus $I$ vanishes in degrees below $d+f$. At degree $d+f$ use the single test
$$
      h_*=[\mathrm{pt}_Y]\det\left(\mathsf B\operatorname{diag}(x)
                                          \mathsf B^\mathsf T\right).
$$
The error in replacing rescaled multiplication by cup product is $O(R^{-(1-\kappa)})$ in the integrand, including the differentiated inverses. Its boundary integral tends to zero. In the cup calculation the point class kills all positive-codimension corrections. This leaves the scalar boundary integral with $r=\bar u/|u|^2$ and the determinant in place of $h_*$. The determinant converts $\Omega$ into $du_1\wedge\cdots\wedge du_f$.

## Normalization by the fan

The resulting scalar integral is the degree of the proper holomorphic map $u=\mathsf B x$ from the torus to $\mathbb C^f$. Indeed $|u|\asymp R$ gives properness, and on a sufficiently large boundary we can replace $u$ by $u-w$ for any fixed regular target $w$ by a homotopy avoiding zero, with the same closed angular form. Shrinking to the simple inverse images gives one per point by the sphere normalization.

To count these points take $w=Lw_0$, $L$ real positive and large, with $w_0$ outside the spans of fewer than $f$ rays. On any sequence of solutions $R\asymp L$, so on a subsequence $x/L$ has limit supported on a maximal cone $\sigma$ by the noncancellation argument. Its coordinates on that cone are exactly $\mathsf B_\sigma^{-1}w_0$, all nonzero. Conversely the coordinates $z_i=x_i/L$ on that cone are torus coordinates by unimodularity. For $j\notin\sigma$, $x_j/L$ is a constant times a Laurent monomial in $z$ times $L^{b_j\cdot u_\sigma-1}$, a strictly negative integral power of $L$. Near the indicated limit the inverse function theorem at $1/L=0$ gives exactly one simple solution for each $\sigma$. The subsequence argument excludes others. Thus the degree is the number of maximal cones.

On the other hand the classical top integral of $h_*$ equals the same number by Cauchy–Binet. Nonfaces vanish, every maximal cone determinant has square one, and the corresponding toric divisors on a fiber meet in one reduced point. Finally, in the filtration of [the ring proof](ring.md#length-without-a-genericity-assumption) the quotient in top total degree by lower total degrees has dimension one. Hence the two functionals agree everywhere. Applying the local calculation gives (20).
