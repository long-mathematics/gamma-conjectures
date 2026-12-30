# Gamma II on the smooth toric Fano list through dimension six

**Proposed corollary.** Every smooth complex toric Fano variety of dimension at most six has a convergent generically semisimple product and a full exceptional collection realizing Gamma II. The claim uses [the large-radius transfers](../blowups/radius.md) and [the standard flip comparison](README.md), including the formal GYY input. Independent mathematical review is open. The finite part provides a construction from points in each case. A [second proof](sweep.md) uses a different recursion on the links of the original fan. It does not check Stokes matrices numerically or assert semisimplicity at the all-ones point.

For the existing toric Gamma II theorem see [Fang–Zhou, Theorem 6.4](https://arxiv.org/pdf/1903.05300v1#page=22). Our constructions produce collections by specified geometric operations and mutations. They extend to [dimension seven](sweep.md#sevenfolds) by combining the two methods.

| Dimension | Varieties | Trees with no flips | Trees with flips | Most flips in a tree |
| --- | ---: | ---: | ---: | ---: |
| 3 | 18 | 18 | 0 | 0 |
| 4 | 124 | 120 | 4 | 6 |
| 5 | 866 | 819 | 47 | 6 |
| 6 | 7,622 | 6,855 | 767 | 30 |

In dimension one take $\mathbb P^1$. In dimension two take $\mathbb P^2$, $\mathbb P^1\times\mathbb P^1$ and the blowups of $\mathbb P^2$ at one, two or three torus fixed points. These exhaust the five types by the same [classification count](https://arxiv.org/pdf/0704.0049v1#page=15). In higher dimensions use the [input verification](../toric-list/README.md#completeness-and-reproduction) and the records for [threefolds](trees3.jsonl), [fourfolds](trees4.jsonl), [fivefolds](trees5.jsonl) and [sixfolds](trees6.jsonl). There are no numerical approximations in the construction replay. The counts of flips are for the supplied trees, with repeats in separate branches counted. We make no minimality claim.

## Reading a tree

Each line is the zero-based list index and a rooted tree. A leaf is an empty list and must be a point. At a nonleaf, the first entry specifies subsets of the primitive rays $v_i$ in the current list. The remaining entries are the subtrees, with the base or modified variety first and the center second if present. The certificate uses these three types of step.

* $[-1,S]$ denotes a projectivization. Set $E=\varnothing$.
* $[e,S]$, $e\ge0$, denotes a blowup with exceptional ray $e$. Set $E=\{e\}$.
* $[E,S,h]$ with an array $E$ of size at least two denotes a flip. The integral array $h$ is the support function on rays at the wall.

Write $r=|S|$, $s=|E|$. Always $r\ge2$, $s<r$ and $S\cap E=\varnothing$. The exact checks are
$$
         \sum_{i\in S}v_i=\sum_{i\in E}v_i,\qquad
         S\text{ is not a face}.
$$
The maximal cones containing $E$ are precisely
$$
             E\cup(S\setminus\{i\})\cup R
                       \quad(i\in S,\ R\in\mathcal L),
$$
where $\mathcal L$ is a nonempty list of maximal residual cones on rays outside the two sets. For $s>0$ the first subtree uses the fan replacing this whole star by
$$
             (E\setminus\{j\})\cup S\cup R
                       \quad(j\in E,\ R\in\mathcal L).
$$
When $s=1$ remove ray $e$ and renumber in increasing order. The center uses the fan $\mathcal L$ projected modulo the span of $E\cup S$, retaining only rays in the link and renumbering in increasing order. When $s=0$ this quotient fan is the only subtree. The quotient lattice is computed in a unimodular cone containing $E$ and all but one ray of $S$. The corresponding orbit closure has exactly this fan, so the projected generators are primitive. The checker also verifies the smooth bases, coverage of all rays and the two-cones-per-ridge condition at every node.

### Projectivizations and blowups

For $s=0$ the fiber span is a direct summand of rank $r-1$ and the relation is the fan of $\mathbb P^{r-1}$. Split off a copy of the base lattice. Every projected ray has just one lift, with integral coordinates in the fiber summand. The coordinates of these lifts give $r-1$ integral piecewise linear functions on the smooth base fan, by interpolation on cones. This is the split projective bundle for the trivial line and the $r-1$ toric line bundles with those functions, choosing the signs according to the lines convention. Indeed on each base cone subtract the linear lifts by a shear. This identifies the fan there with the product with the projective fan. On overlaps the changes are diagonal torus translations by the characters given by the differences of the linear forms.

For $s=1$ the operation read from the first subtree toward the root is the star subdivision at the sum of the primitive rays of a smooth cone $S$. The inverse replacement is a coarsening since its pieces triangulate each new cone and agree on overlaps. Concretely in each new cone subtract the least of the $S$ coefficients from the rest and use that multiple of $v_e$ instead. The cones along the outside boundary are unchanged. This is the blowup at the smooth invariant orbit closure of $S$, with the indicated quotient fan. Both operations yield projective varieties by induction from their children.

### Why the remaining steps are simple VGIT walls

For $s\ge2$ let $h_f$ denote the linear form taking the values $h_i$ on the rays of a maximal cone $f$. The checks include
$$
 h_j-h_f(v_j)\ge0\quad\text{for all }j,\qquad
 \{j:h_j=h_f(v_j)\}=
 \begin{cases}
   f\cup S,&E\subset f,\\
   f,&E\not\subset f .
 \end{cases}
$$
Thus the convex function with these values is the maximum of its linear pieces, and the coarsening with cones on $E\cup S\cup R$ in the replacement region is projective. The domain of each piece is precisely the cone on the equality rays, by linearity on the original fan. Perturb a single height in $S$ up or down by a small amount. In each non-simplicial cone there is just one relation, with coefficients $1,-1$ on $S,E$. The two refinements omit one ray of $S$ or one of $E$, respectively. Indeed the omitted-ray gap has the sign of the height discrepancy for that side, and all other strict inequalities persist. Subtracting a common coefficient along the relation gives coverage on either side. Smoothness follows also from the circuit coefficients of absolute value one. These are adjacent ample chambers. The common wall is cut by one independent relation and the contracted numerical ray is unique.

Here are more details checking [Gu–Yu–Yu, Definition 3.2 and Example 1.7](https://arxiv.org/pdf/2508.15770v1#page=16). Use affine space with one coordinate per ray, acted on by the kernel torus of the map defined by the rays. A point with zero set $I$ is semistable for a height vector exactly when that height class is a nonnegative combination of characters outside $I$. This is the monomial criterion, equivalent to a linear form below all heights with equality on $I$. Hence $I$ must be contained in one of the indicated cones. Take an integral multiple of $h$ sufficiently large, perturbed by $\pm1$ at the chosen ray. There is only the one wall on this segment. The points semistable just at the wall have zero set containing $E\cup S$, with extra zeros in a residual cone. They form a nonempty open subset of the coordinate subspace with $E\cup S$ zero and are connected. The stabilizer is the one-dimensional kernel given by the primitive relation on the zero rays. There is no finite factor since deleting any one circuit ray gives a subset of a lattice basis. Its only nonzero normal weights are $1,-1$, with ranks $r,s$ up to orientation, and the chosen perturbed characters have weights of absolute value one. This verifies the simple wall hypotheses. The two quotients are smooth projective.

The center quotient has the fan $\mathcal L$ in the indicated quotient lattice. Indeed on that coordinate stratum the semistable zero sets have precisely the cones of the link, and the residual torus of the quotient is obtained by killing the circuit span. Equivalently it is the orbit closure of the circuit cone in the wall fan. It is smooth projective. The common ample class on the wall variety restricts amply to that center. The old exceptional projective fibers have dimension $r-1$, the new ones dimension $s-1$. The projection of effective degrees is bounded by the common ample degree, since the toric cone of curves is finitely generated and the only zero direction is the contracted ray. All hypotheses of the comparison hold, with the old fan as $X$ and the new one as $X'$. This also explains why using a smooth non-Fano $X'$ is important.

## Reproduction

The [checker](fans.py) needs Python with python-flint, and the original Paffenholz archives used for [the toric list](../toric-list/README.md#completeness-and-reproduction). Set the first argument to their directory. It checks the archive digests, the list indices, each root fan, inequivalence within each signature class, the full recursive identities and all wall inequalities. No flip search is involved.

~~~sh
python3 fans.py "$folder" 3 4 5 6 > "$folder/trees.log"
diff -u fans.log "$folder/trees.log"
~~~

In dimension four, the four trees using flips have indices 3, 23, 24 and 25. They use respectively 1, 1, 3 and 6 flips, all with $(r,s)=(3,2)$ over points. The [transcript](fans.log) gives the types and dimensions of centers in every dimension. As separate checks of the formulas used in the transfer, see [the differential equation tests](README.md#finite-controls).
