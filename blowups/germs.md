# Gamma II under Fano blowups with Fano center

Proposed theorem, for independent adversarial review. The earlier [simple-spectrum proof](collection.md) gives more precise small points when the two anticanonical classes are proportional. Here we prove an existence statement allowing **arbitrary restriction**, and both small quantum algebras may contain nilpotents.

Let $p:Y=\operatorname{Bl}_Z X\to X$ be a blowup with smooth connected center $i:Z\to X$ of codimension $r=m+1\ge2$. Assume $X,Z,Y$ are smooth complex projective Fano, with a point allowed for $Z$. Assume [Gamma Conjecture II in the sense of Galkin, Golyshev and Iritani](https://arxiv.org/pdf/1404.6407v4#page=35) holds on the convergent generically semisimple quantum germs of $X,Z$ containing small parameters. In particular take full exceptional collections, and use the usual continuation of markings by mutations in GGI Remark 4.6.3.

**Claim.** The quantum product of $Y$ converges, is generically semisimple and satisfies Gamma II. One can obtain a realizing collection by mutations of an Orlov blowup collection. For any fixed logarithm $L$ on $X$ one can work at
$$
                p^*(L+c\log h)+h v,\qquad c=c_1(X),\quad 0<h\ll1,
$$
for some constant bulk vector $v$. The result allows nonzero bulk on $Y$ even when the inputs have simple small spectra.

The proof uses [coefficientwise analyticity](analytic.md), the [vertical pullback](integral.md) and [exceptional integral](satellite.md), and the [bound on a degenerating arc](../stokes/arcs.md). The idea is to compare at a single time going to infinity slowly enough that **all** horizontal curves are still suppressed. Beyond that time the error in the $z$ gauge can beat any fixed power of the inverse gaps.

## 1. The arc and its markings

The input collections imply even cohomology by Hochschild homology and the Hodge decomposition, and the blowup formula implies it on $Y$. Convergence and generic semisimplicity follow from [the analytic decomposition](analytic.md#consequence-for-semisimplicity). At $(h,b)=(0,0)$ the Euler discriminant on $Y$ is a nonzero analytic **germ**. Choose $v$ so its first nonzero homogeneous part is nonzero at $(1,v)$. Thus $b=h v$ is tame for all sufficiently small $h\ne0$.

Use the exact analytic target maps at these parameters, with the exceptional variable set to one. Write $F=X$ for the base and $F=Z$ for any of the other $m$ targets, and $\zeta(h)$ for the target bulk. The Novikov logarithm on the target is $L_F+\Lambda\log h$, where
$$
 (L_F,\Lambda)=(L,c)\quad\text{or}\quad (i^*L,i^*c).
$$
The limiting scalar and divisor parts of $\zeta$ are $0,0$ on $X$ and
$$
      \alpha_k=m e^{-i\theta_k},\quad i\theta_{j_0}\rho,\qquad
      \theta_k=(2k+1)\pi/m,\quad \rho=c_1(N_{Z/X})
$$
on the center factor labelled $j_0\in\{0,\dots,m-1\}$, where $k\equiv j_0\bmod m$. In its **calibration** replace the divisor by the one with extra shift $i(\theta_k-\theta_{j_0})\rho$. This integral $2\pi i$-shift leaves the products and the connection matrices unchanged. Write $\alpha=0$ or $\alpha_k$ respectively, and $L_*=L$ or $i^*L+i\theta_k\rho$ for the resulting constant divisor logarithm. The choice of $k$ will depend on the angle.

Write $A_F(h)$ for Euler multiplication, with the scalar part of the bulk included, and $B_F(h)$ for multiplication by $\Lambda+h\zeta'(h)$. Both are analytic at zero. The corresponding source matrices are $A_Y(h)$ and $B_Y(h)$, the latter multiplication by $p^*c+h v$. At $z=0$ the isomorphism of [Iritani, Theorem 5.18](https://arxiv.org/pdf/2307.13555v3#page=58) identifies $A_Y(h)$ with the direct sum of the $A_F(h)$ exactly. Each factor is therefore tame for small nonzero $h$. Its eigenvalues are convergent Puiseux series tending to $\alpha$. Each marking of the factors can be realized at one small positive $h$ by the input assumption. Indeed these are points in the same convergent germs by [the bounded-bulk estimate](analytic.md#1-the-target-products), including at the chosen lifts. One may connect through the tame complement of the complex discriminant. At a change of lift the divisor equation also identifies the integral shift with a line bundle twist in the Gamma framing.

Take $\theta$ generic, close to zero and $|\theta|<\pi/m$, avoiding zero real projection under $e^{i\theta}$ of the leading coefficient of **every** difference of distinct Puiseux eigenvalues of $Y$. Put $\phi=-\pi/2-\theta$. Use
$$
 J=\{k:|\theta_k-\theta|<\pi/2\},\qquad
 K=\{k:|\theta_k-\theta-\pi|<\pi/2\}.
$$
This chooses exactly one lift per center factor, excluding boundary equalities. The order is decreasing $\Re(e^{i\theta}u)$, and all projected gaps are at least $c_0h^g$ for some common $c_0>0$, $g>0$. Both the ordering and the normalized indices up to consistent signs are fixed on this small positive interval by flatness and admissibility. For $J$ and the base use inverse time $t$ of angle $\theta$, and for $K$ angle $\theta+\pi$. These are the two boundary rays inside the enlarged GGI sector.

## 2. Restriction to a group

Use the [three comparisons and notation](collection.md#orders-and-statements-to-be-proved) with $\Phi_k b$ the cohomological index of the indicated exceptional functor (see [Riemann–Roch for $\Phi_k$](satellite.md)). In this section estimates are unscaled. We recall why the coarse comparisons apply to this arc.

* Each center group on its central inverse ray $\theta_k$ is strictly first with a fixed gap. Its cut space $W_k$ has precisely the indices $\Phi_k H(Z)$. At the boundary this follows from (15)–(16) by dimension. Along the arc the cut is constant in the flat framing and extends holomorphically as a space of values to $h=0$ by the fixed-gap integral equation. The log-free initial matrix is invertible. Taking the constant logarithmic coefficient of an annihilator of the cut gives inclusion at zero and hence equality. Indeed the removed logarithm on the full source index is $h^{-p^*c\cup}$, a polynomial in $\log h$, and its constant term is the identity. The translated-ray estimate of [the group argument](collection.md#isolating-a-group-on-its-own-ray) places $W_k$ within $O(1/|t|)$ in graph norm of its Riesz space on the assigned ray. These steps only use the constant horizontal boundary and the coarse gap.
* On the first ray let $W_+$ contain the positive groups and $W_{\ge}$ also the base. Their indices are given by (23) of [the quotient argument](collection.md#the-middle-group-as-a-quotient), since (6) gives polynomial growth of the log-free pullbacks at zero. Use representatives in $W_{\ge}$ killed by the positive Riesz projector $P_+(h)$, projecting along $W_+$. These form a graph of size $O(1/|t|)$ over the base Riesz space. All these graphs and projections are analytic in $h$ on a small disc with uniform bounds.
* At fixed $t$ the log-free extension used here follows from the horizontal equation, with nilpotent cup residue at $h=0$ since the horizontal divisor kills exceptional degrees by the divisor equation. The log-free constant is the vertical calibration. In more detail the regular coefficient series of the horizontal transport has the same nilpotent recursion as [§3 of the convergence proof](analytic.md#3-the-negative-series-with-arbitrarily-small-type), starting at the vertical value. The vertical value commutes with pullback multipliers before the grading. This also gives analytic continuation of the calibration to any fixed nonzero $t$ on the logarithmic cover.

Let $D_N(h,1/t)$ be a target row of $\Psi$ through $z$ order $N$, retaining the **full analytic coefficients** in $h$. On the indicated $W_k$ or on the representatives its restriction is an isomorphism with uniformly bounded inverse for $h$ small and $|t|$ large. This follows from the graph estimates and the $z=0$ isomorphism. Write $y$ for a flat column in a center group or the chosen representative in the middle quotient. Then $G=D_N y$ satisfies
$$
 \begin{split}
 \partial_t G&=\left(-A_F(h)+\mu_F/t+O_N(|t|^{-N-1})\right)G,\\
 h\partial_h G&=\left(-t B_F(h)+O_N(|t|^{-N})\right)G .              \tag{34}
 \end{split}
$$
These left errors are uniform on the assigned ray and holomorphic in $h$ at zero. Before restriction the time and radial gauge defects have the stated orders by the formal identities (5.41)–(5.43). The radial equation loses one order from $1/z$. On the quotient the extra terms are $D_N f_+$ with $f_+\in W_+$ of norm at most $C\|y\|$ and $C|t|\|y\|$, respectively, by differentiating $P_+y=0$. Now
$$
                    \|D_N^X|_{W_+}\|=O_N(|t|^{-N-1}).
$$
Indeed integrate the time defect backwards as in (24), using uniform exponential decay on $W_+$ and arbitrarily small exponential cost backwards on the target since $A_X(0)$ is nilpotent. This proves both errors, including after expressing $y$ by the restricted inverse. Constants may depend on $N$ and no series is summed in $1/t$.

## 3. The comparison at a slowly growing time

Let $n=\max_F\dim_\mathbb C H(F)$, $D=\dim X$. Fix an integer $q>2(n+D+2)$, unrelated to the exceptional Novikov variable, and set
$$
                T=h^{-1/q},\qquad t=T e^{i\psi}
$$
on the assigned ray. Take $N>D+2$ for now. Write $S_F$ for the calibrated matrix on the target, with columns indexed by $b'\in H(F)$ using the initial classes $\widehat\Gamma_F b'$. Write $S_Y^{(F)}$ for the columns indexed by $\Phi_k b'$ or $p^*b'$, using the representatives in the latter case. We prove
$$
          S_F(h,t)^{-1}D_N(h,1/t)S_Y^{(F)}(h,t)
                      \longrightarrow \kappa_F I,\qquad
       \kappa_X=1,\quad \kappa_Z=\kappa_k\ \text{of (18)} .           \tag{35}
$$

In this comparison keep $t$ fixed at the displayed value, vary the parameter as $h'=h u$, and remove the right logarithm by multiplying both matrices of columns by $u^{\Lambda\cup}$. This is the correct source logarithm by the projection formula. On both outputs apply $e^{\alpha t}t^{-\mu_F}$, on the source **after** applying $D_N$. Define the invertible classical matrix
$$
      M_F=(2\pi)^{-\dim F/2}
               \exp_\cup(-L_*-\Lambda\log h-c_1(F)\log t)
                                      \,\widehat\Gamma_F\cup .
$$
Its norm and inverse are $O((1+\log T)^a)$ for some $a$. At $u=0$ the two resulting log-free matrices, in target and then source order, are
$$
                  M_F+O(T^{-1}(1+\log T)^a),\qquad
         \kappa_F M_F+O_N(T^{-1}(1+\log T)^a),                       \tag{36}
$$
increasing $a$ as necessary. The details of this limit are as follows.

1. The target product at zero is classical, so the constant bulk contributes cup exponentials. Its scalar gives $e^{-\alpha t}$, its divisor is included in $L_*$, and a higher part $\zeta_d(0)$ with $d\ge2$ contributes $\exp_\cup(-t^{1-d}\zeta_d(0))$ after removal of the grading. This follows either by transport from zero bulk or by the classical calibration.
2. On the base use [(6)](integral.md) with multiplier $\exp_\cup(-L-c\log h-c\log t)$. The leading row $t^{-\mu_X}D_N^X(0,1/t)t^{\mu_Y}$ is $p_*+O_N(1/T)$ by Theorem 5.18(4) and grading as in [the first comparison](README.md#recovering-the-marked-columns). The subtracted positive component has norm at most a constant times the original norm $O(T^{D/2}(1+\log T)^a)$. After $D_N^X$ and the inverse grading it contributes $O_N(T^{D-N-1}(1+\log T)^a)$ by §2.
3. On a center component use [(15)–(18)](satellite.md). Before combining $w^\rho$, $w=e^{-i\theta_k}t$, the multiplier on $Z$ includes
$$
             \exp_\cup(-i^*L-\Lambda\log h-\Lambda\log t).
$$
Multiplying by $w^\rho$ changes it to
$$
             \exp_\cup(-L_*-\Lambda\log h-c_Z\log t)
$$
by $\Lambda-\rho=c_Z$. This step uses only adjunction. After the common multiplier is removed, the estimates for $t^{-\mu_Z}D_N(0,1/t)J_\ell t^{\mu_Z}$ are $q_{Z,j_0}(-e^{-i\theta_k})^\ell I+O_N(1/T)$, and the analogous expression for $p^*i_*$ is $O_N(T^{-r})$. Combining with the powers in (15)–(16) gives exactly the scalar $\kappa_k$ in (18) with the stated error. This is the calculation of (18) with the divisor logarithms retained separately.

To pass from $u=0$ to $1$, both normalized matrices $H$ satisfy
$$
       u\partial_u H=-(\Lambda\cup) H+H(\Lambda\cup)
                              +E_T(u) H,\qquad
       \|E_T\|_{|u|\le2}=O_N(T^{D-N}+T^{1+D-q}).
$$
Indeed $B_F(0)=\Lambda\cup$, $B_F(h u)-B_F(0)=O(h)$ and the grading condition number costs at most $T^D$ in (34). The scalar $\alpha$ is constant during this step. The error is holomorphic. The constant linear operator apart from this error is nilpotent. Thus the positive Taylor recursions have inverses bounded by $C/j$ at order $j\ge1$, uniformly, by a finite nilpotent expansion and a small perturbation. The nonconstant coefficients of $E_T$ are bounded by $2^{-j}$ times the displayed bound. Summing the recursion gives $\|H(1)-H(0)\|\le C\sup\|E_T\|\|H(0)\|$ for large $T$ (sum the norms of positive coefficients and absorb the term with their sum). Hence (36) persists at $u=1$. Left multiplication by $M_F^{-1}$ costs at most another power of $\log T$. This proves (35), with the same logarithmic branch for all columns.

## 4. Exact flags from arbitrarily small errors

Let $I_F$ be the matrix of target asymptotic indices in the above Gamma convention. It is fixed along the positive arc. Put
$$
                    S_F I_F=P_h(t)e^{-tU_F(h)} .
$$
By [(33)](../stokes/arcs.md) both $P_h$ and its inverse have norm at most $C h^{-c'}$ uniformly on the whole assigned ray for $|t|\ge1$. The requirements apply by the first paragraph of §1 and the analytic $A_F,B_F$, even though the logarithmic parameter diverges. Every diagonal entry of $U_F-\alpha I$ is $O(h^{1/n})$: the characteristic polynomial at $0$ is a pure power about $\alpha$ and the coefficients move by $O(h)$. Consequently at the chosen starting time $|t|=T$,
$$
              e^{\alpha t} P_h(t)^{-1}
                          D_N S_Y^{(F)} I_F\longrightarrow\kappa_F I. \tag{37}
$$
Indeed use (35) and $T h^{1/n}\to0$.

Increase the **fixed** truncation order so $(N+1)/q>2c'+g+1$. In the first equation of (34) put $G=P_h V$ and write $t=e^{i\psi}R$. On $R\ge T$ this yields
$$
      V'=\left(-e^{i\psi}U_F+
                        O_N(h^{-2c'}R^{-N-1})\right)V .
$$
At a midpoint cut between consecutive projected eigenvalues in this group, weight by the exponential of the cut. The diagonal kernels forward on the faster and backward on the slower coordinates are bounded by $e^{-c_0 h^g|R-S|/2}$. Hence [the two-kernel equation](../flag-bundles/limits.md#exponential-cuts) on bounded functions has integral operator of norm $O_N(h^{(N+1)/q-2c'-g})=o(1)$. The initial space of bounded weighted solutions at $T$ is the graph of an $o(1)$ map over the indicated coordinate prefix. This applies to every internal cut.

For clarity, the corresponding restricted cut on the source has exactly that dimension. Project the center group to its Riesz space using its graph, or project the representatives to the base Riesz space. At fixed $h$ the induced equation has constant part the restriction of the source time matrix $-A_Y$ and error $O_h(1/|t|)$. For the quotient, $f_+$ projects with an extra $O(1/|t|)$ since $W_+$ is a graph. The fixed-parameter cut argument then gives the dimension. Equivalently on the quotient, weighted boundedness of representatives is precisely weighted boundedness modulo the positive cut. In one direction projection is bounded. In the other, the correction to a representative solves a forced equation on $W_+$, with bounded weighted forcing and uniformly faster forward exponential decay, so its weighted norm is bounded too. The gauge, its restricted inverse and $P_h^{\pm1}$ are bounded along the ray for each fixed $h$. Thus the cut maps onto the graph.

In the source index coordinates of (37) these restricted flags are constant along the arc. Indeed they are intersections of constant cuts, or images modulo the fixed positive prefix, with the fixed index identifications of §2. The common scalar in (37) has no effect on a subspace. Taking the limit proves that each flag is **exactly** the coordinate flag of the designated marking. In particular there is no exchange of a parameter limit with a nonuniform asymptotic expansion at infinity.

Sum the included center groups in decreasing projected order, using the last partial group when needed. Their Riesz graphs are independent and dimension gives the entire positive prefix. Next use the base quotient. For the negative groups the same comparison on the opposite ray gives the suffixes. Thus all three comparisons of [the collection argument](collection.md#orders-and-statements-to-be-proved) hold. Apply [the two orders of actual mutations](collection.md#sorting-actual-objects) to the blowup collection formed from the input realizations at these target parameters. The upper triangular pairing recovers the individual indices up to signs from the corresponding prefix or suffix and gives the claimed full collection.

## Examples outside the earlier criteria

* For $d\ge2$ blow up $\mathbb P^{2d+1}$ along the Segre $\mathbb P^1\times\mathbb P^d$. The ideal is generated by the two-row minors. With $H$ the pulled-back hyperplane and $E$ exceptional, the graph embedding gives ampleness of $4H+(d-1)(2H-E)=c_1(Y)$. The two restrictions to compare are $(2d+2,2d+2)$ and $(2,d+1)$, which are not proportional. Use [GGI, Theorem 5.0.1](https://arxiv.org/pdf/1404.6407v4#page=37) and the [product construction](../stokes/products.md). The above proof supplies Gamma II in all these dimensions.
* Blow up $\mathbb P^{2n+2}$ along a smooth intersection of two quadrics of even dimension $2n\ge4$. Here $c_1(Y)=(2n+1)H+(2H-E)$ is ample by the graph of the pencil. The center has a nonsemisimple small factor. This example uses the [proposed two-quadrics result](../gamma-ii-quadrics/), including its signed correlator hypothesis in higher dimensions. It illustrates the role of the tame bulk even when the restriction is proportional.

The convergence, dual regularity, vertical normalization and quotient estimates are separate points for review. The result concerns the existence of a realizing collection. It does not specify a preferred collection at the all-ones small point.

## A check with unequal horizontal scales

Blow up $\mathbb P^{A-1}\times\mathbb P^{B-1}$ along a coordinate $\mathbb P^{a-1}\times\mathbb P^{b-1}$ with $A=a+r_1$, $B=b+r_2$, $r_1,r_2\ge1$, $m=r_1+r_2-1$. Assume $A,B>m$. The line bundle $H_1+H_2-E$ is generated by the bilinear forms vanishing on the center. Its graph with the original product gives a closed embedding, so
$$
         c_1(Y)=(A-m)H_1+(B-m)H_2+m(H_1+H_2-E)
$$
is ample. Each projective space factor satisfies Gamma II. To see the product assertion used here and for the Segre example, take a pure small parameter with all Euler sums and their projections distinct by generic relative scaling and choice of angle. The [tensor formula](../stokes/products.md#tensor-formula) gives the asymptotic columns as external products by uniqueness on the common enlarged sector. The sum order respects the individual orders. The external product collection in this order is exceptional by Künneth, and full since each factor collection generates and the external Beilinson collection generates the product. Convergence at this simple small point follows by [cyclic reconstruction](collection.md).

Write $x,y,e$ for coordinates dual to the three divisor generators in the mirror critical equations. With horizontal weights $h^A,(17h)^B$ and exceptional weight one, [the toric mirror relations](../toric-list/README.md) are
$$
 \begin{split}
 x^a(x-e)^{r_1}&=h^A,\qquad y^b(y-e)^{r_2}=(17h)^B,\\
 (x-e)^{r_1}(y-e)^{r_2}&=e,\qquad
                 \lambda=A x+B y-m e .
 \end{split}
$$
Indeed the invariant divisor classes are $H_1,H_2,H_1-E,H_2-E,E$ with multiplicities $a,b,r_1,r_2,1$. For the base branches $x/h,y/(17h)$ tend to roots of unity of orders $A,B$, and $e=O(h^{m+1})$. On a center group write $\eta=e^{-i\theta_k}$, $p=A/a$, $q'=B/b$. Then
$$
 \begin{split}
 e&=-\eta+(r_1x+r_2y)/m+O((|x|+|y|)^2),\\
 x/h^p&\longrightarrow u,\qquad y/(17h)^{q'}\longrightarrow v,\qquad
 u^a=\eta^{-r_1},\quad v^b=\eta^{-r_2}.
 \end{split}
$$
After rescaling the two variables the limiting equations are nonsingular at each of these choices by triangularity. This recovers the two divisor shifts of the normal determinant. When $\min(p,q')<\max(p,q')<2\min(p,q')$, the first two terms after $m\eta$ in $\lambda$ are $a h^p u$ and $b(17h)^{q'} v$ in order of size. In particular the projected ordering is lexicographic for generic angle, with two different rates even inside one group.

At $h=2^{-480}$ and $\theta=\pi/673$, [the independent check](rates.py) uses balls with 2,800 bits of precision. In each box of center $c'$ and displacement box $D'$ it puts
$$
        -J(c')^{-1}F(c')+(I-J(c')^{-1}J(c'+D'))D'
$$
strictly inside $D'$ for the three polynomial residuals $F$ and their Jacobian $J$. By the segment integral and the fixed point theorem this proves existence. Strict separation in projected $\lambda$ shows that the boxes give different solutions. Their count $AB+mab$ is the full cohomology dimension by the blowup formula, so the mirror rank exhausts the spectrum. In eight examples all 742 projections have the predicted order. This tests the spectra and branch labels at explicit weights, without numerically identifying the integral columns.
