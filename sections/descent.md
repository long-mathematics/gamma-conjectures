# Excluding extra copies of the leading value

This step proves simplicity on the full space in [the flag theorem](perron.md). It does not assume the primitive cohomology is middle-dimensional. The degree-one argument works with a general smooth Fano ambient variety and nef globally generated cutting lines, provided the residual class $H$ is ample and the partial intersections are smooth and connected. Use rational cohomology or its complexification in every parity.

## Fixing all but one equation

Work first at a general tuple. Fix a row $j$. Let $Z$ be the partial intersection of all other equations, and $a:Y\hookrightarrow Z$ the last cut. Write $\xi=\xi_j$, using the same letters for restrictions, so $c_1(Z)=H+\xi$. Write
$$
         V_j=\operatorname{im}(a^*:H^*(Z)\to H^*(Y)).
$$
This subspace is preserved by the small ambient divisor operators. Indeed under variation of the last equation alone the invariant space is $V_j$ by the [global invariant cycles argument](lefschetz.md#detecting-the-section). For this use the projective space of the original sections of the $j$th bundle on $X$ and their universal zero locus on $Z$. This is a projective bundle over $Z$ since the evaluations are surjective. The proof applies in every parity. The hyperplane class from the parameter space restricts to zero on the fiber and all ambient degrees are monodromy invariant. The operators in question commute with the monodromy by deformation invariance.

We claim that
$$
              \xi\star_{\tau_Y}+(\partial_\xi c) I
                     \ \text{is nilpotent on } H^*(Y)/V_j .         \tag{22}
$$
Classical multiplication by $\xi$ vanishes there by $a^*a_*=\xi\cup$. A quantum term of residual degree greater than one lowers the ordinary cohomological degree strictly. The terms preserving degree are indexed by ambient degrees $\beta$ with $H\cdot\beta=1$. Write $d=\xi\cdot\beta$. By the divisor equation, $d=0$ gives no contribution to (22). We compute the degree-preserving part for $d>0$.

## The two-point identity

Sum all degrees on $Z$ pushing to $\beta$, and similarly on $Y$. Denote the moduli of $k$-pointed genus-zero stable maps in these degrees by $\mathcal M_k(Z)$ and $\mathcal M_k(Y)$, respectively. Every map has exactly one positive-degree component since $H$ is integral ample of degree one. For one mark no contracted components are possible. For two marks the only possible contracted component carries both marks, so the open set of distinct evaluation images has smooth source. Write
$$
 K_\beta=(\operatorname{ev}_1,\operatorname{ev}_2)_*
                    [\mathcal M_2(Z)]^{\rm vir},\qquad
 Z_\beta=(\operatorname{ev}_1,\operatorname{ev}_2)_*
                    [\mathcal M_2(Y)]^{\rm vir}.
$$
Put $A_0=\xi-dH$ and use superscripts to label factors in a square. Then
$$
 \begin{split}
 Z_\beta={}&(a\times a)^! K_\beta\,
       \prod_{b=1}^{d-1}\big((d-b)H^{(1)}+bH^{(2)}+A_0^{(2)}\big)\\
       &\qquad -d!\,g^Z_\beta[\Delta_Y],
 \end{split}                                                       \tag{23}
$$
where $g^Z_\beta$ denotes the coefficient of the scalar $J$-function at $z=1$ with the grouped degrees and no weight.

To check (23) off the diagonal, use the convex zero-section formula for the induced section of the bundle of sections of $\xi$ on the domain. See [Iritani, proof of Proposition 2.4](https://arxiv.org/pdf/1101.4512v3#page=7) for this virtual-class calculation. On the smooth domain family of degree one for $H$, the two marked evaluations split the rank-two space of sections of the pulled-back $H$ into its two endpoint lines. The pulled-back $A_0$ has degree zero, so is canonically pulled back from the base of the family by evaluation at the second mark. Thus the sections of $\xi$ split into the $d+1$ symmetric-power terms twisted by that line. The terms with $b=0,d$ impose the two endpoint equations. They give refined pullback under $a\times a$ by proper pushforward and the zero-section identity. The remaining Euler factors are the indicated product. This calculation needs neither uniqueness of a line through two points nor regularity of the endpoint constraints on the moduli. It computes the ordinary cycle pushed to $Y^2$ on the complement of its diagonal.

Both sides have dimension $\dim Y$. By Chow localization and irreducibility of $Y$ the remaining difference is a multiple of $\Delta_Y$. Push to the second factor. The stable-map cycle pushes to zero by forgetting the first mark, using compatibility of the virtual class with the universal curve. The first term of (23) pushes to a multiple of $[Y]$ obtained by first imposing the first endpoint equation on $Z$ and then restricting the second output to $Y$. This order follows by commutation of the two refined pullbacks and proper pushforward. On the universal curve over $\mathcal M_1(Z)$ with retained mark 2, imposing the first endpoint multiplies by
$$
      \operatorname{ev}_1^*\xi=d\operatorname{ev}_1^*H+
                                       \operatorname{ev}_2^*A_0.
$$
This identity still holds at coincident marks because the universal curve is the smooth source with moving point, using stabilization there. The pushforward over $\operatorname{ev}_2$ has relative virtual dimension $d$. Consequently only the degree-$d$ power of $\operatorname{ev}_1^*H$ can survive, with coefficient $d!$.

For detail let $D$ denote the retained-mark section of this universal curve and $\psi$ its cotangent class on $\mathcal M_1(Z)$. The rank-one bundle identity from relative degree one and restriction to the section gives
$$
                \operatorname{ev}_1^* H=D+\psi+\operatorname{ev}_2^*H,
                   \qquad D^2=-\psi D .
$$
Modulo positive-degree factors pulled back from the evaluation target, pushing the $d$th power down the universal curve gives $\psi^{d-1}$ since $(D+\psi)^d=\psi^d+D\psi^{d-1}$. Pushing further and pairing with a point gives exactly $g^Z_\beta$ because $c_1(Z)\cdot\beta=1+d$. This proves (23), including its sign. All classes on a moduli space are capped with the appropriate virtual cycle in these computations.

## The shift and the quotient

The [scalar Lefschetz identity (6)](lefschetz.md#the-derivative-at-the-divisor-slice) for $Z$ gives
$$
                   g^Z_\beta=g_\beta\prod_{k\ne j}(\xi_k\cdot\beta)! .
$$
In fact $\beta$ has degree $1+d>1$ for the residual class of that partial intersection and cannot split into positive effective classes on $X$ since $H\cdot\beta=1$. Thus the exponential of its scalar shift makes no contribution here.

As an operator on $H^*(Y)$ the first term of (23) has image in $V_j$. The correspondence before multiplication by the endpoint factors is restricted from $Z^2$, and all the factors are also restricted from there. Apply Künneth and the push-pull formula. Hence $d Z_\beta$ on the quotient is the scalar
$$
                     -d\,g_\beta\prod_k(\xi_k\cdot\beta)! .
$$
These are exactly the coefficients canceled by $\partial_\xi c$. All remaining terms on the graded quotient lower ordinary degree, proving (22).

## Meridians of the discriminant

Let $V=\iota^*H^*(X)$ and $W$ the generalized eigenspace on $Y$ at the value $T$ of [the matrix calculation](matrix.md). The minimal polynomial of $A_Y$ on all cohomology is the same as on $V$. Indeed any annihilating polynomial on $V$ annihilates $1$, and its operator is multiplication by its value on $1$. Thus the ambient result already proves strict rightmost separation and absence of a Jordan block at $T$ on the entire space. In particular the spectral projector $P_T$ is a polynomial in $A_Y$.

On $W$, the operator (16) is $h_{*j}I$ **even before knowing the dimension of $W$**. Subtract $h_{*j}$ and multiply by $P_T$. This product of multiplication operators kills $1$ by the one-dimensional ambient computation and hence is zero. Since $h_{*j}>0$, (22) gives $W\subset V_j$. All monodromies varying just this equation, with smooth other cuts fixed, act trivially on $W$.

Here is why these conclusions imply $W\subset V$. Work on the open set of smooth regular tuples in the affine product of the spaces of sections. Its complement is a proper algebraic subset. At a general smooth point of each divisorial component one can vary a single equation transversely. Indeed an irreducible defining polynomial depends on at least one block of coordinates and has a nonzero partial derivative in such a block generically on its hypersurface in characteristic zero. Projection away from that block is dominant, so the other equations can be assumed general with smooth connected intersection. A small meridian there is a loop varying just that block. The preceding argument applies to its basepoint. By deformation invariance $W$ is a local subsystem on the entire smooth regular locus, so the conjugate meridian acts trivially on $W$ at the original basepoint as well.

These meridians normally generate the fundamental group. A loop bounds a disk in the affine space. Perturb the disk relative to its boundary to avoid the strata of complex codimension at least two, meeting the good smooth part of the divisors transversely in finitely many points. Remove small disks there to obtain the product of conjugate meridians. Thus $W$ is monodromy invariant pointwise. The affine family has the same invariants as its projectivization in the single projective space of the direct sum of all sections since the nonzero scalar fiber is connected. By [the global invariant cycles argument](lefschetz.md#detecting-the-section) those invariants are exactly $V$ in all degrees. The flag ambient has no odd cohomology. Consequently $W$ is the one-dimensional line already found in $V$. This proves full simplicity.
