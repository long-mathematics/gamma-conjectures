# Discrete Gamma I′ on a family of toric bundles

This note addresses [Galkin–Iritani, Conjecture 3.11, equations (8) and (11)](https://arxiv.org/pdf/1508.00719v3#page=9). Write the anticanonical $J$-function as
$$
 J(t)=e^{c_1\log t}\sum_{D\ge0}J_D t^D,\qquad
 G_D=\langle[\mathrm{pt}],J_D\rangle .
$$
For every Fano manifold of index $r$ and every homology class $\alpha$ killed by cap product with $c_1$, the conjecture asks that $\langle\alpha,J_{rj}\rangle/G_{rj}$ converge to $\langle\alpha,\widehat\Gamma_X\rangle$.

## Statement

For $n\ge3$ let $X_n=\mathbb P_{\mathbb P^n}(\mathcal O\oplus\mathcal O(n))$, in the quotient convention. Write $H$ for the pullback of the hyperplane class, $\xi$ for the tautological quotient class and $E=\xi-nH$ for the negative section. Let $\ell$ be a line in this section and $f$ a fiber. Set
$$
 \alpha=2\ell-f,\qquad P_D=\langle\alpha,J_D\rangle.
$$
Then $c_1=H+2\xi$, $\alpha\cdot H=2$, $\alpha\cdot\xi=-1$, $\alpha\cdot E=-(2n+1)$. The nef generators $H,\xi$ are dual to $\ell,f$. In particular $X_n$ is Fano of index one, $c_1\cap\alpha=0$, and the predicted value is zero since the degree-two part of the Gamma class is $-\gamma c_1$.

**Claim.** For all large $D$, $G_D>0$ and $(-1)^{nD}P_D>0$. Moreover
$$
 \liminf_{D\to\infty}\left|\frac{P_D}{G_D}\right|^{1/D}
 \ \ge\ \frac{n^n e^{-1/32}}{n+3}>1.
$$
In particular the universal statement fails. These are the bundles of [Galkin–Hu–Iritani–Ke–Li–Su, Theorem 1.1](https://arxiv.org/pdf/2405.16979v4#page=3) (GHIKLS). For even $n$ they satisfy Property $\mathcal O$ and fail Gamma I. For odd $n$ the simple rightmost eigenvalue gives Gamma I in the sense of that paper, while Property $\mathcal O$ fails.

## A short obstruction in even dimensions of the base

First take even $n\ge4$. [GHIKLS, Theorem 7.10 and Remark 7.11](https://arxiv.org/pdf/2405.16979v4#page=43) identify the principal asymptotic class at $q_1=q_2=1$ up to scale as
$$
 \mathcal A=\widehat\Gamma_{X_n}\operatorname{Ch}(\mathcal O_E(-n/2)).
$$
Its rank is zero and its degree-two component is $2\pi i E$, by the divisor sequence and the modified Chern character convention. In particular $\langle\alpha,\mathcal A\rangle\ne0$. Put $T$ equal to the spectral radius of quantum multiplication by $c_1$. By [GGI, Proposition 3.6.2, (3.6.4) and Lemma 3.6.10](https://arxiv.org/pdf/1404.6407v4#page=24),
$$
 t^{(n+1)/2}e^{-Tt}J(t)\longrightarrow c\,\mathcal A\qquad (t\to+\infty),\quad c\ne0.
$$
Both $[\mathrm{pt}]$ and $\alpha$ remove the entire logarithmic prefactor upon pairing. The $G_D$ are nonnegative and eventually positive, as verified below. If the ratios were eventually bounded, on the positive real axis we would have
$$
 |\langle\alpha,J(t)\rangle|\ \le\ Q(t)+M\langle[\mathrm{pt}],J(t)\rangle
$$
for some polynomial $Q$ and constant $M$. Multiplying by the displayed normalization gives a nonzero limit on the left and zero on the right. This alone disproves Conjecture 3.11. The point component hypothesis in GGI Theorem 3.7.1 is essential here.

## A direct calculation for every $n\ge3$

The following proof uses only the toric $J$-formula and elementary estimates. It gives a lower bound in **every** sufficiently large degree.

### The coefficients

Use [Givental, Theorem 0.1 and the toric example (a)](https://arxiv.org/pdf/alg-geom/9701016v2#page=5) with $\hbar=1$. The divisor classes are $H$ repeated $n+1$ times, $\xi$ and $E$. For the class $a\ell+bf$ put $D=a+2b$ and $c=b-na$. The summand of $J_D$ is
$$
 \frac{1}{\prod_{j=1}^a(H+j)^{n+1}\prod_{j=1}^b(\xi+j)}
 \begin{cases}
  1/\prod_{j=1}^c(E+j),&c\ge0,\\
  \prod_{j=c+1}^0(E+j),&c<0 .
 \end{cases}
$$
Here $a,b$ run over the nonnegative integers. The only degree-one term has $c<0$, hence a factor $E$ and order $\hbar^{-2}$ after removing the divisor exponential. There is no scalar mirror correction.

Put $p=2n+1$ and $h_j=\sum_{i=1}^j 1/i$, including $h_0=0$. For $c\ge0$ the scalar summand is $1/(a!^{n+1}b!c!)$, and the $\alpha$ summand is that scalar times
$$
 -2(n+1)h_a+h_b+p h_c.
$$
The scalar summands multiplied by $D!$ are distinct multinomial coefficients with $n+3$ entries, since $(n+1)a+b+c=D$. Thus $0\le D!G_D\le(n+3)^D$. Positivity holds for even $D$ by taking $a=0$, and for odd $D\ge p$ by taking $a=1$. The total $c\ge0$ contribution to $D!P_D$ is $O_n((1+\log D)(n+3)^D)$.

For $c<0$ the scalar vanishes. Only the factor at $j=0$ contributes a linear term, giving
$$
 -p\,\frac{(-1)^{na-b-1}(na-b-1)!}{a!^{n+1}b!}.
$$
Set $a=D-2b$, so $na-b=nD-pb$. The total $c<0$ contribution to $D!P_D$ is
$$
 p(-1)^{nD} B_D R_D,\quad
 B_D=\frac{(nD-1)!}{(D!)^n},\quad
 R_D=\sum_{0\le b<nD/p}
 (-1)^b\frac{(D)_{\underline{2b}}^{\,n+1}(nD-pb-1)!}{b!(nD-1)!},
$$
where $(D)_{\underline j}=D!/(D-j)!$. Stirling gives $B_D^{1/D}\to n^n$. It remains to control cancellation in $R_D$.

### The main part of the integral

Let $U$ have density $u^{nD-1}e^{-u}/(nD-1)!$ on $u>0$. Then $R_D$ is the expectation of
$$
 F_D(U)=\sum_{0\le b<nD/p}
 \frac{(D)_{\underline{2b}}^{\,n+1}}{b!}(-U^{-p})^b .
$$
We first work on $u\ge2D$ and put $z=u^{-p}$. Extend the sum to $b\le\lfloor D/2\rfloor$. The resulting polynomial is $Z_G=\sum_I(-z)^{|I|}$, summed over independent sets of the following graph $G$. A vertex selects an ordered pair of distinct labels from each of $n+1$ disjoint sets of size $D$. Two vertices conflict when they use a common label. Ordered lists of $b$ pairwise compatible vertices have $(D)_{\underline{2b}}^{n+1}$ choices. Unordering divides by $b!$.

There are at most $D^{p+1}$ vertices and the maximum degree $\Delta$ is at most $4(n+1)D^p$, by choosing a shared label and its position. For every induced subgraph $K$ and vertex $v$,
$$
 1-2z\le \frac{Z_K}{Z_{K-v}}\le1.
$$
Indeed $Z_\varnothing=1$. Induct on the number of vertices using $Z_K=Z_{K-v}-z Z_{K-N[v]}$, with $N[v]$ the closed neighborhood in $K$. Removing the neighbors one at a time gives $Z_{K-v}/Z_{K-N[v]}\ge(1-2z)^\Delta\ge1-2z\Delta\ge3/4$, since $8(n+1)/2^p\le1/4$. This proves the ratios and positivity simultaneously. It follows that
$$
 Z_G\ge(1-2z)^{D^{p+1}}\ge e^{-4zD^{p+1}}\ge e^{-D/32}.
$$
For $b\ge nD/p\ge3D/7$ the absolute summand in the extension is at most $(eD/(2^p b))^b\le16^{-b}$. Its summed tail is $o(e^{-D/32})$. Also $\Pr(U\ge2D)\to1$ since both the mean and variance of $U$ are $nD$. The contribution from $U\ge2D$ is therefore at least $(1-o(1))e^{-D/32}$.

### Control near zero

We bound the integral on $0<U<2D$ term by term in absolute value, **using the original cutoff** $b<nD/p$. Write $x=b/D$, $q=1-2x$, $m=n-px=nq-x$. In particular $Dm$ is an integer at least one. The absolute contribution of this term is
$$
 \frac{(D)_{\underline{2b}}^{\,n+1}D^{Dm}}{b!(nD-1)!}
 \int_0^2 v^{Dm-1}e^{-Dv}\,dv.
$$
Its logarithm is bounded above by $D f(x)+O_n(\log(D+1))$ uniformly in $b$, with
$$
 f(x)=\max_{0<v\le2}(m\log v-v)+m-n\log n-(n+1)q\log q-x\log x .
$$
Indeed use $\log(j!)=j\log j-j+O(\log(j+2))$ with $0\log0=0$. In the integral, if $Dm\ge2$ the maximum of the integrand is at $\min(2,m-1/D)\ge1/D$, so the extra $v^{-1}$ costs at most a factor $D$ there. If $Dm=1$ the integrand is at most one and $D\max(m\log v-v)=-1-\log D$.

* When $m\ge2$, the maximum occurs at $v=2$. Using $-q\log q\le1-q=2x$ gives
$$
 f(x)\le n\log(2/n)+n-2+x(1-\log(2^p x))
 \le n\log(2/n)+n-2+2^{-p}<-1/8 .
$$
The last bound holds already at $n=3$ and decreases thereafter.
* When $m\le2$, the maximum occurs at $v=m$. Since $m\le nq$, we obtain
$$
 f(x)\le -px\log n-(1-x)\log(1-2x)-x\log x .
$$
By convexity $-\log(1-2x)\le(p/n)x\log p$ on $[0,n/p]$. Also $x\ge(n-2)/p\ge1/7$, so
$$
 f(x)\le x\big[-p\log n+(p/n)\log p+\log7\big]<-x\le-1/7.
$$
The bracket is less than $-1$ at $n=3$ and has negative derivative for real $n\ge3$.

There are $O(D)$ terms. Thus the contribution of the low interval is $O_n(D^{C_n}e^{-D/8})$ for some constant $C_n$. Combining the intervals gives $R_D\ge\frac14 e^{-D/32}$ for all sufficiently large $D$. The $c<0$ part dominates the $c\ge0$ part exponentially. This proves both the claimed sign and the lower bound for the ratio.


## Exact exponential rate

The preceding proof also identifies which spectral value contributes. Write $a_+>0$ and $a_-<-n$ for the real roots of $u^{2n+1}(u+n)=1$ and set
$$
 \lambda_\pm=a_\pm^n(2a_\pm+2n+1).
$$
By [GHIKLS, (7)–(11) and Proposition 3.8](https://arxiv.org/pdf/2405.16979v4#page=13), $\lambda_-$ is simple and unique of largest modulus for $n\ge3$, while every other modulus is at most $\lambda_+<2n+3$. Simplicity also follows at once from the derivative at $a_-$ and the strict modulus bounds. Since $n^n e^{-1/32}>2n+3$, the lower bound for $D!|P_D|$ excludes the slow alternative of the [signed coefficient theorem](limit.md#a-signed-version-used-for-the-bundles). Its fast alternative and our sign give
$$
 D!P_D\sim c_- \lambda_-^D D^{-(n+1)/2},\qquad c_->0.
$$

For completeness, the scalar has an elementary local limit. The constant term of
$$
 W^D,\qquad W=x_1+\cdots+x_n+y+\frac{y^n}{x_1\cdots x_n}+\frac1y,
$$
is exactly $D!G_D$ by the multinomial sum. At the positive critical point $x_i=a_+^n$, $y=a_+^{n+1}$, give each exponent vector probability equal to its monomial value divided by $W=\lambda_+$. The resulting step has mean zero and positive definite covariance $\Sigma$, since the support contains the standard basis. The constant term divided by $\lambda_+^D$ is its $D$-step return probability. Its characteristic function has modulus one only at zero on the real torus. Indeed all phases must agree, and the common phase raised to powers $2$ and $2n+1$ equals one by the two return paths. Thus it is one, and the standard basis forces the angle to be zero. Fourier inversion, scaling angles by $D^{-1/2}$ and using $1-\theta^t\Sigma\theta/2+O(|\theta|^3)$ near zero gives
$$
 D!G_D\sim\frac{\lambda_+^D}{(2\pi D)^{(n+1)/2}\sqrt{\det\Sigma}} .
$$
The local integrand after scaling is dominated by a Gaussian and the complement is exponentially small. In particular, for a positive real constant $C_n$,
$$
 \frac{P_D}{G_D}\sim C_n\left(\frac{\lambda_-}{\lambda_+}\right)^D .
$$
The smaller positive critical value controls the scalar. The larger modulus controls this primitive curve.
