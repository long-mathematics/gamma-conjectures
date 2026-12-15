---
title: "A proposed recursion for Hu’s special correlator"
subtitle: "Genus zero on even-dimensional intersections of two quadrics"
date: "15 December 2026 · Research draft for independent review"
geometry: margin=1in
fontsize: 11pt
header-includes:
  - \setlength{\emergencystretch}{3em}
---

## 1. Statement and strategy

Let $X_n\subset\mathbb P^{2n+2}$ be a smooth intersection of two quadrics over $\mathbb C$. Use the marking in [Hu, Section 7.1, Lemmas 7.5–7.6]. The ordinary primitive middle lattice is $D_m$ with pairing $(-1)^n$ times the dot product, where $m=2n+3$. Write $\varepsilon_i$ for the real coordinate vectors, so that a chosen $n$-plane has class
$$
 [\Pi]=H^n/4+\tfrac12\sum_{i=1}^m\varepsilon_i .
$$
We sum over curve classes of fixed hyperplane degree when necessary. All dimensions and codimensions below are complex.

**Proposed theorem (Hu, Conjecture 1.5).** With this orientation,
$$
 C_n:=\langle\varepsilon_1,\ldots,\varepsilon_m\rangle^{X_n}_{0,m,n}
 =(-1)^n/2 .
$$

Hu calculated $C_2$. Gubarevich [Gu] analyzes a degeneration to two quadrics and gets zero in a different orthogonal basis. Remark 1.2 there explains the zero permanent. Version 2 of [Gu] also announces a separate paper with D. Zvonkine on the conjecture, listed there as in preparation. Priority and overlap require a fresh check before circulation. The key choice here is to repeat one ruling difference twice. This gives a factor of two. A second degeneration and ordinary virtual localization then lower the dimension.

The prediction is a consequence of three identities. In the notation below they are
$$
 2C_n=A_n J_n,\qquad A_n=2(-1)^{n-1},
 \qquad J_n=(-1)^n C_{n-1} .
$$
For the base case use the divisor equation on the degree-four del Pezzo surface. The sixteen lines have primitive coordinates given by the even sign changes of $(1/2,\ldots,1/2)$, each occurs with multiplicity one, and the primitive pairing is negative. Thus $C_1=-16/32$. Alternatively start with [Hu, Theorem 1.6] and take $n\ge3$ throughout.

## 2. Specialization with the orientation retained

Use the degeneration of [MP, Section 0.5.4] and [Gu, Sections 2–4]. Take $q=0$, $xy=tg$ for general quadrics $q,g$ and linear forms $x,y$. The small resolution gives
$$
 Q_1\ \cup_D\ Y,\qquad Y=\operatorname{Bl}_Z Q_2,
 \qquad Z=D\cap\{g=0\}\cong X_{n-1}.
$$
Here $Q_1,Q_2$ denote the smooth hyperplane quadrics in $q=0$ with $x=0,y=0$, respectively, and $D$ is their common odd quadric of dimension $2n-1$. Choose the resolution with the blowup on the second side. Locally one chart has $g=xh,\ y=th$. Denote the proper transform of $D$ by $D'$ on $Y$. It is isomorphic to $D$ and has normal bundle $\mathcal O_D(-1)$. Write $j:E\hookrightarrow Y$, $p:E\to Z$ for the exceptional divisor. 

Take classes on the central fiber specified by pairs of restrictions
$$
 \alpha=(R_1,0),\qquad \eta=(0,R_2),\qquad
 L(w)=(0,j_*p^*w)
$$
where $R_i$ is the difference of the two maximal ruling classes, pulled back on the second side, and $w$ is primitive on $Z$. The restrictions to the seam vanish. Indeed the two rulings restrict equally and the pushforward of a primitive class to $D$ is zero by testing against hyperplane powers. Mayer–Vietoris and retraction of the family over a small disc to its central fiber give lifts, integral for integral inputs. On a nearby fiber the pairing is the sum of the two pairings, by specialization of the fundamental class. All these lifts are primitive. The two ruling differences are orthogonal roots and $L$ reverses the Poincaré pairing on its summand by the exceptional divisor formula. Thus $L$ preserves the Euclidean form of the two markings.

Here is the sign check. Two orthogonal roots in $D_m$ either use the same two indices or disjoint pairs. In the latter case the orthogonal root system is $A_1+A_1+D_{m-4}$, which cannot contain the irreducible rank $m-2$ root system $L(D_{m-2})$. Hence they use the same pair. On the remaining coordinates $L(D_{m-2})$ is the entire $D_{m-2}$ by determinant four. Its coordinate frames differ by signed permutations, as seen from the shortest vectors in the dual lattice, since $m-2\ge5$. Put $f_i=L(\varepsilon_i^Z)$ for $1\le i\le m-2$ and choose $f_{m-1},f_m$ on the last pair with $\alpha=f_{m-1}+f_m$.

To see that the overall signed permutation is even, glue a ruling plane class on $Q_1$ to $j_*p^*[T]$ on $Y$, where $T$ is the marked $(n-1)$-plane on $Z$. They restrict to the same integral class on $D$, that of an $(n-1)$-plane. The resulting integral middle class on the smoothing has degree one. Its primitive projection is
$$
 \tfrac12\sum_{i\le m-2} f_i\ \pm\ \tfrac12\alpha .
$$
In fact pairing with the $f_i$ gives the first summand, pairing with $\eta$ gives zero, and the ruling plane pairs with $R_1$ by $\pm1$. Any integral class of degree one differs from $[\Pi]$ by an integral primitive class. Therefore the two half-sums agree modulo $D_m$. The last two signs change together, proving the required parity.

By the even sign changes in monodromy, a nonzero tensor entry of length $m$ in coordinate vectors must use each label once. All multiplicities must have the same parity, and $m$ is odd. Thus on the smoothing
$$
 \langle\alpha,\alpha,f_1,\ldots,f_{m-2}\rangle_{0,m,n}=2 C_n . \tag{1}
$$

## 3. The quadric factor

Apply the degeneration formula [Li] to (1). Every $Q_1$ vertex has degree $d$ equal to its total contact, with $l\ge1$ contacts, and $p\le2$ ordinary $\alpha$ insertions. The marks on the other side force both sides to occur. Its virtual dimension is
$$
 (2n-3)+(2n-1)d+l+p .
$$
The insertions can supply at most $np+(2n-1)l$. Hence
$$
 (2n-3)-(n-1)p+(2n-1)(d-l)+l\le0.
$$
This forces $p=2$ and $d=l=1$. The relative class is a point of $D$. There is a single vertex on each side, one simple contact, and no combinatorial coefficient. We obtain $2C_n=A_nJ_n$, where
$$
 A_n=\langle R_1,R_1\mid [\mathrm{pt}]_D\rangle^{(Q_1,D)}_{1},
 \qquad
 J_n=\langle j_*p^*\varepsilon_1^Z,\ldots,j_*p^*\varepsilon_{m-2}^Z
 \mid 1\rangle^{(Y,D')}_{H\cdot\beta=n-1,\ D'\cdot\beta=1}.
$$
Here the subscript $1$ on $A_n$ is the curve degree.

For the simple contact, stabilization pushes the relative virtual cycle to the ordinary degree-one cycle with third evaluation constrained to $D$. Indeed that inverse image is irreducible of the expected dimension. It is the compactification over the incidence variety of a point of $D$ on a line of $Q_1$, with two further ordered points on the line. The fibers compactifying the positions have the distinct-point locus dense. Over the general transverse locus the relative map is unique and unobstructed, so the top-dimensional coefficient is one. The relative point class therefore gives the ordinary point constraint.

Lines through a general point of $Q_1$ are parametrized by the quadric of directions $Q^{2n-2}$. For an $n$-plane avoiding the point, lines also meeting that plane form a maximal $(n-1)$-plane of directions, obtained by intersecting the plane with the tangent hyperplane and projecting. The two families give opposite rulings. Indeed a maximal isotropic subspace in the quotient by the point lifts to a maximal isotropic space through the point meeting the given space in codimension one, which switches families. The difference thus projects to a ruling difference up to sign. Its square on $Q^{2n-2}$ is $2(-1)^{n-1}$. This proves the formula for $A_n$.

## 4. Two uses of the normal cone

We reduce $J_n$ to an absolute invariant so that ordinary virtual localization suffices.

**Cap calculation.** Suppose a copy of the odd quadric $D$ of Section 2 in a smooth $2n$-fold has normal bundle $\mathcal O_D(-1)$, all primary insertions restrict to zero on $D$, and the curve has intersection $c=0$ or $1$ with $D$. Assume at least one insertion. Degenerate the absolute invariant to the normal cone of $D$. All insertions, lifted by pullback, are on the original side. The cap is the completion of $\mathcal O_D(-1)$, with gluing section $S$ of normal degree $+1$. If its total base degree is $b$ and its total contact is $a$, then $a=b+c$ by restricting the original divisor (the class on the cap is $-H$). Its first Chern class is $(2n-2)H+2S$. For $k$ connected cap components and $l$ contact markings, the excess of relative virtual dimension over the dimension of $D^l$ is
$$
 k(2n-3)+(2n-2)b+a-(2n-2)l
 \ \ge\ (k-c)(2n-3)+b .
$$
Here $l\le a$. A nonempty cap is impossible for $c=0$. For $c=1$ only one vertical fiber with one simple contact can occur. Its evaluation class is the fundamental class of $D$ with coefficient one, by the degree-one fiber map. Thus the absolute invariant agrees with the relative invariant with empty profile or one simple unit insertion, respectively. This calculation is for connected absolute invariants and allows disconnected relative sides.

Apply this first to $(Y,D')$. It identifies $J_n$ with the absolute invariant on $Y$ in the same class. Next use the horizontal blowup construction in [MP, Section 3.1]. Degenerate $Q_2$ to the normal cone of $D$, then blow up the proper transform of $Z$ times the parameter line. This center is smooth and disjoint from the double locus. The general fiber is $Y$ and the central fiber is
$$
 Q_2\ \cup_{D_\infty}\ W,\qquad
 W=\operatorname{Bl}_{Z\subset D_0}
 \mathbb P_D(\mathcal O\oplus\mathcal O(1)).
$$
We label the sections by the convention that $D_0$ originally has normal bundle $\mathcal O(1)$. Write $D'_0$ for its proper transform and $E_W$ for the exceptional divisor. Both $D'_0$ and $D_\infty$ have normal bundle $\mathcal O(-1)$. The horizontal exceptional divisor lifts our insertions, supported on $W$ and given there by the analogous exceptional pushforwards $\xi_i$ of $\varepsilon_i^Z$.

An unmarked $Q_2$ vertex is excluded by the inequality in Section 3 with $p=0$. Thus only the relative side $W$ with empty profile remains. The hyperplane degree on the base is $n-1$. Restricting the horizontal proper transform of $D$ gives intersection one with $D'_0$, and the intersection with $D_\infty$ is zero. These three numbers determine the numerical class by the projective bundle and blowup formulas. The cap calculation at $D_\infty$ now gives
$$
 J_n=\langle\xi_1,\ldots,\xi_{2n+1}\rangle^W_{0,2n+1,\beta},
 \quad (H,D'_0,D_\infty)\cdot\beta=(n-1,1,0). \tag{2}
$$

## 5. Which fixed maps can contribute?

Scale the normal coordinate $x$ of $D_0$ with weight $t$, now the equivariant parameter. In the blowup chart $(x,y/x)$ with $y$ the equation of $Z$ in $D$, the extra fixed component $F$ is given by $x=y/x=0$. It is isomorphic to $Z$ and disjoint from the two fixed copies of $D$. For $L=\mathcal O_Z(1)$ one has
$$
 N_{F/W}=L_t\oplus L_{-t}, \qquad
 \xi_i|_F=(t+H)\varepsilon_i^Z=t\varepsilon_i^Z .
$$
Indeed $y$ has bundle $\mathcal O(2)$ and $x$ has bundle $\mathcal O(1)$. The exceptional normal is the $x$ direction and $H\varepsilon_i^Z=0$. At $D_\infty$ the restriction vanishes by disjointness, and at $D'_0$ it vanishes by transverse intersection and primitive pushforward. These statements hold equivariantly for the exceptional lifts.

**Concentration of the markings.** In the localization sum we can discard every term except those with all ordinary markings on a single stable $F$ vertex. Here are details, including the case where fixed maps can smooth at nodes.

Use ordinary virtual localization [GP] in the form of the unbroken chains and vertex fiber products in [FL, Sections 2.2–2.3 and 3.2]. A nonconstant orbit projects to a point of $D$. Over $D\backslash  Z$ its closure joins the two extremal sections. Over $Z$ there are two orbit closures, each joining $F$ to an extremal section. At either extremal section all incident orbit tangents have the same strict sign of weight, even after division by covering degree. No node between such orbits there can smooth equivariantly. At $F$ a pair with opposite fractional weights can smooth and must be grouped in a single unbroken edge. Such an edge passing through $F$ has no marking at that internal node. In particular **every unbroken edge starting at $F$ ends on a copy of $D$**. This includes an edge starting at an unstable marked endpoint.

If marks lie at different $F$ vertices, take label one and the least label on a different vertex. On the path between them cut at the first extremal flag. The two pieces carry complementary nonempty proper subsets of the labels. The localization contraction there is through $H^*(D)$, including when the extremal vertex is a two-valent point. For a stable extremal vertex cut off the incoming edge with its subtree and keep the vertex on the other side. The diagonal and the moving node factors can be expanded as sums of products by Künneth and expansion in cotangent classes. For a two-valent point the sum of the fractional weights is nonzero, so the same expansion works. This is precisely the vertex-edge factorization in [FL, Section 3.2]. It does not require cutting a smoothable node.

Each side, summed over curve classes with the same numerical data, is equivariant under the actual coordinate sign changes of the diagonal pair defining $Z$ in $D$. These automorphisms lift to $W$ and commute with the torus action. They fix the cohomology of $D$, generated by $H$. They preserve the graph data after summing over classes of a fixed degree on $Z$, including in the surface case. In the factorization one can order the flags before summing, with the usual symmetry factors, so the two sides can be summed independently.

For completeness, changing the sign of coordinate $i$ fixes $\varepsilon_i^Z$ because it interchanges the two plane classes whose primitive parts sum to that vector [Hu, Notation 7.3 and Lemma 7.5]. It negates every other coordinate. Indeed the fixed locus on $Z$ is the odd-dimensional intersection of two quadrics in the coordinate hyperplane. Its Euler characteristic is zero, by integrating $(1+H)^{2n}/(1+2H)^2$ in dimension $2n-3$. The topological Lefschetz formula thus gives trace $-(2n-1)$ on the primitive part after subtracting the ambient contribution. The $+1$ eigenspace has dimension one. Products of two such involutions act by all pairwise sign changes.

An even sign change of one label on one side and one omitted label negates the tensor for that side and fixes its output. It is zero. This proves concentration after summation. Since there are $2n+1$ markings the resulting vertex is stable.

**Exhaustion of the degree.** Put $s=2n+1$. If the marked vertex has degree $b$, its virtual dimension after forgetting the extra flags is
$$
 2n-5+(2n-3)b+s .
$$
The primary product has codimension $(n-1)s$, equal to that dimension at $b=n-1$. For smaller $b$ it caps to zero. This vanishing persists with extra flags by flat pullback of the virtual class under the universal curve and the projection formula for the primary classes. All additional localization factors may be applied afterwards. Consequently $b=n-1$ since the projection to $D$ is nef of that total degree.

All other components are vertical. The vertex on $F$ misses both boundary sections. No nonconstant component remains inside either section. Intersection zero with $D_\infty$ eliminates all vertical curves meeting it. The remaining vertical curves are exceptional fibers joining $F$ to $D'_0$, and intersection one with $D'_0$ permits exactly one, of degree one. Its far end is free. Stability excludes additional unmarked contracted trees. This also proves that there is no multiple-cover or graph symmetry factor.

## 6. The surviving localization integral

Let $d=n-1$ and let $*$ be the extra flag of the exceptional fiber on $\overline M_{0,s+1}(Z,d)$. Write $\psi=\psi_*$ and $H_*=\operatorname{ev}_*^*H$. For the universal map $f$ and curve $\pi$ the inverse Euler class of the moving vertex part is
$$
 \frac{1}{e_t(R\pi_* f^*L_t)\,e_t(R\pi_* f^*L_{-t})}
 =(-1)^n t^{-2n}(1+O(t^{-2})).
$$
The rank of each complex is $d+1=n$ and the linear term cancels. The factor from the single edge, normalization and smoothing is
$$
 \frac{t+H_*}{-t+H_*-\psi}
   =-1+\frac{\psi-2H_*}{t}+O(t^{-2}).
$$
For detail, along the exceptional fiber the normal to $E_W$ is $\mathcal O(-1)$, hence acyclic. The directions along its base $Z$ are fixed. Tangent sections of the degree-one map modulo infinitesimal automorphisms fixing the attaching point leave just the tangent at that point, of weight class $-t+H_*$. Normalization at the node restores both moving normal lines of $F$, cancelling this tangent and leaving $t+H_*$. Node smoothing divides by $-t+H_*-\psi$.

The markings supply $t^s$. Exactly one additional codimension is needed. Taking the coefficient of $t^0$ in (2) gives
$$
 \begin{aligned}
 J_n
 &=(-1)^n\int_{[\overline M_{0,s+1}(Z,d)]^{\rm vir}}
 (\psi-2H_*)\prod_{i=1}^{s}\operatorname{ev}_i^*\varepsilon_i^Z\\
 &=(-1)^n(s-2-2d) C_{n-1}=(-1)^n C_{n-1}
 \end{aligned}
$$
by the dilaton and divisor equations. Combining with Section 3 gives $C_n=-C_{n-1}$ as claimed.

## Review priorities and references

The main point for independent review is the cut at an extremal flag in Section 5, including the factorization of the sum over branches. Check also the integral orientation in Section 2 and the relative-to-absolute comparison in Section 4. The sign and dimension checks in the accompanying code do not verify the virtual-class arguments.

- [Hu] X. Hu, [Big quantum cohomology of even dimensional intersections of two quadrics](https://arxiv.org/abs/2109.11469), Conjecture 1.5 and Section 7.
- [Gu] D. Gubarevich, [Towards genus 0 Gromov–Witten theory of complete intersection of two quadrics via degeneration](https://arxiv.org/abs/2512.18875), especially Remark 1.2.
- [MP] D. Maulik and R. Pandharipande, [A topological view of Gromov–Witten theory](https://arxiv.org/abs/math/0412503).
- [Li] J. Li, [A degeneration formula of GW-invariants](https://arxiv.org/abs/math/0110113).
- [GP] T. Graber and R. Pandharipande, [Localization of virtual classes](https://arxiv.org/abs/alg-geom/9708001).
- [FL] H. Fan and Y.-P. Lee, [On Gromov–Witten theory of projective bundles](https://arxiv.org/abs/1607.00740).

