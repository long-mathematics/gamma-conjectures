# Property $\mathcal O$ for nonnegative multidegrees

29 December 2026. Proposed proof with AI assistance. Independent adversarial review remains outstanding.

**Theorem proposed here.** Let $Y$ be a smooth regular complete intersection of positive dimension in a product of projective spaces. Assume nonnegative multidegrees, no zero equation class, and positive residual coefficients $r_i$ as in [the principal class calculation](nef.md). At $q_i=1$ the spectral radius on the full quantum cohomology is $T$ from (2), and the peripheral eigenvalues are its simple rotations by the roots of unity of order the Fano index of $Y$. In particular Property $\mathcal O$ and Gamma Conjecture I hold in the original sense.

The [proof for ample equations](origin.md) is shorter in its range. Here we use the divisor relations and the simple rightmost value of [the nef theorem](nef.md). We do not need [the multiplicity formula](faces.md). The main difficulty is that a row can be used to bound the cost of subtracting a scalar at several columns. The proof first allocates one nonnegative quantity per row, then estimates the resulting sums separately for each column. The [scalar lemma](angular.md) and [degree bounds](slots.md) contain the auxiliary inequalities.

## Reductions

Delete a singleton row of degree one by restricting to its hyperplane in that factor. The residual coefficient stays unchanged. If this leaves a point factor it can be dropped, since all remaining entries there vanish. We can take general equations by deformation. Form the graph on the remaining columns by connecting any two that occur in a common row. Components give a product, with each equation on one component. A factor of dimension zero before the deletions consists just of linear cuts. Indeed each row consumes at least one unit of the available $\sum(K_i-1)$, with equality in zero dimension.

It suffices to prove Property $\mathcal O$ on each positive-dimensional component. The genus-zero [product formula](https://arxiv.org/abs/alg-geom/9710014v1) makes the Euler operator a sum on tensor factors. Equality in the triangle inequality requires peripheral eigenvalues with one common phase. The index of a product is the gcd of the indices, by the splitting of $H^2$ and the definition of index. Simplicity follows since each allowed sum has just one choice in each factor. The rightmost value of the original presentation then equals the resulting radius, and its principal class is already known from the nef theorem.

Work in a connected component. If $I=\{i:r_i=1\}$ is empty, the [unshifted argument](modulus.md#unshifted-case) gives the upper bound and forces a common phase $w$ with $w^{r_i}=1$ for each $i$. The actual index is a multiple of $\gcd_i r_i$ by adjunction. Grading by the actual index gives the full orbit, so the indices coincide. More explicitly on cohomological degree $k$ use the scalar $\exp(\pi\mathrm i k/r_Y)$ for actual index $r_Y$. This conjugates the Euler operator to its multiple by $\exp(2\pi\mathrm i/r_Y)$ by the dimension axiom.

Two components will be treated directly. A conic in $\mathbb P^2$ and a $(1,1)$ curve in $\mathbb P^1\times\mathbb P^1$ are both $\mathbb P^1$, with index two and Euler eigenvalues $2,-2$. This distinction from the residual coefficients is important. In every other connected component with $I\ne\varnothing$ we prove a strict bound except at the positive solution. The grading then forces actual index one.

## The loss to be distributed

Use any solution $x$ of the divisor equations and their positive solution $p$. Put
$$
 b_i=|x_i|,\quad s_i=b_i/p_i,\quad
 t_j=|L_j(x)|/L_j(p),\qquad
 Q_i=p_i\left(r_i+\sum_j d_{ji}t_j-K_i s_i\right),\qquad
 B_j=\sum_i d_{ji} b_i-|L_j(x)|.
$$
Thus $0\le s_i,t_j\le1$. The $Q_i$ are nonnegative by the arithmetic-geometric mean inequality, since $s_i^{K_i}=\prod t_j^{d_{ji}}$ with $r_i$ additional ones. We have $Q_i=0$ only if $s_i=1$. The $B_j$ are nonnegative by the triangle inequality. For $i\in I$ set
$$
 H_i'=|x_i-C_i|+C_i-b_i,\qquad 0\le H_i'\le 2C_i.
$$
Subtracting $C_i$ within its own term of the Euler sum gives
$$
 \begin{aligned}
 T-\left|\sum r_i x_i-c\right|
   &\ge\sum_i r_i(p_i-b_i)-\sum_{i\in I}H_i'\\
   &=\sum_i Q_i+\sum_j B_j-\sum_{i\in I}H_i'.                         \tag{22}
 \end{aligned}
$$

For $i\in I$ with $b_i>0$ and $d_{ji}>0$, define
$$
 v_{ji}=\frac{L_j(x)}{d_{ji}x_i},\qquad f_{ji}=\frac{d_{ji}p_i}{L_j(p)}.
$$
These are nonzero. In products or sums with a prime use $d_{ji}$ copies of that row, for the column under discussion. Then
$$
 x_i=D_i\prod\nolimits'_j v_{ji},\qquad
 p_i=D_i/\prod\nolimits'_j f_{ji},\qquad t_j=s_i f_{ji}|v_{ji}|.
$$
Write $E(v)=|v-1|+1-|v|$, $d(\theta)=1-\cos\theta$. We have $E(v)\ge d(\arg v)$ by projection along $v$.

Call a column in $I$ large if $\sum_{j:d_{ji}>0}(d_{ji}-1)\ge2$. In such a column $D_i/C_i\ge4$ by $a^a/a!\ge2^{a-1}$. In the remaining columns of $I$ one has $(C_i,D_i)=(1,1)$ or $(2,4)$.

Use these allocations from each $B_j$, always omitting zero $b_i$ from the allocations.

* If only one column in $I$ occurs in the row, give it $d_{ji}b_i E(v_{ji})$, or half this amount if it is large. The full amount is at most $B_j$ by the triangle inequality on the other entries.
* When at least two columns of $I$ occur, call the row shared. If none is large, give each $d_{ji}b_i d(\arg v_{ji})$. The sum over **all** columns in the row would give $B_j$ by projecting onto $L_j(x)$.
* In a shared row containing a large column, give every large column $\tfrac12 d_{ji}b_i E(v_{ji})$ and every other contributing column $\tfrac12 d_{ji}b_i d(\arg v_{ji})$.

For the last rule write $y_i=d_{ji}x_i$ and $L=\sum y_i$. We use
$$
       \sum_i (|L-y_i|+|y_i|-|L|)\le2\left(\sum_i |y_i|-|L|\right).
$$
For real inputs one may take $L\ge0$ and this reduces to $\sum_i(y_i-L)_+\le\sum_i(-y_i)_+$. If the left side is nonzero, sum over the indices above $L$ and use $\sum y_i=L$. Integration of real projections over the unit circle proves the complex inequality. Thus all three rules use at most $B_j$. A row with $L_j(x)=0$ has every participating coordinate zero by the equations and needs no allocations.

Let $A_i$ be the sum allocated to $i\in I$. We prove $Q_i+A_i\ge H_i'$, with one specified case using also a share of $Q_k$ for a neighbor $k\notin I$. We will have strictness for $b_i<p_i$ in each estimate, after including that share.

## Large columns and columns without shared rows

For the moment take $b=b_i>0$, $P=p_i$, $C=C_i$, $M=K_i-1$. Suppose every participating slot supplies at least $\lambda b E(v)$, with $\lambda=1/2$ for large columns and $\lambda=1$ for other columns without shared rows. The inequality
$$
                        E(vw)\le E(v)+|v|E(w)
$$
and ordering the $v$ of modulus at most one first give $E(\prod'v)\le\max(1,b/D_i)\sum' E(v)$. Convexity of the shift from zero to $D_i$ gives $H_i'\le C E(\prod' v)$. Since $C/D_i\le\lambda$ we get
$$
              H_i'-A_i\le2(C-\lambda b)_+ .
$$
Indeed for $b<D_i$ use $A_i\ge(\lambda b/C)H_i'$ and $H_i'\le2C$.

Also $Q_i\ge P-b+Mb((b/P)^{1/M}-1)$ by applying the arithmetic-geometric mean inequality to the repeated $t_j$. When $\lambda b\ge C$ it suffices to use $Q_i>0$ for $b<P$. For $\lambda b<C$, minimizing this lower bound minus $2(C-\lambda b)$ over $b\ge0$ gives
$$
                 P[1-(1-2\lambda/K_i)^{K_i}]-2C.                    \tag{23}
$$
The minimum is at $P(1-2\lambda/K_i)^M$. Thus for large columns $P/C\ge4$ suffices, since $4(1-\exp(-1))>2$.

For the other columns without shared rows, the threshold for $P/C$ from (23) is below $7/3$. With one entry two, $P>4(1+1/P)$ if there is any other column in a participating row. Thus $P/C>1+\sqrt2$. If there is no such neighbor this is the excluded conic. With only entries one on the support, let $l$ be their count. Every row meets another column by the linear deletions and $p_k>1$ for every column in a connected component with an edge. Thus $P>(1+1/P)^l$, sufficient for $l\ge3$. For $l=2$ this gives $P>27/13$, the exact threshold for $K_i=3$. For $l=1$ the threshold is 2. This leaves only $P\le2$ with one entry one. In all the cases passing (23), $b=0$ is immediate from $Q_i\ge P>2C$.

### A leaf with $P\le2$

Here $P^2=P+\sum_{k\ne i}d_{jk}p_k$, so the row contains exactly one other entry, one in a column $k\notin I$. Write $y=x_i$, $b=|y|$, $a=|y-1|$, $A=P-1$ and $p=p_k=PA$. Then
$$
 x_k=y(y-1),\quad s=s_k=ba/p,\quad t_j=b^2/P^2,\quad
 Q_i=(P-b)^2/P,\qquad B_j=b+ba-b^2.
$$
The full $B_j$ is available to column $i$ and equals its allocation, also at $b=0$.

For a fixed $k$ the number of such leaves is at most $r_k$. Each gives a factor $1+P/p=P/(P-1)\ge2$ in the equation for $p^{r_k}$ after dividing out the self powers, all other factors are at least one, and $p\le2$. For $s>0$ put $\Phi(v)=v-1-\log v$. Then
$$
 Q_k=ps\left[r_k\Phi(1/s)+\sum_h d_{hk}\Phi(t_h/s)\right]
$$
by the equation for $s$. Use one copy of the first term and the term for this leaf in the second sum. Their total with the outer factor is
$$
           p(1-s)+p(t_j-s)+2ba\log(a/A).
$$
For $s=0$ use $p(1+t_j)$ from $Q_k$ directly, with zero logarithmic term by continuity. These shares never exceed $Q_k$ together.

Adding the share to $Q_i+B_j-H_i'$ gives
$$
                  A-a+PA+ba(2\log(a/A)-1).
$$
When the coefficient of $ba$ is negative, use $b\le1+a$. The resulting lower bound has derivative $2(1+2a)\log(a/A)$ and minimum zero at $a=A$, with equality requiring $b=P$. At $a=0$ the expression is positive. For nonnegative coefficient use $a\le P$, since $a(a-1)\le ba\le PA$. Then $A+PA-a\ge P^2-1-P=p-1>0$.

## The remaining shared rows

Fix a column of $I$ that is not large and has shared rows. Let $h\ge1$ count its shared slots with repetitions. Let $g$ count those among them in rows containing a large column. The remaining slots outside the $h$ shared ones will be called private, since no other column of $I$ meets their row. For this column write
$$
 C=C_i,\qquad T_0=p_i/C,\qquad b=b_i/C,\qquad
 R=(C/D_i)\prod\nolimits'_{\rm shared} f_{ji}.
$$
In particular $0<R<1$. We use [the bounds on $T_0,R$](slots.md). In every case $T_0>2$, so $b=0$ is immediate from $Q_i\ge p_i$. Assume $b>0$ and abbreviate the $v_{ji},f_{ji}$ by $v,f$. Put
$$
   V=(D_i/C)\prod\nolimits'_{\rm shared}v,\qquad
   W=\prod\nolimits'_{\rm private}v,\qquad
   S=\prod\nolimits'_{\rm shared} f|v|,\qquad
   \eta=|\arg V|\in[0,\pi],\qquad e=E(V).
$$
Thus $x_i/C=VW$, $|V|=S/R$ and $\prod' f|v|=b/T_0$.

Let $A_i^{\rm pr}=b_i\sum'_{\rm private} E(v)$. For $|W|\ge1$, use $E(VW)\le E(V)+|V|E(W)$ and $E(W)\le |W|\sum'_{\rm private}E(v)$ by ordering the private factors. For $|W|\le1$, reverse the roles in the first inequality and use $E(W)\le\sum'_{\rm private} E(v)$. In either case $H_i'/C\le e+\max(1,b)\sum'_{\rm private} E(v)$. Hence
$$
  (H_i'-A_i^{\rm pr})/C\le
     \begin{cases} e & b\ge1,\\ 2(1-b)+be & b\le1. \end{cases}         \tag{24}
$$
In the second case take the convex combination of the preceding estimate with $H_i'/C\le2$ using weight $b$ on the estimate.

Put $D_\theta=\sum'_{\rm shared}\lambda_j d(\arg v)$ with $\lambda_j=1/2$ on the $g$ slots, one otherwise. We have
$$
 \begin{aligned}
   (Q_i+A_i-A_i^{\rm pr})/C
     &= T_0-b+b\sum\nolimits'(f|v|-1)+bD_\theta\\
     &\ge T_0-b+b\log(b/(T_0 z)),\\
 z&=S\exp\left(-h(S^{1/h}-1)-D_\theta\right)\le1 .                    \tag{25}
 \end{aligned}
$$
Use the logarithm bound $v-1\ge\log v$ for positive reals in the private sum and the arithmetic-geometric mean inequality on the shared slots.

For $h\ge2$ take $m=h+2g+\mathbf1_{g=1}$. By [the angular averaging argument](slots.md#averaging-the-angles), $D_\theta\ge m d(\eta/m)$. The radial quantity $h(S^{1/h}-1)-\log S$ decreases weakly with $h$ by convexity of the exponential. Therefore $z\le z_m$ in [the scalar lemma](angular.md). By (19) and the strict bounds $T_0>m+1$ and $T_0(1-R)>m$,
$$
                T_0(1-z)>e\quad\text{if }e>0 .                      \tag{26}
$$

When $h=1$ and $g=0$ without private slots, use the phase argument directly. Then $K_i=2$, $C=1$, $T_0>2$, and $v=x_i$ by the equation. With $\alpha=\arg(x_i-1)$ (arbitrary at zero),
$$
 Q_i+A_i-H_i'=T_0+b^2/T_0
       -b(\cos(\alpha-\arg x_i)+\cos(\arg x_i))-(1-\cos\alpha)
       \ge(T_0/2-1)(1-\cos\alpha).
$$
Use the two-angle average and complete the square. At $\alpha=0$ the expression is at least $(T_0-b)^2/T_0$, as required.

In the other cases with $h=1$, $z=z_1$ if $g=0$, and $z\le\sqrt{z_1}$ if $g=1$. Thus $1-z\ge(1-z_1)/(1+g)$. Estimate (21) and the [one-slot bounds](slots.md#one-shared-slot) give (26) because $T_0\min(1/2,1-R)>(1+g)/(1-\exp(-2))$.

For $b\ge1$, the minimum in (25) over $b>0$ is $T_0(1-z)$ at $b=T_0 z$, proving (24) is covered and giving strictness for $b<T_0$, including when $e=0$. For $b\le1$ we must bound
$$
              T_0-2-b+b\log\left(\frac{b}{T_0 z\exp(e-2)}\right).
$$
If $T_0>3$, its minimum on this interval is either at one, already handled, or at $b=T_0 z\exp(e-2)\le1$ with value $T_0-2-b>0$. For $T_0\le3$ the only remaining case has $h=1,g=0$ with private slots. By (21), $z\exp(e-2)\le\max(R/(R+2),\exp(-1)/2)$. The one-slot bounds $T_0>2+R$ and $T_0>5/2$ imply $T_0(1-z\exp(e-2))>2$, which gives strict positivity also at the unrestricted minimum. This completes the column estimates.

## Equality

Summing the estimates in (22) gives the required bound. Equality forces $b_i=p_i$ on every column of $I$. In a connected component even one such equality forces $b_k=p_k$ everywhere, with a common phase, by equality in the row triangle inequalities and propagation through the graph. The equation at a column with $r_i=1$ forces this phase to be one. The positive value is simple by the [nef theorem](nef.md). This proves the claim, subject to independent review.
