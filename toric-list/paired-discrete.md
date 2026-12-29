# A signed Gamma limit from a single unpaired ray

This is an additional calculation for [type D](paired.md#3-coupled-factors). Let $k\ge18$ be even, $d=k+1$, $M=2k+1$, $T=T_k<M$ and $c=c_1(X)$. Use the rays
$$
         e_i,-e_i\ (1\le i\le k),\quad e_0=-\sum e_i,\quad
         v,\ w=e_0-v
$$
where $e_1,\ldots,e_k,v$ is a lattice basis. Denote the divisor of $e_0$ by $i:Z\hookrightarrow X$ and its class by $D$. The index is one. The continuous Gamma line at zero is $[\widehat\Gamma_X]$ by [the spectral argument](paired.md).

**Proposed result.** At the logarithm $\pi i c$ the strictly rightmost eigenvalue is $M$, and the principal line is
$$
        [\widehat\Gamma_X\operatorname{Ch}(V)],\qquad
        V=i_*\mathcal O_Z((c+D)/2).
$$
This sheaf is exceptional. For the series at logarithm zero write $J(t)=t^c\sum_{m\ge0}J_m t^m$. We have the vector estimate
$$
    (m/M)^{d/2+c}m!(-M)^{-m}J_m
      =-\frac{\widehat\Gamma_X\sin(\pi D)}
                    {\pi(2\pi)^{d/2}\sqrt{2^{k-1}(k-4)}}+O(1/m).       \tag{1}
$$
Divisor powers in exponents act by cup product. In the given order of the invariant divisors take the integral two-cycle $\alpha$ with pairings
$$
        (-1,0)\ (k\text{ pairs}),\quad -(k+2),\quad k+1,\ k+1.
$$
These integers satisfy the ray relation and sum to zero, hence $c\cap\alpha=0$. With $H_*$ the log Hessian of the potential at its positive minimum, (1) gives
$$
 \frac{\alpha J_m}{[\mathrm{pt}]J_m}
  =(-M/T)^m (M/T)^{d/2}(k+2)
                 \sqrt{\frac{\det H_*}{2^{k-1}(k-4)}}(1+O(1/m)).        \tag{2}
$$
Thus [discrete Gamma I′](https://arxiv.org/pdf/1508.00719v3#page=9) fails in every sufficiently large degree in the sense that the absolute error diverges, with alternating sign. The predicted value is zero since $\widehat\Gamma_{X,1}=-\gamma c$. This example separates the two limits in an unbounded family with opposite rays spanning a hyperplane.

## 1. The absolute weights

Write the intersections of a degree with the invariant divisors as
$$
      (p_i,n_i)_{1\le i\le k},\ a,\ h,\ h,\qquad p_i-n_i=a+h=b .
$$
We have $m\equiv a\bmod 2$ because $k$ is even. Equivalently $c-D$ is even in the Picard lattice, so the displayed twist is integral.

Use the [toric $J$ formula and reflection](four.md#the-degree-zero-series) with no degree restriction. For $J(e^{\pi i}t)$ continue the logarithm through the upper half-plane, supplying the factors $e^{\pi i c}$ and $(-1)^m$. In estimating the absolute scalar weights before the sine factors, the coordinates scaled by $t$ must satisfy the same linear constraints and their negative labels must belong to a common cone. In particular $h\ge0$, since $v,w$ do not share a cone. The exponential rate in these scaled variables, written with the same letters, is
$$
    \Phi=\sum_{i=1}^k\big(g(p_i)+g(n_i)\big)+g(a)+2g(h),\qquad
    g(x)=x(1-\log|x|),\quad g(0)=0 .
$$
We will show that its unique maximum is $M$ at
$$
                      p_i=n_i=h=1,\qquad a=-1.                      \tag{3}
$$

Here are the cone constraints needed. At most one member of a pair can be negative. At most $k/2$ of the $n_i$ can be negative, since the corresponding coordinates in the height polytope would all equal $-1$ and the sum must be at least $-1$. When $a<0$ at most $k/2-1$ of the $p_i$ can be negative, since their coordinates would be $1$ with the sum equal to $-1$.

Put $x=|b|$. A pair with both entries nonnegative has maximum
$$
      C(x)=\sqrt{x^2+4}-x\,\operatorname{arsinh}(x/2)
$$
by differentiation. The maximizing entries have product one. A pair with one negative has sum of contributions at most
$$
    B(x)=\max_{0\le u\le x} (g(x-u)-g(u)).
$$
For $0\le x<2$ this is $g(x)$ since the derivative in $u$ is $\log(u(x-u))$. For $x\ge2$ it is the larger of $g(x)$ and $x\operatorname{arcosh}(x/2)-\sqrt{x^2-4}$, using the larger critical root. Consequently
$$
             C(x)\le2,\qquad C(x)+B(x)<3 .                        \tag{4}
$$
Indeed $g(x)\le1$ and equality cannot coincide with $C(x)=2$. The sum with the second branch is decreasing from $C(2)<2$ by differentiation. If there are $j$ pairs with one negative, match each to a different nonnegative pair. For $j>0$ the total pair contribution is strictly below $(k-2j)C(x)+3j$.

## 2. Maximizing the rate

**All entries nonnegative.** For positive mirror monomials $q_l$ at the minimum, the tangent bound $g(y_l)\le q_l-y_l\log q_l$ for $y_l\ge0$ sums to $T$ on the ray kernel. In particular the bound is strict against $M$.

**$a\ge0$ with a negative pair entry.** Here $b\ge0$. For $x<2$, $B(x)\le C(x)$ by the nonnegative endpoint, so the preceding all-nonnegative maximum suffices. At $x\ge2$ and $j\ge2$, (4) and $g(a)+2g(h)\le3$ give the strict bound $2k-j+3\le M$. At $j=1$ use $C(x)\le C(2)<3/2$ on the remaining $k-2$ pairs to get a strict bound as well.

**$a=-r<0$, $b=h-r\ge0$.** We have $2g(h)-g(r)\le2$. For $r\le e$ use $g(r)\ge0$, and for $r>e$ use $h\ge r$. Thus (4) suffices when $j\ge1$. For $j=0$ maximize
$$
                   kC(b)+2g(b+r)-g(r)
$$
over $r\ge0$. The endpoint $r=0$ is covered by the all-nonnegative bound. The derivative in $r$ is $\log(r/(b+r)^2)$ and the rate tends to $-\infty$ as $r\to\infty$. An interior maximum must have $0\le b\le1/4$, $h=(1+\sqrt{1-4b})/2$ and $r=h^2$. On this branch the derivative of the value in $b$ is
$$
             -k\operatorname{arsinh}(b/2)-2\log h<0 \quad (b>0)
$$
since $-\log h\le2(1-h)\le4b$ and $\operatorname{arsinh}(b/2)\ge b/\sqrt{4+b^2}$. At zero this gives exactly (3).

**$b<0$.** Now $r=h+x$ and $k-2j\ge2$. The maximum $F(x)$ of $2g(h)-g(h+x)$ on $h\ge0$ occurs at $h=(1+\sqrt{1+4x})/2$ by the derivative $\log((h+x)/h^2)$. Thus $F(0)=1$ and $F'(x)=2\log h$. For $j=0$ we have $h\le1+x$ and $\log(1+x)\le2\operatorname{arsinh}(x/2)$, so $kC(x)+F(x)$ strictly decreases. For $j\ge1$ use
$$
              F(x)+2C(x)<6 .
$$
Indeed it starts at five. Up to one the increase is at most $2\int_0^1\log(1+u)\,du=4\log2-2<1$. Thereafter $h-1/h\le h^2-h=x$, since $h\ge(1+\sqrt5)/2$, so the derivative is nonpositive. Applying (4) gives a strict bound $2(k-2j-2)+3j+6=2k+2-j\le M$. This proves the asserted maximum and uniqueness.

## 3. Evaluating the limit

The linear equations give saturated integral coordinates $p_1,\ldots,p_k,h,r$ near (3), with $n_i=p_i-h+r$. Every integral point in this neighborhood after dilation occurs. To justify this, a nonnegative integral relation among the rays of any smooth complete toric variety is represented by a curve class. On the punctured projective line prescribe the corresponding primitive cocharacters at distinct points, repeated according to their coefficients. Their sum zero gives a rational map to the torus by taking products of linear factors for each character. It extends at each point through the indicated divisor, meeting it transversely in the open orbit by the ray chart. This also applies in $Z$. Indeed every ray other than $e_0$ belongs to the link after projection along $e_0$. For the paired directions this follows by taking the height sum $-1$ and a specified coordinate $\pm1$, which is possible with all other coordinates strictly between $-1$ and $1$ for $k\ge4$. Both horizontal rays meet this facet as well. Smoothness ensures that the projected link rays are primitive, and the invariant divisors restrict with multiplicity one. Project the relation with $a<0$ and all other entries positive to this link and push the resulting class forward. Its missing coordinate $a$ is forced by the original relation.

The compactness, polynomial counting and tail bounds of the [boundary proof](boundary.md#proof) apply with $E=0$. More explicitly, when the negative labels are in a cone the total degree is a positive linear combination of the entries outside a containing maximal cone, which control every entry. The rate on the normalized compact set thus controls the sum by radial scaling. Stirling's bound costs only $O(\log(2+m))$ in the log of the scalar weight and all remaining cohomology factors have at most polynomial growth in $1+\log(2+m+t)$ for $t\ge1$. Therefore everything outside a fixed small neighborhood of (3) has an exponential gap.

In that neighborhood only $a=-r$ is reflected. Its sign combines with $(-1)^m$ to give $-1$. In integer variables the scalar weight there is
$$
         \frac{t^m\Gamma(r)}{(h!)^2\prod p_i!n_i!}.
$$
The additional Gamma ratios, including $t^c$ and excluding $e^{\pi i c}$, tend at (3) to $-\widehat\Gamma_X\sin(\pi D)/\pi$ after removing this scalar weight. This follows termwise from the Gamma ratio asymptotic on positive arguments, with divisor exponents interpreted by their finite jets. In particular all the limiting scaled moduli are one.

The leading Stirling factor at (3) is $(2\pi t)^{-(2k+3)/2}$ times the exponential. The negative Hessian of $\Phi$ has quadratic form
$$
    2\sum_i(dp_i-(dh-dr)/2)^2+\tfrac k2(dh-dr)^2+2dh^2-dr^2 .
$$
It is positive definite with determinant $\mathcal D=2^{k-1}(k-4)$. The lattice Gaussian in the $k+2$ free coordinates supplies $(2\pi t)^{(k+2)/2}/\sqrt{\mathcal D}$. For the limit one may first restrict to distance $L/\sqrt t$ in scaled variables, pass to the Gaussian Riemann sum and then let $L\to\infty$. The remaining local tail is uniformly bounded by a Gaussian tail by strict definiteness. Thus
$$
 \lim_{t\to+\infty} t^{d/2}e^{-Mt}e^{-\pi i c}J(e^{\pi i}t)
       =-\frac{\widehat\Gamma_X\sin(\pi D)}
                      {\pi(2\pi)^{d/2}\sqrt{\mathcal D}} .
$$

The [spectral result](paired.md#5-a-sharp-modulus-transition) makes $-M$ simple and uniquely largest in modulus. The Euler operator at logarithm $\pi i c$ is conjugate to the negative of that at zero by the grading sign, by the dimension constraint. Hence the displayed limit before removing $e^{\pi i c}$ spans the principal line there. The divisor sequence gives
$$
        \operatorname{Ch}(V)=2i e^{\pi i c}\sin(\pi D).
$$
The bundle $\mathcal O_Z(D)$ has no sections. The projected relation (3) is positive on all invariant divisors of $Z$ but pairs to $-1$ with this bundle, excluding any effective representative by torus weights. Higher cohomology vanishes by Kodaira since $D|_Z-K_Z=c|_Z$ is ample. Together with toric vanishing for $\mathcal O_Z$, the local self-Ext calculation for a smooth divisor proves exceptionality.

Finally apply the [signed recurrence](../discrete/limit.md#a-signed-version-used-for-the-bundles) with $\lambda=-M$ to all columns, before any homology evaluation. Its normalized columns converge with error $O(1/m)$. For the unit column Poisson averaging at mean $Mt$ identifies the limit with the last displayed vector limit, proving (1). The rank coefficient satisfies
$$
   m!\,[\mathrm{pt}]J_m=\operatorname{CT} W^m
           =\frac{T^m (T/(2\pi m))^{d/2}}{\sqrt{\det H_*}}(1+O(1/m)).
$$
The constant term identity uses the nonnegative relations already realized above. For the estimate integrate over the torus of radii at the positive minimum. The triangle bound is strict off the positive point since a common phase has order dividing the index one and the rays span the lattice. The logarithm of $W/T$ has zero linear term and quadratic part $-H_* /(2T)$ in angles, in the quadratic form convention. The cubic term integrates to zero against the centered Gaussian, giving the stated error by Taylor expansion with a Gaussian bound. Pairing (1) with $\alpha$ eliminates all cup powers of $c$ and gives (2).
