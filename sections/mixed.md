# Linear columns with fiber $\operatorname{Gr}(2,5)$ or its dual

Proposed extension, 29 December 2026. Independent review is outstanding.

**Claim.** At all ones the [fiber test](fibers.md#result) for Property $\mathcal O$ and Gamma I also allows shifted columns of all ones on fibers $\operatorname{Gr}(2,5)$ and $\operatorname{Gr}(3,5)$, in arbitrary combination with the other allowed columns. Dependencies among divisors of the same flag are allowed. In particular on a type A partial flag the only remaining restrictions in this test concern projective fibers and the quadric $\operatorname{Gr}(2,4)$.

For example, take flags of dimensions 2 and 5 in $\mathbb C^7$ cut by four general equations of bidegree $(1,1)$. Both elementary fibers are of the additional type, and both residual coefficients are one. The ambient dimension is 16 and the ample cuts are smooth and connected in succession.

## 1. Constants and notation

Use the hypotheses and notation of [the fiber argument](fibers.md). We assume at least one shifted column. All $w_i=1$. We call a column of the additional type a **Grassmannian column** in this note only. For every shifted column $i$, the numbers $m_i,R_i,C_i$ there satisfy
$$
       K_i\ge3,\qquad C_i\ge3,\qquad R_i/C_i\ge8/3,\qquad
       m_i>11,\qquad (22/5)C_i-m_i<11/5 .                          \tag{52}
$$
For a Grassmannian column $C_i=3,\ R_i=8,\ m_i=(11+5\sqrt5)/2>11$. For all other columns under consideration $m_i\ge4C_i$.

Indeed for projective space $g=A=\sigma=1$ by its quantum relation. The allowed degree products have $\prod d_{ji}!\ge4$ and $A D_0/C_i\ge4$, with a ratio below $22/5$ only for two quadratic slots and the rest linear. Then $C_i=4$. For a quadric $g=2$ since the tangent directions of lines form a quadric, and $A\ge\sigma=4$ by [the fiber calculation](fibers.md#4-checking-the-range-of-fibers). Here the ratio can fall below $22/5$ only with one quadratic and the remaining slots linear, again $C_i=4$. On the two additional fibers use the [degree-five calculation](factors.md) and $g=3$, so any quadratic or higher slot gives $m_i>22$. On all other fibers use $A/g\ge40/7$, $\sigma/g\ge3$ and $g\ge3$ by the [classical estimates](factors.md) and [finite check](fiber_bounds.log). This proves (52). For the degree products the ratios for a single nonzero degree $1,2,3$ are $1,2,9/2$ respectively and increase thereafter.

Write $b_i=|x_i|$ for the absolute values of the simultaneous divisor eigenvalues from [the symbol test](symbols.md), $h_j=|L_j(x)|$, $P_i=P_i(h)$ and $B_j=\sum_i d_{ji}b_i-h_j$. Put $H_i=|x_i-C_i|+C_i-b_i$ on shifted columns, zero elsewhere. As in [the loss identity](multinode.md#two-lower-bounds-on-the-same-loss), $S=\sum r_i(p_i-b_i)$ satisfies $T-|u|\ge S-\sum H_i$.

## 2. Columns to estimate at the given parameters

Call a shifted column small if $b_i\le(12/5) C_i$. Here and below a column occurs in a row if $d_{ji}>0$. Select a set $J$ of small columns by the union of these rules.

1. Select every small column in a row containing at least two small columns.
2. Outside the Grassmannian columns, select all those with $b_i<2C_i$.
3. Select Grassmannian columns with $b_i\le5$, and also those with $b_i<6$ that occur with any other shifted column in some row.

First take an unselected shifted column. Suppress $i$ and use $s=K(P/b-1)$ from (48). Here $b\ge (5/3) C>0$. We have
$$
        H\le K(P-b)+\omega b\sum_j' E(v_j),\qquad
                      v_j=L_j(x)/(d_{ji}x),                         \tag{53}
$$
where $\omega$ is $5/12$ if $b>(12/5)C$, $1/2$ if $2C\le b\le(12/5)C$, and $1$ otherwise. The prime counts a slot $d_{ji}$ times.

If $s\ge6/5$ use $H\le2C\le b s$. Otherwise use (51) there with $\theta=1$, taking the better order. The coefficient in front of $b\sum' E(v_j)$ is at most $\max(C/R,C/b)$, which is bounded by $\omega$. The radial term divided by $b$ is at most
$$
                \frac C R (1+1/K)(e^s-1)
                            \le\tfrac12(e^s-1)\le s .
$$
For the last inequality use convexity on $[0,6/5]$ and $e^{6/5}<17/5$ (sum through degree nine and bound the tail by $(6/5)^{10}/(10!(1-6/55))$).

Let $U_j$ be the total assigned by the last term of (53) in row $j$ over unselected shifted columns. We always have $U_j\le B_j$. Indeed if $\omega=1$, this is the only shifted column there by rule 3 and the triangle inequality gives
$$
  d_{ji} b_i E(v_j)= |L_j(x)-d_{ji}x_i| + d_{ji}b_i-h_j\le B_j.
$$
Otherwise use the [projection inequality](../products/peripheral.md#the-loss-to-be-distributed) giving the bound with coefficient $1/2$. In a row meeting $J$, all unselected shifted columns have $\omega=5/12$ by rule 1. Since $E\le2$, we have in addition
$$
                   U_j\le (5/6)\sum_{i\notin J} d_{ji} b_i .         \tag{54}
$$


## 3. A single change of the real comparison point

In each row put
$$
 h'_j=\max\big(\{h_j\}\cup\{d_{ji}m_i:i\in J,\ d_{ji}>0\}\big).
$$
For $i\in J$, (45) at this positive or boundary parameter gives
$$
        P_i(h')^{K_i}\ge A_i\prod_j(h'_j)^{d_{ji}}
                 \ge m_i\,m_i^{K_i-1}=m_i^{K_i}.
$$
For all other columns use $P_i(h')\ge P_i(h)$. Now $F(h_*)\ge F(h')$ by the real maximum, with continuity up to the boundary. Consequently
$$
 \begin{aligned}
 S&=F(h_*)-\sum_i r_i b_i\\
  &\ge\sum_{i\notin J} K_i(P_i-b_i)+\sum_{i\in J}(m_i-b_i)+\sum_j V_j,\\
 V_j&=\sum_{i\notin J} d_{ji} b_i+\sum_{i\in J}d_{ji}m_i-h'_j .
 \end{aligned}                                                       \tag{55}
$$
This uses $K_i=1+\sum_j d_{ji}$ in each selected column. In particular the cost of the changed height is incurred just once in each row, regardless of how many columns use it.

We verify the following bounds for $V_j-U_j$. Write $k$ for the number of selected columns occurring in the row.

* At $k=0$ the difference is $B_j-U_j\ge0$.
* If $k\ge1$ and $h'_j=h_j$, it is at least $\sum_{i\in J}d_{ji}(m_i-b_i)$. Each of the $k$ participating columns contributes more than $11/5$ since $m_i/C_i>11/3$, $b_i/C_i\le12/5$ and $C_i\ge3$.
* If $h'_j>h_j$, remove one selected term equal to $h'_j$ in (55). By (54) the remainder after subtracting $U_j$ is at least the sum of the other $k-1$ selected terms plus $\sum_{i\notin J}d_{ji}b_i/6$. In particular for $k\ge2$ it is greater than $11(k-1)>(11/5)k$. For $k=1$ it is nonnegative, and is greater than one if an unselected shifted column occurs, since then that column has $b_i>(12/5)C_i\ge36/5$.

It remains to cover $H_i-(m_i-b_i)$ for selected columns. This is at most $2C_i+b_i-m_i<11/5$ by (52). For each column in rule 1 use one row containing at least two selected columns. A row meets at most $k$ such requests and has strictly more than $(11/5)k$ available.

Any remaining selected column belongs to no row with another selected column. Rule 2 gives $m_i-b_i>2C_i$ there. The same strict inequality holds in rule 3 at $b_i\le5$. In the remaining case $5<b_i<6$ a row with an unselected shifted column exists. Its available difference exceeds one, whereas $2C_i+b_i-m_i<1$. This row has just one selected column and cannot have been used in any other estimate.

If $J$ is nonempty, adding the bounds gives $S>\sum H_i$. If it is empty use (53), $U_j\le B_j$ and the original loss identity, retaining the difference $F(h_*)-F(h)$. Equality of moduli then requires $h=h_*$. As in [the fiber proof](fibers.md#3-summation-and-equality), every shifted entry has phase zero by (48), and $p_i>C_i$. Triangle equality forces $u=T$. Simplicity and Gamma I follow as there.

This argument uses the normalization at all ones in (52). At arbitrary positive weights the [previous result](fibers.md) still applies in its stated range.
