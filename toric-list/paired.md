# Opposite rays and the principal Gamma line in arbitrary dimension

29 December 2026. Proposed theorem with a finite root check. Independent review is pending.

Let $X$ be a smooth complex toric Fano manifold of positive dimension $n$. Denote by $H$ the rational span of the primitive generators $v$ such that $-v$ is also a generator. Assume $\dim H\ge n-1$.

**Claims.**

* At zero logarithm the positive minimum of the mirror is a simple strictly rightmost eigenvalue (SR), and $[A_X]=[\widehat\Gamma_X]$.
* There is a real logarithm with this property at which the positive minimum is also the spectral radius and its index rotations are the entire peripheral spectrum. In the classification below one can take zero unless a factor of type D with $k\ge18$ occurs.
* For the type D factor by itself, Property $\mathcal O$ at zero holds exactly for even $2\le k\le16$. The first failure has dimension 19. For even $k\ge18$ the simple eigenvalue $-2k-1$ is uniquely largest in modulus. The [signed limit](paired-discrete.md) gives the exceptional sheaf at the opposite logarithm and the exact alternating exponential divergence in discrete Gamma I′.

This gives instances of [GHIKLS, Questions 6.12 and 6.13](https://arxiv.org/pdf/2405.16979v4#page=30) in unbounded dimension. The exceptional sheaf at zero is $\mathcal O_X$. The conclusion about the Gamma line uses the toric Jacobian comparison and the positive thimble of [GHIKLS, Theorems 7.5 and 7.7](https://arxiv.org/pdf/2405.16979v4#page=39). Below we prove the spectral assertions. The [large imbalance argument](paired-estimates.md) and the [root checker](paired.py) are part of the proof.

## 1. Restricting the twist in corank one

Use [Casagrande, Theorem 5, Lemma 6 and Proposition 7](https://arxiv.org/pdf/math/0210348v1). In full rank the factors are projective lines and the following two kinds of blocks, each of even dimension $N=2m$. In the indicated basis write $e_0=-\sum_{i=1}^N e_i$.

* The toric Del Pezzo block has rays $\pm e_i$ for $0\le i\le N$.
* The pseudo Del Pezzo block has $\pm e_i$ for $1\le i\le N$, and $e_0$.

In corank one the vertical rays in $H$ have this same description as a disjoint union of blocks in complementary summands. There are two further rays $v,w$ projecting to $1,-1$ on the rank-one quotient. Indeed Casagrande gives a toric bundle over $\mathbb P^1$ with exactly the same rays, allowing a change of fan. The bundle description supplies the lattice basis, not an assumption that the given Fano fan is a bundle. Write $a=v+w\in H$. It is nonzero by the corank condition.

If $v,w$ do not span a cone, $a$ is a vertical ray. In fact its expression in the basis of a cone containing $a$ has nonnegative integral coefficients summing to less than two by strict convexity of the anticanonical support function. A nonzero sum is necessary. If $v,w$ span a cone we have the following list up to reversing independent line axes, permuting coordinates and omitting uncoupled blocks.

| Case | Twist $a$ |
| --- | --- |
| Line axes only | Sum of an odd number $k\ge3$ of line axes |
| A | Sum of all but one basis axis of a pseudo block of size $N\ge4$ |
| B | Sum of every basis axis of a pseudo block and one line axis |

Here is a proof of this restriction. The dual height polytope is
$$
            x\in Q,\qquad \langle a,x\rangle-1\le y\le1 ,
$$
where $y$ is the height on $v$. The vertical product $Q$ has interval factors $[-1,1]$, cubes cut by $|\sum x_i|\le1$ for Del Pezzo blocks, and cubes cut by $\sum x_i\ge-1$ for pseudo blocks. **No vertex of $Q$ can have height $\langle a,x\rangle=2$**, since that would give at least $n+1$ tight ray inequalities at a vertex of a simple $n$-polytope.

For any coordinate $i$ with $a_i\ne0$, the rays $v,w$ together with all the paired basis directions except $i$ are independent. Casagrande's Lemma 6 extends $v,w$ by a choice of signs on those directions to a maximal cone. Unimodularity gives $|a_i|=1$. At the corresponding vertex the omitted coordinate must be zero, since it is integral and strictly between $-1$ and $1$. Thus the support size of $a$ is odd by $\langle a,x\rangle=2$, and is at least three. No Del Pezzo coordinate occurs. Omitting one such coordinate would force an odd sum on that block strictly between $-1$ and $1$.

Consider any active pseudo block of size $2m$, and let $p,q$ count its coefficients $+1,-1$, respectively. Put $K=p+q$. Consider its boundary vertices with one zero on the support and all other entries equal to signs with sum $-1$. Outside this block choose sign corners allowed by the other factors, taking sum zero on Del Pezzo blocks. Write $M$ for the maximum of the height inside this block over the indicated boundary vertices and $M'$ for the maximum from these outside choices. Then
$$
                              M+M'\le0.                              \tag{1}
$$
Indeed the possible total heights are even and form an interval in steps of two. In the chosen block, permute the zero among the active positions by swaps. Signs on active positions can also be permuted by using that zero as a buffer, and interchanging a sign on an active and inactive position changes the height by at most two. These operations connect all choices. On each other pseudo block the sign corners with sum nonnegative are connected by one-coordinate changes through the all-positive corner. Independent lines are unrestricted and Del Pezzo contributions vanish. The minimum total is at most one, by averaging the signs at a fixed omitted position in the chosen block and using balanced signs elsewhere. A value two is forbidden, proving (1). In particular $M'\ge0$ by averaging balanced signs.

If $p\ge m$, omit a positive position. Assigning the $m-1$ positive signs first to positive coefficients gives maximum $2m-p+q-1$ for this omission. If $q\ge m+1$, omitting a negative position gives maximum $2m-q+p+1$. In the remaining case $p\le m-1$, $q\le m$, one can attain $K-1$. Consequently either $K=1$, or all entries are positive, or exactly one is zero and the rest positive. For $K=1$ we would have $M'=0$, yet the cone extension omitting that sole position requires outside height two. Hence $K\ne1$. Each surviving active block has outside-corner contribution at least two when viewed from another block. Its own $M$ is at least $-1$, so at most one is active. In the all-positive case $M=-1$ and in the other case $M=0$. Condition (1) and the odd support size give exactly B and A, respectively.

The listed configurations do give smooth Fano fans. For the single-ray twist there is no cut at height two. In the other cases all relevant sign corners have odd height, and the extra pseudo-block vertices on $\sum x_i=-1$ have height at most zero. Every edge crossing the cut is in a coordinate direction of slope $\pm1$ for the height, since the non-coordinate directions of the active pseudo block lie on the cut-off cube facet. Thus at an added vertex the two horizontal inequalities and the vertical edge equations are unimodular. Surviving uncut vertices remain smooth. Each vertical facet has points below the cut, as one sees by taking the defining coordinate at its endpoint and the others near zero, or taking the sum equal to $-1$ on the extra pseudo facet. The same is true of both horizontal facets over interior points of $Q$. This verifies the claimed ray sets by polarity. For the spectral statements only the necessity of the list is needed.

## 2. Uncoupled factors

The mirror at all ones is the sum of the Laurent monomials on the rays. Its positive real minimum is nondegenerate by the positive log Hessian. At any point the local Jacobian algebra contributes its dimension as the multiplicity of the critical value. In particular proving strict dominance over every other critical point gives simplicity. Sums of disjoint potentials have product critical sets and additive values, so the strict rightmost assertion passes to products. For the modulus assertion equality also requires a common phase. The permitted rotations then have order the gcd of the factor indices, as required.

A projective line gives values $2,-2$. For a Del Pezzo block use $N+1$ variables of product one with potential $\sum(x_i+x_i^{-1})$. All the differences $x_i-x_i^{-1}$ agree. Each variable is $u$ or $-1/u$. Since the number of variables is odd, the product forces $|u|=1$. Equality in the triangle inequality for the value requires all terms to be the same sign, and the product forces the positive sign.

For a pseudo block use $k=N$ common variables, $P=\prod x_i$ and potential $\sum(x_i+x_i^{-1})+1/P$. For the twist on line axes only use $k$ odd and potential $\sum(x_i+x_i^{-1})+z+P/z$. In both cases write $s=k-2l\ge0$ where $l$ variables take the second root $-1/u$. For the line twist invert all common variables first, so that $z^2=1/P$ in the inverted convention. Put $h=1$ for the pseudo block and $h=2$ for the line twist. In the common quadratic equation we obtain
$$
   u-1/u=\eta u^{-s/h},\quad |\eta|=1,\qquad
   \lambda=(s+h)u+(s-h)/u .
$$
The displayed phase expression specifies the modulus, with the actual phase constrained by the original equations. For $s>h$ let $w>1$ solve $w-1/w=w^{-s/h}$. When $r=|u|\ge1$ we have $r\le w$. The resulting bound $(s+h)w+(s-h)/w$ is the positive minimum of $s(x+x^{-1})+h x^{-s/h}$, hence at most $2s+h$. When $r<1$ the equation gives $r^{s/h-1}\ge1/2$. Thus $r\ge(s-h)/(s+h)$, which gives a modulus bound $2s$. For the first inequality on $r$, put $a=(s-h)/h\ge1/2$ and use $(1+2/a)^a\ge\sqrt5>2$, by monotonicity in $a$.

The bounds are strict against the positive minimum for $k>s$. For $s=k$ equality requires $u=w$ or $-w$. The negative choice is impossible since in the pseudo case $1/P$ would be positive and in the odd line case $z^2$ would be negative. At $u=w$ the equations force the positive critical point. For $s=0$ in a pseudo block the value has modulus one. For $s=1$ in a line twist the bounds $1/3<r<3/2$ follow from $|u-1/u|=r^{-1/2}$ (using $r-1/r>r^{-1/2}$ at $3/2$). Hence $|3u-1/u|\le3r+1/r<6$, sufficient for $k\ge3$. The one-axis twist occurs with $a$ a ray and is checked separately by $z^4+z^3-1=0$, $\lambda=z^2+z^{-2}+2z$.

## 3. Coupled factors

In each remaining case the potential has the common sum $\sum_{i=1}^k (x_i+x_i^{-1})$ and the extra terms below, with $P=\prod x_i$. Variables $y,z$ are additional torus coordinates. In C the distinguished ray can be any member of the Del Pezzo block, by permuting its $N+1$ generators of sum zero and changing all signs if necessary.

| Case | $k$ | Extra terms |
| --- | --- | --- |
| A | $N-1$ odd | $y+1/y+1/(Py)+z+P/z$ |
| B | $N$ even | $y+1/y+1/P+z+Py/z$ |
| C | $N$ even | $1/P+P+z+1/(Pz)$ |
| D | $N$ even | $1/P+z+1/(Pz)$ |
| E with $\delta=\pm1$ | $N-1$ odd | $y+1/y+1/(Py)+z+y^\delta/z$ |

The last three rows are the single-ray twist on a Del Pezzo block, the unpaired pseudo ray, and a paired pseudo ray, respectively. Set $s=k-2l\ge0$, $\epsilon=(-1)^l$. The common variables take the two values $u,-1/u$ with $l$ of the latter, interchanging their names if necessary. Write $\Delta=u-u^{-1}$ and $L$ for the extra terms evaluated at a critical point. Then
$$
              P=\epsilon u^s,\qquad \lambda=s(u+u^{-1})+L .
$$
The other critical equations are as follows, writing $g(z)=z^2+z-z^{-2}$.

| Case | Relations | $\Delta$ | $L$ |
| --- | --- | --- | --- |
| A | $z^2=P$, $y^2=1+1/P$, $\xi=1/(Py)$ | $\xi-z$ | $2y+2z$ |
| B | $r=1/y$, $z=r-1/r$, $P=rz^2$, $\xi=1/P$ | $\xi-z$ | $2r+z+\xi$ |
| C | $P=1/z^2$ | $g(z)$ | $z^2+z^{-2}+2z$ |
| D | $P=1/z^2$ | $z^2+z$ | $z^2+2z$ |
| E | $y=z^{2\delta}$, $\xi=1/(Py)$ | $\xi=\delta g(z)$ | $z^2+z^{-2}+2z+\xi$ |

The positive minimum $T_k$ is strictly greater than $2k+c$ with $c=4,4,3,0,3$ respectively. For A use $y>1/z$ on the positive branch. For B use $1/y+y/z^2\ge2/z$ before combining the terms. For C and E use $z^2+z^{-2}+2z>3$, splitting at $z=1/2$.

The [estimates](paired-estimates.md) give $|\lambda|<T_k$ except at the positive point for $s\ge96$, with the real-part conclusion in D and a separate sharp modulus bound there. The finite verification below handles smaller $s$. The index of each coupled factor and of each block other than a projective line is one, since the opposite pairs give degree two and a displayed odd relation gives an odd degree.

## 4. The bounded set of imbalances

Run the [checker](paired.py) with assertions enabled using the packages in the repository requirements. The [transcript](paired.log) counts the entries tested. For each parity-compatible $0\le s<96$ we allow both signs $\epsilon$. Every value satisfies $|\lambda|<2s+4+c$, sufficient if $s<k$. If $s=k$ we only need $\epsilon=1$. We check strict real-part dominance of the positive point, and strict modulus dominance except in D with $s\ge18$. In the latter case the test gives just one entry with possible modulus at least $2s+1$. The known point $u=z=-1$ accounts for that entry.

For A put $P=\epsilon u^s$, $d=u-1/u$, $R=1/(P(P+1))$. Use
$$
   (d^2+P-R)^2=4d^2P,\qquad z=(R-d^2-P)/(2d),\quad y=1/(P(d+z)).
$$
No valid root has $d=0$, since $P=\pm1$ would then give either $y=0$ or $z^2\ne\xi^2$. For B substitute $z=1/P-d$ into $z^4+Pz^3-P^2=0$, using $r=P/z^2$. In B with $s=0$ just solve this equation with $P=\epsilon$.

For C, D and E express $\Delta=a(z)/b(z)$ and $P=c(z)/t(z)$ by the table. If $s=0$ take $P=\epsilon$. Otherwise solve
$$
             F_s(\Delta)=\epsilon(P+(-1)^s/P),\qquad
 F_0=2,\quad F_1=X,\quad F_{j+1}=XF_j+F_{j-1}.
$$
Indeed this is the power sum of the two common roots. Recover both choices of $u$ and retain every choice consistent with $u^s=\epsilon P$. These are polynomial root tests after clearing nonzero denominators. Remove powers of the variable at zero. Repeated roots need only be considered once. We use FLINT complex balls, discarding a branch only by an excluding interval. For the sign $+$ and $s>0$ we require a unique candidate for the positive critical point, which exists by strict convexity. In the reconstruction from $z$ the two possible common roots have opposite signs when $z$ is positive. In the reconstruction from $u$ all other coordinates are determined. Thus the candidate actually represents just the positive critical point for $s=k$.

## 5. A sharp modulus transition

For case D at all ones and even $k$, the choice $x_i=z=-1$ gives the value $-2k-1$. On the positive line
$$
 T_k-2k=\min_{a\in\mathbb R}
           \{2k(\cosh(a/k)-1)+2e^{-a/2}+e^{-a}\}.
$$
This is strictly decreasing with $k$, since the first term decreases at each nonzero $a$, and zero is never the minimizer. The finite test gives $T_{16}>33$ and $T_{18}<37$. The first inequality also follows from the strict modulus check at 16. For all even $k\ge18$ the negative value has modulus greater than $T_k$, proving failure of Property $\mathcal O$.

For $s<k$ the strict bound $2s+4\le 2k$ applies in D, by the finite check or the estimates. For $s=k$ the finite check and the last part of the estimates show that $-2k-1$ is the unique value of largest modulus and that only this one point gives it. In logarithmic coordinates the Hessian there has blocks $-2I_k,-\mathbf1,-\mathbf1^t,-2$ in row order. Its determinant has absolute value $2^{k-1}(k-4)$ for $k\ge18$, proving simplicity.

For these factors replace the coefficients of both horizontal rays by $\varepsilon>0$. As $\varepsilon\to0$, all critical points project into a compact subset of the vertical torus. Otherwise let $M$ be the largest modulus among the vertical monomials. Passing to a subsequence, $M\to\infty$ by the opposite pairs. Both horizontal terms have modulus at most $\varepsilon\sqrt M$ by their critical equation. Divide the vertical critical equations by $M$. The surviving monomials give a nonzero linear relation on rays of a proper face of the vertical Fano polytope, impossible since it is simplicial with linearly independent face generators. Here the face is exposed by a limit of the normalized logarithms of the vertical moduli.

Thus every limiting value is a critical value on the pseudo Del Pezzo block. That block has a unique simple largest-modulus value by §2. Near its positive point the two choices $z=\pm P^{-1/2}$ give exactly two branches by nondegeneracy, with opposite first variations $\pm2/\sqrt{P_*}$, where $P_*$ is the vertical positive product. The positive branch has strictly larger modulus for all small positive $\varepsilon$. All other branches keep a strict gap. The same choice on this factor in a product therefore gives the claimed real parameter.
