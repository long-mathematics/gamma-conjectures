# Gamma Conjecture II, pair traces and spectral clusters

This is an AI-generated research draft dated 15 December 2026. The results require independent review. No paper was deposited from this package.

## Reproduction

The single source file main.tex contains the entire paper and bibliography. Run pdfLaTeX three times with shell escape disabled. This build used TeX Live 2025 with Latin Modern, microtype and the packages shown in the preamble.

The two Python scripts were tested with CPython 3.12 and SymPy 1.14.0. Use ordinary Python with assertions enabled.

```sh
python verify.py > reproduced.txt
python check_lg.py >> reproduced.txt
diff -u checks.txt reproduced.txt
```

The reference output is checks.txt. No Sage, commercial package or numerical database is required.

## Checks in the source package

- The threefold checks verify reflection pair traces using the displayed roots and prime-by-prime reductions of the Euler norm. Their geometric and differential-equation inputs require a separate audit.
- The symplectic checks use Weyl dimension polynomials on the ambient Grassmannian, restriction to the hyperplane, and integral right projections. The predicted directed cycle of Euler pairings is checked from rank 3 to 12.
- The quadric checks use exact rational angles divided by pi in the limiting polygon. They do not compute analytic continuation.
- The Lagrangian spectrum test distinguishes signed sums using exact remainders modulo cyclotomic polynomials.
- The LG(3,6) certificate verifies Pieri matrix identities, the Riemann–Roch system, the Gamma expansion, the spectral conjugation, rational enclosures for constants and the finite recurrence. The proof that the four candidates are exhaustive and the analytic propagation of the cone inequality are in the paper.

## Review order

1. Read Sections 1 and 2 together. Check the regularization, the sign of the trace formula, the integral reduction, and the lifted collection.
2. Read Section 3 independently. Verify the two sector windows, the calibrated Hankel formula, the insertion derivative, and the cone argument on the growing interval. Then check the orientations in the categorical identification.
3. Read Section 4 independently. Check the two different directions of the winding and the twists of the second block.
4. Read Section 5 before Sections 6, 7 and 8. The diagonal changes of basis for the two Stokes transitions must agree. Check the perverse-sheaf comparison, arbitrary contours, and the transitivity argument for the signs.
5. Section 9 summarizes the outstanding cases. In particular, the full-flag lattice statement does not provide a categorical lift.
