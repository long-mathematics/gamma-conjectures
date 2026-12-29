# Split projective bundles with any number of distinct degrees

29 December 2026. Proposed proof developed with AI assistance. Independent review is pending.

Use the quotient convention and write
$$
 X=\mathbb P_{\mathbb P^{N-1}}\left(\bigoplus_{j=0}^m\mathcal O(a_j)^{b_j}\right),
 \quad 0=a_0<a_1<\cdots<a_m,\quad b_j\ge1,\quad m\ge1,
$$
$$
 B=\sum b_j,\qquad h=N-\sum a_jb_j>0,\qquad
 H=c_1(\mathcal O_{\rm base}(1)),\quad \xi=c_1(\mathcal O_X(1)),\quad Z_j=\xi-a_jH.
$$
Thus $c_1(X)=hH+B\xi$. Set $g=\gcd(h,B)$ and use coordinates on the logarithmic cover in the basis $H,\xi$. With positive parameters and real logarithms set $c=q_2/q_1^{B/h}$. In the comparisons we put $q_1=1,q_2=c$, dividing eigenvalues by $q_1^{1/h}$. The principal line is unchanged under this scaling by [GHIKLS, Corollary 6.11](https://arxiv.org/pdf/2405.16979v4#page=30).

## Two thresholds

For every such bundle there are numbers $0\le c_0\le c_R<\infty$, with $c_R>0$.

1. The region of [Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30) on the real cover, where the simple rightmost eigenvalue exists and the principal line is the Gamma line, is exactly $c>c_0$. At a positive $c_0$ simplicity or strict maximality fails. For $0<c<c_0$ every principal class, if defined, has rank zero.
2. The conifold value $T$ is the spectral radius with just its $g$ simple rotations on the outer circle exactly for $c>c_R$. At $c_R$ it is still the radius, with further points counted with multiplicity. For smaller $c$ the radius exceeds $T$.
3. If $m\ge2$ then $c_0>0$. For $m=1$ it vanishes precisely when $a_1 b_1$ is odd and $h\le2$, by the [two-degree proof](README.md#locating-the-wall).

The thresholds are the unique respective last ties with $T$, and can be found by univariate root isolation and bisection. An explicit polynomial is given below. The [absolute series estimate](envelope.md) gives a finite upper bound for both. For even $b_j$ at all positive degrees it gives all the chambers below the thresholds as well, with the corresponding exceptional sheaves.

## Equations

The [toric mirror description in GHIKLS, §7.3](https://arxiv.org/pdf/2405.16979v4#page=37) identifies the points and local lengths for small quantum multiplication with those of
$$
 x^N=q_1\prod_j(y-a_j x)^{a_j b_j},\qquad
 \prod_j(y-a_j x)^{b_j}=q_2,\qquad u=h x+B y. \tag{1}
$$
Indeed the two rows of the divisor matrix have columns $(1,0)$ with multiplicity $N$ and $(-a_j,1)$ with multiplicity $b_j$. Critical monomial values are the linear combination with multipliers $x,y$. All factors are nonzero, and the potential has value $u$. The point with real $x_+>0$, $y_+>a_m x_+$ has value $T=h x_++B y_+$. It is unique and reduced by the increasing equation below. This is the conifold point. Equivalently, the scalar series consists of nonnegative terms with $e\ge a_m d$ in the [series calculation](envelope.md). The same critical equations on this cone give the scalar exponential rate $T$.

Put $v=y/x$ and define
$$
 P(v)=\prod_j(v-a_j)^{a_j b_j},\quad L(v)=\prod_j(v-a_j)^{b_j},\quad
 F(v)=P(v)^{B/g}L(v)^{h/g}.
$$
Then
$$
 F(v)=q_2^{h/g}/q_1^{B/g},\qquad
 x^h=q_1P(v),\qquad x^B=q_2/L(v). \tag{2}
$$
Every root admits exactly $g$ choices of $x$ by Bézout. Locally the two power relations are equivalent to the eliminant and one equation for $x^g$ with invertible right side, by a unimodular change of the two monomials. Thus root multiplicity gives the local length, and $\deg(F)g=NB$. Away from the $a_j$, $F'/F$ has exactly one zero in each bounded gap, real and simple by strict decrease there and the polynomial degree count. There are only finitely many positive branch parameters. On compact subintervals of $c>0$ there is no escape.

On any smooth branch of (1) differentiation gives
$$
 du=x\,d\log q_1+y\,d\log q_2. \tag{3}
$$
Indeed multiplying the two logarithmic equations by $x,y$ and adding gives $N\,dx+\sum b_j(dy-a_jdx)$. Branches at a multiple root have the same derivative formula along a radial parameter, with one-sided derivatives obtained by integrating the continuous limits on each side.

## Crossing the conifold value

The key comparison is needed **only at a tie**. Suppose that $\operatorname{Re}u=T$. If $\operatorname{Re}y\ge y_+$ then $\operatorname{Re}x\le x_+$. Hence for all $j$
$$
 |y-a_j x|\ \ge\ \operatorname{Re}(y-a_jx)\ \ge\ y_+-a_jx_+>0.
$$
The second equation of (1) forces equality throughout. The factors for $j=0,m$ then give $(x,y)=(x_+,y_+)$. Thus every other branch meeting this vertical line crosses strictly to the left as $\log c$ increases, by (3).

If $|u|=T$, rotate $x,y$ by $T/u$ before the same argument. Equality in the derivative comparison now requires a common rotation of the positive pair. For the original positive parameters these rotations have angle in $(2\pi/g)\mathbb Z$, and they are reduced for every $c$. Otherwise
$$
 \frac{d}{d\log c}(|u|-T)=\operatorname{Re}(\bar u y/|u|)-y_+<0
$$
at the tie.

Consequently the maximum of $\operatorname{Re}u-T$ over points other than the positive one has at most one zero, with positive sign before it and negative sign after. The same holds for the maximum of $|u|-T$ outside the positive orbit. Indeed each maximum is continuous, and at a zero all branches attaining it have strictly negative one-sided derivatives on both sides. Branch labels may be chosen separately on each side of a collision. The excluded points are always simple. A positive difference for real parts implies a positive difference for moduli.

For large $c$ both maxima are negative by the [large-parameter bound](envelope.md#ends-and-order). As $c\downarrow0$ there are branches tending to $x^h=P(0)\ne0$ and $y=0$, where factors with exponent zero are omitted. Hence the modulus maximum is positive near zero. To check the real parts for $m\ge2$, fix $0<j<m$ and let $v\to a_j$. Then
$$
 x^{h+B a_j}=c^{a_j}\prod_{i\ne j}(v-a_i)^{(a_i-a_j)b_i}.
$$
Every choice of the leading root occurs. In detail set $l=h+B a_j$, $x=c^{a_j/l}w$ and $v=a_j+c^{h/(b_j l)}z$. The displayed equation and the second equation of (1) reduce at zero to a nonzero constant for $w^l$ and then a nonzero constant for $w^Bz^{b_j}$. Their Jacobian is invertible, so they lift, and together imply (1). The same reasoning works at $j=0,m$. Since $l\ge4$, some leading root has positive real part. Its order in $u$ is $a_j/(h+B a_j)$, strictly less than the order $a_m/(h+B a_m)$ of $T$. This proves the required initial sign.

Finally [GHIKLS, Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=40) identifies the Gamma line when the positive point is simple rightmost. Below the first wall the scalar rank series has exponential rate at most $T$, strictly smaller than the rightmost real part. Thus the [principal limit](https://arxiv.org/pdf/2405.16979v4#page=30) has rank zero whenever it exists. This proves the statements on the real cover. The second threshold refers to the **conifold** orbit. Property $\mathcal O$ can also hold with a different positive eigenvalue.
