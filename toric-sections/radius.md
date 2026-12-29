# The real saddle and the period

Use the [notation and hypotheses of the main note](README.md). The argument in this part uses the toric mirror series and nonnegativity with a smooth anticanonical divisor. It is independent of the Hankel representation.

## Strictly subunit row sums

Represent each $\xi_j$ and $H$ by invariant integral divisors summing to $\sum_i D_i$, and let $P_j$ and $P_0$ be their section polytopes. For a divisor with coefficients $v_i$ the inequalities are $v_i+\langle b_i,x\rangle\ge0$. The Minkowski sum of these polytopes is the anticanonical polytope. Indeed the minimum support functions of globally generated toric divisors are linear on the fan with prescribed values on the rays, and add under tensor products.

The origin is an interior point of the sum, and $P_0$ is full-dimensional by ampleness. We can write $0=x_0+\cdots+x_l$ with $x_j\in P_j$ and $x_0$ interior to $P_0$. To see this, take any such sum $w$ with the first summand interior and mix it with a representation of $-\epsilon w$ for a small $\epsilon>0$. Translating the divisor coefficients by the pairings with $x_j$ gives nonnegative representatives $a_{ij}$ for the $\xi_j$, with $1-\sum_j a_{ij}>0$ for every $i$. This uses real convexity. It imposes no lattice-point decomposition assertion. Every column has a positive entry since a trivial summand is incompatible with a regular section of the specified positive codimension with nonempty zero locus.

## The real maximum over $h$

Let $A=\max_i A_i<1$. With no columns take $A=0$ and omit all $h$ equations. For each $y$ put $u_j=e^{v_j}$ and solve
$$
 v_j=\log\sum_i a_{ij}x_i(y)e^{a_i\cdot v}. \tag{3}
$$
The right side has nonnegative derivatives in $v$ with row sums at most $A$. Thus it is a contraction in the maximum norm, with unique fixed point. Put
$$
 X_i(y)=x_i(y)e^{a_i\cdot v(y)},\qquad
 u_j(y)=\sum_i a_{ij} X_i(y).
$$
The equations give stationarity of $F$ in $h$ at $u$. Each $h^{a_i}$ is concave there and everywhere on the positive orthant. Its second variation divided by $h^{a_i}$ is
$$
 \left(\sum_j a_{ij}w_j\right)^2-\sum_j a_{ij}w_j^2
 \ \le\ -(1-A)\sum_j a_{ij}w_j^2,\qquad w_j=\delta h_j/h_j .
$$
The column condition gives negative definiteness for their positive sum, proving unique maximality. In particular
$$
 G(y)=\sum_i(1-A_i)X_i(y),\qquad
 \nabla G(y)=\sum_i b_i X_i(y).
$$

At a fixed $y$, the function of $y'$ given by $F(y',u(y))$ is a lower support to $G(y')$ with the same value and derivative at $y$. Its Hessian is positive definite since the rays span. Consequently $G$ has positive definite Hessian. Evaluating at $h=\mathbf 1$ gives
$$
 G(y)\ge\sum_i x_i(y)-l\ge c_1 e^{c_2 |y|}-l
$$
for some $c_1,c_2>0$, since the complete fan has $0$ in the interior of the convex hull of its rays. This gives a unique minimum $G_*=G(y_*)$. In addition $\log G$ is convex. Starting (3) from zero gives convex iterates in $y$ by nonnegativity of the $a_{ij}$ and convexity and coordinate monotonicity of log-sum-exp. Hence $v_j$ is convex, and the expression for $G$ gives the assertion.

## Analytic estimates for later use

The fixed point extends holomorphically to a tube $|\operatorname{Im}y|<\eta_0$ of uniform width. In detail, write $y=y_0+\Delta$ with $y_0$ real, and solve for $w=v(y)-v(y_0)$ in the normalized equation
$$
 w_j=\log\sum_i p_{ij}\exp(b_i\cdot\Delta+a_i\cdot w),
 \qquad p_{ij}=a_{ij}X_i(y_0)/u_j(y_0).
$$
Each column of $p$ is a probability vector. By compactness of the product of the closed simplexes the principal logarithms are defined and the derivative in $w$ has norm at most $(1+A)/2$ on a fixed small polydisk. Shrink the $\Delta$-disk to map the closed $w$-disk to itself. The contraction then gives the holomorphic solution with $|w|\le C|\Delta|$, and the local solutions agree by real uniqueness. Together with Cauchy's estimates this gives on the real locus
$$
 |v(y)|\le C(1+|y|),\qquad
 |\partial^k G(y)|\le C_k G(y)\quad(k\ge1).
$$
The second estimate also holds on a smaller uniform complex neighborhood of $y$, with $G(y)$ on the right. In particular $g=\nabla\log G$ and its Jacobian are bounded on real space. We shall use
$$
 c_3(G-G_*)\ \le\ G|g|^2\ \le\ c_4(G-G_*). \tag{4}
$$
This follows near $y_*$ by nondegeneracy, on compact annuli by uniqueness, and at infinity by boundedness of $g$ and
$g(y)\cdot y\ge\log G(y)-\log G(0)\ge c_2 |y|-O(1)$.

## The scalar mirror series

Write $P(t)$ for the degree-zero component of $J_Y(\tau+c_1(Y)\log t,1)$. By [Iritani, Definition 4.5 and Corollary 4.8](https://arxiv.org/pdf/1101.4512v3#page=16),
$$
 e^{ct}P(t)=\sum_{\substack{k\ge0\\Bk=0}}
   t^{d(k)}\alpha^k \frac{\prod_j d_j(k)!}{\prod_i k_i!}. \tag{5}
$$
To see the specialization, an integral curve degree on $X$ is encoded by $k_i=D_i\cdot\beta$ with $Bk=0$. Negative entries give a zero in the scalar part from a divisor factor. Every nonnegative relation is in the effective range of the toric series. For instance sections of the coordinate line bundles of degrees $k_i$ on $\mathbb P^1$ can be chosen with disjoint zeros. They give a map via the Cox quotient since points with at most one coordinate zero are stable. The section degrees are $d_j(k)$, and $d(k)=H\cdot\beta$. The mirror map adds only $c$ times the unit at $\tau_X$, since all nonzero effective degrees have $H\cdot\beta>0$ and only degree one with no negative entries can contribute to the $z^{-1}$ correction. This term scales by $t$ in (5). See also the [derivation before the integral formula](hankel.md).

## Concentration of the factorial sum

In this paragraph take $X_i=X_i(y_*)$, $u_j=u_j(y_*)$. The critical equations give $BX=0$, $u_j=\sum_i a_{ij}X_i$ and $G_*=\sum_i X_i-\sum_j u_j$. For $b>0$ use
$$
 I(a,b)=a\log(a/b)-a+b,\qquad I(0,b)=b.
$$
By Stirling with upper and lower constants valid even at zero, a summand of (5) is within fixed positive factors of
$$
 \frac{\prod_j(1+d_j(k))^{1/2}}{\prod_i(1+k_i)^{1/2}}
 \exp\left(tG_*-\sum_i I(k_i,tX_i)
                       +\sum_j I(d_j(k),tu_j)\right). \tag{6}
$$
Indeed $\prod X_i^{k_i}=\alpha^k\prod u_j^{d_j(k)}$ by $Bk=0$. The log-sum inequality for the nonnegative coefficients $a_{ij}$ gives
$$
 \sum_j I(d_j(k),tu_j)\le\sum_i A_i I(k_i,tX_i)
                         \le A\sum_i I(k_i,tX_i).
$$
Thus there is a strict entropy gap off the saddle.

More explicitly, in a small fixed relative box about $tX$ the square-root factor is comparable to $t^{(l-m)/2}$ and $\sum I(k_i,tX_i)$ is comparable to $|k-tX|^2/t$. The integral kernel lattice of $B$ has full rank $m-N$ in its real kernel. A Gaussian sum on that lattice is $O(t^{(m-N)/2})$ uniformly in the translate, by comparison on bounded fundamental cells. There are also at least a constant times $t^{(m-N)/2}$ lattice points in a ball of radius $\sqrt t$ about $tX$ for large $t$, all positive. On the remainder of $|k|\le Rt$ the gap is at least a positive constant times $t$ by compactness after division by $t$. Taking $R$ large, beyond that range $\sum_i I(k_i,tX_i)\ge c_5 |k|$ since a largest coordinate is at least $|k|/\sqrt m$. Polynomial factors and lattice counts in the two tails are absorbed by the exponential. Formula (6) therefore gives
$$
 P(t)\asymp t^{-n/2}\exp((G_*-c)t)\qquad(t\to+\infty).
$$

Finally $\iota^*H=-K_Y$ is globally generated. A general member is smooth by Bertini, so [Mandel, Theorem 1.2](https://arxiv.org/pdf/1903.12014v1#page=2) gives nonnegative regularized coefficients in each curve class. See also [Johnston, Corollary 5.3](https://arxiv.org/abs/2501.01408v3). Thus $P(t)\ge1$ and $G_*-c>0$ since $n>0$. For $P(t)=\sum_{k\ge0}p_k t^k/k!$ with $p_k\ge0$, the limsup of $t^{-1}\log P(t)$ equals $\limsup p_k^{1/k}$. For the upper bound majorize by an exponential at any strictly larger rate. For the lower bound retain a single term at $t=k/a$ on a subsequence with $p_k^{1/k}\ge a>0$, and use Stirling. This proves (1) with the actual inverse radius after the shift.
