# The vertical factor in arbitrary codimension

We give a direct Gamma normalization including the limit on a sector. Use the maps of the [codimension-two calculation](vertical.md) and take $r=\operatorname{codim}_X Z\ge2$, $m=r-1$, with normal roots $a_1,\ldots,a_r$. Put
$$
       J_\ell u=j_*(e^{\ell-1}\pi^*u),\quad 1\le\ell\le m,
       \qquad e=j^*E.
$$
Write $\sigma_s$ for the elementary symmetric polynomials in the roots, $\sigma_0=1$. The calibration at horizontal degree zero, with exceptional weight one, gives the following factor after removing the base and the grading:
$$
 V(t)=t^{-\mu_Y}L_0(1/t)t^{\mu_Y}t^{mE\cup}R,\qquad
 R=\frac{\widehat\Gamma_Y}{p^*\widehat\Gamma_X}.
$$
We claim
$$
    V(t)=1+O(|t|^{-m})\qquad
    (|t|\to\infty,\ |\arg t|\le\theta_0<\pi/m).                       \tag{6}
$$
Use the branch at positive $t$. This sharpens the growth bound at the zero group for the extremal comparison. See also [Shen and Shoemaker, Theorem 1.4 and §8](https://arxiv.org/pdf/2502.08762v2).

## Scalar equation

As in [the rank-two case](vertical.md), the differential of $p$ and divisor Riemann–Roch give
$$
 R=R(E),\qquad R(s)=\Gamma(1+s)
              \prod_{i=1}^r\frac{\Gamma(1+a_i-s)}{\Gamma(1+a_i)} .
$$
As before, a term $E^\ell v$ with $\ell>0$ denotes $j_*(e^{\ell-1}\pi^*v)$. The virtual dimension of vertical degree $d$ with two markings is $\dim X-1+md$, while $\dim(E\times_Z E)=\dim X+r-2$. Degree one gives a unique line between two distinct fiber points, unobstructed by the normal $\mathcal O(-1)$. Higher degrees have zero evaluation pushforward. Thus, putting $q=t^m$ and $\delta=q\partial_q$,
$$
        \delta V= (E\cup+(-1)^r qP)V,                               \tag{7}
$$
where $P J_m v=J_1 v$ and $P$ kills the other summands including pullbacks. The sign is $-\pi_*e^m=(-1)^r$. The scaling and initial condition follow as in (V3), with initial factor $q^{E\cup}R$. In particular the regular factor at zero is the identity plus terms of positive integer order in $q$.

Use the expansion
$$
       V=1+p^*i_*k+\sum_{\ell=1}^m J_\ell g_\ell,\qquad
       f=1+\sigma_r k,\qquad g_0=f.
$$
On the base use $i^*i_*=\sigma_r$. Cup multiplication by $E$ on the last summand is given by the excess formula
$$
 E J_m u=(-1)^{r+1}p^*i_*u+
      \sum_{\ell=1}^m(-1)^{r-\ell+1}J_\ell(\sigma_{r-\ell}u).
$$
Indeed the excess bundle is $\pi^*N/\mathcal O_E(-1)$. Consequently
$$
 \delta k=(-1)^{r+1}g_m,\qquad
 \delta g_\ell=g_{\ell-1}+(-1)^{r-\ell+1}\sigma_{r-\ell}g_m+
                         \mathbf 1_{\ell=1}(-1)^r qg_m .
$$
Eliminating downwards from $g_m$ gives
$$
              \prod_i(\delta-a_i) f=(-1)^r q\delta f.                \tag{8}
$$
We work in the formal roots before specializing. Conversely $k=(f-1)/\sigma_r$ and the first equation recover $g_m$, then the equations with $\ell\ge2$ recover the other $g_\ell$. The last equation is equivalent to (8) for generic roots.

For distinct generic small roots, the leading coefficients of $q^{a_i}$ in the Frobenius expansion of $f$ are
$$
           R(a_i)\prod_{j\ne i}\frac{a_j}{a_j-a_i}
           =\prod_{j\ne i}\frac{\Gamma(a_j-a_i)}{\Gamma(a_j)} .       \tag{9}
$$
Indeed at $q=0$ the constant matrix on $(f,g_1,\ldots,g_m)$ represents multiplication by $s$ modulo $\prod(s-a_i)$, in the power basis. Apply $q^sR(s)$ to one and read its constant coefficient by interpolation. This fixes exactly one solution for nonresonant roots.

## Matching at zero and at infinity

Start with $0<\Re a_i<1/4$. Use
$$
 f(q)=\frac1{\prod_{j\le m}\Gamma(a_j)}
   \int_{\mathbb R_+^m}
    e^{-\sum x_j}\left(\prod_{j\le m}x_j^{a_j-1}\right)
                 \left(1+\frac{x_1\cdots x_m}{q}\right)^{-a_r}\,dx.    \tag{10}
$$
For $0<c_0<\min_i\Re a_i$ this is
$$
  \frac{1}{2\pi i\prod_i\Gamma(a_i)}
   \int_{c_0-i\infty}^{c_0+i\infty}
        \Gamma(s)\prod_i\Gamma(a_i-s)q^s\,ds .
$$
Indeed invert the Mellin transform of $(1+x)^{-a_r}$, given by the beta integral. Exponential decay of the two Gamma factors there allows interchange on the positive axis. Both sides then extend to $|\arg q|<\pi$. To check (8), multiplication by $\prod_i(s-a_i)$ shifts each $\Gamma(a_i-s)$ to $\Gamma(a_i+1-s)$ and produces the sign $(-1)^r$. Change variable to $s-1$ and return the contour to $c_0$. There are no poles between the lines since $s\Gamma(s)$ is regular at zero. Moving the original contour right to $\Re s=1/2$ gives precisely (9) with remainder $O(q^{1/2})$ on the positive axis. Both shifts follow from Stirling decay on bounded real strips. The distinct nonresonant exponents all have real part less than $1/2$, so the Frobenius coefficients agree.

Subtract one **inside** the last factor of (10) when computing $f-1$. On closed subsectors of $|\arg q|<\pi$, after dividing this difference by $a_r$, it and each of its first $m$ logarithmic derivatives in $q$ are bounded for $|q|\ge1$ by
$$
                 C\frac{x_1\cdots x_m}{|q|}(1+x_1\cdots x_m)^C.
$$
For a small argument use its Taylor series at zero, and for larger argument use the uniform lower bound on $|1+w|/(1+|w|)$ with $w=x_1\cdots x_m/q$. This also gives local bounds on any compact part of the slit plane. The other $m$ divisions by $a_j$ are absorbed in $1/\Gamma(1+a_j)$. The integral for $k$ and its derivatives therefore extend holomorphically through zero in all parameters and are $O(1/|q|)$ on a small polydisc. The equations for the $g_\ell$ use only these derivatives and symmetric polynomials.

For clarity, the Frobenius solution also depends analytically on the small parameters at every fixed nonzero $q$ on this sheet. Its analytic prefactor is obtained by inverting positive integers minus the commutator of the constant matrix, uniformly invertible near the nilpotent specialization, followed by ordinary continuation. This proves the equality through the coincident-root case. It agrees on the base component before Gysin pushforward because the division by $\sigma_r$ was made in the parameter ring. The functions are symmetric, by the contour formula and continuation. Cauchy estimates and cohomological truncation now prove (6).
