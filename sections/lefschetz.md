# Two transforms for a regular section

We prove (2) and (3) in [the statement](README.md). This step applies more generally to a smooth Fano ambient manifold $X$ with globally generated cutting line bundles, residual class $H$ ample and $Y$ smooth, connected and of the expected positive dimension. We use even classes, with curve classes on $Y$ grouped by pushforward. No injectivity on curve classes is needed. The scalar positivity used later will hold when the anticanonical systems on $X,Y$ have smooth members.

## The derivative at the divisor slice

Write $w$ for the spectral variable in the $J$-function. On series indexed by degrees on $X$ let $\mathcal H_E$ multiply the term of degree $\beta$ by
$$
 \prod_{j=1}^l\prod_{p=1}^{d_j(\beta)}(\xi_j+p w)
$$
using the classical cup product. Work first formally in the Novikov variables, specializing them to one at the end.

Use the family $wJ_X(\mathbf t,w)$ with $\mathbf t$ a primary variable. The hypergeometric modification $\iota^*\mathcal H_E(wJ_X)$ lies on the genus zero cone of $Y$ in the convention with leading term $w$. Indeed [Coates–Corti–Iritani–Tseng, Theorem 4.6](https://arxiv.org/pdf/math/0702234v3#page=11) gives the equivariant Euler-twisted cone before restriction, with the full primary input. In the manifold case the twisting factor is the displayed one with $\xi_j$ replaced by $\xi_j+\lambda$. It has a limit coefficientwise by nefness. The nonnegative powers of $w$ giving the cone input have the same property. [Coates, Theorem 1.1 and Remarks 1.2, 1.6–1.7](https://arxiv.org/pdf/1405.2893v1#page=2) give the restriction after the nonequivariant limit for a convex bundle. Convexity follows from global generation. In these references the coordinate at the dilaton shift can also be written $w=-z$.

Set $\mathbf t=\tau$ a divisor. The degree $\beta$ term of $J_X$ is $e^{\tau/w}e^{\tau\cdot\beta}B_\beta(w)1$ with $B_0=I$, where the $B_\beta$ denote the inverse fundamental solution coefficients below. A component of codimension $k$ in $B_\beta(w)1$ carries $w^{-\rho\cdot\beta-k}$. Thus the polynomial part of the restricted modified $wJ_X$ is exactly $w+\tau_Y+c\,1$. Positivity of $H\cdot\beta$ leaves only the degree-one scalar correction from the positive degrees. By uniqueness of the graph over the polynomial part and the string equation,
$$
 \iota^*\mathcal H_E(J_X(\tau,w))
       =J_Y(\tau_Y+c\,1,w)=e^{c/w}J_Y(\tau_Y,w). \tag{6}
$$

Now differentiate the **full** family at $\mathbf t=\tau$ along a constant homogeneous even class $\phi$ of codimension $m$. The derivative of $wJ_X$ equals $S_X(\tau,w)^{-1}\phi$. The tangent space at $wJ_Y(\tau_Y+c\,1,w)$ is the completed polynomial span of the corresponding primary derivatives on $Y$. For the cone property see [Coates–Givental, §6, Proposition and Remarks](https://arxiv.org/pdf/math/0110142v2#page=8). Explicitly the derivatives are tangent, are invariant as a span under multiplication by $w$ after adjoining their multiples, and start with a basis up to $O(w^{-1})$. Their multiples realize all polynomial parts by downward elimination, and a tangent vector with zero polynomial part vanishes by the graph property. This gives
$$
 \iota^*\mathcal H_E(S_X(\tau,w)^{-1}\phi)
    =e^{c/w}S_Y(\tau_Y,w)^{-1}V_\phi(w), \tag{7}
$$
where $V_\phi$ has no negative powers of $w$. This procedure does not require a mirror map for a finite displacement in the direction $\phi$.

In detail, the divisor equation gives
$$
 S_X(\tau,w)^{-1}=e^{\tau/w}\sum_\beta e^{\tau\cdot\beta}B_\beta(w),\qquad
 (B_\beta(w))_{km}=w^{m-\rho\cdot\beta-k}(B_\beta(1))_{km}, \tag{8}
$$
where $k,m$ index output and input codimension. The corresponding inverse on $Y$ has $\rho\cdot\beta$ replaced by $H\cdot\beta$ for pushed degrees. On solving (7) for $V_\phi$, the classical exponentials cancel since multiplication by them commutes with the modifying factors and commutes with pullback in the evident sense. The remaining expansions, including $e^{-c/w}$, show that a term of pushed degree $\beta$, codimension $k$ and exponent $p$ of $w$ must satisfy
$$
 k+p=m-H\cdot\beta .
$$
As $p\ge0$, only finitely many degrees contribute. Degree zero gives $\iota^*\phi$, and all other terms have strictly smaller codimension.

## Detecting the section

Let $V=\iota^* H^{\rm even}(X)$. This space is nondegenerate for the Poincaré form and preserved by $S_Y(\tau_Y,w)^{\pm1}$, as in [the ambient pairing argument](../toric-sections/README.md#detection-of-the-flat-section). Here is the detail allowing general even cohomology. If $l>0$, the universal incidence over the projective space of sections is a projective bundle over $X$ by generation. Its smooth-fiber open family has this smooth projective compactification. By [Deligne, Théorie de Hodge II, Theorem 4.1.1(ii)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), invariants under monodromy on even cohomology are precisely the image from the compactification. The parameter hyperplane restricts trivially, giving $V$. Monodromy commutes with the Lefschetz strings for the restricted ample class. The invariant primitive subspaces are Hodge substructures since $V$ is an image under pullback and the primitive decomposition respects Hodge structures with shifts. The polarizations restrict nondegenerately, giving nondegeneracy of the pairing on $V$.

The ambient weights and grouped curve degrees are fixed in the family, so deformation invariance gives preservation of $V$ by the fundamental solution. See also [Iritani, Proposition 2.4 and Corollary 2.5](https://arxiv.org/pdf/1101.4512v3#page=7). For $l=0$ all these conclusions are immediate. The normal sequence puts $\widehat\Gamma_Y$ in $V$, hence also $s_Y$. Equation (7) puts each $V_\phi$ there. Choose homogeneous lifts of a graded basis of $V$. The associated vectors in (7) differ from that basis by a strictly triangular polynomial matrix, so the inverse change is polynomial as well. Estimates for the corresponding pairings control the entire norm of $s_Y$ up to powers of $|z|$.

## A coefficient bound with a free input

For fixed $w\ne0$ the series in (8) satisfies
$$
 \|B_\beta(w)\|\le \frac{C_w^{\,1+\rho\cdot\beta}}{(\rho\cdot\beta)!}. \tag{9}
$$
Here and below one may group degrees modulo torsion. To see this, put $D|_{H^{2k}}=k$, $R=\rho\cup$ and $A=\rho\star_\tau$. For $t>0$ use
$$
 U=t^{-D}e^{-t\tau} S_X(\tau,1/t)^{-1}
       =\sum_{j\ge-N}t^j U_j,\qquad
 M=(S_X(\tau,1/t)t^{\mu_X}t^{-R})^{-1}
       =t^{N/2}t^R e^\tau U .
$$
Plain exponentials of classes here are cup multipliers. By (8) the column with input codimension $m$ and degree $\beta$ occurs at $j=\rho\cdot\beta-m$ with its matrix at $w=1$ times the Novikov monomial. Each $U_j$ and $A$ is a finite polynomial in curve monomials by dimension and ampleness. The flat equation $M'=M(A-\mu_X/t)$ gives
$$
 (j+R)U_j+U_jD=U_{j-1}A .
$$
This formal recursion uses identities valid with independent divisor parameters. Use the sum of norms over the curve coefficients, submultiplicative with an operator norm for matrices. The inverse of the left operator has norm $O(1/j)$ for large $j$. Induction bounds $\|U_j\|$ by $C^{1+j}/j!$ for $j\ge0$. Bounded shifts of the factorial and the powers of $w$ in (8) are absorbed by an exponential. This proves (9).

On the Mori cone $\rho\cdot\beta$ is bounded by a constant times $H\cdot\beta$. The number of integral numerical degrees up to each ample degree grows at most polynomially. The factors in $\mathcal H_E$ cost at most an exponential times $\prod_j d_j(\beta)!$. Since $\rho\cdot\beta=H\cdot\beta+\sum_j d_j(\beta)$, this leaves a bound of the same form as (9) with $H$ replacing $\rho$. All uses of (6)–(8) at actual logarithmic divisor parameters are thus normally convergent. In particular there is no assumption on convergence in arbitrary big quantum directions.

## The transforms

Take scalar parts in (6) at $w=1$ and replace $\tau$ by $\tau+H\log t$. Since $c$ scales by $t$, this gives
$$
 e^{ct}P_Y(t;\tau_Y)=\sum_\beta g_\beta e^{\tau\cdot\beta}
                        t^{H\cdot\beta}\prod_j d_j(\beta)!.
$$
Integrating each monomial of the shifted $P_X$ on the right of (2) gives this identity, since $t\int_0^\infty h^d e^{-th}dh=d!/t^d$. Absolute convergence follows from (9).

For (3) put $w=-z$, $z>0$. Unitarity gives
$$
 Z_{X,\phi}=z^N\int_X (S_X(\tau,-z)^{-1}\phi)\,R_X(z),\qquad
 R_X(z)=z^{-D}\big(z^\rho\widehat\Gamma_X\big).
$$
Take $\mathcal H$ from infinity along angle $-\vartheta$ to the unit circle, around in increasing angle to $\vartheta$, then back out, with $\pi/2<\vartheta<\pi$. The lifted logarithm is continuous there. By (8) the shift in the degree $\beta$ term introduces $h_j^{d_j(\beta)-\xi_j/z}$ for each $j$. [The reciprocal Gamma calculation, (7)](../toric-sections/hankel.md#the-path-and-the-elementary-identity) gives
$$
 \frac1{2\pi i z}\int_{\mathcal H}e^{h/z}h^{d-\xi/z}\,dh
     =\frac{\xi}{z}\frac{z^{-\xi/z}}{\Gamma(1+\xi/z)}
                      \prod_{p=1}^d(\xi-pz).
$$
The powers involving nilpotent classes use finite Taylor expansions. The integral of absolute values, including all bounded-degree powers of $\log h$, costs at most $C_z^{1+d}d!$, so (9) justifies termwise integration. The factors $\prod_j\xi_j$ effect integration over $Y$, $z^{-l}$ changes $z^N$ to $z^n$, and the other factors outside the finite products turn $R_X$ into $R_Y$ by the normal sequence. The finite products are precisely $\mathcal H_E$ at $w=-z$. Now (7) gives (3), with the factor $e^{-c/z}$ on its left.
