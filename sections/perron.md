# All flag types by the positive real transform

29 December 2026. Proposed theorem developed with AI assistance, pending independent adversarial review.

Let $X$ be any product of complex rational homogeneous spaces $G/P$. Write $D_i$ for the fundamental ample generators on the maximal quotients, pulled back to $X$. Their nonnegative span is the nef cone. Write
$$
 \rho=c_1(X)=\sum_i r_i D_i,\quad
 \xi_j=\sum_i d_{ij}D_i,\quad
 H=\rho-\sum_{j=1}^l\xi_j=\sum_i b_iD_i .
$$
Assume $d_{ij}\ge0$ are integers, every $\xi_j$ is nonzero and $b_i>0$ for every $i$. Take a smooth regular complete intersection $\iota:Y\hookrightarrow X$ of these $l$ line bundles, of positive dimension $n=N-l$ where $N=\dim X$. Take any real $\tau=\sum\tau_iD_i$ and write $\tau_Y=\iota^*\tau$. Weights are $q_i=e^{\tau_i}$. Use all cohomology for the spectrum and even cohomology for the Gamma class.

**Proposed result.** At $\tau_Y$, the Euler operator $A_Y=c_1(Y)\star_{\tau_Y}$ has a positive algebraically simple eigenvalue $T$ strictly larger in real part than every other eigenvalue. It equals the scalar inverse radius and the principal class is $[\widehat\Gamma_Y]$. In particular both [modified Gamma conjectures of GHIKLS](https://arxiv.org/pdf/2405.16979v4#page=22) hold at zero. If every $b_i\ge2$, the original Property $\mathcal O$ and Gamma conjecture I hold as well, with index $\gcd b_i$.

This includes both spin nodes in type D and **every** exceptional parabolic without a degree-ratio restriction. The earlier [single-chart obstruction](chains.md#a-genuine-obstruction-to-the-method-in-one-positive-chart) remains valid. The proof below bypasses the search for a chart. For a product that also contains an arbitrary toric Fano factor see instead [the earlier statement](README.md#the-positive-chart-argument) with its stated degree conditions.

## Formula

Let $E(\sigma)$ denote the Perron eigenvalue of $A_X(\sigma)=\rho\star_\sigma$ at real divisor logarithms. Set
$$
 \sigma(h)=\tau+\sum_{j=1}^l\xi_j\log h_j,\qquad
 c=\sum_{H\cdot\beta=1}g_\beta e^{\tau\cdot\beta}
                       \prod_{j=1}^l(\xi_j\cdot\beta)! .
$$
The $g_\beta$ are the scalar coefficients of the ambient $J$-function at $z=1$, before weighting. Then
$$
      T+c=\max_{h\in(0,\infty)^l}
                 \left(E(\sigma(h))-\sum_j h_j\right)=F(h_*).       \tag{15}
$$
There is a unique maximum with negative definite Hessian. Write $\lambda_i=\partial_{\sigma_i}E$ in the $D_i$ coordinates. The character of the simple point on the divisor $D_i|_Y$ is
$$
             \lambda_i(\sigma(h_*))-\partial_{\tau_i}c .
$$
In particular every shifted cutting operator
$$
       \xi_j|_Y\star_{\tau_Y}+(\partial_{\xi_j} c)\,I                \tag{16}
$$
has strictly positive eigenvalue $h_{*j}$ on this line. The shift is differentiated on the ambient parameter space, including when some restricted divisors become dependent.

## The Perron derivatives

In the Schubert basis each $C_i=D_i\star_\sigma$ has entries polynomial in $e^{\sigma_k}$ with nonnegative coefficients by [quantum Chevalley, Cheong–Li §2](https://arxiv.org/pdf/1412.2475v5#page=5). The matrix $A_X=\sum r_i C_i$ is irreducible for every real $\sigma$. At all ones this is [Cheong–Li, §3](https://arxiv.org/pdf/1412.2475v5#page=10) and the zero pattern is unchanged. For products take a Cartesian product of the directed graphs, changing one factor at a time. Thus $E$ is simple, positive and strictly rightmost. The Gamma class is principal by [Chow, Theorem 1.3](https://arxiv.org/pdf/2501.13221v3#page=2), [the product connection](flags.md#products-and-toric-factors) and continuation on the real slice by [Hu–Ke–Li–Su, Theorem 3.7](https://arxiv.org/pdf/2606.07418v1#page=15). One can also use [Chow's integral at positive parameters](flags.md#the-lie-theoretic-chart).

Every $C_i$ preserves the common positive Perron line by commutation. Its eigenvalue there is $\lambda_i$, since the divisor equation for the connection gives
$$
               \partial_{\sigma_i} A_X=C_i+[C_i,\mu_X].
$$
Projecting onto the simple line kills the commutator. If $v,w$ are positive right and left Perron vectors of $A_X$, then $C_i v=\lambda_i v$, $w C_i=\lambda_i w$. In particular $\lambda_i>0$ since $C_i\ne0$. Differentiation gives
$$
 \partial_{\sigma_k}\lambda_i
  =\frac{w(\partial_{\sigma_k} C_i)v}{wv}\ge0,\qquad
 \sum_k r_k\partial_{\sigma_k}\lambda_i=\lambda_i.            \tag{17}
$$
The last equality follows by differentiating $E=\sum r_k\lambda_k$ and using symmetry of mixed derivatives. The signs in (17) concern logarithmic coordinates. Individual $C_i$ need not be irreducible.

## A contraction and strict concavity

Write $m_j(h)=\partial_{\xi_j}E(\sigma(h))=\sum_i d_{ij}\lambda_i(\sigma(h))>0$ and $K_{jk}=\partial_{\log h_k}m_j$. By (17), $K$ is symmetric with entrywise nonnegative coefficients and
$$
   \sum_k K_{jk}\le\kappa m_j,\qquad
                  \kappa=\max_i\frac{\sum_j d_{ij}}{r_i}<1 .
$$
Thus $x\mapsto \log m(e^x)$ is a contraction in the maximum norm. Its unique fixed point gives $h_*=m(h_*)$, precisely the critical equation for $F$. At every positive $h$,
$$
        \operatorname{diag}(h)\,F''(h)\,\operatorname{diag}(h)
             = K-\operatorname{diag}(m) < 0 .
$$
Indeed $2u_j u_k\le u_j^2+u_k^2$ and the row-sum bound give strict negativity for each nonzero real $u$. This proves the assertions about (15). There is a strict gap outside every neighborhood of the maximum, including toward the boundary, by the uniform loss on a small sphere about $h_*$ and concavity on the segment to that sphere. With no equations take the empty integral and $F=E$.

## Remaining steps

* [The matrix integral](matrix.md) controls **every column** on the image of the ambient cohomology, proves strict rightmost simplicity there and identifies the principal class and scalar radius. Only real integration is needed.
* [The diagonal and the monodromy argument](descent.md) exclude extra copies on the cohomology outside that image. This gives simplicity on the whole space, including for nef equations.
* [The phase test](phase.md) bounds the shifted spectrum in modulus. In the absence of the shift this proves Property $\mathcal O$ and identifies the index. The [line-degree proof](rank-one.md) handles a nonzero shift for one maximal parabolic. The [coupled estimate](coupled.md) handles products of maximal quotients at all ones. The [two bounds on the same loss](multinode.md) handle several omitted nodes when each shifted column contains a cubic or higher degree or at least two quadratics. Other shifts in that setting remain open.

Every partial intersection needed in these arguments can be taken smooth and connected. For general sections this follows from global generation and the Koszul resolution. Each nonempty sum $D$ of the cutting classes has $-D=K_X+(\rho-D)$ with $\rho-D$ ample, so $\mathcal O_X(-D)$ is acyclic by Kodaira vanishing and negativity against an ample power. Thus $H^0(\mathcal O)$ of each partial intersection is one-dimensional. All have ample anticanonical class by adjunction. The smooth regular locus of the section space is connected, and deformation invariance for the ambient degrees transports the conclusions to every smooth regular member.

## Test on both spin nodes

The [numerical check](perron.py) constructs the two quantum Chevalley matrices for the 80 Schubert classes of type $D_5$ with both spin nodes omitted. It compares the saddle prediction in [equation (21)](matrix.md#the-leading-matrix-on-the-section) with a separate computation of the scalar coefficients. The latter solves the rank-row equation degree by degree, using triangular back substitution for classical multiplication. The test weights are chosen so that the ambient weights at the optimizer are $(1,1)$ and $(4,1)$. In particular the degree $(4,0)$ test is the case obstructed in [the single chart](chains.md#a-genuine-obstruction-to-the-method-in-one-positive-chart).

The predicted ambient constant uses the simple projector and [the Gamma normalization](../conifold/lateral.md#local-invariance-and-the-scalar-obstruction) on the original flag. The [transcript](perron.log) shows the ratios to the predicted leading term at $t=20,30,40,50,60$ and a polynomial extrapolation in $1/t$. It uses a finite sum through 259 in each curve degree and floating-point spectral calculations. These comparisons are diagnostics without a rigorous error bound.
