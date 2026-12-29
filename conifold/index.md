# Why the support gcd is the Fano index

This is a marked-point adaptation of [Hu–Wu, Proposition 2.2, Lemma 3.1 and equation (4)](https://arxiv.org/pdf/2612.11775v1#page=3), using the sphere families of [Du–Guo–Xie, Proposition 3.5](https://arxiv.org/pdf/2609.11883v1). We give the argument because generation by arbitrary rational curves alone would leave a step between those curves and the covering curves needed for the period. We only require the first Chern number of a sphere. We do not require the general integral Hodge conjecture.

Let $X$ be a smooth positive-dimensional complex Fano manifold and $r$ its Fano index. Let $S$ be the set of anticanonical degrees of nonconstant maps from the projective line belonging to covering families. Then
$$
 \gcd S=r.
$$
By the [weighted cycle formula](period.md#boundary-cycles), this is the support gcd for the scalar quantum period.

## A sphere of Chern number $r$

Fano manifolds are rationally connected by [Kollár–Miyaoka–Mori](https://doi.org/10.4310/jdg/1214453188), and topologically simply connected by [Kollár, Proposition 2.3](https://arxiv.org/pdf/math/0003138v1#page=4). Kodaira vanishing and the exponential sequence give $\operatorname{Pic}X=H^2(X,\mathbb Z)$. Universal coefficients identify this group with $\operatorname{Hom}(H_2(X,\mathbb Z),\mathbb Z)$. Thus the image of $c_1(TX)$ is precisely $r\mathbb Z$. Choose a class of pairing $r$ and a smooth representative $s:\Sigma=\mathbb P^1\to X$ by the based Hurewicz theorem and smooth approximation. Fix $p\in\Sigma$ and prescribe $s(p)=y$ at a very general point of $X$.

Here $y$ can be chosen so that **every** nonconstant holomorphic sphere through it belongs to a covering family. Indeed holomorphic spheres are algebraic by projectivity. For each degree the Hom scheme is of finite type. Exclude the closures of the images of all nondominant evaluation components, over the countably many degrees, at a fixed source point. Reparametrization allows any preimage of $y$.

The smooth complex bundle $s^*TX$ is isomorphic to
$$
 V=\mathcal O_{\mathbb P^1}(r)\oplus\mathcal O_{\mathbb P^1}^{\oplus(\dim X-1)}
$$
by the classification of complex vector bundles on a two-sphere. Its chosen holomorphic structure has $H^1(V)=0$ and $H^0(V)\to V_p$ surjective.

## Keeping a point during holomorphic replacement

We explain the estimates to specify exactly the extra interpolation condition. The construction below follows the compact disk replacement of Hu–Wu and the local reconstruction of Du–Guo–Xie. At each center and for each tangent vector, including zero, we have a holomorphic family
$$
 g(w;x,b),\qquad w\in\mathbb P^1,\quad g(0;x,b)=x,\quad
 \partial_w g(0;x,b)=b
$$
for $(x,b)$ in a neighborhood of the chosen jet. Indeed [Kollár, Definition–Theorem 2.1(5)](https://arxiv.org/pdf/math/0003138v1#page=4) realizes the jet by a map with $H^1(g^*TX(-2[0]))=0$. Restriction to the length-two subscheme is then a submersion admitting a local holomorphic section. In particular each nonconstant inserted sphere belongs to a covering family. Its class stays fixed on a connected small parameter ball while evaluation at zero varies in an analytic open subset of $X$.

Choose a smooth local addition $\Phi(z,q)$ on a fixed neighborhood of the zero section of $V$, holomorphic in the fiber variable $q$, with $\Phi(z,0)=s(z)$ and invertible fiber derivative there. For instance identify $V$ smoothly with $s^*TX$, take a finite family of target charts over a source cover with a subordinate smooth partition of unity, and in succession translate in the charts by the chart derivative at $s(z)$ of the given vector times the partition weight. Omit a chart off its support. On a small uniform disk bundle these operations are defined and the fiber derivative at zero is the sum of the partition weights times the given identification. In local holomorphic frames a sufficient equation for $z\mapsto\Phi(z,v(z))$ to be holomorphic is
$$
 \bar\partial_V v+A_0(z,v)=0,\qquad
 A_0=(D_q\Phi)^{-1}\bar\partial_z\Phi
$$
where the base derivative keeps $q$ fixed. This transforms as a $V$-valued $(0,1)$-form since the frame changes are holomorphic.

In a centered source coordinate $\zeta$ and target coordinates the first-order expansion is
$$
 \Phi=m(q)+a(q)\zeta+b(q)\bar\zeta+O(|\zeta|^2).
$$
Choose $0<\theta<1/4$, $0<\sigma\le\theta$ and $h=\theta\sigma$. On the disk of radius $\sigma-h$ replace the addition by
$$
 H(\zeta,q)=g(\sigma^2/\zeta, m(q)+a(q)\zeta,b(q)).
$$
Here the point and tangent are interpreted in the same chart. This is jointly holomorphic, using $w^{-1}=\zeta/\sigma^2$ near zero. On the annulus between radii $\sigma-h$ and $\sigma+h$ interpolate in a convex target chart by a radial cutoff equal to one on the inner collar and zero on the outer collar. All estimates can be made uniform for the centers by using compact subcharts in a finite cover, shrinking the fiber radius and jet neighborhoods beforehand.

On the annulus the difference $H-\Phi$ equals $b(q)(\sigma^2/\zeta-\bar\zeta)+O(\sigma^2)=O(h)$. The same bound holds for its fiber derivative on a smaller fixed disk bundle by Cauchy estimates. Thus the interpolated fiber derivative remains uniformly invertible. The cutoff derivative is $O(1/h)$, so the antiholomorphic base derivative stays bounded. The corresponding coefficient $A_\theta$ is bounded together with its first fiber derivative, again by holomorphy in $q$. On the cores take $A_\theta=0$, since the replacement is jointly holomorphic. No invertibility on the cores is used. Outside the larger disks keep $A_0$.

Use finitely many disjoint outer disks with closures avoiding $p$, leaving area less than $\theta$ uncovered. This follows by a Vitali selection in finitely many disjoint chart interiors up to measure zero, using arbitrarily small disks, then truncating and shrinking slightly. Excluding one point does not affect the area argument. The sum of the squared radii is bounded and each annular area is $O(\theta\sigma^2)$. Consequently the support of $A_\theta$ has area $O(\theta)$. Write $\Phi_\theta$ for the replacement.

The marked-point modification is as follows. Let $Q:L^4\to W^{1,4}$ be a bounded right inverse of $\bar\partial_V$ on $V$-valued $(0,1)$-forms, available by $H^1(V)=0$ and elliptic estimates. Let $E:V_p\to H^0(V)$ be a linear splitting of evaluation. Set
$$
 Q_p=Q-E\operatorname{ev}_p Q.
$$
This is still a bounded right inverse by Sobolev embedding, and its values vanish at $p$. On a fixed sufficiently small closed ball of continuous sections the map
$$
 v\longmapsto -Q_p A_\theta(\cdot,v(\cdot))
$$
has supremum bound and Lipschitz constant $O(\theta^{1/4})$. This uses the uniform fiber derivative bound and the area estimate. For small $\theta$ its fixed point belongs to $W^{1,4}$, has $v(p)=0$, and gives a holomorphic map $f(z)=\Phi_\theta(z,v(z))$ through $y$. Indeed the chain rule gives the weak Cauchy–Riemann equation in target charts, which implies holomorphicity. The homotopy using $tv$ for $0\le t\le1$ joins $f$ to $\Phi_\theta(\cdot,0)$.

## The degrees

For each disk the difference from $s$ at fiber value zero is the class of the inserted sphere $g_i(w)=g(w;m(0),b(0))$ with positive complex orientation. To check this, pass to homology relative to the contractible target ball containing the original disk and the replacement annulus. In the core map replace $a(0)\zeta$ by $t a(0)\zeta$ down to $t=0$. The boundary stays in that ball since $|\sigma^2/\zeta|<2\sigma$ there. The reciprocal coordinate carries the core biholomorphically to an exterior disk, and the complementary disk has image in the same ball under $g_i$. Thus the relative class is the sphere class and the map from absolute to relative second homology is an isomorphism. Adding the disjoint replacements gives
$$
 \deg_{-K_X} f=r+\sum_i\deg_{-K_X}g_i .
$$
Each inserted degree is zero or in $S$. The left side is positive by ampleness and belongs to $S$ since $f$ goes through $y$. Hence $\gcd S$ divides $r$. Conversely $r$ divides every curve degree. This proves the assertion.
