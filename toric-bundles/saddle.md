# Which idempotent carries the Gamma class at a collision?

For a Fano toric bundle as in [the theorem](README.md) we give a refinement at every real parameter. Here take the full space of divisor parameters on the base. Treat the point as having idempotent $1$ and both constants below equal to one.

Assume the two base hypotheses of the theorem. For the moment also suppose the following hold locally at all real base parameters, writing $d=\dim Y$.

* The derivatives of $T_Y$ give a joint divisor character of multiplicity one, with idempotent $p_Y$. This means the **simultaneous generalized eigenspace of all divisor multiplications** for these derivatives has dimension one.
* For a positive continuous $C_Y$ we have locally uniformly at real parameters
$$
 t^{d/2} e^{-tT_Y}P_Y(t)\ \longrightarrow C_Y,\qquad
 e^{T_Y/z}s_Y(z)\ \longrightarrow p_Y/C_Y
                      \quad (t\to+\infty,\ z\to0^+).          \tag{21}
$$

**Claim.** Both properties hold again on $X$. For $y_*$ the minimizing point of (2) put $\theta_*=\theta(y_*)$ and $H=G''(y_*)$. The new idempotent is the factor in [the algebra (18)](ring.md) at $t_{\rm torus}=e^{y_*}$ with base idempotent $p_Y(\theta_*)$. The constants are
$$
       C_X=\frac{C_Y(\theta_*)}{(2\pi)^{f/2}\sqrt{\det H}},
       \qquad (p_X,p_X)_X=\frac{(p_Y,p_Y)_Y(\theta_*)}{\det H}.
                                                                 \tag{22}
$$
The vector estimate holds with error $O(|z|)$ on closed subsectors of the enlarged sector after a possible shrinking, locally also for complex divisor parameters with continued constants. These statements include **Fano towers over products of flags**. The eigenvalue $T_X$ itself may have multiplicity greater than one. Likewise the largest real part may exceed it.

## The selected factor

For the base character $\chi$, $\chi(\eta)=\partial_\eta T_Y$ for every divisor $\eta$. This holds holomorphically near a real point. Indeed choose one divisor separating this joint character from all distinct ones and project onto its simple line. On this line the function $g$ in the ring calculation becomes the gradient of $G$ in logarithmic torus coordinates. The equation $g=0$ holds by stationarity and its Jacobian is the invertible $H$. Hence (18) gives a simple factor and [the pairing calculation](pairing.md) gives the second equality in (22).

At the minimum, differentiating (2) only differentiates the explicit parameters. For a variation $(\dot\tau,\dot v)$ lift $\dot v=D^\mathsf T\dot a$. Then
$$
 \dot T_X=\chi(\dot\tau)+\sum_i\dot a_i(x_i+\chi(\Lambda_i)).
$$
This is exactly evaluation of $\dot\tau+\dot v^\mathsf TP$ on the new character. Conversely the values on the $U_i$ specify the torus point and the values on the base divisors specify the unique selected base character there. Since the local factor has length one, the entire simultaneous generalized eigenspace has dimension one. In particular $T_X$ is its Euler value: $\chi(\rho)=T_Y$ by anticanonical scaling of the period. This proves the first property.

## The scalar constant

Use the probability law of [the scalar calculation](scalar.md) at the minimum, with the grouped base degrees independent of the $N_i$. Let $m_*=\nabla_y(T_Y\circ\theta)(y_*)$. For fixed $u\in\mathbb R^f$ the moment generating function of $(\mathsf B\ell-tm_*)/\sqrt t$ is
$$
 e^{-\sqrt t\,u\cdot m_*}
 \frac{P_Y(t;\theta(y_*+u/\sqrt t))}{P_Y(t;\theta_*)}
 \ \longrightarrow\
 \exp\left(\tfrac12 u^\mathsf T (T_Y\circ\theta)''(y_*)u\right).
$$
This follows from (21) and Taylor expansion. It gives convergence to a possibly degenerate Gaussian. For detail, the exponential moments of each signed coordinate are bounded at any fixed argument, hence the laws are tight and their moment generating functions pass to any weak limit by uniform integrability. The displayed function determines a unique law, for instance by continuation to imaginary arguments. The argument works for parameters converging to any real point as $t$ grows.

By independence, stationarity $\mathsf B x+m_*=0$ and the Poisson characteristic function, $\mathsf B(N+\ell)/\sqrt t$ converges to a centered Gaussian of covariance $H$. To take the lattice mass at zero, use Fourier inversion over $[-\pi,\pi]^f$. The absolute integrand at frequency $\xi$ is bounded by
$$
           \exp\left(-t\sum_i x_i(1-\cos(b_i\cdot\xi))\right)
                     \le e^{-ct|\xi|^2}.
$$
The inequality holds locally uniformly since the rays contain a lattice basis, so the only common zero in the box is zero and the quadratic form there is positive definite. Changing frequency to $u/\sqrt t$ and applying dominated convergence yields
$$
    t^{f/2}\Pr\{\mathsf B(N+\ell)=0\}
                      \longrightarrow (2\pi)^{-f/2}(\det H)^{-1/2}.
$$
Equation (7) now gives the first equality of (22) and the scalar limit, locally uniformly.

## A general observation on joint simplicity

Let $F=e^{T/z}s(z)$ on any Fano manifold with the complex locally uniform sector bound (1) in all divisor variables. Suppose $\partial T$ gives a simple joint divisor character of Euler value $T$ as above. Then $F$ has a locally holomorphic limit $v$ in that line with error $O(|z|)$ on closed subsectors. To see this, let $P$ be the projector from one separating divisor $\eta$ and put $Q=1-P$. Shrink to a neighborhood where the separation persists. For $t=1/z$ use
$$
 \partial_\eta F=t(\partial_\eta T-\eta\star)F,\qquad
 \partial_t F=(T-c_1\star)F+\mu F/t.
$$
The first identity and Cauchy in the divisor variable improve any local bound $O(|t|^k)$ to $QF=O(|t|^{k-1})$ on a slightly smaller neighborhood. The projector is self-adjoint, $\mu$ skew-adjoint, so $P\mu P=0$ on the simple line. Consequently $\partial_t(PF)=P\mu QF/t$. Integration along rays improves the bound to $O(1+|t|^{k-1})$ for $k\ne1$, with a logarithm at $k=1$. Iterate finitely often, bounding a logarithm by a half power, to obtain $F=O(1)$ and $QF=O(1/t)$. Now integrate the $O(1/t^2)$ derivative along rays and arcs to obtain the common limit with the claimed error. Uniformity gives holomorphic dependence. This reasoning uses no separation in the Euler spectrum.

## Identifying the multiple of the idempotent

Apply the observation to $X$ by [the sector estimate](sector.md). To determine the multiple of $p_X$ it suffices to pair with the unit, since $\int_X p_X\ne0$. The test $\phi=1$ in [the charge identity (11)](charge.md) gives
$$
   (1,F_X)_X=z^{-f/2}\int_{\mathbb R^f}e^{-(G(y)-T_X)/z}
                                   (1,F_Y(\theta(y),z))_Y\,dy .
$$
Take $z\to0^+$. The tails outside a sufficiently large ball are negligible by (13) and (3), and away from $y_*$ on the compact part by (1) and the strict minimum. Rescale $y-y_*=\sqrt z\,u$ at the minimum and use (21) with a Gaussian majorant. The limit equals
$$
      \frac{(2\pi)^{f/2}}{\sqrt{\det H}}\,
                \frac{\int_Y p_Y(\theta_*)}{C_Y(\theta_*)}
                   = \frac{\int_X p_X}{C_X}
$$
by (22). This identifies the entire vector. Its local holomorphic continuation and the nonzero pairing continue $C_X$ as well.

## Starting the induction and testing collisions

For the base examples with a simple strictly rightmost value in [the input discussion](inputs.md), the projector is also simple for joint divisors and gives their derivatives by [flatness](../conifold/weights.md#shape-of-the-growth-rate). The locally uniform scalar limit follows from [the inverse matrix limit](../sections/matrix.md#uniform-estimates-on-the-ambient-matrix) at a gap, and positivity of its nonzero coefficient from the principal Gamma line. The Gamma limit, including the factor $1/C_Y$, follows from [the lateral calculation](../conifold/lateral.md#uniqueness-on-a-wide-sector) or by multiplying the normalized inverse and direct matrices on the Gamma column. Local uniformity follows from the joint observation. This supplies products of flags, and the point starts the purely toric case.

In particular the scalar test $(p,p)/((2\pi)^{\dim X}C_X^2)=1$ is preserved in (22), even when $p$ projects to only one factor of a multiple Euler value. A collision can occur only on a proper real analytic subset locally in the **full** divisor space. Indeed, if the remaining block had $T$ as an eigenvalue throughout a neighborhood, restrict to an open set where its multiplicity is minimal and hence constant. On its generalized $T$-space, trace the derivative of the Euler multiplication in any divisor direction. Divisor flatness expresses it as divisor multiplication plus a commutator of that multiplication with the grading. The spectral projector commutes with all divisors, so the trace of the commutator is zero. To isolate distinct joint characters, first split this remaining space by a generic separating divisor at one point, using fixed disjoint contours nearby. The same trace computation on each piece shows at that point that its character equals $\partial T$ on every divisor, a contradiction. Derivatives of the projectors drop out of the trace because they are off-diagonal relative to their own splitting and the Euler operator preserves it.
