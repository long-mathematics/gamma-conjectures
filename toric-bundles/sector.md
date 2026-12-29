# Continuing the fiber integral past the imaginary axis

Write $\lambda_0$ for a fixed real point, $S_0=S_{\lambda_0}$, $G_0=G_{\lambda_0}$ and $y_0$ for its minimizer. Put $E(y)=e^{h(y)}$. On real space $S_0\asymp E$, and $E$ changes by bounded factors under bounded displacements. Write $\psi=\arg z$. We prove a locally uniform polynomial bound for (11) after multiplying by $e^{T_X(\lambda)/z}$. The point that needs care is that **no positive lower bound for the base sector widths at infinity is assumed**.

## A bounded direction field

On real space the base rate satisfies
$$
 0\le T_Y(\theta_0(y))\le C E(y)^\kappa,\qquad
 |\nabla_y(T_Y\circ\theta_0)|\le C' E(y)^\kappa .           \tag{14}
$$
For the first bound apply the coefficient estimate of [the crude estimate](charge.md#uniform-crude-estimate) to the scalar period with $1/|z|$ replaced by $t$, and take logarithmic rates. For the second use convexity and the difference quotients at distance one on either side. Also $|\nabla \log S_0|$ is bounded above and bounded away from zero at infinity. For the latter, the radial component is at least $(\log S_0(y)-\log S_0(0))/|y|$ by convexity of the log sum of exponentials.

Use a smooth real field $d(y)$ equal to $\nabla G_0(y)$ near $y_0$ and on a large ball, interpolated by a cutoff to $\nabla\log S_0(y)$ outside a larger ball. By (14) in the transition region we can arrange
$$
 \nabla G_0\cdot d>0\quad(y\ne y_0),\qquad
 \nabla S_0\cdot d\ge c E\quad\text{outside a fixed ball}.
$$
The field and its first derivatives are bounded. Write $\Delta=y_*(\lambda)-y_0$ using the local holomorphic minimizer. At the upper edge we use the contour
$$
             Y=y+\Delta+i\eta d(y),\qquad y\in\mathbb R^f, \tag{15}
$$
for a small **constant** $\eta>0$. Its Jacobian is bounded. The lower edge uses $-i\eta$ instead, with $\psi$ replaced by $-\psi$ in the estimates.

## The order of choices

We first give bounds outside a large ball with constants independent of that radius and of small $\eta$. The constants multiplying polynomial powers of $|z|^{-1}$ on compact sets will be allowed to depend on the final radii. Take $|\psi-\pi/2|\le b\eta$ for a fixed sufficiently small $b>0$. Taylor expansion of the exponentials in $S_0$ gives, outside the fixed ball,
$$
 \Re(e^{-i\psi}S_0(y+i\eta d(y)))\ge c_1\eta E(y)
$$
because the linear contribution is $\eta\sin\psi\,\nabla S_0\cdot d$ and the remainder is $O(\eta^2 E)$. By shrinking the neighborhood of $\lambda_0$ after choosing $\eta$, the same holds for $S_\lambda(Y)$ with $c_1/2$. Also $\Re(e^{-i\psi}T_X(\lambda))\le C\eta$. The constant $C$ here is independent of small $\eta$.

For any fixed finite annulus in this outer region consider the base factor as a holomorphic function of one variable
$$
        Z_{Y,\phi}\big(\theta_\lambda(y+\Delta+\zeta d(y)),z\big),
                     \qquad |\zeta|\le1 .
$$
On the upper semicircle, [the crude bound (13)](charge.md#uniform-crude-estimate) costs at most $C_2 E(y)^\kappa/|z|$ in the exponential, by boundedness of $d$. On the real diameter, use (1) on the compact set of real base arguments obtained at $\lambda_0$. Take the final angular interval small enough for this compact set. By (14) the cost at real parameters is at most $C_3 b\eta E(y)^\kappa/|z|$. By a finite cover and continuity the extra cost at complex parameters can be made at most $\eta/|z|$ uniformly on this annulus. This uses the holomorphic base continuations locally near those real arguments. The constants $C_2,C_3$ can be taken independent of the annulus. The polynomial prefactors can be replaced by one common $C_{\rm ann}|z|^{-M_{\rm ann}}$ for that annulus.

The harmonic measure at $i\eta$ of the semicircular arc of the upper half unit disk is $4\arctan(\eta)/\pi$. This follows by mapping with $(1+\zeta)/(1-\zeta)$ to a quadrant. Applying the subharmonic maximum principle to the logarithm, the base factor at $i\eta$ has exponential cost bounded by
$$
                          C_4\eta E(y)^\kappa/|z| .          \tag{16}
$$
The factor $\eta$ is essential. Direct use of (13) at this stage would require enlarging the inner compact set after fixing a displacement on it.

We can now choose the radii without circularity.

1. Choose $R_0$ so large that $C+C_4 E^\kappa\le c_1 E/4$ outside $|y|\le R_0$, also including all the transition region in this ball. This choice is independent of small $\eta$.
2. On $|y|\le R_0$ choose $\eta$ small enough for the compact argument below. Keep it fixed.
3. Choose $R_1>R_0$ so large that for $|y|>R_1$ even the crude cost $C_2 E^\kappa$ together with $C\eta$ is at most $c_1\eta E/4$, increasing $C_2$ first if needed.
4. Apply (16) to $R_0\le |y|\le R_1$. Shrink the angular interval around $\pi/2$ and the complex parameter neighborhood as needed in the preceding estimates. The displacement stays fixed.

The normalized integrand is then bounded in the annulus by a polynomial prefactor times $\exp(-c_1\eta E/(4|z|))$. In the unbounded tail the same decay allows the extra prefactor $e^{C'(1+|y|)}$ in (13). The integrals are polynomially bounded.

## The compact part and the saddle

On the inner ball the base rate is holomorphic in a tube around the real arguments and the estimate (1) holds uniformly in a sector wider than a half-plane, by compactness. Use the analytic extensions there in
$$
   D_\lambda(y)=G_\lambda(y+\Delta)-T_X(\lambda).
$$
This function and its first derivatives in $y$ vanish at $y_0$ for each complex $\lambda$ nearby. At $\lambda_0$ it is real, positive away from $y_0$ and comparable to $|y-y_0|^2$ on the ball. On the same ball $\nabla G_0\cdot d\ge c_5 D_{\lambda_0}$ and $|d|^2\le C_5 D_{\lambda_0}$ by nondegeneracy and compactness. Consequently
$$
 G_{\lambda_0}(y+i\eta d)-T_X(\lambda_0)
       =D_{\lambda_0}(y)+i\eta\nabla G_0\cdot d+O(\eta^2 D_{\lambda_0}(y)).
$$
For small $\eta$ and then small $|\psi-\pi/2|$ the projected real part after multiplication by $e^{-i\psi}$ is at least $c_6\eta D_{\lambda_0}$. The change for complex $\lambda$ is $O(|\lambda-\lambda_0|D_{\lambda_0})$ because of the translated double zero and $d(y_0)=0$. Thus a positive multiple of this bound persists. Applying (1) to the base factor proves the normalized polynomial bound on the inner ball. Only the analytic neighborhood for $R_0$ limits the displacement here.

## Identification and the middle angles

For real $\lambda$ near $\lambda_0$ and $\psi$ just below $\pi/2$, the translated real plane at $\eta=0$ is the original plane. Deform it through (15) with displacement $s\in[0,\eta]$. For the homotopy, $\cos\psi>0$ is fixed. On the tails the lower bound for the fiber phase is now $c(\cos\psi+s)E$ by the same Taylor argument, since $\Delta$ and the parameters are real. Estimate (13) suffices for passage to infinity and vanishing of the boundary integrals on large spheres, uniformly in $s$ for this fixed angle. The integrand is holomorphic in the lifted variables. The undeformed integral equals (11) by continuation within $|\psi|<\pi/2$ for real parameters. Thus the deformed integral gives the required analytic continuation by the identity theorem first in $z$ and then in complex $\lambda$, using the uniform tail bounds. The lower edge follows by reversing the sign of the displacement.

For the remaining closed middle interval $\cos\psi\ge c_7>0$, use just the translated real contour. At infinity (13) suffices after increasing the radius depending on $c_7$. On the resulting compact ball the same double-zero comparison gives
$\Re(e^{-i\psi}D_\lambda)\ge(c_7/2)D_{\lambda_0}$ after shrinking the parameter neighborhood. Estimate (1) applies on that ball. This integral again agrees first for real parameters and then for complex parameters. Intersecting the finitely many neighborhoods proves the required bound on the whole enlarged sector. Finally use [the additional tests](charge.md#additional-tests) to conclude (1) for $X$.
