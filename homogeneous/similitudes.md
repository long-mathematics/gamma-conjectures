# Even quadric refinements with a line-valued quadratic form

29 December 2026. Proposed conditional Gamma II argument. We use the [flag-fibration manuscript](../flag-fibrations/main.tex), specifically its sufficient criterion using one ray, the vertical calculation for even quadrics and the identification of the saturated horizontal operators with section counts. Independent review remains open.

**Claim.** In a flag projection over $Y=G/P$, suppose the refinement is at the vector node of a retained $D_m$ Levi component, $m\ge4$. For a $D_4$ component any of its three ends works. Gamma II on $Y$ implies Gamma II on the refined flag under the indicated inputs. In particular the [Cayley plane comparison](README.md) gives the type $E_6$ flag with crossed nodes $\{1,6\}$, and the [adjoint comparison](sectors/) gives the type $E_7$ flag with nodes $\{1,7\}$.

The issue is that the vector bundle can have a quadratic form taking values in a line whose square root does not exist. The two half-spin modules can then have different scalar characters. We need both the logarithms of these characters in the vertical solutions and their inverses in the section counts.

## The three central weights

Pass to the simply connected group. Write $H$ for the Levi. Its derived group is simply connected. Use the three ambient fundamental weights at the vector and half-spin nodes as highest weights of $H$ and extend trivially across the unipotent radical. Call the corresponding bundles on $Y$ $W,\Sigma^+,\Sigma^-$. The extra derived components act trivially. The action on the projective quadric factors through $\operatorname{PSO}(2m)$.

On the finite central isogeny from the product of the derived group with the connected center, write $a,b_+,b_-$ for the central weights of the three modules. Read them as rational divisor classes via the corresponding powers that are characters of $H$. The roots of $W$ are $a\pm u_j$. The symmetric form has multiplier of first Chern class $2a$. Order the signs so the all-positive spin weight is in $\Sigma^+$. Its weights after removal of the central part are $\tfrac12\sum\pm u_j$ with an even number of minus signs, and the opposite parity gives $\Sigma^-$. These are the standard vector and spin characters, also obtained by the exterior algebra construction on a maximal isotropic space.

Let $\ell\subset W$ be the tautological isotropic line on $X=Q_Y(W)$. Use
$$
       h=c_1(\ell^\vee),\qquad p=h+a,\qquad
       r=2m-2,\qquad c_1(T_{X/Y})=r p.
$$
Indeed the projective relative tangent has first Chern class $2m(h+a)$ and the quadric equation has class $2(h+a)$. Let $S^\pm$ be the kernels inside $\Sigma^\pm$ annihilated by Clifford multiplication by the line. These subbundles exist on $X$: on the covering group multiplication has the usual equivariance after a central twist of the target. Its kernel is invariant for the actual action on the source. Equivalently, the required twist is the difference of the source and target central weights with the vector weight included, and descends because the corresponding map intertwines the derived action and the common kernel of the isogeny acts trivially. On each fiber these are the negative half-spinor bundles.

## Vertical solutions

In the equivariant calculation remove the three scalar characters first. The normalized vector representation has roots $\pm u_j$, the normalized hyperplane is $p$, and the two normalized kernels are exactly those of the untwisted even-quadric computation. This step uses rational cohomology. In detail a finite central isogeny gives an isomorphism of rational cohomology of classifying spaces, since its fiber is the classifying space of a finite group. The same comparison applies to the associated quadric and its spaces of vertical stable maps. The vertical operators are obtained by base change from this equivariant calculation: the moduli of vertical maps form the associated bundles of maps to the quadric, the constant base directions have no obstruction in genus zero, and evaluations and cotangent line classes are associated as well. Thus cancellation of the scalar action can be done universally before evaluating on $Y$. No line of first Chern class $a$ on $Y$ is required.

Take the graded Leray basis $1,p,\ldots,p^r,v$, with $e=\prod u_j$ and the signed Euler class $v$ of the normalized orthogonal quotient oriented by $pv=-e$ in classical cohomology. Use the inverse variable $t=1/z$ on a sector about a small positive generic angle $\theta$. At the ordinary fiber point let $e_j$ have hyperplane eigenvalue $\lambda_j=4^{1/r}\exp(2\pi i j/r)$ and put
$$
  e_\circ=\tfrac12-\tfrac14 p^r,\qquad
  e_\pm=\tfrac12 e_\circ\ \pm\ \tfrac14 i^{m-2}v .
$$
Here $p^r$ denotes the classical power, and the two latter idempotents are at eigenvalue zero. By the even-quadric vertical calculation, after removing the exponential and the base grading as in the one-ray criterion, the factors multiplying the ordinary marked vectors are
$$
\begin{array}{c|c|c}
\text{bundle}&\text{fiber line}&D_i\text{ in the factor }\exp(D_i)\\ \hline
 (\ell^\vee)^k & e_{-k} & -2\pi i k a\\
 S^+ & e_+ & 2\pi i b_+\\
 S^- & e_- & 2\pi i b_-
\end{array}                                                     \tag{1}
$$
Indeed $\operatorname{Ch}((\ell^\vee)^k)=\exp(2\pi i k p)\exp(-2\pi i k a)$. Restore the scalar on each spinor *after* taking the two normalized sums and differences in that calculation. The ordinary limits at the center are $2i e_\pm$. The correction from $t^{-c_1(T_{X/Y})}$ is already included in the calculation with $p$. Use all $r$ consecutive integers $k$ satisfying $|\theta-2\pi k/r|<\pi$. As in the orthogonal flag argument this order is available by a Serre rotation of the fiber collection of Kapranov. This uses [Hu and Ke](https://arxiv.org/abs/2103.15143v1) and the two half-spinors, with the line interval rotated as a group. All bundles used here extend over $X$.

## The half cocharacter and its ruling

Work on a rational curve of the base. Refer to a cocharacter by the **degrees of the associated line bundles** on that curve. In the normalized vector representation use coordinates $x_j$ so that the actual vector degrees are $a\pm x_j$, where we now write the same letters for the evaluated central weights. For the projective special orthogonal group the cocharacter lattice consists of integer vectors together with the coset $(1/2,\ldots,1/2)+\mathbb Z^m$. This follows by integrality on all roots $\pm u_j\pm u_k$.

Let $S_x$ be the two-endpoint section operator at fiber parameter one with this degree convention. It is multiplication by its value on the unit and is multiplicative in $x$ by [Iritani, Corollaries 3.15–3.16, Definition 3.17 and the paragraph following it](https://arxiv.org/pdf/1411.6840v2#page=12). Projectivity permits all these cocharacters. The Novikov correction in composition becomes one. A simultaneous reversal of the names of all cocharacters in the source leaves this law unchanged. We determine the signs by actual section counts below. A common tensor shift of the vector degrees preserves the projective bundle.

First, an integral coordinate unit has section class $[\mathrm{pt}]$ by the orthogonal flag calculation. For clarity, in the split bundle with degrees $(1,0,\ldots,0,-1)$ the maximal line gives the unique regular section of that degree with vertical normal $\mathcal O(-1)^r$. Its contribution is one point. Only a scalar correction is possible by dimension. The coordinate units are Weyl conjugate to each other and their negatives. Thus their common operator squares to one. Since $[\mathrm{pt}]=p^{\star r}/2-1$ takes both values $1,-1$, the scalar correction must vanish. The coordinate unit acts by $1$ on the polygon and $-1$ on each center.

For $x_*=(1/2,\ldots,1/2)$ use the actual bundle and multiplier
$$
 W_*=(U\otimes\mathcal O(1))\oplus(U^\vee\otimes\mathcal O),
       \qquad \dim U=m,\qquad W_*\otimes W_*\longrightarrow\mathcal O(1).
$$
The maximal line degree is one, attained exactly by the constant choices of a line in $U$ tensored by $\mathcal O(1)$. A subline of degree one has no map to the second summand. The relative tangent along such a section is
$$
            \mathcal O^{m-1}\oplus\mathcal O(-1)^{m-1}
$$
by the identification with $\ell^\vee\otimes(\ell^\perp/\ell)$. Hence the family is regular of dimension $m-1$. No bubbles can occur in this degree, since they have positive hyperplane degree. Evaluation at one endpoint, with the unit at the other, is the isomorphism onto the ruling plane $L=\mathbb P(U)$. The vertical anticanonical degree on these sections is $-r/2$. Increasing hyperplane degree by one raises it by $r$ and makes the codimension of the evaluation class negative. Thus $S_{x_*}(1)=[L]$.

To fix which ruling, take the positive $u_j$ on $U$. At a fixed line of weight $u_j$, the identity $pv=-e$ gives $v=\prod_{k\ne j}u_k$. Consequently $v|_L=c_{m-1}(U/\ell)$ by torus localization and hence $\int_L v=1$ in ordinary cohomology. The middle basis $p^{m-1},v$ has intersection matrix $\operatorname{diag}(2,2(-1)^{m-1})$. We obtain
$$
                    [L]=\tfrac12(p^{m-1}+(-1)^{m-1}v).
$$
Since $p^{\star(m-1)}=p^{m-1}$ and $p\star v=0$, its polygon values are $(-1)^j$. On $e_\pm$ the values of $v$ are $\pm 2i^{2-m}$. Therefore the two center values of $[L]$ are $\pm i^m$, in that order. In particular when $m=5$ interchanging the two labels would reverse the signs of two imaginary eigenvalues.

## Matching the logarithms

The coordinate units and $x_*$ generate. Multiplicativity now gives the three values
$$
 e_j:\ \exp(2\pi i j x_1),\qquad
 e_+:\ \exp(\pi i\textstyle\sum x_l),\qquad
 e_-:\ \exp(\pi i\textstyle\sum x_l-2\pi i x_m).
$$
In the first expression one may use any coordinate. Because the three representations of $H$ exist, the weights of the actual associated bundles have integral degree. In particular
$$
 a-x_1,\qquad b_++\tfrac12\sum x_l,\qquad
 b_-+\tfrac12\sum x_l-x_m
                    \quad\text{are integers}.
$$
At $j=-k$ the polygon value is $\exp(2\pi i k a)$ since $2x_1$ is integral. The other two values are $\exp(-2\pi i b_\pm)$. These are precisely $\exp(-\langle D_i,\beta\rangle)$ from (1) for every base degree $\beta$. Together with the common sector this verifies both hypotheses of the one-ray transfer. This argument keeps the logarithms in (1) even though the last verification is modulo integral weights.

## Applications

With [the Cartan numbering](reference.md), deleting 1 leaves a $D_5$ in $E_6$ and a $D_6$ in $E_7$. The vector node is respectively 6 and 7, and the spin nodes are 2 and 3. In units of the generator of the base Picard group the vector and two spin central weights are as follows. The order of the spin entries in this table is by node, with the torus signs chosen compatibly.

| Base | Vector | Node 2 | Node 3 |
| --- | ---: | ---: | ---: |
| $E_6/P_1$ | $1/2$ | $3/4$ | $5/4$ |
| $E_7/P_1$ | $1/2$ | $1$ | $3/2$ |

Indeed the restriction of $\omega_j$ to the center is obtained modulo the simple roots with indices other than 1, giving $(C^{-1})_{1j}/(C^{-1})_{11}$. In the first row the two spin amplitudes on a degree-one curve are $-i$ and $i$, while the section values are their inverses. The [exact checks](similitudes.py) also test the two possible rulings and the cocharacter law against quantum Chevalley on the even quadric.

## Spin refinement on a retained B component of rank at most three

Suppose a retained Levi component is $B_j$, $1\le j\le3$. One may refine at its last node under the same transfer assumptions. In each case work with the simply connected ambient group, take the ambient fundamental weight at the last node, use the resulting highest weight representation of the Levi and extend trivially on the unipotent radical. On the derived factor this is the spin module $S$ and the remaining derived factors act trivially. The closed orbit of the highest weight line is the required fiber.

For $j=1,2$ the orbit has dimension $j(j+1)/2=2^j-1$, so it is the whole projective space of $S$. This gives projective bundle steps. The dimension follows by subtracting the $j(j+1)/2$ symmetric form equations from the dimension of the ordinary Grassmannian of $j$-planes in dimension $2j+1$.

For $j=3$ the orbit is a six-dimensional quadric. To see the family data, start with the standard inclusion $\operatorname{Spin}(7)\subset\operatorname{Spin}(8)$. The vector module restricts to $\mathbf 1\oplus V_7$, and each half-spin module to $S$. In the latter calculation set the last orthogonal coordinate to zero: either choice of parity gives every three-sign spin weight once. Compose with a triality automorphism taking a half-spin representation into the vector position. Compare [Chenevier–Gan, §3 around (3.4)](https://arxiv.org/pdf/2510.21169v1#page=11). The new vector representation is therefore orthogonal on $S$. Its highest weight line is isotropic by its nonzero weight. The dimension calculation identifies the orbit with the whole irreducible quadric in $\mathbb P^7$.

For the three actual modules on the base use $S$ with its Levi extension as vector, a second copy of this extended $S$ for one half-spin module, and $\mathbf 1\oplus V_7$ pulled back through the adjoint projection to $\operatorname{SO}(7)$ for the other. If the vector central weight is $a$, the two central weights are $a$ and $0$ in the corresponding parity order. The form has multiplier $2a$. On the central cover these are precisely the three modules of the even-quadric argument restricted along the triality embedding, with the indicated scalar twists. The Clifford kernels descend for the same reason as above. All cocharacters land in the projective special orthogonal group of the quadric, so the calculation of section operators and (1) still apply. The homogeneous base and total flag supply the same analytic inputs. This proves the refinement assertion and leaves a chain of type $A_{j-1}$ on which further refinements are ordinary Grassmannian bundles.
