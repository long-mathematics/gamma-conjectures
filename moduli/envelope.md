# A sharp bound over the parameter phases

Use the [split bundle and notation](split.md). Fix $|q_1|=1$, $|q_2|=c>0$. For $0\le k\le m$ set
$$
 A_k=\sum_{j>k}a_j b_j,\qquad D_k=\sum_{j>k} b_j,\qquad a_{m+1}=+\infty.
$$
On $a_k<v<a_{k+1}$ use
$$
 X(v)=\prod_j|v-a_j|^{a_j b_j/h},\quad
 Q(v)=\prod_j|v-a_j|^{b_j(h+B a_j)/h},\quad
 U(v)=(h+Bv)X(v).
$$
Take the increasing solution of $Q(v)=c$ in each interval if it exists. A solution at a critical point of $Q$ is excluded. Write $M$ for the maximum of $U$ over this list and call the indices attaining it winners.

**Spectral bound.** All eigenvalues satisfy $|u|\le M$. The exact list at equality consists of one reduced point for each winning $k$ and each unit $\zeta$ satisfying
$$
 q_1=(-1)^{A_k}\zeta^h,\qquad q_2/c=(-1)^{D_k}\zeta^B. \tag{4}
$$
The point is $(x,y)=\zeta(X(v),vX(v))$ and $u=\zeta M$. Count all points even if their values coincide.

**Principal class.** Suppose exactly one winning index satisfies (4) with $\zeta=1$. Then $M$ is simple rightmost. For logarithms $\tau=\log q_1 H+\log q_2\,\xi$ define the integral divisor
$$
 L_k=\frac{\operatorname{Im}\tau}{2\pi}+\tfrac12(D_k\xi-A_kH).
$$
Let $i_k:F_k\hookrightarrow X$ be the subbundle of quotients of the sum with $j\le k$. The principal line is represented by
$$
 \widehat\Gamma_X\operatorname{Ch}(i_{k*}\mathcal O_{F_k}(L_k)).
 \tag{5}
$$
The sheaf is exceptional. If there is a tie at $\zeta=1$, simplicity fails. In the absence of any match at $\zeta=1$ the bound alone need not decide SR.

In particular, for $b_1,\ldots,b_m$ **even** and $q_1=1,q_2=c$ every winner matches with $\zeta=1$. A unique winner gives Property $\mathcal O$ and (5), with $L_k=(D_k\xi-A_kH)/2$ on the real lift. At ties both Property $\mathcal O$ and SR fail. The two thresholds of [the real chamber](split.md) coincide, and are the last change of winner. The first multiplicity $b_0$ is unrestricted.

## Real maximization

For $s,r\ge0$ let $f(w)=w(\log|w|-1)$ with $f(0)=0$, and set
$$
 \Phi(s,r)=r\log c-Nf(s)-\sum b_j f(r-a_j s).
$$
Uniformly at infinity this equals $-(hs+Br)\log(s+r)+O(s+r)$. It is positive somewhere by scaling towards the origin. Maxima cannot occur on $s=0,r>0$ since the inward derivative is positive infinite. On $r=a_j s$ with $s>0$ the increasing $r$ derivative is positive infinite. This also handles $r=0$.

On the ray $(s,r)=(s,vs)$ the function is strictly concave in $s>0$, with unique maximum at
$$
 s_c(v)=X(v)(c/Q(v))^{v/(h+Bv)}.
$$
The maximum on this ray is $(h+Bv)s_c(v)$, and its derivative in $v$ is
$$
 s_c(v)\,\partial_r\Phi(s_c(v),vs_c(v))
 =s_c(v)\frac{h}{h+Bv}\log\frac{c}{Q(v)}.
$$
These formulas follow by radial differentiation. The logarithmic derivative of $Q$ decreases strictly from positive infinity to negative infinity on each bounded gap, and is positive on the last interval. Only the indicated increasing solutions can maximize on the quadrant. A critical solution on a bounded gap has positive derivative of the ray maximum on both sides. At an increasing solution the full Hessian of $\Phi$ is negative definite, by strict radial concavity and the negative second derivative of the ray maximum. This proves $\max\Phi=M$ and gives all maximizers.

## Why complex eigenvalues obey the bound

Maximize $|u|$ over both parameter phases and all points in (1) of [the chamber proof](split.md#equations). The set is compact by the eliminant, and the maximum is positive. At a reduced maximum differentiating in $\arg q_2$ gives $\operatorname{Im}(y/u)=0$ by (3), so $v$ is real. At a multiple point $F'(v)=0$ already forces $v$ real. For $v>0$, $|x|=X(v)$, $Q(v)=c$ and $|u|=\Phi(X(v),vX(v))$. Equality therefore forces a winner.

It remains to exclude $v<0$. Extend $Q,X$ there by the absolute-value formulas. Then $Q(-s)$ increases from zero to infinity for $s>0$. If $h+Bv\ge0$, the real value $(h+Bv)X(v)$ strictly decreases as $c$ increases on this branch. Indeed (3) applies at fixed phases chosen for $x=X(v)$ and $y=vX(v)$, and its derivative is $y<0$. Thus the modulus is strictly below $hX(0)=\Phi(X(0),0)$, with $X(0)$ defined by continuity. If $h+Bv<0$, then
$$
 |u|< B|y| < Bc^{1/B}< T,
$$
since all $|y-a_jx|\ge|y|$ with some strict and all $0<y_+-a_jx_+\le y_+$ with some strict. The last interval always contributes $T$ to the list.

Conversely each winner gives a point by direct substitution with (4), for example at $\zeta=1$ and the indicated signs. Thus the maximum over the two phase circles is precisely $M$. Every point of modulus $M$ is a global maximum on these circles, hence comes from the argument just given. The increasing test implies $F'(v)\ne0$, proving reducedness.

## Ends and order

As $c\downarrow0$ the first increasing solution tends to $0$ and $U$ tends to $h X(0)>0$. Every other one tends to an $a_j>0$ and its value tends to zero. For $c$ larger than the maxima of $Q$ on the bounded gaps only the last solution remains. This proves the large-parameter claim used in [the crossing argument](split.md#crossing-the-conifold-value), independently of that argument.

As $\log c$ increases, the winners progress in increasing order of $k$, possibly skipping intervals. Indeed the maximum of $\Phi$ varies continuously, since the maximizing set stays in a compact set locally in $c$. A winning branch is interior, nondegenerate and persists locally. At equal heights $U$, the derivatives of two such heights are
$$
 \frac{dU}{d\log c}=\frac{vU}{h+Bv}.
$$
Thus the larger slope wins just to the right, and the smaller just to the left. No branch can end as a winner at a critical point of $Q$. Equivalently, any two branches on their common existence interval can tie at most once, always in the indicated direction. There are at most $m$ changes.

## Series and phase cancellation

Write $n=N+B-2$ for the dimension. As in [the two-degree calculation](class.md#the-series-and-its-sign), the toric mirror theorem gives
$$
 J(t)=e^\tau t^{hH+B\xi}\widehat\Gamma_X
 \sum_{d,e\ge0}
 \frac{q_1^d q_2^e t^{hd+Be}}
 {\Gamma(1+d+H)^N\prod_j\Gamma(1+e-a_jd+Z_j)^{b_j}} . \tag{6}
$$
Here $t>0$ and the argument of $J_X$ is $(\tau+c_1\log t,1)$. The nef generators are dual to a line on a trivial quotient section and a fiber line. A possible degree-one correction at $d=1,e=0$ has zero scalar part from the negative factors. In the region $a_kd<e<a_{k+1}d$ reflect each negative factor, obtaining for $l=a_jd-e>0$
$$
 \Gamma(1-l+Z_j)^{-b_j}
 =(-1)^{(l+1)b_j}(\sin(\pi Z_j)/\pi)^{b_j}\Gamma(l-Z_j)^{b_j}.
$$
After extracting $(-1)^{D_k}$ the remaining phase on the lattice is the character
$$
 \chi_k(d,e)=\big((-1)^{A_k}q_1\big)^d\big((-1)^{D_k}q_2/c\big)^e.
$$

For clarity, define the positive scalar weight by taking absolute parameter values, setting the cohomology variables to zero **after** removing the sine factors and signs, and ignoring the exterior cohomology factors. On a wall use the original reciprocal Gamma for index zero. The log of this weight is
$$
 t\Phi(d/t,e/t)+O(\log(2+d+e))
$$
uniformly by Stirling. The remaining cohomology factors have at most polynomial growth in $1+\log(2+d+e+t)$ for $t\ge1$, by the logarithmic derivatives of Gamma at positive integers. Thus the complement of small neighborhoods of the winning saddles is exponentially negligible on the scale $e^{tM}$. On a compact scaled set there are $O(t^2)$ lattice points, and at infinity the bound $\Phi(s,r)\le-(s+r)$ sums a polynomial times $e^{-(d+e)}$.

In such a neighborhood with $(s,r)=(d/t,e/t)$, the weight is uniformly
$$
 (2\pi)^{D_k}(2\pi t)^{-(N+B)/2}e^{t\Phi(s,r)}
 s^{-N/2}\prod_j |r-a_js|^{-b_j/2}(1+O(t^{-1})).
$$
For a reflected factor the scalar Stirling formula uses $\Gamma(l)$, explaining the same power $-b_j/2$ for negative indices and the extra factor $(2\pi)^{b_j}$ from the numerator in place of a reciprocal Gamma. The remaining smooth factor, apart from the constant sign, character, Gamma class and sine factors, tends uniformly to
$$
 e^\tau s^{-NH}\prod_j |r-a_js|^{-b_j Z_j}.
$$
This uses the Gamma quotient estimates on nilpotents from [the earlier proof](class.md#the-limit). At the saddle it equals $e^{i\operatorname{Im}\tau}$ by the stationary equations.

On centering at a saddle and scaling the lattice by $1/\sqrt t$, multiplication by $t^{n/2}e^{-tM}$ leaves a Gaussian Riemann sum with area element $1/t$. Negative definite Hessian gives an integrable Gaussian bound on that neighborhood, by shrinking it first. On fixed scaled boxes the smooth factors converge uniformly. A nontrivial character gives zero limit, since translating the sum by one lattice step with character value different from one changes the smooth Gaussian sum by $o(1)$ in absolute difference of weights, while multiplying the character by a fixed number different from one. This follows first on a fixed box by uniform continuity and then by the Gaussian tail bound. A trivial character gives a strictly positive scalar multiple of
$$
 (-1)^{D_k}\widehat\Gamma_X e^{i\operatorname{Im}\tau}
 \prod_{j>k}(\sin(\pi Z_j)/\pi)^{b_j}.
$$
Consequently a single match at $\zeta=1$ gives this line by [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). The leading product of the $Z_j$ represents the nonempty subbundle $F_k$ with multiplicity one. In particular the limit is nonzero.

## Exceptional objects

The defining equations for $F_k$ are the maps from each omitted summand to the tautological quotient. By Koszul,
$$
 \operatorname{Ch}(i_{k*}\mathcal O_{F_k}(L_k))
 =e^{2\pi i L_k}\prod_{j>k}(1-e^{-2\pi i Z_j})^{b_j}
 =e^{i\operatorname{Im}\tau}\prod_{j>k}(2i\sin(\pi Z_j))^{b_j}.
$$
This proves (5). The local self-Ext sheaves are the exterior powers of the normal bundle, pushed forward from $F_k$. In power $p>0$ each summand is $\mathcal O_{F_k}(-w,p)$ with $w$ the sum of the degrees of $p$ omitted summands counted with their available copies. Projection to the base yields the $p$th symmetric power of the retained sum twisted by $-w$, with zero higher images. All its line bundle degrees are strictly negative since $w>p a_k$, and at least $-w>-N$. Thus every summand is acyclic. Power zero contributes just the constants in degree zero, proving exceptionality.
