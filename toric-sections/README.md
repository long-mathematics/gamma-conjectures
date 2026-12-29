# Strong modified Gamma I for nef sections of toric manifolds

29 December 2026. Proposed proof, developed with AI assistance. Independent review is outstanding, in particular for the continuation of the Hankel integrals.

Let $X$ be a smooth projective complex toric variety of dimension $N$. Let $Y\subset X$ be the smooth connected zero locus of a regular section of $\bigoplus_{j=1}^l L_j$, of dimension $n=N-l>0$. Put $\xi_j=c_1(L_j)$ and assume
$$
 \xi_j\ \text{nef for all }j,\qquad
 H=c_1(X)-\sum_j\xi_j\ \text{ample on } X.
$$
Thus $X$ and $Y$ are Fano. Write $\iota:Y\hookrightarrow X$. We work on the natural real logarithmic lift $\tau=\iota^*\tau_X$ with $\tau_X\in H^2(X,\mathbb R)$, including $\tau=0$. We use the calibrated flat section
$$
 s_Y(\tau,z)=S_Y(\tau,z)z^{-\mu_Y}z^{c_1(Y)}\widehat\Gamma_Y
$$
where $\mu_Y|_{H^j}=(j-n)/2$.

**Claim.** The inverse radius $T(\tau)$ of the regularized scalar period with weights $\exp(\tau\cdot\beta)$ is positive. For some $\epsilon>0$ and $M<\infty$,
$$
 \left\|e^{T(\tau)/z}s_Y(\tau,z)\right\|=O(|z|^{-M})
 \qquad \big(|\arg z|<\pi/2+\epsilon,\ z\to0\big).
$$
In particular at $\tau=0$ this gives the strong [modified Gamma conjecture I, GHIKLS 5.14](https://arxiv.org/pdf/2405.16979v4#page=22), hence the weak form 5.21. The assertion allows other eigenvalues farther to the right or of larger modulus. Whenever $T(\tau)$ is simple and strictly rightmost, the principal class is $[\widehat\Gamma_Y]$.

For the toric manifold itself the claim recovers [GHIKLS, Theorem 4.1 and Remark 5.15](https://arxiv.org/pdf/2405.16979v4#page=14) at the origin. For complete intersections, [Galkin–Iritani, §7](https://arxiv.org/pdf/1508.00719v3#page=20) prove Gamma I using a nef partition and Condition 7.2. We use a strict **fractional** representation of the line classes and a contour estimate. The hypotheses here require neither an integral partition nor a spectral condition. There is also a [shorter argument for an integral nef partition](partition.md).

## Formula and proof map

Let $b_1,\ldots,b_m\in\mathbb Z^N$ be the rays of the fan and $D_i$ the corresponding divisors. Choose $\alpha_i>0$ with $\sum_i(\log\alpha_i)D_i=\tau_X$. Choose nonnegative real $a_{ij}$ with
$$
 \xi_j=\sum_i a_{ij}D_i,\qquad A_i=\sum_j a_{ij}<1
 \quad\text{for every } i.
$$
For $y\in\mathbb R^N$ and $h\in\mathbb R_{>0}^l$ define
$$
 x_i(y)=\alpha_i e^{b_i\cdot y},\qquad
 F(y,h)=\sum_i x_i(y) h^{a_i}-\sum_j h_j,
 \qquad G(y)=\max_{h>0} F(y,h).
$$
Here $a_i$ is the $i$th row. For $k\in\mathbb Z_{\ge0}^m$ with $Bk=\sum_i k_i b_i=0$ let
$$
 d_j(k)=\sum_i a_{ij}k_i,\qquad
 d(k)=\sum_i k_i-\sum_j d_j(k).
$$
These are integers by the divisor sequence. Define
$$
 c=\sum_{Bk=0,\ d(k)=1,\ k\ge0}
       \alpha^k\frac{\prod_j d_j(k)!}{\prod_i k_i!}.
$$
Then the value in the claim is
$$
 T(\tau)=\min_{y\in\mathbb R^N}G(y)-c. \tag{1}
$$
The minimum and the maximizing $h$ there are unique and nondegenerate.

1. The [real optimization and coefficient calculation](radius.md) proves (1) by Stirling bounds with a strict entropy gap, independently of the integral representation of the Gamma class.
2. The [Hankel formula](hankel.md) gives, with $G_*=\min G$,
$$
 Z_Y(\tau,z):=z^{n/2}(1,s_Y(\tau,z))_Y
   =\frac{e^{c/z}}{(2\pi i z)^l}
      \int_{\mathbb R^N}\int_{\mathcal H^l}
          e^{-F(y,h)/z}\,dh\,dy
 \quad(z>0). \tag{2}
$$
The $h$-measure is ordinary complex differential on each oriented path, without division by $h_j$. The logarithms for $h^{a_i}$ are lifted along the paths.
3. The [contour argument](sector.md) bounds the double integral in (2), multiplied by $e^{G_*/z}$, on a sector wider than a half-plane. It proves the same bound up to powers of $|z|$ after any fixed number of logarithmic derivatives in the $\alpha_i$. The shift in (2) then gives the corresponding bound on $e^{T(\tau)/z}\partial_{\tau_X}^I Z_Y$. The weight $e^{T(\tau)/z}$ here is applied **after** differentiating.
4. The following argument promotes this scalar result to the whole flat section. In particular no assertion about primitive classes can be inferred just from the dominant term of one scalar period.

## Detection of the flat section

Let $V=\iota^*H^*(X,\mathbb C)$. It is generated classically by ambient divisors. Its Poincaré pairing is nondegenerate, including for nef bundles that are not ample. Indeed the vector bundle cutting out $Y$ is globally generated. In the projective space of its sections take the nonempty smooth-fiber open set containing the chosen parameter, with the expected dimension. The universal incidence over the full projective parameter space is a projective bundle over $X$, from the kernel of evaluation. This kernel has positive rank since $Y$ is nonempty. It gives a smooth projective compactification of the family over the open set. By [Deligne, Théorie de Hodge II, Theorem 4.1.1(ii)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), the monodromy invariants on a fiber are the image of the cohomology of that compactification. The projective bundle formula identifies the image with $V$, since the parameter hyperplane restricts trivially.

The Lefschetz decomposition for $\iota^*H$ commutes with this monodromy. Hence every primitive component of an invariant is invariant, and the invariant primitive spaces are Hodge substructures. The Hodge–Riemann relations on them give nondegeneracy, by pairing opposite members of each Lefschetz string. Equivalently all these invariant classes are sums of classes of type $(p,p)$, on which the signed primitive forms are definite. For $l=0$ detection is immediate with $V=H^*(X)$.

The restricted quantum product and the fundamental solution preserve $V$ at ambient parameters, by [Iritani, Proposition 2.4 and Corollary 2.5](https://arxiv.org/pdf/1101.4512v3#page=7) with degrees grouped by pushforward. Alternatively both preserve the monodromy invariants by deformation invariance with ambient weights. The Euler and normal sequences put $\widehat\Gamma_Y$ in $V$, so $s_Y(\tau,z)$ is in $V$.

For a constant ambient divisor $D$ use $-z\partial_D s_Y=(D\star_\tau)s_Y$. Given $v=v(\tau,z)$ the differentiated pairing has vector
$$
 -z\partial_D(v,s_Y)_Y
       =\big((D\star_\tau)v-z\partial_D v,s_Y\big)_Y.
$$
Starting with $1$, take products of these operations corresponding to classical divisor monomials forming a homogeneous basis of $V$. After $j$ operations the vector has the given monomial as its degree $2j$ part and only strictly lower corrections. This follows inductively from positivity of $c_1(Y)$ on nonconstant maps and the fact that the leading monomial is parameter independent. Coefficients are polynomial in $z$. The resulting triangular change of basis also has polynomial inverse. The scalar estimates therefore control all pairings with $V$ and by nondegeneracy the full norm. This proves the claim subject to steps 1–3.

At any such ambient parameter the value $T(\tau)$ is a small quantum eigenvalue. At the origin this follows by exponential decomposition, as in [GHIKLS, Proposition 5.16](https://arxiv.org/pdf/2405.16979v4#page=23). For a proof without an exponential-type input away from the origin, apply the scalar Laplace continuation in [their Proposition 5.1](https://arxiv.org/pdf/2405.16979v4#page=16) with the product and fundamental solution at $\tau$. The regularized period has nonnegative coefficients and inverse radius (1), so the positive boundary point is singular. If this eigenvalue is simple strictly rightmost, [their Proposition/Definition 6.8](https://arxiv.org/pdf/2405.16979v4#page=29) applies directly to the positive ray.

## Checks and potential failure points

A small calibration is the conic in $\mathbb P^2$. With $\alpha_i=1$ take $a_{i1}=2/3$. The minimizing coordinate is $y=0$, the maximizing variable is $h=8$, $G_*=4$ and $c=2$, giving $T=2$. The ordinary partition description has $W=R+2+R^{-1}$ and the same shift. The shifted period has only even powers, as required for $\mathbb P^1$.

The [finite checks](check.py) compare multinomial series with direct Laurent constant terms, including a nontrivial real parameter on the first Hirzebruch surface. They also check the sign and angular margin in (11) at 10,972 coupled configurations by ball arithmetic. [A separate integral check](contour.py) uses the one-variable model $F(h)=h^a/a-h$. At $z=\exp(i(\pi/2+s))$, $s=-1/64,0,1/64$, it compares the deformed Hankel integral divided by $2\pi i z$ with
$$
 \sum_{k\ge0}\frac{(-1/a)^k z^{(a-1)k}}{k!\,\Gamma(-ak)}.
$$
This series follows by expansion at positive $z$, where $a<1$ ensures absolute integrability of the majorant, and continuation. For $a=1/2$ it is also $e^{-1/z}/\sqrt{\pi z}$. The [transcript](check.log) records all four exponents. Run the repository verifier with the option `--only toric-sections` and the pinned python-flint. These checks are independent of the proof of the uniform angular estimate. They do not certify it.

For adversarial review, check the use of full cohomology in the restriction step, the distinction between $\xi_j$ and their fractional representatives, the Jacobian in (7)–(9), the mixed term when two Hankel variables are on different pieces, and the uniformity of the complex fixed point as some of its positive coefficients approach zero. The proof uses strict ampleness of the residual class on the ambient space. Ampleness only after restriction is outside its scope.
