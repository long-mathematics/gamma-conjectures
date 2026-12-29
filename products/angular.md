# Scalar inequalities for shared rows

This page proves the estimates used in the [modulus proof with zero entries](peripheral.md). Put $d(t)=1-\cos t$ and $E(v)=|v-1|+1-|v|$. In this note $S>0$, $0\le\eta\le\pi$, $0<R<1$ and
$$
 e=E\big((S/R)e^{i\eta}\big),\qquad
 z_m=S\exp\big(m(\cos(\eta/m)-S^{1/m})\big),\qquad 0<z_m\le1 .
$$
The scalar $e$ here lies in $[0,2]$. We write $\exp$ for the exponential throughout.

## Two or more slots

For every integer $m\ge2$ we have
$$
               \min\{m R,1-R\}\, e\le m(1-z_m).                      \tag{19}
$$
For fixed $\eta$, $E(v e^{i\eta})$ is nonincreasing for real $v\ge0$ by the triangle inequality. For $S\ge1$ the quantity $z_m$ decreases in $S$, so we can take $S\le1$. Increasing $R$ up to $1/(m+1)$ if needed, it suffices to prove the estimate for $(1-R)e$ when $R\ge1/(m+1)$.

For $S\le1$ the quantity $m(1-z_m)$ is nondecreasing in real $m\ge1$. Indeed $a_m=-m\log z_m$ equals
$$
 m^2\left(\exp(-x/m)-1+x/m+1-\cos(\eta/m)\right),\qquad x=-\log S.
$$
For the exponential terms use $\big(\exp(-v)-1+v\big)/v^2=\int_0^1(1-t)\exp(-tv)\,dt$. For the trigonometric term use the decreasing sinc function on $[0,\pi/2]$. This proves monotonicity of $a_m$. The expression $m(1-\exp(-a_m/m))$ then increases weakly by concavity.

Set $t=\sqrt S$, $c=\cos(\eta/2)$. For $0<\eta<\pi$ put $u=e/2$. Squaring gives
$$
 d(\eta)=2u(1-(1-u)R/S),\qquad
 (1-R)e=2u+2S-\frac{2S c^2}{1-u}.                                   \tag{20}
$$
In particular $u\ge1-c^2$. The last expression is at most $2(1+S-2tc)$ by the arithmetic-geometric mean inequality. For $t\ge c$ it is decreasing in $u\ge1-c^2$, hence decreasing in $R$, and bounded by its $R\downarrow0$ limit $d(\eta)$. All bounds extend to endpoint angles by continuity.

If $t\le c$,
$$
  z_2=t^2\exp(2(c-t))\le 2tc-t^2 .
$$
Indeed for $v=c-t$ we have $t\le1-v$ and $(1-v)\exp(2v)\le1+v$ by logarithmic differentiation. Thus $2(1-z_2)\ge2(1+S-2tc)$, sufficient for every $m\ge2$.

If $t\ge c$ and $m\ge4$, it suffices to show $4(1-\exp(-4d(\eta/4)))\ge d(\eta)$, since $z_4$ is maximal at $S=1$. Write $x=\cos(\eta/4)$. The function
$$
            4(1-x)+\log(1-2x^2+2x^4)
$$
vanishes at one and has derivative $-4(1-x)(1+2x-2x^3)/(1-2x^2+2x^4)\le0$ on $[0,1]$. This proves the desired estimate.

For $m=2,3$ and $t\ge c$, we have $R\ge1/4$ after the initial reduction. It suffices by the two monotonicities to show $(1-a)E((S/a)e^{i\eta})\le 2(1-z_2)$ at $a=1/4$. Put $v=t-c$, $p=1+2v+2v^2+4v^3/3$. We may replace $z_2$ by its upper bound $t^2/p$. After rearrangement the desired stronger inequality becomes
$$
 (1-a)p\sqrt{(t^2+a)^2-4at^2(t-v)^2}
        \le (t^2(1-a)+a(1+a))p-2at^2 .
$$
The right side is positive as $p\ge1$ and $1-3a>0$. For a short polynomial certificate, take 144 times the right square minus 144 times the left square. Substitute
$$
               t=1/(1+x),\qquad v=ty/(1+y)
$$
and multiply by $(1+x)^{10}(1+y)^8$. Every coefficient is nonnegative, as checked by expansion in [bounds.py](bounds.py). Specifically a monomial $b t^i v^j$ contributes $b\binom{10-i-j}{k}\binom{8-j}{l-j}$ at $x^ky^l$. This covers $0\le v\le t\le1$ by continuity. It proves (19).

## One slot

Write $b_0=1-\exp(-2)>6/7$. We have
$$
             b_0\min\{1/2,1-R\}\,e\le1-z_1,\qquad
             z_1\exp(e-2)\le\max\{R/(R+2),\,\exp(-1)/2\}.             \tag{21}
$$
For $u=e/2$ equation (20) gives $0\le u\le1$, $S\ge R(1-u)$ and
$$
             z_1=S\exp(1-S-2u+2Ru(1-u)/S).
$$
These statements also hold when $u$ is 0 or 1.

For the first bound we can increase $R$ to $1/2$ when smaller, keeping $S,\eta$ fixed. For fixed $u,S$, the last expression for $z_1$ is convex in $R$. Thus
$$
                     z_1\le1-2b_0(1-R)u
$$
need only be proved at $R=1/2$ and at the upper endpoint $\min(1,S/(1-u))$ (use 1 for $u=1$). At endpoint 1 the bound is immediate from $S\exp(1-S)\le1$.

At $S=R(1-u)$, $0<S\le1$ and
$$
 1-z_1=1-S\exp(1-S)\ge (1-S)^2/(1+S).
$$
This follows from $\exp(v)\le(2+v)/(2-v)$ at $v=1-S$ by logarithmic differentiation. For $1/2\le R<1$ the maximum on $0\le S\le R$ of
$$
 2(1-S/R)(1+S)/(1-S)^2
$$
is $(1+R)^2/(4R(1-R))$, by differentiation at $S=(3R-1)/(3-R)$. As $4R/(1+R)^2\ge8/9>b_0$, this gives the required bound. The last strict inequality uses $\exp(1)<3$.

It remains to maximize at $R=1/2$ over $S\ge(1-u)/2$. Besides the endpoint, an interior maximum can occur only at the larger root of $S(1-S)=u(1-u)$, by differentiating the logarithm. When $u\le1/2$ this gives $S=1-u$ and $z_1=1-u$. Otherwise $S=u$ and $z_1=u\exp(2-4u)$. This is convex on $[1/2,1]$ and at each endpoint at most $1-b_0 u$. The case $S\to0$ when allowed has limiting value zero. This proves the first part.

For the second bound keep $u,R$ fixed. At the endpoint $S=R(1-u)$ we have
$$
 z_1\exp(e-2)=R(1-u)\exp(1-(R+2)(1-u))\le R/(R+2).
$$
At an interior maximum $S(1-S)=2Ru(1-u)$ and the expression is $S\exp(-2S)\le\exp(-1)/2$. The limit at infinity is zero. This proves (21).
