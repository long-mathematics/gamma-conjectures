# The discrete Gamma criterion in this family

Use [the two-summand bundles](README.md) and their [modulus wall](radius.md). Put $q_1=1$, $q_2=c>0$ with real logarithms $\tau$. Write
$$
 J(t)=J_X(\tau+c_1\log t,1)=t^R\sum_{k\ge0}J_k t^k,\qquad
 G_k=[\mathrm{pt}]J_k,\qquad R=c_1\cup.
$$
The following is a proposed criterion for the limit at the specified real parameter. At $c=1$ it tests [Galkin–Iritani, Conjecture 3.11](https://arxiv.org/pdf/1508.00719v3#page=9) itself. The index is $g=\gcd(h,B)$.

* The predicted limit $\alpha J_k/G_k\to\alpha\widehat\Gamma_X$ for **every** $\alpha R=0$, along $g\mid k$, holds if and only if $c>c_R$.
* For $c<c_R$ a single homology functional given below witnesses exponential divergence along a subsequence, with exact limsup rate $\rho/T>1$.
* At $c=c_R=c_0$ its ratio converges to a wrong value. At $c=c_R>c_0$ its ratio does not converge.

There is no condition here on small unsupported degrees. We prove eventual nonvanishing of the denominator. The proof uses no conjectural identity of ordered derived bases.

## A functional that sees every satellite

The classical ring is $\mathbb C[H,\xi]/(H^N,\xi^p(\xi-aH)^b)$. Define
$$
 \alpha(f)=[H^b]f(H,-hH/B),\qquad
 \ell=\alpha-(\alpha\widehat\Gamma_X)[\mathrm{pt}].
$$
The first formula is well defined since $b<N,B$, and both rows kill $R$. The functional $\alpha$ is rational and can be scaled to an integral homology class if desired. We have $\ell\widehat\Gamma_X=0$, while for every integral divisor $D$,
$$
 \ell\big(\widehat\Gamma_X\operatorname{Ch}(i_*\mathcal O_F(D))\big)
 =(2\pi i)^b(-a-h/B)^b\ne0,
$$
by the Koszul formula. In particular the choice is independent of the logarithmic lift for such sheaves.

## Rotating a peripheral point

For $0<c<c_R$ every peripheral point is a satellite. At $c=c_R>c_0$ the satellite points on the same circle as the conifold are still simple and disjoint in value from its rotations, by [the modulus comparison](radius.md). Pick such a satellite with $u=\rho e^{i\omega}$. Then
$$
 J(e^{-i\omega}t)=J_X(\tau-i\omega c_1+c_1\log t,1)
$$
using this logarithm. The new product has a simple rightmost value $\rho$ by common rotation. We claim the new principal line is $\widehat\Gamma_X\operatorname{Ch}(i_*\mathcal O_F(D))$ for some integral $D$.

First, if $c=c_R>c_0$, decrease $c$ slightly, varying the rotation to keep the chosen branch positive. SR persists. Write $\varphi=\arg w$ in $[-\pi,\pi]$ for the satellite, $s=|w|$, and $\lambda_0=a^{ab/h}$. In the rotated model the satellite parameters are
$$
 \lambda=\lambda_0 e^{i\theta},\quad w=s e^{i\varphi},
 \quad\theta=-\arg U(w),\qquad
 q_1=(-1)^{ab}e^{ih\theta},\quad
 q_2=(-1)^b c\, e^{i(B\theta+p\varphi)} .
$$
These follow from (2)–(3) of the chamber proof, allowing the first parameter to have unit modulus. Keep $c$ fixed and decrease $|\varphi|$ to zero, with $\theta$ as displayed. In the exceptional case $|\varphi|=\pi$, $m=1$ and $U(-s)>0$, so there is no zero along this path.

On this path all the satellite $w$ phases are the chosen one multiplied by the $m$th roots of unity, each with $g$ choices of $\lambda$. This follows by the same elimination as in [the modulus proof](radius.md#which-satellite-has-largest-modulus). The chosen phase starts at absolute argument at most $\pi/m$ and becomes strictly closest to zero. Its modulus can only increase. The $g$ choices at that phase give distinct rotations of the same value. The branches starting at zero still have modulus at most $T(c)$ by integration with the phases fixed. Thus the chosen positive value stays simple rightmost, including the initial tie in modulus with a different phase, where its value was simple.

At the end decrease $c$ to a sufficiently small positive number on $q_1=(-1)^{ab},q_2=(-1)^b c$. The gap against $T$ persists by the derivative bound, and $w>0$ maximizes the modulus. At this end use logarithms $\pi i ab,\log c-\pi i b$. The [series calculation](class.md#the-series-and-its-sign) applies without the parity restriction. Indeed the phase $(-1)^{ab d-b e}$ combines with $(-1)^{b(ad-e+1)}$ to give $(-1)^b$ for every $ad>e$. The absolute weights and stationary equations are unchanged. The surviving phase in the limit is
$$
 e^{\pi i abH-\pi i b\xi}=e^{-\pi i bZ},\qquad Z=\xi-aH .
$$
Its product with $(\sin(\pi Z))^b$ is proportional to $(1-e^{-2\pi i Z})^b=\operatorname{Ch}(i_*\mathcal O_F)$. Local constancy along the lifted SR path and a possible integral change of logarithms prove the claim.

## The scalar denominator

Let $d=\dim X=N+B-2$. We have
$$
 k!G_k\sim C T^k k^{-d/2}\quad (g\mid k),\qquad C>0. \tag{1}
$$
Here is a direct verification. The scalar in (4) of the [class calculation](class.md) comes only from $e\ge a d'$ with $d'$ the base degree. Thus $k!G_k$ is the constant term of the $k$th power of the toric potential. In detail, take the lattice of monomial exponents to be the quotient of $\mathbb Z^{N+B}$ by the two rows of the divisor matrix. This is free since the matrix contains a unit minor. Use the images of the standard basis for the steps and positive monomial weights $x_+,y_+,z_+$ in the three groups. A return has multiplicities $d',e,e-ad'$ in the respective groups and weight $c^e$. The multinomial formula proves the identity.

Dividing all weights by $T$ gives a probability law. The mean is zero by the critical equations, and covariance is positive definite since the support generates the lattice. On the dual torus the characteristic function has modulus one exactly when every step has a common phase. Such a character descends through the two row relations exactly when the phase to powers $h$ and $B$ equals one. There are $g$ of them. Near zero the characteristic function is $1-\tfrac12\langle\Sigma v,v\rangle+O(|v|^3)$ with $\Sigma$ positive definite. At the other $g-1$ points it differs by the common phase. Fourier inversion with $v$ scaled by $1/\sqrt{k}$ gives (1), by a local Gaussian majorant and exponential decay on the compact remainder. The phases agree to power $k$ for $g\mid k$. In particular $T$ is the conifold value from the scalar series.

For $c>c_R$ we can now use [the peripheral coefficient theorem](../discrete/limit.md) and the principal Gamma line on the positive side. The same coefficient proof holds at $\tau$ by using $S(\tau,1/t)$, with the divisor exponential included. More explicitly $t^{-D_0}S(\tau,1/t)^{-1}t^{D_0}$ has only powers divisible by $g$, where $D_0|_{H^{2j}}=j$. This follows from the degree condition on each descendant and conjugation of $e^{t\tau}$ to $e^\tau$. The row recurrence below also proves convergence directly in the simple case.

## Multiple peripheral phases

For $c\le c_R<c_*$ all the critical points are reduced. Put $A=c_1\star_\tau$, $\mu=D_0-d/2$. For a row $lR=0$ let $b_k$ be $k!$ times the Laurent coefficient at $t^k$ of
$$
 l\,t^{-D_0}S(\tau,1/t)^{-1}.
$$
Then $b_k1=k!\,lJ_k$. The calculation of [the coefficient equation](../discrete/limit.md#the-coefficient-equation) gives
$$
 b_k=b_{k-1}A(I+D_0/k)^{-1}\qquad(k\ge1).
$$
We record why a finite oscillating leading term exists even at the wall. In a fixed idempotent basis write $A/\rho=\Lambda$ diagonal and let $B_0$ be $\mu$ in that basis. The normalized row $v_k=(k/\rho)^{d/2}\rho^{-k} b_k$ in this basis satisfies for $k\ge2$
$$
 v_k=v_{k-1}\left(\Lambda-\Lambda B_0/k+O(k^{-2})\right).
$$
By [the divisor identity](coalescence.md#uniform-removal-of-the-first-order-term), $(B_0)_{ij}=0$ whenever $\Lambda_i=\Lambda_j$, including the diagonal. Choose $K_{ij}=\Lambda_i(B_0)_{ij}/(\Lambda_i-\Lambda_j)$ for unequal entries, zero otherwise. For $w_k=v_k(I+K/k)$ the first-order term cancels, giving
$$
 w_k=w_{k-1}\left(\Lambda+O(k^{-2})\right).
$$
These rows are bounded by the convergent product of $1+O(k^{-2})$. For $|\Lambda_i|=1$, the sequence $(w_k)_i\Lambda_i^{-k}$ converges with error $O(1/k)$ by summation. For $|\Lambda_i|<1$ geometric convolution gives $O(k^{-2})$. Undoing the change of basis and evaluating at the unit proves
$$
 (k/\rho)^{d/2}\rho^{-k} k!\,lJ_k
 =\sum_\zeta c_\zeta(l)\zeta^k+O(1/k), \tag{2}
$$
where $\zeta$ runs over the distinct peripheral values divided by $\rho$. The same argument works with a possibly nonsemisimple **interior** block by using a contracting norm there and cancelling the first-order terms involving the peripheral block only, or one may use the cited simple-orbit theorem for $c>c_R$.

Each coefficient in (2) has an independent interpretation,
$$
 c_\zeta(l)=\lim_{t\to+\infty}t^{d/2}e^{-\rho t}lJ(\overline\zeta t).
 \tag{3}
$$
Indeed $l$ removes the logarithmic prefactor. Average (2) against the Poisson probabilities of mean $\rho t$ after multiplying by $\bar\zeta^k$. On the window $|k-\rho t|\le t^{2/3}$ the factor $(\rho t/k)^{d/2}$ tends uniformly to one. The complement is negligible even with polynomial factors, and each other phase averages exponentially to zero. Also $c_{\xi\zeta}=c_\zeta$ for $\xi^g=1$ by the exact support $g\mid k$ in $lJ$. Thus each orbit contributes $g c_\zeta(\zeta^g)^{k/g}$ on supported degrees.

## Consequences

Use $l=\ell$. For every simple peripheral satellite, (3) is nonzero by [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) and the rotation calculation. At $c<c_R$ there are one or two such orbits. Their phases to power $g$ are distinct, so the Cesàro mean of the squared modulus of the leading sum on multiples of $g$ is positive, by orthogonality of distinct unit phases. With (1) this gives
$$
 \limsup_{g\mid k,\ k\to\infty}
 \left|\frac{\alpha J_k}{G_k}-\alpha\widehat\Gamma_X\right|^{1/k}
 =\rho/T>1 .
$$

For $c=c_R>c_0$ the conifold contribution to (3) vanishes because $\ell\widehat\Gamma_X=0$. All surviving phases to power $g$ differ from one. Their sum has zero mean and positive mean square, so by (1) the ratio cannot converge. At $c=c_R=c_0$ the only orbit of peripheral **values** is that of the conifold, with two points per value. The [two-column limit](coalescence.md) gives $c_1(\ell)\ne0$ since exactly the satellite term survives. The error in the proposed ratio thus converges to a nonzero constant by (1)–(2).

These conclusions concern a fixed codimension-$b$ functional $\alpha$. They do not require every primitive functional to detect the second component.
