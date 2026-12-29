# A shorter route from the evaluation fiber to the spectrum

This route to [Conjecture 1.4](https://arxiv.org/pdf/2405.16979v4#page=5) only needs the cycle formula [(1) in the period note](period.md#boundary-cycles). It is independent of the argument using the fixed loci of rotations and of any arithmetic regularity theorem for differential equations.

## An elementary lower bound

For any nonempty integral closed substack $Y$ of dimension $b$ in a weighted projective stack whose weights are at most $e$, put $H=c_1(\mathcal O(1))$. Then
$$
 \int_Y H^b\ge e^{-(b+1)} .
$$
For $b=0$ the integral is the reciprocal of the order of a stabilizer, at most $e$ in order. For $b>0$, choose a coordinate of weight $w$ not identically zero on $Y$. Its vanishing cuts out a nonempty effective Cartier divisor of class $wH$. Nonemptiness follows either by intersecting the cone with this coordinate hyperplane, or since the complement has affine coarse space and $Y$ is proper of positive dimension. Apply induction to any component of the divisor and use $w\le e$.

For any covering class of degree $d$ equation (1) therefore gives
$$
 a_d\ge p_\beta\ge\frac{d!}{(md)^{d-1}},
$$
where the embedding by $-mK_X$ is fixed once and for all. A covering family and its multiple covers supply arbitrarily large such $d$. Thus $T_{A,\mathrm{con}}\ge 1/(m\exp(1))>0$ by Stirling. This estimate avoids assuming that infinitely many nonzero rational coefficients alone guarantee a finite radius.

## A row of the regularized quantum connection

We give the differential equation directly to make the sign and the role of the point class explicit. Use $A=c_1(X)\star_0$ and $D|_{H^{2h}}=h$. In the notation of [the coefficient equation](../discrete/limit.md#the-coefficient-equation), set $b_j=j![\mathrm{pt}]U_j$. The point functional satisfies $[\mathrm{pt}]R=0$. Also $[\mathrm{pt}]U(t)=[\mathrm{pt}]S(1/t)^{-1}$, so there are no negative powers and $b_0=[\mathrm{pt}]$. The exact recurrence, valid without Property $\mathcal O$, is
$$
 b_j(j I+D)=j b_{j-1}A,\qquad a_j=b_j1 .
$$
In a basis diagonalizing $D$, $\|(I+D/j)^{-1}\|\le1$ for the Euclidean norm. The coefficients grow at most exponentially. Writing $B(x)=\sum_{j\ge0}b_j x^j$ gives
$$
 x B'(x)(I-xA)=B(x)(xA-D).
$$
Consequently $\widehat G(x)=B(x)1$ is holonomic over $\mathbb Q(x)$ and has no finite nonzero singularities outside the reciprocals of nonzero eigenvalues of $A$. To see the latter for the scalar germ inside its disk, one can continue the **row** along paths in the disk avoiding the finite exceptional set, then enter a small disk around any ordinary boundary point. Uniqueness identifies its scalar component with the original germ in the overlap. This handles possible cancellations in the scalar projection.

All $a_j$ are nonnegative by the cycle formula. If $\rho=1/T_{A,\mathrm{con}}$ were an ordinary point, monotone convergence would give
$$
 \widehat G^{(l)}(\rho)/l!=\sum_{j\ge l}\binom jl a_j\rho^{j-l}.
$$
The Taylor series there at a sufficiently small positive increment $h$ would converge and, by nonnegativity, sum to $\sum_j a_j(\rho+h)^j$, a contradiction. This is the Pringsheim argument used in [GHIKLS, Proposition 5.5](https://arxiv.org/pdf/2405.16979v4#page=18). Thus $\det(I-\rho A)=0$.

The proof depends on the same geometric identification of the weighted cycle as the integrality argument. It also gives, without integrality, $T_{A,\mathrm{con}}\le\rho(A)$, where $\rho(A)$ denotes the spectral radius of $A$.
