# Sector comparisons for classical and exceptional flags

30 December 2026. Proposed conditional Gamma II results with AI assistance. Independent review is outstanding.

**Claim subject to the inputs below.** Gamma II holds for the quotients in the table. Using the bundle transfers in [the flag-fibration argument](../../flag-fibrations/main.tex), this gives all nonempty flag types of $B_4,B_5,B_6,D_4,D_5,D_6,F_4$, at least 119 types of $B_7$, 193 types of $B_8$, 175 types of $B_9$, all 127 types of $D_7$, 211 types of $D_8$, 407 types of $D_9$, all 63 types of $E_6$ and 74 of 127 of $E_7$. The last four $E_6$ types use both a [length-two Jordan chain](../chain.md) and [mutation transitivity for an indefinite form](../../local-stokes/wild.md). The table also includes the adjoint $E_8/P_8$ with a rank-eight central lattice. The [diagram argument](fold.md) treats the repeated exterior values of $E_6/P_2$, $E_6/P_4$, $D_5/P_3$, $D_6/P_3$, $D_6/P_4$, $D_7/P_3$, $D_7/P_4$, $D_7/P_5$, $D_8/P_3$ and $D_9/P_3$. We include $G_2/P_2$ as a control with a [separate construction](../../g2/). The calculation here uses an integrality assertion. The [minuscule proof](../) has a different argument for identifying classes.

## Data

We use the omitted node in [these Cartan conventions](../reference.md). The two long simple roots of $F_4$ are 1 and 2. In each row $N$ is the number of Schubert cells, $f$ the dimension, $r$ the index, $s$ the size of the sector, $m$ the multiplicity at zero, $p$ the first twist, and $c$ the number of exterior columns before insertion.

| Quotient | $N$ | $f$ | $r$ | $s$ | $m$ | $p$ | $c$ | Mutations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [G₂/P₂](G2P2.json) | 6 | 5 | 3 | 2 | 0 | −1 | 6 | 10 |
| [F₄/P₁](F4P1.json) | 24 | 15 | 8 | 3 | 0 | −4 | 24 | 351 |
| [F₄/P₂](F4P2.json) | 96 | 20 | 5 | 19 | 1 | −2 | 15 | 5,088 |
| [F₄/P₃](F4P3.json) | 96 | 20 | 7 | 13 | 5 | −3 | 48 | 4,013 |
| [F₄/P₄](F4P4.json) | 24 | 15 | 11 | 2 | 2 | −6 | 2 | 377 |
| [E₆/P₂](E6P2.json) | 72 | 21 | 11 | 6 | 6 | −6 | 6 | 3,600 |
| [E₆/P₃](E6P3.json) | 216 | 25 | 9 | 24 | 0 | −4 | 216 | 25,320 |
| [E₆/P₄](E6P4.json) | 720 | 29 | 7 | 101 | 13 | −4 | 707 | 285,977 |
| [B₄/P₂](B4P2.json) | 24 | 11 | 6 | 4 | 0 | −3 | 24 | 357 |
| [B₄/P₃](B4P3.json) | 32 | 12 | 5 | 6 | 2 | −2 | 0 | 616 |
| [B₄/P₄](B4P4.json) | 16 | 10 | 8 | 2 | 0 | −4 | 16 | 159 |
| [B₅/P₂](B5P2.json) | 40 | 15 | 8 | 5 | 0 | −4 | 40 | 1,079 |
| [B₅/P₃](B5P3.json) | 80 | 18 | 7 | 11 | 3 | −3 | 0 | 3,945 |
| [B₅/P₄](B5P4.json) | 80 | 18 | 6 | 13 | 2 | −3 | 7 | 4,003 |
| [B₅/P₅](B5P5.json) | 32 | 15 | 10 | 3 | 2 | −5 | 0 | 695 |
| [B₆/P₃](B6P3.json) | 160 | 24 | 9 | 17 | 7 | −4 | 0 | 15,749 |
| [B₆/P₄](B6P4.json) | 240 | 26 | 8 | 30 | 0 | −4 | 240 | 37,108 |
| [B₆/P₅](B6P5.json) | 192 | 25 | 7 | 27 | 3 | −3 | 3 | 22,072 |
| [B₆/P₆](B6P6.json) | 64 | 21 | 12 | 5 | 4 | −6 | 2 | 2,835 |
| [B₇/P₃](B7P3.json) | 280 | 30 | 11 | 25 | 5 | −5 | 11 | 48,320 |
| [B₇/P₆](B7P6.json) | 448 | 33 | 8 | 56 | 0 | −4 | 448 | 121,611 |
| [B₇/P₇](B7P7.json) | 128 | 28 | 14 | 9 | 2 | −7 | 0 | 11,625 |
| [B₈/P₃](B8P3.json) | 448 | 36 | 13 | 34 | 6 | −6 | 442 | 122,700 |
| [B₈/P₈](B8P8.json) | 256 | 36 | 16 | 16 | 0 | −8 | 256 | 46,599 |
| [B₉/P₃](B9P3.json) | 672 | 42 | 15 | 44 | 12 | −7 | 660 | 260,975 |
| [D₅/P₃](D5P3.json) | 80 | 15 | 6 | 13 | 2 | −3 | 2 | 3,639 |
| [D₆/P₃](D6P3.json) | 160 | 21 | 8 | 20 | 0 | −4 | 160 | 13,527 |
| [D₆/P₄](D6P4.json) | 240 | 22 | 7 | 33 | 9 | −4 | 231 | 31,649 |
| [D₇/P₃](D7P3.json) | 280 | 27 | 10 | 28 | 0 | −5 | 280 | 43,902 |
| [D₇/P₄](D7P4.json) | 560 | 30 | 9 | 60 | 20 | −6 | 540 | 170,904 |
| [D₇/P₅](D7P5.json) | 672 | 30 | 8 | 84 | 0 | −4 | 672 | 230,236 |
| [D₈/P₃](D8P3.json) | 448 | 33 | 12 | 37 | 4 | −6 | 236 | 115,908 |
| [D₉/P₃](D9P3.json) | 672 | 39 | 14 | 48 | 0 | −7 | 672 | 265,672 |
| [E₇/P₁](E7P1.json) | 126 | 33 | 17 | 7 | 7 | −9 | 11 | 11,454 |
| [E₇/P₂](E7P2.json) | 576 | 42 | 14 | 41 | 2 | −7 | 574 | 174,448 |
| [E₈/P₈](E8P8.json) | 240 | 57 | 29 | 8 | 8 | −15 | 13 | 42,350 |
| [C₈/P₃](C8P3.json) | 448 | 36 | 14 | 32 | 0 | −7 | 448 | 131,361 |
| [C₉/P₃](C9P3.json) | 672 | 42 | 16 | 42 | 0 | −8 | 672 | 288,764 |

## Analytic and geometric inputs

1. Use the full exceptional collection, the line twist $L$ and the Euler form $G$ of [the reference calculation](../reference.md). This uses [Samokhin and van der Kallen, v5](https://arxiv.org/pdf/2407.13653v5), including the comparison with objects on the full flag. The argument identifying the projected characters applies to arbitrary maximal quotients. The divisor rule allows all coroot degrees in these examples. The separate [Weyl localization test](../euler.py) agrees for both $G$ and $L$ on the Demazure inputs. The [dual Schubert construction](../schubert.md) recovers the same reference without enumerating the Demazure weights. On $E_8/P_8$, $B_6/P_6$, $B_7/P_7$, $D_7/P_3$, $B_8/P_8$, $B_7/P_3$, $C_8/P_3$, $C_9/P_3$, $D_8/P_3$, $E_7/P_2$, $B_8/P_3$, $E_6/P_4$, $D_9/P_3$, $D_7/P_5$, $B_7/P_6$, $D_7/P_4$ and $B_9/P_3$ it supplies the primary reference, with a [K-theoretic localization check](../schubert_weyl.py) from other words.
2. Use numerical Gamma II for flag manifolds in [the flag-fibration argument](../../flag-fibrations/main.tex) and the specialization of isolated simple outgoing solutions as in Lemma 6 of [the ranks four and five manuscript](../../ranks-four-five/main.tex). The required conclusion is integrality of normalized Gamma-framed indices for a nearby tame basis and of the isolated outgoing columns in the small limit, up to signs. Convergence and generic semisimplicity are as in [Li, Liu, Yu and Zhang](https://arxiv.org/abs/2610.28418v1). For specialization, take a ray from a simple pole missing the others. In the Laplace equation the normalized regular germ and its continuation on any compact initial path vary continuously by simplicity and separation. At infinity the coefficient is uniformly $O(1/|\lambda|)$, giving a uniform polynomial bound on the tail. Thus the Laplace solutions, and then their framing columns, have continuous limits. The discrete lattice makes them locally constant up to signs. This does not require resolving the Stokes paths internal to the cluster at zero.
3. Apply the outgoing sector proposition of [the rank-six paper, §3](../../rank-six/main.tex) with the ample generator in place of the Plücker line. Its proof uses $c_1=r c_1(L)$, the grading modulo $r$, the calibration at zero logarithm, separation of the exterior poles and the mutation rule of [GGI, §2.6](https://arxiv.org/pdf/1404.6407v4). Indeed $s_{L^jv}(t)=e^{2\pi i j\mu/r}s_v(e^{-2\pi i j/r}t)$ with $t=1/z$. The angular width $2\pi/r$ is less than $\pi$ in every row. The two half-plane sweeps in that proposition use just these conditions, with all remaining poles in a disk about zero after perturbation. In particular the result concerns a mutation of one nearby tame list. The different twists need not be outgoing at the same phase.

For $E_6/P_2$, $E_6/P_4$, $D_5/P_3$, $D_6/P_3$, $D_6/P_4$, $D_7/P_3$, $D_7/P_4$, $D_7/P_5$, $D_8/P_3$ and $D_9/P_3$, replace the simple-pole steps in inputs 2 and 3 by the [two-ray and involution argument](fold.md). It requires the same nearby integrality. The double groups give six columns per sector from four distinct values for $E_6/P_2$, 101 from 57 for $E_6/P_4$, thirteen from nine for $D_5/P_3$, twenty from fifteen for $D_6/P_3$, thirty-three from twenty-two for $D_6/P_4$, twenty-eight from twenty-two for $D_7/P_3$, sixty from forty-three for $D_7/P_4$, eighty-four from fifty-four for $D_7/P_5$, thirty-seven from thirty for $D_8/P_3$ and forty-eight from forty for $D_9/P_3$. Apply the following polynomial and continuation calculations on each parity separately, restoring the full coordinates before the final calibration. In the other cases apply them directly.

At $B_6/P_6$ use [joint recovery of an integral pair](joint.md), which gives five columns from four distinct nonzero values per sector by isolating the entries of a symmetric tensor. The small quantum product is semisimple. The two columns in the repeated value are determined up to signs and permutation. This uses no diagram symmetry.

Except for the separately described $B_6/P_6$, in the direct calculation or in each parity separately, the exact characteristic polynomial is $x^m P(x^r)$ with $P$ squarefree of degree $s$ and $P(0)\ne0$. The kernel dimension of the divisor operator is $m$ except in the plus calculation of $E_6/P_4$, where it is $m-1$ and the [length-two chain](../chain.md) is used in the resolvent and the error test. Here $s,m$ in the polynomial description refer to the summand under consideration. Diagonalizability of the operator at zero would not by itself imply that the local algebra is reduced. We use only the separated nonzero poles and the entire remaining span.

Take the sector of center $11/100$ and half width $\pi/r$, with outgoing phase $\phi=13/100$ in radians, subject to the following exceptions. For $E_6/P_4$ both center and phase are $8442/100000$, for $E_8/P_8$ both are $5752/100000$, for $E_7/P_2$ both are $16883/100000$, for $C_9/P_3$ both are $19006/100000$, for $C_8/P_3$ both are $10238/100000$, for $B_7/P_6$ both are $12156/100000$, for $B_7/P_3$ both are $11608/100000$, for $B_7/P_7$ both are $16814/100000$, for $B_8/P_3$ both are $13526/100000$, for $B_8/P_8$ both are $16677/100000$, for $D_7/P_3$ both are $27226/100000$, for $D_7/P_4$ both are $22979/100000$, for $B_9/P_3$ both are $7498/100000$, for $D_7/P_5$ both are $19828/100000$, for $D_8/P_3$ both are $9690/100000$, and for $D_9/P_3$ both are $13389/100000$. The $s$ columns of $D$ are its normalized indices in decreasing order of $\Im(e^{-i\phi}u)$. Use the full calculation in [the transport note](../../rank-seven/transport.md), replacing the Schubert and character input by [the Cartan construction](../reference.md), including the cocharacter $2\rho^\vee$. The moduli are below 50 and the height tests against other distinct values, including zero when present, are strict in ball arithmetic. The residue degree blocks give the Fourier coordinates of the integrated Laplace equation. At a simple pole the diagonal of the grading in these coordinates vanishes by skew-adjointness, and the initial vector is normalized by its Poincaré square. The two segments end at $u+110d$ and $384d$ for $d=e^{i\phi}$. The second is beyond all poles in projection. The transport estimates with step ratios below $3/8$ and the calibration bound from order 320 apply unchanged. The programs check the hypotheses on norms, dimension, order and inverse matrices. The calibrated twist and half-turn pairing are also tested.

| Quotient | Transport bits | Taylor order | Upper bound for final coordinate radii |
| --- | ---: | ---: | ---: |
| G₂/P₂ | 920 | 500 | $2^{-749}$ |
| F₄/P₁ | 920 | 500 | $2^{-632}$ |
| F₄/P₂ | 920 | 500 | $2^{-172}$ |
| F₄/P₃ | 920 | 500 | $2^{-204}$ |
| F₄/P₄ | 920 | 500 | $2^{-653}$ |
| E₆/P₂ | 920 | 500 | $2^{-549}$ |
| E₆/P₃ | 1320 | 770 | $2^{-183}$ |
| E₆/P₄ | 2060/1710/1470 plus, 1780/1490/1330 minus | 1200/990/855 plus, 1050/870/775 minus | $2^{-509}$ |
| B₄/P₂ | 960 | 535 | $2^{-721}$ |
| B₄/P₃ | 960 | 535 | $2^{-677}$ |
| B₄/P₄ | 960 | 535 | $2^{-756}$ |
| B₅/P₂ | 960 | 535 | $2^{-655}$ |
| B₅/P₃ | 960 | 535 | $2^{-561}$ |
| B₅/P₄ | 960 | 535 | $2^{-569}$ |
| B₅/P₅ | 960 | 535 | $2^{-722}$ |
| B₆/P₃ | 1170 | 660 | $2^{-342}$ |
| B₆/P₄ | 1320 | 770 | $2^{-344}$ |
| B₆/P₅ | 1170 | 660 | $2^{-430}$ |
| B₆/P₆ | 1120 | 650 | $2^{-649}$ (tensor entries) |
| B₇/P₃ | 1500 | 880 | $2^{-559}$ |
| B₇/P₆ | 2170/1770/1460 | 1270/1040/855 | $2^{-546}$ |
| B₇/P₇ | 1300 | 755 | $2^{-721}$ |
| B₈/P₃ | 2360/1960/1650/1440 | 1380/1140/965/845 | $2^{-572}$ |
| B₈/P₈ | 1730 | 1010 | $2^{-630}$ |
| B₉/P₃ | 2530/2160/1800/1500 | 1480/1260/1050/890 | $2^{-494}$ |
| D₅/P₃ | 1150 | 655 | $2^{-771}$ |
| D₆/P₃ | 1150 | 655 | $2^{-555}$ |
| D₆/P₄ | 1150 | 655 | $2^{-361}$ |
| D₇/P₃ | 1540 | 910 | $2^{-582}$ |
| D₇/P₄ | 2200/1810/1460 | 1290/1060/855 | $2^{-537}$ |
| D₇/P₅ | 2170/1760/1450 | 1270/1040/850 | $2^{-571}$ |
| D₈/P₃ | 2000/1740/1450 and 1370 | 1170/1015/855 and 810 | $2^{-595}$ |
| D₉/P₃ | 2420/2010/1710/1490 and 1440 | 1420/1170/1000/870 and 850 | $2^{-537}$ |
| E₇/P₁ | 1140 | 660 | $2^{-411}$ |
| E₇/P₂ | 2080/1650/1400 | 1220/975/815 | $2^{-152}$ |
| E₈/P₈ | 1720 | 980 | $2^{-309}$ |
| C₈/P₃ | 2160/1780/1500 | 1260/1040/880 | $2^{-507}$ |
| C₉/P₃ | 2550/2180/1770/1480 | 1490/1270/1040/860 | $2^{-460}$ |

Each tested coordinate isolates a unique integer. After the indicated recovery, signs are chosen to make the first nonzero coordinate of each column positive. To infer the actual answer here we need input 2. Without it a small interval containing a lattice point leaves an identification problem.

## The exact comparison

Form $M=(L^pD,L^{p+1}D,\ldots,L^{p+r-1}D)$ and split it as $(M_+,M_-)$ at $c$. By input 3 the unknown remaining columns can be placed at this cut. They belong to
$$
 \{z\in\mathbb Z^N: z^\mathsf{T}G M_+=0,\quad M_-^\mathsf{T}Gz=0\}.
$$
With the supplied center $Z$, the [checker](../sector_checks.py) verifies that $T=(M_+,Z,M_-)$ is unimodular and $T^\mathsf{T}GT$ is upper unitriangular. In $T$-coordinates the two triangular exterior diagonal blocks force exactly the exterior coefficients to vanish in the displayed lattice. Thus $Z$ is a basis of the whole lattice.

Write $E=Z^\mathsf{T}GZ$. For $m>0$ except in $D_6/P_4$, $D_7/P_4$ and $E_6/P_4$ the leading minors of $B=E+E^\mathsf{T}$ are positive. If $x^\mathsf{T}Ex=1$ then $x_j^2\le 2(B^{-1})_{jj}$ by Cauchy–Schwarz. For the smaller centers in the table below enumerate the entire resulting box up to signs, and recursively extend every list by all roots left orthogonal to its previous entries. A list reaching length $m$ is automatically unimodular by determinants. Independently close the coordinate list under all positive adjacent mutations modulo individual signs. The [two finite sets](../../rank-seven/replay.py) agree by exact set equality.

| Center | $\det B$ | Roots modulo sign | Ordered lists modulo signs | Orbits |
| --- | ---: | ---: | ---: | ---: |
| F₄/P₂ | 2 | 1 | 1 | 1 |
| F₄/P₃ | 4 | 20 | 2,048 | 1 |
| F₄/P₄ | 3 | 3 | 3 | 1 |
| E₆/P₂ | 3 | 36 | 41,472 | 1 |
| B₄/P₃ | 3 | 3 | 3 | 1 |
| B₅/P₃ | 4 | 6 | 16 | 1 |
| B₅/P₄ | 4 | 2 | 2 | 1 |
| B₅/P₅ | 4 | 2 | 2 | 1 |
| B₆/P₃ | 40 | 13 | 26,250 | 1 |
| B₆/P₅ | 4 | 6 | 16 | 1 |
| B₆/P₆ | 16 | 4 | 24 | 1 |
| B₇/P₃ | 6 | 15 | 1,296 | 1 |
| B₇/P₇ | 4 | 2 | 2 | 1 |
| B₈/P₃ | 7 | 21 | 16,807 | 1 |
| D₅/P₃ | 4 | 2 | 2 | 1 |
| D₈/P₃ | 16 | 4 | 24 | 1 |
| E₇/P₁ | 2 | 63 | 1,062,882 | 1 |
| E₇/P₂ | 4 | 2 | 2 | 1 |

For $E_8/P_8$ the checker verifies the eight leading minors are positive, $\det B=1$, and the characteristic polynomial of $-E^{-1}E^\mathsf{T}$ is $\Phi_{30}$. We use [the finite reflection argument](finite.md), which only needs positivity, integrality and upper unitriangularity. This handles every central basis without enumerating the lists.

For $B_9/P_3$ all twelve leading minors are positive and the determinant is 256. The checker also exhibits the symmetrization as the edge Gram matrix of a tree on eight vertices and five disjoint edges, giving $A_7$ and five $A_1$ components. The same finite argument applies. The settings use lower thresholds of 126, 91, 67 and 0 steps respectively. The [adaptive calculation](../../rank-seven/fixed.md) with 185 extra bits gave endpoint tail below $2^{-804}$. On the short zero-based test path 39 all 672 fixed-point enclosures contained their CPU counterparts. K-localization changed 654 expressions and confirmed the two reference matrices.

For $D_7/P_4$ the symmetrization has signature $(18,2)$ and determinant 1280. The [quadrangle argument](quadrangle.md) identifies the central germ as six fields and a deformation of the surface singularity $S_{1,0}$. The central comparison uses the integral isometry group of the Seifert form and two short mutation words. It addresses the basis coming from the local Stokes problem.

For $D_6/P_4$ the symmetric matrix has rank seven on the nine-dimensional center. The checker verifies an integral change of basis with determinant $\pm1$ carrying $E$ to the full two-center Euler form with arm lengths $1,3,3$. The [elliptic argument](../../local-stokes/tubular.md) proves minimality and generation for every integral semiorthonormal basis there. Transitivity for $E_7^{(1,1)}$ then follows from [Baumeister–Wegener–Yahiatene, Theorem 1.3](https://arxiv.org/pdf/1808.05083v5#page=5).

For $E_6/P_4$ the symmetrized form has signature $(11,1,1)$ in positive, negative and null dimensions. The supplied determinant-one change of basis identifies the **Euler** pairing with that of the two-center star with weights $4,5,5$. The [indefinite argument](../../local-stokes/wild.md) projects all square-two reflections to an integral Lorentzian lattice. The product becomes a parabolic Coxeter element with two excess factors. Equal-pair reduction, the rank-one condition on the remaining normal and the lower Euler entries give transitivity upstairs.

Thus every central list arising in the comparison lies in the same mutation orbit as $Z$ up to signs. The word stored in the data takes the geometric reference to $T$ up to signs. A positive letter $j$ acts at positions $j,j+1$ by $(v,w)\mapsto(w,v-\chi(v,w)w)$ and a negative letter is its inverse. Positions start at one, and runs give pairs of signed endpoints inclusively in steps of minus one. The reverse computation maintains $V,GV$ on the columns of $T$ and checks that the result is diagonal with entries $\pm1$. The forward computation starts at the identity and updates the Gram matrix by congruence, then checks every column. These verifications do not depend on how a word was discovered.

Lift the word on the full reference collection to categorical mutations, adjust by shifts, apply the central mutations for the actual unknown list, and undo the sector mutations. Fullness is preserved, and shifts supply any signs since these travel with the labels through the mutations. This gives the asserted conditional Gamma II comparisons.

## Symplectic three-planes

For $C_8/P_3=\operatorname{IG}(3,16)$ there are 32 distinct simple inputs. All $14\,336$ coordinates isolate integers. There is no central ambiguity. The other Schubert words differ in 432 positions and yield the same Euler and twist matrices by K-localization. By [Grassmannian insertion](../../rank-six/), one can add either or both of dimensions 1 and 2. This gives the four dimension sets with maximum 3.

For this row the three pairs of numerical settings apply to paths with at least 100 steps, 77 through 99 steps and fewer than 77 steps, respectively. The [fixed-point calculation](../../rank-seven/fixed.md) with 185 extra bits gives an endpoint tail below $2^{-893}$. The adaptive version overlapped in every coordinate on path 15, numbered from zero. All 448 CPU balls for that path contained the fixed-point balls. It was the longest path, with 128 steps. The commands below specify the ball-arithmetic route to the same integral inputs. Further parameter sets in the [batch script](../batches.py) are for experiments. Only rows with certificates have a claimed comparison.

For $C_9/P_3=\operatorname{IG}(3,18)$ the same comparison uses 42 simple inputs. Each of the $28\,224$ coordinates isolates an integer, giving 672 classes by rotation without a zero block. The independent Schubert calculation uses different words in 654 positions. Both matrices agree. This also gives the four types with maximum 3 in rank nine.

The four pairs of settings have descending step thresholds 126, 92, 67 and 0. The adaptive calculation with 185 extra bits gave an endpoint tail below $2^{-817}$. On zero-based path 41 with 19 steps, all 672 fixed-point balls contained their CPU counterparts. This is a short-path control only.

## Orthogonal refinements and the adjoint quotient of E₆

For $B_n$ with $n=4,5$ start at the largest crossed node $k$. For $k=1$ this is the odd quadric, covered by [Hu and Ke](https://arxiv.org/abs/2103.15143v1). The table gives the remaining singletons, including the maximal isotropic spaces. For $k=2$ there is also a [Wronskian argument](../../odd-lines/) without the integrality input. The group of nodes to the left of $k$ is type $A_{k-1}$. Any desired smaller isotropic subspaces are simply subspaces in the tautological $k$-plane. Successive relative Grassmannians of tautological bundles give the desired flag, so the Grassmannian transfer applies in each step. This accounts for $15+31$ nonempty types.

For $B_6$ the three-plane calculation gives the four flags with largest node 3. Together with the odd quadric and the two-plane calculation this includes all seven types with largest node at most 3. The seven central vectors at node 3 have symmetrized form of type $A_4+3A_1$. The number of ordered lists can also be read as $5^3$ orders on the four connected vertices times $7!/4!$ interleavings of the three distinct singletons. The checker enumerates the lists directly.

The four-plane, five-plane and six-plane comparisons add all $8+16+32$ types with largest node 4, 5 or 6. As for the smaller ranks these use only ordinary relative Grassmannians over the corresponding quotient. Thus all 63 types of $B_6$ occur. The [small spin refinement](../similitudes.md#spin-refinement-on-a-retained-b-component-of-rank-at-most-three) gives a second route to several of them.

For $D_4,D_5$ with neither spin node crossed, begin with the largest crossed node as above. Use the quadric at node 1, the [two-plane result](../../even-lines/) at node 2 and the table at node 3 of $D_5$. The smaller dimensions are ordinary Grassmannian refinements. If there is a spin node in the set, begin there. In $D_4$ triality gives the quadric. In $D_5$ either spin quotient is isomorphic to $B_4/P_4$. In fact, in dimension $2n$ fix a nonisotropic vector and take the hyperplane perpendicular to it. A maximal isotropic space meets the hyperplane in dimension $n-1$. Conversely each isotropic $(n-1)$-space there has two maximal extensions, the isotropic lines of the nondegenerate two-dimensional quotient of its perpendicular by itself. They are interchanged by reflection in the fixed vector, which interchanges the two families since the stabilizer of a maximal space has determinant one. The map from either family is therefore proper and quasi-finite of degree one onto the smooth odd orthogonal Grassmannian, hence an isomorphism. Deleting the chosen spin node leaves $A_{n-1}$, so all further refinements, including the other spin node if present, are ordinary relative Grassmannians. This gives the $15+31$ nonempty types.

For $D_6$ the spin nodes reduce to $B_5/P_5$ by the same isomorphism. Without a spin node start at the largest crossed node, using the quadric, two-plane, three-plane and four-plane comparisons for nodes 1 through 4 respectively. The smaller subspaces are again ordinary Grassmannian refinements. This covers all 63 nonempty flag types, including the four with node 4, possibly 1 or 2, and no other nodes.

For $D_7$ the same hyperplane isomorphism identifies either spin quotient with $B_6/P_6$. Further refinements use type A, so this gives all $128-32=96$ types containing at least one spin node. With neither spin node, the quadric, the [orthogonal two-plane result](../../even-lines/) and its projective bundle of lines add the three types supported in nodes 1 and 2.

For $B_7/P_3$ the 25 inputs in the sector determine 275 columns at nonzero values. The five central columns in the certificate have Euler form with ones on the diagonal and in the four positions $(1,2),(2,3),(3,4),(1,5)$, and zeros elsewhere. The symmetrization is the $A_5$ form up to permutation and sign changes. The orbit check includes all $1,296$ ordered choices modulo signs. We used the [fixed-point implementation](../../rank-seven/fixed.md) for all paths, with 185 extra bits. Every entry overlapped on control paths 6 and 11 (zero-based) computed with the CPU implementation. The endpoint tail was below $2^{-968}$.

On $B_7/P_6$ the 56 simple inputs determine all 448 columns at first twist $-4$. There is no central block. The three settings use descending thresholds of 103, 74 and 0 steps. The adaptive calculation with 185 extra bits gave an endpoint tail below $2^{-905}$. On path 0 with 18 steps, every fixed-point ball contained its CPU counterpart. This checks a short path. The second Schubert calculation changed 434 words and gave the same matrices.

For $B_7/P_7$ all nine columns in the sector are individual reference classes up to sign, with one-based labels $53,73,77,82,76,87,92,114,128$ in that order. There are $9\cdot14=126$ exterior columns. The central Euler matrix is the identity in the checked basis. This gives the 64 types of $B_7$ containing node 7 and, by the hyperplane isomorphism, the $256-64=192$ types of $D_8$ containing a spin node.

For $B_8/P_3$ there are 442 simple exterior columns. The remaining six give determinant seven after symmetrization, with 21 roots up to sign. All 16,807 lists are connected. The four precision settings use lower thresholds of 112, 85, 65 and zero steps in descending priority. The [adaptive calculation](../../rank-seven/fixed.md) with 185 extra bits had endpoint tail below $2^{-881}$. Every coordinate on the zero-based control path 33 overlapped the CPU calculation. The K-localization check changed 432 reduced words.

For $B_8/P_8$ the full 256-value spectrum is simple. The exterior list from twists $-8$ through $7$ has a complete common-column elimination. The [two integer replays](../sector_checks.py) and a new [reference check](../schubert_weyl.log) changing 246 reduced expressions agree. The recorded transport used the [fixed-point method](../../rank-seven/fixed.md) for fifteen seeds and CPU balls for the other. All 256 entries overlapped on a common test of zero-based seed 7. The endpoint tail was below $2^{-883}$. This adds the 128 flag types of $B_8$ containing node 8 and, by the hyperplane argument, $512-128=384$ types of $D_9$ containing a spin node.

Here is a further count with no spin or maximal node required. For $B_7,D_7,D_8$ allow the quadric and the two types containing node 2 supported in nodes 1 and 2. From either of the latter bases one can add nodes $3,\ldots,h$ in sequence. At every step the next node is the isotropic line in $U^\perp/U$ for the last tautological subspace $U$. The [orthogonal flag proof](../../flag-fibrations/main.tex) uses the determinant of $U$ for the spin lift, and the matching, Fano and convergence arguments apply with or without a chosen line in the initial two-plane. The new relative quadric has dimension at least three up to $h=6,5,6$ respectively. For $D_7$ we may also start at node 3, insert any subset of nodes 1 and 2 by ordinary Grassmannians and extend consecutively up to 4 or 5. The four-plane and five-plane comparisons permit all eight subsets ending at 4 and all sixteen ending at 5. This gives $96+3+4+8+16=127$ types of $D_7$, exhausting the nonempty subsets. For $D_8$ the three-plane comparison allows the same construction up to node 6, giving $192+3+4\cdot4=211$. For $B_7$ the [relative two-plane argument](../../odd-lines/relative.md) also permits steps of length two. The numbers ending at nodes 1 through 6 with all jumps at most two from zero are $1,2,3,5,8,13$, by the two possible last jumps. For $B_7$ the three-plane result adds the option to start directly at node 3, inserting any subset of 1 and 2. There are then $1,2,4,6,10,16$ types ending at 1 through 6, by the same recurrence after node 3. The six-plane comparison permits all 32 types ending at 6 by ordinary insertion. This gives at least $64+32+10+6+4+2+1=119$ types. The eight types left by this count end at 4 or 5. For $B_8$ the same three-plane start and recurrence give $1,2,4,6,10,16,26$ types ending at nodes 1 through 7, hence $128+65=193$ types in total. In $B_9$ the same three-plane start extends the sequence to 42 and 68 at nodes 8 and 9, including the terminal conic and the rank-two spin case. This gives $65+42+68=175$ types. In $D_9$ the three-plane start, optional dimensions 1 and 2, and consecutive extensions up to node 7 give $384+3+5\cdot4=407$ types.

In $E_6$, deletion of node 2 leaves the chain $1,3,4,5,6$. Every further refinement in this chain is an ordinary relative Grassmannian by the argument for type A components below. This gives $2^5$ flag types from the adjoint quotient. Deleting node 3 leaves an isolated 1 and the chain $2,4,5,6$, so the same construction works from $E_6/P_3$. The diagram automorphism also gives $E_6/P_5$ and all its refinements. Thus $64-8=56$ types occur. Including the two [minuscule singletons](../) and the [quadric refinement](../similitudes.md) for $\{1,6\}$ gives 59 of the 63 nonempty types, with the indicated hypotheses.

The remaining sets are $\{4\}$, $\{1,4\}$, $\{4,6\}$ and $\{1,4,6\}$. Start with the [fourth quotient](../chain.md). Deleting node 4 leaves the two chains $1,3$ and $5,6$ and the singleton 2. All are type A, so every one of the $2^5$ refinements including the base is available, in particular these four. This gives all 63 types under the stated inputs.

The same quadric argument over $E_7/P_1$ gives $\{1,7\}$, then $\{1,6,7\}$. The retained nodes now form $D_4$. Adding any one of the three ends 2, 3 or 5 is a quadric step by triality and leaves an $A_3$ allowing arbitrary further refinements. This covers 17 types including the initial singleton and both intermediate steps.

### The second quotient of E₇

At $E_7/P_2$ the nonzero spectrum consists of 41 distinct orbits. The three settings apply to paths of at least 108 steps, 78 through 107 steps and at most 77 steps. Eight paths used the CPU calculation and 33 used the [fixed-point continuation](../../rank-seven/fixed.md) with 185 extra bits. On paths 22, 11 and 30, numbered from zero, all 576 coordinates overlapped between the two implementations. The tail bound was below $2^{-777}$ and all $23\,616$ seed coordinates isolated integers. The localization test used different words at 568 positions. The first twist is $-7$ and the last two columns after the 574 exterior ones have identity Euler matrix. Signed exchanges therefore account for every central basis.

Deleting node 2 leaves precisely the $A_6$ chain $1,3,4,5,6,7$. The Grassmannian argument below adds an arbitrary subset of these six nodes. Of the resulting 64 types, eight were counted from $E_7/P_1$, namely those containing $\{1,2,6,7\}$ with the three remaining nodes optional. The singleton 7 from the [Freudenthal calculation](../) is outside both sets. This proves the lower bound $64+17-8+1=74$.

## All partial flags of type F₄

Here the extra inputs are the Grassmannian transfer and the general vertical comparison with its odd quadric calculation in [the flag-fibration argument](../../flag-fibrations/main.tex). We spell out the homogeneous bundles needed for these applications. A flag type is a nonempty subset of omitted nodes.

* Twelve subsets contain node 2 or 3. Start at that maximal quotient. In either case the Levi diagram of the retained nodes is $A_1+A_2$. Each refinement in one factor is an ordinary Grassmannian projection in an associated vector bundle. Indeed the derived Levi is simply connected and the standard representation of the type A component extends by using the corresponding ambient fundamental weight on the Levi. Inflate it to the parabolic with trivial unipotent action. The central scalar action leaves the Grassmannian unchanged, and the associated relative parabolic space is precisely the refinement. The same argument applies after each deletion. This uses the Grassmannian transfer successively.
* The singletons 1 and 4 occur among the computed quotients.
* For $\{1,4\}$ start at $F_4/P_4$. Its derived Levi is $\operatorname{Spin}(7)$ with vector node 1 and short node 3. The refinement at 1 is the quadric of isotropic lines of an oriented rank-seven bundle with scalar form. Indeed the adjoint quotient of the Levi is $\operatorname{SO}(7)$, acting in its standard representation. A spinor module is obtained from the Levi highest weight $\omega_3$. Its restriction to the derived group is the ordinary spin module, and the connected center acts by scalars. The two representations together give the lift to $(\operatorname{Spin}(7)\times\mathbb G_m)/\mu_2$ since the common sign acts trivially on their product representation. The determinant character (the square of the scalar) is
$$
                   2\omega_3-\alpha_1-2\alpha_2-3\alpha_3=3\omega_4 .
$$
Indeed the root combination restricts to twice the short fundamental weight of $B_3$, and the full identity follows from the Cartan matrix. Extend the representations to the parabolic as above.

For clarity the quadric proof requires only this oriented form and lift, with no embedding of the base in an orthogonal Grassmannian. Put $d=3c_1(\mathcal O(1))$ on $F_4/P_4$. The vertical index is five. The negative spinor kernel and the line twists on the relative quadric extend the Kapranov fiber collection. The odd quadric Mellin calculation gives base factors $e^{\pi i d}$ on the zero line and $1$ on the five nonzero lines, with the line twists taken in the common sector. The section character condition for the general comparison follows as in the orthogonal tower calculation. On each rational curve the parity of the orthogonal cocharacter is the degree of $d$ modulo two since the spin and square-root lifts have identical closing signs. At fiber parameter one the Seidel action factors through this parity by Weyl invariance and multiplicativity. A unit cocharacter has bundle $\mathcal O(1)\oplus\mathcal O^5\oplus\mathcal O(-1)$. Its unique maximal section has vertical normal bundle $\mathcal O(-1)^5$, so its contribution is the point class once. Degree permits just an additional scalar. The point class equals $\tfrac12 h^{\star 5}-1$, hence has values $1,-1$ on the polygon and the zero line respectively. Adding a scalar preserves the involution only for scalar zero. This gives exactly the inverse exponential of the two base factors on each curve. The general transfer therefore applies.

## Reproduction

Run in the parent directory **homogeneous** with assertions enabled. The short test requires python-flint and reads only the stored integer data. See the [expected output](check.log).

~~~sh
python3 sector_checks.py
~~~

For the full computation use the [pinned packages](../../requirements.txt), C++17, OpenMP, FLINT 3, GMP and MPFR. The last command compares all regenerated Euler, twist and sector data and repeats the integer checks.

~~~sh
scratch=$(mktemp -d)
python3 rootdata.py G22 F41 F42 F43 F44 E71 E62 E63 B42 B43 B44 B52 B53 B54 B55 B63 B64 B65 D53 D63 D64
python3 basis.py "$scratch" G22 F41 F42 F43 F44 E71 E62 E63 B42 B43 B44 B52 B53 B54 B55 B63 B64 B65 D53 D63 D64
python3 euler.py "$scratch" G22 F41 F42 F43 F44 E71 E62 E63 B42 B43 B44 B52 B53 B54 B55 B63 B64 B65 D53 D63 D64
python3 schubert.py "$scratch" E88 B66 B77 D73 B88 B73 C83 D83 E72 B83 E64 D93 D75 C93 B76 D74 B93
python3 schubert_weyl.py "$scratch" E88 B66 B77 D73 B88 B73 C83 D83 E72 B83 E64 D93 D75 C93 B76 D74 B93
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra ../rank-seven/transport.cpp \
  -o "$scratch/rays" -lflint -lgmp -lmpfr
python3 transport.py "$scratch" "$scratch/rays" 920 500 1 G22 F41 F42 F43 F44
python3 transport.py "$scratch" "$scratch/rays" 1140 660 1 E71
python3 transport.py "$scratch" "$scratch/rays" 960 535 1 B42 B43 B44 B52 B53 B54 B55
python3 transport.py "$scratch" "$scratch/rays" 1170 660 1 B63 B65
python3 fold.py "$scratch" "$scratch/rays" 920 500 1 E62
python3 fold.py "$scratch" "$scratch/rays" 1150 655 1 D53 D63 D64
python3 fold.py "$scratch" "$scratch/rays" 1540 910 1 D73
python3 transport.py "$scratch" "$scratch/rays" 1320 770 1 E63 B64
python3 joint.py "$scratch"
python3 transport.py "$scratch" "$scratch/rays" 1720 980 1 E88
python3 transport.py "$scratch" "$scratch/rays" 1300 755 1 B77
python3 transport.py "$scratch" "$scratch/rays" 1500 880 1 B73
python3 transport.py "$scratch" "$scratch/rays" 1730 1010 1 B88
python3 batches.py "$scratch" C83 --exe "$scratch/rays"
python3 batches.py "$scratch" C83 --finish
python3 batches.py "$scratch" D83 --exe "$scratch/rays"
python3 batches.py "$scratch" D83 --finish
python3 batches.py "$scratch" E72 --exe "$scratch/rays"
python3 batches.py "$scratch" E72 --finish
python3 batches.py "$scratch" B83 --exe "$scratch/rays"
python3 batches.py "$scratch" B83 --finish
python3 batches.py "$scratch" E64 --exe "$scratch/rays"
python3 batches.py "$scratch" E64 --finish
python3 batches.py "$scratch" D93 --exe "$scratch/rays"
python3 batches.py "$scratch" D93 --finish
python3 batches.py "$scratch" D75 --exe "$scratch/rays"
python3 batches.py "$scratch" D75 --finish
python3 batches.py "$scratch" C93 --exe "$scratch/rays"
python3 batches.py "$scratch" C93 --finish
python3 batches.py "$scratch" B76 --exe "$scratch/rays"
python3 batches.py "$scratch" B76 --finish
python3 batches.py "$scratch" D74 --exe "$scratch/rays"
python3 batches.py "$scratch" D74 --finish
python3 batches.py "$scratch" B93 --exe "$scratch/rays"
python3 batches.py "$scratch" B93 --finish
python3 sector_checks.py "$scratch"
~~~

A second integration for G₂/P₂, F₄/P₁ and F₄/P₄ with the [dense recurrence](../seeds.py) and a different intermediate path agrees. Run it in a separate scratch directory with copies of the corresponding reference files to keep both outputs. Multiple transport paths share the geometric input. Independent review should in particular attack the numerical descent, the contour rotation with a central cluster, the identification of the retained reference objects, the half-turn in the pairing and the two transfer theorems.
