# Gamma indices on the rank-six Lagrangian Grassmannian

[Working draft](lg6.pdf) · [Source](main.tex) · [Verifier](verify_lg.py) · [Integer certificate](certificate.json)

The draft proposes a computer-assisted proof for $LG(6,12)$ and the 32 rank-six dimension sets containing 6. This count includes some cases covered previously, such as the complete flag. The proof uses Corollary 5 and the analytic comparison of the [submitted rank-four and rank-five manuscript](../ranks-four-five/). It is AI-generated, awaits independent review and has not been submitted.

## Results and scope

At $q=1$ with zero logarithm, use phase $123/1000$ radians. All 64 Euler values are simple. Ordered by decreasing height, the 31st column has eigenvalue zero. Its reference coordinate vector is the 32nd standard basis vector up to sign. The certificate contains the coordinate columns followed by the central enumeration counts and 215 signed adjacent moves from the Samokhin–van der Kallen reference. The indices are one-based, with 191 positive right moves and 24 negative inverse moves.

The transfer argument in Section 2 treats an arbitrary subspace in the smallest tautological bundle. It gives a direct homogeneous version of the more general inheritance argument in [Flag fibrations](../flag-fibrations/). The dimension estimate for all losses and the separation of equal sums by higher elementary symmetric functions are the changes from the earlier submission. This reduces the remaining flag problem to maximal quotients. It does not handle all such quotients.

## Reproduce

Use the [pinned environment](../requirements.txt) with Python 3.12, assertions enabled, from the repository root.

```sh
python verify.py --only lg6/
```

This [integer replay](check.log) accepts the 63 nonzero columns as input, reconstructs the Euler matrix and central column and checks the entire mutation word. It does not test the analytic identification. To recompute the columns by interval arithmetic without reading the certificate, run on a Unix system

```sh
python lg6/verify_lg.py --workers 10 --out regenerated.json
cmp lg6/certificate.json regenerated.json
```

The verifier imports [the original routines](../anc/flags45.py) for the signed Weyl conventions, Gamma frame, Taylor steps and integer replay. It uses arbitrary-precision integer arithmetic for the Euler product, Taylor order 22 for the Gamma factor at infinity and the dimension-specific bounds in the draft. A clean run with only those two Python files generated the committed certificate byte for byte.

The [extra test](check_zero.py) computes the zero column directly instead of using its orthogonality equations. It takes 65 Taylor steps on the recorded run. This cross-check shares the calibration and transport routines with the main comparison.

```sh
cd lg6
python check_zero.py
```

To rebuild the PDF in this directory, run three passes of `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex`. The deposited papers and their original verifiers are unchanged.
