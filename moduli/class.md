# The exceptional sheaf below the wall

We use the [notation and spectral result](README.md). Assume $b$ even, or $b$ odd with $p=1$ and $a$ even. The aim is to compute $[A_X]$ throughout $0<c<c_0$. We may put $q_1=1$ using [GHIKLS, Corollary 6.11](https://arxiv.org/pdf/2405.16979v4#page=30).

## An auxiliary ray

Take small $c>0$ and $q_2=(-1)^b c$, with logarithm $\log c+i\theta$ where $\theta=0$ for even $b$ and $\theta=\pi$ for odd $b$. For this choice there is a positive $(x,y)$ satellite with $z=y-ax<0$. It is simple rightmost. Indeed in (3) we may take $\lambda>0,w>0$ since $ab$ is even, and the strictly positive constant and linear coefficients of $U$ give strict maximality among satellites. Other values approach zero.

For odd $b$ the path of logarithms from $\log c+i\pi$ to $\log c$ remains in SR for sufficiently small $c$. In this case $p=1$, so the value $h\lambda$ for positive $\lambda$ has only one branch. Its limiting real-part gap from the other groups, including the zero group, is strictly positive and the convergence is uniform in the angle by (2)–(3).

The projective principal class is locally constant on SR in the space of logarithms. This follows from [Hu–Ke–Li–Su, Lemma 3.6 and the proof of Theorem 3.7](https://arxiv.org/pdf/2606.07418v1#page=14). Locally normalize the simple rightmost idempotent. Their lemma gives one fixed flat section generating the varying principal spaces in the flat trivialization. Equivalently, in the toric case use the locally constant thimble class in [GHIKLS, Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=40). Thus the answer on the auxiliary ray suffices, by the angular path just described and the entire positive interval $0<c<c_0$ of SR.

## The series and its sign

Write $Z=\xi-aH$. Use $t>0$ tending to infinity. By [Givental, Theorem 0.1 and toric example (a)](https://arxiv.org/pdf/alg-geom/9701016v2#page=5), the $J$-function at $\tau+c_1\log t$, with $\tau=(\log c+i\theta)\xi$, and $z_{\rm conn}=1$, is
$$
 e^{\tau} t^{hH+B\xi}\widehat\Gamma_X
 \sum_{d,e\ge0}\frac{ (q_2)^e t^{h d+B e} }
 {\Gamma(1+d+H)^N\Gamma(1+e+\xi)^p\Gamma(1+e-ad+Z)^b}. \tag{4}
$$
The exterior factor uses $\widehat\Gamma_X=\Gamma(1+H)^N\Gamma(1+\xi)^p\Gamma(1+Z)^b$ by the Euler sequences. Reciprocal Gamma is evaluated as an entire function of a nilpotent perturbation. The effective degrees are precisely $d,e\ge0$. The nef generators are $H,\xi$, dual to a base line in $F$ and a fiber line. There is no scalar degree-one correction since $h d+B e=1$ would require $d=1,e=0,h=1$, and then the factor at $Z$ has zero scalar part. The expansion is convergent by the factorial estimates below.

For $m=ad-e>0$, reflection changes the last reciprocal Gamma power to
$$
 (-1)^{b(m+1)}(\sin(\pi Z)/\pi)^b\,\Gamma(m-Z)^b .
$$
The combination with the phase of $q_2^e$ is exactly $(-1)^b$, because $ab$ is even. Define a positive scalar weight on this region by
$$
 W_{d,e}=
 \frac{c^e t^{hd+Be}\Gamma(m)^b}{(d!)^N(e!)^p}.
$$
The sign is constant even when $b$ is odd. This is the purpose of the auxiliary ray.

## Where the weight concentrates

Use $s=d/t,\ r=e/t,\ l=as-r$ and $g(x)=x(\log x-1)$ extended by $g(0)=0$. Uniformly up to the edges, Stirling gives
$$
 \log W_{d,e}=t f(s,r)+O(\log(2+d+e)),\qquad
 f(s,r)=r\log c-Ng(s)-p g(r)+b g(l) \quad(l\ge0). \tag{5}
$$
On $l\le0$ the positive scalar weight using the absolute value $c$ in (4) has the analogous expression with $-b g(-l)$ in place of $b g(l)$. Denote that function by $f_+$. In both regions the $\log t$ terms cancel. All cohomology factors after the scalar weights are removed have norm at most a fixed power of $1+\log(2+d+e+t)$ for $t\ge1$ and fixed $c$, by the finite expansions of the logarithmic Gamma derivatives at positive integers. The common sine power is kept outside for $l>0$.

The maximum of $f_+$ is $T(c)$ from the positive triple of (1). Indeed the function is strictly concave, and the two derivative equations at that triple give $s^N=(r-as)^{ab}$ and $r^p(r-as)^b=c$. Substitution gives $h s+B r$. This includes an upper bound on the common edge $l=0$.

For small $c$ the maximum of $f$ is unique, interior and at the positive satellite $(x,y)$ of the auxiliary ray. Here are details of the maximization.

1. Both functions tend uniformly to $-\infty$ as $s+r\to\infty$ for $0<c\le1$. In radial coordinates $R=s+r$, the leading term is $-(h s+B r)\log R$ with an error bounded above by $O(R)$, uniformly in the direction. In particular the part with $R$ sufficiently large is bounded above by $-R$.
2. On $r=0$ the unique maximum of $f$ is $h\lambda$ at $s=\lambda=a^{ab/h}$. As $c\downarrow0$, every maximizer must approach $(\lambda,0)$ since $r\log c\to-\infty$ off that edge and the other terms are continuous on compact sets. More explicitly, any limit has $r=0$ and the sum of the continuous terms at that limit is at least $h\lambda$.
3. At this edge near $\lambda$ the inward derivative in $r$ is positive infinite. The maximizing point is therefore interior for small $c$, and
$$
 s^N=(as-r)^{ab},\qquad r^p(as-r)^b=c.
$$
These equations near $(\lambda,0)$ are precisely the positive local satellite in (3). There is a unique such solution by inversion at $v=0$ with positive $w$. Its value is $f(x,y)=h x+B y$, tending to $h\lambda>0$ while $T(c)\to0$.

Fix such a small $c$ now. The sum of the $W_{d,e}$ has exponential rate $f(x,y)$ per unit $t$, by rounding $(tx,ty)$ to the nearest lattice point for a lower bound and (5) for an upper bound. Outside any fixed neighborhood of $(x,y)$ in the scaled variables there is an exponential gap. This remains so with the cohomology norm factors above. On a compact set there are $O(t^2)$ terms and on a sufficiently large tail the estimate $-R$ sums a polynomial times $e^{-(d+e)}$. Thus the entire $l\le0$ contribution is also negligible relative to this sum.

## The limit

On a compact interior neighborhood of $(x,y)$ the Gamma quotients after division by $W_{d,e}$, together with $e^\tau t^{hH+B\xi}$, converge uniformly to
$$
 e^{\tau} s^{-NH} r^{-p\xi}(as-r)^{-bZ}.
$$
Here the sine power and sign are still outside. For instance $\Gamma(m-Z)/\Gamma(m)=m^{-Z}(1+O(1/m))$ in the cohomology algebra by Stirling on a small complex disk and Cauchy estimates for the finitely many derivatives. The powers of $t$ cancel by the definitions of $h,B,Z$. At $(x,y)$ the limit is $e^{i\theta\xi}$ by the two stationary equations. Shrinking the neighborhood and using concentration, we obtain
$$
 \lim_{t\to\infty}\frac{J_X(\tau+c_1\log t,1)}
 {\sum_{ad>e} W_{d,e}}
 =
 (-1)^b\widehat\Gamma_X e^{i\theta\xi}(\sin(\pi Z)/\pi)^b .
$$
This class is nonzero, since the leading factor $Z^b$ represents $F$ with multiplicity one. If $b$ is odd then $p=1$, so $\xi Z^b=0$ by restriction to $F$. Hence the exponential $e^{i\theta\xi}$ can be dropped in both cases. By [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) the projectivized limit is the principal line.

## Object and Euler norm

The subbundle $F$ is the regular zero locus of the $b$ maps from the positive summands to the tautological quotient. Its normal bundle is $\mathcal O_F(-a,1)^{\oplus b}$. By the Koszul resolution, with $\operatorname{Ch}$ denoting the modified Chern character,
$$
 \operatorname{Ch}(V)=
 e^{2\pi i(-abH/2+\lfloor b/2\rfloor\xi)}(1-e^{-2\pi i Z})^b
 =(2i\sin(\pi Z))^b.
$$
For odd $b$ use $\xi Z^b=0$ once more. Thus this object gives exactly the required line. The local Ext sheaves for its self-pairing are the exterior powers of the normal bundle pushed forward from $F$. Each positive power has zero cohomology in every degree, since $-N<-aj<0$ for $1\le j\le b$. The zeroth power contributes $\mathbb C$ in degree zero only. This proves exceptionality and $\chi(V,V)=1$.
