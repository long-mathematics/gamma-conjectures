# Property $\mathcal O$ at the origin

**Proposed theorem.** Under the [product hypotheses](README.md), at $q_1=\cdots=q_s=1$ the spectral radius is $T$. Its peripheral spectrum consists of the $r$ simple rotations of $T$ by $r$th roots of unity. In particular these complete intersections satisfy Gamma Conjecture I in the original sense.

For zero entries see [the extended proof](peripheral.md). The proof here treats every complex solution of
$$
 x_i^{K_i}=q_i\prod_j L_j(x)^{d_{ji}},\qquad
 u=\sum_i r_i x_i-c(q).
$$
We use $p$ for the positive solution. Recall that $|x_i|\le p_i$ and $T=\sum_i r_i p_i-c(q)$ occurs simply and is strictly rightmost. The [unshifted case](modulus.md#unshifted-case) deals with $I=\varnothing$. If $I\ne\varnothing$, then $r=1$. We will show $|u|<T$ except at $p$.

First we give a phase estimate valid for every $q_i>0$. It suffices at all ones if at least two columns contribute to $c$. With just one such column, a different argument bounds the loss in the other coordinates. We finish with a one-variable calculation.

## A sharper phase estimate

Write $x_i=p_i s_i e^{i\phi_i}$ and $L_j(x)=L_j(p)b_j e^{i\psi_j}$, choosing arbitrary angles at zeros. For $-\pi\le\alpha\le\pi$, set
$$
 \Delta=\sum_i r_i p_i(1-s_i\cos(\alpha-\phi_i)).
$$
We claim that
$$
 \boxed{\displaystyle
 \Delta\ge\sum_{i\in I}p_i\big(1-\cos^{K_i}(\alpha/K_i)\big)
       \ge (1-\cos\alpha)\sum_{i\in I}\frac{p_i}{K_i}.}                 \tag{10}
$$
Indeed $\Delta=\sum_i p_i F_i$ with
$$
 F_i=r_i+\sum_j d_{ji}b_j
      -s_i\left(r_i\cos(\alpha-\phi_i)
           +\sum_j d_{ji}\cos(\psi_j-\phi_i)\right).
$$
This follows by taking the real part of $e^{-i\psi_j}L_j(x)$ for each $j$. Each $F_i$ is nonnegative by the arithmetic-geometric mean inequality applied to $r_i$ ones and $d_{ji}$ copies of each $b_j$, since their product is $s_i^{K_i}$.

For $i\in I$ put $K=K_i$. When $s_i>0$ the $K$ angles in parentheses with repetitions sum to $\alpha$ modulo $2\pi$ by the $i$th equation. Their cosines sum to at most $K\cos(\alpha/K)$. To see this, take absolute values of principal representatives. Their sum is at least $|\alpha|$, so one can decrease them to have sum $|\alpha|$, only increasing the cosine sum weakly. For two nonnegative angles $a,b$ of sum at most $\pi$,
$$
 \cos a+\cos b=2\cos((a+b)/2)\cos((a-b)/2)\le 2\cos((a+b)/2).
$$
Repeated averaging of the largest with the smallest converges to the common mean, since the sum of squared deviations decreases by half the squared spread at each step. This proves the bound. Now apply the arithmetic-geometric mean inequality to $\cos^K(\alpha/K)$ and the $K-1$ repeated $b_j$. It gives
$$
 F_i\ge 1+\sum_j d_{ji}b_j-Ks_i\cos(\alpha/K)
     \ge 1-\cos^K(\alpha/K).
$$
This also holds when $s_i=0$ since then $F_i\ge1$.

For the second inequality in (10), let $m$ be the sum of $K$ independent uniform signs. Then $\mathbb E m^2=K$ and $\mathbb E\cos(m\alpha/K)=\cos^K(\alpha/K)$. Concavity of sine on $[0,\pi/2]$ gives
$$
 1-\cos(m\alpha/K)\ge(m/K)^2(1-\cos\alpha).
$$
Averaging proves (10).

Thus a sufficient condition at **any** positive parameter with $I\ne\varnothing$ is
$$
                 \sum_{i\in I}p_i/K_i>c(q).                           \tag{11}
$$
For $\alpha\ne 0$ this gives $\operatorname{Re}(e^{-i\alpha}u)=T-\Delta+c(q)(1-\cos\alpha)<T$. At $\alpha=0$ use strict rightmostness for $x\ne p$. Take the angle of $u$ when $u\ne0$.

## Two or more contributing columns

In this section $q_i=1$ for all $i$, so $p_i>1$. Fix distinct $i,k\in I$. Write
$$
 P=p_i,\quad \rho=p_k/P,\quad d_j=d_{ji},\quad
 a=\sum_j(d_j-1),\quad K=K_i=l+a+1,\quad C=C_i,\quad D=D_i.
$$
We prove $P>KC$, which gives (11) on summation. The equations imply
$$
 P=\prod_j(L_j(p)/P)^{d_j}
    \ge \prod_j(d_j+\rho)^{d_j}\ge D(1+\rho)^l,\qquad
 p_k^{K_k}\ge(P+p_k)^{K_k-1}.
$$
Here $(1+\rho/d_j)^{d_j}\ge1+\rho$. In particular $\rho>P^{-1/K_k}\ge P^{-1/(l+1)}$.

If $a=0$, then $p_k\ge P$. Indeed at $z=P$ the decreasing function $\prod_j(L_j(p)/z)^{d_{jk}}$ is at least $P$, since $L_j(p)/P>1$ and $d_{jk}\ge1$. Its fixed point is $p_k$. Hence $P\ge2^l\ge l+1$. Equality with $K=l+1$ requires $l=1$, $p_k=P=2$, no other factors and both degrees one, which gives dimension one.

Suppose $a\ge1$ and $P\le KC$. We have
$$
        D/C\ge2^a,\qquad C\le(a+1)! .
$$
For the first inequality the quotient of consecutive $d^d/d!$ is $(1+1/d)^d\ge2$. For the second, moving one unit from a smaller entry of size at least two to a larger or equal entry increases the factorial product. Hence $2^a<K$, which forces $a\le l$ since $2^{l+1}\ge2l+2$.

Except when $a=l=1$ we have
$$
            (l+a+1)(a+1)!\le 2^{a(l+1)}.
$$
For $a=1$ start at $l=2$. For $a\ge2$ start at $l=a$, where both $2a+1$ and $(a+1)!$ are at most $2^{a(a+1)/2}$, by induction or $j+1\le2^j$. Increasing $l$ preserves the inequality. Thus $P\le 2^{a(l+1)}$ and $\rho>2^{-a}$. This gives the contradiction
$$
             P/C\ge 2^a(1+\rho)^l>2^a+l\ge K.
$$
Finally if $a=l=1$, then $P\le6$. We have $p_k^2\ge P+p_k$ and hence $6\rho^2\ge1+\rho$. Thus $\rho\ge1/2$ and $P\ge(2+\rho)^2>6$, also impossible.

## Just one contributing column

Suppose $I=\{i\}$. Again allow general positive parameters, and use the abbreviations
$$
 P=p_i,\quad y=x_i,\quad b=|y|,\quad d_j=d_{ji},\quad
 K=K_i,\quad M=K-1=\sum_j d_j,\quad C=q_i C_i,\quad D=q_i D_i .
$$
We prove a sufficient condition independent of the number of the other columns:
$$
              P\left[1-(1-2/K)^K\right]>2C.                           \tag{12}
$$
Here $C=c(q)$ and $D\ge C$. If any coordinate vanishes then some $L_j(x)=0$ and all coordinates vanish by positivity of all degrees. In that case (12) gives $|u|=C<T$. If $b=P$ then all $b_j=1$ by the $i$th equation. Equality in the triangle inequality forces $x=w p$ with $|w|=1$ and hence $w=1$ by $r_i=1$. We may assume $0<b<P$.

We need a lower bound for the loss
$$
 R_*=\sum_{k\ne i}r_k(p_k-|x_k|).
$$
Define
$$
 B_j=\sum_{k\ne i}d_{jk}p_k,\quad Z_j=\sum_{k\ne i}d_{jk}x_k,\qquad
 v_j=\frac{L_j(x)}{d_j y},\quad f_j=\frac{d_j P}{L_j(p)} .
$$
In sums and products carrying a prime, take $d_j$ copies of each $j$. The $i$th equation gives
$$
             y=D\prod\nolimits'_j v_j,\qquad
             P=D/\prod\nolimits'_j f_j.
$$
For each $k\ne i$, the arithmetic-geometric mean inequality $K_k s_k\le r_k+\sum_j d_{jk}b_j$ gives $r_k(1-s_k)\ge\sum_j d_{jk}(s_k-b_j)$. Multiply by $p_k$ and sum. Using the triangle inequality on $Z_j$ yields
$$
 \begin{aligned}
 R_* &\ge\sum_j(|Z_j|-B_j b_j)\\
     &= b\sum\nolimits'_j\left(|v_j-1|-(1-f_j)|v_j|\right)\\
     &\ge b\sum\nolimits'_j E(v_j)+Mb\big((b/P)^{1/M}-1\big),\qquad
                    E(z)=|z-1|+1-|z|.
 \end{aligned}                                                         \tag{13}
$$
The last line uses the geometric mean of the repeated $f_j|v_j|$.

To compare (13) with the shifted eigenvalue put $H=|y-C|+C-b$. Then $0\le H\le 2C$, and convexity in the translation from $0$ to $D$ gives
$$
                    H\le C E(y/D).
$$
The triangle inequality gives $E(st)\le E(s)+|s|E(t)$. Order the repeated $v_j$ with the factors of modulus at most one first. Every prefix product has modulus at most $\max(1,b/D)$. Thus
$$
      H\le \max(C,b)\sum\nolimits'_j E(v_j),\qquad
      H-b\sum\nolimits'_j E(v_j)\le 2\max(C-b,0).
$$
For $b<C$ the second inequality follows by bounding the difference by $(1-b/C)H$. Consequently
$$
 \begin{aligned}
  T-|u|&\ge P-C-|y-C|+R_*\\
       &\ge P-b+Mb\big((b/P)^{1/M}-1\big)-2\max(C-b,0).
 \end{aligned}
$$
For $b\ge C$ the final expression decreases strictly to zero as $b$ increases to $P$. For $b<C$ it equals
$$
                P-2C-(M-1)b+Mb(b/P)^{1/M}.
$$
The minimum of this function on $b\ge0$ occurs at $P((M-1)/(M+1))^M$, including zero when $M=1$. Its value is $P[1-(1-2/K)^K]-2C$, positive by (12). This proves sufficiency.

### Checking the threshold at all ones

Set every $q_k=1$. We have $B_j>1$ for all $j$ since $s\ge2$ and $p_k>1$. For every $K\ge2$,
$$
          \frac{2}{1-(1-2/K)^K}\le \frac{2}{1-e^{-2}}<\frac73 .
$$
If $\sum_j(d_j-1)\ge2$ then $P/C>D/C\ge4$. If the sum is one, then $D=4$, $C=2$ and $P=\prod_j(d_j+B_j/P)^{d_j}>4(1+1/P)$. Thus $P/C>1+\sqrt 2>7/3$.

If all $d_j=1$ then $C=1$ and $P>(1+1/P)^l$. For $l\ge3$ this gives $P>7/3$ by substitution. For $l=2$ it gives $P>27/13$, exactly the threshold for $K=3$. For $l=1$ we need $P>2$. As $P=1+B_1/P$, this follows if $B_1>2$, automatic unless $s=2$ and the bidegree is $(1,1)$.

### The last hypersurfaces

We have a $(1,1)$ hypersurface in $\mathbb P^1\times\mathbb P^m$, $m\ge3$. With the second coordinate denoted by $z$ the equations and value are
$$
        z=y(y-1),\qquad z^{m+1}=y^2,\qquad
        u=(y-1)(1+my).
$$
The origin gives $-1$ and $T=P-1+mP^{2/(m+1)}>m$ since $P>1$. For a nonzero solution put $h=(m-1)/(m+1)$. Then $|y-1|=b^{-h}$ gives
$$
 |u|^2=g(b)=b^{-2h}\big[(m+1)+m(m+1)b^2-m b^{-2h}\big].
$$
Here we used $2\operatorname{Re} y=b^2+1-b^{-2h}$. Direct differentiation gives
$$
       g'(b)=2b^{-2h-1}\big[-(m-1)+2m b^2+2mh b^{-2h}\big]>0 .
$$
For $b\ge1$ use the middle term and for $b<1$ use $2mh\ge m-1$. Thus $b<P$ implies $|u|^2<g(P)=T^2$. The equality case $b=P$ was treated above.

This proves the theorem. The real-parameter hypotheses of (11) and (12) are sufficient. The [negative example](modulus.md#a-failure-on-the-real-parameter-space) shows why one cannot simply drop all restrictions away from the origin.
