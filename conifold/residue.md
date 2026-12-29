# A two-path test at a simple conifold value

29 December 2026. Proposed argument with AI assistance. Independent review is pending.

Let $X$ be smooth complex Fano of dimension $n>0$, $\tau$ a real divisor parameter with the real lift and $A=c_1(X)\star_\tau$ on even cohomology. Use the Poincaré form $(\, ,\,)$, $\rho=c_1(X)$ acting by cup product and the grading $\mu|_{H^{2j}}=j-n/2$. Write
$$
  J(t)=J_X(\tau+\rho\log t,1),\quad
  G(t)=\operatorname{rk}J(t)=\sum_{k\ge0}a_k t^k/k!,\qquad
  T=\limsup a_k^{1/k}.
$$
Assume $a_k\ge0$ and $0<T<\infty$, as in [the geometric argument](README.md). The [scalar recurrence](weights.md#the-coefficients) makes $T$ an eigenvalue. Assume only that **this eigenvalue is algebraically simple**. Larger eigenvalues, multiple eigenvalues elsewhere and nilpotent blocks elsewhere are allowed. Write $P$ for its spectral projection, $p=P1$ and $g=(p,p)=(p,1)\ne0$. Indeed $P$ is multiplication by $p$, and $A$ is self-adjoint. In particular $P\mu P=0$ by skew-adjointness of $\mu$.

## Claims

Start far to the right and take the Laplace transform
$$
                  \mathcal J(\lambda)=\int_0^\infty
                   e^{-\lambda t} t^{n/2} J(t)\,dt .
$$
Continue from there to $T$ just above and just below the real axis, avoiding the other eigenvalues on the indicated side. Write
$$
            a_\pm=\lim_{s\downarrow0}(\pm i s)\mathcal J(T\pm i s).
$$
The limits refer to the coefficient of the pole. Lower-order logarithms are allowed.

1. Both limits exist. Their ranks agree at a strictly positive $C$, and
$$
                 t^{n/2}e^{-Tt}G(t)=C+O(1/t).
                                                        \tag{1}
$$
2. The [strong modified Gamma conjecture](https://arxiv.org/pdf/2405.16979v4#page=22) at this parameter is equivalent to
$$
                         a_+=a_-=C\widehat\Gamma_X .      \tag{2}
$$
By conjugation it suffices to check one of the two equalities to $C\widehat\Gamma_X$. Equality between the two alone tests existence of a nonzero class with this strong growth bound.
3. On real parameter regions with nonnegative scalar coefficients, positive finite inverse radius and simple $T$, the number
$$
                         \mathcal N=\frac{g}{(2\pi)^n C^2}       \tag{3}
$$
is locally constant. The strong conjecture forces $\mathcal N=1$. Thus even a negative $g$ would be an obstruction. This scalar check is necessary, with no assertion of sufficiency.

The statement extends the kind of exponential estimate in [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) on the **scalar** series. There may be faster exponential terms in the other components. For the underlying Laplace duality and normalization compare [GGI, §§2.5, 3.4 and 3.7](https://arxiv.org/pdf/1404.6407v4). We include the argument at a simple value with arbitrary intervening spectrum.

## Matrix transform and local form

Set
$$
 s(t)=S_X(\tau,1/t)t^\mu t^{-\rho},\quad
 M(t)=s(t)^{-1},\qquad
 L(\lambda)=\int_1^\infty e^{-\lambda t}M(t)\,dt .
$$
The calibrated equations give $M'=M(A-\mu/t)$ and $M(t)1=t^{n/2}J(t)$ by homogeneity, as in [GHIKLS, §6.2](https://arxiv.org/pdf/2405.16979v4#page=29). Hence $\mathcal J-L1$ is entire, since near zero $J(t)$ grows at most as a fixed polynomial in $\log t$. The cutoff avoids any integrability conditions on the remaining columns at zero. For $\Re\lambda$ sufficiently large $L$ converges by exponential type from the differential equation. Integrating $tM'$ by parts yields
$$
            L'(\lambda)(\lambda I-A)
                = L(\lambda)(\mu-I)-e^{-\lambda}M(1).      \tag{4}
$$
This gives continuation away from the finite spectrum.

Put $w=\lambda-T$. The residue of the homogeneous row system at $w=0$ acts by right multiplication by $R=(\mu-I)P$, with $R^2=-R$. The inhomogeneous simple pole can be handled by appending a constant row. More explicitly, put $U=wL$. Then
$$
       U'=U(I+R)/w+U H(w)+K(w)
$$
with $H,K$ holomorphic. On any branch of bounded argument, $U$ stays bounded at zero. Indeed the backward radial evolution of the leading term from radius $b$ to $a\le b$ multiplies on the right by $-R+(a/b)(I+R)$, uniformly bounded. Variation of constants and Gronwall give the bound. Thus $U(I+R)=O(|w|(1+|\log w|))$ by integration, and $U(-R)$ tends to a constant with $O(|w|)$ error. The limit is independent of angle on this branch by the differential equation. In particular
$$
           L(\lambda)=\frac{\mathcal R}{w}+O(1+|\log w|),
                \qquad \mathcal R=\mathcal R P .           \tag{5}
$$
Here $\mathcal R$ depends on the path to this neighborhood. The estimates are uniform for a holomorphic family near a simple root and a fixed choice of continuation path with moving endpoint, so the limit is holomorphic in the parameters. This also follows by uniform convergence of the bounded matrices $U$ on compact parameter sets.

For a row of $L$, vanishing of its pole coefficient implies holomorphic continuation across $w=0$. To check this, solve the inhomogeneous row equation for a holomorphic germ. For the constant term $b_0$ one needs $b_0 R=e^{-T}bP$ with $b$ the corresponding row of $M(1)$. This is solvable since $P R=-P$. The free parameters are exactly the rows annihilating $R$. Higher coefficients are determined by the invertible right operators $kI-R$, $k\ge1$. The recurrences converge by a geometric majorant since the inverse norms are $O(1/k)$ and the remaining coefficients are analytic. For the homogeneous equation these holomorphic solutions have codimension one in the local solution space. At least one solution has a pole term, since a fundamental determinant is a nonvanishing analytic unit times $w^{-1}$ by $\operatorname{tr}R=-1$, whereas a full basis growing at most logarithmically would contradict that order. This proves the assertion by subtracting an inhomogeneous holomorphic solution.

## Scalar asymptotics

Set $F=\operatorname{rk}\mathcal J$. Initially
$$
 F(\lambda)=\lambda^{-1-n/2}\sum_{k\ge0}
       \frac{\Gamma(k+1+n/2)}{k!}a_k\lambda^{-k}.            \tag{6}
$$
The right hand side extends to $|\lambda|>T$ with the specified branch, independently of singularities of other components. By nonnegativity and Pringsheim, $T$ is a genuine singularity, since the Gamma quotient has only polynomial growth and its $k$th root tends to one. The pole coefficient of the rank row of $L$ cannot be zero by (5) and the holomorphic continuation test. Since that row coefficient is supported on $P$ on the right, evaluating it on $1$ gives a nonzero scalar. Both continuations give the same scalar $C$ by (6), and $C>0$ by positivity along $\lambda>T$.

For the asymptotic error, take a vertical line $\Re\lambda=T-b>0$ with $b>0$ small. The part of $|\lambda|\le T$ to the right of this line lies in a chosen local disk about $T$ for (5). Thus the branch from (6) continues to this half-plane cut along $[T-b,T]$ by the local solution. At large imaginary parts (6) is $O(|\lambda|^{-1-n/2})$, integrable since $n>0$. Invert the Laplace transform on a line to the right of $T$ and move to the new line with a keyhole around the slit. The pole gives $C e^{Tt}$ and the two vertical pieces cost $O(e^{(T-b)t})$. The jump after subtracting the pole is bounded at $T$. Indeed along a small circle (4) and (5) give derivative in argument of the remainder of order at most $O(1+|\log w|)$ by themselves, but the possible logarithmic term has a single analytic coefficient. To see bounded jump directly, continue once around $T$. By (5) the pole coefficient stays the same, so the difference solves the homogeneous row equation with zero pole coefficient and is holomorphic by the preceding test. This argument applies on the same local branch to the rank row, and the entire cutoff term has zero jump. The jump integral is therefore $O(e^{Tt}/t)$ and the small circle of the remainder tends to zero. This proves (1).

The [test on a threefold](residue-test.md) transports both branches past a larger rank-zero pole. The [two lateral solutions](lateral.md) prove the remaining claims. In particular a vector test using only the Laplace transform of the $J$-column suffices even when the whole calibrated matrix has larger exponential type.
