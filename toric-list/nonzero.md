# A nonzero critical value for a Laurent polynomial

Proposed lemma for independent review, 29 December 2026. The application is to [sharp spectral displacement](sharp.md). It uses classical results about variations of Hodge structure.

Let
$$
                     A(x)=\sum_{v\in V}d_v x^v
$$
on $(\mathbb C^\times)^n$, with $n>0$, finite $V\subset\mathbb Z^n\setminus\{0\}$ and all $d_v\ne0$. Assume that $P=\operatorname{conv}V$ has dimension $n$. Write $B=\operatorname{conv}(P\cup\{0\})$.

**Lemma.** Suppose for every $t\in\mathbb C^\times$ the polynomial $A-t$ is nondegenerate on every proper face of $B$. Then $A$ has a critical point with nonzero value. All its critical points with nonzero value are isolated. They need not be Morse.

The face hypothesis means that each face sum has no simultaneous zero with all its logarithmic derivatives in the torus. It holds in particular if the exponents from $V\cup\{0\}$ lying on each proper face are affinely independent. Indeed the coefficients times monomials at a simultaneous zero would be an affine dependence with all entries nonzero. This sufficient condition depends only on the exponents, including the location of the origin.

## 1. A finite integral

Take a rational point $\xi$ in the interior of $P$. With $d\mu$ the product of Lebesgue measure on log absolute values and Haar measure on angles, we claim that for sufficiently small rational $\sigma>0$,
$$
     0< \int_{(\mathbb C^\times)^n}
                 |x^\xi|^{2\sigma}|A(x)|^{-2\sigma}\,d\mu(x)<\infty. \tag{1}
$$
Here the absolute value removes any choice of branch.

At log radius $y$, divide the Laurent polynomial by
$M(y)=\max_v |d_v|\exp(\langle v,y\rangle)$. The resulting trigonometric polynomial has maximum coefficient modulus one. Choose an integral direction $b$ such that the integers $\langle v,b\rangle$ are distinct. Average also over translation of the angles by $\theta b$ for uniform $\theta$, which preserves the integral. For any fixed initial angles, after a unit monomial is removed this is a polynomial $Q(e^{i\theta})$ of some fixed degree $D>0$, again with maximum coefficient modulus one.

Write $Q(z)=c\prod_{j=1}^D(z-r_j)$. The coefficient bound gives
$$
                    |c|\prod_j\max(1,|r_j|)\ge 2^{-D}.
$$
For $0<2D\sigma<1$, the angular means of
$$
       \left(\frac{|e^{i\theta}-r|}{\max(1,|r|)}\right)^{-2D\sigma}
$$
are uniformly bounded in $r$. Rotate and, when needed, invert the radius. For radius below $1/2$ the distance is bounded below by $1/2$ and otherwise it is bounded below by a fixed multiple of the absolute angle on $[-\pi,\pi]$. Hölder's inequality applied to the $D$ factors gives a uniform bound for the angular mean of $|Q|^{-2\sigma}$. Finally $M(y)\ge c_0\exp(\langle\xi,y\rangle+\eta\|y\|)$ for some $c_0,\eta>0$, by a ball about $\xi$ inside $P$. Integration in $y$ proves (1).

## 2. A residue on projective fibers

Choose $0<\sigma<1$ as above and a positive integer $m$ with $a=m\sigma\xi\in\mathbb Z^n$. The point $a$ is interior to $mB$. Indeed convex combination with the origin retains a ball of positive radius about $\sigma\xi$ in $B$. Set
$$
         f(Y)=A(Y^m),\qquad \Omega=\bigwedge_{i=1}^n dY_i/Y_i .
$$
The torus power map is finite étale. The proper-face nondegeneracy persists on $mB$. Changing variables in (1) gives the finite integral of $|Y^a|^2 |f(Y)|^{-2\sigma}$ against $d\mu(Y)$, up to a positive constant.

Use a smooth projective toric refinement of the normal fan of $mB$, with normal cones defined by **minima**. To recall the construction, a barycentric sequence of star subdivisions makes the fan simplicial. If a maximal simplicial cone is nonunimodular, take a nonzero lattice point in the half-open parallelepiped of its primitive generators and subdivide at its primitive ray. In every affected maximal cone, the nonzero coordinates of that ray on the common minimal face are less than one. The new determinants are the old determinant times one such coordinate. Choosing a maximal determinant at each step reduces the maximum or the number of cones attaining it. These star subdivisions are projective over the old fan, as is seen by lowering the height of the inserted ray slightly in a convex support function.

Over $t\in\mathbb C^\times$ take the closures of $f=t$ in this fixed toric variety. In a maximal chart based at a minimizing vertex $p$ of $mB$ the equation is
$$
                            F=Y^{-p}(f-t)=0 .
$$
Along a boundary orbit the remaining terms, apart from a monomial, are the corresponding proper face polynomial. Its zero locus is smooth in the orbit, since the logarithmic differential of the face sum after factoring the monomial uses only orbit directions. In particular these equations describe the closures and have no singularities or components supported at the boundary. For fixed $t\ne0$ the singular locus of the projective fiber is thus closed and contained in the affine torus. It is finite, since it is both projective and affine. This also proves isolation as critical points of the function. Indeed the critical locus has finitely many irreducible components, and on each the function is constant by vanishing of its differential on the smooth locus.

Suppose now that there are no nonzero critical values. We have a smooth projective family over $\mathbb C^\times$. Its fiber $Z_t$ has dimension $n-1$. The residue
$$
         \omega_t=\operatorname{Res}_{Z_t}\frac{Y^a\Omega}{f-t}
$$
is a holomorphic relative top form. To see this in the chart, the numerator over $F$ is $Y^{a-p}\Omega$. Its exponents on the boundary coordinates are at least one before multiplication by the logarithmic volume form, by integrality and interiority. Thus every boundary pole is canceled. On the open torus the residue is nonzero. Each torus fiber is nonempty since $f-t$ is a nonunit Laurent polynomial.

The top Hodge norm, with an inessential positive normalization, is
$$
            I(t)=\int_{Z_t} i^{(n-1)^2}\omega_t\wedge\overline{\omega_t}.
$$
In submersion coordinates on the torus one has $Y^a\Omega=\pm df\wedge\omega_t$ along the fibers, in the sense of relative forms. The added boundary has zero fiber volume, and the divisor $f=0$ has zero ambient measure. Fubini's theorem in these coordinates and (1) therefore give
$$
                    0<\int_{\mathbb C^\times}|t|^{-2\sigma}
                                I(t)\,d\operatorname{area}(t)<\infty.       \tag{2}
$$
For $n=1$ use the sum of squared values on the zero-dimensional fibers.

## 3. The Hodge obstruction

Use the primitive middle cohomology polarized by a fixed relatively ample class. The top forms belong to it by type. The Hodge filtration is holomorphic and the period map horizontal, by the geometric variation in [Griffiths, *Periods of integrals on algebraic manifolds III*, §2, in particular (2.8)](https://www.numdam.org/item/PMIHES_1970__38__125_0.pdf). On the universal cover $t=e^z$ choose a flat marking. The resulting period map from $\mathbb C$ to the classifying domain is constant by [Griffiths and Schmid, *Locally homogeneous complex manifolds*, Corollary 9.4, p. 297](https://publications.ias.edu/sites/default/files/locallyhomogeneous.pdf#page=45). This applies componentwise if needed. In dimension zero it follows directly from the finite cover.

Thus the top Hodge subspace and its positive definite Hodge metric are constant in the marking. The residue class is a holomorphic vector $v(z)$ in this fixed Hermitian space. Constancy of the filtration does not require the individual residue to be flat. The squared norm of the holomorphic vector
$$
                        e^{(1-\sigma)z}v(z)
$$
is $e^{2(1-\sigma)\Re z}I(e^z)$. This function is subharmonic and periodic with period $2\pi i$. By (2) it has finite integral on a fundamental strip of this period. Its angular mean is a nonnegative convex function of $\Re z$ integrable on the whole real line, hence identically zero. This contradicts positivity and proves the lemma.

## Scope checks

The dimension condition concerns $P$, before adjoining zero. For instance $A=x+y$ has no critical point on the two-torus even though adjoining zero gives a triangle. For a separate test of the face condition in full dimension take
$$
                   A=x(y-1)^2+x^2(y-1)^3 .
$$
Its support spans the plane affinely. Away from $y=1$, use $u=x(y-1)$ and $y$ as coordinates. Then $A=(y-1)(u+u^2)$ and the equations $1+2u=u+u^2=0$ have no common solution. On $y=1$ the value is zero. The face at first coordinate 2 is singular at $y=1$ for every $t$, exactly where the compactification argument fails.
