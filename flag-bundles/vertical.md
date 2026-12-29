# The equivariant Gamma vector on the positive flag mirror

Use the [principal bundle notation](README.md), $b=\dim Y$, $f=\dim F$. Fix a real vertical divisor logarithm $v$, including its canonical equivariant lift. Write $T$ for the simple positive Perron root on $F$ at $\exp v$. All powers and logarithms near the positive ray use its real lift.

Let $S_0(v,z)$ be the small fundamental solution on $X$ with horizontal curve degrees set to zero and the classical **horizontal** divisor exponential omitted. Keep the vertical exponential. Use homogeneous $G$-equivariant lifts of a basis on $F$ to identify $H(X)$ with $H(Y)\otimes H(F)$. Write $\mu$ for the grading by half cohomological degree minus half complex dimension, so $\mu_X=\mu_Y+\mu_F$ in this splitting. Set $t=1/z$ and
$$
 R(t)=(2\pi)^{-f/2} S_0(v,1/t)t^{\mu_X}t^{-c_R}\widehat\Gamma(T_{X/Y}).
$$
Our claim is that on a sector $|\arg t|<\delta$, uniformly on closed subsectors,
$$
 e^{Tt} t^{-\mu_Y}R(t)=1\otimes\psi+O(|t|^{-1}),\qquad
 (c_1(F)\star)\psi=T\psi,\qquad \psi\ne0.                  \tag{2}
$$
In particular there is no unknown higher characteristic class on $Y$ multiplying the leading vector.

## Scaling the parameters

The spaces of vertical maps are the associated bundles of the spaces of maps to $F$. For vertical nonzero degree, the constant map to the base adds exactly its tangent space in deformations and no obstruction, by genus zero. Evaluation, the fiber metric, descendants and integration therefore give the $G$-equivariant operators specialized by the classifying map, also for the calibration. This statement can first be made coefficientwise, with analytic continuation by the small divisor equations. The vertical calibration is base-linear. Restrict coefficients from $G$ to a maximal torus. With rational coefficients this detects the equivariant polynomials. Use torus variables $\lambda$ in complex degree one.

In the equivariant lift basis, conjugating by $t^{-\mu_Y}$ on the left and $t^{\mu_Y}$ on the right replaces $\lambda$ by $\lambda/t$ in the matrix of $S_0$. Applied to the remaining factor, $t^{-\mu_Y} t^{\mu_X}$ leaves the basis weight $t^{\mu_F}$ and does not scale its coefficients. Thus **before specialization to $Y$**, the resulting vector is precisely
$$
 (2\pi)^{-f/2}
 \left[S(z,h,\exp v)\ z^{-\mu}z^{c_1^T(F)}
                  \widehat\Gamma_T(TF)\right]_{h=z\lambda},\qquad z=1/t.       \tag{3}
$$
Here the grading in brackets includes equivariant weights. Indeed a homogeneous coefficient of weight $j$ on the right is evaluated at $h=z\lambda$ after multiplication by $z^{-j}$, so these factors cancel. The divisor exponential inside $S$ uses the canonical linearizations, as on the simply connected cover for fundamental weights. A finite central isogeny has no effect over $\mathbb Q$. Formula (3) is the grading convention in [Chow, Definitions 6.7–6.8](https://arxiv.org/pdf/2501.13221v3#page=24).

## The saddle

Apply [Chow, Corollary 6.25](https://arxiv.org/pdf/2501.13221v3#page=31) to all dual classes in the equivariant basis. The duals exist polynomially by graded triangularity. On the positive chart the integrals, including the common normalization, have the form
$$
 (2\pi z)^{-f/2}\int_{\mathbb R^f}
     e^{-W(y)/z}\exp\langle\lambda,\log\gamma(y)\rangle
       a(y,-z,z\lambda)\,d^fy .                                      \tag{4}
$$
The positive variables are $e^{y_i}$. By Lemmas 4.22–4.23 the potential is a sum of positive exponentials including the individual $e^{y_i}$, and $\log\gamma$ is affine linear. By Theorem 5.2 and formula (6.1) the inverse mirror images are forms over the polynomial Brieskorn lattice, so $a$ is a finite Laurent sum in $e^y$ with coefficients polynomial in $z,h$ at fixed fiber parameter. For pairing with the unit it is the constant volume density up to orientation, since the unit corresponds to the volume form.

Corollary 5.10, Lemma 5.11 and the argument of Lemma 6.22 give the unique nondegenerate minimum $y_*$ of value $T$. Its weight is **exactly the identity**. Indeed the rational Weyl action preserves the positive chart as a positive locus, preserves each fiber and its potential, and acts equivariantly on the weight, by Lemmas 4.42–4.46. It fixes the unique minimum. The real logarithm of its positive weight is Weyl invariant and hence zero. This argument uses the semisimple group.

For completeness the exponent vectors of $W$ span, and their strictly positive combination given by the derivative at $y_*$ is zero. Thus their convex hull has zero in its interior. It follows that $W(y)\ge c\exp(c'|y|)$ for some $c,c'>0$. This controls all Laurent and logarithmic factors at infinity, locally uniformly for complex $\lambda$ near zero. The integral continues the identity from $z>0$ to a small sector by holomorphy, or one can first continue each Taylor coefficient at $\lambda=0$. The nondegenerate Laplace estimate on that sector gives, after multiplication by $e^{T/z}$, the leading coefficient
$$
 \frac{a(y_*,0,0)}{\sqrt{\det W''(y_*)}},
$$
independent of $\lambda$, with error $O(|z|)$. For instance use the real Morse coordinates at the minimum, integrate the linear term on a symmetric ball and bound the quadratic remainder by a Gaussian moment. Cauchy estimates give the same order in any fixed finite Taylor jet at zero. This suffices for the classifying map since $Y$ is finite dimensional.

The unit pairing detects a nonzero vector. At $\lambda=0$ the leading vector is a $T$-eigenvector by the ordinary flat equation and sectorial differentiation. This proves (2), including for products by tensoring. The proof uses the equivariant integral for the full vector. The ordinary Gamma-I statement for $F$ by itself would give only the constant term in the characteristic classes.
