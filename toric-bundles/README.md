# Strong modified Gamma I for toric bundles

29 December 2026. Proposed transfer theorem developed with AI assistance. Independent review is pending.

Consider the associated bundle $\pi:X\to Y$ of a principal algebraic torus bundle with fiber a smooth projective toric manifold $F$ of positive dimension. Assume the total space $X$ is Fano. We use the torus acting by translations on the dense orbit. The twists may have either sign. This includes projectivizations of sums of line bundles, without requiring any one summand to be smallest on the Mori cone.

We address [GHIKLS, Conjecture 5.14](https://arxiv.org/pdf/2405.16979v4#page=22), with the exponent required to be the scalar conifold value. We use its estimate on a neighborhood in the logarithms of the parameters so the transfer can be iterated.

## Conventions and hypotheses

For a smooth Fano variety $Y$ set $\rho=c_1(Y)$ and write
$$
 P_Y(t;\tau)=\operatorname{rk}J_Y(\tau+\rho\log t,1)
 =\sum_\beta g_\beta e^{\tau\cdot\beta}t^{\rho\cdot\beta},\qquad
 s_Y(\tau,z)=S_Y(\tau,z)z^{-\mu_Y}z^\rho\widehat\Gamma_Y .
$$
The real lift is always used for real $\tau$. Denote by $T_Y(\tau)$ the inverse radius after multiplying the degree-$k$ Taylor coefficients by $k!$.

Use an affine real space $A\subset H^2(Y,\mathbb R)$ of base parameters. The required hypotheses are

1. The scalar coefficients grouped by their weights on $A$ and anticanonical degree are nonnegative. For each $\tau\in A$ there is a finite positive rate
$$
       \lim_{t\to\infty} t^{-1}\log P_Y(t;\tau)=T_Y(\tau).
$$
2. Near each point of $A$ the function $T_Y$ has a holomorphic continuation to a neighborhood in the complexification of $A$. There are $\epsilon>0$ and a finite $M$ such that locally uniformly there
$$
           e^{T_Y(\tau)/z}s_Y(\tau,z)=O(|z|^{-M}),
           \qquad |\arg z|<\pi/2+\epsilon,\quad z\to0.       \tag{1}
$$
Use the branch from positive $z$. In the zero-dimensional case $Y$ a point we instead take $T_Y=0$ and $P_Y=s_Y=1$.

The base is Fano by [the fan argument](fan.md). We explain the direction condition on $A$ below. No semisimplicity hypothesis is imposed.

## Formula

Let $b_i\in\mathbb Z^f$, $1\le i\le m$, be the rays of $F$, $f=\dim F$. Write $\mathsf B$ for the matrix of columns $b_i$ and $D$ for the $m$ by $r$ matrix of fiber divisor rows in a Picard basis, $r=m-f$. Thus
$$
 0\longrightarrow\mathbb Z^r\xrightarrow{D}\mathbb Z^m
       \xrightarrow{\mathsf B}\mathbb Z^f\longrightarrow0 .
$$
In the conventions of [Brown, §§1.2–1.3](https://arxiv.org/pdf/0901.1290v1#page=3), use a column $P$ of lifted Picard classes and base twists $\Lambda_i$ such that the relative toric divisor classes are
$$
 U_i=(DP)_i-\Lambda_i .
$$
We use the same notation for classes and their pullbacks. A lifting of the principal bundle to $m$ line bundles exists by splitting the torus sequence. In the quotient projective bundle convention, $\Lambda_i$ are the Chern classes of the summands, $P$ the tautological class, and every row of $D$ is 1.

Take a base parameter $\tau$ and vertical parameter $v\in\mathbb R^r$. Write $a\in\mathbb R^m$ for a linear choice of lift of $v$, $D^\mathsf{T}a=v$. Set
$$
 \lambda=\tau+v^\mathsf{T}P,\qquad
 w_i(y)=a_i+b_i\cdot y,\quad x_i=e^{w_i},\quad
 \theta(y)=\tau+\sum_i w_i(y)\Lambda_i,\qquad y\in\mathbb R^f.
$$
Consider the affine space of $\lambda$ for which $\tau+\sum_i a_i\Lambda_i\in A$. Require the direction space of $A$ to contain every $\sum_i(b_i\cdot y)\Lambda_i$. Then $\theta(y)\in A$ on the whole cycle. A different lift amounts to translation of $y$.

**Proposed theorem.** The two base hypotheses hold for $X$ on the specified affine space, with
$$
 T_X(\lambda)=\min_{y\in\mathbb R^f} G(y),\qquad
 G(y)=\sum_i x_i(y)+T_Y(\theta(y)).                       \tag{2}
$$
The minimum is positive, unique and nondegenerate. In particular at $\lambda=0$ in this space the strong modified Gamma conjecture follows. Whenever the scalar value is simple strictly rightmost we obtain the principal Gamma line by [GHIKLS, Proposition 5.17](https://arxiv.org/pdf/2405.16979v4#page=25) and its identical fixed-parameter argument. The theorem allows leading eigenvalues of larger modulus or real part.

## Algebra and collisions

There is also a [description of the entire small even quantum ring](ring.md) using the base algebra on a Laurent torus and $f$ equations. It uses only the Fano toric bundle hypotheses and allows complex parameters. A [boundary calculation](pairing.md) determines the Poincaré weight of a simple factor.

For towers over products of flags the [saddle calculation](saddle.md) gives the precise limit $e^{T_X/z}s_X\to p_X/C_X$ even at a collision of Euler values. Here $p_X$ is one simple joint divisor idempotent, and $C_X>0$ is the leading scalar constant. Both the scalar and the Poincaré weight transfer by a Hessian determinant. The [examples](examples.md) include an exact double conifold value on a threefold and all 32 weights of the mixed-sign example.

## Proof and scope

* [Fan and cone](fan.md) gives the tangent input and the strict bound on growth at infinity. The only external toric bundle mirror input is Brown's cone theorem.
* [Scalar rate](scalar.md) realizes the degree constraints by independent Poisson variables and uses the optimizer of (2) for the lower bound.
* [Fiber integral](fiber.md) proves the fixed-point expansion with continuous exponents directly by the differential equations. This handles the integral shifts in each base degree.
* [Gamma section](charge.md) proves the vector identity by localization. For tests indexed by any even base class the integrand is $e^{-\sum x_i/z}$ times the corresponding base central charge at $\theta(y)$. Derivatives in $v$ supply the remaining tests.
* [Sector estimate](sector.md) deforms this integral across both imaginary directions. It uses (1) on compact parameter sets only. At infinity the degree bound is strictly sublinear in $\sum x_i$, even for mixed-sign twists.
* [Inputs and examples](inputs.md) explains when the hypotheses hold, including towers over flags and over bases with just one anticanonical scaling direction.

For context compare [Brown's toric fibration mirror theorem](https://arxiv.org/abs/0901.1290), [Fang's equivariant central charge comparison](https://arxiv.org/abs/1611.05153) and [Aleshkin–Fang–Wang on Fourier transform for toric quotients](https://arxiv.org/abs/2501.14222). The [separate projective bundle analysis](../moduli/transfer.md) treats the spectrum, exceptional sheaves and coefficient limits under additional hypotheses.

## Checks and limits

The [numerical comparison](check.py) uses a direct two-dimensional quadrature on the first Hirzebruch surface and a separate fixed-point sum. This tests negative degrees and cancellation even where the sum of absolute terms exceeds the answer by a factor of $10^{20}$. For [the mixed-sign example](inputs.md#mixed-signs) it compares the projective bundle series with a Fourier projection of two quadric periods at four weights. The [transcript](check.log) records truncation and quadrature comparisons. These are diagnostics, without rigorous error bounds. The general analytic claims rest on the proofs.

The hypotheses concern an associated toric bundle with translations as structure group. Arbitrary fibrations with toric fibers, non-split vector bundles, the universal modified conjecture and Gamma II remain separate questions.
