# Two evaluations in degree one

Let $X=X_{d_1,\ldots,d_l}$ be a smooth well formed weighted complete intersection in $\mathbb P(w_1,\ldots,w_M)$ over $\mathbb C$ of dimension $n=M-1-l\ge 2$. Assume that $r=\sum w_i-\sum d_j>0$. Use $H=c_1(\mathcal O_X(1))$ and let $H_i$ denote its pullbacks to $X^2$. We work with rational Chow groups. All components of the stable map space of $H$-degree one are included, even when the Picard number is greater than one.

Put
$$
 \mathcal B=\bigsqcup_{j}\{a/d_j:0<a<d_j\}
       \smallsetminus\bigsqcup_{i}\{a/w_i:0<a<w_i\}
$$
where $a$ is integral and subtraction counts multiplicity. Write $m=n+1-r$,
$$
 V_X=\int_X H^n=\frac{\prod_j d_j}{\prod_i w_i},\qquad
 D=\frac{\prod_j d_j^{d_j}}{\prod_i w_i^{w_i}},\qquad
 C=\frac{\prod_j d_j!}{\prod_i w_i!},\qquad
 \alpha=\begin{cases} C & r=1,\\0 & r>1.\end{cases}
$$

**Proposed formula.** With the connected genus-zero convention,
$$
 (\mathrm{ev}_1,\mathrm{ev}_2)_*[\overline M_{0,2}(X,1)]^{\rm vir}
 =\frac{D}{V_X}\prod_{b\in\mathcal B}\big((1-b)H_1+bH_2\big)
             -\alpha[\Delta_X]\quad\text{in } A^m(X^2).
$$
In particular at index one the degree-one correspondence acts on middle primitive cohomology by $-C$. This includes even as well as odd middle degree. For ordinary complete intersections compare [Ke, §§2–3](https://arxiv.org/pdf/1809.10869v1#page=3). The argument here uses two marked polynomial maps and a diagonal correction. It requires no transversality of the scheme of lines.

## Geometric inputs

By [Przyjalkowski–Shramov, Proposition 2.11, Corollary 2.14 and Lemma 2.15](https://arxiv.org/pdf/1611.09556v4#page=4), the affine cone is smooth off its vertex and the weighted scalar action there is free. In particular the weighted projective stack and the coarse space agree near $X$. For every $h>1$ there are at least as many degrees divisible by $h$ as weights divisible by $h$. Indeed on the locus of those coordinates alone all other equations vanish identically, and this projective locus has to be missed. Counting fractions with each reduced denominator $h$ gives the claimed multiset subtraction. It has length $m$ and is invariant under $b\mapsto 1-b$. In particular
$$
 \prod_{b\in\mathcal B}b=C/D.
$$
The intersection formula for $V_X$ follows from the weighted hyperplane degrees. For instance the coordinate power map from ordinary projective space to the stack pulls back the hyperplane to the ordinary one and has degree $\prod_i w_i$. Intersect with the equations of degrees $d_j$.

## The open part of the correspondence

Write $F_j$ for the defining weighted forms. At a pair of points $x,y$ choose lifts to the cone and consider
$$
 U_i(s,t)=x_i s^{w_i}+\sum_{a=1}^{w_i-1}v_{ia}s^{w_i-a}t^a+y_i t^{w_i}.
$$
Changing the lifts by factors $\lambda,\nu$ of the weighted scalar action changes $v_{ia}$ by $\lambda^{w_i-a}\nu^a$. Thus the variables form the fibers of
$$
 V=\bigoplus_{i,\ 0<a<w_i}\mathcal O(w_i-a,a)
$$
on $X^2$, with $\mathcal O(p,q)=\mathcal O_X(p)\boxtimes\mathcal O_X(q)$. The two endpoint coefficients of $F_j(U)$ vanish automatically. The internal coefficients give a section of the pullback of
$$
 E=\bigoplus_{j,\ 0<a<d_j}\mathcal O(d_j-a,a).
$$
The ranks differ by $\operatorname{rk}E-\operatorname{rk}V=m$.

Here is a useful base point test. Suppose a tuple of forms of degrees $w_i$, not identically zero, satisfies all the equations. Off its common zeros it defines a map $f$ to $X$, which extends over $\mathbb P^1$ by properness. The weighted tuple identifies $f^*\mathcal O_X(1)$ with $\mathcal O_{\mathbb P^1}(1)$ off those zeros. The identification extends as a nonzero homomorphism everywhere. Indeed near a missing point choose an $i$ with the $i$th coordinate of the extended map nonzero there. In local frames the $w_i$th power of the scalar of the homomorphism is the quotient of the given polynomial by that invertible coordinate. The scalar has integral valuation and hence no pole. At a common zero it has strictly positive order. The sum of orders is $1-\deg f^*H$. Therefore a single base point forces constancy of the extended map, and two distinct base points are impossible.

Over $U=X^2\smallsetminus\Delta_X$ this test excludes all base points. A degree-one stable map has only one nonconstant component because $H$ is an ample line class. Any contracted tree attached to it would have to carry both marks by stability, mapping them to the same point. Thus over $U$ the domain is a smooth two-marked rational curve. Choosing homogeneous coordinates with the two marks at the endpoints and identifying the pullback line bundle with $\mathcal O(1)$ gives exactly the tuple above. The group of changes of these choices is the diagonal torus in $\mathrm{GL}_2$, whose two factors rescale the two endpoint lifts independently. Conversely the base point free tuples give the marked maps. This identification works in families by trivializing the two endpoint lines locally. In particular there is no extra automorphism factor.

The virtual cycle over $U$ is the localized top Chern class of this section on the total space of $V|_U$. To spell out the obstruction theory, first use maps to the free locus in the ambient weighted projective stack. Polynomial tuples modulo the two scalings give a smooth parameter space near the maps in question. The Euler sequence has $H^1=0$ on pullback since the coordinate summands are $\mathcal O(w_i)$. In the normal sequence for $X$ the pulled-back normal bundle is $\bigoplus_j\mathcal O(d_j)$, also with vanishing $H^1$. Thus the relative stable map complex from $R\pi_* f^*T_X$, with the domain automorphisms factored out, is represented by the tangent complex of the smooth parameter space mapping by the differential of all coefficients of the $F_j(U)$ into their coefficient bundle. This identification is induced by the differential of the defining sections, so gives the usual map to the cotangent complex on dualizing. The endpoint equations already cut the smooth base $X^2$ regularly, independently at the two ends. Removing this exact normal part leaves the internal coefficients above. This is the zero-locus description of the virtual class, as in [Behrend](https://arxiv.org/abs/alg-geom/9601011) and [Behrend–Fantechi](https://arxiv.org/abs/alg-geom/9601010).

## Pushing the internal equations

Compactify the internal coefficients by the weighted projective bundle stack
$$
 \pi:\mathcal P=\mathbb P_{X^2}\big(\mathbf 1_{(1)}\oplus
           \bigoplus_{i,\ 0<a<w_i}\mathcal O(w_i-a,a)_{(w_i)}\big)
       \longrightarrow X^2 .
$$
The subscripts are weights in the fiber quotient of nonzero vectors. Let $z$ denote the coordinate of weight one and $h=c_1(\mathcal O_{\mathcal P}(1))$. In the forms $U_i$ replace **both** endpoint coefficients by their multiples by $z^{w_i}$. Each internal equation for $j,a$ is now a section of
$\pi^*\mathcal O(d_j-a,a)\otimes\mathcal O_{\mathcal P}(d_j)$.
At $z=0$ a solution would give a nonzero tuple with two distinct base points, excluded above. Thus on $U$ the virtual pushforward can be computed by pushing the product of these first Chern classes. The same product gives a class everywhere, without any identification of moduli over the diagonal.

Write $R=\operatorname{rk}V$ and omit $\pi^*$ on classes. The nowhere vanishing tuple of fiber coordinates gives the relation
$$
 h\, Q(h)=0,\qquad
 Q(h)=\prod_{i,\ 0<a<w_i}\big(w_i h+(w_i-a)H_1+aH_2\big).
$$
Powers below $R$ push to zero and $\pi_*h^R=1/\prod_i w_i^{w_i-1}$ by the fiber degree. Thus $\pi_*Q(h)=1$. By cancellation of equal fractions, the product of the equation classes is precisely
$$
 \frac{D}{V_X}\,Q(h)\prod_{b\in\mathcal B}
       \big(h+(1-b)H_1+bH_2\big).
$$
The relation removes every term involving $h$ in the last product. This gives the ambient polynomial in the formula.

## The diagonal

The virtual dimension is $n-1+r$, giving codimension $m$ after the push to $X^2$. Chow localization shows that the difference from the ambient polynomial comes from $A^{m-n}(\Delta_X)$. For $r>1$ this group vanishes. For $r=1$ it is generated by the diagonal itself. On pushing to the second factor the stable map contribution vanishes by forgetting the first mark and the fundamental class axiom in positive degree. For this scalar calculation it suffices to test against a point on the second factor. The ambient polynomial contributes
$$
 (D/V_X)\,V_X\prod_b (1-b)=C.
$$
The diagonal contributes one. Hence its required coefficient is $-C$. This completes the argument.

In cohomology the ambient terms annihilate primitive middle classes by orthogonality to every power of $H$. The diagonal acts as the identity with the push-pull convention, including in odd degree.


## Independent surface check

[Hu–Ke–Li–Yang, Proposition 4.3 and Lemma 4.7](https://arxiv.org/pdf/1901.01748v1#page=16) give the exceptional curve classes and the corresponding primitive diagonal coefficients for del Pezzo surfaces. The [check](check.py) makes a comparison on the **whole Picard lattice**. For degrees $4,3,2,1$ it generates the Weyl orbit of one exceptional curve on the blowup of $\mathbb P^2$ in $5,6,7,8$ points. The resulting orbit sizes are $16,27,56,240$. Taking the outer product of each curve class with itself accounts for the two divisor insertions by the divisor axiom.

There is a useful trap at degree one. With this orbit alone the full matrix test failed, although the primitive eigenvalue was correct. Let $H=-K_X$ in this case. The discrepancy was $12H\otimes H$. A general degree-one surface also has rational anticanonical curves. Indeed start with a general pencil of plane cubics. The singular cubics in it are irreducible with a single ordinary node. The locus of cubics singular at a given point is cut out by three independent linear conditions, and the extra degenerate Hessian condition is proper there. Varying the point gives codimension at least two for the degeneracy in the full linear system. Reducible cubics likewise have codimension at least two. General generators meet transversely at the nine base points, so the singularities are away from them. Blowing up all nine points gives Euler number $3+9=12$ with smooth fibers of Euler number zero and nodal fibers of Euler number one. Blowing up just eight gives the desired anticanonical pencil. Each normalization is an immersion with normal line of degree $1-2=-1$, so contributes one. Adding these twelve terms gives agreement in every entry, including the ambient direction. This also illustrates why the polynomial description allows a singular image.
