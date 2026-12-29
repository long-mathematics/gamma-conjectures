# The spectrum by Hodge difference

The [face formula](faces.md) can be applied separately to
$$
                \mathcal H_e(Y)=\bigoplus_{p-q=e}H^{p,q}(Y).
$$
In (17) replace each $h_A$ by the dimension of $\mathcal H_e(B_A)$, including $h_\varnothing=\mathbf 1_{e=0}$. The resulting determinant is on $\mathcal H_e(Y)$. This uses ordinary Hodge theory, with no assumption about the algebraicity of Hodge classes.

Indeed the shifted divisor operators preserve $p-q$. In positive degree this follows from the algebraic two-point correspondence and the divisor equation. Cup products by divisors and scalar shifts also preserve it. The projector to the positive joint point of a face is polynomial in these operators, so its application to $1$ has difference zero. Thus the isomorphism from $H^*(B_A)$ onto that joint space in the proof of (17) preserves Hodge difference. The comparison by supports then applies in each difference. In deformation to a smooth member with possibly singular partial intersections, use the general partial intersections for the numbers on the right. At fixed parameters the joint projectors are parallel under deformation and preserve the Hodge differences. Their ranks there are locally constant by continuity of the Hodge decomposition and the integer trace of a projector.

## Computing the input numbers

We describe [an integer implementation](hodge.py). Let $B$ be any one of the smooth intersections needed in (17), in a product $X$ with vector dimensions $K_i$ and $l$ equations. Use the compactly supported Hodge–Deligne polynomial $E$ and specialize
$$
                    E_t(Z)=E(Z;-t,-1/t).
$$
This is additive and multiplicative. For $B$ smooth projective it is $\sum h^{p,q}(B)t^{p-q}$, because $(-1)^{p+q}$ cancels the cohomological sign. In particular $t=1$ gives total dimension and $t=-1$ the Euler characteristic.

With no equations use $E_t(X)=\prod K_i$. Otherwise form the hypersurface $C$ in the projective bundle of lines in $\bigoplus_j L_j^\vee$, with equation $\sum_j y_j s_j=0$, where $s_j$ is the defining section in $L_j$. Over $B$ its fibers are $\mathbb P^{l-1}$ and off $B$ they are $\mathbb P^{l-2}$, as the projectivization of a kernel subbundle, with the empty fiber for $l=1$. Therefore
$$
                      E_t(B)=E_t(C)-(l-1)\prod K_i .
$$

Stratify the bundle by the set $J\ne\varnothing$ of nonzero $y_j$ and the sets of nonzero homogeneous coordinates in each projective factor. Fix one nonzero coordinate per factor to trivialize the bundles on that stratum. An unused positive-dimensional torus makes the contribution zero since $E_t(\mathbb C^\times)=0$. Thus for each factor untouched by $J$ take just one nonzero coordinate in $K_i$ ways. In the touched factors let $n_i$ be the number of nonzero coordinates, between $1$ and $K_i$, with $\binom{K_i}{n_i}$ choices. Denote the untouched factors by $n_i=0$ in the combinatorics.

The Newton polytope $P$ on the stratum is the Cayley polytope of the products of simplices with side lengths $d_{ji}$ on these coordinates, one product for each $j\in J$. Equivalently at the $j$th coordinate vertex of the row simplex use nonnegative coordinates in each touched factor summing to $d_{ji}$. Dehomogenizing eliminates one coordinate in each factor and one row coordinate, with no lattice index. The dimension is
$$
                \dim P=|J|-1+\sum_{n_i>0}(n_i-1).
$$
Indeed within single rows the differences span all directions of the touched factors, and projection onto the row simplex supplies the others. A single monomial has empty zero set. Otherwise the polytope is full-dimensional on the stratum. The coefficients are general for this support. All face hypersurfaces are smooth in the torus for a simultaneous open choice of coefficients by basepoint freeness there and finiteness of the faces.

## A torus stratum

Use [Katz and Stapledon, Theorem 1.5, Definitions 4.3 and 4.9, Example 4.5 and Theorem 4.10](https://arxiv.org/pdf/1404.3000v2#page=7) for a constant family with trivial subdivision. For $r(P)=\dim P+1>1$, specializing their formula at $uv=1$ gives the contribution
$$
             \sum_{F\le P} (-1)^{r(P)+r(F)} t^{-r(F)}
                           l^*(F;t^2)\,g([F,P];1).                   \tag{18}
$$
Here the empty face has rank zero and local polynomial one. In the trivial subdivision the link polynomial at one equals $g([F,P];1)$ by Example 4.5. The local polynomial is
$$
 l^*(F;x)=\sum_{G\le F}(-1)^{r(F)-r(G)}
                       h^*(G;x)\,g([G,F]^*;x)
$$
with the order reversed in the last interval. For an interval $I$ of rank $b>0$, $g(I;x)$ has degree less than $b/2$ and
$$
             x^b g(I;x^{-1})=\sum_{u\in I}(x-1)^{b-\rho(u)}
                                    g([\hat0,u];x).
$$
Read the coefficients above degree $b/2$ from the proper terms. Rank-zero intervals have polynomial one.

Every nonempty face is specified by a nonempty subset of the rows and a nonempty subset of the coordinates of each factor still touched. Indeed maximizing a linear functional selects the same maximizing coordinates in every row using that factor. Independent row heights can give the maximum to exactly the desired rows. Conversely these choices are recovered from the face. In intervals with nested endpoint sizes $m_i\le n_i$, intermediate sizes $w_i$ contribute multiplicity $\prod_i\binom{n_i-m_i}{w_i-m_i}$. The code thus groups equivalent choices without listing all coordinate subsets.

For a face with data $(J,n)$ the number of lattice points in its $k$th dilate is
$$
 \sum_{\substack{a_j\ge0,\ j\in J\\\sum a_j=k}}
      \prod_{i:n_i>0}\binom{n_i-1+\sum_{j\in J}a_j d_{ji}}{n_i-1}.
$$
In fact the $a_j$ are the row coordinates and each remaining factor is a simplex of the indicated total degree. Multiplying the series of these counts by $(1-x)^{r(F)}$ gives $h^*(F;x)$, of degree below $r(F)$ for a nonempty face. Take $h^*(\varnothing;x)=1$. This completes the calculation of (18).

The [transcript](hodge.log) includes the Hodge differences of a product of two elliptic curves as a check outside the Fano application, cubic hypersurfaces, the [incidence example](examples.md) and mixed multidegrees. Euler characteristics are also checked by adjunction, and for ample rows with positive residual coefficients we compare total dimensions with weak Lefschetz.
