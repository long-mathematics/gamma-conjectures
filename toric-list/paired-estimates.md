# Large imbalances in the opposite-ray calculation

Use the [notation and critical equations](paired.md#3-coupled-factors). Assume $s\ge96$. The subscript $*$ denotes the positive minimum for the actual size $k$, unless we indicate a different size. Put
$$
   d=|\Delta|,\quad t=|z|,\quad R=|u|,\quad p=|P|=R^s,\quad
   M=\max(p,1/p).
$$
The letter $r$ is reserved for the variable $1/y$ in B. All decimal constants in these inequalities stand for exact rationals.

## Large common difference

First suppose $d\ge0.4$. We claim
$$
         M\le 3(d+2)^3,\qquad |L|\le c+2.6+2d
                 \quad\text{or}\quad
          |L|\le c+3+d,\quad\text{or}\quad
          |L|\le c+1.5+3d.                                      \tag{6}
$$
For clarity here are estimates proving the bounds, with $c$ as in the [main argument](paired.md).

* In A, if $t\ge1.5$, then $|\xi|\le1/(t\sqrt{t^2-1})<1$, so $t\le d+1$. For $t<0.5$, $|\xi|\ge1/(t\sqrt{1+t^2})$ gives $1/t\le1.12(d+0.5)$. These estimates bound $M$. On $0.5\le t\le d+1.5$, convexity bounds $t+\sqrt{1+t^{-2}}$ by its endpoint maximum, at most $d+2.75$. This gives $|L|\le2d+5.5$. For $t<0.5$, $|L|\le3+2/t\le4.12+2.24d$, which gives the last alternative in (6).
* In B, both $|r|,|1/r|$ are at most $t+1$. If $t\ge1.5$, then $|\xi|\le(t+1)/t^2\le10/9$, so $t\le d+10/9$. Also $|r|\le t+0.5$ there by $|r|-1/|r|\le t$. This yields $|L|\le3d+1+40/9$. For $t<1.5$, $|r|\le2$ and $|\xi|\le d+t$, giving $|L|\le7+d$. Use $p=|r|t^2$ and $1/p=|\xi|$ to bound $M$.
* In C and E we have $t\le d+2$ and $1/t\le d+2$. For $t\ge1$ use $t^2\le d+t+1$, and for $t\le1$ use $t^{-2}\le d+2$. In E, $p=t^{-2\delta}/d$ and $1/d\le2.5$, which suffices for $M$. In C, $p=t^{-2}$. Write $z^2+z^{-2}+2z$ as $2z^{-2}+z+g(z)$ for $t\ge1$, and $2z^2+3z-g(z)$ for $t\le1$. This gives $|L|\le4+3d$ or $|L|\le5+2d$, respectively, allowing the extra summand in E. For $c=3$ these imply (6).
* In D, $t\le d+1$ and $1/t\le(1+t)/d$ follow from $d=t|1+z|$. They bound $M$ and $|L|=|\Delta+z|\le1+2d$.

Now $d\le R+R^{-1}\le1+M^{1/s}$ implies $d<3$. Otherwise $(d-1)^{96}\le3(d+2)^3$, impossible at three and increasingly so thereafter. Hence $M<375<e^6$. The identity $|u+u^{-1}|^2+|u-u^{-1}|^2=4+4\sinh^2(\log R)$ gives
$$
 |\lambda|\le 2s+s\sinh^2(6/s)-s d^2/4+|L| .
$$
Here $s\sinh^2(6/s)\le 96\sinh^2(1/16)<0.38$ by the power series. Each of the three upper bounds for $|L|-c$ in (6) is strictly less than $24d^2-0.38$ on $d\ge0.4$. Thus $|\lambda|<2s+c\le2k+c<T_k$.

## A bound using logarithmic derivatives

For any Laurent potential with positive coefficients, write $m_j$ for the monomial values, including coefficients, at a complex critical point. Let $p_j$ be their positive values at the positive critical point. Set $\ell_j=\log(|m_j|/p_j)$. These logarithms come from one linear functional on the exponents, so
$$
       \lambda=\sum_j (1-\ell_j)m_j .
$$
If all the ratios $|m_j|/p_j$ are at most $3.55$, then $|\lambda|\le\sum p_j$. Indeed $|1-a|e^a\le1$ for $a\le\log(3.55)$ with equality only at zero. For the upper endpoint use $\log(3.55)<1.28$ by the exponential series. Equality therefore requires the positive moduli and a common monomial phase. The lattice of relations gives its order dividing the index. Here that index is one and the rays span the lattice, so equality occurs only at the positive point.

We apply this argument to $d\le0.4$. In particular $R,R^{-1}<1.23$. Let $\nu$ solve $z^2+z-z^{-2}=0$ on the positive axis and let $\eta$ solve $z^6+z^4=1$ there. Direct substitution and monotonicity give
$$
                  0.819<\nu<\eta<1.
$$

### Case A

At the positive point $\eta<z_*<1$. In fact $\xi=1/(z\sqrt{1+z^2})$ on the positive branch, and $\xi-z$ is decreasing through zero at $\eta$, whereas the common difference for $u=z^{2/k}$ is increasing through zero at one. Consequently $1<y_*<1.64$, $\xi_*\ge1/\sqrt2$ and $0.8<u_*<1$ (use $\Delta_*>-0.3$).

For the complex solution $t\ge0.5$ by the lower bound on $|\xi|$ from case A in (6). For $t\le1.25$ we have $|\xi|\le t+0.4\le1.65$ and for $t\ge1.25$ we have $|\xi|\le1/(t\sqrt{t^2-1})\le16/15$. Thus $t\le2.05$. Moreover $|y|\le\sqrt5$. For $t\ge1.13$,
$$
              |1/y|\le(1-t^{-2})^{-1/2}<2.15 .
$$
For smaller $t$, use $|1/y|=|\xi|t^2\le(t+0.4)t^2<2.15$. This gives all the required ratios, including $2.15\cdot1.64<3.55$.

### Case B

On the positive branch $z=r-1/r$ with $r>1$, and $P=rz^2$ increases in $z$. Here $P=1$ at $\nu$ and $\xi-z=0$ at $\eta$. Hence $\nu<z_*<\eta$, $\eta<\xi_*<1$, $1<r_*<1.62$ and $1<u_*<1.1$. The latter follows also from $P_*<1/\eta$ and $k\ge96$.

We have $t^2(t-0.4)\le1/|r|\le t+1$, whence $t<1.6$ by the increasing difference beyond that point. Thus $|r|,|1/r|<(1.6+\sqrt{1.6^2+4})/2<2.1$ and $|\xi|\le t+0.4<2$. Again every ratio is within the stated bound.

### Cases C and E

In both cases
$$
            0.75<t<1.54
$$
by $t^{-2}\le t^2+t+0.4$ and $t^2\le t+t^{-2}+0.4$. For C we have $\nu<z_*<1$ by $P_*=z_*^{-2}$ and the sign of $g$. Thus $1<u_*<1.1$ and all ratios are admissible, in particular $(1.54/0.819)^2<3.55$.

In E, $u_*>1$ since $\Delta_*=\xi_*>0$. For $\delta=1$ we have $z_*>\nu$, for $\delta=-1$ we have $z_*<\nu$. In either case $y_*^{-1}<2$. Hence $u_*<1.1$ by $\xi_*=u_*^{-k}/y_*$ and $k\ge96$. It follows that $|\Delta_*|<0.2$ and $0.78<z_*<1.1$ by monotonicity of $g$.

First handle $\delta=-1$ and $t>1.4$. Here $L=2z^{-2}+z$ and $p=t^2/d>1$. The inequality
$$
        R+1/R-2 \le (R-1/R)\log R/2
$$
follows from $\tanh a\le a$ on the positive axis. Thus
$$
 s(R+1/R-2)\le(d/2)\log(2.38/d)<0.36
$$
since $d\le0.4$. Adding $2/1.4^2+1.54$ gives a bound below three for $|\lambda|-2s$, as needed.

For the remaining E cases all the ratios except possibly that for $\xi$ are within $3.55$. For $z^2$ use $z_*>0.819$ in the positive-sign case and $t\le1.4$ in the negative-sign case. In addition $p=t^{-2\delta}/d>1$, so $R>1$.

If $\ell_\xi>1$ adjust the functional in the logarithmic derivative bound. Increase each common logarithm $\ell_i$ by $h=(\ell_\xi-1)/k$, decrease the inverse logarithms by $h$ and set $\ell_\xi$ to one. This is an allowed change of functional since $\xi=1/(Py)$ and the other extra terms have no common variable. We have $h<0.1$ because $\xi_*^{-1}=u_*^k y_*$ with $u_*<1.1$, $y_*<2$ and $d\le0.4$. All original common logarithms have absolute value below $0.32$, so the coefficients $1\pm(\ell_i+h)$ are positive. Relative to the original bound on the common terms their total triangle estimate changes by exactly
$$
                 -h s(R-R^{-1})\le0.
$$
The $\xi$ term has disappeared, giving a strict bound. When $\ell_\xi\le1$ use the original functional.

### Case D

Only strict rightmost dominance is needed here. Write $z=a+ib$ and $u=R e^{i\theta}$. Since $d=t|1+z|\le0.4$, we have $t<1.31$. If $R<1$ then $t>1$, $a<-0.6$ and $p=t^{-2}$. Thus $s(R+R^{-1}-2)\le d\log t<0.11$ and $\Re L=\Re(\Delta+z)<-0.2$. This suffices.

For $R\ge1$ put $R_0>1$ for the unique solution
$$
       R_0-R_0^{-1}=R_0^{-s}+R_0^{-s/2},\qquad z_0=R_0^{-s/2}.
$$
We have $R\le R_0$ by the triangle inequality. The positive value for size $s$ is $T_s=f(R_0)+z_0$, where $f(x)=(s+1)x+(s-1)/x$ is strictly increasing on $[1,\infty)$. The actual real part is $f(R)\cos\theta+a$. For $a\le z_0$ it is at most $T_s$, and equality forces $R=R_0$, $\cos\theta=1$, $a=z_0$, hence $z=z_0$.

If $a>z_0$, the real and imaginary parts of the difference equation give
$$
        (a-z_0)(1+a+z_0)\le b^2,\qquad
        b(1+2a)=(R+1/R)\sin\theta .
$$
Thus $a-z_0\le(R+1/R)^2\sin^2\theta$, strictly less than $f(R)(1-\cos\theta)$ since $R+1/R<2.1$ and $s\ge96$. This proves the required bound also here. Finally $T_s\le2s+3<2k$ if $s<k$, by evaluating the size-$s$ positive potential at all ones. For $s=k$ the equality case is exactly the positive point.

For completeness we can determine the **entire peripheral spectrum** in D when $s=k\ge96$. The [transition comparison](paired.md#5-a-sharp-modulus-transition) gives $T_s<2s+1$ independently of this estimate. For $R\ge1$ use
$$
       |\lambda|\le (s+1)R+(s-1)/R+R^{-s/2}.
$$
The right side is strictly convex in $\log R$. At $R=R_0$ it is $T_s$, at one it is $2s+1$. Equality at one requires $u,u^{-1},z$ to have a common phase. The only possible choice is $u=z=-1$.

For $R<1$ we have $t>1$. Use $L=(1+z)^2-1$, $\sinh(\log t)\le t(t-1)\le d$ and convexity of $\sinh$ on the positive axis to get
$$
   |\lambda|\le 2s+s\sinh^2(2\log t/s)-sd^2/4+1+d^2/t^2
       \le 2s+1+(4/s-s/4+1)d^2<2s+1 .
$$
Here $d>0$ since $t>1$. The large-difference estimate earlier is already strict below $2s$.
