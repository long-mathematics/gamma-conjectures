# Principal classes for projective bundles with two distinct summands

29 December 2026. Proposed result, developed with AI assistance and open for independent review.

The [general split bundle calculation](split.md) gives the entire real Gamma chamber for arbitrarily many degrees. The [phase bound](envelope.md) and [discrete calculation](slice.md) also cover every real chamber for even multiplicities at the positive degrees. For a Fano base see the [full spectrum calculation](base.md) and the [transfer under the base Gamma hypotheses](transfer.md), including an [eightfold over a Grassmannian](transfer.md#example-over-an-ordinary-grassmannian). For two degrees the argument below includes the cases without that parity condition.

Consider, in the quotient convention,
$$
 X=\mathbb P_{\mathbb P^{N-1}}(\mathcal O^p\oplus\mathcal O(a)^b),\qquad
 a,p,b\ge1,\quad h=N-ab>0,\quad B=p+b .
$$
Let $H,\xi$ be the base and tautological hyperplane classes, so $c_1(X)=hH+B\xi$. The variables $q_1,q_2$ measure the degrees in $H,\xi$. We address the real-lift part of [GHIKLS, Questions 6.12 and 6.13](https://arxiv.org/pdf/2405.16979v4#page=30). In particular we specify the whole chamber for their $X_n$ in Theorems 7.8 and 7.10, and compute the exceptional sheaf for a larger family.

Take $q_i>0$ and **real logarithms**. Set $c=q_2/q_1^{B/h}$. We use SR to mean that there is a simple eigenvalue whose real part strictly exceeds that of every other eigenvalue. A tie fails SR. Equality of classes below is projective.

## Result

There is a number $c_0\ge0$, computable by the [scalar equations below](#locating-the-wall), with the following properties.

* For $c>c_0$ the conifold eigenvalue is simple rightmost and $[A_X]=[\widehat\Gamma_X]$.
* $c_0=0$ precisely when $ab$ is odd and $h\le2$. If $c_0>0$, SR fails at $c_0$.
* For $0<c<c_0$ there are two possibilities.

| Condition | Behavior below the wall |
| --- | --- |
| $b$ even, or $p=1$ and $a$ even | SR holds. The principal line is $[\widehat\Gamma_X\operatorname{Ch}(V)]$ for the exceptional sheaf $V$ below. |
| All other cases | SR fails. |

In the second chamber admitting SR, let $i:F=\mathbb P^{N-1}\times\mathbb P^{p-1}\hookrightarrow X$ be the subbundle of quotients of the trivial summand. Then
$$
 V=i_*\mathcal O_F(-ab/2,\lfloor b/2\rfloor).
$$
Here $ab$ is even, and for odd $b$ the second entry is immaterial. The rank is zero, so the two answers are distinct. At another logarithmic lift differing by $2\pi iD$ the answer is tensored by $\mathcal O_X(D)$, by [GHIKLS, Remark 6.9](https://arxiv.org/pdf/2405.16979v4#page=29).

The [class calculation](class.md) uses the toric $J$-function. It also proves exceptionality. The discussion here proves the spectral claims and identifies the region where the structure sheaf gives the principal class, using [GHIKLS, Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=40) on the positive side.

## Largest moduli and discrete limits

The [modulus wall](radius.md) classifies Property $\mathcal O$ for the same family. The [discrete criterion](coefficients.md) gives convergence to Gamma for every primitive functional exactly above that second wall. At a [collision of leading values](coalescence.md) both columns contribute. The [first two examples](examples.md) have exact rational walls and explicit nonzero amplitudes.

## The basic comparison

Divide all eigenvalues by $q_1^{1/h}$. We can now put $q_1=1,q_2=c$. The toric mirror has monomials corresponding to $N$ copies of $H$, $p$ of $\xi$ and $b$ of $Z=\xi-aH$. At a critical point the monomial values in these groups are $x,y,z=y-ax$ respectively, and
$$
 x^N=z^{ab},\qquad y^p z^b=c,\qquad u=h x+B y . \tag{1}
$$
Indeed the two monomial constraints have exponent rows given by the $H,\xi$ coordinates of the divisors. In logarithmic coordinates the critical vector is a linear combination of the two rows, and the sum of its entries is $u$. The Jacobian algebra gives the small quantum ring and $u$ represents $c_1$, by the [toric mirror isomorphism, GHIKLS §7.3](https://arxiv.org/pdf/2405.16979v4#page=37). Point multiplicities count in the characteristic polynomial.

Let $x_+,y_+,z_+>0$ be the unique positive solution, and $T=h x_++B y_+$. Indeed $x_+=z_+^{ab/N}$ and $(z_++a z_+^{ab/N})^p z_+^b$ increases from zero to infinity. The point is reduced, by the same derivative test. Allow complex $q_2$ of modulus $c$ for a moment. Then
$$
 |y|\le y_+ .
$$
Otherwise $|z|<z_+$, so $|x|<x_+$, contradicting $|y|\le |z|+a|x|$. Equality forces $x,y,z$ to be a common unit multiple of the positive triple. On any fixed ray of $q_2$, differentiation gives
$$
 \frac{du}{d\log c}=y.
$$
This follows by differentiating (1), or by the two Lagrange multipliers. In particular on the positive ray $T-\operatorname{Re}u$ is strictly increasing for every point other than the positive one. For any branch tending to $u=0$ at $c=0$, integration gives $|u(c)|\le T(c)$ even on the other rays.

Here and below comparisons continue through critical parameters by continuity of the finite multiset of roots. To see finiteness explicitly, put $v=y/(a x)$. Then
$$
 x^h=(-a)^{ab}(1-v)^{ab},\qquad
 q_2=(-1)^b a^B x^B v^p(1-v)^b . \tag{2}
$$
Eliminating $x$ gives a constant times $v^{ph}(1-v)^{b h+ab B}$ equal to $q_2^h$. The critical parameters away from zero form a finite set and the two original equations select the compatible choices of $x$. On compact subintervals of $c>0$ there is no escape, nor can another point merge with the reduced positive point. Thus the maximum of $\operatorname{Re}u-T$ over the **other** points is continuous and strictly decreasing. One can partition at the finitely many branch values and use the maximum over finitely many strictly decreasing functions on each piece.

## Locating the wall

At $c=0$ the branches either tend to zero in critical value ($v\to1$), or tend to $h\lambda$ for
$$
 \lambda^h=(-a)^{ab},\qquad v\to0.
$$
All $h$ choices occur, with $p$ branches each. We call the latter branches satellites. Accordingly the initial maximum difference is positive exactly when some $\operatorname{Re}\lambda>0$. This happens for even $ab$ or $h\ge3$. In the other cases every competitor is strictly below $T$ at positive $c$.

For the satellites put
$$
 L=ab/h,\quad K=(b+BL)/p,\quad v_*=\frac1{1+K},\quad
 s_*=v_*(1-v_*)^K.
$$
Use the solution near zero of
$$
 v(1-v)^K=w,\qquad
 w^p=\frac{q_2}{(-1)^b a^B\lambda^B},\qquad
 x=\lambda(1-v)^L,\quad y=a x v. \tag{3}
$$
Choose all $p$ roots and the logarithm of $1-v$ near one. For $|w|<s_*$ the indicated solution is unique in $|v|<v_*$, by Rouché on the circle $|v|=v_*$. At equality the positive solution ends at $v_*$ and all limits have $|v|\le v_*$. The first collision in the $v$ equation can only occur at $v_*$.

At the common modulus $c_*=a^B|\lambda|^B s_*^p$, all the satellites lie strictly inside $|u|<T(c_*)$. Here is a proof that also handles large $p$ and small $h$. The Taylor coefficients of $v(w)$ are nonnegative by iteration of $v=w(1-v)^{-K}$ as a formal series. Also
$$
 \frac y\lambda=a w(1-v)^{-(K-L)},\qquad
 w\frac{d}{dw}\frac u\lambda=p\frac y\lambda,\qquad K-L>0 .
$$
Consequently $U(w)=u/\lambda$ has positive coefficients, including $U(0)=h$. It converges absolutely even at radius $s_*$ by the finite increasing positive-real limit. Thus $|u|\le|\lambda|U(s_*)$. For the latter value take $\lambda$ positive of modulus $a^{ab/h}$, permitting a unit phase on $q_1$ if necessary so that $x^N=q_1 z^{ab}$ holds, and $q_2=(-1)^b c$. The modulus comparison and derivative formula are unchanged for fixed unit $q_1$. Approach $v_*$ on the **other** real branch $v_*\!<v<1$, starting at $v=1$ when $c=0$. There $x,y$ are positive, $z$ is negative, and $y<y_+$ strictly. Integration from zero yields $|\lambda|U(s_*)<T(c_*)$.

It follows that if the initial maximum difference is positive there is exactly one $c_0\in(0,c_*)$ where
$$
 T(c_0)=\max_{\lambda,w}\operatorname{Re}\big(\lambda U(w)\big)
$$
using (3) with positive $q_2=c_0$. This is a scalar monotone equation, with the positive solution in (1) on the left. The difference is strictly monotone even if the maximizing branch changes. The other branches cannot be rightmost. For $c>c_0$ the structure sheaf statement follows from the toric theorem cited above.


## Below the wall

For real parameters a simple rightmost eigenvalue must come from a real point. A nonreal point and its conjugate have the same real part, and even if the two values agree they contribute at least twice. A real point above $T$ has $x>0$ by $y\le y_+$. It is a satellite with real $|v|<v_*$, so $\lambda>0$ in (3), requiring even $ab$.

If $b$ is even, the choices $\lambda>0,w>0$ are allowed. Positivity of the coefficients of $U$ shows that this point strictly maximizes the real part among the satellites. Indeed equality requires the constant and linear terms to attain their positive real bounds, fixing both phases. Its point is reduced by (3).

Suppose $b$ is odd. At $\lambda>0$, a real choice of $w$ exists only for odd $p$ and then it is negative. If $p\ge3$ this cannot be rightmost. At fixed $|w|<s_*$ the function $\operatorname{Re}U(w)$ decreases strictly as $\arg w$ goes from $0$ to $\pi$. In fact the derivative is $-p\operatorname{Im}(y/\lambda)$, and
$$
 \frac{d\log(y/\lambda)}{d\log w}
 =\frac{1-(1+L)v}{1-(1+K)v}
$$
has positive real part. This quotient is a convex combination of $1$ and $1/(1-(1+K)v)$. The continuous argument of $y/\lambda$ increases from $0$ to $\pi$ by (3) and the expression $a w(1-v)^{-(K-L)}$ with its single-valued logarithm of $1-v$. The allowed argument $\pi/p$ therefore beats $\pi$.

Finally suppose $p=1$, $b$ odd and $a$ even. Vary the phase of $\lambda=|\lambda|e^{i\theta}$ continuously in (3), with $w=-|w|e^{-iB\theta}$. This interpolates all the satellites at fixed $c$. Then
$$
 \frac{d u}{d\theta}=i h x,\qquad
 \frac{d\log x}{d\log\lambda}=
 \frac{1-B v}{1-(1+K)v}.
$$
The first formula follows from $u=\lambda U(w)$ and $wU'(w)=y/\lambda$. The second quotient again has positive real part, since $B<1+K$. Hence the continuous argument of $x$ goes strictly from $0$ to $\pi$ for $0\le\theta\le\pi$, using $x=\lambda(1-v)^L$ and real $v$ at the two ends. Therefore $\operatorname{Re}u$ decreases strictly on this interval, and conjugation gives the other half. The maximizing satellite is unique at $\lambda>0$. This proves the classification.

## A shorter check for the original counterexamples

For $a=n=N-1$ and $p=b=1$, set $c=q_2/q_1^2$. By [GHIKLS, equations (28)–(29)](https://arxiv.org/pdf/2405.16979v4#page=34), the scaled values are
$$
 t^{2n+1}(t+n)=c,\qquad u(t)=t^n(2t+2n+1).
$$
There are two real roots $t_+>0$ and $t_-<-n$. No roots collide on $c>0$ by differentiation. Every other root has $|t|>t_+$ by the triangle inequality. Since $du/dc=t^{-n-1}$, the difference $u(t_+)-\operatorname{Re}u(t)$ strictly increases for every competing root. All roots except $t_-$ tend to zero, so no nonreal one can ever be rightmost. The negative root starts at value $(-n)^n$. For odd $n$ the Gamma class is principal everywhere. For even $n$ there is one wall given by $u(t_+)=u(t_-)$, since $u(t_-)$ decreases to negative infinity. The second sheaf is $\mathcal O_F(-n/2)$, as in [GHIKLS, Theorem 7.10](https://arxiv.org/pdf/2405.16979v4#page=43).

## Finite checks

Run `python3 check.py`, `python3 walls.py` and `python3 amplitudes.py` here with [python-flint and SymPy](../requirements.txt). The [recorded transcript](check.log) uses all $1\le a,b,p,h\le4$, each at $c=2^{-24p}$, $7/13$ and $(4a^{ab+1})^{p+b}$. It isolates all roots of a rational polynomial in $v$ after first removing the common exponent $\gcd(h,B)$, then reconstructs all allowed $x$ by Bézout and checks both original equations in complex balls. At these 768 choices, the real-part and modulus tests on 36,000 points give the predicted order of the chambers. The second script brackets selected transitions by rational bisection, in order $(a,b,p,h)$, $c_0$, $c_R$. The third checks the exact first two walls and compares direct coefficients through degree 1,201 at six selected degrees per wall. These checks do not establish the transition values in general or the asymptotics of the series.
