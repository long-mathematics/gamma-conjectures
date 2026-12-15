# Gamma Conjecture II for flag fibrations

AI-generated research draft for Christopher D. Long, 15 December 2026. The theorems are proposed arguments for review. This package does not assert a solution for every semisimple Fano manifold. It has not been submitted for publication.

## Reproduction

The file main.tex contains the full paper, including the bibliography. Run pdfLaTeX three times, with shell escape disabled. The checks use Python 3.12 and mpmath 1.3.0. Keep assertions enabled.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
python check_descent.py > reproduced.txt
python check_grass.py >> reproduced.txt
python check_spinors.py >> reproduced.txt
python check_character.py >> reproduced.txt
diff -u checks.txt reproduced.txt
```

The final printed decimal can depend on the arithmetic library. The tests include independent assertions. A reader can run either exact test with the standard library alone.

## What the computations test

- check_descent.py sorts shifted weights, checks their lengths, dimensions and singularities for the two block constructions, and checks the input to the graded dimension recurrence through n = 30. The statements for unbounded n use the argument in Section 11.
- check_grass.py enumerates the line-bundle windows and characters for ranks 2 through 10. It also reconstructs the projective columns from the convergent residue series at 250-digit working precision on five lifted rays in ranks 2 through 5.
- check_spinors.py solves the original vertical first-order system by a Frobenius series at distinct torus weights, using 180-digit working precision. It compares every coefficient with the claimed line for the negative spinor or each negative half-spinor. The test covers dimensions 3 through 8 at radii 12 and 24. It does not use the contour deformation from the proof.
- check_character.py computes the complete symmetric functions in a cyclic coefficient array, then tests the inverse determinant character by exact monic polynomial division modulo a cyclotomic polynomial. All 8,166 nonempty proper subsets in ranks 2 through 12 are covered. These include and extend the floating-point character tests.

The two asymptotic tests are numerical diagnostics. They cannot establish sectorial bounds, vertical specialization for arbitrary nilpotent weights, the virtual comparison, or the existence of categorical lifts.

## Suggested order of review

1. Start with the Grassmann bundle theorem in Section 10 and Section 6. These give a route to type A and Fano quiver flags independent of the mirror arithmetic. Check both embeddings used in the virtual pushforward and every logarithmic lift.
2. Audit the shared estimates in Sections 4 and 5. The most delicate passage is from convergence on compact x-sets to a statement about a flag defined on an infinite ray. Verify that subtracting faster blocks uses fixed representatives and that the estimates are uniform after taking the spectral projections.
3. Check the separate half-spinor labels in Sections 7 through 9, including the primitive sign convention, and compare the section character against the determinant of the lift.
4. For the numerical statement, review the common diagonal rescaling of the two Stokes matrices, transitive spectral monodromy and Gamma-I calibration of the leading block. The result would only supply integral classes on a general partial flag.
5. Section 11 is separable from all analytic claims. The construction rules out automatic descent of a given realization of a numerical block. To use the positive test, check actual derived vanishings. In the projective-line proof it is the derived dual of the second block that is killed by ordinary pushforward.

