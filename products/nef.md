# Nonnegative multidegrees and the principal class

29 December 2026. Proposed extension with AI assistance. Independent review is outstanding.

Allow zero entries $d_{ji}\ge0$ in the [product notation](README.md), with no zero row, $K_i\ge2$, $r_i=K_i-\sum_j d_{ji}>0$, and $\dim Y=n>0$. We allow $s=1$ as well. Use $0^0=1$ in $D_i$ and omit zero exponents from all products. Work with the ambient logarithmic parameter
$$
          \tau=\sum_i(\log q_i)H_i|_Y,\qquad q_i>0 .
$$
The restrictions need neither generate $H^2(Y)$ nor be independent. Weights are grouped by degrees in the ambient product, also when an effective class of the product has no representative in $Y$.

**Proposed theorem.** Equations (1) and (2) give a positive, simple, strictly rightmost eigenvalue on the whole quantum cohomology. It is the inverse radius of the regularized scalar period. The principal class is $[\widehat\Gamma_Y]$ on the stated real lift. For nonzero complex parameters the ambient algebra agrees with the algebra of the divisor equations after inverting all $L_j(x)$, and every joint generalized eigenspace on this open set is ambient. The result gives $\mathcal O_A$ and the corresponding Gamma I assertion at the origin in logarithmic coordinates. The [separate proof of Property $\mathcal O$](peripheral.md) treats absolute values at all ones.

The new point is simplicity in the presence of extra cohomology. The middle-degree argument for ample rows need not apply. We use all partial intersections and the [vertical degree-one formula](vertical.md) instead.

## Smoothness and the parameter conventions

It suffices to use general equations. Their line bundles are globally generated, so every partial zero locus $Y_J$ for $J\subseteq S=\{1,\ldots,l\}$ is smooth of the expected dimension. They are nonempty and connected. Indeed every nonempty subtuple has total degrees between 0 and $K_i-1$ in each factor, positive in at least one factor. Each corresponding negative summand of the Koszul resolution is acyclic by projective-space cohomology and Künneth. This also excludes the empty locus and gives $H^0(\mathcal O_{Y_J})=\mathbb C$. Each partial intersection is Fano by adjunction. The same argument applies after dropping unused projective factors in a partial intersection. Smooth complete intersections of the given type are deformation equivalent within the connected open locus of regular smooth sections. Parallel transport preserves the ambient classes, the Gamma class and all Gromov–Witten invariants grouped by ambient degrees. The conclusion therefore applies to every smooth regular complete intersection of the given type.

The mirror formula (3) and its differential consequence (4) still apply. For (3), [Iritani, Definition 4.5 and Corollary 4.8](https://arxiv.org/pdf/1101.4512v3#page=17) allow nef equations. The summands start at the indicated powers of $z$, since each summation degree $k$ has $L_j(k)\ge0$. The unit coefficient at order $z^{-1}$ after the divisor exponential is still $c(q)$. In the operator calculation one differentiates on the parameter space of the ambient product. The image of the $i$th logarithmic vector field is the restricted $H_i$. Thus if
$$
              M_i=H_i\star+\mathbf 1_{i\in I}q_i C_i\,\mathrm{id},
$$
the relations $M_i^{K_i}=q_i\prod_j L_j(M)^{d_{ji}}$ hold on the full space by associativity. The small products are polynomial in the ambient $q_i$ by the degree constraint and $r_i>0$.

## The filtration by partial intersections

Use complex cohomology in all degrees and set
$$
 V_J=\mathrm{im}(H^*(Y_J)\longrightarrow H^*(Y)),\qquad
 W_J=V_J\Big/\sum_{j\in J}V_{J\setminus\{j\}}.
$$
Each $V_J$ is invariant under all $M_i$. For even input this follows from [Iritani, Proposition 2.4 and Corollary 2.5](https://arxiv.org/pdf/1101.4512v3#page=8) applied to the nef bundle cutting $Y$ in $Y_J$, grouping degrees first in $Y_J$ and then in the product.

For clarity, that reference sets aside odd cohomology. For multiplication by a divisor we only need the two-point pushforward with one input, for which the same cycle identity works in every parity. In positive degree on $Y_J$ pull the section to the bundle of sections on the source curve. Evaluation at the outgoing mark gives a surjection to the pullback of the original bundle. Indeed a line bundle nonnegative on each component of a genus-zero tree has zero first cohomology after subtracting one smooth mark, by successively removing leaves away from the mark. The same holds in families by base change. In the zero-section formula for the virtual cycle, first impose the value at the outgoing mark by refined pullback and then take the Euler class of the kernel. This is the cycle computation in the proof of Proposition 2.4. A class pulled back at the other mark, even or odd, can be capped with this identity by the projection formula. Pushing by the outgoing evaluation and using proper base change for refined pullback gives a restriction from $Y_J$. The divisor equation supplies the intersection number, constant on the grouped class. This proves the asserted invariance. All operators used are even.

For every $j\in J$ we claim
$$
                     L_j(M)|_{W_J}\ \text{is nilpotent}.              \tag{16}
$$
The classical term is zero on $W_J$. For $a:Y_J\hookrightarrow Y_{J\setminus\{j\}}$ the self-intersection identity gives $L_j(H)\cup\gamma=a^*a_*\gamma$ on $Y_J$. Upon restriction to $Y$ this lies in the denominator.

For the terms preserving ordinary cohomological degree, the dimension axiom requires anticanonical degree one. These ambient degrees are among the $e_i$ with $r_i=1$. By the divisor equation the coefficient for $L_j(M)$ at $q_i$ is
$$
                        d_{ji}(Z_i+C_i\,\mathrm{id}).
$$
If $d_{ji}>0$, formula [(15)](vertical.md#a-consequence-for-partial-intersections) puts its image on $V_J$ inside $V_{J\setminus\{j\}}$. Every other quantum term lowers ordinary degree by at least two. As the numerator and denominator are graded vector spaces, this proves (16).

It follows that any joint point on $W_J$ satisfies $L_j(x)=0$ for **every** $j\in J$. By the relations each coordinate in the support of one of those rows is zero. In particular a joint value with all $L_j(x)\ne0$ occurs only in $V_\varnothing$. Indeed on its generalized eigenspace each $L_j(M)$ is invertible, so projection to $W_J$ kills the part in $V_J$ whenever $J\ne\varnothing$. Projectors to generalized eigenspaces are polynomials in the commuting operators, hence preserve every $V_J$. Starting with $V_S$ and descending in $|J|$ proves the assertion. No splitting of the filtration into orthogonal summands is needed.

## The positive solution and the open algebra

The logarithmic contraction and the maximum-ratio estimate of [the product proof](README.md#the-positive-solution-is-simple-if-present) still work. We have $p_i^{r_i}\ge q_iD_i$. For $r_i=1$ equality $p_i=q_iC_i$ requires every participating row to be a singleton of degree one in that factor. Thus $T\ge0$. If $T=0$, every $r_i=1$ and all equations are such hyperplanes, giving $n=0$, excluded here. The joint point $p$ is the only one giving real part $T$ and its Jacobian is invertible. It lies on the open set of (16). The ambient image $V_\varnothing$ is cyclic by the same triangular argument with divisor monomials, so the multiplicity is at most one.

The [concentration and fundamental-solution argument](README.md#occurrence-and-the-principal-class) works verbatim with zero coefficients in the log-sum inequality, omitting the corresponding terms. Every $L_j(p)>0$, which is what the Gamma-ratio step requires. The coordinate partition of the toric divisors still exists since the column sums are at most $K_i-1$. This gives occurrence, simplicity, the projective Gamma limit and the radius assertion. The identification with the principal class uses [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30).

Finally the [localization proof](spectrum.md) works on inverting all the row forms. With the parameters already invertible this makes all coordinates invertible, and solving for $q_i$ identifies the open family with the corresponding open set in affine $x$-space. The positive solutions range over all positive $x$, so the kernel of the map to $V_\varnothing$ vanishes there. The resulting isomorphism survives specialization with multiplicities. Outside this open set there can now be joint values other than the origin. We do not use (9) in this generality.
