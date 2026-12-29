# A contour check on the coefficient theorem

Here is a second derivation of [equation (1)](limit.md). It uses the differential equation on large circles in place of the discrete recurrence. It also explains why convergence on one ray alone would not suffice without spectral control in other directions.

Use the notation of that note. Put
$$
 Y(z)=s(z)^{-1},\qquad Y'=Y(A-\mu/z),\qquad
 F(z)=\sum_{k\ge0}J_kz^k=z^{-d/2-R}Y(z)1 .
$$
Here $z$ is the large anticanonical parameter, $s(z)=S(1/z)z^\mu z^{-R}$ and a branch is chosen locally. The function $F$ is entire and invariant under multiplication of $z$ by an $r$th root of unity. Denote by $P$ the projection **only** at $T$ and put $Q=I-P$. Self-adjointness of $A$ and skew-adjointness of $\mu$ imply $P\mu P=0$ because the eigenvalue is simple.

## Uniform bounds

For $|\arg z|\le\varepsilon$ small, all eigenvalues of $e^{i\arg z}(A-T)Q$ on $QV$ have real parts less than $-2b$ for some $b>0$. Put $X=e^{-Tz}YP$ and $W=e^{-Tz}YQ$. Along $z=u e^{i\phi}$,
$$
 \partial_u X=-W\mu P/u,\qquad
 \partial_u W=e^{i\phi}W(A-T)-(X+W)\mu Q/u .
$$
For fixed $u_0\ge1$ the initial data on the compact arc are bounded. The constant semigroup on the second summand is bounded by $C e^{-b(u-v)}$ for $u\ge v$, uniformly in $\phi$, by Jordan form. Thus
$$
 \|W(u)\|\le C e^{-b(u-u_0)}+
 C\int_{u_0}^u e^{-b(u-v)}(\|X(v)\|+\|W(v)\|)\,\frac{dv}{v}.
$$
Write $M(u)=1+\sup_{u_0\le v\le u}(\|X(v)\|+\|W(v)\|)$ on this ray. Splitting the integral at $u/2$ gives $\|W(u)\|\le C'M(u)/u$. Integrating the first equation then gives
$$
 \|X(u)\|\le C''+C''\int_{u_0}^u M(v)v^{-2}\,dv.
$$
For large $u_1$, take the supremum on $[u_1,u]$ and absorb $C'M(u)/u_1$ on the left. The data on $[u_0,u_1]$ are uniformly bounded. Gronwall's inequality with the integrable weight $v^{-2}$ bounds $M$ uniformly. It follows that $W=O(1/u)$ and $X$ converges with error $O(1/u)$. Moreover its holomorphic derivative is $-W\mu P/z=O(1/u^2)$, so on every arc of radius $u$ in the sector its variation is $O(1/u)$. Thus the limit is the same as on the real axis. Evaluating on $1$ gives
$$
 e^{-Tz}Y(z)1=a+O(1/|z|).
$$

On the closed angular arcs outside $\varepsilon$-neighborhoods of the $r$ peripheral directions, $\max_{\lambda\in\sigma(A)}\mathrm{Re}(e^{i\phi}\lambda)<T-2c$ for some $c>0$. On a bounded interval of arguments choose a continuing branch and proceed radially from radius one. Variation of constants with $e^{e^{i\phi}A(u-v)}$, bounded in norm by $C e^{(T-c)(u-v)}$, and Gronwall with weight $C/v$ give $\|Y\|=O(u^C e^{(T-c)u})$. The powers of $u$ and $\log u$ in $F$ are harmless there.

## Coefficient extraction

Take $k>0$ divisible by $r$ and put $u=k/T$. Cauchy extraction on $|z|=u$, multiplied by $u^{d/2+R} k! T^{-k}$, has exponentially small contribution away from the peripheral arcs. All $r$ central contributions agree by the symmetry of $F$. The one at argument zero is
$$
 \frac{k!}{2\pi k^k}\int_{-\varepsilon}^{\varepsilon}
 e^{k(e^{i\phi}-i\phi)}
 e^{-i\phi(d/2+R)}
 \big(a+O(k^{-1})\big)\,d\phi.
$$
The integral of the scalar kernel, including its prefactor, over $[-\pi,\pi]$ is exactly one by the exponential series. Outside the small arc it is exponentially small. Its modulus on the arc is at most $C\sqrt{k}\exp(-c_1 k\phi^2)$ by Stirling. Hence the uniform $O(1/k)$ error contributes $O(1/k)$, as does the quadratic remainder in the angular power. The linear term also costs only $O(1/k)$ since its cosine part is odd and $|\sin(k(\sin\phi-\phi))|\le k|\phi|^3/6$. This proves the contribution $a+O(1/k)$, hence the factor $r a$ in the coefficient theorem.

This check needs no sign conditions on the period coefficients. The sharper exponential cancellation for ratios is proved separately in [the recurrence argument](limit.md#exponential-error-for-primitive-ratios).
