# A joint eigenvalue test for sections

Use the [tangent identity (7)](lefschetz.md#the-derivative-at-the-divisor-slice). We record a necessary condition including at zero weights. Let $X$ be any smooth Fano manifold with globally generated cutting lines of classes $\xi_j$ and ample residual $H$ as there. Work at ambient divisor parameters $\tau$ on the logarithmic cover. For a simultaneous character on the ambient divisors of $Y$ define the shifted functional
$$
              x(\eta)=\chi(\iota^*\eta)+\partial_\eta c .
$$
Then $x$ occurs among the simultaneous divisor eigenvalues on $X$ at the possibly vanishing weights
$$
           Q^\gamma=e^{\tau\cdot\gamma}
                         \prod_j x(\xi_j)^{\xi_j\cdot\gamma}.      \tag{25}
$$
Use the convention $0^0=1$. In particular any Euler eigenvalue on the section is $x(H)-c$, since $\partial_H c=c$. Commuting multiplication operators on all cohomology can be triangularized simultaneously. For any joint character on a diagonal one may take a common left eigenvector for those same eigenvalues on its simultaneous generalized eigenspace, extended by zero on the others.

Here is a proof. Write $W_\phi$ for the left side of (7), $\mathcal D_\eta=w\partial_\eta$ in ambient parameters, and $\eta\star_\tau\phi=\sum_\gamma e^{\tau\cdot\gamma} C_{\eta,\phi,\gamma}$ on $X$. From the flat equation before modification we have
$$
 \mathcal D_\eta W_\phi
 =\sum_\gamma e^{\tau\cdot\gamma}
       \prod_j\prod_{a=1}^{\xi_j\cdot\gamma}
                (\mathcal D_{\xi_j}+a w)\ W_{C_{\eta,\phi,\gamma}} .
$$
Indeed the derivative commutes with modification and pullback, and shifting degree from $\beta$ to $\beta+\gamma$ appends exactly the factors displayed. A divisor derivative on a term of degree $\beta$ inserts the classical divisor plus $w$ times its degree. The new exponential weight multiplies after all derivatives. Remove $e^{c/w} S_Y^{-1}$ and then set $w=0$. Each derivative becomes multiplication by the corresponding shifted divisor, since the differentiated polynomial test contributes an extra $w$.

For clarity, if the chosen left eigenvector on the whole space vanishes on the ambient subspace, the same character still occurs on the ambient subspace. Indeed the projector to its simultaneous generalized space is a polynomial in the commuting divisor operators. This follows by choosing a linear combination separating all distinct joint values and taking its primary projectors. As a multiplication operator, the nonzero projector has nonzero value on $1$. The ambient subspace contains $1$ and is invariant under the ambient divisors by [invariant cycles](descent.md#meridians-of-the-discriminant). Choose a nonzero common left eigenvector on that subspace for these eigenvalues. Applying it to $\phi\mapsto V_\phi(0)$ in (7) gives a nonzero functional by the triangular spanning argument there. The differentiated equation says precisely that this functional is a common left eigenvector of the ambient divisor operators at (25). This proves the test. It asserts neither that all solutions survive restriction nor that their multiplicities are preserved.

## A scalar coefficient of a divisor power

For a flag product use $D_i,r_i$ as in [the Perron formula](perron.md). Let $\epsilon_i$ be the corresponding Schubert curve class and let $g_i$ denote its scalar coefficient in $J_X$ at spectral parameter one. Then the coefficient of the unit at degree $\epsilon_i$ in $D_i^{\star r_i}$ is exactly $g_i$.

Indeed compare the rank at degree $\epsilon_i$ after removing $e^{\tau/w}$ in $\mathcal D_{D_i}^{r_i} J_X$. The series side gives $g_i$ since $D_i\cdot\epsilon_i=1$. The flat equation gives
$$
                S_X^{-1}(\mathcal D_{D_i}+D_i\star_\tau)^{r_i}1.
$$
After removal of the classical exponential the inverse matrix is $1+O(1/w)$ and the degree-zero term of the vector on the right is the classical power, with no $w$. No two positive degrees sum to $\epsilon_i$. Hence the constant coefficient in $w$ on the rank row is exactly the asserted coefficient.

All Schubert structure constants are nonnegative by enumerativity, e.g. [Fulton–Woodward, §6](https://arxiv.org/pdf/math/0112183v2#page=9) or [Anderson–Chen](https://arxiv.org/abs/1110.5900v2). Therefore if $M_i(Q)$ is multiplication by $D_i$, the polynomial matrix
$$
                         M_i(Q)^{r_i}-g_i Q^{\epsilon_i} I         \tag{26}
$$
has nonnegative Schubert entries coefficient by coefficient. In particular at any complex weights the absolute values of its entries are bounded by its entries at the corresponding moduli. This removes exactly a scalar return of minimal degree. A uniform subtraction of twice this amount would fail even on some interior Schubert classes, as illustrated in [the numerical checks](rank-one.md#checks).
