# Virtual pushforwards for flag bundles

Research draft for Christopher D. Long, 15 December 2026. The text is a proposed proof awaiting expert review. This is not a public deposit.

## Reading order

- Theorem 1 is the main genus-zero statement in rational Chow. It concerns the projection followed by stabilization, with all relative degrees retained. The sole input used in the companion G2 draft is its three-point primary case.
- Sections 2 through 4 give the genus-zero argument. The two places to audit first are compatibility of the normal-section obstruction theories with stabilization and the dimension bound on the image of the section evaluation map. Section 6 gives an independent incidence computation of the latter for ordinary flags.
- Theorem 5 is the proposed all-genus extension. In particular, review the comparison of derived mapping stacks in Lemma 6, the ambient component argument in Lemma 8, and the labelled graph computation in Section 7. The genus-zero proof has no dependency on these arguments.
- Section 8 gives the reduction count, Segre bound and incidence criterion. Appendix A provides a second route from genus zero to the reduction count. Check the exclusion of rational bridges and the passage from a smoothing to a fixed marked curve.
- Section 9 concerns positive-genus primary Grassmannian coefficients. Their arithmetic as quantum-ring coefficients can be tested separately from the virtual-class interpretation.

## Reproduction

Use pdfLaTeX from a standard TeX Live installation with Latin Modern and microtype. All references are embedded in the TeX file. Run in a fresh directory.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

The five scripts use the Python standard library and were run with Python 3.12.16. Keep assertions enabled. To compare with the supplied output on a POSIX system use

```sh
set -e
for f in check_*.py
do
  python3 "$f"
done > reproduced.txt
diff -u checks.txt reproduced.txt
```

The scripts check flag incidence dimensions, descendant examples, Grassmannian shifts, diagonal witnesses, contents of Euler powers, and the rank-three Chevalley computation. These finite calculations do not validate the geometric arguments. The range of each check is recorded in its code and output. No priority claim is made.

