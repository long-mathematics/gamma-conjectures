# A criterion using one ray and orbit closures

This gives an alternative proof of the finite geometric reductions and also works in unbounded dimension. The input is the [large-radius formulation](../blowups/radius.md), with its projective bundle and blowup arguments and the [standard flip comparison](README.md). We call their three conclusions together the marking property. For a Fano variety they imply Gamma II. The results in this note are proposed for review.

## Varying one supporting height

Let $\Sigma$ be a smooth projective fan with primitive rays $v_i$. Fix a ray $v=v_j$. For every maximal cone $f$ missing $j$, compute
$$
                 v=\sum_{i\in f}c_i(f)v_i .
$$
Consider the two conditions
$$
      c_i(f)\in\{-1,0,1\},\qquad \sum_i c_i(f)\le0.                 \tag{57}
$$
We extend the coefficient list by zero outside $f$. The second condition is automatic on a smooth toric Fano fan by strict convexity of the all-ones support function.

There is a unique cone $T$ with $-v$ in its relative interior. Under (57), $-v=\sum_{i\in T}v_i$. For each distinct list with a positive entry let $E$ and $M$ be the index sets where $c_i=1,-1$, respectively. Put $S=M\cup\{j\}$ and $U=E\cup M$.

**Proposition.** Suppose (57) holds. If $V(T)$ and all $V(U)$ have the marking property, so does the original variety. Here $V$ denotes an invariant orbit closure of the **original** fan. Their dimensions are strictly smaller. This includes the case when there are no positive entries.

Choose integral strictly convex heights $h$ in the convention of [the fan checker](fans.md). Take a generic perturbation followed by integral scaling so that the distinct coefficient lists give distinct values $\sum c_i h_i$. There are only finitely many hyperplanes to avoid. Let
$$
     P=\{x:\langle x,v_i\rangle\le h_i\ \text{for all }i\},\qquad
     b(x)=\langle x,v\rangle .
$$
Lower the upper bound on $b$ continuously from $h_j$ toward $\min_P b=-\sum_{i\in T}h_i$. The minimum face is cut out by $T$. The changing polytope is simply $P\cap\{b\le t\}$. The only intermediate breaks are heights of original vertices with $c$ having a positive entry. Indeed the vertices of a section between critical levels are exactly the intersections with crossing edges, together with retained vertices for the truncated polytope.

Consider one such level. All the original maximal cones containing $U$ occur at this level, since they must miss $j$ by dependence and give the same coefficients. Conversely every vertex at this level belongs to the face cut out by $U$ by genericity. That face has constant height. Write $f=U\cup R$ at a vertex on it. The tangent edges of $P$ at this vertex are the directions obtained by relaxing one of its tight inequalities. The sign of change in $b$ on the $i$th edge is the sign of $-c_i$. Thus just above the level the old cone $f$ is present, and the extra cones meeting this wall vertex omit one member of $M$ from $f\cup\{j\}$. Just below it the cones omit one member of $E$ from $f\cup\{j\}$. This is exactly the change
$$
  (E\cup S\cup R)-\{i\},\ i\in S
       \quad\rightsquigarrow\quad
  (E\cup S\cup R)-\{i\},\ i\in E,\qquad
               \sum_{i\in S}v_i=\sum_{i\in E}v_i.                  \tag{58}
$$
No other cones containing $E$ are left out. To see this, consider the limiting vertex of such a maximal cone from above. At the level, equality on all of $E$ implies equality on all of $S$ by the displayed relation and the equality of height sums. Thus this vertex is among those just considered. All other vertices away from the break have unchanged incidence, as is seen by cutting the edges.

The starting fan is smooth. In (58) the changed bases have determinant of absolute value one by the coefficients in (57), so every chamber encountered is smooth. Every fan is projective by construction, including the common wall contraction. We have $|S|>|E|$. If $|E|=1$ the operation blows down a smooth center. Otherwise [the simple wall verification](fans.md#why-the-remaining-steps-are-simple-vgit-walls) applies. In either case the center fan is the link of $U$ projected modulo $U$ because $\operatorname{span}(E\cup S)=\operatorname{span}U$ and its residual cones are precisely these $R$. In the presence of earlier blowdowns, removed inequalities cannot supply spurious wall rays. Each $f$ at this break has survived unchanged from the original fan and all its rays are still present. The active rays outside $f\cup\{j\}$ give strict inequalities at the wall vertex.

In the final open interval just above the minimum the old vertices remaining are those on the minimum face. Every new vertex lies on an edge leaving that face and drops exactly one tight inequality in $T$. Thus the fan has the projective bundle pattern for the relation $v+\sum_{i\in T}v_i=0$ and quotient the fan of $V(T)$. Apply the split projectivization argument of [the fan proof](fans.md#projectivizations-and-blowups), then use the transfers in reverse order through the list of breaks. This proves the proposition.

The procedure only inspects links of the original fan. In particular a certificate need not give intermediate heights. All signs follow by moving a single inequality of an arbitrary sufficiently generic ample polytope. The point has the marking property, so a recursive success for (57) proves it.

## Two automatic cases

Suppose the initial fan is smooth Fano. If $v$ belongs to a pair of rays summing to zero or to a triple of distinct rays summing to zero, then (57) holds for that $v$. For context see the discussion of centered primitive collections and generic projective bundles in [Araujo et al., §2](https://arxiv.org/pdf/2604.18054v2). The proof below only uses edges of the smooth polar.

Take heights one. At each vertex the heights of the pair lie in $\{-1,0,1\}$. For a triple the list is a permutation of $(1,1,-2)$, $(1,0,-1)$ or $(0,0,0)$, by integrality. Drop the $i$th member of a vertex basis to reach a neighboring vertex across an edge of lattice length $l\ge1$. The change in height on $v$ is $-l c_i$. If $v$ enters the basis, then $c_i=-1$ by smoothness. For the pair this proves the assertion immediately, since at a vertex tight on $-v$ the expansion is already known. For the triple a vertex at height $-2$ on $v$ likewise contains the two other rays. If neither endpoint contains $v$, only a change between $0$ and $-2$ could still violate the bound. At the endpoint with height $-2$ both other rays are tight. At the endpoint with height zero at most one of these two inequalities could have been lost along the edge, so their heights are $1,-1$. The change from $-1$ to $1$ on the entering ray equals the edge length by smoothness, hence $l=2$. Again $|c_i|\le1$.


## Exact recursion

The [checker](sweep.py) operates on the original fan and in dimensions three through six does not read the construction trees. For a face $D$ it takes all maximal cones containing $D$. The other rays in these cones are exactly the rays of the quotient fan on $V(D)$, with their original labels. Smoothness shows that each image is primitive. There are no repeated rays, by the star construction. To express an image in a quotient basis, delete just the $D$ entries from its original coordinate row. These observations allow recursion on sets of original labels, with no further lattice inversions after the initial fan verification.

For each quotient the program tries labels in increasing order, requiring (57) on every basis missing the label. It obtains $T$ from the nonpositive expansion and the distinct lists for $U$ from the others. All required children are checked recursively. A call at a maximal cone succeeds as a point. The code checks the original input lists, smoothness and pairwise distinctness as in [the tree proof](fans.md). Success on a single range only tests distinctness within that range.

For the same input directory as in [the tree proof](fans.md#reproduction), run

~~~sh
python3 sweep.py "$folder" 3 4 5 6 > "$folder/sweep.log"
diff -u sweep.log "$folder/sweep.log"
~~~

The [second transcript](sweep.log) verifies the proposition recursively on each of the 8,630 fans of dimensions three through six. The counts of operations differ from the [first transcript](fans.log) because the order of choice is different. In dimension six alone this second argument uses 4,950 flips instead of 1,148. It gives an independent finite reduction to the same analytic and categorical transfer statements. Neither reduction constitutes external mathematical review of those statements.

## Sevenfolds

**Proposed construction.** All 72,256 smooth toric Fano sevenfolds admit a construction from points by the three operations in [the tree description](fans.md). Hence they inherit the marking property, subject to the transfer arguments above. For existence of a Gamma II collection on smooth toric Fanos by homological mirror symmetry, see [Fang–Zhou, Theorem 6.4](https://arxiv.org/pdf/1903.05300v1#page=22). Our additional statement concerns building such collections by mutations from projective bundle, blowup and standard flip collections. The construction is independent of a choice of thimbles in a mirror.

Use the [same sevenfold input and labels](../toric-list/sevenfold.md). There are 72,254 successes by (57) alone. The other two give a sharp limitation of this particular recursion. **Every** ray has a coordinate of absolute value at least two in some maximal basis. At these two roots use [the short construction trees](exceptions7.jsonl) instead, verified by [the tree checker](fans.py).

* For 26245 undo the blowup at the cone on rays 3 and 8, removing ray 9. The next step removes ray 3 by contracting toward the cone on 4, 8, 9 in the new list.
* For 26254 the first removal is ray 2 for the cone on 4, 7. The next removal is ray 3 for the cone on 5, 6, 9 in the new list.

At each step the checker takes the quotient link separately for the center. Thus each tree has two blowups and seven projectivizations, including the projectivizations in the center subtrees. This does not assert either of the two blowdowns has Fano target. Projectivity follows in the reverse direction by building from points.

~~~sh
python3 sweep.py "$folder" 7 > "$folder/sweep7"
diff -u sweep7.log "$folder/sweep7"
~~~

The [transcript](sweep7.log) counts both kinds of construction. In particular the two trees contribute four blowups and fourteen bundles to the totals. The full range matters for checking inequivalence by signatures and lattice maps. The recursion starts at a Fano fan, but uses both parts of (57) on every descendant.
