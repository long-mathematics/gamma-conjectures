# Growth and concentration of the scalar period

Assume the [period argument](period.md), for a positive-dimensional smooth complex Fano manifold. Write
$$
 \widehat G(x)=\sum_{j\ge0}a_j x^j,\qquad
 G(t)=\sum_{j\ge0}a_j t^j/j!,\qquad
 T=T_{A,\mathrm{con}} .
$$
The argument below gives a concentration result in the sense of [Lu–Ke–Hu, Definition 2.1](https://arxiv.org/pdf/2605.16051v1#page=4). Their Theorem 4.1 assumes a convenient weak Landau–Ginzburg model with nonnegative coefficients. Here the inputs instead are integrality, nonnegativity and the quantum differential equation. Only the final statement on individual coefficients also uses the [gluing inequality](gluing.md).

## Leading terms

The series $\widehat G$ is a $G$-function. In fact the [regularized row equation](radius.md#a-row-of-the-regularized-quantum-connection) gives a rational linear system and an exponential coefficient bound. The coefficients are rational integers, so all conjugate and common denominator conditions hold. Its finite positive radius is $1/T$.

There are a rational $\alpha$, an integer $b\ge0$, distinct unit complex numbers $\zeta_i$ and nonzero constants $c_i$, in a finite nonempty list, such that
$$
 a_j=T^j j^\alpha(\log j)^b\left(\sum_i c_i\zeta_i^j+o(1)\right). \tag{1}
$$
Here is the analytic input. By the regular singular and rational exponent theorem for $G$-functions, at each singularity $\xi$ on the circle of convergence the germ has a finite sum of convergent power-log expansions in $1-x/\xi$ with rational powers and nonnegative integral logarithmic powers. See [Garoufalidis, Theorem 6, equation (12) and Proposition 2.5](https://arxiv.org/pdf/0708.4354v3#page=4) and [Fischler–Rivoal](https://arxiv.org/pdf/1701.09051v1#page=4) for the underlying results. There are only finitely many singularities, with continuation to a slightly larger disk slit outwards from the boundary singularities. Apparent singularities in the original disk do not obstruct this branch.

For clarity, the coefficient of $(1-x/\xi)^u$ is $\xi^{-j}\Gamma(j-u)/(\Gamma(-u)\Gamma(j+1))$ for large $j$, with the value at nonnegative integers taken by continuation. Differentiate in $u$ for logarithmic powers. If $u$ is a nonnegative integer, the simple zero of $1/\Gamma(-u)$ lowers the leading logarithmic degree by one, and a term without logarithms is analytic. Otherwise the highest log power survives. Combining equal local powers and taking the largest nonanalytic coefficient order gives (1) with $\zeta_i=1/(T\xi_i)$. To bound the discarded parts one can subtract sufficiently many of the singular terms at every point. The resulting boundary function on the circle has arbitrarily many prescribed continuous derivatives, so integration by parts bounds its Fourier coefficients to the required order. At least one nonanalytic term is present by the radius. This derivation does not infer a nonzero contribution from every pole of the original matrix equation.

Put $f(j)=\sum_i c_i\zeta_i^j$. Its values are real and nonnegative. Indeed, simultaneous positive powers of the finite tuple of the $\zeta_i$ approach the identity along a sequence tending to infinity by compactness of the torus. Apply (1) along the translates of this sequence by any fixed $j$. The Cesàro mean of $f$ is strictly positive. The mean of $|f|^2$ is $\sum_i |c_i|^2>0$ and $|f|^2\le(\sum_i|c_i|)f$. Therefore the phase one occurs, with coefficient $c_*>0$.

## Poisson averaging

For $s=Tt$ let $N$ be Poisson of mean $s$. Then
$$
 e^{-s}G(t)=\mathbb E(a_N T^{-N})
   \sim c_* s^\alpha(\log s)^b. \tag{2}
$$
Indeed the weights $a_j T^{-j}$ are polynomially bounded by (1). On $|N-s|\le s^{2/3}$ one may replace $N^\alpha(\log N)^b$ by $s^\alpha(\log s)^b(1+o(1))$ uniformly. The complement contributes less than any negative power of $s$ by a Poisson tail estimate and Cauchy–Schwarz with a polynomial moment. Now $\mathbb E(\zeta^N)=e^{s(\zeta-1)}$ removes every phase other than one.

In particular $\log G(t)/t\to T$. Given $C>0$ and $0<\nu<1/2$, the proportion of $G(t)$ contributed by indices outside the window $|j-Tt|<C T t^{1-\nu}$, allowing either endpoint to change by one, is
$$
 O\!\left(\exp(-c\,t^{1-2\nu})\right)
$$
for some $c>0$. The same polynomial moment estimate, the Poisson Chernoff bound at this window and (2) prove the assertion. This is the exponential concentration estimate of the cited definition.

There is also a central limit statement. Give $j$ probability $a_j t^j/(j!G(t))$. Then $(j-s)/\sqrt s$ converges in law to a standard real Gaussian. For real $v$, its moment generating function is $e^{-v\sqrt{s}}G(t e^{v/\sqrt{s}})/G(t)$. By (2) the powers and logarithms cancel asymptotically and the exponential tends to $e^{v^2/2}$.

## Growth on individual supported degrees

The leading Fourier sum in (1) could in principle be small on a subsequence. The following argument avoids making any assumption about its phases.

Let $h=\gcd\{j>0:a_j>0\}$ and let $q$ be the number of phases in (1). There is an $\epsilon>0$ such that in every $q$ consecutive indices at least one value of $f$ exceeds $\epsilon$. This follows by applying the inverse of the fixed Vandermonde matrix $(\zeta_i^u)_{0\le u<q,i}$ to the column of those values. The resulting column has entries of moduli $|c_i|$ independent of the starting index.

By [closure of the support](gluing.md#the-actual-support), every sufficiently large multiple of $h$ is supported. Choose a fixed $B$ beyond this threshold. For a sufficiently large multiple $j$ of $h$, select $i$ in $[j-B-q+1,j-B]$ with $f(i)>\epsilon$. By (1) this $i$ is supported, and
$$
 a_i\ge(\epsilon/2) T^i i^\alpha(\log i)^b .
$$
The difference $j-i$ lies in a fixed finite set of supported positive degrees. For each such difference choose one covering class and apply the [gluing inequality](gluing.md). Its ratio bound is uniform over this finite set. Together with the upper bound in (1), we obtain
$$
 a_j\asymp T^j j^\alpha(\log j)^b\qquad(h\mid j,\ j\to\infty).
$$
Consequently $\lim_{l\to\infty}a_{hl}^{1/(hl)}=T$. This gives [GHIKLS (13)](https://arxiv.org/pdf/2405.16979v4#page=17) with the support gcd. The [marked sphere argument](index.md) gives $h=r$ and therefore the full limit at the Fano index, with that additional proof dependency.
