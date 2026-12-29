# Coefficients on the peripheral spectrum

We use [Galkin–Golyshev–Iritani, arXiv:1404.6407v4](https://arxiv.org/pdf/1404.6407v4) (GGI), especially §§2.3, 3.6 and 3.7. The question is the second bullet of [Remark 3.7.2](https://arxiv.org/pdf/1404.6407v4#page=26) and its two-class variant, Remark 3.7.3.

## Result

Let $X$ be a smooth complex Fano manifold of positive dimension $d$ with Fano index $r$. Use even cohomology $V$ over $\mathbb C$, its dual homology, and the operators
$$
 A=c_1(X)\star_0,\qquad R=c_1(X)\cup,\qquad
 D|_{H^{2h}}=h,\qquad \mu=D-d/2 .
$$
Write $J(t)=t^R\sum_{k\ge0}J_k t^k$ as in GGI. Assume Property $\mathcal O$. Let $T$ be the spectral radius of $A$, and define the nonzero vector
$$
 a=\lim_{t\to+\infty} t^{d/2}e^{-Tt}J(t).
$$
This is a nonzero multiple of the principal asymptotic class by GGI Proposition 3.6.2, equation (3.6.4) and Lemma 3.6.10. In particular the definition makes no choice of normalization of that class.

**Coefficient theorem.** Along the positive multiples of $r$,
$$
 (k/T)^{d/2+R}\, k! T^{-k}J_k=r a+O(k^{-1}).
 \tag{1}
$$
Here the power uses the real logarithm. For $\alpha R=\beta R=0$ and $\beta a\ne0$, the denominator $\beta J_k$ is eventually nonzero along these multiples and
$$
 \frac{\alpha J_k}{\beta J_k}=\frac{\alpha a}{\beta a}+O_\theta(\theta^k)
 \tag{2}
$$
for every $\eta<\theta<1$, where $\eta$ is the largest modulus of an eigenvalue of $A/T$ strictly inside the unit circle, or zero if none exists. We use row notation for evaluation by homology classes.

Taking $\beta=[\mathrm{pt}]$ with $\beta a\ne0$ upgrades the liminf in GGI Theorem 3.7.1 to a limit and gives $\lim_{r\mid k,\ k\to\infty}(k!|\beta J_k|)^{1/k}=T$. If also Gamma I holds, then $a/(\beta a)=\widehat\Gamma_X$, which proves [Galkin–Iritani, Conjecture 3.11](https://arxiv.org/pdf/1508.00719v3#page=9) **under these hypotheses**. For instance, the premises for flag varieties of simple groups are provided by [Cheong–Li](https://arxiv.org/pdf/1412.2475v5) and [Chow, Theorem 1.3](https://arxiv.org/pdf/2501.13221v3#page=2).

This argument concerns large degrees. Positivity at every multiple in the first bullet of GGI Remark 3.7.2 fails literally in index one, since the scalar coefficient of degree one vanishes. The [bundle calculation](bundles.md) gives examples, including $X_2$ where both Property $\mathcal O$ and Gamma I hold.

## The coefficient equation

Let $S(z)$ be the calibrated solution of GGI Proposition 2.3.1, and put
$$
 U(t)=t^{-D}S(1/t)^{-1}=\sum_{k\ge-d}U_k t^k .
$$
The inverse exists on the punctured plane by the pairing identity. Then $J_k=U_k1$, with $U_k1=0$ for $k<0$. To check the residue classes, set $K(t)=t^{-D}S(1/t)t^D$. In the proof of GGI Proposition 2.3.1 this is $T(1/t)$ in their notation. It is holomorphic at zero with $K(0)=1$. Its expansion uses only powers divisible by $r$. Indeed each positive-degree quantum term $G_i$ in that recursion vanishes unless $r\mid i$ by the dimension constraint, and $i+\operatorname{ad}R$ is invertible for $i>0$. The same support holds for $K^{-1}$. Since $U=K^{-1}t^{-D}$,
$$
 U_k|_{H^{2h}}=0\quad\text{unless } r\mid k+h .
 \tag{3}
$$

For the sign and the order of the factors, $s(t)=S(1/t)t^\mu t^{-R}$ satisfies $t s'=(\mu-tA)s$ and $t^R U=t^{-d/2}s^{-1}$. Hence
$$
 tU'=tU A-U D-R U .
$$
For $k\ge1$ put $V_k=k!U_k$ and $V_0=U_0$. We have the **exact** recurrence
$$
 (I+\mathcal D/k)V_k=V_{k-1}A,\qquad \mathcal D(Y)=RY+YD .
 \tag{4}
$$

## Separating the peripheral eigenspaces

Let $B=A/T$ and
$$
 W_k=(k/T)^{d/2+R}T^{-k}V_k,\qquad k>0.
$$
In (4), multiplication on the left by a function of $R$ commutes with $\mathcal D$. Expanding $(I+\mathcal D/k)^{-1}$ and $(k/(k-1))^{d/2+R}$ for $k\ge2$ gives
$$
 W_k=W_{k-1}B(I-\mu/k)+O(k^{-2}\|W_{k-1}\|).
 \tag{5}
$$
All estimates are in fixed finite-dimensional norms. The term $R$ cancels at first order.

Write $V^{(h)}$ for degrees of codimension $h$ modulo $r$. Multiplication by $B$ raises the residue by one. Conjugating by the operator acting on $V^{(h)}$ as $e^{2\pi i h/r}$ rotates $B$ by $e^{2\pi i/r}$. Thus Property $\mathcal O$ gives exactly $r$ peripheral eigenvalues, the $r$th roots of unity, all algebraically simple. Write $P_\zeta$ for the respective spectral projections and $P=\sum P_\zeta$. The Poincaré form is symmetric and nondegenerate on $V$, $B$ is self-adjoint and $\mu$ skew-adjoint. Each peripheral eigenline is nondegenerate since it is orthogonal to the other generalized eigenspaces. Consequently $P_\zeta\mu P_\zeta=0$.

Grouping $r$ successive steps of (5) ends at $k=rj$ and gives
$$
 W_{rj}=W_{r(j-1)}\left(B^r-\frac{C}{rj}\right)
       +O(j^{-2}\|W_{r(j-1)}\|),\qquad
 C=\sum_{b=1}^r B^b\mu B^{r-b}.
 \tag{6}
$$
Here $PCP=0$. Indeed distinct roots give the vanishing geometric sum $\sum_{b=1}^r(\zeta/\xi)^b$ and equal roots give the skew-adjoint cancellation above. Also $B^rP=P$.

Put $x_j=W_{rj}P$ and $y_j=W_{rj}(I-P)$. Fix $\eta^r<q<1$. Use a norm on the second summand in which right multiplication by $B^r$ has norm strictly below $q$, possible by scaling the Jordan chains. For all sufficiently large $j$, (6) implies
$$
 \|x_j-x_{j-1}\|\le C_0 j^{-2}\|x_{j-1}\|+C_0 j^{-1}\|y_{j-1}\|,\quad
 \|y_j\|\le q\|y_{j-1}\|+C_0 j^{-1}\|x_{j-1}\| .
 \tag{7}
$$
In particular $W_{rj}=L+O(j^{-1})$ with $LP=L$. To see this, iterate the second inequality. For fixed sufficiently large $j_0$ and $M_j=1+\|y_{j_0}\|+\max_{j_0\le i\le j}\|x_i\|$, it gives $\|y_j\|\le C_1M_{j-1}/j$. The estimate uses $\sum_{i=j_0+1}^j q^{j-i}/i=O(1/j)$, by splitting at $j/2$. Now the first inequality gives $M_j\le(1+C_2/j^2)M_{j-1}$ for large $j$. The product converges. Thus $y_j=O(1/j)$ and $x_j$ has summable increments of order $j^{-2}$, as asserted.

## Identifying the limit

Let $N$ be Poisson with mean $s=Tt$. Using (3), the continuous normalization of $J$ equals
$$
 e^{-s}t^{d/2+R}J_0+
 \sum_{k>0,\ r\mid k}\Pr(N=k)(s/k)^{d/2+R} W_k1 .
$$
On $|k-s|\le s^{2/3}$ the power tends uniformly to the identity. The remaining terms are negligible since the power for $k\ge1$ is polynomially bounded in $s$ for $s\ge1$ (use $d>0$ and nilpotence of $R$), $W_k1$ is bounded, and the Poisson tail is $O(e^{-c s^{1/3}})$ for some $c>0$. The roots-of-unity filter gives $\Pr(r\mid N)\to1/r$. Thus $L1=r a$, proving (1).

## Exponential error for primitive ratios

A useful consequence of (7) is exponential decay whenever the peripheral limit is zero. This applies also to a row satisfying the same inequalities. Suppose $x_j\to0$ and put $X_j=\sup_{l\ge j}\|x_l\|$. Then
$$
 \|y_l\|\le q^{l-j}\|y_j\|+C_3 X_j/l\qquad(l\ge j).
$$
Sum the first inequality of (7) from infinity, bounding all terms from index $j+1$ on. This yields $X_j\le C_4(X_j+\|y_j\|)/j$. For large $j$, $X_j\le2C_4\|y_j\|/j$. Hence $\|y_{j+1}\|\le(q+C_5/j^2)\|y_j\|$. Choosing $q<\theta^r$ proves exponential decay $O(\theta^{rj})$.

Now let $\delta=\alpha-(\alpha a/\beta a)\beta$. Because $\delta R=0$, the row $\delta W_k$ obeys (5) with error bounded by $O(k^{-2}\|\delta W_{k-1}\|)$, as follows directly from (4) applied on the left by $\delta$. To use the decay argument we need $\delta L=0$ as a row. By (3) it vanishes outside $V^{(0)}$, and $P$ preserves each residue space since it is the spectral projection of $B^r$ at one. The spaces $PV^{(h)}$ are all isomorphic under $B$, so each has dimension one. In $PV^{(0)}$ the vector $P1$ is nonzero, since $LP1=L1=r a\ne0$. As $\delta L1=0$ and $LP=L$, the row vanishes everywhere. Dividing the decaying normalized numerator by the normalized denominator, which tends to $r\beta a\ne0$, proves (2).

## A signed version used for the bundles

For index one, if the unique eigenvalue of largest modulus is a simple real $\lambda\ne0$, replace $B$ by $A/\lambda$ and $T^{-k}$ by $\lambda^{-k}$, keeping $T=|\lambda|$ in the positive real power. Equations (4)–(7) and their convergence and decay conclusions still hold. For a row $\alpha R=0$ there is the following dichotomy.
* Either $(k/T)^{d/2}\lambda^{-k} k!\alpha J_k$ tends to a nonzero constant with error $O(1/k)$,
* or $\limsup |k!\alpha J_k|^{1/k}$ is bounded by the largest modulus of the remaining eigenvalues.

Here $P1\ne0$ follows algebraically. If $v$ spans the eigenline, then $v\star_0(\lambda-A)w=0$ for every $w$ by associativity. If $1$ belonged to $\operatorname{im}(\lambda-A)$ this would give $v=0$. Hence the limit of the row is determined by evaluation at $1$, even without identifying the vector by a positive real ray.
