# Projecting along one opposite pair

Proposed argument for independent review, 29 December 2026. This gives a real-parameter transfer for [GHIKLS, Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30) beyond the case of a projective bundle. It also exhibits an obstruction to using the same degeneration for every opposite pair.

Let $X$ be a smooth complex toric Fano variety of dimension $d+1\ge2$ with ray pair $e,-e$. Choose integral coordinates in which $e$ is the last basis vector. Write the other rays as $u_j=(b_j,h_j)$, and put
$$
 Q=\operatorname{conv}\{b_j\},\qquad
 P_z(y)=\sum_j a_j z^{h_j}y^{b_j},\qquad
 W_\epsilon=z+z^{-1}+\epsilon P_z(y).
$$
The coefficients $a_j$ are positive and $\epsilon\downarrow0$. Multiple lifts of a projected point retain separate labels. These are mirror coefficients for the real logarithm $\tau=\sum_j D_j\log(\epsilon a_j)$. The matrix in the characteristic polynomial below is quantum multiplication by $c_1(X)$ at this parameter.

## Statement

For a facet $F$ of $Q$ let $I_F$ consist of all labels over it. There are two possibilities.

* There are $d$ lifts. The projected vectors form a basis. Set $q_F=1$.
* There are $d+1$ lifts. Call such a facet special. The unique relation of the projections, normalized by $\sum c_j u_j=e$, has entries in $\{0,\pm1\}$ and $q_F$ entries of each nonzero sign. Set
$$
                  z_F=(-1)^{q_F}\prod_{j\in I_F} a_j^{-c_j}.
$$

Put $N=\sum_F q_F$, and let $f$ count special facets. Then
$$
      \dim H^*(X)=2N+f,\qquad
      \lim_{\epsilon\downarrow0}\det(\lambda-c_1(X)\star_\tau)
       =(\lambda^2-4)^N
           \prod_{F\ {\rm special}}(\lambda-z_F-z_F^{-1}).         \tag{1}
$$
The limit is coefficientwise, without a genericity hypothesis. The product is over **facets**, even if several give identical relations.

When $z_F\ne1$ for all special facets, the $N$ eigenvalues tending to $2$ have first-order terms the critical values of $P_1$, with local multiplicities. In particular:

1. If $q_F$ is odd at all special facets, and the positive minimum of $P_1$ is strictly rightmost among its critical points, then $X$ has a simple strictly rightmost positive minimum and the principal Gamma line at these real parameters for all sufficiently small $\epsilon$.
2. If some $q_F$ is even and its $z_F\ne1$, then the positive minimum is **not** rightmost for all sufficiently small $\epsilon$. This rules out the simultaneous SR and Gamma-line assertion on this path, by [GHIKLS, Theorems 7.5 and 7.7](https://arxiv.org/pdf/2405.16979v4#page=39).
3. If every facet of $Q$ is a simplex, $Q$ is a smooth Fano polytope. Every real SR Gamma parameter for its toric variety $Y$ gives such parameters for $X$. Here $P_1$ can realize any positive coefficients on $Y$, by splitting each among its lifts. One can iterate this rule as long as the successive projections are simplicial. The [list results](README.md) supply starting cases. No modulus assumption is needed and the map need not be a projective bundle.

In (1) a collision at $2$ can occur when an even relation is tuned to $z_F=1$. The first-order assertion does not cover that collision. The [tuned analysis](tuned.md) treats simplex and polygon faces, including a uniform varying-weight obstruction, and the [polynomial check](collision.md) decides every such projection through dimension five at equal horizontal weights. For instance use the three-axis line twist in the [opposite-ray calculation](paired.md), with $v+w=e_1+e_2+e_3$. Project along $e_1$. There is a square with relation $v+w-e_2-e_3=e_1$ before projection. Unless $a_v a_w=a_{e_2}a_{e_3}$ this path fails the rightmost test. At all coefficients one with $\epsilon=1$ the [direct proof](paired.md#2-uncoupled-factors) gives the Gamma line.

## 1. Geometry of the projection

Let $B$ be the convex hull of the original rays. Its polar in the convention used here consists of heights at most one on the rays. Each facet of $B$ is a lattice basis, so all polar vertices are integral. Their heights on $e$ are $0,1,-1$. The zero slice of the polar is the polar of $Q$. In particular zero is interior to $Q$.

The lifts of each projected facet form a face of $B$, exposed by a height vanishing on $e$. They are independent. Any $d$ whose projections are independent form a basis with $e$ by [Casagrande, Lemma 6](https://arxiv.org/pdf/math/0210348v1#page=7). Thus $d\le |I_F|\le d+1$ and every nonzero maximal minor of the projections has absolute value one. The facet height is integral. A lattice point in the interior of $Q$ must therefore be zero, by integrality and boundedness of the polytope. No $b_j$ is zero by primitivity and distinctness of the original rays. Every $b_j$ on a facet is a vertex of it, since a triangulation by projected vertices consists of unimodular simplices with the origin adjoined.

For $d+1$ lifts the lifts themselves form a lattice basis. The cofactor relation on the projections has entries $0,\pm1$, it lifts up to sign to $e$ by the determinant, and its entries sum to zero by the common height. This proves the description of $c$. In the simplicial case the only special facets come from a duplicated point. They have $q_F=1$. For general $F$ the normalized volume of the pyramid from zero over $F$ is $q_F$. Indeed if there is a relation one can triangulate by omitting in turn each index with $c_j=1$. A nonnegative combination of the $b_j$ can have its minimum coefficient on these indices subtracted along the relation, giving these cones with disjoint interiors. The bases are unimodular.

A special facet corresponds exactly to a vertex of the polar of $B$ at height zero on $e$. To count the remaining vertices take slices at heights $t$ just above zero. At a simple projected facet there is one vertex, determined by its $d$ equalities. At a special facet omit each label $i$ with $c_i=-1$. The remaining equalities determine a vertex since the projected vectors form a basis. The missing height is $1+t/c_i$, and these are precisely the valid omissions for $t>0$. A zero entry would leave dependent projected vectors. This exhausts the slice vertices since in a limit the $d$ independent active projections stay active. The count for $t<0$ agrees, using $c_i=1$. There are no vertex heights strictly between zero and either endpoint. The count up to the endpoint persists there because the polar is simple and the endpoint slice is a facet. Each endpoint vertex has exactly one edge leaving that facet. Hence there are $N$ vertices at each endpoint. The rank formula follows by the toric fixed-point count.

## 2. Compactness and possible limits

Perturb the log critical equations by a small vector $\delta$ in the complexified ray space. Write the monomial values as $m_j=\epsilon a_j z^{h_j}y^{b_j}$. The equations become
$$
             e(z-z^{-1})+\sum m_j u_j=\delta.                     \tag{2}
$$
For $\epsilon\to0$ and bounded $\delta$, **all monomial values stay bounded**, including $z,z^{-1}$. Otherwise take a sequence on which the largest modulus $M$ tends to infinity. Divide (2) by $M$ and take limits. There must be surviving horizontal terms. Divide the log moduli of the torus coordinates by $\log(M/\epsilon)$. These vectors are bounded since $B$ contains zero in its interior and their evaluations on all rays are bounded above. In a subsequential limit the surviving horizontal labels have height one and form part of a single face of $B$. They are independent. Therefore one vertical term also survives and $e$ belongs to the span of those horizontal labels.

Write $e=\sum l_j u_j$ on that support. An integral polar vertex containing the horizontal support as tight inequalities must take value zero on $e$. Otherwise a sign of $e$ lies on the same facet, contradicting independence. Thus $\sum l_j=0$. But each surviving horizontal log monomial before scaling equals $\log(M/\epsilon)+O(1)$, which gives $\log|z|=O(1)$, a contradiction. For fixed $\epsilon>0$ compactness over bounded $\delta$ follows even more directly, since every surviving ray would belong to one face of $B$.

Let now $\delta\to0$ as well. If the horizontal monomials all vanish in the limit, $z$ tends subsequentially to a sign. Otherwise the same supporting-height argument with scale $\log(1/\epsilon)$ puts all nonzero limiting horizontal terms over one facet of $Q$. Their projections are dependent by (2). A special facet is necessary, and the limiting vector is
$$
          m_j=(z^{-1}-z)c_j .
$$
In particular $z\ne\pm1$. The exact torus identity is
$$
             z=\prod_{c_j\ne0}(m_j/a_j)^{c_j},
$$
since $\sum c_j=0$. Hence $z=z_F$ and $\sum m_j=0$ in the limit. These are all possible limits of $(z,m)$, a finite set including the two sign points.

## 3. Counting the escaping solutions

First take nonzero complex $a_j$ with $z_F\ne\pm1$ for every special facet. The compactness and limit arguments apply unchanged. Isolate the finite set of limiting $(z,m)$ in disjoint small balls, including separation of different supports. A ball at a nonzero horizontal limit is indexed by the relation $c$, extended by zero outside its support. Different facets can give the same $c$.

For all sufficiently small $\epsilon>0$ the count in each ball at $\delta=0$, with local multiplicities, is the same as at a fixed sufficiently small generic $\delta$. Indeed the preceding sequential argument excludes solutions on or outside the ball boundaries (outside the union) uniformly for both parameters sufficiently small. For fixed $\epsilon$ the solutions remain in a compact subset of the torus along the perturbation, by the fixed-parameter bound and the spanning of the ray lattice. They are isolated, since a compact analytic subset of a torus is finite. Local multiplicity is conserved by holomorphic perturbation, equivalently by the local mapping degree on small spheres around isolated zeros. This gives constancy along the segment, without uniform transversality.

Fix one nonzero ball. Choose $\delta$ so its projection avoids every proper subspace spanned by projected rays. In the limit $\epsilon\to0$ the nonzero horizontal terms project to a spanning set on a facet and include the specified support of $c$. This is possible only for a special facet containing this circuit, with **all** of its lifts present. Indeed the support is dependent, so at least $d+1$ labels are needed.

For such a facet use its lifts as basis, and write $\delta=\sum_{j\in I_F}\delta_j u_j$. At zero the equations in its monomial coordinates are
$$
     m_j=\delta_j+(z^{-1}-z)c_j,\qquad
     z=\prod_{c_j\ne0}(m_j/a_j)^{c_j}.                            \tag{3}
$$
There is exactly one solution in the indicated neighborhood for small generic $\delta$. At $\delta=0$ the right side after substitution is the constant $z_F$ near the limiting $z$, so the scalar root is simple. Shrink the neighborhoods if needed. Terms with $c_j=0$ now have nonzero values by the generic choice of $\delta$. For $\epsilon>0$ the facet monomial coordinates give an isomorphism of tori. For every other horizontal label with $u_l=\sum_{j\in I_F}L_j u_j$ its monomial in these coordinates is
$$
                a_l\epsilon^{1-\sum L_j}
                         \prod_{j\in I_F}(m_j/a_j)^{L_j}.
$$
The exponent of $\epsilon$ is strictly positive, since the lifted facet has a supporting height zero on $e$. The implicit function theorem therefore gives one simple solution approaching (3). Compactness and the complete list of limits exclude any further solutions in the ball. Returning to $\delta=0$ gives exactly one multiplicity per incident special facet as claimed.

The remaining $2N$ terms divide equally between $z\to1$ and $z\to-1$. Indeed the counts are locally constant in the complex coefficients away from the finitely many hypersurfaces $z_F=\pm1$, by the same compactness and separation argument. This complement in the complex coefficient torus is path connected. Replacing $a_j$ by $(-1)^{h_j+1}a_j$ sends the potential to $-W_\epsilon(y,-z)$ and exchanges the two counts.

The toric Jacobian description of quantum multiplication, as in [the list calculation](README.md#mathematical-reduction), gives one characteristic factor for each critical value with its local multiplicity. This proves (1) generically. Its coefficients before taking the limit are Laurent polynomials in the monomial coefficients and $\epsilon$ by the exact toric reductions. Negative powers of $\epsilon$ vanish identically, since their coefficients vanish on the dense open set just considered. Thus (1) holds at every nonzero choice of coefficients.

## 4. The first-order test

Assume $z_F\ne1$ for all special facets. A critical point with value tending to two must have $z\to1$ and $m\to0$ by §2. Its $y$ stays in a compact subset of the horizontal torus. Otherwise divide the horizontal equations of $P_z$ by the largest modulus among its monomials, which tends to infinity because zero is interior to $Q$. The surviving terms again give a dependence on a projected facet. They are proportional to $c$, so taking the product with exponents $c_j$ forces $z_F=1$, a contradiction. In particular the log critical points of $P_1$ are isolated, by the same argument at $z=1$.

Near these points solve the vertical equation for $z=1+O(\epsilon)$ by the implicit function theorem. The remaining equations after division by $\epsilon$ are a holomorphic perturbation of the log critical equations of $P_1$. Local multiplicity is conserved, and along any branch with $y\to y_0$ one has
$$
                  W_\epsilon=2+\epsilon P_1(y_0)+o(\epsilon).
$$
Conversely every such critical point contributes its full multiplicity. This proves the splitting assertion, including for multiple critical points. The positive point continues uniquely by its positive log Hessian.

For positive coefficients a negative $z_F$ gives limit at most $-2$, and a positive $z_F\ne1$ gives limit strictly above two. This proves the first two tests. In the simplicial case all projected points are primitive vertices, each facet basis is unimodular, and the only special relations have one entry of each sign. The [toric positive-thimble criterion](https://arxiv.org/pdf/2405.16979v4#page=39) identifies the positive rightmost minimum with the Gamma line, giving the third test.

## 5. Matrix test

An independent way to evaluate the polynomial at $\epsilon=0$ uses $E=\sum_j D_j$, with the two vertical labels omitted. This divisor is nef. On a maximal cone over a height-zero vertex of the polar use its original supporting height. On a cone containing a vertical ray, follow the edge of the polar leaving the endpoint facet to its intersection with the zero slice. It stays in all the other facet hyperplanes defining that vertex. This gives the required height one on the horizontal generators of the cone, zero on the vertical ray, at most one on all horizontal rays and zero on both vertical rays. These are the support inequalities for $E$.

Consequently a reduction of a nonface monomial to an equal exponent in a cone has nonnegative difference in total $E$-weight, which is exactly its power of $\epsilon$. At zero one can discard a term with positive weight difference. The [matrix implementation](shelling.py) checks the nef inequalities and every such difference directly. The [test](projection.py) takes $a_j=j+2$ in the original zero-based order, takes both vertical coefficients one, compares two exact reductions of the boundary matrix, and checks its full characteristic polynomial against (1). Here the relations $c$ are read in the original facet bases. These checks support the proof and are not needed in the argument.

With the input folder of the [list instructions](README.md#completeness-and-reproduction) run the following for the [transcript](projection.log).

~~~sh
python projection.py "$folder" 3 4 5 6
~~~
