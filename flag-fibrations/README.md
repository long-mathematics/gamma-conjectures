# Gamma Conjecture II for flag fibrations

Research draft for Christopher D. Long. Revised 15 December 2026 after automated review. The claims are proposed proofs, awaiting independent mathematical review. The general conjecture is unresolved in this work. This revision has not been submitted.

## Contents

- main.tex contains the full 59-page draft and bibliography. The first page has a guide to the results.
- gamma-flags-audit.md maps the original results to this revision. It identifies the assumptions, the vulnerable steps and the scope of the calculations.
- checks.txt is the expected output of the eight Python programs below.

## Reproduction

Use pdfLaTeX with the usual AMS, Latin Modern, microtype, booktabs, geometry, upquote and hyperref packages. Python 3.12.16 and mpmath 1.3.0 were used. Only check_grass.py and check_spinors.py require mpmath. Keep assertions enabled. Run from the unpacked directory.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
set -e
python check_descent.py > reproduced.txt
python check_grass.py >> reproduced.txt
python check_spinors.py >> reproduced.txt
python check_character.py >> reproduced.txt
python check_four.py >> reproduced.txt
python check_twist.py >> reproduced.txt
python check_points.py >> reproduced.txt
python check_schubert.py >> reproduced.txt
diff -u checks.txt reproduced.txt
```

Last digits of the floating-point outputs can vary across arithmetic libraries. The programs have their own assertions. A zero difference means the recorded output was reproduced. It cannot establish the analytic or geometric statements.

## Checks and conventions

- check_descent.py and check_four.py test the Borel–Weil–Bott inputs in Section 14, including the central characters for rank four. Keep the two files together.
- check_grass.py tests windows, subset characters and projective columns on five lifted rays. It uses the small-parameter series at 250-digit working precision.
- check_spinors.py uses a Frobenius series at distinct weights, independently of the contour deformation, for quadric dimensions three through eight. The checks use two radii and 180-digit working precision.
- check_character.py verifies the inverse determinant character by exact cyclotomic division on all nonempty proper subsets through rank twelve.
- check_twist.py compares the first derivative in the twisting parameter in degree one on projective spaces against integrals on the Grassmannian of lines. It uses line bundle twists and the universal quotient bundle. For the latter the section bundle on lines is trivial. The comparison uses the twisted metric on one side and the infinitesimal cone formula on the other.
- check_points.py checks the balanced degree bound and two interpolation matrices on the actual split example over the plane. A full-rank minor modulo the fixed prime certifies its nonvanishing over the rationals. These tests do not establish the virtual comparison with a balanced bundle.
- check_schubert.py uses signed alternant reduction for determinant shifts, tests the evaluation-image dimension estimate and recovers the coefficient two for four divisors in vertical degree zero on Gr(2,4) by the ordinary Pieri rule.

## Entry points

For the shortest geometric review, read Proposition 20, then Theorems 24 and 25. Section 10 can be reviewed independently of the flag calculations. The categorical issue is isolated in Section 14. To review the proposed numerical result for all G/P, start with Sections 2–4. For the one-ray categorical transfer, begin with Lemma 10 and Theorem 11 after the scaling analysis in Section 4.

