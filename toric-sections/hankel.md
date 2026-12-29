# From the ambient torus to the section by Hankel integration

We prove formula (2) in the [main note](README.md). The ambient oscillatory integral and the mirror series are the external inputs. We use the full function of real ambient parameters so that the derivative argument there applies. Throughout this step $z>0$.

## Series normalization

For any of the two varieties $U$, of dimension $b$, put
$$
 R_U(z)=z^{-\deg/2}\big(z^{c_1(U)}\widehat\Gamma_U\big).
$$
Thus on the expression inside parentheses the operator replaces every class of degree two by that class divided by $z$. Unitarity of the calibration gives
$$
 Z_U(\tau,z)=z^{b/2}(1,s_U(\tau,z))_U
       = z^b\int_U J_U(\tau,-z)R_U(z).
$$
This is the structure sheaf period in [Iritani, (14)–(15)](https://arxiv.org/pdf/1101.4512v3#page=12). For $X$ write the toric mirror series as
$$
 J_X(\tau_X,-z)=e^{-\tau_X/z}
    \sum_\beta e^{\tau_X\cdot\beta} B_\beta(-z).
$$
For an integral degree with $k_i=D_i\cdot\beta$, the $i$th factor of $B_\beta(-z)$ is
$$
 \begin{cases}
 \prod_{p=1}^{k_i}(D_i-pz)^{-1}, & k_i\ge0,\\
 \prod_{p=k_i+1}^{0}(D_i-pz), & k_i<0 .
 \end{cases}
$$
Sum over the toric degrees in [Iritani, §§4.2–4.3](https://arxiv.org/pdf/1101.4512v3#page=15). Nonzero terms lie in the Mori cone. The toric manifold $X$ is Fano. An effective degree with all $k_i\ge0$ and $\sum k_i=1$ is impossible by $Bk=0$ since a fan ray is nonzero. An entry $k_i<0$ costs at least one extra inverse power of $z$ in the expansion at infinity through the factor $D_i$ at $p=0$. Hence the ambient mirror map is uncorrected.

For $d_j=\xi_j\cdot\beta$ let
$$
 I_V(\tau_X,-z)=e^{-\tau_X/z}
   \sum_\beta e^{\tau_X\cdot\beta}B_\beta(-z)
        \prod_j\prod_{p=1}^{d_j}(\xi_j-pz).
$$
The classes $\xi_j$ are nef Cartier, and $H=c_1(X)-\sum_j\xi_j$ is ample. [Iritani, Theorem 4.6 and Corollary 4.8](https://arxiv.org/pdf/1101.4512v3#page=16) give
$$
 \iota^* I_V(\tau_X,-z)=J_Y(\tau+c\,1,-z)
                       =e^{-c/z}J_Y(\tau,-z).
$$
Indeed the same degree count leaves exactly the scalar correction $c$ defined in the main note at order $z^{-1}$ with positive spectral variable. The prefactor called $F(q)$ in that theorem is one. The equality sums classes on $Y$ with the same pushforward, so no injectivity hypothesis on $\iota_*$ is needed. The mirror theorem near large radius extends to the whole logarithmic cover in these parameters. The series bounds below give normal convergence there, while the small quantum connection on the Fano target has Laurent polynomial product matrices and its calibrated solution continues by flatness.

## The path and the elementary identity

Take $\vartheta$ strictly between $\pi/2$ and $\pi$ with $A\vartheta<\pi/2$, where $A=\max_i\sum_j a_{ij}<1$. For $\mathcal H$ start at infinity on angle $-\vartheta$, go to radius one, follow the circle in increasing angle to $\vartheta$ and return to infinity on that ray. The logarithm has the indicated continuous angles. The reciprocal Gamma integral gives, for integer $d\ge0$ and $w=\xi/z$ nilpotent,
$$
 \frac{1}{2\pi i z}\int_{\mathcal H} e^{h/z}h^{d-w}\,dh
 =\frac{z^{d-w}}{\Gamma(w-d)}
 = z^{-w}\frac{\xi/z}{\Gamma(1+w)}
              \prod_{p=1}^{d}(\xi-pz). \tag{7}
$$
For example, after scaling and contour deformation, take the rays just below and above the negative axis and shrink the circle. For $w$ near zero their difference gives $\sin(\pi(w-d))\Gamma(1+d-w)/\pi$. Euler reflection and the Gamma recurrence give (7), which then applies to the Taylor series in $w$.

Apply the product of these transforms to
$Z_X(\tau_X+\sum_j \xi_j\log h_j,z)$.
The term of degree $\beta$ contains exactly $\prod_j h_j^{d_j-\xi_j/z}$ in addition to its original value. The normal sequence gives
$$
 R_Y(z)=\iota^*\left(R_X(z)\prod_j z^{-\xi_j/z}/\Gamma(1+\xi_j/z)\right).
$$
In (7), $\prod_j \xi_j$ effects integration over $Y$ and $z^{-l}$ changes $z^N$ to $z^n$. The remaining finite products give $I_V$. We conclude that
$$
 \frac{1}{(2\pi i z)^l}
 \int_{\mathcal H^l} e^{\sum_j h_j/z}
       Z_X\left(\tau_X+\sum_j \xi_j\log h_j,z\right)\,dh
     =e^{-c/z} Z_Y(\tau,z). \tag{8}
$$

## Convergence

For fixed $z>0$ the norm of $B_\beta(-z)$ is bounded by $C^{1+H\cdot\beta}/(c_1(X)\cdot\beta)!$. Indeed the $D_i$ are nilpotent and the nonzero integer factors give up to exponential constants the quotient of products of negative-entry factorials by products of positive-entry factorials. If the absolute negative total is $s$ and the positive total is $t$, this is at most $m^t s!/t!\le m^t/(t-s)!$. All degrees and absolute entries are bounded by constants times $H\cdot\beta$ on the Mori cone, by ampleness. The inserted products have at most a further exponential times $\prod_j d_j!$. Absolute integration of $|h_j|^{d_j}$ on the Hankel rays with the decaying exponential, also allowing the bounded-degree logarithm polynomials from $h_j^{-\xi_j/z}$, costs at most $C^{1+d_j}d_j!$ for each $j$. Thus either forming the section series or integrating the ambient series termwise leaves a bound $C_1^{1+H\cdot\beta}/(H\cdot\beta)!$. The number of integral classes up to a fixed ample degree has polynomial growth. This justifies (8), also locally uniformly in logarithmic parameters.

For real positive $h_j$ the toric structure sheaf period in (8) is
$$
 \int_{\mathbb R^N}
         \exp\left(-\sum_i x_i(y)h^{a_i}/z\right)\,dy
$$
by [Iritani, Theorem 5.7 with no defining bundles](https://arxiv.org/pdf/1101.4512v3#page=23). Indeed $\alpha_i h^{a_i}$ lift precisely the shifted logarithmic parameters. On $|\arg h_j|\le\vartheta$, every monomial $h^{a_i}$ has argument of absolute value at most $A\vartheta<\pi/2$. This proves the same identity by holomorphy, using a slightly larger sector if necessary. On the actual product paths all $|h_j|\ge1$, so the absolute toric integrand is bounded by $\exp(-\cos(A\vartheta)\sum_i x_i(y)/z)$, integrable by completeness of the fan. The remaining exponential in (8) decays on the rays. Fubini now gives (2).

Logarithmic parameter derivatives can be taken under the integral at $z>0$. They give sums with amplitudes polynomial in $z^{-1}$, $x_i(y) h^{a_i}$ and derivatives of the finite correction $c$. This is the amplitude class used in the [sector estimate](sector.md). This step uses the toric integral only where all its coefficients have positive real part.
