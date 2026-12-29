# Comparing curve counts through a homogeneous space of frames

This is the geometric input to the [small-parameter result](README.md). It extends the embedding argument in [the flag draft, Section 10](../flag-fibrations/main.tex) to a principal bundle which need not come from a product of general linear groups.

Write $F=G/P$ with $G$ adjoint semisimple, $E\to Y$ an algebraic principal $G$-bundle, $X=E\times_G F$ and $p:X\to Y$. All varieties are over $\mathbb C$, with $X,Y$ smooth projective. Use homogeneous classes in $H_G^*(F,\mathbb Q)=H^*(BP,\mathbb Q)$ as fiber lifts. They map onto $H^*(F)$ by evenness over $BG$ and can be taken algebraic, by the rational characteristic-class description for a Levi. In particular Weyl averages of powers of weights span the invariant polynomials, and orbit sums of characters are virtual characters. The character lattice has full rank even for the adjoint group. Every divisor has a unique such lift over $\mathbb Q$, since $H^2(BG)=0$.

Use genus zero, $n\ge 3$ ordered marks, a fixed base class $\beta$ and a fixed vector $a$ of degrees of the lifted divisors, in coordinates dual to simple fiber curves. Degrees can be fractional. Take the union of all lift components with these data, and let
$$
 r:M_X(\beta,a)\longrightarrow M_Y(\beta)
$$
be projection and stabilization on Kontsevich spaces. Write $c_R=c_1(T_{X/Y})$ and
$D=\dim F+\langle c_R,a\rangle$ for the difference of virtual dimensions. Here $c_R$ is the canonical lift of $c_1(F)$. For any product $\eta$ of the lifted evaluation classes, of total complex codimension $e$, we claim
$$
 r_*(\eta\cap [M_X]^{\rm vir})=
 \begin{cases}
  0 & e<D,\\
  b_\eta [M_Y]^{\rm vir} & e=D .
 \end{cases} \tag{1}
$$
The scalar in (1) is allowed to be **locally constant** on $M_Y$. All cycles are rational. The point is to have this statement before imposing any base conditions.

## A universal diagram

Choose a faithful finite-dimensional representation $V$ of $G$ containing a trivial summand. The action of $H=G\times\mathbb G_m$ on $V$ by $(g,z)\mapsto z^{-1}g$ is faithful. Choose a very ample $A$ on $Y$ so that $(E\times_G V)^*\otimes A$ is globally generated. Choose a subbundle embedding
$$
 (E\times_G V)\otimes A^{-1}\ \hookrightarrow\ \mathcal O_Y^N .
$$
It gives an $H$-equivariant map of the product of $E$ and the frame bundle of $A$ to $U=\operatorname{Inj}(V,\mathbb C^N)$, where frames carry the right precomposition action. Consequently we have a Cartesian diagram
$$
 \begin{matrix}
 X &\hookrightarrow& Z'=(U\times_H F)\times\mathbb P^B\\
 \downarrow && \downarrow q\\
 Y &\overset{i}{\hookrightarrow}& Z=(U/H)\times\mathbb P^B .
 \end{matrix}
$$
Use any auxiliary projective embedding in the last coordinate, increasing $B$ when needed. The bottom immersion is closed by the graph description. The pullback of $U$ along $Y\to U/H$ recovers exactly the given product torsor.

Both ambient targets are smooth quasi-projective homogeneous spaces. Indeed $\mathrm{GL}_N$ acts transitively on $U$ and both quotients are quotients of this group by closed subgroups, using $U\times_H F=U/(P\times\mathbb G_m)$. The frame torsor description follows also by taking the ordinary frame bundle over the Grassmannian and reducing its structure group. The morphism $q$ is smooth projective since a positive power of the relative anticanonical class embeds the fiber equivariantly in projective space. In particular both tangent bundles are globally generated. It is unnecessary to compactify either target in a way that preserves convexity.

Fix the projected ambient class $i_*\beta$ and the same lifted degrees $a$. The moduli stacks on these two targets are smooth of expected dimension, by $H^1(C,u^*T)=0$ on every rational tree. The maps to the stack of prestable curves are smooth by the same vanishing. Smooth domains are therefore dense on each component. All spaces used have finite type. For example choose projective completions with very ample degrees fixed. On $Z'$ such a degree can be taken to be a multiple of the relative anticanonical degree plus a pullback degree by relative projective embedding and twisting on $Z$. Equivalently, use the fixed base degree and the fixed degree of a relative very ample line in the relative stable-map construction. Empty degree spaces give the zero cycle.

The projection on stable maps $\bar q:M_{Z'}\to M_Z$ is proper. Here is one way to see it. Embed $Z'$ as a closed subscheme of $Z\times\mathbb P^C$ by the graph over $Z$ of a projective immersion, which is closed over $Z$ by properness of $q$. One can use the relatively very ample system twisted by a high power of an ample bundle on $Z$. Take the closure over a projective completion of $Z$. Stable maps to that projective closure in fixed bidegree project properly to the base stable maps. On the open where the latter land in $Z$, the entire unstabilized projection lands there too, so the original map lands in $Z'$. Degrees of the other lifted divisors select open and closed pieces. This also proves boundedness using a finite union of curve classes of prescribed ample degree.

## Virtual pullback

The induced square of stable maps is Cartesian with the union convention above. The map on the original domain factors through $Y$ after projection because its stabilization does, so it factors through the indicated fiber product. This works in families. The normal bundle of the upper embedding is pulled back from $N_{Y/Z}$, globally generated as a quotient of $i^*TZ$. The relative obstruction theory of either horizontal embedding is given by the bundle of sections of the corresponding normal bundle, in obstruction degree. Its $H^1$ vanishes on every source. Pullback by the contraction of unstable components identifies the derived sections, since a contraction of genus-zero trees has derived pushforward of the structure sheaf equal to the structure sheaf. This applies also when contracted components carry markings.

More precisely, the morphism from the relative conormal theory is compatible with this identification. Over a square-zero extension the normal obstruction is the pullback of the ideal of the embedded target modulo its square. The upper ideal is pulled back along $q$, and the projected map on the source is the stabilized map composed with contraction. Thus the normal sections correspond, also on the first infinitesimal neighborhoods defining the maps of cones. For either embedding the triangle with the ordinary mapping obstruction theories is the normal triangle over prestable curves, since the horizontal maps leave the source unchanged.

These are the ingredients of [Manolache, Proposition 5.4 and the argument of Proposition 5.22](https://arxiv.org/pdf/0805.2065v2#page=35). The projectivity of the ambient targets in that proposition is replaced here by the explicit construction of finite-type open substacks, relative properness and the bundle comparison just given. The actual pushforward and virtual-class identities use [Theorem 4.1(i),(iii) and Corollary 4.9](https://arxiv.org/pdf/0805.2065v2#page=23). The stacks are Deligne–Mumford with quotient stratifications, as for the projective stable-map stacks containing them as opens, and the embedding theory uses an ordinary bundle. Consequently
$$
 r_*(\eta\cap[M_X]^{\rm vir})
    =\bar i^!\bar q_*(\eta'\cap[M_{Z'}]),\qquad
 \bar i^![M_Z]=[M_Y]^{\rm vir}.
$$
Here $\eta'$ consists of the same universal characteristic classes, so the operational insertions commute with pullback. A cycle of dimension greater than $\dim M_Z$ vanishes, and a cycle of that dimension is a scalar on each smooth component. This gives (1). No irreducibility of a mapping space to $Y$ is used.

## The coefficient for two fiber conditions

Suppose $\beta\ne0$ and $e=D$, with just two fiber conditions, given in the Schubert bases (the identity may occur). On any component of $M_Z$ choose a general smooth-domain map $g$ with the two marked positions identified with $0,\infty$. This is possible since the auxiliary projective degree is positive. The coefficient is the two-point section invariant of $g^*Z'\to\mathbb P^1$ in relative degrees $a$, with the prescribed classes supported in the two fibers. Here are two checks.

1. Enlarge $B$ at the outset to be at least the auxiliary degree. On the smooth-domain locus one can vary the map to $\mathbb P^B$ freely, fixing the other factor and the marked source. Degree-$b$ morphisms to $\mathbb P^B$ form an irreducible open in a projective space and a general one for $B\ge b\ge1$ embeds. Thus one may take $g$ a closed embedding. Repeat the same pullback along $g$ in base degree one. The base stack of degree-one maps to $\mathbb P^1$ is irreducible and maps into the chosen component. The integral of $n$ distinct point conditions is one. Remove all but the two endpoint conditions by the divisor equation in section degree. This computes the asserted coefficient even if some lifts are obstructed on this particular ruled space.
2. For general $g$ the coefficient is nonnegative. The source and target of $\bar q$ are smooth of the expected dimensions. Over general $g$ only dominant components contribute. The open smooth-domain lifts are smooth of relative dimension $D$ by generic smoothness. The boundary of the ambient source has smaller dimension, hence over general $g$ its fiber has dimension at most $D-1$. These statements apply componentwise using a smooth atlas. On this fiber only the restrictions of the two classes to $F$ matter. Independent general Schubert translates at the endpoints avoid the boundary and meet transversally on the smooth open by Kleiman transversality, stratifying the Schubert subvarieties. This computes the degree by properness and the projection formula. In particular nothing about positivity of virtual counts over the original $Y$ is assumed.

For fixed endpoint classes the relative anticanonical degree is fixed. Only finitely many relative degree vectors are possible, by the ample degree bound in the ambient construction. Thus the same general $g$ works for all needed pairs and degrees simultaneously. The ambient pushforward uses **all** lifts of given degrees. Even if some do not occur for a particular $Y$, (1) applies to the empty inverse image as well.

## Why the leading character is one at every positive parameter

Let $v$ be any real divisor logarithm on $F$, lifted by $G$-equivariance. Evaluate the fiber quantum ring at $\exp v$. The pullback principal $G$-bundle on $\mathbb P^1$ is given by a cocharacter $\kappa$ of a maximal torus, by Grothendieck's theorem. Let $U_\kappa$ denote the two-point operator with the actual weight $\exp\langle v,a\rangle$ on each section, using the fiber pairing. Use one clutching convention throughout.

The [shift operator formula of Iritani, Definition 3.9, Corollaries 3.15–3.16 and Definition 3.17](https://arxiv.org/pdf/1411.6840v2#page=8) gives
$$
 [U_\kappa,c_1(F)\star]=0,\qquad
 U_\kappa U_\lambda=U_{\kappa+\lambda}.
$$
Indeed take the nonequivariant and $z=0$ limits with zero bulk. Semi-negativity is automatic for projective $F$. The minimal-section convention first subtracts the degree of $\sigma_{\min}(\kappa)$. Our operator multiplies back its weight. The extra exponent in the composition rule is the degree of
$\sigma_{\min}(\kappa+\lambda)-\sigma_{\min}(\kappa)\#\sigma_{\min}(\lambda)$.
Pairing the lifted divisor with the glued class adds its two degrees, by restriction of the associated divisor on the bundle over $\mathbb P^1\times\mathbb P^1$ used in the proof of Corollary 3.16. This cancels the entire monomial. It is essential to use the equivariant lift here.

Weyl conjugation leaves the operator unchanged because the lift is $G$-equivariant and $G$ is connected. Thus
$$
 U_\kappa^{|W|}=U_{\sum_{w\in W} w\kappa}=U_0=1
$$
by semisimplicity of the group. On the simple positive eigenline of $c_1(F)\star$, the nonnegative matrix from the general $g$ acts by a positive real root of unity. This proves the assertion. Irreducibility of the nonnegative fiber Chevalley matrix follows at one from [Cheong–Li](https://arxiv.org/pdf/1412.2475v5) and at positive values by the unchanged support. Products have the same property, using the sum of the factor operators.

In using (1) with a pure fiber marking and otherwise only base and endpoint insertions, the saturated coefficient is locally constant. At $\beta\ne0$ it descends on forgetting that marking, since the forgetful map is proper surjective with connected fibers (the universal curve). The fundamental class axiom on the base therefore still kills the term. With $\beta=0$ the fiber bundle of vertical maps gives the usual fiber theory directly.
