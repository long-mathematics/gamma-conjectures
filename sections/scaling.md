# Adding factors by anticanonical scaling

There is a useful extension of the [section result](README.md). An additional positive-dimensional smooth Fano factor $B$ can be used without any mirror input under the following hypotheses, imposed separately on each such factor.

* At the real parameter $\tau_B$ it satisfies (1) with exponent $T_B>0$, and $P_B(t;\tau_B)\asymp t^{-\dim B/2}e^{T_B t}$ for large positive $t$.
* Each cutting class restricts to $\lambda_j c_1(B)$ with $\lambda_j\ge0$. As before the total cutting bundles are globally generated and the residual class is ample, so $\sum_j\lambda_j<1$.
* The scalar coefficients of the ambient product and the section are nonnegative per degree. It suffices that both anticanonical systems have smooth members. One can also use [the proposed general cycle proof](../conifold/period.md).

The conclusions (1), (5) and (12) hold with one phase term $T_B\prod_j h_j^{\lambda_j}$ for each extra factor and **no** new $y$ variables. When all factors are of this kind, the $y$ space is a point. The dimension in the power of $t$ still counts every factor. This includes, for instance, factors with a simple strictly rightmost value equal to the scalar inverse radius and principal class equal to the Gamma class. For these inputs use [GHIKLS, Remark 5.15(2) and Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=23) at zero or their same flat-equation arguments at a specified real lift.

## Proof

Write $L=h^\lambda$ and $\rho_B=c_1(B)$. On positive $h$ the scalar period of $B$ at $\tau_B+\rho_B\log L$ is exactly $P_B(tL;\tau_B)$. This gives the scalar estimate locally uniformly and supplies the new row of the phase. If $B$ has odd cohomology, use a homogeneous basis of the Künneth decomposition. The Gamma flat section of a product is a tensor of even sections, so every pairing involving any odd factor vanishes. The vector argument still tests all even ambient classes including tensors with two odd factors.

For a homogeneous $\phi\in H^{2m}(B)$ one has
$$
 Z_{B,\phi}(\tau_B+\rho_B\log L,z)
      =L^m Z_{B,\phi}(\tau_B,z/L).
$$
This follows from (8) in [the transform proof](lefschetz.md) and the normalizing formula for $Z$. Indeed the degree $\beta$, output codimension $k$ term in $B_\beta(-z/L)\phi$ brings $L^{k+\rho_B\cdot\beta-m}$. The remaining codimension $\dim B-k$ brings $L^{\dim B-k}$, with the logarithmic shift from $\log(z/L)$. The outside factor is $(z/L)^{\dim B}$. This proves the identity, using the indicated lifted logarithms also for complex parameters.

Thus in the integral proof the new amplitude is
$$
 L^m e^{T_B L/z} Z_{B,\phi}(\tau_B,z/L).
$$
We check its estimates directly, since this is generally not a Laurent polynomial. On bounded angular intervals in the logarithmic plane the flat equation gives a bound by a power of $|w|+|w|^{-1}$ times $\exp(C/|w|)$ for $Z_{B,\phi}(\tau_B,w)$. Indeed along radial lines the connection matrix is $O(|w|^{-2}+|w|^{-1})$ and the values on the lifted unit circle over a compact interval are bounded. In particular at large $|w|$ only polynomial growth is needed. For $w=z/L$ the exponential at small $|w|$ costs at worst $\exp(C'|L|/|z|)$ on any such interval. Since $\sum_j\lambda_j<1$, this is absorbed by the linear decays at the ends when changing contours at **fixed** $y,z$. The amplitude is holomorphic on the lifted planes, so no branch is crossed there.

For the actual product contours the new amplitude has a polynomial bound. On the initial paths at $z>0$, $|\arg L|\le\vartheta\sum_j\lambda_j<\pi/2$. In the interior paths of [the sector proof](../toric-sections/sector.md) with center angle $\phi_0$, the angle of $L$ is the weighted average of the angles of the $\rho_j$ and zero, with missing mass $1-\sum_j\lambda_j$. It lies in $[\phi_0-\pi/2-\delta,\phi_0+\pi/2+\delta]$, even when a variable is on a ray. Near the upper edge all these angles lie in $[-\delta,\pi+\delta]$ before moving $y$ and the argument change from $u(Y_s)$ is $O(s)$ uniformly. The lower edge is the reflection. Take $\delta$, the displacement and the angular neighborhoods sufficiently small relative to the finitely many strong sector widths on the factors. Then $|\arg(z/L)|$ stays in each required strong sector on the contours for that factor. At small $|z/L|$ use the strong estimate, and at large $|z/L|$ use the radial bound. Both $|L|$ and $|L|^{-1}$ have the required growth in $y,\rho_j$, by the lower bound on $|\rho_j|$ and the bound on $\log u$. This is precisely the amplitude majorant used for (13). With no $y$ variables, omit the $y$ deformation and use the bound for the $B_a$ terms alone. This proves the extension.

## A weaker scalar input

If the factors satisfy the strong estimate at their positive scalar inverse radii but the powers in the scalar asymptotics are not known, one can still conclude (1) and (5) provided the scalar coefficients are nonnegative as above. The same proof gives $T_Y\ge0$. Strict positivity then needs a separate input, for example [the covering argument](../conifold/radius.md). No assertion of (12) is made in this variant.

Indeed the finite-window argument in [the first proof for real weights](../conifold/weights.md#first-proof-of-the-root-limit) through the matrix observation uses just the scalar row recurrence and positivity of the inverse radius. For every large integer $k$, some index $i$ in $[k,k+m_0]$ with fixed $m_0$ has coefficient $p_i\ge(T_B-\delta)^i$ for any fixed $0<\delta<T_B$. Set $k=\lfloor (T_B-\delta)t\rfloor$ and use Stirling on that term of the exponential generating function. With the exponential upper bound from the inverse radius this proves $\log P_B(t)/t\to T_B$. It is locally uniform upon replacing $t$ by $tL$ with $L>0$. Using estimates up to $e^{\pm\delta t}$ on compact neighborhoods of the saddle and the same box and tail arguments in (2) now gives the logarithmic rate $G_*-c$. This is all that identification of the exponent requires.
