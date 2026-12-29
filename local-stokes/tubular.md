# The three tubular E lattices

29 December 2026. Proposed generalization of the [rank-ten calculation](elliptic.md) with AI assistance. The rank-nine case applies to the whole [orthogonal four-plane complement](../homogeneous/sectors/D6P4.json).

Consider the following triples. Write $l$ for the least common multiple of their entries, $r=\sum_i(p_i-1)$ and $n=r+2$.

| Type | $(p_1,p_2,p_3)$ | $r$ | $l$ |
| --- | --- | ---: | ---: |
| $E_6^{(1,1)}$ | $(3,3,3)$ | 6 | 3 |
| $E_7^{(1,1)}$ | $(2,4,4)$ | 7 | 4 |
| $E_8^{(1,1)}$ | $(2,3,6)$ | 8 | 6 |

Use the basis of the three arms of lengths $p_i-1$, from inside out, followed by $c,c'$. Let $E$ be upper unitriangular, with $-1$ along the successive edges in each arm and from its inside end to both centers, and $E(c,c')=2$. All other strict upper entries vanish. Then **every ordered integral basis with upper unitriangular Euler form is in one orbit up to signs and mutations**.

## Root system and product

Set $B=E+E^\mathsf{T}$. Its radical has a basis $a=c'-c$ and $b$ with
$$
 b_{i,j}=(p_i-j)l/p_i\quad(1\le j<p_i),\qquad b_c=l,\quad b_{c'}=0.
$$
Indeed $\sum 1/p_i=1$ gives $Bb=0$. Omitting $c'$ and the outermost vertex of the last arm gives the finite Cartan matrix of the indicated type. These retained vertices with $a,b$ give an integral basis since $p_3=l$. The first center has the maximal affine mark $l$. Its copy is last and differs by $a$. Thus the diagram is the tubular root basis of [Baumeister–Wegener–Yahiatene, §5.4](https://arxiv.org/pdf/1808.05083v5#page=25), with the required order on the central pair for the Coxeter transformation. The integral vectors of square two for $B$ are exactly the lifts of finite roots by the two radical directions.

For a square-two vector $v$ use $s_v(x)=x-B(x,v)v$. For any ordered basis as in the claim the ordered product of these reflections is $C=-E^{-1}E^\mathsf{T}$ in the original coordinates, by triangular substitution in the basis followed by conjugation. Therefore $1-C=E^{-1}B$ has rank $r$ and image over $\mathbb Q$ equal to the common kernel of $E(a,-)$ and $E(b,-)$.

## Minimality and generation

Writing the two center coefficients of a vector as $u,v$, the first kernel condition is $u+v=0$. Then $E(x,x)$ is the sum of the three path forms
$$
 \sum_j x_{i,j}^2-\sum_j x_{i,j}x_{i,j+1}.
$$
For Euler square one, exactly one arm is a nonempty interval of ones or minus ones and the rest vanish. This follows by adjoining zeroes at both ends and taking half the sum of successive squared differences. Modulo $l$, the row $E(b,-)$ is constant $-l/p_i$ along arm $i$ and zero on both centers. An interval of length between 1 and $p_i-1$ has nonzero sum modulo $l$. Hence the image of $1-C$ contains no integral root.

A factorization of $C$ by $k$ reflections has $k\ge r$, since their roots span a space containing the image of $1-C$. Equality would put those roots in that image. Determinant parity excludes $r+1$, so length $n$ is minimal. Generation follows by the [integral lifting argument](elliptic.md#generation-without-a-classification-of-subsystems), which uses only the integral splitting and the irreducible simply laced finite quotient. In detail close the basis under its reflections. The projected roots exhaust the finite roots by shortest-sum reduction. Lift simple roots from this closure and use their span as splitting. The finite group is transitive on roots, so shifts by a fixed radical vector occur either over all finite roots or over none. Reflecting adjacent simple roots with two shifts adds the shifts, and negation changes the sign. The shifts therefore form a subgroup, necessarily the full radical since the original basis generates integrally.

The factorizations are now reduced and generating, so [Theorem 1.3](https://arxiv.org/pdf/1808.05083v5#page=5) gives transitivity. None of the three types is its exceptional case. Reflection moves lift to Euler mutations, since $E(w,v)=0$ for a successive pair $(v,w)$ and thus $s_wv=v-E(v,w)w$. A reflection determines its normalized root up to sign. This proves the claim.

The [finite check](tubular.py) verifies the radicals, orders and all projected root residues independently for each matrix. In the [rank-nine calculation](tubular.log) all 15 nonzero residue pairs modulo four occur among the 126 finite roots. No zero pair occurs.
