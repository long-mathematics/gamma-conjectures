# Which logarithmic lifts connect on a symplectic flag?

Private working draft, 15 December 2026. Automated mathematical and computational checks have been run. No publication, priority claim, or human sign-off is implied.

## Results and boundaries

* Sections 2 and 3 give the interval of windings and the elementary paths within it in every rank. The unrestricted distance between the two extremes remains bounded here, with the exact value proved when n = 2 and for paths keeping the complete rows.
* Section 4 realizes the induced two-plane flag from Kuznetsov's collection in every rank. Section 5 distinguishes choosing a starting collection by block replacement from proving a mutation word from the fixed Samokhin and van der Kallen reference. The latter comparison is certified for C2 through C7.
* The analytic interpretation of the two-step input is inherited from Section 4 of the companion draft, available in [parabolic-paths/main.tex](../parabolic-paths/main.tex). The lattice theorems do not require it. The proof does not identify the induced flags with the smaller quantum systems' own asymptotic bases.
* Section 6 treats the general one-parameter determinant test. It gives a necessary test and no assertion about a mutation component beyond the stated cases.

## Reproduction

Build main.tex with pdflatex three times. All references are in the source. The accompanying Python checks were run using Python 3.12.16 and SymPy 1.14.0. Use ordinary Python with assertions enabled. No network or data downloads are required. Run the following from the checks directory.

```sh
python flag.py 2 3 4 5 6
python flag.py 7
python check_windings.py 2 3 4 5 6
python twist.py 7 2 3 4 5 6
python plane_order.py 2 3 4 5 6 7 8
python check_kuznetsov_order.py 2 3 4 5 6 7 8
python explicit.py
python neighbours.py 22
```

The files paths.log and seven.log record the two reference calculations. Global Weyl labels are zero-based. Raw labels and mutation positions are one-based. A positive move is right, a negative move left. The stable extraction and internal sort are specified by their target orders. Each time, move the desired next label left to the beginning of the remaining sequence, keeping that label. The return words are printed in full. The full ambient extraction count is computed by a formula. Millions of ambient matrices are never built.

The default path audit tracks the restricted pivots at every exchange, and the optional --kernels argument to flag.py recomputes the determinants using saturated nullspaces. It is slower. The scripts also check the separate comparisons with the twisted Kuznetsov collection. The competing-order witnesses have format (row A, row B, two-plane column, raw column). The two-plane column is matched to A and has a nonzero entry at B. The raw column is matched to B and has a nonzero entry at A.

The direct root-exchange sweep in windings.log gives the first failing prefix length, induced rank and determinant, or a pass. The longer sweep in twist.log reuses the zero-winding fixed lattice by integral basis changes. The direct C7 computation was stopped for runtime and replaced by this second method, which agrees on all 65 values in C2 through C6. The faster sweep covers 84 values in C2 through C7. The tail exclusions outside the sweeps are by proof.

The auxiliary check_kuznetsov_order.py calculates the two-plane order from the fixed lattice under root exchange. The independent order check in plane.log records one-based pivot positions in the proposed order. The entry-by-entry tests of the explicit columns up to sign are in explicit.log. The short interval checks in neighbours.log use the row description and test the axis argument for a single mutation on each restriction. They do not compute full root systems.

## Research-radar review

The repository was reviewed at commit 2e093e2249b03237e5ec63a146f9e9c1e00b1a4a. The December 7–15 weekly notes and the stable Adams repair prompted a check of marked lifts. Neither is a mathematical premise of the proofs. The two Gamma method cards in the weekly batch address arithmetic questions. The earlier Hu–Ke–Li–Su item is relevant to the analytic strategy and was already in the prior program.

* [Weekly review](https://github.com/long-mathematics/research-radar/blob/2e093e2249b03237e5ec63a146f9e9c1e00b1a4a/notes/week-1215.md)
* [Marked loops and lattices](https://github.com/long-mathematics/research-radar/blob/2e093e2249b03237e5ec63a146f9e9c1e00b1a4a/notes/adams.md)
* [The earlier Gamma-II strategy entry](https://github.com/long-mathematics/research-radar/blob/2e093e2249b03237e5ec63a146f9e9c1e00b1a4a/notes/methods/year.md#year-27)
