# Changing the parabolic in type G2

Research draft for Christopher D. Long, 15 December 2026. This is a proposed proof awaiting independent mathematical review. No public deposit has been made as part of this work.

## Reading order and scope

- Theorems 2 and 4 and Lemma 3 give the proposed Gamma II argument for the adjoint fivefold. Audit the vertical logarithm on the second copy, the uniform tail estimate, the quadric contour shift and the braid homotopy. The absolute argument is independent of the companion virtual pushforward draft.
- Theorem 5 and Corollary 6 give the restriction criterion and an integral test for replacing a path by categorical mutations on the quotient. The example uses all 25 exchanges to move the jump positions, leaving no exchanges that could change the induced flag. Theorem 5 alone realizes prescribed classes given the initial categorical realization and analytic endpoint comparison.
- Theorem 8 follows the actual objects through the word. In particular, check the exact sequence involving the spinor and the two projection adjoints. Corollary 9 is categorical in families. Theorem 10 is an additional Gamma II transfer conditional on the genus-zero statement in the companion virtual Schubert draft and the hypotheses stated on the base and total spaces. Check the joint regularity and the two orders of limits.
- For other parabolics, the projection-compatible starting collections of Samokhin and van der Kallen give simultaneous sublattices. One still needs a connection to the asymptotic flag by a suitable path. The algorithm makes no claim of general connectivity.

## Reproduction

Use a standard TeX Live installation with pdfLaTeX, Latin Modern and microtype. All references are embedded in the source. Run in a fresh directory with Python 3.12 and SymPy 1.14.0. Keep assertions enabled.

```sh
set -e
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
for f in check_*.py
do
  python3 "$f"
done > reproduced.txt
diff -u checks.txt reproduced.txt
python3 restrict_flags.py --test
python3 restrict_flags.py g2-input.json
```

The three check scripts verify the quantum Chevalley calculation, discriminants, rational root separation, Euler pairings, the restriction at each stage and both projective-line limits of the matrices. The proofs about flat sections and actual objects require separate review. The general restriction program has a separate output file, restriction-tests.txt. To regenerate the sample JSON in a fresh directory run python3 make_example.py.

## Using the general checker

Provide a JSON object with three fields as in the included example.

- gram gives the integral upper unitriangular Euler matrix in the initial ordered ambient basis.
- word is a list of signed one-based positions. A positive integer j gives the right mutation at j,j+1 retaining the right member. A negative sign gives the left mutation retaining the left member.
- sublattices maps names to integral matrices whose columns express a basis of each pullback lattice in the ambient basis. Matrices are stored as arrays of rows. For a starting collection adapted to all parabolics use the relevant columns of the identity matrix.

For each lattice the program reports the initial pivots and distance, initial adapted basis in sublattice coordinates, signed word on the quotient up to shifts, and final positions. A change triple lists the ambient step, the position downstairs and a signed power. An empty restricted word is meaningful when the induced flag never changes. It does not imply that the ambient objects remain unchanged. A failing determinant is inconclusive. It can be appropriate to try another connecting path. The starting realization, the geometric identification of the pullback lattice and the analytic interpretation have to be supplied separately.

