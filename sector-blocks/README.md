# Rotation with repeated nonzero values

Proposed reduction for arbitrary symplectic rank, 16 December 2026. This is an AI-generated research note awaiting independent review. It uses the ordinary integrality and sector arguments of the [rank-six manuscript](../rank-six/main.tex), §§1–3. It does not prove Gamma II on all maximal quotients.

## 1. The sector statement with clusters

Take $X=\operatorname{IG}(k,2n)$, $2\le k\le n$, $r=2n+1-k$, $a=2\pi/r$, $H=c_1(\det U^\vee)$ and write $L$ for tensoring by $\det U^\vee$. Work at $q=1$ with zero logarithm and zero bulk. Use the lifted angular sector $(c-a/2,c+a/2)$ and a phase $\delta$ strictly inside. No nonzero value is on the boundary. The heights $\mathrm{Im}(e^{-i\delta}u)$ for **distinct** nonzero Euler values are distinct and avoid zero. Allow arbitrary multiplicities and Jordan blocks.

For each value take a small disk disjoint from all other disks. At a nearby tame marking and phase $\delta$ each disk contributes a consecutive list of asymptotic indices. Keep the lists for disks in the sector, in decreasing height order, to form $D$. Omit the disk of zero even if some of its perturbed values lie inside the sector. The data for each disk are taken up to signs and mutations within its list. Assume large-radius convergence and generic semisimplicity as in [Li–Liu–Yu–Zhang, Theorem 1.2](https://arxiv.org/abs/2610.28418v1), with grading continuation to the indicated small point.

**Proposition.** For any integer $p$, a tame asymptotic list can be mutated to

$$
 L^p D,\quad L^{p+1}D,\quad\dots,\quad L^{p+r-1}D,\quad Z,
$$

where $Z$ has length equal to the algebraic multiplicity of zero. Each copy may use the very same representatives of the disk lists. No semisimplicity at the small point is needed. Conversely realizing this particular list by a full exceptional collection suffices for Gamma II.

**Proof.** First shrink the ball of markings so different disks remain strictly separated in height at the finitely many rotated phases $\delta-ja$. The tame locus is path connected there, as the complement of a proper complex analytic hypersurface in a ball. Along a generic tame path, the only height crossings at any one of the phases are internal to disks. They can be separated by local canonical coordinates. The wall formula of [Galkin–Golyshev–Iritani, §2.6](https://arxiv.org/abs/1404.6407v4) changes a disk list by internal mutations only. This argument identifies **orbits**, without identifying individual columns by a path-independent labeling.

We check the grading symmetry at a **deformed** point. Keep the divisor logarithm fixed. For $\zeta=e^{-ija}$ let $\tau'_d=\zeta^{1-d}\tau_d$ on bulk components of complex codimension $d$ and $T=e^{ija\mu}$. Then

$$
 A(q,\tau')=\zeta T A(q,\tau)T^{-1},\qquad
 s_{L^jv}(q,\tau',t)=T s_v(q,\tau,\zeta t).
$$

Indeed the dimension equation for multiplication gives the first identity, since $\zeta^{r\beta}=1$ on every curve degree. For the second, in the calibration (1) of the manuscript the log-free matrix transforms by $S(q,\tau',1/t)=T S(q,\tau,1/(\zeta t))T^{-1}$. This follows by transforming the parameter equations and their large-radius normalization. More explicitly, the multiplication matrix of a class of degree $d$ transforms by $\zeta^d$ times conjugation by $T$, canceling the parameter scaling except for the factor $\zeta$ on $t$. At zero bulk the radial divisor recursion with constant matrix $I$ determines the log-free series uniquely, since its positive-order operators are positive integers plus nilpotents. Then use the bulk equations. Finally $T(\zeta t)^\mu=t^\mu$ and $\log(\zeta t)=\log t-ija$ give the factor $e^{ijaR}$, exactly the Chern character of the twist. The metric is preserved by $T$ by complementary degrees. Thus the sector rotated through $-ja$ at phase $\delta-ja$ has the twisted disk lists at the rotated deformation. By the previous paragraph these lists occur up to internal mutations at a single common nearby tame marking.

Now apply the cone argument of [Proposition 4](../rank-six/main.tex) at this common marking. Choose the upper boundary $\beta=c+a/2-pa$ and middle phase $\beta-\pi$ generic for the distinct limiting exterior values, moving $c$ slightly if necessary. Keep entire disks on one side of every boundary, including the middle ray. First rotate any sector split by the middle ray internally to that phase. Sweep the two halves separately. At every partial sweep the active forward rays stay in the corresponding cone of width at most $\pi$ and stay away from zero and the inactive exterior disks. Indeed for the limiting centers the initial points are strictly interior, and adding any nonnegative multiple of the direction leaves them interior. Truncate beyond all disks and use compactness to shrink the disks uniformly. Repetitions of a center cause no change to this argument, since each disk is either wholly active or wholly inactive. Undo the two sweeps in the two halves of the common list. Move the central block right by mutating it through the lower exterior entries, leaving those entries fixed. Reunite the split sector, undo its preliminary rotation and apply the internal corrections in each disk. All operations lift to mutations and shifts in either direction if a full collection exists at one end. This proves the claim.

The proposition makes no assertion that arbitrary semiorthonormal bases of a disk lattice are mutation equivalent. For a nonsemisimple disk that problem can survive even with its embedding fixed.

## 2. A criterion for every Lagrangian Grassmannian

On $X=\operatorname{LG}(n,2n)$, $n\ge2$, the small product at one is semisimple. To recall the proof, write $m=n+1$ and put $f(z)=1+\sum_{i=1}^{n}\sigma_i z^i+z^m/2$. By [Kresch–Tamvakis, Theorem 1, equation (3)](https://arxiv.org/abs/math/0306337v1), the relations are exactly the intermediate even coefficients of

$$
 f(z) f(-z)=1+(-1)^m z^{2m}/4.
$$

For $\xi=e^{\pi i/m}$ choose $b$ with $b^m\xi^{m(m-1)/2}=1/2$. The factorizations $\prod_{j=0}^{m-1}(1+\epsilon_j b\xi^j z)$ with $\epsilon_j=\pm1$ and product of signs one give $2^n$ distinct characters, exhausting the dimension. The Euler values are $mb\sum_j\epsilon_j\xi^j$. See also the [earlier character calculation](../seven/main.tex).

Define the subspaces $F_{\ge u},F_{>u}$ of complexified $K_0$ by the two growth cuts immediately below and above the height of $u$ on the inverse ray $\arg t=-\delta-\pi/2$. A cut $c_0$ selects columns of size $O(e^{-c_0|t|})$. Put

$$
 W_u=F_{\ge u}\cap\{x:\chi(x,F_{>u})=0\}.
$$

The use of the entire earlier prefix here is essential, including values outside the sector. For the distinct values $u_1,\ldots,u_s$ in the seed sector in height order, put $P_i=\bigoplus_{j\le i}W_{u_j}$. Write $d_i$ for the corresponding algebraic multiplicities and $d_0$ for the zero multiplicity.

**Criterion.** Gamma II holds on this Lagrangian Grassmannian if and only if there is a full exceptional collection with the following properties for some $p$.

* The first $r$ groups each have length $\sum_i d_i$. In group $j$, $0\le j<r$, the complex span of its first $\sum_{\ell\le i}d_\ell$ classes equals $L^{p+j}P_i$ for every $i$. These are spans within the group.
* The collection ends with $d_0$ additional objects. There is no prescribed basis or flag on this last group.

The conditions can be weakened to membership of those initial classes in the indicated spaces, since exceptionality forces independence. There is no requirement that the objects in successive groups themselves be tensor translates.

**Proof.** At a semisimple coalescence, [GGI, Propositions 2.5.1 and 2.6.4](https://arxiv.org/abs/1404.6407v4) give an analytic asymptotic frame near the small point and identity Stokes submatrix on each equal-value group. The classes in that frame agree with those at nearby tame points by flatness. Hence the disk classes span $W_u$ by upper unitriangularity, and the Euler matrix on the disk is the identity. The earlier ordinary integrality argument gives an integral basis on the whole space. Every sublist therefore spans the full integral lattice in its complex span. The sector proposition gives necessity.

Conversely take the indicated collection. In any group each successive disk is forced into the left Euler orthogonal to the earlier part of that group, inside the new span. This intersection equals $L^{p+j}W_{u_i}$ by triangularity. In its saturated lattice the actual disk classes give a basis with identity matrix. Thus every integral vector of Euler norm one is a signed coordinate vector. The candidate classes are exactly these vectors up to signed permutation by independence. Permutations are realized on classes by adjacent mutations because the off-diagonal Euler entries vanish. This uses no assertion of derived orthogonality inside the candidate disk.

The final group lies in the left Euler orthogonal of the entire exterior span. Its actual basis still has identity Euler matrix. Indeed moving a block past a column $w$ replaces each $x$ by $x-\chi(x,w)w$ and preserves all pairings in the block, since $\chi(w,x)=0$ and $\chi(w,w)=1$. The same integral argument applies. Undo the sector mutations to finish.

This criterion concerns the embedding of each ordered seed prefix in the actual Gamma lattice. Equality of ranks, abstract Gram matrices, or the span of the entire exterior collection would not give the required intersections. Constructing the full collection with these prescribed memberships is open here.

## 3. Exact check and next test

Run `python check.py` here with the [pinned requirements](../requirements.txt). The [transcript](check.log) gives algebraic multiplicities on every maximal quotient with $k\ge2$ in ranks six through eight. The checker uses the signed divisor rule of [Buch–Mihalcea, Theorem 8.1](https://arxiv.org/abs/1303.6013v1) and the product of the successive degree-modulo-$r$ blocks of $H\star$ around the cycle. Block elimination in $\det(I-tH\star)$ gives $\det(I-t^r B)$ for that product $B$, so each nonzero root of its characteristic polynomial gives one rotation orbit with its multiplicity. The scalar factor $r$ for Euler multiplication preserves multiplicities. Kernel dimensions check the zero multiplicity in these examples. In the Lagrangian cases the checker separately reduces the sign polynomials modulo the cyclotomic polynomial of $\xi$.

On $\operatorname{LG}(8,16)$ this gives 24 simple orbits and two double orbits, each of length nine, plus a four-dimensional zero space. Thus the required seed flag has 26 steps of total dimension 28. The two methods agree. The computation checks spectra only. The next test is to identify these 26 spaces in a fixed exceptional basis and prove the required memberships without a search through the full braid group.
