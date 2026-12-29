# The marked column on an exceptional component

Use the notation, grading and scalar equation of [the vertical computation](integral.md). Let $\rho=\sum a_i=c_1(N)$, let $k$ be an integer, and put
$$
  \gamma_k=(2k+1)\pi,\qquad \theta_k=\gamma_k/m,\qquad
  \eta_k=e^{-i\theta_k},\qquad \alpha_k=m\eta_k .
$$
An angle here is a real lift. Set $w=\eta_k t$ with $\log w=\log t-i\theta_k$. The sector is $|\arg t-\theta_k|<\pi/2$.

For $b\in H(Z)$ use the cohomological version $\Phi_k b$ of the modified Chern character of $j_*(\mathcal O_E(k)\otimes\pi^*(-))$. Thus
$$
 \Phi_k b=j_*\left[\frac{1-e^{-2\pi i e}}{e}
                    e^{-2\pi i k e}\pi^*b\right].
$$
This follows by divisor Riemann–Roch with $e=c_1(\mathcal O_E(-1))$. These are the same twists as [Shen and Shoemaker, (6) and Theorem 1.4](https://arxiv.org/pdf/2502.08762v2#page=3). We need the full leading coefficient including its dependence on the normal bundle for horizontal comparison.

## The scalar integral

After factoring out $\widehat\Gamma_Z b$, the initial index $\widehat\Gamma_Y\Phi_k b$ on the exceptional divisor is
$$
          2\pi i\, e^{-i\gamma_k e}
                 \frac{\prod_{j=1}^r\Gamma(1+a_j-e)}{\Gamma(1-e)} .
$$
Indeed $j^*TY$ equals $\pi^*TZ+\mathcal O_E(-1)+\pi^*N\otimes\mathcal O_E(1)-1$ in $K$-theory, and the reflection identity cancels $\Gamma(1+e)$. The displayed expression goes inside $j_*$. The vertical solution in the convention of (7) is now
$$
     p^*i_*K+\sum_{\ell=1}^m J_\ell g_\ell,\qquad f=\sigma_r K.
$$
The same equations apply, with no free one in $f$. With an extra multiplier on $Z$ use it on every coefficient before pushforward. This works even if that multiplier does not extend to $X$.

The constant power-basis coefficient is obtained by evaluating the interpolating polynomial at zero as in (9). At $s=a_j$ the initial evaluation includes an extra $a_j$ from $j_*$. After dividing by $\sigma_r$ this gives the solution
$$
 K=2\pi i\,\frac1{2\pi i}\int_{\Re s=c_0}
       \frac{\prod_{j=1}^r\Gamma(a_j-s)}{\Gamma(1-s)}
                             (w^m)^s\,ds,                              \tag{13}
$$
oriented upwards, where $c_0<\min(0,\Re a_j)$ and $\log(w^m)=m\log w$. In fact the coefficient at $q^{a_j}$, $q=t^m$, is
$$
       2\pi i e^{-i\gamma_k a_j}
                  \frac{\prod_{l\ne j}\Gamma(a_l-a_j)}{\Gamma(1-a_j)} .
$$
For generic small roots shift the contour right to $1/2$ to get these coefficients. Stirling decay applies on closed subsectors of the specified sector. The equation (8) follows by shifting left by one after applying $\prod(\delta-a_i)$, using $(w^m)^s=e^{-i\gamma_k s}q^s$. More explicitly, if $B(s)$ is the Gamma quotient, then
$$
       \prod_i(s-a_i)B(s)=(-1)^{r+1}(s-1)B(s-1).
$$
Changing variable to $s-1$ gives the remaining sign from $w^m=-q$. This proves the formula by Frobenius uniqueness. The vertical calibration and the integral extend to coincident roots by analyticity, as in (10).

## Limit on the full half-sector

Put $A=\sum_{j=1}^m a_j$. For $u_1,\ldots,u_{m-1}\in\mathbb R$ and $0<v<1$ put
$$
   u_m=-\log v-\sum_{j<m}u_j,\qquad
   H(u,v)=\sum_{j=1}^m e^{u_j}.
$$
Then
$$
 K=\frac{2\pi i\, w^A}{\Gamma(1-a_r)}
    \int_0^1\!\!\int_{\mathbb R^{m-1}}
         v^{a_r-1}(1-v)^{-a_r}
          e^{\sum_{j\le m}a_j u_j-w H(u,v)}\,du\,dv.                 \tag{14}
$$
For $w>0$ take the beta integral for $\Gamma(a_r-s)/\Gamma(1-s)$ in (13). The inverse Mellin transform of the remaining product of $m$ Gamma factors is the multiplicative convolution of $y^{a_j}e^{-y}$, evaluated at $w^m/v$. This follows directly by Fourier inversion in the logarithms on the integration line. Substitute $y_j=w e^{u_j}$ for $j<m$. For $m=1$ there is no inner integration. This proves (14), which continues to $\Re w>0$. Indeed $H\ge m v^{-1/m}$ and $\sum_j u_j=-\log v\ge0$ imply exponential control of the integral at $v=0$ and at large $|u|$, locally uniformly in the parameters.

The unique minimum is $m$ at $u=0,v=1$ with $u$-Hessian $I+\mathbf1\mathbf1^\mathsf T$ of determinant $m$ and inward derivative one in $1-v$. Consequently, uniformly on closed subsectors,
$$
   K=C_m e^{-mw}w^{\rho-r/2}\big(1+O(1/|w|)\big),\qquad
                C_m=\frac{2\pi i(2\pi)^{(m-1)/2}}{\sqrt m}.           \tag{15}
$$
For details, localize at the minimum using the preceding bounds. Change the normal variable to $H(u,v)-H(u,1)$, and make a real analytic Morse change in $u$ for $H(u,1)$. The weight becomes the new normal coordinate to power $-a_r$ times a smooth amplitude with constant Jacobian factor $1/\sqrt m$ in standard Gaussian coordinates. Rescale the normal variable by $|w|^{-1}$ and the tangential ones by $|w|^{-1/2}$. The linear tangential terms integrate to zero. The remaining error terms are bounded by Gaussian and exponential moments times $O(|w|^{-1})$ on a fixed parameter polydisc. The normal integral supplies $\Gamma(1-a_r)w^{a_r-1}$. This proves (15) including the stated uniformity. Applying fixed powers of $\delta=(w/m)\partial_w$ inserts the corresponding leading factor $(-w)^j$ at order $j$, either by the same argument or by Cauchy estimates on a slightly larger subsector.

The recursions after (7) now give
$$
        g_\ell=C_m(-1)^{\ell-1} e^{-mw}
                w^{\rho-r/2+r-\ell}\big(1+O(1/|w|)\big),
                        \qquad 1\le\ell\le m.                          \tag{16}
$$
Indeed $g_m=(-1)^{r+1}\delta K$ and each downward step has highest term one additional logarithmic derivative. The errors inside parentheses are holomorphic in the formal roots with uniform bounds, so the expansions pass to cohomology by Cauchy estimates. In particular $w^\rho$ is a common cup multiplier and may be removed before bounding the remainder.

## The bulk shift after scaling

Assume $Z$ is Fano and
$$
       i^*c=s c_Z,\qquad c_Z=c_1(Z),\qquad s>0 .
$$
For a point take $s=1$. Take $t=x/\epsilon^s$ on a closed subsector as above. Let $j_0$ be the label in $\{0,\ldots,m-1\}$ congruent to $k$ modulo $m$. In this paragraph $j$ continues to denote the inclusion, while $j_0$ denotes an index in [Iritani, (5.19), Proposition 5.7 and Theorem 5.18](https://arxiv.org/pdf/2307.13555v3). Write $D_{j_0}$ for the corresponding row of the formal isomorphism, at exceptional weight one and horizontal scale $h$. Its leading parameters are
$$
 \lambda_{j_0}=-\eta_k,\qquad
 q_{Z,j_0}=m^{-1/2} e^{\pi i(j_0r+1/2)/m},
 \qquad h_{Z,j_0}=i\theta_{j_0}\rho.
$$
The divisor lift that will occur is
$$
                 L_k=i^*L+i\theta_k\rho .                             \tag{17}
$$
It agrees with $i^*L+h_{Z,j_0}$ upon exponentiation, including for negative $k$. The distinction of lifts is essential in the Gamma framing.

Let $Y_k$ be the log-free radial initial matrix at $u=0$ in the variables $h=\epsilon u$, with index $\Phi_k b$. Thus remove $u^{-i^*c}$ on the index. To form $Y_k$ use (15)–(16) in the vertical solution above with a common multiplier
$$
           e^{-i^*L-i^*c\log(\epsilon t)}
                               \widehat\Gamma_Z b
$$
on $Z$ before pushforward, then apply $(2\pi)^{-\dim Y/2}t^{\mu_Y}$. This is exactly the vertical calibration since $c_1(Y)=p^*c-mE$. Multiplication by the common $w^\rho$ replaces the displayed expression by
$$
                  B=e^{-L_k-c_Z\log x}\widehat\Gamma_Z b
$$
by adjunction and proportionality.

Truncate $D_{j_0}$ at any positive total order $N$, writing $D_{j_0,N}$. At $h=0$, $z=1/t$, on $J_\ell H(Z)$ we have
$$
  \epsilon^{s\mu_Z}D_{j_0,N}(0,z)J_\ell\epsilon^{-s\mu_Z}
       = q_{Z,j_0}(-\eta_k)^\ell I+O_x(\epsilon^s).
$$
On $p^*i_*H(Z)$ the analogous expression is $O_x(\epsilon^{sr})$. Indeed Theorem 5.18(4) uses $-e$ as the relative hyperplane class, cancelling the corresponding alternating sign. For an input $J_\ell v$ with $v$ of codimension $d$, the $q$ power of a term of output codimension $d'$ and $z$ order $b'$ is $(\ell-r/2+d-d'-b')/m$. The leading term has $d'+b'=d$ and is as displayed. All others have $d'+b'\ge d+1$. For $p^*i_*v$ the leading restriction is $i^*i_*v$, of codimension $d+r$. This proves the two estimates by homogeneity.

Now $t^{\mu_Y}J_\ell=t^{\ell-r/2}J_\ell t^{\mu_Z}$ and the analogous factor for $p^*i_*$ is $t^{r/2}$. Thus the leading powers of $t$ cancel, and the errors in (15)–(16) applied to $B$ go to zero after the target grading. The result is
$$
 e^{\alpha_k t}\epsilon^{s\mu_Z}D_{j_0,N}(0,1/t)Y_k b
      \ \longrightarrow
             \kappa_k(2\pi)^{-\dim Z/2}x^{\mu_Z}B.                    \tag{18}
$$
More explicitly, using $\eta_k^{r/2}=e^{-i\theta_k r/2}$ on the specified lift, the scalar is
$$
 \kappa_k=\frac{C_m q_{Z,j_0}}{(2\pi)^{r/2}}
       \sum_{\ell=1}^m(-\eta_k)^\ell(-1)^{\ell-1}
                                      \eta_k^{r/2-\ell}
       =-i\sqrt m\,q_{Z,j_0}\eta_k^{r/2}
       =-(-1)^{r(k-j_0)/m}.
$$
In particular there is no remaining characteristic-class ambiguity. The [transfer proof](collection.md) uses (18) before radial transport.
