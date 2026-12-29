# A shifted modulus estimate with dependent flag divisors

29 December 2026. Proposed proof, pending independent review.

Use [the hypotheses of the real transform](perron.md), including the ample residual class on the ambient space. Allow every parabolic and all positive ambient weights $w_i$. In this note write $K_i$ for the coefficients of $c_1(X)$, $d_{ji}$ for the degrees of equation $j$ at node $i$, and $r_i=K_i-\sum_jd_{ji}>0$ for the residual coefficients. Write $g_i$ for the scalar line coefficient in [the joint eigenvalue test](symbols.md). Put
$$
 I=\{i:r_i=1,\ g_i>0\},\qquad
 C_i=g_iw_i\prod_j d_{ji}!,\qquad
 G_i=g_iw_i\prod_{j:d_{ji}>0} d_{ji}^{d_{ji}}\qquad (i\in I).
$$

**Claim.** If $G_i\ge4C_i$ for each $i\in I$, the spectral radius equals the positive rightmost value $T$ at every such parameter. With $I$ nonempty this is the unique eigenvalue on its spectral circle, with multiplicity one. In particular at all ones we obtain Property $\mathcal O$ and Gamma Conjecture I. The degree condition is equivalent to having at least one degree at least three or at least two degrees at least two in each column in $I$. Indeed $a^a/a!$ is one at $a=1$, two at $a=2$, and increases with successive ratio $(1+1/a)^a$.

The case $I=\varnothing$ uses the [unshifted phase argument](phase.md), including the index rotations. Assume henceforth that $I$ is nonempty and $c=\sum_{i\in I} C_i$. The dependence of the divisor spectra prevents using fixed one-variable lists of eigenvalues as in the [product proof](coupled.md). Instead we use the real Perron functions at two different parameters.

## Two lower bounds on the same loss

Fix any Euler eigenvalue $u$ on the section. By [the joint test](symbols.md) take simultaneous divisor eigenvalues $x_i$ on the ambient flag at the weights
$$
 Q_i=w_i\prod_j L_j(x)^{d_{ji}},\qquad L_j(y)=\sum_i d_{ji}y_i,\qquad
 u+c=\sum_i r_i x_i .
$$
Write $b_i=|x_i|$, $h_j=|L_j(x)|$. For nonnegative $a=(a_j)$ let $P_i(a)$ be the spectral radius of ambient quantum multiplication by $D_i$ at weights $w_i\prod_j a_j^{d_{ji}}$. On the positive locus these are the common Perron eigenvalues $\lambda_i$ in [equation (17)](perron.md#the-perron-derivatives), by the positive eigenvector. They are continuous and nondecreasing in every variable by nonnegative Chevalley coefficients. Write
$$
 P_i=P_i(h),\quad p_i=P_i(h_*),\qquad
 F(a)=\sum_i K_i P_i(a)-\sum_j a_j,
$$
where $h_*$ is the maximizer of [equation (15)](perron.md#formula). Thus $L_j(p)=h_{*j}$, $F(h_*)=T+c=\sum_i r_i p_i$.

We have $b_i\le P_i\le p_i$. The first inequality follows by taking entrywise absolute values. For the second put $\kappa=\max_i (K_i-r_i)/K_i<1$. If $m=\max_j h_j/h_{*j}>1$, the weights at $h$ are at most those at $h_*$ multiplied by $m^{\kappa K_i}$ in column $i$. Grading at these upper weights gives $P_i\le m^\kappa p_i$. Hence $h_j\le L_j(b)\le m^\kappa h_{*j}$, a contradiction. Monotonicity now gives the second inequality. At a vanishing $Q_i$ one has $x_i=0$ since every quantum arrow of $D_i$ has positive degree at $i$ and classical multiplication is nilpotent.

For $i\in I$ one has $p_i\ge G_i$. In fact the nonnegative subtraction in [equation (26)](symbols.md#a-scalar-coefficient-of-a-divisor-power), applied to the positive eigenvector, gives
$$
 p_i^{K_i}\ge g_iw_i\prod_j h_{*j}^{d_{ji}}\ge G_i p_i^{K_i-1}.
$$
Now define
$$
 S=\sum_i r_i(p_i-b_i),\qquad B_j=L_j(b)-h_j\ge0.
$$
We have the identity
$$
 S=F(h_*)-F(h)+\sum_i K_i(P_i-b_i)+\sum_j B_j.               \tag{40}
$$
In particular the right side bounds $S$ from below even after dropping its first difference. Equality in this weaker estimate requires $h=h_*$ by the strict maximum and boundary gap in the real transform. We shall use half the defining expression for $S$ and half of (40).


## Paying for the shift

For a complex number $v$ put $E(v)=|v-1|+1-|v|$. It lies in $[0,2]$, and the triangle inequality gives
$$
 E(vw)\le E(v)+|v|E(w),\qquad E(tv)\le E(v)\quad(t\ge1).
$$
Consider $i\in I$ with $b_i>0$. Below drop the subscript $i$ on $K,b,P,p,C,G$. Define
$$
 v_j=L_j(x)/(d_{ji}x_i)\quad(d_{ji}>0),\qquad
 W=\prod\nolimits'_j v_j,\qquad V=x_i^K/(g_iQ_i).
$$
The prime repeats a factor or summand $d_{ji}$ times. Since $\sum_j d_{ji}=K-1$,
$$
 x_i=G V W,\qquad
 E(V)\le |V|\left((P/b)^K-1\right).                            \tag{41}
$$
For the inequality take absolute values in the nonnegative subtraction (26) at $Q$. The resulting spectral bound is
$$
        |x_i^K-g_iQ_i|\le P^K-g_i|Q_i|.
$$
At positive moduli the real matrix on the right of the comparison has a positive eigenvector giving that radius. At any zero weights use continuity. Dividing by $g_i|Q_i|$ gives (41).

Define $H_i=|x_i-C|+C-b=C E(x_i/C)$. We prove
$$
 H_i\le \tfrac12(p-b)+\tfrac12 K(P-b)
                    +\tfrac b4\sum\nolimits'_j E(v_j).          \tag{42}
$$
For $b=0$ omit the last term and use $H_i=2C\le p/2$. Otherwise $G\ge4C$ gives
$$
 H_i\le C E(VW)\le C\min(1,|W|)E(V)
                  + C\max(1,b/G)\sum\nolimits'_j E(v_j).
$$
Indeed order the factors in $W$ with the small moduli first. All partial products have modulus at most $\max(1,|W|)$. When $|W|\ge1$ take $V$ first and when $|W|\le1$ take it last.

Use this bound with weight $\alpha=\min(1,b/(4C))$, and $H_i\le2C$ with weight $1-\alpha$. The latter contribution is at most $(p-b)/2$, and the weighted coefficient of the sum is at most $b/4$. For the remaining term put $s=K(P/b-1)$. If $s\ge1$, that term is at most $2C\alpha\le b/2\le K(P-b)/2$. If $0\le s\le1$, (41) bounds the term by
$$
     C|WV|(e^s-1)\le (Cb/G)\,2s\le K(P-b)/2 .
$$
This proves (42).

For each row we have
$$
 \sum_{i\in I:\,d_{ji}b_i>0}d_{ji}b_i E(v_{ji})\le 2 B_j .
$$
This is [the projection inequality in the product proof](../products/peripheral.md#the-loss-to-be-distributed). Indeed for $y_i=d_{ji}x_i$ and $L=\sum y_i$ the sum extended to all columns is $\sum_i(|L-y_i|+|y_i|-|L|)$. For real projections with $L\ge0$ it suffices that $\sum_i(y_i-L)_+\le\sum_i(-y_i)_+$, immediate by summing over the indices above $L$ when any exist. Reverse sign for $L<0$ and integrate projections.

Finally
$$
 T-|u|\ge S-\sum_{i\in I}H_i\ge \tfrac12(F(h_*)-F(h))\ge0.      \tag{43}
$$
The first inequality uses $r_i=1$ on $I$, and the second follows by adding (42) and using (40).

## Equality

If $|u|=T$ then $h=h_*$. Consequently each participating $b_i$ equals $p_i$, by $h_j\le L_j(b)\le L_j(p)$, and every row has a common phase at its contributing entries. In particular $b_i=p_i=P_i$ for $i\in I$ and every $v_{ji}$ there is positive real. Equation (41) forces $E(V)=0$, so $V$ is positive real. Hence $x_i=p_i$ at all shifted columns. Equality in the first triangle inequality of (43) forces all other nonzero summands to have the phase of $p_i-C_i>0$. Thus $u=T$. Its simplicity and the principal Gamma line are supplied by the real transform. Grading by the actual Fano index forces index one.

As an example, on the incidence flag of a line inside a five-plane in $\mathbb C^9$, the ambient coefficients are 5 and 8. A smooth hypersurface of bidegree $(4,7)$ has both residual coefficients one. The argument above applies at every positive pair of weights. The all-ones problem remains for general flags with a shifted column supported only on linear equations or on linear equations and a single quadratic. The extension to all positive parameters [can fail for linear equations](linear-boundary.md).
