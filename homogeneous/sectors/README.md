# Exceptional quotients and the partial flags of type F₄

29 December 2026. Proposed conditional Gamma II results with AI assistance. Independent review is outstanding.

**Claim subject to the inputs below.** The four maximal quotients of $F_4$ and the adjoint variety $E_7/P_1$ satisfy Gamma II. With the two bundle transfers in [the flag-fibration argument](../../flag-fibrations/main.tex), this gives all 15 nonempty types of $F_4$ flags. We include $G_2/P_2$ as a control with a [separate construction](../../g2/). The calculation here uses an integrality assertion. The [minuscule proof](../) has a different argument for identifying classes.

## Data

We use the omitted node in [these Cartan conventions](../reference.md). The two long simple roots of $F_4$ are 1 and 2. In each row $N$ is the number of Schubert cells, $f$ the dimension, $r$ the index, $s$ the size of the sector, $m$ the multiplicity at zero, $p$ the first twist, and $c$ the number of exterior columns before insertion.

| Quotient | $N$ | $f$ | $r$ | $s$ | $m$ | $p$ | $c$ | Mutations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [G₂/P₂](G2P2.json) | 6 | 5 | 3 | 2 | 0 | −1 | 6 | 10 |
| [F₄/P₁](F4P1.json) | 24 | 15 | 8 | 3 | 0 | −4 | 24 | 351 |
| [F₄/P₂](F4P2.json) | 96 | 20 | 5 | 19 | 1 | −2 | 15 | 5,088 |
| [F₄/P₃](F4P3.json) | 96 | 20 | 7 | 13 | 5 | −3 | 48 | 4,013 |
| [F₄/P₄](F4P4.json) | 24 | 15 | 11 | 2 | 2 | −6 | 2 | 377 |
| [E₇/P₁](E7P1.json) | 126 | 33 | 17 | 7 | 7 | −9 | 11 | 11,454 |

## Analytic and geometric inputs

1. Use the full exceptional collection, the line twist $L$ and the Euler form $G$ of [the reference calculation](../reference.md). This uses [Samokhin and van der Kallen, v5](https://arxiv.org/pdf/2407.13653v5), including the comparison with objects on the full flag. The argument identifying the projected characters applies to arbitrary maximal quotients. The divisor rule allows all coroot degrees in these examples. The separate [Weyl localization test](../euler.py) agrees for both $G$ and $L$.
2. Use numerical Gamma II for flag manifolds in [the flag-fibration argument](../../flag-fibrations/main.tex) and the specialization of isolated simple outgoing solutions as in Lemma 6 of [the ranks four and five manuscript](../../ranks-four-five/main.tex). The required conclusion is integrality of normalized Gamma-framed indices for a nearby tame basis and of the isolated outgoing columns in the small limit, up to signs. Convergence and generic semisimplicity are as in [Li, Liu, Yu and Zhang](https://arxiv.org/abs/2610.28418v1). For specialization, take a ray from a simple pole missing the others. In the Laplace equation the normalized regular germ and its continuation on any compact initial path vary continuously by simplicity and separation. At infinity the coefficient is uniformly $O(1/|\lambda|)$, giving a uniform polynomial bound on the tail. Thus the Laplace solutions, and then their framing columns, have continuous limits. The discrete lattice makes them locally constant up to signs. This does not require resolving the Stokes paths internal to the cluster at zero.
3. Apply the outgoing sector proposition of [the rank-six paper, §3](../../rank-six/main.tex) with the ample generator in place of the Plücker line. Its proof uses $c_1=r c_1(L)$, the grading modulo $r$, the calibration at zero logarithm, separation of the exterior poles and the mutation rule of [GGI, §2.6](https://arxiv.org/pdf/1404.6407v4). Indeed $s_{L^jv}(t)=e^{2\pi i j\mu/r}s_v(e^{-2\pi i j/r}t)$ with $t=1/z$. The angular width $2\pi/r$ is less than $\pi$ in every row. The two half-plane sweeps in that proposition use just these conditions, with all remaining poles in a disk about zero after perturbation. In particular the result concerns a mutation of one nearby tame list. The different twists need not be outgoing at the same phase.

For reproducibility we give the remaining details of the use of these inputs. The exact characteristic polynomial is $x^m P(x^r)$ with $P$ squarefree of degree $s$ and $P(0)\ne0$. The kernel dimension of the divisor operator is $m$ in each calculation. Diagonalizability of the operator at zero would not by itself imply that the local algebra is reduced. We use only the separated nonzero poles and the entire remaining span.

Take the sector of center $11/100$ and half width $\pi/r$, with outgoing phase $13/100$ in radians. The $s$ columns of $D$ are its normalized indices in decreasing order of $\Im(e^{-13i/100}u)$. Use the full calculation in [the transport note](../../rank-seven/transport.md), replacing the Schubert and character input by [the Cartan construction](../reference.md), including the cocharacter $2\rho^\vee$. The moduli are below 50 and the height tests against other distinct values, including zero when present, are strict in ball arithmetic. The residue degree blocks give the Fourier coordinates of the integrated Laplace equation. At a simple pole the diagonal of the grading in these coordinates vanishes by skew-adjointness, and the initial vector is normalized by its Poincaré square. The two segments end at $u+110d$ and $384d$ for $d=e^{13i/100}$. The second is beyond all poles in projection. The transport estimates with step ratios below $3/8$ and the calibration bound from order 320 apply unchanged. The programs check the hypotheses on norms, dimension, order and inverse matrices. The calibrated twist and half-turn pairing are also tested.

| Quotient | Transport bits | Taylor order | Upper bound for final coordinate radii |
| --- | ---: | ---: | ---: |
| G₂/P₂ | 920 | 500 | $2^{-749}$ |
| F₄/P₁ | 920 | 500 | $2^{-632}$ |
| F₄/P₂ | 920 | 500 | $2^{-172}$ |
| F₄/P₃ | 920 | 500 | $2^{-204}$ |
| F₄/P₄ | 920 | 500 | $2^{-653}$ |
| E₇/P₁ | 1140 | 660 | $2^{-411}$ |

Each coordinate isolates a unique integer, with the first nonzero coordinate made positive. To infer the actual answer here we need input 2. Without it a small interval containing a lattice point leaves an identification problem.

## The exact comparison

Form $M=(L^pD,L^{p+1}D,\ldots,L^{p+r-1}D)$ and split it as $(M_+,M_-)$ at $c$. By input 3 the unknown remaining columns can be placed at this cut. They belong to
$$
 \{z\in\mathbb Z^N: z^\mathsf{T}G M_+=0,\quad M_-^\mathsf{T}Gz=0\}.
$$
With the supplied center $Z$, the [checker](../sector_checks.py) verifies that $T=(M_+,Z,M_-)$ is unimodular and $T^\mathsf{T}GT$ is upper unitriangular. In $T$-coordinates the two triangular exterior diagonal blocks force exactly the exterior coefficients to vanish in the displayed lattice. Thus $Z$ is a basis of the whole lattice.

Write $E=Z^\mathsf{T}GZ$. For $m>0$ the leading minors of $B=E+E^\mathsf{T}$ are positive. If $x^\mathsf{T}Ex=1$ then $x_j^2\le 2(B^{-1})_{jj}$ by Cauchy–Schwarz. Enumerate the entire resulting box up to signs, and recursively extend every list by all roots left orthogonal to its previous entries. A list reaching length $m$ is automatically unimodular by determinants. Independently close the coordinate list under all positive adjacent mutations modulo individual signs. The [two finite sets](../../rank-seven/replay.py) agree by exact set equality.

| Center | $\det B$ | Roots modulo sign | Ordered lists modulo signs | Orbits |
| --- | ---: | ---: | ---: | ---: |
| F₄/P₂ | 2 | 1 | 1 | 1 |
| F₄/P₃ | 4 | 20 | 2,048 | 1 |
| F₄/P₄ | 3 | 3 | 3 | 1 |
| E₇/P₁ | 2 | 63 | 1,062,882 | 1 |

Thus every allowed central list lies in the same mutation orbit as $Z$ up to signs. The word stored in the data takes the geometric reference to $T$ up to signs. A positive letter $j$ acts at positions $j,j+1$ by $(v,w)\mapsto(w,v-\chi(v,w)w)$ and a negative letter is its inverse. Positions start at one, and runs give pairs of signed endpoints inclusively in steps of minus one. The reverse computation maintains $V,GV$ on the columns of $T$ and checks that the result is diagonal with entries $\pm1$. The forward computation starts at the identity and updates the Gram matrix by congruence, then checks every column. These verifications do not depend on how a word was discovered.

Lift the word on the full reference collection to categorical mutations, adjust by shifts, apply the central mutations for the actual unknown list, and undo the sector mutations. Fullness is preserved, and shifts supply any signs since these travel with the labels through the mutations. This gives the asserted conditional Gamma II comparisons.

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
python3 rootdata.py G22 F41 F42 F43 F44 E71
python3 basis.py "$scratch" G22 F41 F42 F43 F44 E71
python3 euler.py "$scratch" G22 F41 F42 F43 F44 E71
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra ../rank-seven/transport.cpp \
  -o "$scratch/rays" -lflint -lgmp -lmpfr
python3 transport.py "$scratch" "$scratch/rays" 920 500 1 G22 F41 F42 F43 F44
python3 transport.py "$scratch" "$scratch/rays" 1140 660 1 E71
python3 sector_checks.py "$scratch"
~~~

A second integration for G₂/P₂, F₄/P₁ and F₄/P₄ with the [dense recurrence](../seeds.py) and a different intermediate path agrees. Run it in a separate scratch directory with copies of the corresponding reference files to keep both outputs. Multiple transport paths share the geometric input. Independent review should in particular attack the numerical descent, the contour rotation with a central cluster, the identification of the retained reference objects, the half-turn in the pairing and the two transfer theorems.
