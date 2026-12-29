# A positive integral for the inverse fundamental matrix

We use the notation of [the flag theorem](perron.md). For $t>0$ write
$$
 M_X(t;\sigma)=\big(S_X(\sigma,1/t)t^{\mu_X}t^{-\rho}\big)^{-1}
              =t^\rho t^{-\mu_X}S_X(\sigma,1/t)^{-1}.
$$
Define $M_Y$ in the same way, with $c_1(Y)=\iota^*H$. Write $\Gamma_E=\prod_j\Gamma(1+\xi_j)$ in ambient cohomology. We claim the following matrix identity for any even class $\phi$:
$$
 e^{ct}M_Y(t;\tau_Y)V_\phi(1/t)=
 t^{l/2}\iota^*\left(\Gamma_E^{-1}
       \int_{h>0} e^{-t\sum h_j} M_X(t;\sigma(h))\phi\,dh\right).
                                                               \tag{18}
$$
Here $V_\phi$ is the tangent vector polynomial from [equation (7)](lefschetz.md#the-derivative-at-the-divisor-slice). In particular $V_1=1$. It is important to use the inverse fundamental matrix. A transform of the flat Gamma column itself has reciprocal Gamma factors and a different cycle.

## Identity and convergence

Apply the divisor expansion (8) of [the tangent calculation](lefschetz.md). After the action of $t^{-\mu_X}$ the classical exponential becomes $e^\sigma$. Thus replacing $\tau$ by $\sigma(h)$ multiplies each degree $\beta$ term by $\prod_j h_j^{\xi_j+d_j}$ with $d_j=\xi_j\cdot\beta$. In the finite cup algebra
$$
 \frac t{\Gamma(1+\xi_j)}
   \int_0^\infty e^{-t h} h^{\xi_j+d_j}\,dh
     = t^{-\xi_j}\prod_{a=1}^{d_j}\frac{\xi_j+a}{t}.
$$
The class powers $t^{-\xi_j}$ change $t^\rho$ to $t^H$. The products on the right are exactly what $t^{-\mu_X}$ makes of the factors $\xi_j+a/t$ modifying $S_X^{-1}$. The dimension factor changes from $t^{N/2}$ to $t^{n/2}$ after multiplying by $t^{-l/2}$. Combining this with (7) proves (18), including the sign of $c$.

For $t\ge1$, $s=\sum h_j$, each degree $k=\rho\cdot\beta$ contributes in norm at most
$$
   C(1+t)^K (1+\sum_j |\log h_j|)^K
           \frac{(C t (1+s)^\kappa)^k}{k!}
$$
by [the coefficient bound](lefschetz.md#a-coefficient-bound-with-a-free-input) and $\sum_j d_j\le\kappa k$. The constants can absorb the polynomial number of degrees and are locally uniform in the divisor parameters, including bounded imaginary parts. This proves absolute convergence, also for each fixed smaller $t>0$. After integration the region $s>R$ is exponentially negligible for $R$ large since $\kappa<1$. The finite logarithmic singularities at coordinate zero are integrable.

## Uniform estimates on the ambient matrix

We detail the elementary matrix argument used twice below. Suppose $A$ has a simple strictly rightmost eigenvalue $E$, is self-adjoint for a nondegenerate symmetric bilinear form and $\mu$ is skew-adjoint. For any invertible fundamental matrix with $M'=M(A-\mu/t)$,
$$
             e^{-t E}M(t)=L+O(1/t),\qquad
             \operatorname{rank}L=1,\quad LA=E L .          \tag{19}
$$
The estimates and continuity of $L$ are local uniform statements for continuous parameters with the stated properties and continuously varying invertible initial data. Indeed the simple projector satisfies $P\mu P=0$. In any row of the normalized solution write $a,b$ for the components on the simple line and its invariant complement. Choose a local Hermitian norm on the complement with negative definite Hermitian part for the shifted generator, possible by rescaling the Jordan blocks at the center and using continuity. For all sufficiently large $t$,
$$
 |a'|\le C\|b\|/t,\qquad
 (\|b\|)'\le-\delta\|b\|+C|a|/t
$$
using upper derivatives as needed. The derivative of $|a|^2+\|b\|^2$ is bounded above by $C't^{-2}(|a|^2+\|b\|^2)$ by absorbing the mixed terms. Integration gives boundedness, then convolution gives $b=O(1/t)$ and $a$ converges with error $O(1/t)$. To see that some limit is nonzero, start a row at a sufficiently large $R$ with $a=1,b=0$. The same estimates give boundedness independently of $R$, $\|b\|\le C''/t$ for $t\ge R$ and total change of $a$ at most $C'''/R$. This row is a constant combination of the given fundamental rows. This proves (19) also when $E$ is complex.

For $M_X$ at real parameters the nonzero matrix $L_X$ has image $\mathbb C\widehat\Gamma_X$. Indeed $L_X1\ne0$ because the simple projector is multiplication by its nonzero value at the unit, and
$$
                 M_X(t;\sigma)1=t^{N/2}J_X(\sigma+\rho\log t,1).
$$
Use the ambient Gamma result of [the Perron argument](perron.md#the-perron-derivatives) and [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). In this normalization $L_X1=C_X(\sigma)\widehat\Gamma_X$ with $C_X>0$ by scalar positivity. For both $X$ and $Y$ one may use [Johnston, Theorem 1.1 and Corollary 5.3](https://arxiv.org/pdf/2501.01408v3#page=14) since their anticanonical bundles have smooth divisors by generation and Bertini.

We also need a bound up to faces $h_j=0$, where a uniform estimate based on simplicity could fail. The matrix $A_X(\sigma(h))$ extends continuously to the closed box $0\le h_j\le R$ since its entries are polynomials in the weights with nonnegative exponents. Its spectral abscissa is the continuous extension of $E$. For every $\delta>0$ on this box,
$$
 \|M_X(t;\sigma(h))\|\le C_\delta
 (1+\sum|\log h_j|)^K e^{(E(\sigma(h))+\delta)t},\qquad h_j>0. \tag{20}
$$
For each matrix choose a Hermitian norm with logarithmic growth bound less than its spectral abscissa plus $\delta/3$, by Jordan scaling. This norm works with loss $2\delta/3$ on a neighborhood by continuity. Use a finite cover and integrate the row equation starting at 1, absorbing $O(1/t)$ into the remaining loss and a constant. The initial norm bound follows from the degree estimate. The same reasoning applies to complex parameters on compact boxes, using the actual spectral abscissa at each point.

## The leading matrix on the section

Let $V=\iota^*H^{\rm even}(X)$. It is invariant with nondegenerate pairing by [the ambient argument](lefschetz.md#detecting-the-section), and is preserved by $\mu_Y$ and the Euler operator. Choose homogeneous lifts $\phi$ of a basis of $V$. Their $V_\phi(1/t)$ form a basis with an invertible triangular limit at infinity by the same argument. We include $\phi=1$ in this choice.

By strict concavity in [the Perron calculation](perron.md#a-contraction-and-strict-concavity) and (20), the part of the bounded box outside a small neighborhood of $h_*$ is exponentially smaller than $e^{tF(h_*)}$ in the integral (18). Use (19) uniformly near $h_*$. Laplace's method, or the change $h=h_*+v/\sqrt t$ and Gaussian domination, gives
$$
 \lim_{t\to\infty} e^{-t(F(h_*)-c)}
             M_Y(t;\tau_Y)V_\phi(1/t)=
 \frac{(2\pi)^{l/2}}{\sqrt{\det(-F''(h_*))}}\,
         \iota^*\big(\Gamma_E^{-1}L_X(\sigma(h_*))\phi\big). \tag{21}
$$
The limiting columns lie on the Gamma line of $Y$ by the tangent-normal sequence. The unit gives a nonzero column of positive rank. Thus the entire normalized matrix on $V$ tends to a nonzero rank-one matrix. In particular
$$
 P_Y(t;\tau_Y)\sim
 \frac{(2\pi)^{l/2}C_X(\sigma(h_*))}{\sqrt{\det(-F''(h_*))}}\,
                  t^{-n/2}e^{(F(h_*)-c)t}.
$$
Since $n>0$ and $P_Y\ge1$, $T=F(h_*)-c>0$. By the nonnegative series comparison in [the scalar proof](transfer.md#scalar-computation), this is exactly the scalar inverse radius.

## Why rank one suffices

Here is a way to exclude a repeated leading spectral value without an assumption on exponential type. Set $A=A_Y|_V$. The normalized matrix limit $L\ne0$ gives $L(A-T)=0$ by the differential equation. Indeed its derivative has the limit $L(A-T)$, which must vanish. Let $m$ be the total algebraic multiplicity of the eigenvalues of $A$ of real part at least $T$. Then $m\ge1$. On the $m$th exterior power take the **additive** induced operators $A^{[m]},\mu^{[m]}$, acting in one factor at a time and summing. They are self-adjoint and skew-adjoint respectively for the determinant pairing. The fundamental matrix there is the ordinary exterior power of $M_Y|_V$.

The sum $u$ of those $m$ eigenvalues is a simple strictly rightmost eigenvalue of $A^{[m]}$. Triangularize $A$. The only selection of $m$ diagonal entries achieving that real part takes every entry above or on the cutoff. This includes the case $m=\dim V$. Hence (19) gives a nonzero limit of the exterior power after normalization by $e^{-tu}$. If $\Re u>mT$, this contradicts boundedness of the exterior power normalized by $e^{-tmT}$. If $\Re u=mT$ and $m>1$, the latter matrix tends to zero because the limiting original matrix has rank one. This again contradicts (19). Thus $m=1$.

The shifted character formula (16) follows by differentiating (15) at its stationary point, since the simple eigenvalue derivative is its divisor character as in (17). This argument takes place on $V$ and does not yet use simplicity on the full space. [The monodromy argument](descent.md) supplies that step. Then (21) and GHIKLS Proposition 6.10 identify the principal class on the whole space. The strong estimate follows by [GHIKLS, Remark 5.15(2)](https://arxiv.org/pdf/2405.16979v4#page=23) or the simple-eigenvalue Laplace construction in [the two-path argument](../conifold/lateral.md).
