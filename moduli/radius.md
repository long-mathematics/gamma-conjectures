# The modulus wall and Property $\mathcal O$

Use the [notation of the real chambers](README.md), with $q_1=1$, $q_2=c>0$. We distinguish a second wall $c_R$ that controls the largest **modulus**, thus also discrete Gamma limits. Put
$$
 g=\gcd(h,B),\qquad m=ph/g,\qquad
 \epsilon=(-1)^{(bh+ab B)/g}.
$$
The index is $g$ since $H,\xi$ are an integral basis. Write $\rho$ for the spectral radius.

## Classification

There is a unique $c_R\in(0,c_*)$ where the largest satellite modulus equals $T$. It satisfies $c_R\ge c_0$.

* For $c>c_R$, the peripheral points are precisely the $g$ common rotations of the positive point. In particular Property $\mathcal O$ holds with $\rho=T$.
* At $c=c_R$, both the positive orbit and a satellite orbit are peripheral. Property $\mathcal O$ fails.
* For $0<c<c_R$, one has $\rho>T$. Property $\mathcal O$ holds exactly in the following cases.
   * $b$ is even.
   * $b$ is odd, $a$ is even, $p=1$ and $h$ divides $B$.

In these last two cases $c_R=c_0$. In every other case $c_R>c_0$. The assertions about Property $\mathcal O$ are for the specified small product. At $c=1$ this is [the usual definition](https://arxiv.org/pdf/1404.6407v4#page=17). Compare the two families treated by [GHIKLS, Theorems 1.1 and A.9](https://arxiv.org/pdf/2405.16979v4#page=46).

## A strict modulus bound

Along a fixed ray in $q_2$ we have $|du/d\log c|=|y|\le y_+$, as proved in the [basic comparison](README.md#the-basic-comparison), also for any fixed unit phase of $q_1$. Equality requires the whole triple to be a common rotation of the positive triple. For positive $q_1,q_2$ those rotations are precisely by the $g$th roots of unity. They remain reduced for all $c>0$. Thus, outside this orbit, $|u|-T$ decreases strictly, by integration and the triangle inequality. Each branch starting at zero in critical value is strictly inside the circle unless it is one of these rotations. The maximum difference on the remaining points is positive near zero since the satellites have a common nonzero limiting modulus. At $c_*$ it is negative by the [collision estimate](README.md#locating-the-wall). This proves the unique crossing, including strict domination of all other points after it. Multiplicities count at a tie. If the spectral radius itself is a simple positive eigenvalue and every peripheral value is among its $g$ rotations, all these values are simple by the rotation symmetry. Hence any additional peripheral point violates Property $\mathcal O$, including when values coincide.

## Which satellite has largest modulus?

At $c<c_*$ all satellites use the same analytic function $U$ and the same $s=|w|<s_*$ in (3). The phases $\eta=w/s$ are exactly the solutions
$$
 \eta^m=\epsilon,
$$
each occurring for $g$ choices of $\lambda$ differing by common $g$th roots of unity. This follows by raising the equation for $w^p$ to $h/g$ and counting the image of the $B$th power on the $h$ choices of $\lambda$.

For $0<\arg w<\pi$, one has $\operatorname{Im}v>0$. This holds near zero and a real $v$ in the inversion disk would give a real $w$. Since $U=(1-v)^L(h+B a v)$, there is no zero in this open half-disk. Hence
$$
 \frac{d\log |U|}{d\arg w}
 =-\operatorname{Im}\frac{p a v}{h+B a v}<0.
$$
Thus only the phases closest to $1$ maximize the modulus. A scalar equation for $c_R$ is
$$
 T(c)=a^{ab/h}|U(s e^{i\varphi})|,\qquad
 s=\left(\frac{c}{a^B a^{abB/h}}\right)^{1/p},
 \qquad
 \varphi=\begin{cases}0&\epsilon=1,\\ \pi/m&\epsilon=-1.\end{cases}
$$

If $\epsilon=1$, the maximizing phase is positive, $U(s)>0$, and a positive satellite value occurs exactly when $\lambda>0$ is allowed there, equivalently $b$ is even. If $\epsilon=-1$ and $m=1$, then $p=1$ and $h\mid B$. Here $U(-s)>0$, since $Ba v_*/h=a/N<1$. A positive satellite occurs if and only if $ab$ is even, which in this case requires $a$ even and $b$ odd. In either single-phase case a positive maximum gives precisely its $g$ distinct rotations.

When $\epsilon=-1$ and $m>1$ there are $2g$ maximizing points. We prove below that all their values are distinct and nonreal. Thus in every case not giving Property $\mathcal O$ below $c_R$, no maximizing satellite is positive real. This proves the comparison with $c_0$, including strict inequality when appropriate.

## Separation of the two maximizing phases

Let $0<\varphi\le\pi/m$, $m>1$ and $w=s e^{i\varphi}$. We claim
$$
 0<\arg U(w)<(p/B)\varphi\le\pi/h .
$$
In fact $\operatorname{Im}(y/\lambda)>0$. For fixed $s$ the argument increases from $0$ to $\pi$ on the upper semicircle by the derivative argument in [the chamber proof](README.md#below-the-wall), valid for all $p$. Radial integration of $wU'=p y/\lambda$ gives $\operatorname{Im}U>0$. For the upper bound, write $A=Ba/h$. The argument derivative is
$$
 \frac{d\arg U}{d\varphi}
 =\frac{p}{B}\left(1-\operatorname{Re}\frac1{1+A v}\right).
$$
We check $\operatorname{Re}(1+A v)>0$. It suffices to consider $\operatorname{Re}v\le0$, when $|v|\le s_*$ since $|1-v|\ge1$. We have
$$
 K s_*=(K/(1+K))^{K+1}<1/\exp(1),\qquad
 A=(pK-b)/b .
$$
For $p\le2$ this gives $A|v|<2/\exp(1)<1$. For $p\ge3$, we would have $\varphi\le\pi/3$ and
$$
 0\le\arg v-\varphi=K|\arg(1-v)|\le K|v|<1/\exp(1)<\pi/6,
$$
a contradiction. The argument equality uses continuity from $s=0$. Integration proves the claim.

All $\lambda$ have argument in $(\pi/h)\mathbb Z$. The argument bound and conjugation exclude a real value and also exclude coincidence between the two sets of $g$ values, since the difference of the two $U$ arguments is strictly between zero and $2\pi/h$. Within either set separation is automatic. At $c_R$ none of these nonreal values can agree with a rotation of $T$, as rotating back would give a positive satellite.
