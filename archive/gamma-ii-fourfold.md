---
title: "A two-scale approach to Gamma II for the intersection of two quadrics in projective six-space"
subtitle: "Research draft for independent verification"
date: "15 December 2026"
geometry: margin=1in
fontsize: 11pt
header-includes:
  - \setlength{\emergencystretch}{3em}
---

## 1. Claim and conventions

Let $X$ be a smooth complex intersection of two quadrics in $\mathbb P^6$. This draft proposes a proof of Gamma Conjecture II for $X$. The assertion is restricted to this fourfold. The singular perturbation argument in Sections 5–7 is the most important part to check independently.

Use inverse Gamma framing. A class $v$ denotes the section
$$
 s_v=(2\pi)^{-2}S(t,z)z^{-\mu}z^{c_1(X)}
 \widehat\Gamma_X\operatorname{Ch}(v),
 \qquad \operatorname{Ch}_j=(2\pi i)^j\operatorname{ch}_j .
$$
Here $S$ is the Gromov–Witten calibration, $\mu|_{H^{2j}}=j-2$, and $\star$ denotes the quantum product. Use [GGI, Sections 2–4] for sectors, mutations and the pairing
$$
 (s_v(e^{-\pi i}z),s_w(z))_X=\chi(v,w).
$$
The section equations are $z\partial_t s=-C_t s$ along a parameter curve, with $C_t$ multiplication by its velocity, and $z\partial_z s=(E\star/z-\mu)s$. Use the real branch at positive $z$.

**Proposed result.** There is an asymptotic basis in the order
$$
 \mathcal O_X,\quad I_\Pi,\quad Z,\quad Y_1,\ldots,Y_7,
 \quad\mathcal O_X(1),\quad\mathcal O_X(2)
$$
up to signs, where $\Pi$ is a plane on $X$, $I_\Pi$ denotes its ideal sheaf class and the middle nine classes are realized simultaneously by a full exceptional collection in the residual block. Realization refers to classes. We do not require that the realizing object be isomorphic to the ideal sheaf.

The key is a real primitive deformation. Seven eigenvalues separate on scale $t^2$ while the remaining two separate on scale $t^{7/2}$. The first scale imposes a Gaussian integral condition. The second imposes the logarithmic constant of the modified Bessel function $K_0$. No arithmetic hypothesis on Stokes entries is imposed.

## 2. Exterior columns

Write $H$ for the hyperplane class. Use the real orthonormal primitive basis $v_i$, $1\le i\le7$, of [Hu, Section 7.1], arranged so that
$$
 [\Pi]=H^2/4+\tfrac12\sum v_i .
$$
The group $W(D_7)$ acts by even signed permutations. We use [Hu, Theorems 1.1 and 1.6, Lemma 7.5 and Corollary 5.4] for convergence, the marking and the tensors
$$
 \langle v_i,v_i,v_j,v_j\rangle_{0,4,1}=1
 \quad(\text{including }i=j),\qquad
 \langle v_1,\ldots,v_7\rangle_{0,7,2}=1/2.
$$
Work at Novikov variable one. At the small point the quantum powers of $H$ in degrees three and four are $H^3+4$ and $H^4+12H$, and $H^{\star5}=16H^{\star2}$. Also $H\star v_i=0$. The zero block has identity and socle generator
$$
 e_0=3/4-H^3/16,\qquad p_0=H^4/4-H=-4H\star e_0.
$$
They are null with $(e_0,p_0)=1$, and $v_i\star v_j=\delta_{ij}p_0$. The exterior eigenvalues of Euler multiplication are $T e^{-2\pi i k/3}$ for $k=0,1,2$, $T=3\cdot16^{1/3}$.

Choose a fixed small negative $\theta$, $-\pi/6<\theta<0$, and phase $\phi=\theta-\pi/2$. Order by decreasing $\operatorname{Re}(e^{-i\theta}u_j)$, where $u_j$ are the Euler eigenvalues. At nearby tame parameters the exterior indices are $1,11,12$. Gamma I [SS, Proposition 7.8] and the Laplace integral [GGI, Proposition 3.4.8] give the bound $O(|z|^{-a}|e^{-T/z}|)$ on any fixed ray in the open right half-plane for $s_{\mathcal O}$ at the small point. Index rotation gives
$$
 s_{\mathcal O(k)}(z)=e^{2\pi i k\mu/3}s_{\mathcal O}(e^{2\pi i k/3}z).
$$
This follows from the degree constraint on the calibration and $c_1=3H$. Apply the bound on ray $\theta$ to $k=0$ and on ray $\theta-\pi$ to $k=1,2$. Parallel transport to parameter $\tau$ costs at most $\exp(C\|\tau\|/|z|)$ by the parameter equation. Take this loss and all projection changes smaller than a quarter of the fixed exterior gaps, counting zero once.

The first estimate puts $\mathcal O$ in the first canonical line. Pairing the other two sections on the opposite ray with canonical columns on ray $\theta$ gives zero for each strictly earlier column by exponential decay. By dimension their annihilator conditions identify the last two nested suffix spans. In a semiorthonormal basis a nested prefix or suffix determines the corresponding columns up to signs by triangular elimination. This proves the exterior assertion. The middle space $B$ has equations
$$
 \chi(\mathcal O(j),y)=0\quad(j=1,2,3),
$$
using Serre duality for the first column. We use the same statements at semisimple coalescences by continuous extension. For equal eigenvalues the columns in their block are mutually orthogonal and normalized, with labels from the individual idempotents [GGI, Sections 2.5–2.6].


## 3. The scaled quantum algebra

Set $\tau=t\sum a_i v_i$ for nonzero complex $a_i$. The calculations are locally uniform in $a\in(\mathbb C^*)^7$. Let $Q(t)$ be the projection onto the whole zero cluster for Euler multiplication. It is holomorphic, self-adjoint and multiplication by $e=Q1$. Put
$$
 X_i=Qv_i-ta_i e,\quad V_i=X_i/t,\quad R=Qp_0/t^2 .
$$
Use the basis $(e,V_i,R)$ on the punctured disc, with metric $t^2(\ ,\ )$ and trace $t^2(e,-)$. The algebra and metric extend to zero in this basis and are holomorphic in $t^3$.

Indeed under $t\mapsto\omega t$, $\omega^3=1$, the map $D|_{H^{2j}}=\omega^j$ identifies the products by the dimension axiom. The basis transforms by $D$ and the scaled metric is invariant. In the unscaled basis $(e,X_i,Qp_0)$ the weights are $0,1,2$. A structure coefficient from weights $i,j$ to $k$ must vanish through order $i+j-k-1$ to avoid poles. The congruence gives this except for a possible constant at difference three or linear term at difference four. The constants vanish by the small algebra and the linear term in the scalar component of $Qp_0\star Qp_0$ vanishes by Weyl invariance. For the metric the only possible poles are in the $V_i,R$ and $R,R$ entries. Their constant numerators vanish at zero and the latter has no linear term. The limiting $e,R$ pairing is one, the $e,e$ and $e,V_i$ entries vanish, and the $V_i,V_j$ block is the identity.

In the limiting algebra the triple trace of $V_i,V_j,V_k$ is zero unless all indices agree, when it is $-2a_i$. Indeed the fourth tensor gives $\delta_{ij}a_k+\delta_{ik}a_j+\delta_{jk}a_i-2\delta_{ij}\delta_{ik}a_i$, and the shifts subtract the first three terms. Projection off the exterior changes the unscaled primitive triple only by $O(t^3)$ since each exterior primitive evaluation is $O(t)$. Hence $V_iV_j$ for $i\ne j$ is a scalar multiple of $e$. Associativity on three distinct indices makes all these scalars zero. The elements $V_i^2+2a_iV_i$ differ only by multiples of $e$ by their pairings with $e,V_j$. Multiplication by a third $V_k$ makes the differences vanish. Denote the common value by $P_0$. Thus
$$
 V_iV_j=0\ (i\ne j),\quad V_i^2=P_0-2a_iV_i,
 \quad P_0V_i=P_0^2=0,\quad \operatorname{tr}P_0=1.
$$
The limiting algebra is seven simple factors and one dual-number factor. On simple factor $i$, $V_i=-2a_i$ and the other $V_j$ vanish. On the central factor $V_i=P_0/(2a_i)$.

Lift these factors analytically in $t^3$ by idempotent lifting using a separating linear combination. Let $e_c$ be the central identity and choose a holomorphic lift $P_*$ of $P_0$ supported there, centered by subtracting half the ordinary multiplication trace on that factor times $e_c$. One can average over the stabilizer of $a$. Then $P_*^2=D_* e_c$. Put $P=t^2P_*$, so $P$ extends in the original coordinates with $P(0)=p_0$. We claim
$$
 D_*=4t^3\prod_i a_i+O(t^6).
$$
Take the scaled triple trace of three distinct $V_i,V_j,V_k$. Its term of order $t^3$ is $\tfrac12\prod_{b\notin\{i,j,k\}}a_b$. In fact this is the order-four term of the unscaled triple of $X$'s divided by $t$. The primitive triple has this coefficient by the seven-point tensor and sign symmetry. In the full algebra the shifts use only the unit and constant metric. In the discarded exterior factors the evaluations of $v_i$ have no quadratic term by sign symmetry, and the exterior trace weights have no linear term. Thus the discarded triple, also with shifted factors, has no degree-four term.

The seven simple factors contribute $O(t^6)$ to the scaled triple because at least two evaluations vanish at zero. In the central factor $V_i=O(t^3)e_c+((2a_i)^{-1}+O(t^3))P_*$. Its triple contributes $D_* /(8a_i a_j a_k)+O(t^6)$ since the trace of $P_*$ tends to one. This proves the claim.

The derivative of each canonical coordinate is evaluation of the parameter velocity on its idempotent. Integration from zero gives the seven values
$$
 u_i=t^2\big(\tfrac12\sum a_j^2-a_i^2\big)+O(t^5)
$$
and the central pair
$$
 u_\pm=g(t)\pm2t^{7/2}\sqrt{\prod a_i}(1+O(t^3)),\qquad
 g(t)=\tfrac12t^2\sum a_j^2+O(t^5).
$$
In particular the equal path $a_i=1$, $t>0$, is semisimple, with the seven values equal by permutation symmetry. In the chosen ordering the central columns precede those seven. The first central column $y$ is fixed in flat framing along this path by isomonodromy. It is permutation invariant because the respective idempotent is fixed and the metric normalization is scalar. The sector for $y$ can be taken to include the positive real $z$ ray. Indeed crossing $\theta=0$ by a small increase only interchanges the two negative exterior projections, leaving the central column unchanged. Thus at each fixed small $t>0$,
$$
 e^{g(t)/z}s_y(t,z)=O_t(\exp(-(u_+-g)/z))\qquad (z\downarrow0).
$$


## 4. Initial data by Mellin inversion

For $y\in B$ let $c_i$ be its ordinary primitive Chern character coordinates and write $F(H)$ for its ambient character. There are unique $a,b$ such that, modulo $w^5$,
$$
 4\cos^2(\pi w)F(-2\pi i w)=Q_y(w)=a e^{-2\pi i w}+b .
$$
In fact Hirzebruch–Riemann–Roch expresses the three rows of Section 2, up to a common nonzero factor, as residues of $Q_y(w)e^{(2j-3)\pi i w}/\sin^5(\pi w)$. The frequencies $\pm1,\pm3$ have zero residue. Both displayed monomials satisfy the three rows and dimension gives the assertion.

Write $Z=(1,s_y(0,z))$. The complete-intersection mirror theorem in the index-three case and the calibrated $J$-function identity give
$$
 Z=z^{-2}\sum_{n\ge0}\operatorname{Res}_{w=n}
 \frac{\pi^3 Q_y(w)}{4\sin^5(\pi w)}
 \frac{\Gamma(1+2w)^2}{\Gamma(1+w)^7}z^{-3w}\,dw .
$$
For details, in the pairing with $S(z)^T1$ the degree-$n$ factor before the grading substitution is
$\prod_{j=1}^{2n}(2H-jz)^2/\prod_{j=1}^n(H-jz)^7$.
Combine $z^{-\mu}$ and $z^{3H}$ and use $w=n-H$ after grading. The remaining Gamma factors give $(\pi H/\sin\pi H)^5\cos^2(\pi H)$ by reflection, with $\int H^4=4$. The degree-zero term checks the normalization.

The sum is minus the upward vertical integral divided by $2\pi i$ on $-1/2<\operatorname{Re}w<0$. Close to the right on positive half-integer lines. Duplication reduces the Gamma quotient up to an exponential and constant to $\Gamma(w+1/2)^2/\Gamma(w+1)^5$. Stirling gives superexponential decay in the real part on those lines for fixed $z$, with polynomial factors absorbed by exponential decay in the imaginary part. More explicitly the inverse Gamma cubed contributes at most $C e^{3\sigma+3\pi|\operatorname{Im}w|/2}|w|^{-3\sigma-3/2}$ for $\sigma=\operatorname{Re}w>1$ before the duplication exponential. The trigonometric factor decays as $O(e^{-3\pi|\operatorname{Im}w|})$. Shift left to $-3/4$, crossing only the double pole at $-1/2$. With $q_0=Q_y(-1/2)$, $q_1=Q'_y(-1/2)$, this yields
$$
 \sqrt z Z=\frac{q_0(-3\log z+3\gamma+14\log2)+q_1}{16\sqrt\pi}
 +O(z^{3/4}).
$$
This estimate permits any fixed number of $z\partial_z$ derivatives. The primitive components of $s_y(0,z)$ are $-c_i$ since the small calibration is the identity there by grading and symmetry.

Decompose $Q(0)s_y(0,z)=\sqrt z\, A e_0+\sum B_i v_i+z^{-1/2} C p_0$ and set $K=A+C$. Then
$$
 C=\sqrt z Z+O(z|\log z|),\quad
 K=\kappa+O(z^{3/4}),\qquad \kappa=\frac{q_0}{4\sqrt\pi}.
$$
Indeed $z\partial_z(H^j,s)=3(H\star H^j,s)/z+(j-2)(H^j,s)$ gives the other ambient components recursively. In particular $(H^3,s)=-4Z+O(z^{5/2}|\log z|)$ by the first three equations, so $(e_0,s)=Z+O(z^{5/2}|\log z|)$. Also $(\mu e_0,s)=-5Z/4+O(z^{5/2}|\log z|)$, whence $z\partial_z C=-3K/4+O(z^3|\log z|)$. These recurrences give polynomial upper bounds on the initial sections. A polynomial lower bound, uniform on the unit sphere of $B$, follows from the invertible map to $(q_0,q_1,c_i)$ and the displayed bounds for the projected coordinates.

## 5. Projecting off the exterior modes

On the equal path and $z>0$, every section with class in $B$ satisfies uniformly for $0\le t\le t_0$
$$
 \|(1-Q(t))s\|\le C_1 z\|Q(t)s\|.
$$
Here and below $t_0$ can be decreased independently of $z$. We give the argument because a pointwise asymptotic expansion at fixed $t$ would not suffice.

Write $w=1/z$. The equation is $s_w=(-E\star+\mu/w)s$. Use fixed-in-$w$ block coordinates at $t$ in which the exterior block is diagonal with real parts separated from zero by $4b_0>0$ in absolute value. By a fixed rescaling of the nilpotent at zero and then continuity the cluster generator has norm less than $b_0/2$ in uniformly equivalent coordinates. On $[w_0/2,2w_0]$ take the supremum norm weighted by $e^{-b_0|w-w_0|}$. Denote it by $M$. The weighted exterior endpoint terms are $o(M/w_0)$ by the polynomial initial upper and lower bounds and parameter transport factors $e^{\pm Ct_0w}$, taking $t_0$ small. Variation of constants from the left endpoint for stable modes and the right for unstable modes gives exterior weighted norm $O(M/w_0)$. Variation from $w_0$ for the cluster gives weighted norm at most $C\|Q s(w_0)\|+O(M/w_0)$. Absorption proves the estimate. In particular the exterior coordinates are a linear graph of norm $O(z)$ over the projected space, by dimension.

## 6. The scaled differential equations

On the equal path put $m=7$, $X=\sum X_i$ in the following formulas only, and write
$$
 e^{g/z}Q s_y=\sqrt z A e+B X+z^{-1/2}C P,\qquad
 K=A+C,\qquad x=t/\sqrt z,\quad \rho=2t^{m/2}/z .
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
 |E_A|&\lesssim (t^3+t^5/z+z)|B|+
 (\sqrt z+t^4/\sqrt z+t^6/\sqrt z)N+
 t^3\rho^2 |C|/x,\\
 |E_C|&\lesssim(t^3+z)|B|+(\sqrt z+t^4/\sqrt z)N,\\
 |E_B|&\lesssim (\sqrt z+t^4/\sqrt z)|B|+
 (t+z+t^5/z)N .
\end{split} \tag{2}
$$
For use at large $\rho$ we specify that the $t^5/z$ term in $E_B$ multiplies $|C|$ only, and the $t^4/\sqrt z$ term in $E_C$ multiplies $|C|$ only.

Here are details for reproducing the estimates. In the unscaled frame the centered velocity acts by multiplication by $X+O(t^4)e$. Section 3 gives
$$
 \begin{split}
 X^2&=(-2t+O(t^4))X+(m+O(t^3))P+O(t^5)e,\\
 e_c&=O(1)e+O(t^{-1})X+O(t^{-2})P,\\
 XP&=O(t^4)P+(m/(2t)+O(t^2))4t^7(1+O(t^3))e_c .
 \end{split}
$$
The $e$ coefficient of $e_c$ is $1+O(t^3)$ by the limiting algebra. Projected frame derivatives in $t$ are bounded. For $X$ the derivative at zero projects to $-me_0$, by differentiating $Q^2=Q$. Its $e$ coefficient is $-m+O(t^3)$ by grading. For $P$ the derivative has $X$ coefficient $1+O(t)$ because $(P,X_i)=O(t^6)$ and $(p_0,\partial_t X_i)=-1$ at zero. Its $e$ coefficient is $O(t^6)$ since $(P,P)=O(t^7)$, $(P,X)=O(t^6)$ and $(P,e)=1+O(t^3)$. These pairings follow by restricting $X_i$ to the central factor. The contribution of $Q'$ on the exterior graph is $O(z)$ in the unscaled frame. Substitution gives (1)–(2), with all apparent quotients at $x=0$ understood by continuity.


## 7. Matching with a uniform error

We prove that for the first central column
$$
 B(0)=\kappa\sqrt\pi/2,\qquad q_1=0. \tag{3}
$$
All limits are along $z\downarrow0$. The proof keeps a finite endpoint at fixed $t_0$ before passing to the limit.

### 7.1. A terminal inequality

Use a dot for $x\,d/dx$. In the region $\rho\ge R$ set
$$
 U=C+mB/(2x),\quad J=K/\rho,\quad V=xB/\rho,\quad
 L=|U|+|J|+|V|.
$$
For every sufficiently large fixed $R$, after taking $t_0$ and then $z$ small, equations (1)–(2) give
$$
 \dot U=-m\rho J/2+O(\varepsilon\rho L),\quad
 \dot J=-m\rho U/2+O(\varepsilon\rho L),\quad
 \dot V=x^2(2V-J+O(\varepsilon L)).
$$
Here $\varepsilon$ can be made arbitrarily small by increasing $R$ and decreasing $t_0,z$. To check uniformity use $\rho/x^2=2t^{3/2}$, $t^5/z=\rho t^{3/2}/2$, and $1/x=o(1)$ uniformly. In $\dot U$ the $m xB$ terms cancel. In $\dot J$ one divides the errors in $xK'$ by $\rho$, and in the fast equation one divides $E_B$ by $\rho$. The two refinements after (2) ensure no extra power of $\rho$ occurs.

Consider the real function
$$
 D=\operatorname{Re}(U\overline J)-(\rho/x^2)|V|^2 .
$$
Its derivative in $\log x$, divided by $\rho$, is
$$
 -\tfrac m2(|U|^2+|J|^2)-4|V|^2+2\operatorname{Re}(\overline V J)
 +O(\varepsilon L^2).
$$
This is negative definite. At $t=t_0$ the exponential bound of Section 3 makes $D$ exponentially small, allowing powers of $z^{-1}$. Thus at the point $x=X_R$ where $\rho=R$,
$$
 \operatorname{Re}(U\overline J)\ge |B|^2/R-O(e^{-c/z}). \tag{4}
$$
In particular $|B(X_R)|\le C_R(|K(X_R)|+|C(X_R)|)+o(1)$.

### 7.2. Reduction on a fixed inner interval

Write $X_R=(R/2)^{2/7}z^{-3/14}$ and $M=1+\sup_{[0,X_R]}(|K|+|B|+|C|)$. All constants may now depend on $R$. Directly from (2), for some fixed $\nu>0$ (for example $1/14$),
$$
 \int_0^{X_R}(|E_A|+|E_C|)\,dx+\sup |E_B|\le O_R(z^\nu M),
 \qquad \sup |K'|\le O_R(z^\nu M).
$$
For example $t^5/z=O_R(z^{3/7})$ and $\sup\rho^2/x=R^2/X_R$. Solving the $B$ equation backwards and using (4) gives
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
Substitute the first equation into the second. The positive integral kernel is bounded by $C_m \rho(s)^2\log(X_R/s)/s$ since $F(v)\le 1/(2v)$. Its integral is bounded independently of $z$ because $\rho(s)^2=R^2(s/X_R)^7$. Gronwall's inequality and the bound for $\sup|B|$ now give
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

Let $d_*=q_1/(16\sqrt\pi)$. In (5), the part $C(0)-mK(0)\int_0^x F$ for $x=(\rho/2)^{2/7}z^{-3/14}$ tends to
$$
 c_*(\rho)=\kappa(-\log(\rho/2)-\gamma)+d_* .
$$
This uses both the $\log z$ and constant terms of Section 4. On $0<\rho\le R$ this free term is bounded by $C_R(1+|\log \rho|)$ even for $x<1$, by splitting at $x=1$.

After substitution in (5), the kernel in the $\rho$ variable is bounded by $\sigma\log(R/\sigma)$ for $0<\sigma<\rho\le R$ and tends to $\sigma\log(\rho/\sigma)$, because $2xF(x)\to1$. Dominated convergence in the Volterra series gives at every fixed $\rho>0$
$$
 C\longrightarrow C_*(\rho)=c_*(\rho)+
 \int_0^\rho \sigma\log(\rho/\sigma) C_*(\sigma)\,d\sigma,
 \qquad K\longrightarrow-\rho C_*'(\rho).
$$
For clarity the first application of the majorant kernel to $1+|\log\sigma|$ is uniformly bounded, and subsequent iterates are bounded by a constant times the powers of its total mass divided by factorials. The differentiated limit for $K$ follows directly from its integral equation.

The unique solution is $C_*=\kappa K_0(\rho)+d_* I_0(\rho)$ by the modified Bessel equation and its expansion at zero. Taking the limit of (4) gives $\operatorname{Re}(C_*(R)\overline{-C_*'(R)})\ge0$ for every sufficiently large fixed $R$. Here $B(X_R)/X_R\to0$. The exponentially growing $I_0$ violates this inequality unless $d_*=0$. This proves (3).


## 8. The first central class

Since $q_1=-2\pi i a$, the first central class has $a=0$. All seven primitive coordinates are $-b/8$ by (3). It follows that
$$
 \operatorname{ch}(y)=\frac b4\left(1-H^2/4+H^4/24-\tfrac12\sum v_i\right)
 =\frac b4\operatorname{ch}(I_\Pi).
$$
Indeed $\operatorname{sech}^2(H/2)=1-H^2/4+H^4/24$ in the truncated ring. The normal bundle of the plane has total Chern class $(1+H)^4/(1+2H)^2=1+2H^2$ on the plane. Riemann–Roch gives $\operatorname{ch}(\mathcal O_\Pi)=[\Pi]-[\mathrm{pt}]/6$. The ideal class has Euler norm one, for instance by the pairings of $\mathcal O,\mathcal O_\Pi$ and self-intersection two. Normalization gives $b=\pm4$. Choose the sign giving $y=I_\Pi$.

## 9. The seven labels and the last central column

The action of permutations on the seven simple factors on the equal path is the ordinary permutation action by Section 3. Normalize the seven idempotents by the same choice of square root of their common squared length. Equivariance and uniqueness give the same permutation action on their canonical columns $Y_i$. They are mutually Euler orthonormal. Their primitive coordinates have the form $\alpha v_i+\beta\sum v_j$, and their ambient parts coincide. The norm of $Y_1-Y_2$ shows $\alpha^2=1$ because the primitive Euler pairing is the dot product.

Here is a way to determine $\beta$ without computing a central Stokes multiplier. Perturb the positive real $a_i$ slightly so that $a_1<a_2<a_3<\cdots<a_7$, all close to one. The coalescing block labels extend without jumps across this splitting by [GGI, Lemma 2.5.4 and Proposition 2.5.1]. Now rotate $a_1,a_2$ together through an angle $\pi$, leaving the other parameters fixed. The common translation of the cluster does not affect projection order. Take $|\theta|$ sufficiently small that $a_2^2<a_3^2\cos\theta$ and then take $t$ sufficiently small. Throughout the rotation, the last five values are strictly later in projection than the central pair and both moving values, by the expansions of Section 3. They keep their mutual order. The scaled simple factors are individually labeled on this path, and the central pair remains split since the product of the $a_i$ never vanishes. Exterior gaps persist. Thus none of the last five residual columns undergoes a mutation. One can perturb the path slightly to separate simultaneous wall crossings.

The endpoints are related by the even sign change on the first two primitive directions. Equivariance shows that it fixes the lines of $Y_3,\ldots,Y_7$. For $Y_3$ the components outside the first two positions cannot all vanish because $\alpha\ne0$. So the sign change fixes the vector, giving $\beta=0$. This argument uses only separation of the five stationary labels. It places no condition on the braid executed by the other four.

### Coordinates of the residual category

Kuznetsov's decomposition [K, Corollary 5.7] for the pencil identifies the block before $\mathcal O(1),\mathcal O(2),\mathcal O(3)$ with the derived category of the root stack of $\mathbb P^1$ at seven points of order two. Moving the last line to the front by the Serre functor gives the order $\langle\mathcal O,B,\mathcal O(1),\mathcal O(2)\rangle$ up to shift. We use $B$ for both the category and its framed complex span. On the stack use the classes $e_i$ of the shifted nontrivial point simples, $a_0$ of the structure sheaf, and $\delta$ of an ordinary point. The standard full collection has classes $(e_i,a_0,a_0+\delta)$ by the root stack decomposition [BLS]. Its Gram matrix is
$$
 \begin{pmatrix} I_7&\boldsymbol1&\boldsymbol1\\0&1&2\\0&0&1\end{pmatrix}.
$$
Indeed $0\to\mathcal O\to\mathcal O(D_i)\to S_i\to0$ for the reduced root divisor $D_i$ gives the nontrivial simple $S_i$, with $\chi(S_i,\mathcal O)=-1$.

In coordinates $x=\sum n_i e_i+u a_0+t'\delta$, define $c_i=n_i+u/2$ and $s=\sum n_i-2t'$. Then
$$
 \chi(x,x')=c\cdot c'-3uu'/4+(s u'-u s')/2 .
$$
The skew kernel $s=u=0$ is exactly the primitive space, since the latter is Euler orthogonal to ambient cohomology and has dimension seven. Its integral lattice in these coordinates is $D_7$ (integer vectors of even sum). In the geometric marking, differences of plane sheaf classes have only primitive character and generate the same root lattice. Indeed the marked plane and the seven planes in [Hu, Lemma 7.5] have primitive parts $\boldsymbol1/2$ and $v_i-\boldsymbol1/2$, and their Weyl translates give all even sign changes of $\boldsymbol1/2$. These classes are integral, either by geometric transport of the planes or by topological $K$-theory. For the latter, the full exceptional collection gives a unimodular basis of full even Betti rank and hence spans topological $K^0$ modulo torsion by the integral index pairing. The numerical block is saturated by the decomposition. Equality follows also by determinant four. The two orthonormal coordinate frames differ by a signed permutation, since the shortest nonzero vectors of $D_7^*$ are exactly the signed coordinate vectors. Thus the $c$ coordinates are the ordinary primitive projection up to a signed permutation.

### Realization

By the norm formula each $Y_i$ has $u=0$ and its $c$ is a signed coordinate vector. The first central class $y$ has $c$ coordinates of absolute value $1/2$, so $u(y)=\pm1$. Choose its sign to have $u=1$. From $\chi(Y_i,y)=0$ we obtain $s(Y_i)=\pm1$. Adjust signs and reorder the orthogonal labels so $s(Y_i)=1$. Then $Y_i=e_i$ or $-e_i-\delta$. Write $I$ for the second set. From the same orthogonality $y=a_0-\sum_{i\notin I}e_i+k\delta$ for an integer $k$ by the integrality of the plane ideal class. The second central column is, up to sign, $y+\delta$. Indeed the common right kernel of the $Y_i$ rows is spanned by $y,\delta$, and triangularity against $y$ and norm one give this formula.

To realize these classes, move the last seven columns to the front numerically by right-mutating the central pair through them. Both central classes have pairing $-1$ against each $Y_i$ on the right, so the resulting pair is $y+\sum Y_i$ and its translate by $\delta$. With the above signs this first class has $u=1$ and is in the left annihilator of the $Y_i$. It equals $a_0-\sum_{i\in I}e_i+(k-|I|)\delta$. More explicitly start with the standard collection of point objects followed by $a_0,a_0+\delta$. Tensor by $\mathcal O(\sum_{i\in I}D_i)$ and a coarse twist. The point classes become $Y_i$, and the last pair starts at $a_0-\sum_{i\in I}e_i$ up to a multiple of $\delta$. Apply inverse mutations to move that pair to the front, choosing the coarse twist so that its rank-one first class has the prescribed multiple of $\delta$. Insert the resulting full collection into the displayed decomposition. This gives the proposed Gamma II identification.

## 10. Explicit data and checks

To write the classes without choosing a root stack equivalence, define the ambient class $\Delta$ by
$$
 \operatorname{ch}(\Delta)=4+2H-H^3/6 .
$$
Direct Riemann–Roch gives $\Delta\in B_{\mathbb C}$, $\chi(\Delta,\Delta)=0$, $\chi(I_\Pi,\Delta)=1$. It spans the radical of the symmetrization on $B$, so it is $\delta$ up to the sign chosen for the first central column. Take $y=I_\Pi$. Then $Z=y+\Delta$ and the seven signed labels have characters $v_i-\operatorname{ch}(\Delta)/2$ after reordering and sign choices. Indeed their primitive parts are $v_i$, their ambient parts are on the null line and their pairings against $y$ on the right vanish.

In block sizes $1,1,1,7,1,1$ the predicted Stokes Gram matrix is
$$
 \begin{pmatrix}
 1&0&8&-4\mathbf1^T&7&26\\
 0&1&2&-\mathbf1^T&4&20\\
 0&0&1&-\mathbf1^T&12&68\\
 0&0&0&I_7&-4\mathbf1&-24\mathbf1\\
 0&0&0&0&1&7\\
 0&0&0&0&0&1
 \end{pmatrix}.
$$
The accompanying script computes this matrix from the proposed characters and $\operatorname{td}(X)=\operatorname{td}(H)^7/\operatorname{td}(2H)^2$. It checks the Serre identity, the initial Mellin constants and the two-scale cancellation. This is a consistency check, not an independent computation of analytic Stokes data. For a column convention the Serre operator is $S^{-1}S^T$ for the Euler matrix $S$, and $S^{-T}S$ is its inverse.

**Audit priorities.** The proof depends particularly on the order-four primitive triple coefficient of Section 3, the uniform exterior estimate of Section 5, the projected error terms of Section 6 and the passage from the terminal condition to (3). The latter uses the order of limits $z\to0$ first at fixed $R$, followed by $R\to\infty$.

## References

- [GGI] S. Galkin, V. Golyshev and H. Iritani, [Gamma classes and quantum cohomology of Fano manifolds](https://arxiv.org/abs/1404.6407), Sections 2–4.
- [Hu] X. Hu, [Big quantum cohomology of even dimensional intersections of two quadrics](https://arxiv.org/abs/2109.11469), Sections 2–3, 5 and 7.
- [SS] F. Sanda and Y. Shamoto, [An analogue of Dubrovin's conjecture](https://doi.org/10.5802/aif.3321), Sections 6–7.
- [K] A. Kuznetsov, [Derived categories of quadric fibrations and intersections of quadrics](https://arxiv.org/abs/math/0510670), Corollary 5.7.
- [BLS] D. Bergh, V. A. Lunts and O. M. Schnürer, [Geometricity for derived categories of algebraic stacks](https://arxiv.org/abs/1601.04465), Theorem 4.7.
- A. Givental, [A mirror theorem for toric complete intersections](https://arxiv.org/abs/alg-geom/9701016), specialized to multidegree $(2,2)$.

