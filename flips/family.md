# The extremal connection over a smooth center

Here we calculate both rows of the comparison used in [the transfer](README.md). For a point, [a separate calculation](vertical.md) uses one scalar differential equation and a divided difference. We will keep all the Chern roots, including those of the second normal factor.

## Conventions

Let $X,X'$ be smooth projective and suppose the two blowups fit into a standard flip
$$
 X \xleftarrow{\ p\ } \widetilde X \xrightarrow{\ q\ } X',
 \qquad j:P=\mathbb P_Z(A)\hookrightarrow X,\qquad
 j':Q=\mathbb P_Z(B)\hookrightarrow X'
$$
over smooth connected $Z$. Here $r=\operatorname{rank}A>s=\operatorname{rank}B\ge2$, $m=r-s$, $n=\dim X=\dim Z+r+s-1$. Use lines, projections $\pi,\pi'$, hyperplanes $x,y$, and normal bundles $\mathcal O_P(-1)\otimes B,\mathcal O_Q(-1)\otimes A$. The exceptional divisor $i:E=P\times_Z Q\to\widetilde X$ has normal line $\mathcal O(-1,-1)$. Suppose the contracted curves are exactly the curves in these fibers. Write $a_i,b_j$ for roots, and use
$$
 \begin{split}
 A(x)&=\prod_i(x+a_i),\qquad C(x)=\prod_j(b_j-x),\\
 G(x)&=\prod_i\Gamma(1+x+a_i)\prod_j\Gamma(1-x+b_j),\\
 \rho_A&=c_1(A),\quad \rho_B=c_1(B),\quad \rho=\rho_A+\rho_B,\qquad
 d=c_1(Z)+\rho .
 \end{split}
$$
Thus $A(x)=0$ on $P$, $C(-y)=0$ on $Q$, $c=c_1(X)$ restricts to $d+m x$ and $c'=c_1(X')$ to $d-m y$. Also $p^*c=q^*c'-mE$. The Gamma restrictions are $\widehat\Gamma_Z G(x),\widehat\Gamma_Z G(-y)$. We suppress coefficient pullbacks from $Z$. A function of $x$ on $P$ is reduced modulo $A(x)$, with the analogous convention on $Q$. Write
$$
            \langle D\rangle=\pi_*D(x)=
                   \sum_i \frac{D(-a_i)}{A'(-a_i)}
$$
when the roots are distinct. Equivalently integrate $D(x)/A(x)$ around this cluster. The latter works without distinctness and computes the coefficient of $x^{r-1}$ in the remainder. We may work with small complex roots in these expressions and then take Taylor coefficients. All estimates in roots are uniform in a neighborhood after the indicated subtractions.

## The two vertical inputs

For $V\in K_0(X')$ take
$$
 b=\widehat\Gamma_X\mathrm{Ch}(\mathcal F V),
 \quad b'=\widehat\Gamma_{X'}\mathrm{Ch}(V),\qquad
              \mathcal F=Rp_*Lq^*,\qquad f=q_*p^*.
$$
Here and below $\mathrm{Ch}$ puts $2\pi i$ on every Chern root. Expand $j'^*V=\sum_{a=0}^{s-1} W_a\mathcal O_Q(-a)$ by the projective bundle formula. Put
$$
      b_0(x)=\widehat\Gamma_Z G(x)
                       \sum_{a=0}^{s-1}\mathrm{Ch}(W_a)e^{2\pi i a x}.
$$
The following identities hold for $L=\log t$:
$$
 \begin{split}
    j^*b&=b_0(x),\qquad j'^*b'=b_0(-y),\\
 f(e^{-cL}b)-e^{-c'L}b'
   &=-j'_*\left(e^{-dL}
       \left\langle\frac{H(x)-H(-y)}{x+y}\right\rangle\right),
        \qquad H(x)=b_0(x)e^{-mL x}.                              \tag{46}
 \end{split}
$$
The fraction is a divided difference before reduction.

To prove these identities without assuming extensions of the $W_a$ to either variety, use the equality in $K_0(\widetilde X)$
$$
 p^*\mathcal F V=q^*V-
    i_*\sum_{a=0}^{s-1} W_a\mathcal O(0,-a)
                            \sum_{k=0}^{a-1}\mathcal O(k,k).
$$
Indeed restriction of the right hand side to $E$ telescopes to $\sum_a W_a\mathcal O(a,0)$ by self-intersection. A class with restriction pulled back from $P$ belongs to $p^*K_0(X)$. To see this, subtract the pullback component in Orlov's blowup decomposition. The remaining terms restrict as $(1-M^{-1})\sum_{l=1}^{s-1} M^l u_l$ with $M=\mathcal O(-1,-1)$ and $u_l$ from $P$. In the free basis $1,M,\ldots,M^{s-1}$, vanishing of the coefficients in descending positive powers forces all $u_l=0$. Applying $Rp_*$ now gives the identity, since the subtracted terms have twists $-a,\ldots,-1$ on the $Q$ fibers.

For the Gamma factors, the differential of each blowdown has cokernel the normal bundle of the center modulo the tautological line, on $E$. This follows in coordinates from $(u,v_i)\mapsto (u,u v_i)$. Subtracting the two expressions gives
$$
 p^*TX-q^*TX'=i_*\big(B\mathcal O(-1,0)-A\mathcal O(0,-1)\big).
$$
Ordinary Riemann–Roch for $i$ gives the character of this difference as $i_*$ of
$$
 \frac{\sum_i(e^{a_i+x}-e^{a_i-y})
        +\sum_j(e^{b_j-x}-e^{b_j+y})}{-x-y}.
$$
Hence the difference of logarithms of the Gamma classes is $i_*$ of $(\log G(x)-\log G(-y))/(-x-y)$ by the homogeneous expansion of $\log\Gamma$. For any supported difference $i_*D$, powers use the rule $(i_*D)^k=i_*((-x-y)^{k-1}D^k)$. Exponentiating therefore gives the corresponding divided difference for the Gamma factors. For the modified character in the first identity, the divisor multiplier on applying $\mathrm{Ch}$ to $i_*$ is $(1-e^{2\pi i(x+y)})/(-x-y)$. Thus the telescoping sum gives the divided difference of $e^{2\pi i a x}$ and $e^{-2\pi i a y}$ with denominator $-x-y$. The exponential $e^{-cL}$ has the same rule since $p^*c-q^*c'=-mE$. Multiply by the product rule for differences and push by $q$ to get (46).

For the other inputs take $U\in K_0(Z)$ and $\Phi_k U=j_*(\mathcal O_P(k)\otimes\pi^*U)$. Riemann–Roch gives
$$
  \widehat\Gamma_X\mathrm{Ch}(\Phi_k U)
       =j_*\left(\widehat\Gamma_Z\mathrm{Ch}(U)\,
                   G(x)e^{2\pi i kx}
                    \prod_j\frac{1-e^{-2\pi i(b_j-x)}}{b_j-x}\right).
                                                                    \tag{47}
$$

## One scalar equation over the center

Use only contracted degrees with line weight one, and suppress the common scalar $(2\pi)^{-n/2}$. For a flat column $Y$ with initial Gamma-corrected index $b$ write $F=t^{-\mu_X}Y$, $t=1/z$, $L=\log t$. The vertical operator is
$$
          c\star=c\cup+m\,j_*\pi^*\pi_* j^* .
$$
Indeed the positive-degree evaluation image lies in $P\times_Z P$, of dimension $n-1+m$, while the two-point virtual dimension in degree $e$ is $n-1+me$. At degree one a general pair in the same fiber determines a unique unobstructed line. The fiber tangent is convex, the pulled-back base tangent is trivial and all normal summands are $\mathcal O(-1)$. Thus the pushforward at degree one is the fundamental cycle with multiplicity one. Use the divisor equation.

Put $T=t^m=e^\lambda v$ with a specified imaginary logarithm $\lambda$ and $\log v=mL-\lambda$. Set $R(v)=e^{dL}\pi_*j^* F$. Because the correction has codimension shift $1-m$, the time equation reduces to
$$
 \begin{split}
 F&=e^{-cL} b-e^\lambda j_*\left(e^{-dL}x_v\right),\qquad
        x_v=v^{-x}\int_0^v z^x R(z)\,dz ,\\
 R(v)&=\langle e^{-\lambda x}v^{-x} j^*b\rangle
     -e^\lambda\int_0^v \langle C(x)(z/v)^x\rangle R(z)\,dz.
                                                                    \tag{48}
 \end{split}
$$
Indeed $T\partial_T F=-(c/m)\cup F-T j_*\pi^*\pi_*j^* F$ and $e^{cL}F\to b$ at zero. The integral equation determines the solution uniquely among functions bounded near zero by $O(|v|^{-1/4})$ on rays, after taking roots sufficiently small. In the norm weighted by $|v|^{1/4}$ the integral term costs $O(|v|)$ on short intervals by the contour formula for the bracket.

For both types of inputs we will give a function $\psi$ with
$$
      \psi(u+1)=e^\lambda\frac{A(u)}{C(u)}\psi(u),\qquad
      A(x)\psi(x)= e^{-\lambda x}j^*b
                       \quad \bmod A(x).                           \tag{49}
$$
The second statement concerns the regular function after multiplication. The solution is
$$
                  R(v)=\frac1{2\pi i}\int_{\Re u=1/2}
                                       v^{-u}\psi(u)\,du.           \tag{50}
$$
In fact the bracket of $C(x)/(1-u+x)$ is $-C(u-1)/A(u-1)$ by partial fractions, since $s<r$. Substitution makes the second term of (48), including its sign, equal to (50) integrated on $\Re u=-1/2$. The first term accounts for the residues at $-a_i$ by (49). Decay and the absence of other poles in the strip are checked below. The contour shift also proves the required bound at zero.


## The row for $X'$

Use $\lambda=(s-1)\pi i$. By linearity suppress the common $\widehat\Gamma_Z\mathrm{Ch}(W_a)$ and take one term of (46). Its function for (49) is
$$
 \psi_a(u)= e^{(2a-s+1)\pi i u}
       \prod_i\Gamma(u+a_i)\prod_j\Gamma(1-u+b_j).
$$
The recurrence is immediate. In bounded vertical strips away from poles, Stirling gives exponential decay at least $e^{-\pi(1+m/2)|\Im u|}$ times a polynomial, since $0\le a<s$. Use a small sector around $v>0$. The poles in the initial shift are the $-a_i$. Moving right to $5/2$ crosses the two clusters at $1+b_j,2+b_j$. Using (49), the first cluster gives
$$
 R(v)=-e^\lambda v^{-1}
          \sum_{b_j}\operatorname{Res}_{u=b_j}
              \frac{v^{-u} e^{-\lambda u} b_0(u)}{C(u)}\,du
          +O(|v|^{-2+\epsilon})
$$
for any fixed small $\epsilon>0$ and roots sufficiently small. Restore the suppressed common factors in this formula. The second cluster costs $O(|v|^{-2}(1+|\log v|)^C)$ in cohomology, by the same residues after Taylor expansion at zero roots.

By Fourier inversion in $\log v$, first on a common strip such as $-3/4<\Re x<-1/4$,
$$
       \int_0^\infty z^x R(z)\,dz
               =\psi(1+x)=e^\lambda e^{-\lambda x}b_0(x)/C(x).
$$
Indeed (50) may be moved to any of the corresponding vertical lines, and the endpoint estimates justify inversion. Subtract the first cluster on the tail to continue to small $x$. This gives
$$
 \begin{split}
 x_v&=e^\lambda\left(\frac{H(x)}{C(x)}
       +\sum_{b_j}\operatorname{Res}_{u=b_j}
                  \frac{H(u)}{C(u)(u-x)}\,du\right)
                       +O(|v|^{-1}(1+|\log v|)^C)\\
    &=e^\lambda\frac{H(x)-H_{<s}(x)}{C(x)}
                       +O(|v|^{-1}(1+|\log v|)^C),                 \tag{51}
 \end{split}
$$
where $H_{<s}$ is the unique remainder of degree less than $s$ modulo $C$. First take distinct roots and the sum of the residues at the $b_j$ alone. The difference quotient in the last expression is jointly regular, by interpolation or by the contour around all $b_j$ **and** $x$. The tail after subtraction converges uniformly for small roots and small $x$. For its cohomology coefficients use the second cluster estimate just given, or take the Taylor derivatives on contours of radii $O(1/(1+\log |v|))$ in the roots. The formula continues to the sector by deformation of rays.

For any $D$ on $P$, the excess bundle on $E$ is $B\mathcal O(-1,0)$ modulo $\mathcal O(-1,-1)$, with top Chern class $-(C(x)-C(-y))/(x+y)$. Thus
$$
                    f j_*D=-j'_*\left\langle
                     \frac{C(x)-C(-y)}{x+y}D(x)\right\rangle .
$$
Insert (51) in (48). Since $e^{2\lambda}=1$, the correction cancels (46). Indeed $H_{<s}(-y)=H(-y)$ on $Q$ and the bracket kills the divided difference of $H_{<s}$ since its degree in $x$ is at most $s-2<r-1$. We have proved
$$
       F=O((1+|\log t|)^C),\qquad
       f F=e^{-c'L}b'+O(|t|^{-m}(1+|\log t|)^C) .                 \tag{52}
$$

## The rows for $Z$

For (47) put
$$
    \theta_k=(2k+s)\pi/m,\quad
    \lambda=i m\theta_k,\quad w=e^{-i\theta_k}t,\quad v=w^m .
$$
Write $b=j_*(\widehat\Gamma_Z\mathrm{Ch}(U)\,b_k(x))$ using (47) and suppress the base factor in this calculation. By Gamma reflection, (49) now holds with
$$
  \psi(u)=e^{-\lambda u}G(u)e^{2\pi i k u}
                  \frac{\prod_j(1-e^{-2\pi i(b_j-u)})}{A(u)}
    =(-2\pi i)^s e^{-\pi i\rho_B}
                  \frac{\prod_i\Gamma(u+a_i)}{\prod_j\Gamma(u-b_j)}.
$$
In particular $\psi(1+x)=e^\lambda e^{-\lambda x} b_k(x)$. Stirling gives exponential decay with rate $\pi m/2$ in (50) before the factor $v^{-u}$. The first shift again crosses just the $-a_i$. There are no poles to the right. Mellin inversion as before, now continued to all small $x$ by arbitrary decay along rays, replaces the integral in (48) by the complementary tail:
$$
 F=j_*\left(e^{-dL}\widehat\Gamma_Z\mathrm{Ch}(U)\,
             e^\lambda v^{-x}\int_v^\infty z^x R(z)\,dz\right).    \tag{53}
$$
Here $R$ still omits the base factor. In this formula $e^{2\lambda}=1$ is essential.

We give details for a uniform estimate on closed subsectors $|\arg w|<\pi/2$. Let
$$
   K_m=\frac{(2\pi)^{(m-1)/2}}{\sqrt m}.
$$
The inverse Mellin transform at $v=w^m$ of the last Gamma quotient without its scalar factor in $\psi$ is
$$
         K_m e^{-mw}w^{\rho-(m-1)/2}(1+O(1/|w|)).                 \tag{54}
$$
Here is one integral proof which also handles $m=1$. Increase every denominator argument by one first. Pair the corresponding numerators with indices $m+j$ to obtain $s$ beta integrals in $0<u_j<1$ with factors
$$
       u_j^{a_{m+j}-1}(1-u_j)^{-a_{m+j}-b_j}
                              /\Gamma(1-a_{m+j}-b_j).
$$
The other $m$ numerator factors give the multiplicative convolution of $y^{a_i}e^{-y}$, evaluated at $v/\prod_j u_j$. Substitute $y_i=w e^{l_i}$ for $i\le m$, with $l_1,\ldots,l_{m-1}$ real and $l_m=-\sum_{i<m}l_i-\sum_j\log u_j$. This yields the phase $w\sum_i e^{l_i}$, the measure $\prod_{i<m}dl_i$ and multiplier $w^{\sum_{i\le m}a_i}e^{\sum_{i\le m} a_i l_i}$. Fourier inversion gives the identity for positive $w$ and the integral continues it to $\Re w>0$.

The phase divided by $w$ has its unique minimum $m$ at $l_i=0$, $u_j=1$. It dominates $m(\prod u_j)^{-1/m}$ and grows exponentially in the maximum of the $|l_i|$, since their sum is nonnegative. The tangential Hessian is $I+\mathbf 1\mathbf 1^\top$ of determinant $m$ and all inward derivatives in $1-u_j$ are one. The Gaussian integrals therefore give $K_m w^{-(m-1)/2}$. Each endpoint contributes $w^{-1+a_{m+j}+b_j}$ after its Gamma normalization. For the error, near the minimum shift all $l_i$ by their common mean and use an analytic Morse change in the first $m-1$ variables. The linear odd part integrates to zero. The remaining quadratic terms and the terms linear in $1-u_j$ have relative size $O(1/|w|)$ by the corresponding absolute Gaussian and Laplace moments. In the normal exponent the quadratic remainder costs $O(|w|\sum (1-u_j)^2)$ under a weaker exponential bound, with the same relative estimate. Outside a fixed neighborhood there is exponential gain. These bounds hold uniformly for small complex roots.

Finally apply $\prod_j(-v\partial_v-b_j)$ to undo the increased denominators. Each factor contributes $w$ to leading order, restoring $w^s$. For the remainder after extracting the exponential and the indicated powers use Cauchy estimates on a slightly larger sector. This proves (54) with a relative error holomorphic and uniform in the roots after removing $w^\rho$.

In (53) write $z=(w+\xi)^m$, $\xi\ge0$, deforming within the sector. For the coefficient of $x^l$ the multiplier $(z/v)^x$ gives $(m\log(1+\xi/w))^l/l!$. The leading integral uses
$$
     \int_0^\infty m e^{-m\xi}(m\xi)^l/l!\,d\xi=1.
$$
For fixed $l$ the error after extracting $w^{-l}$ is $O(1/|w|)$ by Taylor expansion for $\xi\le |w|/2$ and exponential decay beyond. Since $e^\lambda=(-1)^s$, restoring all factors gives
$$
 F=(2\pi i)^s K_m e^{-mw}w^{(m-1)/2}
   j_*\left(
     e^{-c_1(Z)L-i\theta_k\rho-\pi i\rho_B}\widehat\Gamma_Z\mathrm{Ch}(U)
         \sum_{l=0}^{r-1}x^l w^{-l}(1+O(1/|w|))\right).             \tag{55}
$$
Here the errors are cohomology coefficients on $Z$. To reduce the analytic expression modulo $A(x)$, the terms of power at least $r$ cost $O(|w|^{-r})$ in each coefficient. This follows from the same tail integral with Taylor remainder in $x$ on a fixed circle containing all $-a_i$, and bounded interpolation by contours. Cauchy in the roots now permits all coincidences. The surviving divisor shift contains $\pi i\rho_B$ in addition to $i\theta_k\rho$. Both will be needed in the formal comparison.
