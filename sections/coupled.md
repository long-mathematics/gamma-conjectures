# Property $\mathcal O$ for coupled cuts on products of maximal quotients

29 December 2026. Proposed proof with AI assistance, pending independent adversarial review.

**Claim.** Take a product of arbitrary complex Picard-rank-one flag varieties. For a smooth complete intersection of positive dimension in the expected codimension, cut by nonzero nef line bundles with ample residual class on the product, the original Property $\mathcal O$ and Gamma Conjecture I hold at all Novikov variables one. An equation can involve any subset of the factors.

Use the [real Gamma comparison](perron.md) for the principal class and simple rightmost eigenvalue. We need the modulus when a scalar shift is present. We extend the [nonnegative multidegree proof for products of projective spaces](../products/peripheral.md), using its [angle lemma](../products/angular.md) and [count of shared degrees](../products/slots.md). The extra issue is that a nonprojective factor supplies its own complex spectral parameter, which may change both modulus and angle.

## Reduction to independent ambient spectra

Replace each quadric by its ambient projective space and insert its degree-two equation. The other multidegrees extend unchanged, with lifts of equations by the hypersurface exact sequence and the vanishing of intermediate line cohomology on projective space. Quadric curves are taken as projective lines with their primitive generator. A homogeneous quadric surface has Picard rank two and is already a product of projective lines. Delete a singleton linear equation on a projective factor by replacing that factor by the hyperplane, deleting a point factor if necessary. Use general equations and deformation invariance as in [the flag proof](perron.md#remaining-steps). All these operations preserve the residual coefficients on surviving columns. For the projective hyperplane steps the restricted sections range over the complete linear systems by surjectivity. Singleton linear equations on other factors are retained.

A row denotes an equation and a column a factor. Join columns occurring together in a row and separate connected components as in [the product reduction](../products/peripheral.md#reductions). A one-column component uses [the single quotient argument](rank-one.md), or is a point. For a component with at least two columns, every column has a mixed row, and the dimension is positive: a mixed row consumes at least two units of degree while the column totals are at most $K_i-1\le\dim X_i$. It suffices to work on one such component. For products, the peripheral values have to align, the allowed orders combine by gcd, and the simple lines tensor.

Use $K_i$ for the original index of the factor, $d_{ji}$ for the degrees, $r_i=K_i-\sum_j d_{ji}>0$ for the residual coefficients and $I=\{i:r_i=1\}$. Assume $I$ nonempty, since [the phase argument](phase.md) handles the unshifted case. Let $M_i$ be quantum multiplication by the generator on the $i$th factor at one. Write $A_i$ for its Perron root raised to $K_i$ and $g_i$ for the scalar line coefficient. For a projective factor both are one. Set
$$
  D_i=\prod_{j:d_{ji}>0}d_{ji}^{d_{ji}},\qquad C_i=g_i\prod_j d_{ji}!,
  \qquad L_j(x)=\sum_i d_{ji}x_i.
$$
Thus $D_i$ here is a **number** as in the product proof. The scalar shift is $c=\sum_{i\in I} C_i$.

For each Euler value $u$ on the section there are numbers $x_i$ and $z_i$ with
$$
   u+c=\sum_i r_i x_i,\qquad
   x_i^{K_i}=z_i\prod_j L_j(x)^{d_{ji}},\qquad
                    z_i=\nu_i^{K_i},\quad \nu_i\in\operatorname{Spec} M_i .
                                                                 \tag{34}
$$
Indeed apply [the joint test (25)](symbols.md), the product formula and grading in each factor. At zero induced weight the factor divisor is nilpotent and any $\nu_i$ can be chosen. The positive solution $p_i$ with $z_i=A_i$ is supplied by the Perron saddle, with $T+c=\sum_i r_i p_i$. Writing $f_{ji}=d_{ji}p_i/L_j(p)$ at a participating entry gives
$$
             p_i^{r_i}=A_iD_i\prod_{j:d_{ji}>0} f_{ji}^{-d_{ji}} . \tag{35}
$$
In particular every $p_i>1$ by the mixed-row condition.

## The available estimates

Set $b_i=|x_i|,\ s_i=b_i/p_i,\ t_j=|L_j(x)|/L_j(p)$ and $\gamma_i=|z_i|/A_i\le1$. Thus
$$
                 s_i^{K_i}=\gamma_i\prod_j t_j^{d_{ji}}.
$$
The maximum of the $s_i$ is at most one by $r_i>0$ and the triangle inequality, and so is each $t_j$. Define
$$
 Q_i=p_i(r_i+\sum_j d_{ji}t_j-K_i s_i),\quad
 B_j=\sum_i d_{ji} b_i-|L_j(x)|,\quad
 H_i'=|x_i-C_i|+C_i-b_i .
$$
Each is nonnegative, using the arithmetic-geometric mean with $r_i$ additional ones for $Q_i$. As in [equation (22) of the product proof](../products/peripheral.md#the-loss-to-be-distributed),
$$
            T-|u|\ \ge\ \sum_i Q_i+\sum_j B_j-\sum_{i\in I}H_i'.    \tag{36}
$$
For $i\in I$, $b_i>0$, let $v_{ji}=L_j(x)/(d_{ji}x_i)$ at participating entries. Write a prime on a sum or product to repeat each factor $d_{ji}$ times. Then
$$
       x_i=z_iD_i\prod\nolimits'_j v_{ji},\qquad
       t_j=s_i f_{ji}|v_{ji}|,\qquad
       Q_i\ge p_i-b_i+b_i\log(b_i/(p_i\gamma_i)).                   \tag{37}
$$
For the inequality use $a-1\ge\log a$ on $a=t_j/s_i$ and multiply the ratios using (34). In particular $Q_i\ge p_i(1-\gamma_i)$. If $b_i=0$, directly $Q_i\ge p_i$.

Call the following shifted columns **large** for allocation purposes:

* Projective columns with $\sum_{j:d_{ji}>0}(d_{ji}-1)\ge2$, exactly as in the product proof.
* All nonprojective columns except $\operatorname{Gr}(2,5)$ or its dual with all participating degrees one.

For each large column $A_iD_i\ge16$ and $A_iD_i/C_i\ge4$ by [the factor bounds](factors.md) and the elementary degree ratios. Every other shifted column is either an ordinary small projective column or the indicated Grassmannian with $C_i=3$.

Use exactly [the row allocations of the product proof](../products/peripheral.md#the-loss-to-be-distributed). For clarity put $E(v)=|v-1|+1-|v|$, $d(\alpha)=1-\cos\alpha$. In a row with just one shifted column give it $d_{ji} b_i E(v_{ji})$, halved for a large column. In a row with at least two shifted columns give each $d_{ji}b_i d(\arg v_{ji})$ if none is large. Otherwise give each large column half its $E$ expression and each remaining shifted column half its $d$ expression. Omit zero $b_i$ throughout. These totals are bounded by $B_j$ by the projection and triangle inequalities proved there, independent of the equations for $x$. When $L_j(x)=0$, every participating $x_i=0$ by (34). Write $U_i$ for the sum allocated to column $i$.

## The new large-column estimate

Fix a large column and write $P=p_i$, $C=C_i$, $D=D_i$, $A=A_i$, $z=z_i$, $\gamma=\gamma_i$, $T_0=P/C>4$ and $b=b_i/C$. We show $Q_i+U_i\ge H_i'$, strictly for $b<T_0$. At zero this follows from $Q_i\ge P$. If $1-\gamma\ge 2C/(AD)$, (37) alone suffices strictly since $P>AD$ and $H_i'\le2C$.

Otherwise
$$
                 |Dz-2C|\le DA-2C .                             \tag{38}
$$
Indeed if $2C\le Dg_i$ this follows from (29) in [the single quotient proof](rank-one.md), or from $z=1$ on a projective factor. In the remaining case every participating degree is one, and (31) gives (38) since the radial alternative has just been excluded.

Put $V=Dz/(2C)$, $W=\prod' v_{ji}$ and $e=E(V)$. Thus $x_i/C=2VW$ and $e\le\min(2,T_0(1-\gamma)/2)$ by (38). The following is [the private-factor estimate (24)](../products/peripheral.md#the-remaining-shared-rows) at half scale:
$$
   \frac{H_i'-U_i}{C}\le
     \begin{cases}
           e & b\ge2,\\
           2-b+be/2 & b\le2 .
     \end{cases}                                                \tag{39}
$$
Indeed $E(2VW)\le E(VW)$ by the triangle inequality. Use $E(uv)\le E(u)+|u|E(v)$, ordering the factors of modulus at most one first to get $E(W)\le\max(1,|W|)\sum' E(v_{ji})$. For $|W|\ge1$ put $V$ first in $VW$, and otherwise put $W$ first. The cost apart from $e$ is at most $\max(1,b/2)\sum'E(v_{ji})$. The allocation is at least $(b/2)\sum'E(v_{ji})$ in these units. For $b\le2$ combine the estimate with the bound 2, using weight $b/2$ on the estimate.

For $b\ge2$ equation (37) gives $Q_i/C\ge T_0(1-\gamma)\ge 2e$. If $\gamma=1$ it is strictly positive for $b<T_0$. For $b\le2$, subtracting (39) from the lower bound (37) and minimizing over all positive $b$ leaves
$$
                 T_0-2-T_0\gamma \exp(e/2-1).
$$
This is strictly positive. For $\gamma\le1-4/T_0$ it is at least two. Otherwise put $v=T_0\gamma\ge T_0-4$. The subtracted term is at most $v\exp((T_0-v)/4-1)$. For $T_0\ge8$ its maximum on this range is $T_0-4$. For $4\le T_0\le8$ use the unrestricted maximum $4\exp(T_0/4-2)$ and note that $T_0-2-4\exp(T_0/4-2)$ is nondecreasing and positive at four. This proves the desired estimate.

## The remaining shifted columns

For an ordinary small projective column the proof in [the product argument](../products/peripheral.md#large-columns-and-columns-without-shared-rows) applies with the following checks of its dependencies.

* For the column itself $z_i=1$, so all radial and angular formulas used there are unchanged. In the neighbor estimates the only requirements on (35) are $p_k>1$, $A_kD_k\ge1$, and $A_kD_k\ge16$ for large shifted neighbors. In particular a shared slot with another shifted column $k$ gives $p_k\ge A_kD_k(1+P/p_k)$ with $P=p_i$, by the binomial inequality. Thus [the size estimates](../products/slots.md) still apply. In the one-slot equality case $A_kD_k=1$ forces the neighbor to be projective. Linear singleton rows there have already been removed, so the only exceptional equality is still the $(1,1)$ curve. The conic and the $(1,1)$ curve both give $\mathbb P^1$.
* In the leaf estimate with $P\le2$ and a neighbor $k\notin I$, (35) still implies at most $r_k$ such leaves. When $s_k>0$ the formula for the available $Q_k$ in that estimate now has the additional nonnegative term $-p_ks_k\log\gamma_k$. Indeed multiply the ratios $1/s_k$ repeated $r_k$ times and $t_j/s_k$ repeated $d_{jk}$ times. Their product is $1/\gamma_k$. The same shares therefore fit, with the zero case using the unchanged direct formula. The identity $x_k=x_i(x_i-1)$ there uses only the projective leaf equation. No allocation to a large shifted column uses $Q_k$.

It remains to check a column of $\operatorname{Gr}(2,5)$ or its dual with four unit slots. Here $g=C=3$, $A>11$. At $b_i=0$ use $P=p_i>A$. At the smaller root of $z^2-11z-1$ one has $|z|<1$ and $Q_i\ge P(1-|z|/A)>10>2C$. Thus take $z=A$. The column equation in (37) is exactly the one in the product proof with its number $D_i$ replaced by $A$. With no shared slots, use (23) there with $\lambda=1$, $C/A<1$, $P/C>11/3$.

With shared slots, let $h$ count them and $g'$ count those with a large neighbor. Put $T_0=P/3$, $R=(3/A)\prod_{\rm shared} f_{ji}$. For $h\ge2$ let $m=h+2g'+\mathbf 1_{g'=1}$. In [the slot calculation (27)](../products/slots.md#contributions-from-neighbors), take
$$
           L(P)=\frac{11}{3}
              (1+X_1(P)/P)^{h-g'}(1+X_{16}(P)/P)^{g'},\qquad
               X_d(P)=\tfrac12(d+\sqrt{d^2+4dP}).
$$
We have $T_0\ge 1/R\ge L(P)$ by (35). For the twelve cases $2\le h\le4,\ 0\le g'\le h$ the [rational check](factors.py) gives $L(3(m+1))>m+1$. The same monotonicities as in (27) give $T_0>m+1$ and $T_0(1-R)>m$. For $h=1$, $R<3/11$ and $T_0>11/3$ suffice for (29) there when $g'=0$. If $g'=1$ then $P>11(1+16/P)$ implies $P>15$, sufficient for (29). In both cases $T_0>3$. Thus all hypotheses for [the private and shared estimates (24)–(26)](../products/peripheral.md#the-remaining-shared-rows) hold. The angular inequalities involve only these bounds and the indicated allocation weights. This proves the remaining estimates with strictness when $b_i<p_i$.

## Conclusion

In (36) each shift has now been covered with the indicated disjoint shares. Equality outside the separately treated curves requires $s_i=1$ at every shifted column. From one such column (34) forces every participating row to attain $t_j=1$, so all its contributing terms have maximal magnitude and common phase. This propagates over the connected component. In particular $|z_i|=A_i$ for all $i$, forcing $z_i=A_i$ by the cyclic Perron argument: the powers $M_i^{K_i}$ on the residue blocks are irreducible with a positive scalar diagonal contribution $g_i$. Equation (34) at a shifted column then forces the common phase to equal one. Thus the only peripheral value in this case is $T$, simple by [the real theorem](perron.md). Grading by the actual Fano index forces index one. This completes the claim.

The argument uses independent one-parameter spectra of the ambient factors. In a single flag with several omitted nodes the polynomial subtraction (26) of [the joint test](symbols.md) still holds, but equation (34) with fixed lists of $z_i$ is unavailable.

## Direct checks without the angle inequalities

For two factors take $l\ge1$ mixed rows of degree $(d,d)$, $1\le d\le3$, and singleton linear equations to reach both column sums $K_i-1$. Put $m=ld+1$. For $x_i\ne0$ cancel the singleton factors in (34), obtaining
$$
                  x_i^m=d^{m-1}z_i(x_1+x_2)^{m-1}.
$$
If $x_1+x_2\ne0$, every shifted Euler value $u+c=x_1+x_2$ therefore has the form
$$
             (\alpha_1+\alpha_2)^m,\qquad
             \alpha_i^m=d^{m-1}z_i
$$
where we also allow $\alpha_i=0$ for any vanishing coordinate. Indeed divide both coordinates by the same $(m-1)$-st power of an $m$-th root of the sum. The zero sum is included by taking both parameters zero. The shift is $c=(d!)^l(g_1+g_2)$.

The [direct test](coupled.py) isolates the roots using integer characteristic polynomials of the divisor residue blocks and complex balls. It includes the zero choice regardless of survival. All $m$ common rotations of the pair of positive roots give the same value $T$ exactly. The [transcript](coupled.log) has 698 cases and 918,704 strictly separated candidate pairs. Only the required 3,068 pairs across the cases fail strict separation. In 741,394 pairs at least one nonzero ambient power is certified nonreal. Pair counts include the redundant rotations and do not measure algebraic multiplicities. These tests challenge the modulus estimate independently of the allocation argument and use the same necessary eigenvalue equations.
