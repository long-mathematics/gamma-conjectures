# Gamma conjectures

Research on **Gamma Conjecture II for Fano varieties** by Christopher D. Long. The central question is when the asymptotic basis of the quantum connection comes from a full exceptional collection via the Gamma class. The general conjecture remains open in this program.

**Start with [Equivariant Gamma indices on symplectic flags](equivariant-flags/equivariant-flags.pdf)** for the proposed all-rank theorem on classes. [Block rotation and descent](block-rotation/block-rotation.pdf) gives a criterion for lifting the induction to exceptional collections. Its main compatibility condition remains open.

This private collection includes submitted manuscripts, working drafts, automated proof audits and reproducible calculations. The manuscripts were developed with AI assistance. The proofs require independent mathematical review. Submission records establish deposit only.

## Submitted manuscripts

| Manuscript | Hexagon ID | Role in the argument |
| --- | --- | --- |
| [Hu’s special correlator for even-dimensional intersections of two quadrics](hu-special-correlator/hu-special-correlator.pdf) · [Audit](hu-special-correlator/hu-special-correlator-audit.md) | 2612.02387 | Proposed proof of the signed special correlator in Hu’s real plane marking. |
| [Gamma Conjecture II for even-dimensional intersections of two quadrics](gamma-ii-quadrics/gamma-ii-quadrics.pdf) · [Audit](gamma-ii-quadrics/gamma-ii-quadrics-audit.md) | 2612.02391 | Identifies the asymptotic classes assuming the marked correlator. In dimensions at least six the application depends on that separate input. |

Both submissions were deposited on 15 December 2026 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Their declarations record primarily AI-generated text and no human verification. The submission directories preserve the source and the locally compiled PDF of each paper.

## Working papers

| Manuscript | Focus | Supporting material |
| --- | --- | --- |
| [Block rotation and descent on symplectic incidence flags](block-rotation/block-rotation.pdf) | Rectangular decompositions in every projective rank, the two-plane Plücker action and a linking obstruction to braid equality. | [Review guide and checks](block-rotation/) |
| [Equivariant Gamma indices on symplectic flags](equivariant-flags/equivariant-flags.pdf) | A proposed representation-ring basis in every rank, a projective induction and the one-twist descent test for three-planes. | [Review guide](equivariant-flags/) |
| [Gamma markings on IG(4,10) and LG(5,10)](four-ten/four-ten.pdf) | Exterior rotations, central completions and conditional Gamma II for all type C₅ partial flags. | [Proof guide and checks](four-ten/) |
| [A Gamma marking on IG(3,10)](three-ten/ig310.pdf) | Eightfold symmetry, direct transport of all 80 columns and a conditional 767-mutation comparison on the quotient. | [Proof guide and checks](three-ten/) |
| [Gamma markings on IG(3,8) and LG(4,8)](rank-four/rank-four.pdf) | Finite Laplace transport, integer mutation certificates and a conditional comparison on every type C₄ quotient. | [Proof guide and checks](rank-four/) |
| [Parabolic Gamma markings in type C](parabolic-orbits/parabolic-orbits.pdf) | Equivariant two-plane mutations, successive jumps of one or two and the remaining problem of descent. | [Proof guide and checks](parabolic-orbits/) |
| [An analytic mutation path on the complete symplectic flag](complete-deformation/complete-deformation.pdf) | Equivariant comparison with the projective tower and a continued analytic path from the fixed reference. | [Proof guide and checks](complete-deformation/) |
| [Asymptotic flags on the line and two-plane quotients](quotient-flags/quotient-flags.pdf) | Local comparison, a rank-three discrepancy, the central order and realization by separate analytic continuations. | [Proof guide and checks](quotient-flags/) |
| [Unique matchings for symplectic Gamma flags](graded-paths/graded-paths.pdf) | A sparse inverse and computer-assisted proof of unique matching in every rank, giving the fixed-reference path. | [Proof guide and computations](graded-paths/) |
| [Which logarithmic lifts connect on a symplectic flag?](marked-paths/marked-paths.pdf) | Exact interval of admissible twists, elementary paths, two-plane realization and finite reference comparisons through type $C_7$. | [Proof guide](marked-paths/) · [Signed words and checks](marked-paths/checks/) |
| [Connecting Gamma flags on parabolic quotients](parabolic-paths/parabolic-paths.pdf) | Extension from a quotient, compatible collections in type $A$, symplectic obstructions and paths for selected markings. | [Dependencies](parabolic-paths/) · [Calculations](parabolic-paths/checks/) |
| [Virtual pushforwards for flag bundles](virtual-schubert/virtual-schubert.pdf) | The genus-zero virtual Schubert pushforward in rational Chow, an independently reviewable all-genus extension and incidence bounds. | [Review guide](virtual-schubert/) |
| [Changing the parabolic in type G₂](g2/gamma-g2.pdf) | The adjoint fivefold, a restricted mutation criterion and a relative transfer with additional hypotheses. | [Restriction algorithm](g2/restrict_flags.py) · [Example](g2/g2-input.json) |
| [Gamma Conjecture II for flag fibrations](flag-fibrations/gamma-flags-revised.pdf) | First asymptotic blocks, numerical and categorical transfer, convergence, and ordinary and isotropic flag constructions. | [Revision audit](flag-fibrations/gamma-flags-audit.md) |
| [Gamma Conjecture II, pair traces and spectral clusters](seven/gamma-seven.pdf) | Threefolds, Grassmannians, coalescing blocks, trace calculations and remaining cases. | [Review guide](seven/) |

The [archive](archive/) preserves earlier reductions, the growth and residual-flag criteria and superseded drafts. See the [historical review](archive/gamma-ii-publication-review.md) for corrections. The [separate note on extreme windings](notes/) is an unreviewed proposed strengthening outside the main draft.

## Symplectic flags

For $Y=\operatorname{IFl}(1,2;2n)$, consider the ordered line-bundle flag $V(m)$ of the marked-paths draft. The two proper projections are to $\mathbb P^{2n-1}$ and $\operatorname{IG}(2,2n)$. The draft obtains the following interval for all saturated prefix Euler determinants on both projections to equal $+1$.

$$
-\left\lfloor\frac n2\right\rfloor-1 \le m \le \left\lceil\frac n2\right\rceil .
$$

There are $n+2$ such twists. The draft constructs elementary paths between them and gives the distance $(2n-2)(2n-1)$ between consecutive twists. It gives a categorical realization in every rank by replacing a generating block.

A stronger question asks for a mutation word from a **fixed Samokhin–van der Kallen reference** preserving all parabolic restrictions. The original signed words cover $2\le n\le7$. The [matching draft](graded-paths/) gives an all-rank proof of the matching criterion and hence a construction from the fixed reference, subject to the geometric and winding inputs. The [quotient comparison](quotient-flags/) identifies the projective flag and gives the actual local two-plane flag. In ranks at least three the third plane prefix differs from direct intersection near the positive small point at small positive inverse angle. The prescribed plane flags are attainable by separate big quantum continuation for admissible twists. The [complete flag draft](complete-deformation/) compares the fixed reference to the tower by equivariant mutations. With the tower and quotient inputs, it realizes the walk from the reference on the continued big quantum manifold and synchronizes the consecutive quotients and two-plane Grassmannian. The [parabolic comparison](parabolic-orbits/) proposes an extension to all sequences of dimension jumps of one or two, counted from zero. For larger jumps it gives a comparison after adjoining ordinary flag fibers. The descent to arbitrary quotients remains open.

The [rank-four draft](rank-four/) computes the asymptotic bases of IG(3,8) and LG(4,8) directly. Under the numerical integrality assertion in the flag fibrations draft the enclosures determine all 48 columns. The signed words have lengths 372 and 91. Together with projective comparisons and the earlier interval and quadric arguments this covers all parabolic quotients in type C₄. These arguments await independent review.

The [IG(3,10) draft](three-ten/) uses the same integrality input. All 80 Euler values are distinct. At one admissible phase the direct calculation agrees with a reconstruction from ten columns by Plücker twists and rotations. The resulting word lifts to the consecutive flags in type C₅ containing dimension three. A grading trace rules out small semisimplicity on every IG(k,2n) with even $k<n$. In particular the zero factor on IG(4,10) is $\mathbb C[x]/(x^3)$. The draft splits this factor on the big germ and determines the central triple up to mutations. The [four-plane and Lagrangian draft](four-ten/) recovers the 77 exterior indices, reaches an actual central chamber and gives a word of length 302. The Lagrangian comparison takes 116 moves. With the earlier maximal cases and the proposed Grassmann bundle inheritance theorem, this gives Gamma II for every parabolic quotient in rank five. Comparing all inherited bases with the fixed references remains open.

- [All-rank proof checker](graded-paths/matching.py) and [pair generator](graded-paths/pairs.py) use the Python standard library. The [full-character audit](graded-paths/audit_matching.log) verifies the sparse inverse through rank seven.
- [Leading matrices](graded-paths/compare.log) agree with full character calculations through rank six. [Matching orders](graded-paths/ranks.log) are certified through rank twenty.
- [Rank 2–6 words](marked-paths/checks/paths.log) and [rank 7 words](marked-paths/checks/seven.log) include the return moves and restriction counts.
- [Twist sweep](marked-paths/checks/twist.log) records the first failed determinant or a pass for 84 rank-and-winding pairs.
- [Triangular comparison](marked-paths/checks/plane.log) tests the proposed two-plane ordering through rank eight.

## Reproduce the computations

Use Python 3.12 with assertions enabled. The pinned versions match the recorded runs.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py
```

The default command checks eight groups, including the signed-correlator calculations, virtual Schubert tests, a type G₂ restriction, and the symplectic twist sweep. It compares each available transcript exactly. For detailed commands, see each manuscript directory.

```sh
python verify.py --only marked-paths/checks/seven.log
python verify.py --full
```

The longer computations can take several minutes. Floating-point results may vary in their last digits across platforms. The programs check finite identities and certificates. The analytic, virtual-cycle and categorical arguments require review of the proofs.

To rebuild a current paper, run the following inside its directory with a recent TeX Live installation.

```sh
for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex || exit 1
done
```

## Related projects

- [Fano mirror symmetry](https://github.com/long-mathematics/fano-mirror-symmetry) studies the symplectic side, including signed disk counts and generation.
- [Research radar](https://github.com/long-mathematics/research-radar) tracks related literature and possible transfers of methods.

**Keywords** · Gamma Conjecture II · Fano varieties · algebraic geometry · quantum cohomology · Gromov–Witten theory · Stokes matrices · derived categories · exceptional collections · mutations · flag varieties · Grassmannians · Schubert calculus · mirror symmetry
