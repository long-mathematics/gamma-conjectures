# A modulus bound from the fibers of the elementary contractions

29 December 2026. Proposed proof, pending independent review. We use the [real transform](perron.md) and the [shifted comparison](multinode.md) on products of arbitrary partial flags. The divisor eigenvalues on a single flag may depend on all the weights.

## Result

Let $X$ be a product of rational homogeneous spaces and let $Y$ be a connected smooth positive-dimensional regular complete intersection of globally generated lines, with the residual anticanonical class ample on $X$. Use the Schubert divisors $D_i$, anticanonical coefficients $K_i$, equation degrees $d_{ji}$ and residual coefficients $r_i=K_i-\sum_jd_{ji}$. A shifted column is one with $r_i=1$. The fiber $F_i$ of forgetting that one node while keeping all other nodes is a Picard-rank-one flag variety.

**Claim.** At all ones $Y$ satisfies Property $\mathcal O$ and Gamma Conjecture I if every shifted column passes the following test. For the spectral comparison one may use arbitrary positive ambient weights and the corresponding real logarithms.

| Nonzero degrees in the column | Allowed fiber |
| --- | --- |
| Some degree at least three, or at least two degrees at least two | Any |
| One two, all others one | Any except projective space |
| All ones | Any except projective space, a quadric and $\operatorname{Gr}(2,5)$ or its dual |

Isomorphisms here preserve the ample generator. No restriction is imposed at other columns. With at least one shifted column the positive rightmost value $T$ is simple and is the only eigenvalue on its spectral circle. Without shifted columns use the [phase result](phase.md).

For instance take flags of a two-plane in a four-plane in $\mathbb C^6$. Both forgetting maps have fiber $\operatorname{Gr}(2,4)$, a quadric. Cutting by bidegrees $(2,1),(1,2)$ leaves residual coefficients $(1,1)$. The second row applies at all positive weights. For flags of a three-plane in a six-plane in $\mathbb C^9$ both fibers are $\operatorname{Gr}(3,6)$. Five equations of bidegree $(1,1)$ give an example of the last row. In both examples general equations give smooth connected sections by Bertini and ampleness.

## 1. Subtracting a fiber term

Fix $i$. Let $M_i(Q)$ denote the ambient matrix of $D_i$ at weights $Q$. Set $K=K_i$, the index of $F_i$ by the relative tangent sequence. The divisor restricts to the generator on $F_i$ and the other divisors restrict to zero. Use the following three numbers on $F_i$ for its generator $D$.
$$
 g=[q\,1]D^{\star K},\qquad
 \sigma=[q D]D^{\star(K+1)},\qquad
 A=\operatorname{spr}(D\star_{q=1})^K .
$$
Here $\operatorname{spr}$ denotes spectral radius. As in [the single factor calculation](rank-one.md), $g>0$. Positivity gives $A\ge\sigma\ge g$.

Setting every weight except $Q_i$ to zero and restricting to a fiber is a quotient of rings onto the small ring of $F_i$. In fact every map then lies over one point of the base. The vertical moduli are locally a family of fiber moduli associated to the homogeneous bundle, and evaluation and pushforward restrict to those of the fiber. The normal directions pulled back from the base are trivial on the curve, with no first cohomology. The Schubert classes lift by using representatives from the Weyl quotient of the Levi for this fiber. Equivalently, surjectivity follows from the ordinary cohomology spectral sequence with even base and fiber cohomology.

Consequently the coefficient of the unit at degree $Q_i$ in the ambient $K$-th power is $g$, the same number that occurs in the [shift](symbols.md#a-scalar-coefficient-of-a-divisor-power). The coefficient of $Q_i D_i$ at the next power is exactly $\sigma$, since in degree two restriction kills the other divisor basis elements. All Schubert structure constants have nonnegative coefficients by [Anderson and Chen, Theorem 1.3 and its product consequence](https://arxiv.org/pdf/1110.5900v2#page=2). Thus
$$
                     M_i^{K+1}-\sigma Q_i M_i                       \tag{44}
$$
has nonnegative coefficients entry by entry. Indeed this is multiplication by the vector remaining after removing just that Schubert term from the power of $D_i$.

Write $P$ for the spectral radius of $M_i(|Q|)$ and let $x$ be a simultaneous divisor eigenvalue in this column at $Q$. Then
$$
 P^K\ge A|Q_i|,\qquad
       |x|\,|x^K-\sigma Q_i|\le P(P^K-\sigma |Q_i|).              \tag{45}
$$
The first inequality uses the quotient, grading and entrywise monotonicity. The second uses (44), entrywise absolute values and the common positive Perron vector at positive moduli. This vector evaluates the spectral radius also on (44) since the matrix is nonnegative. The bound extends to zero moduli by continuity.

## 2. Two sufficient tests on a shifted column

Use $w_i>0$ for the ambient weights on the section. Suppress $i$ and write
$$
       C=g w_i\prod_j d_{ji}!,\qquad
       D_0=w_i\prod_{j:d_{ji}>0}d_{ji}^{d_{ji}},\qquad
       m=A D_0,\qquad R=\sigma D_0 .
$$
Here $m\ge R$. We will allow either of the following inequalities separately in each shifted column.
$$
    R\ge4C \qquad\text{or}\qquad
           R\ge3C,\quad m\ge(40/7) C .                              \tag{46}
$$

Use the notation $p_i,b_i,P_i,h_j,B_j$ of [equation (40)](multinode.md#two-lower-bounds-on-the-same-loss). In particular $p$ is the positive critical solution, $b=|x|$, $P$ is taken at the moduli of the induced weights $Q_i=w_i\prod_j L_j(x)^{d_{ji}}$, $L_j(x)=\sum_k d_{jk}x_k$, and $b\le P\le p$. By the first inequality in (45) at the positive solution,
$$
                p^K\ge A w_i\prod_j L_j(p)^{d_{ji}}\ge m p^{K-1},
                  \qquad p\ge m .
$$

Put $E(v)=|v-1|+1-|v|$, $H=C E(x/C)$. It suffices to recover [inequality (42)](multinode.md#paying-for-the-shift),
$$
            H\le (p-b)/2 + K(P-b)/2 + b B/4,\qquad
 B=\sum_j' E(v_j),\qquad v_j=L_j(x)/(d_{ji}x).                       \tag{47}
$$
The prime uses $d_{ji}$ copies and skips zero degrees. For $b=0$ omit $B$ and use $2C\le p/2$. Otherwise $Q_i\ne0$ by nilpotence at $Q_i=0$. Define
$$
 Z=D_0 x^K/Q_i,\qquad W=\prod_j'v_j,\qquad s=K(P/b-1),\qquad l=1+s/K .
$$
We have $x=ZW$ since $\sum d_{ji}=K-1$. By (45)
$$
 |Z|\ge m/l^K,\qquad |Z-R|\le l(|Z|l^K-R),\qquad
              E(Z/R)\le (|Z|/R)(l^{K+1}-1).                         \tag{48}
$$
The last bound drops a nonpositive term. Also $l^{K+1}-1\le(1+1/K)(e^s-1)$ by comparing derivatives.

Take $\theta=\min(1,P/m)$. The part $(1-\theta)H$ is at most $(p-P)/2$, since $m\ge4C$. It remains to prove
$$
              \theta H/b\le c s+B/4,\qquad c=(1+1/K)/2 .             \tag{49}
$$
Write $y=B/(4c)$. We always have
$$
                \theta H/(bc)\le \frac{4C}{m}\frac{K+s}{K+1}.        \tag{50}
$$
In particular if (49) fails then $s<1$, since $(K+s)/(K+1)\le s$ for $s\ge1$. Therefore in such a failure $s+y<4C/m$.


Recall $E(vw)\le E(v)+|v|E(w)$ and $E(tv)\le E(v)$ for $t\ge1$. Apply the first inequality to $W$ in order of increasing factor modulus. Its partial products have modulus at most $\max(1,|W|)$. Since $H\le C E(WZ/R)$, taking $Z/R$ last gives
$$
 \frac{\theta H}{b}\le \frac{C}{R}(l^{K+1}-1)
                         +C\max(\theta/b,\theta/|Z|)B.                \tag{51}
$$
Here (48) is multiplied by $|W|$. The coefficient of $B$ is at most $(C/m)e^s$ since $\theta/b\le l/m$ and $1/|Z|\le l^K/m$. If $|W|\ge1$, taking $Z/R$ **first** instead also gives (51) with that coefficient replaced by $C/R$, using $|Z|\le b$.

**First test in (46).** For $|W|<1$ the coefficient in (51) is at most $l/4$ because $|Z|>b$. For $|W|\ge1$ the alternative order gives at most $1/4$. Thus
$$
                    \frac{\theta H}{bc}
                 \le \tfrac12(e^s-1)+(1+s/K)y .
$$
In a failure we would have $s+y<1$. For $0<s\le1$,
$$
         \frac{e^s-1}{2s}+\frac{1-s}{K}<1 .
$$
Indeed the left side is convex with endpoint values $1/2+1/K\le1$ and $(e-1)/2<1$, using $K\ge2$. This proves (49), including $s=0$ directly.

**Second test in (46).** Now $s+y<7/10$ would be necessary, but by (51)
$$
          \frac{\theta H}{bc}
             \le \tfrac23(e^s-1)+\tfrac7{10}e^s y\le s+y
                     \quad(0\le s,\ 0\le y,\ s+y\le7/10).
$$
The last inequality is affine in $y$. At $y=0$ use convexity and $e^{7/10}<41/20$. At $y=7/10-s$ the maximum of the left expression is at $s=7/10-1+20/21<2/3$, where the value is below $(7/10)e^{2/3}-2/3<7/10$ by $e^{2/3}<41/21$. Thus (49) and (47) hold in both tests.

## 3. Summation and equality

For clarity put $h_j=|L_j(x)|$ and $B_j=L_j(b)-h_j$. Write $S=\sum_i r_i(p_i-b_i)$. The [loss identity](multinode.md#two-lower-bounds-on-the-same-loss) gives
$$
     S=\big(F(h_*)-F(h)\big)+\sum_i K_i(P_i-b_i)+\sum_j B_j .
$$
The first difference is nonnegative and vanishes only at $h=h_*$. The [projection inequality](../products/peripheral.md#the-loss-to-be-distributed) gives $\sum_i b_i B^{(i)}\le2\sum_j B_j$ for the primed sums $B^{(i)}$ in (47) on shifted columns. Writing the Euler eigenvalue as $u=\sum r_i x_i-\sum C_i$, with $C_i=0$ off the shifted set, we obtain
$$
       T-|u|\ \ge\ S-\sum_{i:r_i=1} H_i\ \ge\ (F(h_*)-F(h))/2 .
$$
If equality of moduli occurs, $h=h_*$ forces $b_i=p_i=P_i$ at every participating column and all contributing entries of each row have a common phase. In particular $W>0$ on each shifted column. By (48) at $s=0$ we have $E(Z/R)=0$, hence $Z$ is positive real. Now $x_i=p_i$ there, with $p_i-C_i>0$. Triangle equality forces $u=T$. The real transform gives simplicity and the principal Gamma line. The actual index must be one by grading when such a shifted column is present.

## 4. Checking the range of fibers

Set $d=D_0 g/C=\prod_{j:d_{ji}>0}\frac{d_{ji}^{d_{ji}}}{d_{ji}!}$. Then $R/C=d\sigma/g$, $m/C=dA/g$.

* When $d\ge4$ the first test holds by $\sigma\ge g$.
* For a quadric of Picard rank one and dimension at least three we have $\sigma/g=2$ by [the long-root computation (33)](factors.md#a-long-simple-root) with $S_0=K$. Thus $d=2$ suffices. For $\operatorname{Gr}(2,5)$ and its dual, (33) gives $\sigma/g=8/3$, again sufficient at $d=2$.
* For every remaining nonprojective fiber we claim $\sigma/g\ge3$ and $A/g\ge40/7$. Thus even $d=1$ suffices.

Here are details of the last assertion. Use the [line coefficient formulas](factors.md) and $A\ge\sigma$. For ordinary $\operatorname{Gr}(k,N)$ with $2\le k\le N/2$, $N\ge11$, the lower bound on $\sigma/g$ is $1+N(N-3)/(2N-4)$, increasing and above $40/7$. For orthogonal $k$-planes with $k\ge2$, $N-2k\ge3$, the bound is $1+(K+1)/2$ and suffices at $K\ge9$. For $D_n$ spinors use $2n-9+12/n$ at $n\ge7$, including maximal odd spinors by the hyperplane isomorphism. For symplectic $k$-planes with $k\ge2$ use $1+(K-1)/2$ at $K\ge11$. For type E the [exact check](fiber_bounds.py) computes $S_0$ and the index from the roots and retains only the cases failing the direct $40/7$ bound. The low-rank isomorphisms and quadric cases are as in [the factor calculation](factors.md#remaining-finite-checks).

In all 57 remaining tests, take the grade-one residue block $M$ of the $K$-th divisor power at one. Its first diagonal entry is $\sigma$ since the first class is the divisor. The unit diagonal in grade zero gives $g$. For $v=M^t\mathbf1$ the [transcript](fiber_bounds.log) gives a step $t$ with $v>0$ and $7Mv-40gv\ge0$ entrywise, showing $A\ge40g/7$. It also checks the strict exponential bounds by rational Taylor sums with a geometric tail. Run in **sections** with the [pinned Python packages](../requirements.txt).

~~~sh
python ../verify.py --only sections/fiber_bounds
~~~

The [shared row calculation](mixed.md) also allows $\operatorname{Gr}(2,5)$ and its dual with all linear slots at all ones. The [projective contraction bound](linear-boundary.md) shows that a uniform extension to all positive weights for arbitrary linear projective fibers is impossible.
