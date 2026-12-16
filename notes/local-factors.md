# Alternative regularity check and the even-plane local factor

Work in progress, 15 December 2026. Separate from the paper on ranks four and five. No priority claim and no human review.

## A Jacobian minor in characteristic two

Let $X=IG(k,2n)$, $h=n-k$, $r=n+h+1$. In [Buch, Kresch and Tamvakis, Theorem 1.5](https://arxiv.org/abs/0809.4966v1) replace their $k$ by $h$. Eliminate the determinant relations, writing the special classes as $\sigma_i=h_i(x)$ for the roots of the dual tautological bundle, $e_i=e_i(x)$. The quadratic relations indexed by $\ell=h+1,\ldots,n$ reduce to
$$
 \sigma_\ell^2=q\sigma_{2\ell-r}
$$
modulo two, with a negative index meaning zero and $\sigma_0=1$. For the spectral cover near $q=1$, use $\sigma_1,\ldots,\sigma_k$ as fiber variables. Since the small algebra is free and the presentation integral, choose a monomial basis over the localization at two by reduction modulo two and Nakayama. Form the big relations by evaluating each polynomial with big products and subtracting its residual expressed in the varying monomial basis. First derivatives of the residual use just four-point invariants at the small point, since its value there is zero. This gives equations cutting out the local cover. In fact the lifted equations define a germ with finite fiber at the point in question. Its finite algebra surjects to the spectral algebra and specializes to the same small algebra, so the kernel vanishes by flatness of the target and Nakayama.

All small points are integral over the integers at $q=1$. The rows with $2\ell>r$ have independent derivatives at distinct variables $\sigma_{2\ell-r}$ modulo two. The other rows have zero fiber derivatives. For each of the latter take a parameter direction $e_a$ for $a=r+1-2\ell$, giving $k,k-2,\ldots$ down to one or two. By grading the low-row matrix is triangular. Only degree one can contribute to its diagonal and all terms with a factor two vanish in the reduction. The two derivatives of the squared inputs also cancel modulo two. The scalar on the diagonal reduces to
$$
 \langle \sigma_\ell,\sigma_\ell,e_a,[pt]\rangle_1=1.
$$
These degree-one counts are integral, as degree-one maps have trivial stabilizers. The same integrality for off-diagonal entries follows since the total codimension before subtracting curve degree is at most $r-1+k<2r$. For the high rows no big derivative is needed in the reduced determinant, but one must control possible denominators even there. Primary genus-zero invariants of the required order are integral by general translates on a homogeneous target. The boundary has smaller dimension and a smooth map with at least three marked points has trivial stabilizer.

To check the count, lines through a fixed plane $U$ are described by a hyperplane $A\subset U$ and a line $B/U\subset A^\perp/U$. This follows from the rank-one description of lines on the ordinary Grassmannian and the isotropy condition. Put $H=c_1(U/A)$ and $b=c_1((B/U)^*)$. For a variable plane $L$ on this line set $\zeta=c_1((L/A)^*)$. Then $(\zeta+H)(\zeta-b)=0$. Pushing $\sigma_\ell$ and $e_a$ along the line gives $b^{\ell-1}$ and $H^{a-1}$ respectively. For instance the total quotient class is $(1+Ht)/(1-\zeta t)$ and the dual tautological class is $(1+\zeta t)/(1-Ht)$. The evaluation map with three further marks factors through the product of three universal lines over the family and has degree one there. Since $A^\perp/U$ is an extension of $(U/A)^*$ by a trivial bundle of rank $2h$, one has $b^{2h}(b-H)=0$. Hence the integral of $b^{2\ell-2}H^{a-1}$ is one.

This provides a candidate elementary proof of smoothness at the small fiber, a result already covered formally over the generic Novikov field by [Li, Liu, Yu and Zhang, Theorem 1.4](https://arxiv.org/abs/2610.28418v1), with convergence in Theorem 1.2. In rank one of the Picard group one can also use homogeneity on the nonzero Novikov torus. The earlier question was [Perrin and Smirnov, Conjecture 1.7](https://arxiv.org/abs/2112.12436v2).

## Scheme-level divisibility

Let $E(t)=\prod(1+x_i t)$, $P(t)=E(t)E(-t)$, $H(t)=E(t)/P(t)$ and $F=[H]_{<r}$. Write $U$ for the tail of $1/P$ starting in degree $2h+2$ and $T=H-F=[EU]_{\ge r}$. Through degree $2n$ the positive high even coefficients of $FF(-t)$ are those of
$$
 U-2\,\mathrm{even}(TH(-t)).
$$
Here $2r>2n$, and the low polynomial of $1/P$ multiplied by $E$ has degree at most $2h+k=r-1$. BKT sets this expression equal to $(-1)^kq\,\mathrm{even}(t^r H)$. The linear transformation on even $U$ is triangular with diagonal $1$ below $r$ and $-1$ from $r$ on. Its solution is
$$
 U=(-1)^{k+1}q\,\mathrm{even}(t^r E)/P \pmod {t^{2n+1}},
$$
since the proposed $U$ begins at degree at least $r$ and $E H(-t)=1$. Multiplying back by $P$, both polynomial sides have degree at most $2n$. Reversal with $y=t^{-2}$ gives the equivalent divisibility
$$
 \prod_i(y-x_i^2)\mid y^n-(-1)^{k+1}q\sum_{i\ge0}e_{k-1-2i}y^i.
$$
This formulation retains multiplicities at repeated or zero roots. Compare [Gu, Sharpe and Zou, (2.48)–(2.52)](https://arxiv.org/abs/2008.02281v2) for the separated-root comparison.

## Even $k=2d$

Set $A=y^d+e_2y^{d-1}+\cdots+e_{2d}$ and $B=e_1y^{d-1}+\cdots+e_{2d-1}$. At $q=1$ the divisibility becomes $A^2-yB^2\mid y^n+B$. Localize at $e=0$ and let $I$ be the ideal of the coefficients of $B$. Modulo $I^2$, $A^2$ divides $P_0=y^n+B$, so $A$ divides $nP_0-yP_0'=nB-yB'$. Since the latter has degree less than $d$ it vanishes. Thus $I=I^2$ and $I=0$ by Nakayama. In particular the Euler value is zero on the whole factor.

The residual condition $A^2\mid y^n$ has only the origin as closed point. Write $D(t)=1+e_2t+\cdots+e_{2d}t^d$, $D^{-2}=\sum g_i t^i$. It suffices that $g_{n-2d+1},\ldots,g_{n-d}$ vanish. All later ones then vanish by $D(D^{-2})'+2D'D^{-2}=0$. These first $d$ equations are the partial derivatives, up to sign, of $[t^{n-d+1}]D^{-1}$. The isolated weighted homogeneous critical point gives a complete intersection of length $\binom{n-d}{d}$ by the Hilbert series. For $d=2,n=6$ the potential is equivalent to the $D_6$ form by completing the square in the weight-two variable.

A possible next step is to use [Hertling, Manin and Teleman, Theorems 2.6.1 and 2.7](https://arxiv.org/abs/0803.2769v1) on the corresponding local factor and check the precise quasihomogeneity and stable right-equivalence hypotheses in the proof of Perrin–Smirnov Theorem 8.2. The tangent algebra argument alone supplies neither an analytic basis of central indices nor a categorical descent argument.
