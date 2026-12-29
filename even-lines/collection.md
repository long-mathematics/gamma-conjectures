# The full collection and the D-type residual category

Continue with the [two lists](README.md). This part first checks generation and ordering independently of the asymptotic calculation. It then uses the cut implication to prove the two proposed results.

## Ordering the bundles around the residual category

By [Kuznetsov and Smirnov, Theorem 3.1, (3.8) and (3.10)](https://arxiv.org/pdf/2001.04148v3#page=19), one has a full semiorthogonal decomposition
$$
 D^b(Y)=\langle\mathcal R,\mathcal A,\mathcal A(1),\ldots,\mathcal A(r-1)\rangle ,
$$
where $\mathcal R$ is equivalent to the derived category of representations of a Dynkin quiver of type $D_n$, and
$$
 \mathcal A(q)=\langle\mathcal O(q),U^\vee(q),\ldots,
                    \operatorname{Sym}^{n-3}U^\vee(q),S_Y^-(q),S_Y^+(q)\rangle .
$$
The entries in each block have sums $2q+1,\ldots,2q+n-2,2q+2,2q+2$ in our convention.

Twist the whole decomposition to start the rectangular part at $q_0=2-n$. Sort this part by increasing sums. Every inversion consists of completely orthogonal bundles, and the same holds for every pair tied in sum. For the reverse Ext use the given order. For forward Ext apply Borel–Weil–Bott with $\rho=(n-1,n-2,\ldots,1,0)$ in the standard orthonormal coordinates of $D_n$. A repeat in absolute value is singular.

* For $E_{k,d}$ followed by $E_{k',d'}$ with $d,d'>0$, an inversion or tie requires $k'>k$ and $k'+d'<k+d$. In the tensor of the dual of the first with the second, the second coordinates are $k'-k-d+1+j$, $0\le j\le\min(d-1,d'-1)$. They are between $2-d$ and $k'+d'-k-d\le-1$. After adding $n-2$ they duplicate trailing coordinates.
* For $E_{k,d}$, $d>0$, followed by $S_Y^\pm(k+t)$ with $t\ge0$, an inversion or tie requires $d\ge 2t+2$. The shifted second coordinate is $n-1/2+t-d$, among the absolute trailing coordinates $n-5/2,n-7/2,\ldots,1/2$.
* The two spinors in one block are interchanged by an automorphism. The reverse vanishing therefore gives the forward one. A spinor preceding a later twist block cannot tie or invert any of its entries.

Move the initial residual category and all subsequent entries of sum below $3-n$ to the end by inverse Serre rotation. This adds $r$ to the twists and $2r$ to the sums, up to harmless shifts. Move the translated residual category right across the translated entries by mutating that category and leaving the bundles fixed. Its equivalence type is unchanged. Sort the resulting exterior list again. A new inversion between a retained and a translated entry satisfies exactly the preceding weight test, since the smallest translated block twist exceeds the largest retained twist. All sums now lie in $[3-n,3n-4]$. Indeed the maximum in the initial first block was $2-n$, the largest initial sum was $2-n+2r-2$, and the smallest translated sum is at least $2q_0+1+2r$. Each fixed row has one representative for every $k$ modulo $r$ in this interval. The first half by sum is $I_0$ and the second $I_1$. In particular all the labelled classes in the [collision calculation](collision.md) are independent by the Euler pairing and Riemann–Roch.

Move the residual category back left across the second part by inverse moves keeping the bundles fixed. Denote the resulting category by $\mathcal R'$. We have
$$
                \langle (E)_{I_0},\ \mathcal R',\ (E)_{I_1}\rangle
$$
in increasing sum order, with $\mathcal R'\simeq\mathcal R$. Group equal values (2) contiguously within either list. This is possible by the orthogonality on sum ties, since equal values in the lists have equal sums. In particular every nonzero group has identity Euler matrix.

Now take $\phi=-\pi/2-\theta$. Within the first list sort the groups by decreasing $\Im(e^{-i\phi}u)=\Re(e^{i\theta}u)$ by moving the next desired group to the front, right-mutating the groups passed over. Within the second list work backwards, taking the next desired last group to the end by the inverse operations. These give actual exceptional bundles or complexes in each group, with the same internal Euler form, since block mutation through an admissible category is an equivalence on the moving component. Here one moves an entire group of mutually orthogonal objects together. At the level of classes the first procedure preserves each desired prefix span of original labels, by triangular subtraction from the unchosen groups. The second preserves each desired suffix span. The center remains $\mathcal R'$.

## The categorical Stokes comparison

At the small point use exponential type by [Chen, Theorem 1.3](https://arxiv.org/pdf/2409.03922v2) and the canonical sector splitting of [Sanda–Shamoto, Proposition 2.2 and Definition 3.5](https://arxiv.org/pdf/1705.05989v2). Use the two rays $t=s e^{i(\theta+\sigma\pi)}$, so the $z=1/t$ arguments are $\phi+\pi/2$ and $\phi-\pi/2$, inside the good sector. The A-side summands $W_u$ in constant cohomology coordinates have ranks the multiplicities of $u$ in (2), and $n$ for zero.

Fix a cut $c$ as in [§2](README.md). If $\ell$ kills the $W_u$ above the cut, then $\ell M_Y(t)v=O(e^{cs})$ for all constant $v$. Indeed the direct sectorial decomposition is asymptotic to an invertible formal comparison (a meromorphic change of lattice would only cost powers). On each remaining summand the inverse fundamental matrix has exponential $e^{tu}$ times a moderate factor, since the twisted system is regular singular. The strict cut absorbs all polynomial and logarithmic powers. Equivalently apply the dual Stokes filtration on this sector.

By the cut implication the original Gamma classes of the labels above the cut lie in the span of the corresponding $W_u$. Equality follows by independence and the multiplicity count. This holds for the whole prefix filtration in $I_0$ and the whole suffix filtration in $I_1$, since decreasing growth on the second ray is reverse height order. These are also the spans in the mutated decomposition just constructed.

The Stokes summands are semiorthogonal for the framed pairing, in this order. So are the categorical images by [Sanda–Shamoto, Lemma 5.1 and §4](https://arxiv.org/pdf/1705.05989v2). On each side the diagonal block pairings are nondegenerate since the total pairing is nondegenerate and block triangular. A prefix summand is recovered by imposing left orthogonality to the preceding prefix inside the enlarged prefix. For a suffix use right orthogonality to the later suffix. The middle subspace is the simultaneous orthogonal of the two entire sides in those respective slots. This identifies every group, including the center. Here the Hochschild images of the exterior groups become the spans of $B_Y(E)$ for their mutated generators by Sanda–Shamoto, Lemma 6.11. The residual category has a full exceptional system as well. Taking the components themselves as frames proves the required equality in Definition 5.2.

The induced integral splitting follows by the projection kernels, or by the full collection on the cellular variety. For the anticanonical line use [the grading rotation argument](../stokes/lattice.md).

## From groups to individual columns

This last step uses the extra numerical Gamma II hypothesis in [the statement](README.md). Convergence and generic semisimplicity for the germ can be taken from [Li, Liu, Yu and Zhang](https://arxiv.org/pdf/2610.28418v1), also see [Perrin–Smirnov, §5.4](https://arxiv.org/pdf/2112.12436v2) for the type $D$ deformation.

Choose a sufficiently close tame marking with admissible phase arbitrarily near $\phi$. The grouped spans in constant coordinates equal those just determined, by the [two-ray comparison](../stokes/README.md#a-rate-filtration-that-persists). To use that comparison only for spans, use the tame calibrated basis from GGI, Proposition 2.5.1. The growth estimates there require no categorical realization of this basis. The only further information needed is that these individual normalized classes have integral indices. This is supplied conditionally by the numerical result cited above.

The lattice in each group is the full intersection with $K_0(Y)$ in Gamma coordinates, since the constructed full collection including a basis of $\mathcal R'$ is an integral basis of the whole lattice. An analytic list in that intersection is itself a basis by its upper unitriangular Euler matrix and unimodularity of the reference block. The nonzero block matrices are identities. Thus their integral square-one vectors are just signed coordinate vectors, and the analytic order is realized by shifts and permutations of the mutually orthogonal objects.

In the center write $E$ for the Euler form and $B=E+E^\mathsf{T}$. In a suitable order of the simple representations $E$ has diagonal one and one entry $-1$ above the diagonal on each arrow, all other entries zero. Hence $B$ is the $D_n$ Cartan form. In the even-coordinate-sum lattice in $\mathbb Z^n$ the vectors of square two are exactly the roots $\pm e_i\pm e_j$ with $i\ne j$.

For any integral semiorthonormal basis $v_1,\ldots,v_n$ in this fixed lattice the product of the reflections $s_{v_j}(x)=x-B(x,v_j)v_j$, in order, is the same operator. In basis coordinates with Euler matrix $S$ it is $-S^{-1}S^\mathsf{T}$, since applying the reflections from last to first solves $Sy=-S^\mathsf{T}x$. This formula transforms by similarity under basis change. In the simple basis it is a Coxeter element. Its difference from the identity has full rank because $S+S^\mathsf{T}$ is invertible, so any such factorization into $n$ reflections is reduced. Apply [Baumeister, Dyer, Stump and Wegener, Theorem 1.3](https://arxiv.org/pdf/1402.2500v1). All the ordered factorizations lie in one Hurwitz orbit. On adjacent columns the move is realized by
$$
             (v,w)\longmapsto(w,v-E(v,w)w)=(w,s_w v).
$$
The lifted roots are unique up to individual signs. Categorical mutations inside $\mathcal R'$ and shifts therefore realize the actual analytic center as well. These operations leave all other groups unchanged. This proves the conditional Gamma II assertion.
