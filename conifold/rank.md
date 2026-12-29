# A rank test for the principal class

Let $X$ be a smooth positive-dimensional complex Fano manifold. Write $q=e^\tau$ with the lift $\tau$ specified, $A=c_1\star_q$ and $\operatorname{rk}=[\mathrm{pt}]$ for the degree-zero functional. Assume SR, meaning $A$ has a simple eigenvalue $u$ with real part strictly greater than all the others. Let $A_X(\tau)$ be its principal class up to scale. The assertions are as follows.

* For $q>0$ one has
$$
 \operatorname{rk}A_X(\tau)\ne0
 \quad\Longleftrightarrow\quad
 u=T(q).
$$
Here $T$ is the scalar inverse radius, always a positive eigenvalue by the [period and row arguments](weights.md). At $q=1$ this gives an equivalence with Property $\mathcal O_A$ in [GHIKLS, Definition 5.19 and Proposition 5.20](https://arxiv.org/pdf/2405.16979v4#page=25). Thus the open part of the weak modified Gamma conjecture is the identification of the resulting rank-normalized class with the Gamma class.
* For arbitrary complex $q$, nonzero rank implies $|u|\le T(|q|)$, where $|q|$ is taken coordinatewise. In particular a simple rightmost value **outside** this circle forces rank zero even if its real part lies below the real period rate.

The first direction at positive parameters is the nonnegativity argument of GHIKLS. We give the converse and the complex bound in detail. These conclusions use the nonnegative cycle formula. They do not require integrality, sharp coefficient asymptotics, the equality of the support gcd and index or an exceptional collection.

## A gap if the leading rank vanishes

Let $n=\dim X$ and
$$
 M(t)=\big(S(\tau,1/t)t^\mu t^{-c_1\cup}\big)^{-1},\qquad
 w(t)=e^{-tu}\operatorname{rk} M(t).
$$
For real $t>0$ the calibrated equations give
$$
 w'=w(A-u-\mu/t),\qquad
 w(t)1=e^{-tu}t^{n/2}G_q(t)
 \longrightarrow C\operatorname{rk} A_X(\tau)
$$
with $C\ne0$ by [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). We show that if this last limit vanishes, then $w$ decays exponentially. Just discarding the leading term of an asymptotic expansion would not suffice.

Split row space into the simple left eigenline and the invariant complement. Write $w=(a,b)$ there. The simple spectral projector $P$ is self-adjoint for the Poincaré form, and $\mu$ is skew-adjoint, hence $P\mu P=0$. The spanning left eigenfunctional may be normalized to take value one on the unit. Indeed $P$ is multiplication by the idempotent $P1$, which is nonzero since every spectral polynomial in $A$ acts by multiplication. On the complement choose a Hermitian norm with strictly negative logarithmic derivative for the flow of $A-u$, possible by rescaling Jordan blocks. Consequently for fixed positive $\delta,C_0$,
$$
 |a'|\le C_0\|b\|/t,\qquad
 \frac{d}{dt}\|b\|\le-\delta\|b\|+C_0(|a|+\|b\|)/t
$$
with upper derivatives at zero.

For large $t$ the cone $\|b\|\le|a|$ is forward invariant by these inequalities, and $w$ never vanishes by invertibility. Inside the cone the ratio $r=\|b\|/|a|$ satisfies
$$
 r'\le-\delta r+C_0(1+r+r^2)/t .
$$
Thus after entry $r=O(1/t)$ by exponential convolution. Then $|a'/a|=O(t^{-2})$, giving a nonzero limit for $a$ and zero limit for $b$. In particular $w1$ has a nonzero limit. If the cone is never entered, the second inequality gives exponential decay of $\|b\|$, which bounds $|a|$ as well. This proves the gap.

## Positive parameters

For nonnegative $a_k(q)$ the scalar exponential rate satisfies
$$
 \limsup_{t\to\infty}t^{-1}\log G_q(t)=T(q).
$$
For the upper bound take $a_k\le C_\epsilon(T+\epsilon)^k$. For the lower bound choose a subsequence with $a_k^{1/k}\to T$ and retain the single term at $t=k/T$, using Stirling. SR at positive parameters gives a real $u\ge T$. A nonzero limiting rank forces $u=T$ by the growth rate. Zero rank forces $T<u$ by the gap. Rank is unchanged by an integral logarithmic twist, so the result is valid at every lift of the same positive $q$.

## Complex parameters

The nonnegative Laurent coefficients give $|a_k(q)|\le a_k(|q|)$. Consider
$$
 L(\lambda)=\int_0^\infty t^{n/2} G_q(t)e^{-\lambda t}\,dt
 \quad(\operatorname{Re}\lambda>\operatorname{Re}u).
$$
This is holomorphic by the displayed asymptotic for $w1$. For $\lambda=u+s$ and $s\downarrow0$,
$$
 sL(u+s)\longrightarrow C\operatorname{rk}A_X(\tau)
$$
by the elementary Abelian limit for a bounded function with a limit. For large positive real part termwise integration gives
$$
 L(\lambda)=\lambda^{-1-n/2}
 \sum_{k\ge0}\frac{\Gamma(k+1+n/2)}{k!}\,a_k(q)\lambda^{-k}.
$$
The series converges normally outside $|\lambda|\le T(|q|)$ since the Gamma quotient has polynomial growth. The power prefactor is continued locally with a chosen logarithm. If $|u|>T(|q|)$ one can reach $u+s$ for all sufficiently small $s>0$ through the intersection of that exterior with the indicated right half-plane. For example, move vertically away from the real axis starting at $u+s$ until the imaginary part has modulus greater than the radius, and then horizontally to a point far to the right. The branch so obtained is bounded near $u$. This contradicts the Abelian limit if the rank is nonzero.

Domination on the positive integration ray alone would bound only the real part.
