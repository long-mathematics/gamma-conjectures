# A sector bound for the fractional integral

Use the notation of [the real saddle](radius.md). Take the double integral in [(2)](README.md), allowing a fixed polynomial amplitude in $z^{-1}$ and the $x_i(y)h^{a_i}$. We show that its continuation from $z>0$, multiplied by $e^{G_*/z}$, has at most polynomial growth on $|\arg z|<\pi/2+\epsilon$. All constants may depend on the finite exponents and on the real parameter. We give the deformation in detail because an estimate on every closed subsector of the **open right half-plane** would still leave the extension across its edges to prove.

For fixed real $y$ substitute $h_j=u_j(y)\rho_j$. Use lifted logarithms for $\rho_j$. By (3),
$$
 F(y,h)=G(y)+\sum_i X_i(y) B_{a_i}(\rho),\qquad
 B_a(\rho)=\rho^a-1-\sum_j a_j(\rho_j-1). \tag{9}
$$
The extra Jacobian is $\prod_j u_j(y)$. Each row $a$ has mass $A_a=\sum_j a_j\le A<1$. Interpret weighted averages involving that row by giving the point $\rho=1$ the missing mass $1-A_a$. A zero row has $B_a=0$ and imposes no constraint.

## Moving within the right half-plane

Fix $|\phi|<\pi/2$. For each $\rho_j$ use the arc of the unit circle with angles from $\phi-\pi/2-\delta$ to $\phi+\pi/2+\delta$ and the two rays out to infinity at its ends, oriented from the first end through the arc to the second. For sufficiently small $\delta>0$, on the product paths
$$
 \operatorname{Re}(e^{-i\phi} B_a)\ge
      c\sum_j a_j\left(\theta_j^2+|\rho_j|-1\right),
 \qquad \theta_j=\arg\rho_j . \tag{10}
$$
On the arcs at $\delta=0$ this is Jensen's inequality for $\cos(\theta-\phi)$ on the indicated interval. Strictness holds unless every positive-weight angle vanishes, because of the mass at zero. Near zero the second derivative gives a uniform lower bound by a positive multiple of the variance, at least $(1-A)\sum_j a_j\theta_j^2$. Compactness away from zero and finiteness of the rows allow the small enlargement. On a ray the derivative of the left side with respect to $\log|\rho_j|$ is
$$
 a_j\left(|\rho^a|\cos(\textstyle\sum_k a_k\theta_k-\phi)
           +|\rho_j|\sin\delta\right).
$$
The averaged angle stays in the original interval by the fixed mass at zero for small enough $\delta$. This proves (10). The inequality with a smaller $c$ persists for $z$-arguments near $\phi$ because $|B_a|$ is bounded by a constant times the right side without $c$. Use the second-order zero near $\rho=1$ and sublinear powers at infinity, ignoring any indices of weight zero.

For fixed $y$ this is the continuation of the original product Hankel integral in [the derivation](hankel.md). In the log planes the integrand is entire, including the differentials. For fixed $z$ with angle $\psi$, the two ends belong respectively to the lifted decay intervals
$$
 \psi+(-3\pi/2,-\pi/2),\qquad \psi+(\pi/2,3\pi/2)
$$
of $e^{h_j/z}$. Angles and finite parts may change within these end conditions. Indeed on the sweeping arcs at large radii the linear terms in $h$ dominate all powers of total exponent at most $A<1$, with exponential decay uniformly on closed intervals of end angles. This justifies changes one contour at a time for fixed $y$, or by truncating the product. At $\psi=0$ the original paths meet the same conditions. Neighboring sector formulas agree by this argument at each $y$ before integration in $y$.

## A contour at the upper imaginary edge

We construct a product path on which the imaginary part in (9) controls the absolute value of every remainder. Choose small $b>0$, then small $\delta>0$. Use the following single path for each coordinate.

* Come from infinity to $1$ along $\rho=\exp(t-i\delta(1-e^{-t}))$, $+\infty>t\ge0$.
* Go from $1$ to angle $\pi+\delta$ along $\rho=\exp((-b+i)\theta)$, $0\le\theta\le\pi+\delta$.
* Continue on the last ray to infinity, with $\log|\rho|=-b(\pi+\delta)+r$, $r\ge0$.

Define a nonnegative function $w$ on its pieces by
$$
 w=e^t(1-e^{-t})^2,\qquad w=\theta^2,\qquad
 w=(\pi+\delta)^2+e^r-1
$$
respectively. We claim that simultaneously for all rows
$$
 \operatorname{Im} B_a\ \ge\ c\sum_j a_j w(\rho_j),
 \qquad
 |B_a|\ \le\ C\sum_j a_j w(\rho_j). \tag{11}
$$

First place the coordinates of the last ray at its starting point. Divide the indices into those on the lower piece and the upper arc. Let $L,U$ denote the products $\prod\rho_j^{a_j}$ in these two groups. Missing variables in a group are set to one.

**Lower piece.** Write $E$ for the row average, taking $t=0$ outside the group and at the extra mass. Put $p=1-e^{-t}$. The lower contribution to the imaginary part, with other variables set to one, is
$$
 E[e^t\sin(\delta p)]-e^{Et}\sin(\delta Ep).
$$
It is at least
$$
 \delta\,\operatorname{Cov}(e^t,p)-\tfrac{\delta^3}{6}E[e^t p^3]
 \ \ge\ \delta(1-A-\delta^2/6)E[e^t p^2].
$$
Here Jensen bounds $e^{Et}$ by $E e^t$. In the two-copy formula for the covariance all terms are nonnegative by monotonicity. Keeping just pairs with the extra mass at zero gives $(1-A)E[(e^t-1)p]=(1-A)E[e^t p^2]$ as a lower bound. Also $\operatorname{Re}L=e^{Et}\cos(\delta Ep)\ge1$ for sufficiently small $\delta$, since $Ep\le\min(Et,1)$ and $\log\cos v\ge-v^2$ near zero. We have $\operatorname{Im} L\le0$.

**Upper arc.** With the other arguments set to zero, its contribution is $f(E\theta)-Ef(\theta)$ with $f(\theta)=e^{-b\theta}\sin\theta$. For $b=0$ on $[0,\pi]$ the gap is strictly positive whenever a positive-weight angle is nonzero, by strict concavity of sine and the extra mass. With angles bounded above by a fixed small $\theta_0>0$, one has
$$
 f''(\theta)= e^{-b\theta}\big((b^2-1)\sin\theta-2b\cos\theta\big)\le -c_b<0
$$
for $0<b<1$, giving a lower bound by a positive multiple of $E\theta^2$. On the compact set where some positive-weight angle is at least $\theta_0$, take $b$ sufficiently small and then enlarge to $[0,\pi+\delta]$ by continuity. Finiteness of the rows and their subsets makes the choices uniform. This proves the desired bound for the arc. We have $\operatorname{Re} U\le1$ and $\operatorname{Im}U\ge0$ since $A(\pi+\delta)<\pi$ for sufficiently small $\delta$.

**Combining the pieces.** The extra term is $\operatorname{Im}((L-1)(U-1))$, which is nonnegative by the four signs just proved. If any positive-weight coordinate is on the final ray, the lifted argument of $\rho^a$ is strictly between $0$ and $\pi$. Its upper bound is $A(\pi+\delta)$ and its lower bound is at least $a_{\min}(\pi+\delta)-A\delta$ with $a_{\min}$ the smallest strictly positive entry in the finite list. Along that ray the derivative of $\operatorname{Im}B_a$ in $r_j$ is therefore at least $a_j|\rho_j|\sin\delta$. This proves the first part of (11). For the second, use the quadratic zero at the tuple of ones, compactness on bounded portions away from that tuple, and $|\rho^a|\le 1-A_a+\sum_j a_j|\rho_j|$ on the tails.

The lifted end angles are $-\delta,\pi+\delta$, in the appropriate decay intervals for $\psi$ near $\pi/2$. Consequently (11) supplies the continuation of the inner integral at fixed $y$ by overlap with the preceding contours for $\psi<\pi/2$. The fact that the last angle exceeds $\pi$ causes no singularity on the logarithmic plane.

## Moving the real variables

Equations (3) and (9) continue holomorphically in the uniform tube of [the saddle estimates](radius.md). Put $g=\nabla\log G$ on real space. Move the $y$-cycle by
$$
 y\longmapsto Y_s(y)=y+i s\,g(y),\qquad 0\le s\le\eta,
$$
using $u(Y_s)$ in the change of variables and keeping the $\rho$ paths fixed. In the $(y,\rho)$ description the holomorphic Jacobian factor of the substitution $h_j=u_j(y)\rho_j$ is still $\prod_j u_j(y)$. The Jacobians of $Y_s$ are bounded. Write $\Delta=G(y)-G_*$. Taylor's formula in the tube and (4) give
$$
 G(Y_s)-G_*=\Delta+i s\,G(y)|g(y)|^2+O(s^2 G(y)|g(y)|^2).
$$
Moreover $X_i(Y_s)=X_i(y)(1+O(s))$ uniformly. By (11), for $\eta$ small and $\psi$ sufficiently close to $\pi/2$,
$$
 \operatorname{Re}\left(e^{-i\psi}\sum_i X_i(Y_s) B_{a_i}\right)
 \ge c\sum_j u_j(y) w(\rho_j).
$$
For the $G$ term the lower bound is $(\cos\psi+c' s)\Delta$, by (4) and the Taylor expansion. Thus for $\psi$ in a small open interval just **below** $\pi/2$, the entire homotopy is legitimate. At $s=\eta$ the bound persists with a strictly positive multiple of $\Delta$ even for angles slightly **above** $\pi/2$. The lower edge follows by the conjugate construction, reversing the order of the ends to keep the Hankel orientation.

## Absolute estimates and passage to infinity

For clarity, in each local sector after the stated deformations the real part of the rotated phase minus its rotated saddle value is bounded below by
$$
 c\left(G(y)-G_*+\sum_j u_j(y) w_j\right),
$$
using $w_j=\theta_j^2+|\rho_j|-1$ for (10). For the homotopy in $s$ one works first at a fixed angle strictly below the upper edge, with a positive angle-dependent $c$. For $0<|z|\le1$ the amplitude, including the Jacobians, is bounded by
$$
 C|z|^{-K}\exp(C(1+|y|))\prod_j(1+|\rho_j|)^K
$$
for some $K$. All contours have bounded length on compact pieces and length element bounded by a constant times $d|\rho_j|$ on large tails. There $w_j$ grows at least linearly in $|\rho_j|$. Absolute integration in $\rho$ with the exponential majorant costs at most another factor $\exp(C'(1+|y|))$ since $u_j(y)^{\pm1}\le e^{C(1+|y|)}$. This is absorbed by the exponential lower bound for $G$. The same estimates hold for restrictions to large box faces in the $y$-homotopy, so Stokes' theorem there has no contribution at infinity. One can equivalently integrate first in $\rho$ on compact $y$-boxes and then move the cycle for the resulting holomorphic form.

These estimates give normal convergence on the local open sectors and polynomial growth after multiplication by $e^{G_*/z}$. A finite cover of a slightly smaller closed angular interval gives a common growth order and constant. This completes the continuation needed for (2), including all its fixed parameter derivatives.
