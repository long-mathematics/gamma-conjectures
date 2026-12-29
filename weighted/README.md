# Gamma I for smooth Fano weighted complete intersections

29 December 2026. Working proof with AI assistance, open for independent audit.

Let $X=X_{d_1,\ldots,d_l}\subset\mathbb P(w_1,\ldots,w_M)$ be a smooth well formed complex Fano weighted complete intersection of dimension $n=M-l-1\ge 2$. Take all cohomology, including the primitive part. Use the ambient polarization $H=c_1(\mathcal O_X(1))$ and the small point with every Novikov variable specialized to one. The notation is
$$
 r=\sum_i w_i-\sum_j d_j,\qquad m=n+1-r,\qquad
 D=\frac{\prod_j d_j^{d_j}}{\prod_i w_i^{w_i}},\qquad C=\frac{\prod_j d_j!}{\prod_i w_i!}.
$$
Set $\alpha=C$ for $r=1$ and $\alpha=0$ otherwise. Write $p=\dim H^n_{\rm prim}(X)$, with real cohomological grading.

**Claim.** The characteristic polynomial of $A=c_1(X)\star$ is
$$
 \det(u-A)=(u+\alpha)^{m+p}\big((u+\alpha)^r-r^rD\big).
$$
In particular $X$ has Property $\mathcal O$ and satisfies Gamma conjecture I with
$$
 T=rD^{1/r}-\alpha,\qquad A_X(0)=[\widehat\Gamma_X].
$$
This $T$ is the A-model conifold value. Both modified conjectures 5.14 and 5.21 of [Galkin–Hu–Iritani–Ke–Li–Su](https://arxiv.org/abs/2405.16979v4) follow. We also give the complete principal-class chambers on the complex $H$-line below. The [small-point Sanda–Shamoto comparison](../stokes/two-values.md) uses the same spectrum.

For ordinary projective complete intersections, Property $\mathcal O$ and Gamma I are prior results of [Ke, Proposition 1.2 and Corollary 1.3](https://arxiv.org/pdf/1809.10869v1#page=2) and the works cited there. For del Pezzo surfaces see [Hu–Ke–Li–Yang](https://arxiv.org/abs/1901.01748v1), whose Proposition 5.12 also gives a weighted hypersurface limit under divisibility and primitive vanishing hypotheses. Here the extra issue is to rule out a second occurrence of the leading eigenvalue on a space invisible to the scalar period. For index one we use the [two-point calculation](lines.md). We do not assume semisimplicity, or that the primitive summand is a quantum module for an ambient subalgebra.

The [finite checks](check.py) compare two polynomial push calculations and the cohomology recurrence for 17 sets of degrees and weights. The [independent surface test](lines.md#independent-surface-check) checks all matrix entries in four Picard lattices. The [transcript](check.log) records the output. These tests do not verify the obstruction theory.

## The full mirror equation

The class $H$ is integral and ample, $c_1(X)=rH$, and $r$ is the Fano index by [Przyjalkowski–Shramov, §2, especially Corollary 2.8](https://arxiv.org/pdf/1905.12574v3#page=3). Only the middle cohomology can contain extra classes by weighted Lefschetz, as recalled [just after Theorem 4.1 here](https://arxiv.org/pdf/1611.09556v4#page=11). The orthogonal complement of the classical powers of $H$ is the primitive space $P$ and $H\cup P=0$.

The anticanonical $J$-function, in [GGI (3.6.7)](https://arxiv.org/pdf/1404.6407v4#page=24) conventions, is
$$
 J(t)= t^{rH}e^{-\alpha t}
 \sum_{k\ge 0}t^{rk}
 \frac{\prod_j\prod_{a=1}^{d_jk}(d_jH+a)}
      {\prod_i\prod_{a=1}^{w_i k}(w_iH+a)} .
$$
Here and below powers with nilpotent exponent use the real logarithm for $t>0$. One source for the formula is [Przyjalkowski, Theorem 1.1 and Remark 2.2.6](https://arxiv.org/pdf/math/0507232v3#page=2) for $\dim X\ge 3$. For the full cohomology, including the case of surfaces, apply [Wang, Theorem 1.1, (1.1)–(1.2)](https://arxiv.org/pdf/1910.14440v2#page=3) with zero bulk input. Here are details of the specialization.

* The group is the weighted scalar torus with positive linearization. The cone is an irreducible complete intersection smooth off the vertex. Indeed the smooth connected projective $X$ lies in the free locus, and the cone there is a principal bundle. A complete intersection of this dimension has no extra component or embedded structure supported at the vertex.
* Nonintegral degrees have zero contribution because the corresponding nonidentity sector of $X$ is empty. At an integer $k\ge0$ the fixed locus at the endpoint is untwisted, all the defining degrees are nonnegative, and the localized class in (1.1) is the fundamental class of $X$. This gives exactly the products displayed above, with $a$ replaced by $az$ before setting $z=1$. The curve degrees on $X$ are summed by their image degree $k$, as in (1.2).
* The only possible term of order $z^{-1}$ beyond the constant map is $\alpha q/z$ times the unit, with $q$ measuring $H$-degree. There are no other nonnegative powers in $z(I-1)$. Hence (1.2) and the string equation give the small formula with the scalar factor $e^{-\alpha q/z}$. Now use the divisor equation with $q=t^r$ at $z=1$. When $\alpha\ne0$, $r=1$.

Let $\mathcal B$ be the multiset difference of the internal fractions $a/d_j$ and $a/w_i$ defined in [lines.md](lines.md). It has $m$ elements with multiplicity. For $L=(t/r)\partial_t$ and $Y=e^{\alpha t}J$, cancellation within the ratio of successive terms gives
$$
 L^{n+1}Y=D\,t^r\prod_{b\in\mathcal B}(L+b)Y.
$$
Indeed the full-integer factors leave $(k+H)^{-(n+1)}$, while the remaining factors are $k-1+H+b$. The constant term satisfies the equation by $H^{n+1}=0$.

## Recovering the spectrum

Use the grading $\mu|_{H^j}=(j-n)/2$ and
$$
 M(t)=\big(S(1/t)t^\mu t^{-c_1(X)\cup}\big)^{-1}.
$$
The calibrated equations give $M'=M(A-\mu/t)$ and $J(t)=t^{-n/2}M(t)1$. Thus after removing the common factor $e^{\alpha t}t^{-n/2}M(t)$ from the differential equation, the operator $L$ on vector polynomials becomes
$$
 v\longmapsto \frac1r\big(t v'+t(A+\alpha)v-(\mu+n/2)v\big).
$$
Take the coefficient of $t^{n+1}$ and multiply by $r^{n+1}$. The resulting equality is
$$
 F(A)1=0,\qquad F(u)=(u+\alpha)^m\big((u+\alpha)^r-r^rD\big).
$$
Since $A$ is multiplication in a unital associative ring, $F(A)=0$ as an endomorphism. In particular the leading-coefficient argument does not require diagonalizability.

Let $W$ be spanned by $A^j1$ for $0\le j\le n$. In ordinary cohomology each has top part $(rH)^j$, with all other terms strictly lower by the dimension axiom. They are independent. Their Poincaré matrix vanishes for $i+j<n$ and has nonzero antidiagonal $r^n\int_X H^n$. Consequently $W$ is nondegenerate, is $A$-invariant and has characteristic polynomial $F$ by cyclicity. Its orthogonal complement $W^\perp$ is also invariant since $A$ is self-adjoint.

Projection onto $P$ identifies $W^\perp$ with $P$. Explicitly, for $\gamma\in P$ take
$$
 \widetilde\gamma=\gamma+\sum_{0\le i<n/2}a_iH^i .
$$
For even $n$ the pairings with $A^j1$ for $j\le n/2$ already vanish. Those for $j>n/2$ determine the $a_i$ uniquely by the same antidiagonal calculation. For odd $n$ simply take $\widetilde\gamma=\gamma$ by parity. This constructs the inverse as the dimensions agree.

Project $A\widetilde\gamma$ onto $P$. No correction term contributes. In even dimension classical multiplication of a correction reaches at most the middle ambient power, and quantum terms have strictly smaller degree. The classical contribution from $\gamma$ itself is zero. A positive-degree contribution from $\gamma$ to the middle has to satisfy $r k=1$ by degree, so requires $r=k=1$. In that case the divisor equation identifies the middle primitive projection with the action of the [two-point correspondence](lines.md), since $c_1(X)\cdot\beta=1$. It is $-C\gamma$. This gives $A|_{W^\perp}=-\alpha\,\mathrm{id}$, proving the formula, also when $P$ has odd degree. In particular $m=0$ forces $p=0$ by $F(A)=0$.

For $r>1$ the outer eigenvalues are the simple $r$th-root rotations of $rD^{1/r}$. For $r=1$ symmetry about $1/2$ gives $C/D=\prod_b b\le 2^{-m}$ and $m=n\ge 2$. Thus $D-C>C$. In both cases $T$ is simple and strictly rightmost, and all peripheral eigenvalues are the required rotations. This proves Property $\mathcal O$.

## Identifying the principal class

Put $x=D^{1/r}t$. Before the scalar mirror shift the degree-zero weights of the summands are
$$
 b_k=t^{rk}\frac{\prod_j(d_jk)!}{\prod_i(w_i k)!}
 \sim c\,k^{-(n+1)/2}\exp\big(rk(1+\log(x/k))\big)
$$
for a positive constant $c$. Relative errors are $O(1/k)$ uniformly in $t$. Dividing the cohomology summand, including $t^{rH}$, by $b_k$ gives for $k\ge1$
$$
 \frac{\prod_i\Gamma(1+w_iH)}{\prod_j\Gamma(1+d_jH)}
 (x/k)^{rH}\big(1+O(k^{-1})\big)
 =\widehat\Gamma_X(x/k)^{rH}\big(1+O(k^{-1})\big).
$$
This uses $\Gamma(N+1+v)/\Gamma(N+1)=N^v(1+O(1/N))$ coefficientwise in nilpotent $v$, by uniform Stirling on a disk and Cauchy's estimates. The first factor is the Gamma class by the Euler and normal sequences on the free locus.

The normalized positive weights concentrate at $k/x=1$. Indeed the function $s(1-\log s)$ has unique maximum one there and tends to zero at $s=0$. The term at $\lfloor x\rfloor$ is bounded below by a constant times $x^{-(n+1)/2}e^{rx}$ for large $x$. On $0<k\le e^2x$ outside any fixed relative neighborhood of $x$ there is an exponential gap even after multiplying by $(1+|\log(x/k)|)^n$. Beyond this range use $e^{-rk}$ in the Stirling bound. The $k=0$ cohomology term grows at most logarithmically to power $n$. These estimates give
$$
 \lim_{t\to+\infty}\frac{J(t)}{\langle[\mathrm{pt}],J(t)\rangle}=\widehat\Gamma_X,
 \qquad
 \lim_{t\to+\infty} t^{-1}\log\langle[\mathrm{pt}],J(t)\rangle=T .
$$
The scalar shift cancels only in the first ratio. The projective limit is the principal class by [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). Its rank is one in this normalization. This proves Gamma I. The A-model conifold value equals $T$ by the nonzero-rank criterion in [GHIKLS, Proposition 5.20(1)](https://arxiv.org/pdf/2405.16979v4#page=25), or by the [period growth argument](../conifold/rank.md). Hence the strong and weak modifications follow by their Remark 5.15(2) and Proposition 5.17. The [discrete limit](../discrete/limit.md) also applies.

## Chambers on the logarithmic cover

Write $\tau=sH$, $s\in\mathbb C$. By the grading symmetry the spectrum scales by $e^{s/r}$. The simple-rightmost set on this line consists of the strips
$$
 |\operatorname{Im}s-2\pi k|<
 \begin{cases}
 \pi & r\ge2,\\
 \pi/2 & r=1
 \end{cases}
 \qquad(k\in\mathbb Z).
$$
Indeed for $r\ge2$ the nearest outer vertex wins until there is a tie, with any zero value strictly behind in the interior. For $r=1$ the other value has multiplicity at least two, and the sign of $\cos(\operatorname{Im}s)$ selects the winner. On strip $k$ the principal class is
$$
 [\widehat\Gamma_X e^{2\pi i kH}]
 =[\widehat\Gamma_X\operatorname{Ch}(\mathcal O_X(k))].
$$
For the central strip use [Hu–Ke–Li–Su, Theorem 1.1](https://arxiv.org/pdf/2606.07418v1#page=4), or the one-ray argument in [the specialization note](../stokes/) applied in both directions to nearby parameters with a fixed gap. Translate by [GHIKLS, Remark 6.9](https://arxiv.org/pdf/2405.16979v4#page=29). This describes the full divisor parameter space for $n\ge3$, since then $\operatorname{Pic}(X)=\mathbb ZH$. For a surface of higher Picard number it describes the indicated line only.
