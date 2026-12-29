# The Fano inequality and the tangent columns

Use the [notation of the theorem](README.md). Write $\sigma$ for a maximal cone, also identified with the set of its rays, and $C$ for the complementary indices. Since the rays in $\sigma$ are a lattice basis, restriction of the kernel of $\mathsf B$ to the rows indexed by $C$ is an isomorphism of lattices. Thus $D_C$ is unimodular.

## The inequality

The fiber $F$ is Fano by restriction of the anticanonical bundle. The polytope
$$
              K=\{u\in\mathbb R^f:b_i\cdot u\le1\}
$$
has a vertex $u_\sigma$ for every $\sigma$, with equality precisely for $i\in\sigma$. Indeed the local linear functions for the anticanonical toric divisor have these values with strict inequalities by ampleness, using the sign that gives an upper bound. They give all vertices since the fan is complete.

Put $P_\sigma=D_C^{-1}\Lambda_C$. On the fixed section indexed by $\sigma$, one has $P=P_\sigma$, since the divisors with indices in $C$ miss this section. In the following identity we use $\mathsf B D=0$ and the vanishing of the complementary restrictions:
$$
 \rho_\sigma=c_1(X)|_\sigma=\rho+\sum_i U_i^\sigma
  =\rho-\sum_i (b_i\cdot u_\sigma)\Lambda_i,\qquad
 U_i^\sigma=(DP_\sigma)_i-\Lambda_i .
$$
Each $\rho_\sigma$ is ample on $Y$. Since $0$ is interior to $K$, a convex decomposition of $0$ into vertices exhibits $\rho$ as a convex combination of the ample classes $\rho_\sigma$. For $\beta$ effective write
$$
 n=\rho\cdot\beta,\quad \ell_i=\Lambda_i\cdot\beta,\qquad
 h(y)=\max_i b_i\cdot y .
$$
There is a common $\kappa\in(0,1)$ with $\rho_\sigma-(1-\kappa)\rho$ nef for all $\sigma$. Since $y/h(y)\in K$ for $y\ne0$, this gives
$$
             y\cdot\mathsf B\ell\le \kappa n h(y).          \tag{3}
$$
Here $h(y)\ge c|y|$ with $c>0$ by completeness. The degree estimates involving the base are vacuous over a point.

## Effective terms

Write $w$ for a nonzero spectral variable and put
$$
 L_k(U,w)=\frac{\prod_{j=-\infty}^0(U+jw)}
                  {\prod_{j=-\infty}^k(U+jw)} .
$$
Cancel the common tails before evaluating. For $\phi\in H^{2m_0}(Y)$ let
$$
 W_\phi(\lambda,w)=e^{\lambda/w}
 \sum_{\beta,\ d\in\mathbb Z^r}
 e^{\tau\cdot\beta+v^\mathsf T d}
 (B_\beta(w)\phi)\prod_i L_{k_i}(U_i,w),\qquad k=Dd-\ell . \tag{4}
$$
Here $\beta$ ranges over effective base degrees and $B_\beta$ is from the divisor expansion of $S_Y^{-1}$, [equation (8)](../sections/lefschetz.md#the-derivative-at-the-divisor-slice). We work modulo torsion in the degrees. Base classes in (4) are pulled back to $X$.

The indices with $k_i<0$ contribute the factors $U_i$. Their product vanishes unless those rays share a cone, by the empty intersection of the corresponding divisors. For a contributing term take $\sigma$ containing all of them. Then
$$
 d_\sigma=D_C^{-1}\ell_C,\qquad
 \delta=d-d_\sigma,\qquad D_C\delta\ge0 .
$$
The class with degree $(\beta,d_\sigma)$ is the fixed-section lift. The remaining vertical class $\delta$ pairs nonnegatively with every nef class of $F$. Indeed a nef toric representative can be adjusted to vanish on $\sigma$ and have nonnegative coefficients elsewhere by the supporting linear function at $\sigma$. In particular the degrees lie in the closed Mori cone of $X$. Their anticanonical degree is
$$
 N=n+\sum_i k_i=\rho_\sigma\cdot\beta+
           \sum_{i\in C}(1-b_i\cdot u_\sigma)(D\delta)_i .  \tag{5}
$$
It bounds $n+|d|+\sum |k_i|$ from below by a uniform positive multiple, using the strict inequalities off $\sigma$, unimodularity and $|\ell|\le C_0 n$. The last bound follows by comparison of each base divisor with a multiple of $\rho$. Thus $N=0$ only at the constant term.

## Cone and polynomial change of tests

Apply [Brown, Theorem 1](https://arxiv.org/pdf/0901.1290v1#page=4) to the full primary family of $wJ_Y$. This gives $wW_1$ on the cone of $X$ at the divisor slice. Its polynomial part is $w+\lambda$. Indeed an output of codimension $j$ at degree $(\beta,d)$ before the classical exponential carries $w^{1-N-j}$. The only possible correction has $N=1,j=0$, hence all $k_i\ge0$. If $n=1$, the degree-one scalar coefficient of $J_Y$ is zero since $wJ_Y$ at a primary input has exactly the prescribed polynomial part. If $n=0$, then $\beta=0$ and $Dd$ would be a single unit vector in $\ker\mathsf B$, impossible since the rays are nonzero. By the cone graph property,
$$
                          W_1=J_X(\lambda,w).
$$

Now differentiate the modified full family in the base primary direction $\phi$ and evaluate at the divisor slice. Its tangent vector is exactly (4), by the primary derivative identity for $wJ_Y$. As in [the tangent-space argument for sections](../sections/lefschetz.md#the-derivative-at-the-divisor-slice), this yields
$$
                   W_\phi=S_X(\lambda,w)^{-1}V_\phi(\lambda,w).     \tag{6}
$$
In the formal Novikov ring $V_\phi$ has no negative powers of $w$. To check finiteness, cancel the classical exponentials in $S_XW_\phi$. A component of codimension $j$ in degree $(\beta,d)$ has exponent $m_0-N-j$ by homogeneity, also for the inverse series defining $S_X$. Only finitely many degrees contribute. The constant term in curve degree is $\phi$, and in all other degrees the codimension is strictly lower.

To differentiate vertically keep $\tau+\sum a_i\Lambda_i$ fixed. Let $a_i=\sum_j A_{ij} v_j$ for a fixed right inverse of $D^\mathsf T$. The corresponding constant directions in total parameters are
$$
                  H_j=P_j-\sum_i A_{ij}\Lambda_i .
$$
These directions **stay in the parameter space of the theorem**, even for a proper affine space $A$. Each $w\partial_{H_j}$ on (6) replaces the polynomial $V$ by $H_j\star_\lambda V+w\partial_{H_j}V$, by the flat equation. Its classical leading term is multiplied by $H_j$ and the same lower-codimension assertion holds with $m_0$ increased by one. This follows either by degree counting as above or by the dimension axiom for the small product. Choose monomials in the $H_j$ restricting to a homogeneous basis on $F$ and use them as differential operators on (4) for each basis element $\phi$. They exist since the toric cohomology is generated by divisors. Leray–Hirsch makes the resulting classical terms a basis on $X$. The full change of basis is triangular with identity diagonal, so its inverse is polynomial in $w$, with coefficients locally bounded in the parameters.

## Convergence

At fixed $w\ne0$ the base coefficients are bounded in norm by $C^{1+n}/n!$ by [the flat recursion](../sections/lefschetz.md#a-coefficient-bound-with-a-free-input). In the finite cup algebra, positive $k_i$ cost at most an exponential divided by $k_i!$, and negative ones at most an exponential times $(-k_i)!$. To combine these, set $a_-=\sum_{k_i<0}(-k_i)$ and $a_+=n+\sum_{k_i>0}k_i=N+a_-$. Then
$$
 \frac{\prod_{k_i<0}(-k_i)!}{n!\prod_{k_i>0}k_i!}
 \le (m+1)^{a_+}\frac{a_-!}{a_+!}
 \le \frac{(m+1)^{a_+}}{N!}.
$$
By (5) the remaining costs on compact sets are at most exponential in $N$, including the number of lattice points. This proves normal convergence and justifies specialization and differentiation of the identities above.
