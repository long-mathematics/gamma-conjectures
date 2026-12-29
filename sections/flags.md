# Ambient integrals and their gradings

We verify the input to the [transfer](transfer.md). With $\sigma=\tau+\sum_j\xi_j\log h_j$ for positive $h$, we need (4) of [the statement](README.md), the integral formula
$$
 Z_{X,\phi}(\sigma,z)
   =\int_{\mathbb R^N} p_\phi(e^y,h,z)\exp(-W(y,h)/z)\,dy
       \qquad(z>0), \tag{10}
$$
and the scalar estimate
$$
 P_X(t;\sigma)\asymp t^{-N/2}e^{t E(h)},\qquad
 E(h)=\min_y W(y,h) \tag{11}
$$
for real $t\to+\infty$, locally uniformly in $h>0$. In (10) the amplitude is a finite linear combination of $e^{b\cdot y}h^a z^k$ with real $a,b$ and integral $k$ of either sign. The bounds on the exponents in (4) concern **the phase only**.

## Products and toric factors

The three-point, genus zero case of [Behrend's product formula](https://arxiv.org/abs/alg-geom/9710014) gives the tensor product small quantum ring. Parameters split into divisor parameters on the factors since $H^1=0$. The divisor connections and grading operators on products are tensor product connections and grading sums, respectively. Their calibration factors as a tensor product. For instance after removing the right classical exponential in the fundamental solution, the divisor equations determine the positive-degree coefficients recursively at large radius. Along an ample direction, the coefficient operator for a nonzero degree is a nonzero scalar times the identity plus a nilpotent commutator with classical multiplication. The constant coefficient is the identity. Thus uniqueness applies to the product solution. The Gamma class is multiplicative. Consequently the scalar periods multiply, as do the functions $Z$ for pure tensors, and one adds the phases. The convex hull condition holds for the union of the supports in the separate coordinate subspaces by testing nonzero linear functionals. The powers of $h$ are unchanged on each row.

For a toric factor, take the rays $b_\nu$ and real fractional representatives $a_{\nu j}$ of the line classes, with strictly positive leftover coefficients as in [the polytope argument](../toric-sections/radius.md). The rows have the required bounds. The positive integral for the unit in (10) is [Iritani, Theorem 5.7](https://arxiv.org/pdf/1101.4512v3#page=23) with no defining bundles. Divisor differentiation gives all components by the triangular argument in [the toric note](../toric-sections/README.md#detection-of-the-flat-section). To differentiate, vary the logarithms of the lifted positive coefficients by a linear splitting. The inverse triangular matrix has polynomial entries in $z$ and finite sums of exponentials in the divisor parameters, by finiteness of the small products. This gives exactly the amplitude class above. Formula (11) follows from [the scalar factorial sum](../toric-sections/radius.md#concentration-of-the-factorial-sum) with no defining bundles, applied at the shifted parameters. The saddle coordinates vary continuously and remain in a compact subset of the positive orthant locally. The Gaussian comparison and tail bounds there are thus locally uniform.

## The Lie-theoretic chart

Use [Chow, arXiv:2501.13221v3](https://arxiv.org/pdf/2501.13221v3) throughout. Take the root system of the mirror group $G$, with simple roots $\alpha_i$, Levi nodes $I_P$ and omitted nodes $I\setminus I_P$. The flag variety is for $G^\vee$. Write $w=w_0^P w_0$ for the product of the Levi and full longest elements, and choose a reduced word $(i_1,\ldots,i_N)$ for $w$, using $N$ locally for the factor dimension. For $q_i>0$ the fundamental divisor parameters exponentiated, use positive coordinates $x_a$ in the chart of [Definitions 4.19–4.21, Lemmas 4.22 and 4.33](https://arxiv.org/pdf/2501.13221v3#page=16). The phase is
$$
 W_q(x)=\sum_{a=1}^N x_a+\sum_{i\notin I_P}q_i P_i(x)
$$
with positive Laurent polynomials $P_i$. For every even class $\phi$, (10) at $h=\mathbf1$ is exactly the nonequivariant case of [Definition 6.13, equation (6.1)](https://arxiv.org/pdf/2501.13221v3#page=26) and [Corollary 6.25](https://arxiv.org/pdf/2501.13221v3#page=31) in $x_a=e^{y_a}$. In particular [Theorem 5.2](https://arxiv.org/pdf/2501.13221v3#page=19) supplies representatives of the inverse images of the Schubert classes as relative forms polynomial in the spectral variable and Laurent in the parameter and chart coordinates. The Jacobian to $dy$ and the orientation sign are included in $p_\phi$.

By [Lemmas 5.9–5.11](https://arxiv.org/pdf/2501.13221v3#page=21) there is a positive critical point with value the spectral radius of $c_1\star_q$. The critical equation in logarithms is a positive combination of **all** exponent vectors equal to zero. The coordinate monomials span, hence zero is interior to their full convex hull. Strict convexity and coercivity give the unique minimum. By [the proof of Proposition 3.11](https://arxiv.org/pdf/2501.13221v3#page=11) the matrix is nonnegative irreducible at every positive parameter. Thus its positive Perron eigenvalue $E$ is simple strictly rightmost. For each fixed $q$ the integral gives a polynomial bound on $e^{E/z}s_X$ on the positive ray by coercivity, just as in Chow's proof of Proposition 7.3 at $q=1$. The principal class is therefore the Gamma class there. Its rank is one in this normalization, so [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) gives a finite nonzero limit of $e^{-tE}t^{N/2}P_X(t)$, positive by nonnegativity.

For local uniformity put $M$ as in [the coefficient estimate](lefschetz.md#a-coefficient-bound-with-a-free-input). Then $f=e^{-tE}\operatorname{rk} M$ satisfies $f'=f(c_1\star_q-E-\mu_X/t)$ and $f1=e^{-tE}t^{N/2}P_X$. In a neighborhood of any fixed positive parameter split row space into the simple left eigenspace and the invariant complement, writing $f=(a,b)$. The simple spectral projector $Q$ is self-adjoint for the Poincaré form, and $\mu_X$ is skew-adjoint. This gives $Q\mu_X Q=0$. In a continuous local frame choose a Hermitian norm on the complement making the Hermitian part of $c_1\star_q-E$ strictly negative, uniformly on a smaller neighborhood. Such a norm at the center follows by rescaling Jordan blocks and then persists by continuity. For large $t$,
$$
 |a'|\le C\|b\|/t,\qquad
 (\|b\|)'\le-\delta\|b\|+C|a|/t
$$
with an upper derivative at zero. Differentiating $|a|^2+\|b\|^2$ and absorbing the mixed term gives an upper bound by $C't^{-2}(|a|^2+\|b\|^2)$ for its derivative. Integration gives uniform boundedness. The second inequality then gives $\|b\|=O(t^{-1})$ by exponential convolution, and the first gives locally uniform convergence of $a$. The limit of $f1$ is thus continuous and locally bounded away from zero. This proves (11).

## Gradings for the bundle shifts

The classical anticanonical coefficients are
$$
 r_i=\left\langle\alpha_i,
   \sum_{\beta>0,\ \beta\notin R_P^+}\beta^\vee\right\rangle,
$$
as in [the proof of Chow's Theorem 5.4](https://arxiv.org/pdf/2501.13221v3#page=19). The sum of coroots here equals $\varrho^\vee+w_0^P\varrho^\vee$ for $\varrho^\vee$ half the sum of positive coroots. Indeed $w_0^P$ preserves the set of positive roots outside the Levi and negates the Levi positives as a set. Hence
$$
 \operatorname{ht}(w_0^P\alpha_i)=r_i-1.
$$

We record the full torus weight of $P_i$. Put $x=\prod_a x_{i_a}(x_a)$ in the positive root subgroups. Factor $x\dot{(w^{-1})}=bv$ into a lower Borel and an upper unipotent factor. In the twist $\iota(b)$ of Definition 4.19 the reversed product is $\iota(v)^{-1}\dot w\iota(x)$. Thus $P_i=-\chi_i(v)$ for an omitted node, with $\chi_i$ the $i$th additive simple-root character. This follows by taking the $q_i=\alpha_i(t)$ coefficient in the decoration of $t\iota(b)$ in [Definition 4.1](https://arxiv.org/pdf/2501.13221v3#page=13). Conjugate $x$ by $s$ in the maximal torus. It multiplies each coordinate by $\alpha_{i_a}(s)$ and changes $v$ by conjugation by $w(s)$, since
$$
 (sxs^{-1})\dot{(w^{-1})}
       =(s b w(s)^{-1})(w(s)v w(s)^{-1}).
$$
The weight of $P_i$ is therefore $w^{-1}\alpha_i=w_0 w_0^P\alpha_i$.

Use the involution $k\mapsto k^*$ given by $w_0\alpha_k=-\alpha_{k^*}$. The support of $w_0^P\alpha_i$ lies in the node $i$ and those Levi components touching it. This follows by applying the Levi reflections component by component. Assign to each omitted node $i$ the vector $\lambda_i=(d_{ij}/r_i)_j$, and to each Levi node the vector of an omitted node touching its component. Under the ratio hypothesis this is well defined, since every component touches an omitted node for a positive-dimensional factor of a simple group. Each vector is nonnegative of sum less than one. Substitute
$$
 q_i\mapsto q_i\prod_j h_j^{d_{ij}},\qquad
 x_a\mapsto e^{y_a} h^{\lambda_{i_a^*}}.
$$
Each $P_i$ acquires weight $-(r_i-1)\lambda_i$ by its torus weight and the support statement. Every term of $q_iP_i$ thus acquires exactly $\lambda_i$. For arbitrary degrees in type A use the [different reduced-word grading](type-a.md) instead. For the other classical cases in the statement see [the signed flag inequality](classical.md). The [chain criterion and linear test](chains.md) supply the remaining cases. All the substitutions are translations of the log variables for positive $h$, so preserve both the integral and the minimum. They give (4), (10) and (11). A nonzero degree on a flag factor gives a positive entry in its column, since $P_i$ is nonzero. Equivalently the word contains all simple letters since its inversion set on the left includes the highest root. Every cutting summand is nontrivial on some factor, since a trivial summand is incompatible with a nonempty regular zero locus of the expected codimension.
