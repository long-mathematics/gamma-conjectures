# Gamma II questions and review status

30 December 2026

This is a map of the claims in this repository. Several rows overlap. An open item here describes a gap in this program, without making a priority claim about the literature.

[Galkin, Golyshev and Iritani, Conjecture 4.6.1](https://arxiv.org/pdf/1404.6407v4#page=35) assume a Fano manifold with a convergent semisimple quantum product at some point and an existing full exceptional collection. They ask whether **some** full exceptional collection gives the ordered asymptotic basis via the Gamma class and modified Chern character. The choice of point and admissible phase is addressed in Remark 4.6.3. A failure for a particular list or mutation search leaves the existence question open.

## Open families

| Question | What is missing |
| --- | --- |
| Symplectic Grassmannians $\operatorname{IG}(k,2n)$ in arbitrary rank | The intermediate cases without a proposed comparison here are $4\le k<n$ at $n=8,9$ and $3\le k<n$ for $n\ge10$. Match the ordered analytic classes to objects of a full exceptional collection. For the Lagrangian boundary $k=n$ see the separate [sector criterion](sector-blocks/). |
| Symplectic partial flags in arbitrary rank | [Theorem 2 of the rank-six paper](rank-six/) reduces a nonempty dimension set to its largest dimension. It does not realize the classes on that maximal quotient. |
| General rational homogeneous spaces $G/P$ | The [numerical result](flag-fibrations/) still requires a categorical lift. In particular, the complete-flag constructions leave other orthogonal and exceptional partial flags to address. |
| General Fano manifolds under the hypotheses above | The [reconstruction criterion](archive/gamma-ii-reconstruction.md) requires analytic data and a candidate collection. A full general argument or a counterexample is missing. |

### Rank seven

The [cyclic divisor calculation](sector-blocks/check.log) gives the following comparison sizes at the small point. Each nonzero value in this table is simple. A seed is one representative per rotation orbit. The number of dimension sets with maximum $k$ is $2^{k-1}$. Some of these already have other constructions.

| $k$ | Rank of $K_0$ | Index | Nonzero seeds | Zero multiplicity | Dimension sets |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 84 | 13 | 6 | 6 | 2 |
| 3 | 280 | 12 | 23 | 4 | 4 |
| 4 | 560 | 11 | 50 | 10 | 8 |
| 5 | 672 | 10 | 67 | 2 | 16 |
| 6 | 448 | 9 | 49 | 7 | 32 |
| 7 | 128 | 8 | 16 | 0 | 64 |

For $k=3$ the [new comparison](rank-seven/) isolates 23 seed columns, obtains an identity central pairing and verifies a word of 50,422 elementary mutations. For $k=4$ the [560-column comparison](rank-seven/#four-planes) uses 50 seeds, an integral congruence to the full two-center elliptic $E_8$ form and 173,365 mutations. For $k=5$ the [672-column comparison](rank-seven/#five-planes) uses 67 seeds, an identity central pairing and 286,166 mutations. For $k=6$ the [448-column comparison](rank-seven/#six-planes) uses 49 seeds, all 26,250 possible ordered central bases up to signs, and 130,161 mutations. The analytic and categorical inputs remain under review.

The $k=1$ quotient is projective space. For $k=4$ the full computed central symmetrization has a two-dimensional radical. Review the [reducedness and generation argument](local-stokes/elliptic.md) used to compare its infinitely many bases. For $k=6$ the origin factor has length four inside a zero space of dimension seven. In this case the entire seven-dimensional complement has positive definite symmetrization of determinant 40. The definite enumeration does not apply unchanged to the four-plane case. An Euler eigenvalue calculation alone gives no Gamma column.

## Proposed proofs with outstanding review

| Family | Main check |
| --- | --- |
| [Toric Fanos with opposite rays spanning codimension at most one](flips/paired.md) | Check the [twist list](toric-list/paired.md), the height variation on all faces and both terminal intervals in (59). The [principal line](toric-list/paired.md) concerns a particular real marking. |
| [Standard flips in simple VGIT and constructions on smooth toric Fanos through dimension seven](flips/) | Review the GYY specialization, the [two boundary constants](flips/family.md), the coalescing groups and [non-Fano inputs](blowups/radius.md). Recheck the [fan reductions](flips/fans.md) including projectivity and center identification, and the [one-ray criterion](flips/sweep.md) with its [two sevenfold exceptions](flips/sweep.md#sevenfolds). |
| [Ordinary Grassmann and partial flag bundles in vector bundles](flag-bundles/grassmann.md) | Check [the reverse convergence argument](flag-bundles/convergence.md), virtual pullback (40a), section class (41), absolute convergence under (42), and (46) on repeated eigenspaces. |
| [Projective bundles of vector bundles over Fano bases](flag-bundles/projective.md) | Check the analytic factorization from Iritani–Koto, the determinant lift and each phase in (39), the two half-sectors and the mutations. Both base and total space are assumed Fano. |
| [Fano blowups with smooth connected Fano center](blowups/germs.md) | For the [small case](blowups/collection.md) check the two simple-spectrum hypotheses, the [normalization on each angular lift](blowups/satellite.md), estimate (24) on the faster subspace and the two orders of mutations. Check the [repeated-spectrum extension](blowups/coalescence.md) and its uniform bounds. Audit the [convergence proof](blowups/analytic.md), especially (32) and the recovery of the original variables. In the general case check [the dual growth bound](stokes/arcs.md), (34) on the quotient, the lift in (36), the limit in (37) and the sorting of the two ends. |
| [Even orthogonal two-planes in all ranks $n\ge4$](even-lines/) | Challenge the sign, the anti-invariant calibration, the cubic separation and triality. The categorical block proof is separate from the numerical Gamma II input for individual indices. |
| [Odd orthogonal two-planes in all ranks $n\ge3$](odd-lines/) | Check the Wronskian and Laplace formula in full cohomology, the spinor sector, the shifted weights and the two orders on the helix. For [jumps of one or two in odd orthogonal flags](odd-lines/relative.md), check the normalization of the relative spinor and the sign of the section element. |
| [All $B_4,B_5,B_6,D_4,D_5,D_6$ flags, at least 119 types of $B_7$, 193 types of $B_8$, 175 types of $B_9$, all 127 types of $D_7$, 211 types of $D_8$, 407 types of $D_9$ and all 63 types of $E_6$](homogeneous/sectors/) | Check the [integral involution argument](homogeneous/sectors/fold.md) at the double values of $E_6/P_2$, $D_5/P_3$, $D_6/P_3$ and $D_6/P_4$, the [elliptic center](local-stokes/tubular.md), the 160 columns for $B_6/P_3$, the 240 columns for $B_6/P_4$, the 192 columns for $B_6/P_5$, the [symmetric tensor calculation](homogeneous/sectors/joint.md) at $B_6/P_6$, the 216-column comparison for $E_6/P_3$, the [720-column comparison](homogeneous/chain.md) and [indefinite residual form](local-stokes/wild.md) for $E_6/P_4$, the [quadrangle comparison](homogeneous/sectors/quadrangle.md) for $D_7/P_4$, the rank-twelve centre of $B_9/P_3$ and the [line-valued quadric refinement](homogeneous/similitudes.md). |
| [All $F_4$ flags, 74 types of $E_7$ and adjoint $E_8/P_8$](homogeneous/sectors/) | Audit nearby integrality, rotation, the sector inputs and the two bundle transfers. The $E_8/P_8$ center uses [finite reflection transitivity](homogeneous/sectors/finite.md). |
| [Cayley plane and Freudenthal variety](homogeneous/) | Check the Lie normalization, the two auxiliary sectors, the zero-block marking and the reference on the parabolic. The [reverse calculation](homogeneous/audit.md) tests both stabilizers directly. |
| [Even-dimensional intersections of two quadrics](gamma-ii-quadrics/) | The fourfold uses Hu's calculation. In dimension $2n\ge6$ audit the [signed primitive correlator](hu-special-correlator/) $(-1)^n/2$, especially specialization, gluing and twisted localization, then the analytic comparison. |
| [Complete and consecutive symplectic flags](symplectic-flags/), [ranks four and five](ranks-four-five/), [rank six and lower ranks](rank-six/) | Check horizontal multiplication, uniform asymptotics, the integrality input, common phase and identification of the reference classes. |
| [Symplectic three-planes in rank eight and the four dimension sets ending at 3](homogeneous/sectors/#symplectic-three-planes) | Review the 32 sector columns, integrality, twist and the 131,361 mutations. |
| [Symplectic three-planes in rank nine and the four dimension sets ending at 3](homogeneous/sectors/#symplectic-three-planes) | Review the 42 sector columns, integrality, twist and the 288,764 mutations. |
| [Two-planes, the threefolds $V_5$ and $V_{22}$, and projective bundles over odd quadrics](seven/) | Check the central limit and exceptional objects, reflection normalization, and the winding argument, respectively. |
| [Ordinary partial flags, complete classical flags, $G_2$ and the stated fibrations](flag-fibrations/) | Check transfer at repeated fiber values and the base hypotheses of each application. The [adjoint fivefold argument](g2/) has separate absolute and relative parts. |

## Arithmetic and topological tests

The [number-field reduction](arithmetic/) would allow the universal comparison to be tested on varieties defined over number fields. The [Hodge-marked variant](arithmetic/hodge.md) uses extra hypotheses. The [topological conjectures](stokes/lattice.md) ask for an integral splitting, or for normalized integral columns in the semisimple case. The [correspondence argument](stokes/correspondences.md) addresses rational kernels, and the [product proof](stokes/products.md) rules out hiding an integral obstruction by taking products. The universal integrality and categorical questions remain open.

## Related small-point comparison

The [Stokes specialization argument](stokes/) passes from nearby tame Gamma II realizations to semiorthogonal components at a collision. The [weighted complete intersection application](stokes/two-values.md) identifies the residual subcategory by orthogonality. Neither step constructs the individual members of a missing exceptional collection.

## Stronger questions

The [fixed-reference problem](parabolic-orbits/) asks for a word of mutations from a specified collection. [Projective cancellation](block-rotation/) asks for descent of actual subcategories after a refinement. [Simultaneous comparison](quotient-flags/) distinguishes a single local marking from separate analytic paths. These restrictions can fail for a particular construction while Gamma II still holds. In particular, classes alone do not determine descent of given objects, as the example in [Section 14 of the flag-fibration draft](flag-fibrations/) illustrates.
