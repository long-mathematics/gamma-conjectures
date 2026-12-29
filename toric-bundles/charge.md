# The full Gamma section as a fiber integral

For a test class $\phi$ and $d_Y=\dim Y$ use the Poincaré pairing to put
$$
 Z_{Y,\phi}(\tau,z)=z^{d_Y/2}(\phi,s_Y(\tau,z))_Y
   =z^{d_Y}\int_Y (S_Y(\tau,-z)^{-1}\phi) R_Y(z),\qquad
 R_Y(z)=z^{-D_0}(z^\rho\widehat\Gamma_Y),
$$
where $D_0$ multiplies by codimension. This is unitarity of the fundamental solution. Use the same convention on $X$. By the relative Euler sequence and the tangent sequence of $\pi$,
$$
              R_X(z)= R_Y(z)\prod_i z^{U_i/z}\Gamma(1+U_i/z).
$$
Indeed the relative tangent class in $K$ theory is the sum of the $m$ divisor lines minus $r$ trivial lines, by quotienting the coordinate tangent directions by the infinitesimal gauge action. Powers and Gamma factors in cohomology use the finite Taylor expansion.

With $V_\phi$ from [equation (6)](fan.md#cone-and-polynomial-change-of-tests), we claim for $z>0$
$$
 Z_{X,V_\phi(\lambda,-z)}(\lambda,z)
       =\int_{\mathbb R^f} e^{-S(y)/z}Z_{Y,\phi}(\theta(y),z)\,dy,
       \qquad S(y)=\sum_i x_i(y).                          \tag{11}
$$
The bound below gives absolute convergence even before summing the terms in the base degree expansion.

## Termwise comparison

Fix $\beta$. The shift $\tau\mapsto\theta(y)$ in the right side contributes
$$
             \prod_i x_i^{p_i},\qquad p_i=\ell_i-\Lambda_i/z ,
$$
from the Novikov weight and the classical exponential respectively. In this formula only, perturb the cohomological $\Lambda_i$ to $\widetilde\Lambda_i=\Lambda_i+\epsilon c_i$ with generic scalars $c_i$, holding the integers $\ell_i$ fixed. In the pushforward on the left use the corresponding lifts of the equivariant divisor classes $\widetilde U_i=(DP)_i-\widetilde\Lambda_i$, with the classical exponential in the lifted $P$. Write $\widetilde P_\sigma=D_C^{-1}\widetilde\Lambda_C$.

For the perturbed integral [equations (8)–(9)](fiber.md) give
$$
 P^*=\widetilde P_\sigma-zd_\sigma,\qquad
 q_i-n_i=\widetilde U_i^\sigma/z-k_i,\qquad
 d=d_\sigma+\delta ,
$$
where $\widetilde U_i^\sigma=(D\widetilde P_\sigma)_i-\widetilde\Lambda_i$ and $k=Dd-\ell$. The exponential in (8), including the series monomial, becomes $e^{-v^\mathsf T\widetilde P_\sigma/z+v^\mathsf T d}$. The sum for this cone runs over precisely $k_C\ge0$. The cohomological substitution is legitimate by Taylor expansion of the holomorphic identity at each generic small nonzero $\epsilon$.

On the left (6) gives the column $W_\phi(\lambda,-z)$. Push forward its product with $R_X$ by [Brown's localization formula, §2](https://arxiv.org/pdf/0901.1290v1#page=7). For each $d$ sum the evaluations at $P=\widetilde P_\sigma$ divided by $\prod_{i\in\sigma}\widetilde U_i^\sigma$. For $k_i\in\mathbb Z$ use
$$
 z^{U/z}\Gamma(1+U/z)L_{k_i}(U,-z)
       =z^{U/z-k_i}(U/z)\Gamma(U/z-k_i).                 \tag{12}
$$
For $i\in C$ the value at $U=0$ is zero for $k_i<0$ and $(-1)^{k_i}/(k_i!z^{k_i})$ otherwise. For $i\in\sigma$ division by $U$ leaves $z^{-1}$ times the corresponding Gamma factor of (8), including its power of $z$. There are $f$ such divisions. Their $z^{-f}$ is exactly the conversion from $z^{d_Y+f}$ to $z^{d_Y}$ in the two normalizations. This proves the equality in the perturbed calculation.

For each fixed $d$ the sum of the localized terms is regular at $\epsilon=0$, since it is the pushforward of a regular equivariant expression in the divisor lines. More explicitly one can Taylor-expand the analytic function of these lines at zero first. Each homogeneous piece pushes forward to a polynomial in the base and equivariant classes, zero below fiber degree $f$. The finite fixed-point sum converges for small nonzero $\epsilon$ with pole order uniformly bounded by the base and fiber dimensions. This proves removability and gives the ordinary pushforward at zero. On a small circle in $\epsilon$, chosen to miss the poles of the individual fixed-point expressions, the sums in (8) converge normally, including the finitely many derivatives in the nilpotent variables. Thus one may specialize the grouped terms by taking their constant Laurent coefficient on this circle. This proves the unperturbed identity at each base degree before summing. In particular we never interpret individual singular fixed-point summands as ordinary cohomology classes.

## Uniform crude estimate

For bounded complex $\lambda$, $y$ with bounded imaginary part and $0<|z|\le1$ on bounded intervals of lifted argument, one has
$$
 |Z_{Y,\phi}(\theta(y),z)|
 \ \le\ C |z|^{-M} e^{C(1+|\Re y|)}
            \exp\!\left(\frac{C e^{\kappa h(\Re y)}}{|z|}\right). \tag{13}
$$
The same bound holds for the sum of the norms over base degrees. Indeed $B_\beta(-z)$ has norm at most $C^{1+n}|z|^{-n-M_0}/n!$ by [homogeneity and the flat recursion](../sections/lefschetz.md#a-coefficient-bound-with-a-free-input). The classical exponentials and logarithms in cohomology only cost fixed powers of $|z|^{-1}$ and $1+|\Re y|$. By (3) the Novikov weight is bounded by $\exp(Cn+\kappa n h(\Re y))$. The number of base degrees is polynomially bounded at each $n$ and the exponential series gives (13). The analogous bound for each fixed larger $z$ follows in the same way. Since $\kappa<1$, for real $y,\lambda$ and $z>0$ this justifies absolute termwise integration. It also gives holomorphic dependence near that region.

## Additional tests

Applying $(-z)\partial_{H_j}$ on the left of (11) is the same as applying it to the column (4) in the pairing with $R_X$. Thus the tests from [the polynomial change of basis](fan.md#cone-and-polynomial-change-of-tests) are obtained by differentiating the entire scalar identity, including the dependence of $V_\phi$. Once the right side is bounded after multiplication by $e^{T_X(\lambda)/z}$ locally uniformly in complex $\lambda$, the same is true up to a power of $|z|$ after any fixed number of these derivatives. Use Cauchy on parameter circles of radius $c|z|$ and holomorphy of $T_X$. Inverting the triangular polynomial change of tests then bounds the entire Gamma section.
