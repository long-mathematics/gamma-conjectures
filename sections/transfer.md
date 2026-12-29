# Matching the scalar and Gamma rates

Use (2)–(5) in [the statement](README.md) and (10)–(11) in [the ambient calculation](flags.md). The two facts used about the exponent vectors $b_\nu$ are full-dimensionality and containment of zero in the interior of their convex hull. They need not come from a smooth fan.

## A saddle on the positive locus

Set
$$
 F(y,h)=W(y,h)-\sum_j h_j,\quad
 G(y)=\max_{h>0} F(y,h),\quad G_*=\min_y G(y).
$$
The [fixed point and convexity proof](../toric-sections/radius.md#the-real-maximum-over-h) applies verbatim to (4). In detail, the maximizing $u_j(y)$ are determined by
$$
 \log u_j=\log\sum_\nu a_{\nu j}\alpha_\nu
                \exp(b_\nu\cdot y+a_\nu\cdot\log u).
$$
The right side is a contraction with constant $\max_\nu\sum_j a_{\nu j}<1$. The Hessian in $h$ is negative definite by weighted Cauchy–Schwarz and the column condition. The function $G$ has positive definite Hessian since at each $y$ it has the lower support $F(\cdot,u(y))$ with positive definite Hessian. It is coercive by evaluating at $h=\mathbf1$. Write $y_*$ for its minimum point and $u_*=u(y_*)$. We have
$$
 \nabla_y W(y_*,u_*)=0,\qquad
 E(h)-\sum_j h_j \le F(y_*,h)\le G_*= E(u_*)-\sum_j u_{*j}.
$$
All minimizations in $y$ at positive $h$ have positive definite Hessian, so $E$ is smooth there by the implicit function theorem. The two inequalities give a quadratic upper bound $G_*-\delta|h-u_*|^2$ locally for $E(h)-\sum h_j$ and a strict gap off every neighborhood in a bounded box. For the gap up to the boundary, $F(y_*,\cdot)$ extends continuously to the closed orthant. An equal value at any other point would contradict strict maximality on the open segment to $u_*$. The matching local lower bound $G_*-C|h-u_*|^2$ follows from smoothness and stationarity.

## Scalar computation

The bundles cutting out $Y$ are globally generated, as are $\rho$ and $H$ on the ambient product. Hence $-K_Y=\iota^*H$ is generated. By Bertini these Fanos admit smooth anticanonical divisors, and [Mandel, Theorem 1.2](https://arxiv.org/pdf/1903.12014v1#page=2) gives nonnegative regularized scalar coefficients in every class. See also [Johnston, Corollary 5.3](https://arxiv.org/abs/2501.01408v3).

In (2), integrating near $u_*$ gives a contribution comparable to
$$
 t^l t^{-N/2} t^{-l/2} e^{tG_*}=t^{-n/2}e^{tG_*}
$$
by the two quadratic bounds and (11). For the rest of a bounded box one cannot assume (11) uniformly at zero coordinates. Partition into finitely many small boxes of side at most $\epsilon$. The shifted scalar period increases coordinatewise by nefness and nonnegativity. Bound it on each box by its value at the upper corner, where (11) holds, and bound $-\sum h_j$ by its value at the lower corner. For boxes meeting the complement of a fixed small neighborhood, choose the mesh small enough that the upper corners still stay outside a smaller neighborhood and the loss $l\epsilon$ is less than half the corresponding strict gap. The contribution there is exponentially smaller.

For the unbounded tail choose $A'<1$ with $\sum_j\xi_j\cdot\beta\le A'\rho\cdot\beta$ throughout the Mori cone, using ampleness of $H$. If $s=\sum h_j$, then
$$
 P_X(t;\tau+\textstyle\sum\xi_j\log h_j)
 \le P_X(t(1+s)^{A'};\tau)
 \le C\exp(Ct(1+s)^{A'})\qquad(t\ge1).
$$
The last inequality uses (11) at $h=\mathbf1$. After the factor $e^{-ts}$ the tail is exponentially small for $s$ large. Thus
$$
 P_Y(t;\tau_Y)\asymp t^{-n/2}e^{t(G_*-c)}. \tag{12}
$$
This also holds with $l=0$ by the ambient estimate. Since $n>0$ and $P_Y\ge1$, we have $G_*-c>0$. If $P_Y=\sum p_k t^k/k!$ with $p_k\ge0$, then the limsup of $t^{-1}\log P_Y$ is $\limsup p_k^{1/k}$. Majorize by any larger exponential for one direction. For the other retain a single term at $t=k/a$ along a subsequence with $p_k^{1/k}\ge a>0$ and use Stirling. This proves (5) for the actual regularized series, including the subtraction of the scalar shift.

## Gamma computation

Take $\vartheta>\pi/2$ sufficiently close to $\pi/2$ that $A\vartheta<\pi/2$ for $A=\max_\nu\sum_j a_{\nu j}$. For $z>0$ the right side of (10) continues to $|\arg h_j|\le\vartheta$ by holomorphy. On compact subsets of a slightly larger open sector the real part of the phase is bounded below by a positive multiple of $\sum_\nu\alpha_\nu e^{b_\nu\cdot y}$, which grows at least exponentially as $|y|\to\infty$. The left side continues by (8)–(9) of [the transform proof](lefschetz.md). On the original Hankel contours $|h_j|\ge1$, and the lower bound on the real part holds uniformly since $a_{\nu j}\ge0$. The separate factors $e^{h_j/z}$ decay on the tails. Thus Fubini gives
$$
 e^{-c/z}Z_{Y,V_\phi(-z)}
    =\frac1{(2\pi i z)^l}
       \int_{\mathbb R^N}\int_{\mathcal H^l}
                e^{-F(y,h)/z}p_\phi(e^y,h,z)\,dh\,dy. \tag{13}
$$

The [sector proof](../toric-sections/sector.md) applies to (13). We specify why its amplitude and analytic estimates hold here. The uniform complex neighborhood of $y$ for $\log u$ comes from the normalized contraction with weights
$$
 \frac{a_{\nu j}\alpha_\nu e^{b_\nu\cdot y}u(y)^{a_\nu}}{u_j(y)}
$$
in a compact product of closed simplexes. The estimates for $\log G$ there use only (4) and the convex hull condition, as in [the saddle estimates](../toric-sections/radius.md#analytic-estimates-for-later-use). In particular $|\log u(y)|\le C(1+|y|)$ and $G|\nabla\log G|^2$ is comparable to $G-G_*$.

With $h_j=u_j(y)\rho_j$ the phase splits into $G(y)$ and a positive linear combination of
$$
 B_a(\rho)=\rho^a-1-\sum_j a_j(\rho_j-1).
$$
The product paths of [their estimates (10) and (11)](../toric-sections/sector.md) control each such term, with the small imaginary displacement of $y$ at either angular edge. At fixed $y$ the amplitude is entire in the logarithms of the Hankel variables and has at most polynomial growth on the closing arcs used in the deformations. Every contour there has $|\rho_j|$ bounded below by a positive constant. For each monomial of the amplitude we therefore have on all the displaced cycles, including the intermediate ones,
$$
 |e^{b\cdot Y_s}h^a z^k|
    \le C |z|^{-K}e^{C(1+|y|)}\prod_j(1+|\rho_j|)^K
         \qquad(0<|z|\le1).
$$
This is exactly the majorant in [the absolute estimates](../toric-sections/sector.md#absolute-estimates-and-passage-to-infinity), also for negative or nonintegral powers of $h$. The strictly sublinear phase powers permit the contour changes before the $y$ integration. After displacement the cycle remains absolutely controlled beyond both imaginary edges. This gives a polynomial bound after multiplying (13) by $e^{G_*/z}$. It is the continuation of (3) by uniqueness from the positive ray. Formula (5) and the polynomial change of basis in [the pairing argument](lefschetz.md#detecting-the-section) now give (1).
