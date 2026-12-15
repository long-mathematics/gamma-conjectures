# Connecting Gamma flags on parabolic quotients

Research draft for Christopher D. Long, 15 December 2026. For independent mathematical review. No publication or priority claim.

## Start here

- Theorem 2 gives an exact distance in the graph of flags with unit Euler determinants. It counts a change of a rank-two flag as one edge. A single edge can require more than one elementary mutation.
- Theorem 5 gives actual homogeneous bundles and categorical sortings on ordinary flags in every rank. The proof uses Watanabe’s highest weight theorem, Borel–Weil–Bott and a Levi filtration. The computer checks concern characters.
- Theorems 9 and 11 obstruct arbitrary prescriptions. The latter keeps both fundamental logarithms and the inverse angle principal. The negative answer is to the simultaneous restriction requirement with prescribed endpoints.
- Theorem 14 is a proposed proof for OG(2,7). Sections 4 and 6 include the sector and boundary comparisons used in this argument. The numerical checks do not verify the analytic proofs.
- Theorem 17 and Corollary 18 give walks for selected markings in small simple ranks and their products. Their analytic interpretation uses the companion drafts. The integral calculations can be audited separately. There is no claim of a common analytic deformation producing the entire walk.
- The distinction between the induced flags of classes and the specific ambient objects is important. Theorem 5 identifies actual objects on each partial flag via separate induced mutations. The other calculations have only the scope stated in the draft.

## Build and reproduce

Run pdfLaTeX three times on main.tex using a current TeX distribution with Latin Modern, AMS packages, microtype, xcolor, geometry and hyperref. The bibliography is inline.

The following commands run the main finite checks. The recorded runs used CPython 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Keep Python assertions enabled.

```sh
cd checks
python check_type_a.py
python check_symplectic.py
python verify_svk.py
python verify_svk_b3.py
python check_og27.py
python check_two_steps.py
```

Each entry point has its captured output in the file with the same stem and extension .log. The module svk.py provides the Weyl group, character and Euler routines. The first four checks may be run independently. The last check imports the orthogonal basis construction and uses the 116-letter word certified separately by check_og27.py. Verify the match using the comparison below in the checks directory.

```sh
python - <<'PY'
from ast import literal_eval
from pathlib import Path
from check_two_steps import braid
observed = Path("check_og27.log").read_text().split("braid ")[1].split(" nonzero")[0]
assert literal_eval(observed) == braid
print("Same 116 signed exchanges")
PY
```

The orthogonal verifier uses floating point only to propose centers. It clears denominators and uses integer Gaussian coefficients, rational inequalities and interval bisection for acceptance. It checks the actual transverse crossings in addition to a homotopic polygonal path. The number of intermediate subdivisions may depend on the proposals. The --save argument writes the compact-path disk data if desired.

For the simultaneous path check, the target is the first block. The unselected suffix stays fixed after that block has been placed. During the second part only restrictions inside the target need testing, by Theorem 2. The program verifies primitive kernels by integral nullspace columns containing identity rows. The sign convention on positions is positive for a right mutation and negative for a left mutation. The list of inverse moves is given in execution order.

## Dependencies to review first

The linked sibling directories contain the LaTeX sources and original checks for the earlier research drafts. They are supplied for auditing the stated dependencies. They are not treated as independently refereed literature.

1. In [flag-fibrations](../flag-fibrations/), see Sections 4–9 for projection, translated logarithms, tame splitting, and projective and quadric comparisons.
2. In [seven](../seven/), see Sections 3 and 6 for IG(2,6) and LG(3,6), including the distinguished contours used in the C23 row.
3. In [g2](../g2/), see Sections 2–5 for the small quantum paths and the earlier restricted flag argument.

For Theorem 14, check the spinor sign in the horizontal shift, the angular direction of the Stokes rule, and the scaled comparison at both ends before relying on the exact braid computations. For Theorem 17, in addition check the translated angles of the full flags and the opposite-sector reconstruction in type C. The construction in unbounded simple rank with optimally chosen simultaneous Gamma markings remains open.
