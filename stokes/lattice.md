# Integral Stokes decompositions

29 December 2026. Proposed deductions and tests for [Iritani, Conjectures 2.7 and 2.13](https://arxiv.org/pdf/2307.15938v1#page=7). These questions do not require existence of a full exceptional collection. We use his even convention $K=K^0_{\rm top}(X)/\mathrm{tors}$ and the associated even cohomology. In ordinary Chern coordinates put $\Lambda=\operatorname{ch}(K)$. Use $\chi$ for the Euler index pairing on $K$. This lattice is unimodular by Poincaré duality and the universal coefficient theorem, or see the discussion following (2.3) there.

At a convergent point of exponential type, order the whole exponential summands by decreasing $\Im(e^{-i\phi}u)$. Write $P_i$ for the projectors in ordinary Chern coordinates as in [the correspondence argument](correspondences.md), $W_i=\operatorname{im} P_i$, $\Lambda_i=W_i\cap\Lambda$. The projections are along the other summands of this very splitting, and may depend on the admissible lifted phase. The subspaces are semiorthogonal in the indicated order for the complexified Euler form by Iritani (1.7), (2.2).

## Exact criteria

The following are equivalent.

1. Iritani's integral decomposition (2.3) exists.
2. Every $P_i$ preserves $\Lambda$.
3. Each $\Lambda_i$ has rank $\dim W_i$ and its restricted Euler form has determinant $\pm1$.
4. For all but possibly one summand there are $\dim W_i$ vectors of $\Lambda$ in $W_i$ with restricted Euler matrix of determinant $\pm1$.

Indeed (1) identifies each direct summand with its full intersection by uniqueness of components. This proves equivalence with (2). For full-rank intersections, block triangularity gives
$$
         [\Lambda:\bigoplus_i\Lambda_i]^2
                       =\prod_i\left|\det(\chi|_{\Lambda_i})\right|
$$
by taking absolute determinants. This proves equivalence with (3), which implies (4). In (4) put the tested vectors before and after the omitted summand into lists $M_+,M_-$ with unimodular triangular-block diagonal forms. Given $v\in\Lambda$, subtract the unique **integral** combination of $M_+$ that kills $\chi(v,M_+)$, then the unique integral combination of $M_-$ that kills $\chi(M_-,v)$. The latter subtraction preserves the first vanishing. By semiorthogonality and nondegeneracy on each tested block the simultaneous vanishing space is exactly the omitted summand. Thus every vector splits integrally, as required. This argument applies even when that last summand has a large primitive part.

For a rational splitting the index on the left measures the obstruction once the rational spans are known. In particular a single prime in a nonunit determinant obstructs (2.3). For distinct simple exponents the stronger topological Gamma II of Conjecture 2.7 requires that every primitive generator have **positive** Euler square one. In that case the analytic and integral representatives on each line differ by a scalar of square one by normalization. Conversely a normalized integral basis has these squares. If several idempotents share a value, (2.3) tests only their combined space.

The criterion is phase-independent as an existence assertion. At an adjacent mutation, the component to be subtracted is determined by the restriction of the Euler pairing on the block kept fixed. When that restriction is unimodular the subtraction preserves the lattice. The reverse subtraction is integral for the same reason. The Stokes changes of admissible sectors are compositions of these block mutations by [Sanda–Shamoto, Theorem 2.19](https://arxiv.org/pdf/1705.05989v2). The change by a whole turn is a canonical bundle twist and a sign.

## Passage to limits

**Claim.** Suppose $p$ is of exponential type in a connected chart of the convergent big quantum theory with a fixed lift of the calibration. If points of exponential type satisfying (2.3) approach $p$, then (2.3) holds at $p$. The nearby points need not be tame. If their decompositions are realized by ordered semiorthogonal decompositions in the sense of Sanda–Shamoto's subspace comparison, the groups of components also give the corresponding subspace comparison at $p$.

In the last assertion use the full cohomology and the usual total Hochschild comparison, with equalities assumed on that full space nearby. Work in the same smooth Fano throughout. For the lattice assertion use the even connection. More generally the same proof works for the fixed rational structure.

Take the two interior rays and positive margins of the [two-ray proof](README.md#a-rate-filtration-that-persists), which allows cuts of either sign. Group the nearby exponents by the distinct limiting values, in their limiting order. Choose an admissible nearby phase within less than half the loss in angle of the two interior rays. Within each cluster the order is irrelevant. Every flat section in one nearby summand has growth bounded by its exponential times a polynomial on each of those rays, by exponential type and the good-sector splitting. A single sufficiently close point suffices. The transfer estimate absorbs the change of growth rate on the short parameter segment, with no need for uniform polynomial constants at a collision. Thus each nearby grouped prefix lies in the corresponding rate filtration at $p$ on one ray, and each grouped suffix in the other filtration. The dimension bound and continuity of the total multiplicities make both inclusions equalities. Intersecting the two filtrations gives exactly the limiting exponential space by the same argument as in the two-ray proof.

In particular the limiting subspaces in constant coordinates equal the grouped nearby subspaces **exactly**. Their projectors are sums of the corresponding nearby projectors. This proves lattice preservation. For categories, the subcategory generated by a consecutive group is admissible and its projection has Hochschild image the sum of the grouped images by additivity. These are precisely the equalities required.

For a generically semisimple analytic germ, topological Gamma II at a tame point thus gives (2.3) at every exponential-type point accessible from the same connected tame locus with the continued framing. On the tame locus, continuation and crossing changes of basis are as in GGI §4.5. The same conclusion about (2.3) follows from the weaker integral splitting at a tame point. The determinant signs are then unprescribed. In particular the [numerical flag result](../flag-fibrations/main.tex), subject to its analytic inputs, gives both Conjecture 2.7 at tame points and Conjecture 2.13 at all such limits for rational homogeneous spaces. The cellular decomposition identifies the algebraic and topological $K^0$ lattices there, for example by the filtration by cells and the classes of Schubert structure sheaves. At a semisimple collision the normalized idempotent columns themselves persist by [GGI, Proposition 2.5.1](https://arxiv.org/pdf/1404.6407v4), so Conjecture 2.7 there follows as well.

For a Fano bundle of homogeneous flags over a Fano base, the [small horizontal comparison](../flag-bundles/#applications) gives descent at a base point from arbitrarily close scaled points, under the stated exponential-type hypotheses. It does not require a cellular base.

## A class of nonsemisimple examples

Under the hypotheses of the [one residual space argument](two-values.md), (2.3) holds at the small point. One may use Iritani, Remark 2.14, or use the criterion above on the isolated line. The remaining lattice is the appropriate Euler orthogonal of that line, with no computation of primitive generators. In the polygon case of the same argument use the whole exceptional list of line bundles with the single remaining summand omitted, before the common-phase mutations. Its Gram matrix is unitriangular. The block reconstruction and the integral mutations give (2.3) at the common phase.

In particular the [weighted complete intersection calculation](../weighted/) with [the small-point categorical comparison](two-values.md) implies (2.3) for the stated smooth well formed weighted Fano complete intersections of dimension at least two, conditional on those proofs. This includes index one. For ordinary projective complete intersections of index greater than one the corresponding assertion at small zero follows already from [Sanda–Shamoto, Theorem 7.9](https://arxiv.org/pdf/1705.05989v2#page=38).

For **any** Fano with an integral splitting at the small origin for all phases, the result extends along the entire complex anticanonical line on its logarithmic cover. For a divisor parameter $a c_1(X)$, use inverse connection coordinate $t$. The homogeneity equation gives
$$
                 s(a c_1(X),t)= e^{-a\mu}s(0,e^a t)
$$
for each constant framing class, with the indicated lift. This follows also by the divisor equation in (1.5) of Iritani, since each curve monomial acquires $e^{a\langle c_1,\beta\rangle}$ and the degree-zero term acquires $e^{-a\rho}$. Thus the sector at phase $\phi$ corresponds to the origin sector at $\phi-\Im a$ in the $z$ variable, with the same constant lattice. Exponential type is unchanged. In Picard rank one this covers all divisor parameters. It gives no conclusion for a transverse bulk splitting merely from data at a collision.
