# The period of a smooth Fano manifold

Proposed proof, 29 December 2026. All varieties are over the complex numbers. This research note was developed with AI assistance and awaits independent mathematical audit.

## Statement

Let $X$ be a smooth connected complex Fano manifold of positive dimension. For a nonzero effective class $\beta$ of anticanonical degree $d\ge2$ put
$$
 p_\beta=d!\int_{[\overline{\mathcal M}_{0,1}(X,\beta)]^{\rm vir}}
       \operatorname{ev}^*[\mathrm{pt}]\ \psi^{d-2}.
$$
The proposed result is that $p_\beta$ is a nonnegative integer. It is positive exactly when irreducible maps of class $\beta$ cover $X$. Here irreducible means that the marked source curve is irreducible, and covers of a smaller curve are allowed. Set $p_\beta=0$ at $d=1$. The argument does not require a divisor in the anticanonical system or a Landau–Ginzburg mirror.

Consequently the regularized period has nonnegative integral coefficients and a positive finite radius of convergence. By [Galkin–Hu–Iritani–Ke–Li–Su, Propositions 5.1 and 5.5](https://arxiv.org/pdf/2405.16979v4#page=17) its inverse radius is an eigenvalue of small quantum multiplication by $c_1$. This is their Conjecture 1.4.

## Background and comparison

[Mandel, Theorem 1.2 and Lemma 2.2](https://arxiv.org/pdf/1903.12014v1) relate these descendants to curve counts and analyze reducible sources. [Johnston, Theorem 1.1 and Corollary 5.3](https://arxiv.org/pdf/2501.01408v3) gives nonnegative integrality assuming a reduced anticanonical representative with suitable log Calabi–Yau complement. We use an embedding by a **multiple** of the anticanonical class. The target of our contraction is the fiber of the first weighted projective construction for projective space in [Mustaţă–Mustaţă, introduction and Lemma 3.3](https://arxiv.org/pdf/math/0409569v4#page=17). We describe it on the evaluation fiber directly, including its normalization on multiple covers. The argument for the factorial uses root-of-unity stabilizers and the dimensions of their fixed loci.

## The evaluation fiber

Write $n=\dim X$. Fix $m$ so that $-mK_X$ is very ample and use its embedding $X\hookrightarrow\mathbb P^N$. Set $e=md$. Fix a general $y\in X$ and coordinates with $y=[1:0:\cdots:0]$. Let $F$ be the fiber at $y$ of the one-point evaluation. Use rational Chow groups of Deligne–Mumford stacks throughout. The virtual cycle of the moduli space has dimension $n+d-2$. Its refined intersection with $y$ is a class $v\in A_{d-2}(F)$. Thus $p_\beta/d!=\int_v\psi^{d-2}$. We may work with the reduction of $F$ for Chow groups and line bundles restricted to cycles. We use the stable map obstruction theory of [Behrend, pp. 5–7](https://arxiv.org/pdf/alg-geom/9601011v1) and its unobstructed restriction as in [Behrend–Fantechi, Proposition 7.3](https://arxiv.org/pdf/alg-geom/9601010v1#page=50). The point pullback here is ordinary refined Gysin for the regular embedding of a point in $X$. There is no assumption of global smoothness of evaluation.

We record a general-point fact. For each bounded positive degree, every map $h:\mathbb P^1\to X$ with $h(\infty)=y$ is free. Indeed stratify the locus of nonfree maps in the relevant Hom schemes by smooth locally closed subvarieties. At a nonfree map the image of the evaluation differential is contained in the values of $H^0(\mathbb P^1,h^*TX)$ at $\infty$, a proper subspace by the splitting on $\mathbb P^1$. No stratum dominates $X$ by generic smoothness. Only finitely many strata are needed up to a fixed degree in the embedding. Reparametrization permits any preimage of $y$. In particular there are no maps of anticanonical degree one through $y$, since a nonconstant free map has a nonzero differential from $\mathcal O(2)$ and degree at least two.

For a fixed parametrized source, maps of positive anticanonical degree $a$ through $y$ at $\infty$ therefore form, when nonempty, a smooth scheme of dimension $a$, by $H^1(h^*TX(-\infty))=0$ and Riemann–Roch. On the open locus $F^\circ$ of irreducible sources the dimension is $d-2$, after quotient by the affine group. The restriction of $v$ is its ordinary fundamental class, by unobstructedness and smooth evaluation there.

## The contraction to a weighted projective stack

On a geometric point of $F$, call the component carrying the marking $C_0$ and take an affine coordinate $z$ on it with the mark at infinity. A **tail** here is a whole connected component off $C_0$, attached at a point $z=b$. Let $e_b$ be its total degree in the embedding. Each tail has positive degree by stability and the absence of other markings. Represent the map on $C_0$ by homogeneous coordinates written as polynomials in $z$, with leading vector $(1,0,\ldots,0)$ in its own degree and without common zeros. Multiply all coordinates by
$$
 \prod_b(z-b)^{e_b}.
$$
This gives polynomials $P_i$ of degree at most $e$ with leading vector $(1,0,\ldots,0)$ in degree $e$. Translate $z$ to set the coefficient of $z^{e-1}$ in $P_0$ to zero. Retain the coefficients of $z^{e-j}$ for $1\le j\le e$ in coordinates $1,\ldots,N$ and $2\le j\le e$ in coordinate zero, giving each such coefficient weight $j$.

These coefficients are algebraic in families. For the universal pointed curve with section $x$, $\pi_*\mathcal O(x)$ is locally free of rank two and commutes with base change. Indeed the restrictions have degree one on the marked component, zero on every other component and vanishing $H^1$, by normalization along the tree. Locally choose a basis $1,z$. The resulting morphism to a relative projective line restricts to the specified coordinate on $C_0$ and contracts its tails. To see algebraicity of the polynomials, near a given fiber choose $N+1$ independent linear forms $\ell$ with $\ell(y)=1$ whose hyperplanes avoid the nodes and contracted components and contain no image component of that fiber. These conditions allow arbitrary general choices. Their pullbacks are finite flat divisors of degree $e$ after shrinking, disjoint from the mark. For each, the characteristic polynomial of multiplication by $z$ on its finite locally free algebra is monic and varies regularly. Fiberwise it is $\sum_i\ell_i P_i$ before centering. Indeed intersections on a tail contribute precisely $e_b$ copies of its attachment coordinate. Solve the invertible linear system to obtain all $P_i$. The constructions agree on overlaps by the fiberwise identity on a reduced base. Centering is algebraic since $e\ne0$ in the ground field.

After a change $z'=az+b$ of local basis the centered coordinate changes only by $a$. The coefficient of weight $j$ changes by $a^j$. The local generator $d(1/z)$ of the marked cotangent line changes by $a^{-1}$. Hence we have sections of the corresponding powers of the cotangent line. They have no common zero. Otherwise the polynomial tuple would be $(z^e,0,\ldots,0)$ in centered coordinates. The marked component would be constant with only one attachment, impossible by stability. We obtain a morphism
$$
 \Phi:F_{\rm red}\longrightarrow\mathcal P=\mathbb P(w_1,\ldots,w_M),
 \qquad \Phi^*\mathcal O_{\mathcal P}(1)=\mathbb L_x|_{F_{\rm red}},
$$
where $w_i$ list the weights above and $\mathcal P$ is the stack quotient by the indicated positive scaling action. This morphism is proper.

On $F^\circ$ the map identifies the source with the corresponding locus of tuples without a common factor. Indeed such tuples are the usual polynomial description of maps to projective space with fixed marked value. Restrict to maps landing in $X$ and the specified class. Normalizing the leading coefficient removes the common scalar, centering is a slice for translations, and the remaining quotient is exactly scaling. This also identifies the stabilizers, even for multiple covers. Every reducible source gives a tuple with a common factor.

## Boundary cycles

Write $a$ for the anticanonical degree of $C_0$ and $s$ for the number of tails. For a reducible source $s\ge1$. There are finitely many combinatorial types at bounded degree. In the contracted tuple only the map on the marked component, the distinct attachment positions and the positive integral tail degrees remain.

* For $a=0$ we have $s\ge2$ and every tail passes through $y$, hence has anticanonical degree at least two. The image has dimension at most $s-2<d-2$.
* For $a>0$ the dimension is at most $a+s-2$, using the parametrized count and quotient by the affine group. This is less than $d-2$ unless all tails have anticanonical degree one. In the equality case every attachment maps into the closed locus swept out by degree-one curves. This is a proper closed subset by properness of evaluation and the general-point fact. Its inverse image on each marked component is finite since $y$ lies outside it. The choices of the $s$ attachment points are then finite for each map, lowering the bound to $a-2<d-2$.

Thus $\dim\Phi(F\setminus F^\circ)<d-2$. By Chow localization the difference between $v$ and the sum of the fundamental classes of the closures of components of $F^\circ$ is supported on this boundary. Its pushforward is zero, even if a boundary component has excess dimension. If $Y_i\subset\mathcal P$ are the reduced closures of the images of those components and $H=c_1(\mathcal O_{\mathcal P}(1))$, we have proved
$$
 p_\beta/d!=\sum_i\int_{Y_i} H^{d-2}. \tag{1}
$$
No effective representative for the virtual class on the boundary has been assumed.

## Denominators from finite rotations

Let $Y$ be any one of the integral images in (1). Let $R$ be the weighted homogeneous coordinate ring of its reduced cone in $\mathbb A^M$. Write $K(t)=\sum_{l\ge0}\dim R_l\,t^l$. Then
$$
 \lim_{t\to1}(1-t)^{d-1} K(t)=\int_Y H^{d-2}>0 . \tag{2}
$$
One way to see the precise stack normalization is to take the finite flat map from ordinary $\mathbb P^{M-1}$ to $\mathcal P$ induced by $x_i\mapsto x_i^{w_i}$. It is equivariant for the same scalar group on source and target and has degree $\prod_i w_i$, since the polynomial extension is free with basis $\prod_i x_i^{r_i}$ for $0\le r_i<w_i$. It pulls $\mathcal O(1)$ back to $\mathcal O(1)$. The scheme-theoretic inverse image of $Y$ has standard graded coordinate algebra up to irrelevant torsion with Hilbert series $K(t)\prod_i(1+t+\cdots+t^{w_i-1})$. Its ordinary Hilbert degree and the flat projection formula give (2).

For an integer $k>1$, the fixed locus of $\mu_k$ on the affine cone is obtained by setting all coordinates of weights not divisible by $k$ to zero. We claim
$$
 \dim(\operatorname{Spec}R)^{\mu_k}\le \lfloor d/k\rfloor. \tag{3}
$$
It suffices to count nonzero centered tuples, **before** taking the scaling quotient. Every such tuple represents a stable map as above, by properness and invariance of the cone under scaling. For $\zeta^k=1$ all its polynomials satisfy $P_i(\zeta z)=\zeta^eP_i(z)$. Their common factor determines the attachment positions with multiplicities. Nonzero positions are unions of full $k$-orbits, with at most $\lfloor(d-a)/k\rfloor$ orbits. A possible position at zero adds no dimension.

The induced map on $C_0$ is invariant under rotation and therefore factors through $z\mapsto z^k$. For a nonconstant marked component the quotient map has anticanonical degree $a/k$ and value $y$ at infinity. Its parametrized space has dimension $a/k$ by freeness. For a constant marked component it is the single map to $y$. These choices, the nonzero orbits of attachments, and finitely many degrees determine the polynomial tuple, with no remaining scalar because the first coordinate is monic. Their total dimension is at most $\lfloor d/k\rfloor$, proving (3), including the case $k>d$.

At a primitive $k$th root of unity, the pole order of $K(t)$ is at most the dimension in (3). To see this, take the graded Koszul complex on the coordinates of weights **not** divisible by $k$. Its alternating series is $K(t)\prod_{k\nmid w_i}(1-t^{w_i})$. Its homology modules are finite and supported on the fixed locus since each of the selected coordinates acts null-homotopically. A finite graded module of dimension $b$ over a positive weighted polynomial ring has pole order at most $b$ at any root of unity. For example use homogeneous Noether normalization on its support and the Hilbert–Serre formula. The product multiplying $K$ is nonzero at the root under consideration. This proves the pole bound.

By Hilbert–Serre, $K$ is rational with poles only at roots of unity. Therefore
$$
 Q(t)=\frac{\prod_{j=1}^d(1-t^j)}{1-t}\,K(t)
$$
has no finite poles, by (2) at one and (3) at every other root. It is a polynomial, with integer coefficients since its expansion at zero is integral. In particular
$$
 Q(1)=d!\int_Y H^{d-2}
$$
is a positive integer. Summing in (1) proves the assertion, with zero exactly when the irreducible locus is empty.

## The inverse radius

Sum $p_\beta$ in anticanonical degree $d$ to get $a_d$, put $a_0=1$, and use the regularized quantum period $\sum_d a_d t^d$. There are finitely many contributing classes at each degree by boundedness of stable maps in the chosen projective embedding. A smooth positive-dimensional complex Fano manifold is covered by rational curves by the theorem of [Kollár, Miyaoka and Mori](https://doi.org/10.4310/jdg/1214453188). A covering family in some class $\beta_0$ supplies covering maps in every class $j\beta_0$ for $j>0$, by precomposition. Thus infinitely many $a_d$ are positive integers. Consequently $T_{A,\mathrm{con}}=\limsup_{d\to\infty} a_d^{1/d}$ is at least one, and is finite by GHIKLS Proposition 5.1. Nonnegativity brings the positive inverse radius into the spectrum by their Proposition 5.5. For a point the period is one and zero is the only eigenvalue.

The eigenvalue conclusion uses neither simplicity nor a maximal real part. Neither follows from this argument.
