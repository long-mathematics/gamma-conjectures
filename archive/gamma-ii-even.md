---
title: "Gamma II for even-dimensional intersections of two quadrics"
subtitle: "A proposed proof by matching two asymptotic scales"
date: "15 December 2026 · Research draft for independent review"
geometry: margin=1in
fontsize: 11pt
header-includes:
  - \setlength{\emergencystretch}{3em}
---

## 1. Scope and normalization

Let $X\subset\mathbb P^{2n+2}$ be a smooth complex intersection of two quadrics, $n\ge2$. Put
$$
 r=2n-1,\qquad m=2n+3=r+4,\qquad k=\lceil n/2\rceil .
$$
The claim in this draft concerns the full asymptotic basis for this family. The companion note on reconstruction addresses the general problem conditionally. The surface case is covered independently by the result for del Pezzo surfaces in [HK].

**Proposed theorem.** Assume the special correlator of [Hu, Conjecture 1.5] is $(-1)^n/2$ in the real marking of [Hu, Section 7.1]. Then $X$ satisfies Gamma Conjecture II in the sense of [GGI, Conjecture 4.6.1].

For $n=2$ the input is [Hu, Theorem 1.6]. The companion draft [C] proposes a proof in every dimension. The two arguments can be audited separately. This version includes the metric correction to the earlier fourfold analysis in Section 6.

Use inverse Gamma framing. A class $v$ denotes the section
$$
 s_v=(2\pi)^{-n}S(\tau,z)z^{-\mu}z^{c_1(X)}
 \widehat\Gamma_X\operatorname{Ch}(v),
 \qquad \operatorname{Ch}_j=(2\pi i)^j\operatorname{ch}_j .
$$
Here $S$ is the Gromov–Witten calibration, $\mu|_{H^{2j}}=j-n$, and $\star$ denotes the quantum product. Use [GGI, Sections 2–4] for sectors, mutations and the pairing
$$
 (s_v(e^{-\pi i}z),s_w(z))_X=\chi(v,w).
$$
Along a parameter curve the equations are $z\partial_t s=-C_t s$, with $C_t$ multiplication by its velocity, and $z\partial_z s=(E\star/z-\mu)s$ with Euler field $E$. Use the real logarithm at positive $z$.

The proof first places the exterior columns by growth. In the residual block $m$ eigenvalues split from the center on scale $t^2$. Two more split from each other on scale $t^{m/2}$. A Gaussian integral fixes the primitive projection of the first central class. A Bessel matching calculation fixes its remaining ambient parameter, including a complex phase for odd $n$. Section 8 proves integrality. Section 9 realizes all columns simultaneously.

## 2. Exterior flags

Use the real primitive marking with $[\Pi]=H^n/4+\tfrac12\sum_i\varepsilon_i$ for a maximal plane. Set
$$
 \lambda=\begin{cases}1& n\text{ even},\\ i& n\text{ odd},\end{cases}
 \quad v_i=\lambda\varepsilon_i,\qquad
 c=\langle v_1,\ldots,v_m\rangle_{0,m,n}
 =\begin{cases}1/2& n\text{ even},\\ -i/2& n\text{ odd}.\end{cases}
$$
The $v_i$ have identity Poincaré matrix. Put $a=2\sqrt{2c}$, taking argument zero or $-\pi/4$. By [Hu, Theorem 1.1 and Corollary 5.4] the genus-zero product converges and $\langle v_i,v_i,v_j,v_j\rangle_{0,4,1}=1$ even for $i=j$. The action of $W(D_m)$ by even signed permutations preserves the calibrated theory.

At the small point and Novikov variable one, the quantum powers of $H$ through $r-1$ are ordinary, the next two are $H^r+4$ and $H^{r+1}+12H$, and $H^{\star(r+2)}=16H^{\star2}$. Also $H\star v_i=0$. These are the small complete-intersection formulas [Hu]. The zero factor has identity and socle generator
$$
 e_0=3/4-H^r/16,\qquad p_0=H^{r+1}/4-H=-4H\star e_0 .
$$
Both are null with $(e_0,p_0)=1$, and $v_i\star v_j=\delta_{ij}p_0$. The exterior Euler eigenvalues are $T e^{-2\pi i j/r}$ with $T=r16^{1/r}$.

Choose a small negative $\theta$ and phase $\phi=\theta-\pi/2$. Order by decreasing $\operatorname{Re}(e^{-i\theta}u_j)$ for Euler eigenvalues $u_j$. Take representatives $1-k\le j\le r-k$ for the exterior labels. Their positive group is $1-k,\ldots,k-1$ and negative group $k,\ldots,r-k$. Gamma I [SS, Proposition 7.8] and the Laplace representation [GGI, Proposition 3.4.8] bound $s_{\mathcal O}$ at the small point by a power of $|z|^{-1}$ times $|e^{-T/z}|$ on fixed rays of argument in $(-\pi/2,\pi/2)$. Index rotation gives
$$
 s_{\mathcal O(j)}(z)=e^{2\pi i j\mu/r}s_{\mathcal O}(e^{2\pi i j/r}z)
$$
by the degree constraint and $c_1=rH$. Use ray $\theta$ for the positive group and ray $\theta-\pi$ for the negative group. The rotated arguments lie in the indicated interval. Parameter transport costs at most $\exp(C\|\tau\|/|z|)$. Take the loss and all projection changes smaller than a quarter of the fixed exterior gaps, counting zero once.

At a nearby tame point the positive estimates place each line class in the prefix ending at its label, by expanding in asymptotic columns on ray $\theta$. The negative estimates, paired on the opposite ray against each strictly earlier canonical column, give zero by decay and hence membership in the suffix beginning at that label. The line classes are independent, so the corresponding nested spans coincide. A semiorthonormal basis is determined on these flags up to signs by triangular elimination. At a semisimple coalescence use the continuous extension, with equal-value columns mutually orthogonal and labeled by the idempotents [GGI, Sections 2.5–2.6].

Start with the pencil decomposition [K, Corollary 5.7] twisted to have lines $\mathcal O(k),\ldots,\mathcal O(k+r-1)$ after its residual category. Move the last $2k-1$ lines to the front by Serre rotation. The two groups are now in increasing integer order within each group. To realize the desired prefix flags, select labels from the left in projection order and move each selected object left past unselected ones by $(A,B)\mapsto(B,R_B A)$. Unselected classes retain their original values modulo the selected span. For the suffix flags proceed from the right with $(A,B)\mapsto(L_A B,A)$. Thus the exterior flags are realized without changing the residual category. Serre duality gives its framed space
$$
 B=\{y:\chi(\mathcal O(j),y)=0,\ k\le j\le k+r-1\}.
$$

## 3. The scaled quantum algebra

Set $\tau=t\sum a_i v_i$ for nonzero complex $a_i$. The calculations are locally uniform in $(a_i)\in(\mathbb C^*)^m$. Let $Q(t)$ be the projection onto the whole zero cluster for Euler multiplication. It is holomorphic, self-adjoint and multiplication by $e=Q1$. Put
$$
 X_i=Qv_i-ta_i e,\quad V_i=X_i/t,\quad R=Qp_0/t^2 .
$$
Use the basis $(e,V_i,R)$ on the punctured disc, with metric $t^2(\ ,\ )$ and trace $t^2(e,-)$. The algebra and metric extend to zero in this basis and are holomorphic in $t^r$.

Indeed under $t\mapsto\omega t$, $\omega^r=1$, the map $D|_{H^{2j}}=\omega^{-2j}$ identifies the products by the dimension axiom, since the output degree of an order-$l$ product term differs from the sum of input degrees by $(n-1)l$ modulo $r$ and $-2(n-1)\equiv1\pmod r$. The basis transforms by $D$ and the scaled metric is invariant. In the unscaled basis $(e,X_i,Qp_0)$ the weights are $0,1,2$. A structure coefficient from weights $i,j$ to $k$ must vanish through order $i+j-k-1$ to avoid poles. For $r\ge5$ the congruence gives this directly. For $r=3$ it does so except for a possible constant at difference three or linear term at difference four. The constants vanish by the small algebra and the linear term in the scalar component of $Qp_0\star Qp_0$ vanishes by Weyl invariance. For the metric the only possible poles are in the $V_i,R$ and $R,R$ entries. Their constant numerators vanish at zero and the latter has no linear term. The limiting $e,R$ pairing is one, the $e,e$ and $e,V_i$ entries vanish, and the $V_i,V_j$ block is the identity.

In the limiting algebra the triple trace of $V_i,V_j,V_k$ is zero unless all indices agree, when it is $-2a_i$. Indeed the fourth tensor gives $\delta_{ij}a_k+\delta_{ik}a_j+\delta_{jk}a_i-2\delta_{ij}\delta_{ik}a_i$, and the shifts subtract the first three terms. Projection off the exterior changes the unscaled primitive triple only by $O(t^3)$ since each exterior primitive evaluation is $O(t)$. Hence $V_iV_j$ for $i\ne j$ is a scalar multiple of $e$. Associativity on three distinct indices makes all these scalars zero. The elements $V_i^2+2a_iV_i$ differ only by multiples of $e$ by their pairings with $e,V_j$. Multiplication by a third $V_k$ makes the differences vanish. Denote the common value by $P_0$. Thus
$$
 V_iV_j=0\ (i\ne j),\quad V_i^2=P_0-2a_iV_i,
 \quad P_0V_i=P_0^2=0,\quad \operatorname{tr}P_0=1.
$$
The limiting algebra is $m$ simple factors and one dual-number factor. On simple factor $i$, $V_i=-2a_i$ and the other $V_j$ vanish. On the central factor $V_i=P_0/(2a_i)$.

Lift these factors analytically in $t^r$ by idempotent lifting using a separating linear combination. Let $e_c$ be the central identity and choose a holomorphic lift $P_*$ of $P_0$ supported there, centered by subtracting half the ordinary multiplication trace on that factor times $e_c$. One can average over the stabilizer of $(a_i)$. Then $P_*^2=D_* e_c$. Put $P=t^2P_*$, so $P$ extends in the original coordinates with $P(0)=p_0$. We claim
$$
 D_*=8c t^r\prod_i a_i+O(t^{2r}).
$$
Take the scaled triple trace of three distinct $V_i,V_j,V_k$. Its term of order $t^r$ is $c\prod_{b\notin\{i,j,k\}}a_b$. In fact this is the order-$(r+1)$ term of the unscaled triple of $X$'s divided by $t$. The primitive triple has this coefficient by the marked $m$-point tensor and sign symmetry. In the full algebra the shifts use only the unit and constant metric. In each discarded exterior factor the evaluation of $v_i$ transforms by the $i$-th sign and the trace weight is sign invariant, since the exterior idempotent is uniquely labeled at zero. The shifted triple with its weight thus transforms by the product of the three signs. At even degree $r+1=m-3$ such a monomial must be the product of the complementary coordinates. Each shifted evaluation has a factor of its own coordinate through degree $m-2$ by the same parity argument. Hence the discarded triple has no such term.

The $m$ simple factors contribute $O(t^{2r})$ to the scaled triple because at least two evaluations vanish at zero. In the central factor $V_i=O(t^r)e_c+((2a_i)^{-1}+O(t^r))P_*$. Its triple contributes $D_* /(8a_i a_j a_k)+O(t^{2r})$ since the trace of $P_*$ tends to one. This proves the claim.

The derivative of each canonical coordinate is evaluation of the parameter velocity on its idempotent. Integration from zero gives the $m$ values
$$
 u_i=t^2\big(\tfrac12\sum a_j^2-a_i^2\big)+O(t^{r+2})
$$
and the central pair
$$
 u_\pm=g(t)\pm a t^{m/2}\sqrt{\prod a_i}(1+O(t^r)),\qquad
 g(t)=\tfrac12t^2\sum a_j^2+O(t^{r+2}).
$$
In particular the equal path $a_i=1$, $t>0$, is semisimple, with the $m$ values equal by permutation symmetry. In the chosen ordering the central columns precede those $m$. The first central column $y$ is fixed in flat framing along this path by isomonodromy. It is permutation invariant because the respective idempotent is fixed and the metric normalization is scalar. The sector for $y$ can be taken to include the positive real $z$ ray. Indeed crossing $\theta=0$ by a small increase only interchanges tied exterior projections within their respective groups, leaving the central column unchanged. Thus at each fixed small $t>0$,
$$
 e^{g(t)/z}s_y(t,z)=O_t(\exp(-\operatorname{Re}(u_+-g)/z))\qquad (z\downarrow0).
$$

## 4. Mellin initial data

For $y\in B$ let $c_i$ be its ordinary primitive Chern character coordinates in the **real** frame and write $F(H)$ for its ambient character. There is a unique two-term polynomial such that, modulo $w^{2n+1}$,
$$
 4\cos^2(\pi w) F(-2\pi i w)=Q_y(w)=A_0 E_w^{k-1}+A_1 E_w^k,
 \qquad E_w=e^{-2\pi i w}.
$$
Indeed with $x=e^{-H}=1-T'$ and $Q(x)=A_0 x^{k-1}+A_1 x^k$, we have $F(-H)=xQ(x)/(1+x)^2$. Hirzebruch–Riemann–Roch gives for an ambient character $G(H)$
$$
 \chi(G)=[(T')^{2n}]\frac{(1+x)^2}{x}G(H).
$$
This follows by the Koszul resolution in projective space or the Todd residue. The rows $\chi(y,\mathcal O(j-r))$ reduce to extraction from $x^{r-j}Q(x)$, a polynomial of degree at most $2n-1$ for all the required $j$. These rows are equivalent by Serre duality to those of Section 2. Dimension gives the assertion.

Put $Z=(1,s_y(0,z))$. The complete-intersection mirror theorem and calibrated $J$-function identity give
$$
 Z=z^{-n}\sum_{d\ge0}\operatorname{Res}_{w=d}
 \frac{\pi^{n+1} Q_y(w)}{2^n\sin^{2n+1}(\pi w)}
 \frac{\Gamma(1+2w)^2}{\Gamma(1+w)^m}z^{-rw}\,dw .
$$
In the pairing with $S(z)^T1$ the degree-$d$ factor before the grading substitution is $\prod_{j=1}^{2d}(2H-jz)^2/\prod_{j=1}^d(H-jz)^m$. Combine $z^{-\mu}$ and $z^{rH}$ and use $w=d-H$ after grading. Reflection gives $(\pi H/\sin\pi H)^{2n+1}\cos^2(\pi H)$ and $\int H^{2n}=4$. The degree-zero term checks the normalization.

The sum is minus the upward vertical integral divided by $2\pi i$ on $-1/2<\operatorname{Re}w<0$. Close to the right on positive half-integer lines. Duplication reduces the Gamma quotient up to an exponential and constant to $\Gamma(w+1/2)^2/\Gamma(w+1)^{2n+1}$. For $\sigma=\operatorname{Re}w>1$ the inverse Gamma power $r$ is bounded by $C e^{r\sigma+r\pi|\operatorname{Im}w|/2}|w|^{-r\sigma-r/2}$ by Stirling. The net vertical decay margin in units of $\pi$ is $2n+1-2k-r/2>0$. This also allows any fixed number of logarithmic derivatives for positive $z$. Shift left to $-3/4$, crossing only the double pole at $-1/2$. With $q_0=Q_y(-1/2)$ and $q_1=Q'_y(-1/2)$ we obtain
$$
 \sqrt z Z=\frac{q_0(-r\log z+r\gamma+2m\log2)+q_1}
 {2^{n+2}\sqrt\pi}+O(z^{r/4}).
$$
The primitive coefficients in the $v_i$ frame of $s_y(0,z)$ are $i^n c_i/\lambda$, since the small calibration is the identity on primitive cohomology by grading and symmetry.

Decompose $Q(0)s_y(0,z)=\sqrt z\, A e_0+\sum B_i v_i+z^{-1/2} C p_0$ and set $K=A+C$. Then
$$
 C=\sqrt z Z+O(z^r|\log z|),\qquad
 K=\kappa+O(z^{r/4}),\qquad \kappa=\frac{q_0}{2^n\sqrt\pi}.
$$
Indeed $z\partial_z(H^j,s)=r(H\star H^j,s)/z+(j-n)(H^j,s)$ gives the remaining ambient components recursively. In particular $(H^r,s)=-4Z+O(z^{r-1/2}|\log z|)$, so $(e_0,s)=Z+O(z^{r-1/2}|\log z|)$. Also $(\mu e_0,s)=-(2n+1)Z/4+O(z^{r-1/2}|\log z|)$, whence $z\partial_z C=-rK/4+O(z^r|\log z|)$. These recurrences give polynomial upper bounds on the sections at zero. A polynomial lower bound uniform on the unit sphere of $B$ follows from the invertible map to $(q_0,q_1,c_i)$ and the displayed bounds.

## 5. Projecting off the exterior modes

On the equal path and $z>0$, every section with class in $B$ satisfies uniformly for $0\le t\le t_0$
$$
 \|(1-Q(t))s\|\le C_1 z\|Q(t)s\|.
$$
Here and below $t_0$ can be decreased independently of $z$. We give the argument because a pointwise asymptotic expansion at fixed $t$ would not suffice.

Write $w=1/z$. The equation is $s_w=(-E\star+\mu/w)s$. Use fixed-in-$w$ block coordinates at $t$ in which the exterior block is diagonal with real parts separated from zero by $4b_0>0$ in absolute value. By a fixed rescaling of the nilpotent at zero and then continuity the cluster generator has norm less than $b_0/2$ in uniformly equivalent coordinates. On $[w_0/2,2w_0]$ take the supremum norm weighted by $e^{-b_0|w-w_0|}$. Denote it by $M$. The weighted exterior endpoint terms are $o(M/w_0)$ by the polynomial initial upper and lower bounds and parameter transport factors $e^{\pm Ct_0w}$, taking $t_0$ small. Variation of constants from the left endpoint for stable modes and the right for unstable modes gives exterior weighted norm $O(M/w_0)$. Variation from $w_0$ for the cluster gives weighted norm at most $C\|Q s(w_0)\|+O(M/w_0)$. Absorption proves the estimate. In particular the exterior coordinates are a linear graph of norm $O(z)$ over the projected space, by dimension.

## 6. The scaled differential equations

On the equal path put $X=\sum X_i$ in the following formulas only, and write
$$
 e^{g/z}Q s_y=\sqrt z A e+B X+z^{-1/2}C P,\qquad
 K=A+C,\qquad x=t/\sqrt z,\quad \rho=a t^{m/2}/z .
$$
All $B_i$ are equal to $B$ at zero. Use $'$ for $d/dx$. The system has the form
$$
 \begin{split}
 A'&=m B-\frac{m\rho^2}{2x}C+E_A,\\
 C'&=-mB+E_C,\qquad B'=2xB-K+E_B .
 \end{split} \tag{1}
$$
For $N=|A|+|C|$ the following bounds hold with uniform constants for $z,t$ small:
$$
\begin{split}
 |E_A|&\lesssim (t^r+t^{r+2}/z+z)|B|+
 (\sqrt z+t^{r+1}/\sqrt z)N+
 t^r|\rho|^2 |C|/x,\\
 |E_C|&\lesssim(t^r+z)|B|+(\sqrt z+t^{r+1}/\sqrt z)N,\\
 |E_B|&\lesssim (\sqrt z+t^{r+1}/\sqrt z)|B|+
 (t+z+t^{r+2}/z)N .
\end{split} \tag{2}
$$
For use at large $\rho$ we specify that the $t^{r+2}/z$ term in $E_B$ multiplies $|C|$ only, and the $t^{r+1}/\sqrt z$ term in $E_C$ multiplies $|C|$ only.

Here are details for reproducing the estimates. In the unscaled frame the centered velocity acts by multiplication by $X+O(t^{r+1})e$. Section 3 gives
$$
 \begin{split}
 X^2&=(-2t+O(t^{r+1}))X+(m+O(t^r))P+O(t^{r+2})e,\\
 e_c&=O(1)e+O(t^{-1})X+O(t^{-2})P,\\
 XP&=O(t^{r+1})P+(m/(2t)+O(t^{r-1}))a^2t^m(1+O(t^r))e_c .
 \end{split}
$$
The $e$ coefficient of $e_c$ is $1+O(t^r)$ by the limiting algebra. Projected frame derivatives in $t$ are bounded. For $X$ the derivative at zero projects to $-me_0$, by differentiating $Q^2=Q$. Its $e$ coefficient is $-m+O(t^r)$ by grading. For $P$ the derivative has $X$ coefficient $1+O(t)$ because $(P,X_i)=O(t^{r+1})$ and $(p_0,\partial_t X_i)=-1$ at zero. Its $e$ coefficient is $O(t^{r+1})$ since $(P,P)=O(t^{r+2})$, $(P,X)=O(t^{r+1})$ and $(P,e)=1+O(t^r)$. In detail $(P,P)=t^2 D_*\operatorname{tr}_{\rm scaled}(e_c)$ and $(P,X_i)=t\operatorname{tr}_{\rm scaled}(P_* V_i)$. The latter trace is $O(t^r)$ by central restriction. The limiting simple idempotents $V_i^2/4$ have scaled trace $1/4$, so the central trace tends to $-m/4$. In particular $(P,P)=-7t^5+O(t^8)$ for $n=2$. This corrects the stronger orders quoted in the earlier fourfold draft. The error bounds already include these contributions. The contribution of $Q'$ on the exterior graph is $O(z)$ in the unscaled frame. Substitution gives (1)–(2), with all apparent quotients at $x=0$ understood by continuity.

## 7. Matching with a uniform error

We prove that for the first central column
$$
 B(0)=\kappa\sqrt\pi/2,\qquad q_1=-4q_0\log(a/2). \tag{3}
$$
All limits are along $z\downarrow0$. The proof keeps a finite endpoint at fixed $t_0$ before passing to the limit.

### 7.1. A terminal inequality

Use a dot for $x\,d/dx$. Put $q=|\rho|$ and $\omega=a/|a|$. In the region $q\ge R$ set
$$
 U=C+mB/(2x),\quad J=K/\rho,\quad V=xB/\rho,\quad
 L=|U|+|J|+|V|.
$$
For every sufficiently large fixed $R$, after taking $t_0$ and then $z$ small, equations (1)–(2) give
$$
 \dot U=-m\rho J/2+O(\varepsilon q L),\quad
 \dot J=-m\rho U/2+O(\varepsilon q L),\quad
 \dot V=x^2(2V-J+O(\varepsilon L)).
$$
Here $\varepsilon$ can be made arbitrarily small by increasing $R$ and decreasing $t_0,z$. To check uniformity use $q/x^2=|a|t^{r/2}$, $t^{r+2}/z=q t^{r/2}/|a|$, and $1/x=o(1)$ uniformly. In $\dot U$ the $m xB$ terms cancel. In $\dot J$ one divides the errors in $xK'$ by $\rho$, and in the fast equation one divides $E_B$ by $\rho$. The two refinements after (2) ensure no extra power of $\rho$ occurs.

Consider the real function
$$
 D=\operatorname{Re}(U\overline J)-(q/x^2)|V|^2 .
$$
Its derivative in $\log x$, divided by $q$, is
$$
 -\tfrac m2\operatorname{Re}(\omega)(|U|^2+|J|^2)-4|V|^2+2\operatorname{Re}(\overline V J)
 +O(\varepsilon L^2).
$$
This is negative definite. At $t=t_0$ the exponential bound of Section 3 makes $D$ exponentially small, allowing powers of $z^{-1}$. Thus at the point $x=X_R$ where $q=R$,
$$
 \operatorname{Re}(U\overline J)\ge |B|^2/R-O(e^{-c_0/z}). \tag{4}
$$
Here $c_0>0$. In particular $|B(X_R)|\le C_R(|K(X_R)|+|C(X_R)|)+o(1)$.

### 7.2. Reduction on a fixed inner interval

Write $X_R=(R/|a|)^{2/m}z^{-r/(2m)}$ and $M=1+\sup_{[0,X_R]}(|K|+|B|+|C|)$. All constants may now depend on $R$. Directly from (2), for some fixed $\nu>0$ (for example $1/m$),
$$
 \int_0^{X_R}(|E_A|+|E_C|)\,dx+\sup |E_B|\le O_R(z^\nu M),
 \qquad \sup |K'|\le O_R(z^\nu M).
$$
For example $t^{r+2}/z=O_R(z^{r/m})$ and $\sup|\rho|^2/x=R^2/X_R$. Solving the $B$ equation backwards and using (4) gives
$$
 \sup |B|\le C_R(1+\sup(|C|+|K|))+O_R(z^\nu M).
$$
Put $F(x)=e^{x^2}\int_x^\infty e^{-s^2}\,ds$. In $L^1[0,X_R]$, and also pointwise at zero,
$$
 B=F K+O_R(z^{\nu/2}M).
$$
Indeed the terminal term is a multiple of $e^{x^2-X_R^2}$ with integral $O(1/X_R)$. The forcing error integrates with the kernel $F=O(1/(1+x))$ and replacing $K(s)$ by $K(x)$ costs at most $\sup|K'|$ times a kernel of first moment $O((1+x)^{-2})$. Extending the constant term to infinity costs another terminal term.

Consequently, with uniform additive errors $O_R(z^{\nu/2}M)$,
$$
 K(x)=K(0)-\frac m2\int_0^x \rho(s)^2 C(s)\frac{ds}{s},
 \qquad C(x)=C(0)-m\int_0^x F(s)K(s)\,ds. \tag{5}
$$
Substitute the first equation into the second. The absolute value of the integral kernel is bounded by $C_m |\rho(s)|^2\log(X_R/s)/s$ since $F(v)\le 1/(2v)$. Its integral is bounded independently of $z$ because $|\rho(s)|^2=R^2(s/X_R)^m$. Gronwall's inequality and the bound for $\sup|B|$ now give
$$
 M\le C_R(1+|\log z|)+O_R(z^{\nu/2}(1+|\log z|)M).
$$
Thus $M=O_R(1+|\log z|)$ and all the accumulated errors tend to zero even after multiplication by any fixed power of $|\log z|$. In particular the first equation of (3) follows.

### 7.3. The logarithmic constant

The integral of $F$ has asymptotic
$$
 \int_0^x F(s)\,ds
 =\tfrac12(\log x+\gamma/2+\log2)+O(x^{-1}).
$$
For example integrate $F(x)=\frac12\int_0^\infty e^{-xv-v^2/4}dv$ and use the constant term at zero of $2^{p-1}\Gamma(p/2)$, or subtract $e^{-v}$ in the resulting logarithmic integral.

Let $d_*=(q_1+4q_0\log(a/2))/(2^{n+2}\sqrt\pi)$. In (5), the part $C(0)-mK(0)\int_0^x F$ for $x=(\rho/a)^{2/m}z^{-r/(2m)}$ tends to
$$
 c_*(\rho)=\kappa(-\log(\rho/2)-\gamma)+d_* .
$$
This uses both the $\log z$ and constant terms of Section 4. On the ray $\rho=\omega q$, $0<q\le R$, this free term is bounded by $C_R(1+|\log \rho|)$ even for $x<1$, by splitting at $x=1$.

After substitution in (5), the kernel in the $\rho$ variable is bounded in absolute value by $|\sigma|\log(R/|\sigma|)$ along the segment from zero to $\rho$, $|\rho|\le R$, and tends to $\sigma\log(\rho/\sigma)$, because $2xF(x)\to1$. Dominated convergence in the Volterra series gives at every fixed $\rho=\omega q$ with $q>0$
$$
 C\longrightarrow C_*(\rho)=c_*(\rho)+
 \int_0^\rho \sigma\log(\rho/\sigma) C_*(\sigma)\,d\sigma,
 \qquad K\longrightarrow-\rho C_*'(\rho).
$$
For clarity the first application of the majorant kernel to $1+|\log\sigma|$ is uniformly bounded, and subsequent iterates are bounded by a constant times the powers of its total mass divided by factorials. The differentiated limit for $K$ follows directly from its integral equation.

The unique solution is $C_*=\kappa K_0(\rho)+d_* I_0(\rho)$ by the modified Bessel equation and its expansion at zero. Taking the limit of (4) gives $\operatorname{Re}(C_*(\omega R)\overline{-C_*'(\omega R)})\ge0$ for every sufficiently large fixed $R$. Here $B(X_R)/X_R\to0$. Since $\operatorname{Re}\omega>0$, the growing term has $I_0'(\omega R)/I_0(\omega R)\to1$ and $K_0$ and its derivative decay. Thus any nonzero $d_*$ violates this inequality. This proves (3).

## 8. The integral central class

Set
$$
 \ell=\log(2c)/(\pi i),\quad b=k-1-\ell,\quad
 \sigma=(-1)^{\lfloor n/2\rfloor}.
$$
Thus $\ell=0$ or $-1/2$ for even or odd $n$. Equations (3) and Section 4 determine the class up to scale. If $q_0=0$, both ambient coefficients and all primitive coordinates vanish, which is impossible. First normalize to $q_0=2^n$. The resulting class $y$ has
$$
 \operatorname{ch}(y)= F(H)+\frac{\sigma}{2}\sum_{i=1}^m\varepsilon_i,\qquad
 F(-H)=2^n(-1)^{k-1}\frac{x^k(1+b+b x)}{(1+x)^2},\quad x=e^{-H}.
$$
Indeed $q_1/(-2\pi i q_0)=\ell$ and $\lambda i^{-n}=\sigma$. In the fourfold case $F(H)=\operatorname{sech}^2(H/2)$ and the class is the plane ideal class by the normal bundle formula.

Hereafter use $T'=1-x$ as in Section 4. The primitive Euler form is the positive dot product in the real coordinates. Therefore
$$
 \chi(y,y)=4^n[(T')^{2n}]\left(\frac{x}{(1+x)^2}+b+b^2\right)+m/4
 =-r/4+m/4=1 .
$$
This proves that the chosen normalization differs from the asymptotic one by at most a sign.

For integrality, test against the following coherent $K$-classes. Write $U=1-[\mathcal O_X(-1)]$.

- Use $U^j$ for $0\le j<n$.
- Use differences of maximal plane sheaf classes realizing a root basis of $D_m$.
- Use $U^j[\mathcal O_\Pi]$ for $0\le j\le n$.

For the second group the difference has pure primitive character, by the normal bundle sequence and primitive annihilation by $H$. The planes have all the even sign choices of the marked half-sum by the coordinate involutions as in [C, Section 5]. Thus these differences generate the roots. The list is unimodular for the Euler pairing. Indeed in the codimension filtration the complementary degrees pair by $\int H^j[\Pi]H^{n-j}=1$ up to sign, while in the middle the determinant has absolute value $4\cdot(1/4)=1$, by projecting the plane orthogonally off $D_m$. These classes span the full even cohomology. Integral Euler tests therefore suffice for membership in the coherent lattice.

For $\chi(y,\mathcal O_X(j))$ the coefficient formula of Section 4 gives an integer immediately, since the denominator $(1+x)^2$ cancels and $2^n b$ is integral. The root tests are integral since the root coordinates have even sum. For a plane twist, projection to $\Pi$ in Riemann–Roch gives ambient contribution $[(T')^n]x^{-j-1}F(-H)$. The primitive contribution is $m\sigma/4$. Thus
$$
 4\chi(y,\mathcal O_\Pi(j))
 =(-1)^{k-1}\sum_{p=0}^n 2^p(n+1-p+2b)
 [(T')^p](1-T')^{k-j-1}+m\sigma .
$$
The term $p=1$ vanishes modulo four since $n+2b$ is even. The remaining residue $(-1)^{k-1}(n+1+2b)+m\sigma$ is zero modulo four in both parities. This completes the integrality proof. By the semiorthogonal decomposition the class is integral in the residual block as well.

## 9. The $m$ labels and the last central column

The action of permutations on the $m$ simple factors on the equal path is the ordinary permutation action by Section 3. Normalize the $m$ idempotents by the same choice of square root of their common squared length. Equivariance and uniqueness give the same permutation action on their canonical columns $Y_i$. They are mutually Euler orthonormal. Their primitive coordinates have the form $\alpha \varepsilon_i+\beta\sum \varepsilon_j$, and their ambient parts coincide. The norm of $Y_1-Y_2$ shows $\alpha^2=1$ because the primitive Euler pairing is the dot product.

Here is a way to determine $\beta$ without computing a central Stokes multiplier. Perturb the positive real $a_i$ slightly so that $a_1<a_2<a_3<\cdots<a_m$, all close to one. The coalescing block labels extend without jumps across this splitting by [GGI, Lemma 2.5.4 and Proposition 2.5.1]. Now rotate $a_1,a_2$ together through an angle $\pi$, leaving the other parameters fixed. The common translation of the cluster does not affect projection order. Take $|\theta|$ sufficiently small that $a_2^2<a_3^2\cos\theta$ and then take $t$ sufficiently small. Throughout the rotation, the last $m-2$ values are strictly later in projection than the central pair and both moving values, by the expansions of Section 3. They keep their mutual order. The scaled simple factors are individually labeled on this path, and the central pair remains split since the product of the $a_i$ never vanishes. Exterior gaps persist. Thus none of the last $m-2$ residual columns undergoes a mutation. One can perturb the path slightly to separate simultaneous wall crossings.

The endpoints are related by the even sign change on the first two primitive directions. Equivariance shows that it fixes the lines of $Y_3,\ldots,Y_m$. For $Y_3$ the components outside the first two positions cannot all vanish because $\alpha\ne0$. So the sign change fixes the vector, giving $\beta=0$. This argument uses only separation of the $m-2$ stationary labels. It places no condition on the braid executed by the other four.

### Coordinates of the residual category

Kuznetsov's decomposition [K, Corollary 5.7], twisted as in Section 2, identifies the residual category with the derived category of the root stack of $\mathbb P^1$ at $m$ points of order two. On the stack use the classes $e_i$ of the shifted nontrivial point simples, $a_0$ of the structure sheaf, and $\delta$ of an ordinary point. The standard full collection has classes $(e_i,a_0,a_0+\delta)$ by the root stack decomposition [BLS]. Its Gram matrix is
$$
 \begin{pmatrix} I_m&\boldsymbol1&\boldsymbol1\\0&1&2\\0&0&1\end{pmatrix}.
$$
Indeed $0\to\mathcal O\to\mathcal O(D_i)\to S_i\to0$ for the reduced root divisor $D_i$ gives the nontrivial simple $S_i$, with $\chi(S_i,\mathcal O)=-1$.

In coordinates $x=\sum n_i e_i+u a_0+t'\delta$, define $c_i=n_i+u/2$ and $s=\sum n_i-2t'$. Then
$$
 \chi(x,x')=c\cdot c'-ruu'/4+(s u'-u s')/2 .
$$
The skew kernel $s=u=0$ is exactly the primitive space, since the latter is Euler orthogonal to ambient cohomology and has dimension $m$. Its integral lattice in these coordinates is $D_m$ (integer vectors of even sum). Section 8 exhibits the geometric primitive lattice as the same $D_m$ by unimodularity. Indeed an integral class with purely primitive character expands in the filtered basis with all lower coefficients zero and with zero plane coefficient. The higher coefficients vanish as well. The two orthonormal coordinate frames differ by a signed permutation, since the shortest nonzero vectors of $D_m^*$ are exactly the signed coordinate vectors. Thus the $c$ coordinates are the ordinary primitive projection up to a signed permutation.

### Realization

By the norm formula each $Y_i$ has $u=0$ and its $c$ is a signed coordinate vector. The first central class $y$ has $c$ coordinates of absolute value $1/2$, so $u(y)=\pm1$. Choose its sign to have $u=1$. From $\chi(Y_i,y)=0$ we obtain $s(Y_i)=\pm1$. Adjust signs and reorder the orthogonal labels so $s(Y_i)=1$. Then $Y_i=e_i$ or $-e_i-\delta$. Write $I$ for the second set. From the same orthogonality $y=a_0-\sum_{i\notin I}e_i+h\delta$ for an integer $h$ by Section 8. The second central column is, up to sign, $y+\delta$. Indeed the common right kernel of the $Y_i$ rows is spanned by $y,\delta$, and triangularity against $y$ and norm one give this formula.

To realize these classes, move the last $m$ columns to the front numerically by right-mutating the central pair through them. Both central classes have pairing $-1$ against each $Y_i$ on the right, so the resulting pair is $y+\sum Y_i$ and its translate by $\delta$. With the above signs this first class has $u=1$ and is in the left annihilator of the $Y_i$. It equals $a_0-\sum_{i\in I}e_i+(h-|I|)\delta$. More explicitly start with the standard collection of point objects followed by $a_0,a_0+\delta$. Tensor by $\mathcal O(\sum_{i\in I}D_i)$ and a coarse twist. The point classes become $Y_i$, and the last pair starts at $a_0-\sum_{i\in I}e_i$ up to a multiple of $\delta$. Apply inverse mutations to move that pair to the front, choosing the coarse twist so that its rank-one first class has the prescribed multiple of $\delta$. Insert the resulting full collection into the decomposition of Section 2. This gives the proposed Gamma II identification.

## 10. What remains to check

This argument uses the special correlator only in Section 3. The independent review of [C] can therefore proceed in parallel with the analytic audit. In this draft the highest-priority checks are the order-$r$ term after projection, the uniform graph estimate in Section 5, the moving frame in Section 6, and the order of limits in Section 7. For odd $n$, the direction of the complex ray fixes the sign of $\ell$. Its effect on the plane tests should be checked independently. The code checks finite identities and normalizations only.

The general problem of [GGI] assumes convergent semisimplicity somewhere and the existence of a full exceptional collection. It asks to realize specific asymptotic classes. Here the pencil supplies both the geometric marking and a residual category whose integral classes can be lifted by explicit mutations. Neither the splitting calculation nor this realization step gives a corresponding argument for an arbitrary Fano manifold.

## References

- [C] *A proposed recursion for Hu’s special correlator*, companion research draft, 15 December 2026.
- [HK] J. Hu, H.-Z. Ke, C. Li and Z. Su, [Gamma conjecture II via global Gamma-I](https://arxiv.org/abs/2606.07418).
- [GGI] S. Galkin, V. Golyshev and H. Iritani, [Gamma classes and quantum cohomology of Fano manifolds](https://arxiv.org/abs/1404.6407), Sections 2–4.
- [Hu] X. Hu, [Big quantum cohomology of even dimensional intersections of two quadrics](https://arxiv.org/abs/2109.11469), Sections 2–3, 5 and 7.
- [SS] F. Sanda and Y. Shamoto, [An analogue of Dubrovin's conjecture](https://doi.org/10.5802/aif.3321), Sections 6–7.
- [K] A. Kuznetsov, [Derived categories of quadric fibrations and intersections of quadrics](https://arxiv.org/abs/math/0510670), Corollary 5.7.
- [BLS] D. Bergh, V. A. Lunts and O. M. Schnürer, [Geometricity for derived categories of algebraic stacks](https://arxiv.org/abs/1601.04465), Theorem 4.7.
- A. Givental, [A mirror theorem for toric complete intersections](https://arxiv.org/abs/alg-geom/9701016), specialized to multidegree $(2,2)$.
