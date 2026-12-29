# The principal class of an ample complete intersection in a product

29 December 2026. Proposed proof with AI assistance. Independent review remains outstanding. The principal class calculation concerns all positive real small parameters. We also propose a proof of Property $\mathcal O$ for every variety below at the origin of logarithmic coordinates.

**Extension to nef equations.** For [nonnegative multidegrees](nef.md), the simple rightmost value and principal Gamma class still hold on the ambient real lift, including cases where the middle-degree proof below fails. We use a [relative two-point formula](vertical.md). The [spectrum with multiplicities](faces.md) then uses all coordinate faces and can be computed [by Hodge difference](hodge.md). The [examples](examples.md) show why a correction just at the scalar shift is insufficient. The separate [modulus argument for nonnegative degrees](peripheral.md) proposes Property $\mathcal O$ and Gamma I at all ones in this full range. The shorter argument below uses the positive multidegrees.

Let $Y$ be a smooth complete intersection of dimension $n\ge 3$ in
$$
        X=\prod_{i=1}^s\mathbb P^{K_i-1},\qquad s\ge2.
$$
Suppose its $l\ge1$ equations have multidegrees $(d_{ji})_{i=1}^s$ satisfying
$$
         d_{ji}>0,\qquad r_i=K_i-\sum_j d_{ji}>0 .
$$
Let $H_i$ be the hyperplane classes, $L_j(x)=\sum_i d_{ji}x_i$, and $q_i=e^{\tau_i}>0$ with real logarithms. Write $\tau=\sum_i\tau_i H_i$ and
$$
 C_i=\prod_j d_{ji}!,\quad D_i=\prod_j d_{ji}^{d_{ji}},\quad
 I=\{i:r_i=1\},\quad c(q)=\sum_{i\in I}q_i C_i.
$$
The same notation $H_i$ denotes the restrictions. By weak Lefschetz these generate $H^2(Y,\mathbb Z)$ freely, and the Fano index is $r=\gcd_i r_i$. One can apply successive weak Lefschetz to the general tuple and pass to any smooth complete intersection by deformation in the open smooth locus of the parameter space. Adjunction gives $c_1(Y)=\sum_i r_iH_i$.

**Claim.** There is a unique vector $p\in\mathbb R_{>0}^s$ solving
$$
           p_i^{K_i}=q_i\prod_j L_j(p)^{d_{ji}} .                       \tag{1}
$$
On the **whole** small quantum cohomology of $Y$, multiplication by $c_1(Y)$ at $q$ has simple strictly rightmost eigenvalue
$$
                    T=\sum_i r_i p_i-c(q)>0.                            \tag{2}
$$
This is the inverse radius of the regularized scalar period at those weights. The principal class is $[\widehat\Gamma_Y]$. In particular this proves Property $\mathcal O_A$ at the origin in logarithmic coordinates, and for [GHIKLS Questions 6.12–6.13](https://arxiv.org/pdf/2405.16979v4#page=30) the region on the natural real lift is all of $H^2(Y,\mathbb R)$, with exceptional object $\mathcal O_Y$. Indeed Kodaira vanishing gives exceptionality. On a lift translated by $2\pi i\sum k_i H_i$, the $J$-function formula gives instead the line bundle $\mathcal O_Y(k_1,\ldots,k_s)$ via the modified Chern character.

The [spectrum formula](spectrum.md) gives the characteristic polynomial with all multiplicities from a quotient ring of dimension $\prod_i K_i$. The [finite checks](checks.md) include a Chevalley comparison, a separate elimination and a [counterexample on the real parameter space](modulus.md#a-failure-on-the-real-parameter-space).

**At the origin** $q_i=1$, [the modulus proof](origin.md) gives Property $\mathcal O$ and Gamma Conjecture I in the original sense for all the multidegrees above. There are also [sufficient conditions at positive parameters](origin.md#a-sharper-phase-estimate), a separate argument for [proportional multidegrees](modulus.md#proportional-multidegrees) and [an application to Sayed Barez's construction](barez.md) in every index. The [nef partition proof](../toric-sections/partition.md) also applies here to give the growth on a sector of opening greater than $\pi$. The real-axis argument below uses the hypergeometric series directly.

For bidegree $(1,1)$ in $\mathbb P^a\times\mathbb P^b$ with $a\ge b\ge2$, [Hu, Ke, Li and Song, Theorems 1.1–1.2 and Corollary 5.6](https://arxiv.org/pdf/2610.31150v1) already establish Gamma II, the principal class at every real parameter and Property $\mathcal O$ at all ones. See also their §4 on the spectrum and the mirror critical values. Here the restriction of the divisor equations to the extra cohomology and the full characteristic-polynomial comparison work for general positive multidegrees. No assertion of Gamma II for arbitrary complete intersections is made here.

For products of Picard-rank-one homogeneous spaces see the [extension to flag factors](../sections/coupled.md), with a new estimate for the angles from their ambient spectra.

## Relations on the full space

Let $S$ be the fundamental solution with $J=S^{-1}1$ and $z\partial_{\tau_i}S=-(H_i\star)S$. Use [Iritani, Corollary 2.5, Definition 4.5 and Corollary 4.8](https://arxiv.org/pdf/1101.4512v3). In this ordinary, convex, positive case the series is
$$
 e^{c(q)/z}J_Y(\tau,z)
 =e^{\tau/z}\sum_{k\in\mathbb Z_{\ge0}^s}q^k
          \frac{\prod_j\prod_{a=1}^{L_j(k)}(L_j(H)+az)}
               {\prod_i\prod_{a=1}^{k_i}(H_i+az)^{K_i}} .               \tag{3}
$$
Here the term of degree $k$ starts at $z^{-\sum_i r_i k_i}$ after removing $e^{\tau/z}$. Thus the leading scalar is one and the only mirror shift is $c(q)$ times the unit. Products inside the series are ordinary cup products. One may first work near large radius. The identities of small quantum operators below are polynomial by the dimension constraint and ampleness of the residual class, and the series converges at every fixed positive parameter by the estimates below.

Put $\partial_i=z\partial_{\tau_i}$. The left side of (3) is annihilated for each $i$ by
$$
          \partial_i^{K_i}-
              q_i\prod_j\prod_{a=1}^{d_{ji}}(L_j(\partial)+az).
$$
Compare consecutive terms differing by one in $k_i$. For $k_i=0$ this uses $H_i^{K_i}=0$. Factor out $e^{c(q)/z}S^{-1}$ on the left. A differentiation on a remaining vector $v$ becomes
$$
            v\longmapsto z\partial_{\tau_i}v+M_i v,\qquad
      M_i=H_i\star_\tau+\mathbf 1_{i\in I}q_i C_i\,\mathrm{id}.
$$
Apply this to the vector $1$ and take the constant term in $z$. The result is an equality on the unit. By associativity and the unit axiom it holds as an equality of multiplication operators on the entire algebra, also on odd classes:
$$
                 M_i^{K_i}=q_i\prod_j L_j(M)^{d_{ji}}.                  \tag{4}
$$
In particular every joint eigenvalue $x$ satisfies the equations (1) with $x$ in place of $p$. This statement is one way. No assumption is made here that every solution is an eigenvalue.

## A polynomial argument for the extra cohomology

Let $V$ be the ambient image in $H^*(Y,\mathbb C)$ and $P=V^\perp$ for Poincaré duality. Weak Lefschetz and hard Lefschetz for the restricted ample class give all cohomology outside the middle degree in $V$. In the middle degree $V$ is nondegenerate. For example, its Lefschetz components lie in $V$ because all lower degrees are ambient. On each primitive summand the classes have diagonal Hodge type and the signed Hermitian form is definite by the Hodge–Riemann relations. Thus $H^*=V\oplus P$, with $P$ concentrated in the middle. The ambient product is closed at ambient parameters by the cited Corollary 2.5. Self-adjointness of each even multiplication makes $P$ invariant.

The degree constraint on $P$, and the divisor axiom, imply
$$
                  M_i|_P=q_i B_i
$$
for **constant** commuting matrices $B_i$, with $B_i=0$ if $r_i>1$. In fact a nonclassical term must have anticanonical degree one to preserve the middle, so its degree vector is a coordinate vector, and the marked divisor $H_i$ selects only the $i$th one. The classical term on $P$ is zero by degree and invariance.

Fix $k$ and choose $i\ne k$. Substitute this expression in (4) for the $i$th relation. Divide by $q_i$ and set all parameters except $q_k$ equal to zero in the polynomial identity. Since $K_i\ge2$, this gives
$$
                0=\left(\prod_j d_{jk}^{d_{ji}}\right)
                          q_k^{K_i-r_i} B_k^{K_i-r_i}.
$$
All coefficients here are nonzero and $K_i-r_i>0$. Thus every $B_k$ is nilpotent. The commuting nilpotents have nilpotent sum. The only possible eigenvalue of $c_1(Y)\star_\tau$ on $P$ is $-c(q)$. This works in even middle degree and when all $r_i=1$. It needs at least two factors and the stated positivity. In particular a zero entry in the multidegree matrix cannot simply be allowed in this argument.

## The positive solution is simple if present

On logarithms the right side of
$$
              \log p_i=\frac{\log q_i+\sum_j d_{ji}\log L_j(p)}{K_i}
$$
has nonnegative derivatives with row sums $(K_i-r_i)/K_i<1$. It is a contraction in the maximum norm, proving existence and uniqueness. At $p$ this proves invertibility of the Jacobian of the original equations as well, by removing the invertible diagonal changes. Also $p_i^{r_i}>q_i D_i$ since all $L_j(p)>d_{ji}p_i$. For $i\in I$, this gives $p_i>q_i C_i$ and proves positivity of (2).

For any complex solution with $m=\max_i |x_i|/p_i>1$, an index attaining $m$ would give $m^{K_i}\le m^{K_i-r_i}$ by (1). Therefore $|x_i|\le p_i$. The value $\sum r_i x_i-c(q)$ has real part at most $T$, with equality only for $x=p$.

On $V$ the unit is cyclic for the $M_i$. Indeed applying products of them to $1$ gives the classical divisor monomials in highest degree with only lower corrections. Those monomials span $V$ and triangular elimination proves cyclicity. At a simultaneous generalized eigenvalue $p$, (4) and the invertible Jacobian force every nilpotent part to vanish. Explicitly the ideal of the commuting differences $M_i-p_i$ on that summand is nilpotent and equals its square by the linear terms in (4), so is zero. A cyclic module on which all operators are scalar has dimension at most one. The calculation on $P$ now shows that $T$ has multiplicity at most one on the full space.

## Occurrence and the principal class

Consider $J(t)=J_Y(\tau+c_1(Y)\log t,1)$ for $t>0$ and write $P_0(t)$ for its degree-zero component. By (3) its summands after removing $e^{-c(q)t}$ are positive scalars
$$
              a_k(t)=q^k t^{\sum_i r_i k_i}
                        \frac{\prod_j L_j(k)!}{\prod_i(k_i!)^{K_i}}.
$$
The exponent of the scalar shift is linear in $t$ since each of its summands has $r_i=1$. Write $I(u,v)=u\log(u/v)-u+v$ with the continuous convention at zero. By Stirling bounds and (1),
$$
 \log a_k(t)= t\sum_i r_i p_i
       -\sum_i K_i I(k_i,tp_i)+\sum_j I(L_j(k),t L_j(p))
       +O(\log(2+|k|)).
$$
The log-sum inequality bounds the positive entropy sum by $\sum_i(K_i-r_i)I(k_i,tp_i)$. Thus off any fixed neighborhood of $p$ in $k/t$ there is a strict exponential gap. For clarity, in $|k|\le Rt$ this follows by continuity and compactness. For $|k|> Rt$ with $R$ sufficiently large the gap in the exponent is at least a positive multiple of $|k|$, by the contribution of the largest coordinate. A single term with each $k_i$ nearest to $tp_i$ attains the leading exponent up to $O(\log t)$. Hence
$$
               \lim_{t\to+\infty}\frac{\log P_0(t)}t=T.               \tag{5}
$$
The same concentration statement holds against factors of at most polynomial growth in $t$ and $|k|$ for $t\ge1$.

To see that $T$ occurs, put $A=c_1(Y)\star_\tau$ and $\mu|_{H^j}=(j-n)/2$. The inverse calibration $M(t)=(S(\tau,1/t)t^\mu t^{-c_1(Y)\cup})^{-1}$ satisfies $M'=M(A-\mu/t)$ and $J(t)=t^{-n/2}M(t)1$ by homogeneity, as in [GHIKLS, proof of Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). If all real parts were $\le T-\eta$ for $\eta>0$, then $\|\exp(vA)\|\le C\exp((T-\eta/2)v)$ for $v\ge0$. Variation of constants from $1$ and Grönwall's inequality with kernel $C\|\mu\|/t$ would give at most a polynomial times $e^{(T-\eta/2)t}$ for $M(t)$. This contradicts (5). Thus $T$ occurs, is simple and is strictly rightmost.

To find the projective limit, divide each cohomology summand in (3) by its scalar term. For $k/t$ close to $p$, the result is, uniformly in that neighborhood,
$$
 \widehat\Gamma_Y\prod_i q_i^{H_i}
       \frac{\prod_j L_j(k/t)^{L_j(H)}}{\prod_i(k_i/t)^{K_iH_i}}
        (1+O(t^{-1})).
$$
Indeed $\prod_{a=1}^b(1+x/a)=b^x(1+O(b^{-1}))/\Gamma(1+x)$ coefficientwise for nilpotent $x$, by the Gamma ratio and Taylor expansion near zero. The Euler and normal sequences give the displayed Gamma class. The powers of $t$ cancel by adjunction. For arbitrary $k$ the products and their inverses have at most polynomial growth in $1+\log(2+|k|)$ by expanding their nilpotent logarithms in harmonic sums. The exponential prefactor in cohomology costs at most a power of $1+\log t$ beyond its scalar part. The concentration estimate therefore applies. At $p$ the factor after $\widehat\Gamma_Y$ is one by (1) with real logarithms. Letting the neighborhood shrink proves
$$
                       \lim_{t\to+\infty} J(t)/P_0(t)=\widehat\Gamma_Y.
$$
By [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) this identifies the principal class.

Finally there is a nef partition by assigning $d_{ji}$ coordinate divisors of factor $i$ to group $j$ and the remaining $r_i$ to the residual group. Thus the [constant term formula](../toric-sections/partition.md#the-constant-term) applies to $P_0(t)$ and shows that its Taylor coefficients are nonnegative even after the shift. If $P_0(t)=\sum a_b t^b/b!$ with $a_b\ge0$, (5) gives $\limsup a_b^{1/b}=T$. Indeed a smaller limsup would bound $P_0$ by an exponential of smaller rate, and for the opposite inequality use $a_b\le b!(T/b)^b P_0(b/T)$ and Stirling. This proves the inverse-radius assertion.
