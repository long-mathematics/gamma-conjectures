# Tests of the weighted degree formula

The finite [checker](check.py) uses only exact arithmetic. It is independent of the analytic transport used in the Gamma II part of this repository.

## Projective space and products

For $\mathbb P^n$ and ordinary curve degree $l>0$, take the usual projective embedding. In the contraction one may work with any fixed projective embedding for this computation. The entire space of centered tuples is the closure of polynomial maps without common zeros. Its weights consist of $1,\ldots,l$ repeated $n+1$ times with one copy of $1$ removed by centering. Its stack degree is $1/(l!)^{n+1}$, as required by the scalar period. A cyclic group of order $k>1$ fixes a coordinate subspace of the affine cone of dimension $(n+1)\lfloor l/k\rfloor$. This is at most $\lfloor(n+1)l/k\rfloor$.

For $\prod_i\mathbb P^{n_i}$ of multidegree $(l_i)$, use tuples for each factor with one common affine coordinate, fixing the leading vectors. Center the first nonconstant factor to eliminate the common translation. Constant factors have no variables. The weights are the union of the lists $1,\ldots,l_i$ repeated $n_i+1$ times, deleting **one** weight one overall. The map to the Segre tuple is regular with no common zero in the weighted coordinates. Indeed, if all Segre products yield the pure leading tuple then the map in each factor is constant and the common factors are all supported at a single point, contrary to the centering and nonzero tuple. Centering the Segre tuple amounts to another translation. The map is an isomorphism on the open parameter spaces of honest maps and preserves the marked cotangent line. Thus the regularized coefficient for this class is
$$
 \frac{(\sum_i(n_i+1)l_i)!}{\prod_i(l_i!)^{n_i+1}}.
$$

## Complete intersections

For a smooth complete intersection in $\mathbb P^n$ of multidegree $(q_i)$ with $r=n+1-\sum_i q_i\ge2$, take the sum over classes of ordinary degree $l$. Substitute the centered polynomial tuple through a general point into the equations of $X$. Each equation contributes weights $1,\ldots,lq_i$, since its leading term vanishes at the fixed point. The ambient tuple space has dimension $(n+1)l-2$ and the expected dimension of the common locus is $rl-2$.

For this test, the expected dimension is achieved. The basepoint-free locus is smooth of this dimension if nonempty, by freeness. If the common factor has degree $b>0$, the residual tuple defines a map of degree $l-b$ through the same general point. The parametrized residual space has dimension $r(l-b)$, also valid as zero when the residual map is constant. Adding the $b$ parameters of the monic common factor and removing the two parameters of the affine group gives at most $r(l-b)+b-2<rl-2$. The excluded pure leading tuple is the case where a constant map has just one distinct root of the common factor. The projective intersection is nonempty since the number of homogeneous equations is at most the ambient dimension. Every component has at least the expected dimension by the height theorem, hence meets the smooth open locus and has generic multiplicity one. The weighted complete intersection degree therefore gives the regularized coefficient
$$
 (rl)!\,\frac{\prod_i(lq_i)!}{(l!)^{n+1}} .
$$
In index one the common-factor bound would be an equality. The same ambient calculation would then need a boundary correction.

## Row equation and gluing

For $\mathbb P^n$ multiplication by $c_1$ at Novikov value one is $(n+1)$ times the cyclic shift on powers of the hyperplane class. The independent regularized row recurrence in the [short proof](radius.md) must recover the scalar factorial formula on multiples of $n+1$ and vanish off them. The script verifies twenty full periods for each $1\le n\le9$.

Finally the script tests the [gluing inequality](gluing.md) on the scalar multinomial sums for the [toric bundles](../discrete/bundles.md), for $1\le n\le8$, $1\le d\le90$, $1\le c\le30$, omitting pairs with zero coefficients. Here one may use $m=1$ since the anticanonical bundle of a smooth projective toric Fano is very ample. These examples include zeros in the initial degrees.

## Weighted products

The last check independently compares the regularized matrix row with the convolution of factorial series on $\mathbb P^{r-1}\times\mathbb P^{s-1}$. Quantum multiplication uses $H_1^r=q_1$, $H_2^s=q_2$ and $c_1=rH_1+sH_2$. Four pairs of dimensions and four pairs of weights, including negative rational values, give 1,280 exact coefficient comparisons. Negative weights test the equation with cancellations. The positive real growth statements use nonnegative weights on the curve classes.
