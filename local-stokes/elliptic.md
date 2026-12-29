# A direct check of the two hypotheses for the elliptic block

29 December 2026. This is an alternative argument for the corank-two case of [the integral orbit theorem](orbit.tex). Its inputs are the bilinear matrix and the Hurwitz theorem. It does not require the analytic identification of a local quantum connection. In particular, a computation giving this **whole** integral pairing as a central complement could use this argument directly.

Let $H$ have basis in the order of three arms of lengths $1,2,5$, each from inside out, followed by $c,c'$. The upper unitriangular form $E$ has $-1$ above the diagonal on successive edges of each arm and from each inside vertex to both centers. The entry at $c,c'$ is 2. All other strict upper entries vanish. Set $B=E+E^\mathsf{T}$. A root means an integral vector of $B$-square two. Set
$$
    a=c'-c,\qquad b=(3,4,2,5,4,3,2,1,6,0)^\mathsf{T}.
$$
These span the radical $R$ of $B$. Indeed they are killed by $B$, and together with the coordinate vectors other than $c'$ and the outermost long-arm vertex they form an integral basis. On those eight coordinates $B$ has the positive definite Cartan matrix of $E_8$.

The first nine nodes give its affine diagram, with null relation having the coefficients of $b$. The last vertex duplicates the unique maximal mark six by adding $a$. Thus the basis is tubular elliptic of type $E_8^{(1,1)}$ in [Baumeister, Wegener and Yahiatene, Definition 5.9 and Example 5.12](https://arxiv.org/pdf/1808.05083v5#page=25). The central pair is last, in the order used in [§5.5](https://arxiv.org/pdf/1808.05083v5#page=29). Their [Theorem 1.3](https://arxiv.org/pdf/1808.05083v5#page=5) gives transitivity on **reduced generating** reflection factorizations of this Coxeter transformation. These two qualifications need separate checks. Example 5.22 there shows why generation matters.

## Reduced by a residue calculation

For a root $v$ put $s_v x=x-B(x,v)v$. In any integral basis with upper unitriangular Euler form the ordered product of its reflections is the same operator
$$
                   C=-E^{-1}E^\mathsf{T}.
$$
In such coordinates this follows by applying the reflections from the last to the first and solving the triangular equations for the answer. The right side transforms by similarity under congruence. Hence
$$
          1-C=E^{-1} B,\qquad
          \operatorname{im}(1-C)=\{x:E(R,x)=0\}
$$
over $\mathbb Q$, of dimension eight. Inclusion follows by multiplication by $R^\mathsf{T}E$ and equality by dimension.

**There is no integral root in this image.** For coordinates $(x_1,\ldots,x_8,p,q)$, the equation $E(a,x)=0$ gives $p+q=0$. The square $E(x,x)$ then splits as the sum of the three positive definite path forms
$$
                 \sum_{i=1}^l t_i^2-\sum_{i=1}^{l-1}t_i t_{i+1}.
$$
Twice a path form is the sum of the squared successive differences after adjoining a zero at each end. Thus square one forces a single signed interval of ones in one arm, with all other arm coordinates zero. But the row of $E(b,-)$ is
$$
                (3,\ 4,-2,\ 5,-1,-1,-1,-1,\ -6,0).
$$
No nonempty interval sum in one of the three arms vanishes modulo six. This proves the claim.

For a product of $k$ root reflections, the image of one minus the product lies in the span of its $k$ roots. Indeed the reflections act trivially on the quotient by their common span. Thus $k\ge8$, and at equality that span would be the image, contrary to the claim. The determinant is positive, so nine reflections are impossible. The displayed ten reflections therefore have minimal length. This proof also applies to every other semiorthonormal basis, since the product is the same.

## Generation without a classification of subsystems

In fact **any** set of roots spanning $H$ integrally generates the full reflection group. Close the set under reflections in its members and call the resulting set $\Psi$. Negatives are included. For any newly obtained root its reflection belongs to the original generated group by conjugacy.

Project to $H/R$. The projection of $\Psi$ contains every integral vector of square two there. To see this, write such a vector as a shortest sum of projected roots in $\Psi$, using signs freely. If it takes at least two summands, some pair has negative pairing by expanding the square. A pairing of $-2$ means they cancel by positive definiteness. At $-1$ their sum is the reflection of one in the other. Both shorten the sum, and these are the only negative possibilities.

Choose lifts in $\Psi$ of the eight finite simple roots. Their span splits the projection over the integers. Use it to identify the lattice with the finite root lattice plus $R$. Reflections in the lifts give the entire finite Weyl group acting trivially on $R$ and preserving this splitting. It acts transitively on the finite roots. For an elementary verification, the positive and negative parts of a square-two vector in simple coordinates cannot both be nonzero because the off-diagonal entries are nonpositive and the lattice is even. For a nonnegative root choose a simple root of positive pairing and reflect to lower the height unless the root is already simple. Adjacent simple roots are conjugate through their sum. The diagram is connected.

It follows that if $\alpha+u\in\Psi$ with $u\in R$, then $\beta+u\in\Psi$ for every finite root $\beta$. The set of such $u$ contains zero and is closed under negation. For two shifts $u,v$ choose adjacent finite simple roots $\alpha,\beta$. Then
$$
               s_{\beta+v}(\alpha+u)=\alpha+\beta+u+v,
$$
so it is closed under addition. The shifts generate $R$ because the original set spans $H$ over the integers. Thus every shift occurs, and $\Psi$ contains all roots. In particular the ten members of every integral semiorthonormal basis give a generating factorization.

Now apply Theorem 1.3 cited above. A Hurwitz move on reflections is induced by $(v,w)\mapsto(w,v-E(v,w)w)$ on adjacent columns because $E(w,v)=0$. Reflections determine their roots up to sign by the image of $1-s_v$ and the square condition. This proves the required single orbit in the fixed lattice. It says nothing about whether the exterior classes have been realized by exceptional objects.

## Independent finite checks

[elliptic.py](elliptic.py) builds the matrix directly, checks the radical, rank and Coxeter identity, and generates the 240 roots in the finite part by simple reflections. It records the pair of residues $E(a,x),E(b,x)$ modulo six, well-defined on projected roots since $E(a,b)=-6$. The [log](elliptic.log) exhibits all 35 nonzero residue pairs and no zero pair. In each of the 24 primitive pairs there are six roots. The eight pairs of gcd two each have nine, and the three pairs of gcd three each have eight.

As a control, replacing $c'$ by $c+5a$ preserves the **symmetric** matrix. The new span has index five and the Euler matrix changes. This explains why a symmetric matrix match alone would be inadequate.
