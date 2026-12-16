# A Gamma marking on IG(3,10)

[Draft](ig310.pdf) · [LaTeX](main.tex) · [Certificate](ig310.json) · [Verifier](verify_ig.py) · [Transcript](check.log)

The 80-dimensional small quantum system on the three-plane quotient has simple spectrum. At the lifted phase $-1879/5000$, the proposed asymptotic list is obtained from the fixed Samokhin–van der Kallen reference by **735 right and 32 left mutations**, up to independent signs. This gives a conditional proof for the quotient and an elementary lift to each consecutive flag containing dimension three. It leaves general descent open.

## What to check

The analytic identification uses [Flag fibrations, proposed theorem 6](../flag-fibrations/main.tex) for integrality. Each of the 6,400 coordinate enclosures at the final phase lies within $10^{-16}$ of one integer. Without the integrality input these are proximity statements. Exact mutation replay certifies the listed integer matrix independently of that hypothesis. The argument and its companion inputs await independent review.

The direct calculation uses the [rank-four finite pairing](../rank-four/) with a shorter recurrence for the dual expansion. The verifier uses 840-bit complex balls and outgoing Taylor terms through 340, increasing to 1344 bits and 660 terms on 31 long contours. It evaluates the dual series through 120 and bounds both tails. The [quantum Chevalley rule](https://arxiv.org/abs/1303.6013v1), [half-turn and mutation conventions](https://arxiv.org/abs/1404.6407v4) and [parabolic reference](https://arxiv.org/abs/2407.13653v5) are key review points.

A second calculation starts with ten columns at phase $81/400$, twists these through eight sectors and rotates to the common phase. Both methods share the quantum matrix, reference and Gamma framing. The sector order alone stalls after 76 pivots. A left mutation at 78 permits all 80. The final common phase permits all 80 directly.

## Certificate format

- `columns` lists the 80 coordinate vectors in decreasing projected height in the reference basis.
- `word` starts at the reference. A positive letter acts by right mutation at that one-based position and its successor. A negative letter denotes the inverse at the absolute position.
- `sector` lists the ten columns for the poles with absolute argument below $\pi/8$ at the initial phase.
- `sweep` acts on the concatenation of the eight twists, from $-3$ to $4$, of `sector`. Its 924 moves recover `columns`. They are separate from the 767 letters of `word`.

## Reproduction

Use Python 3.12 with assertions enabled and the pinned root dependencies. From the repository root run

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python verify.py --only three-ten
```

For the ten-column proof alone run `python three-ten/verify_ig.py --sector-only`. This checks the sector enclosures, rotations and reference word against the same JSON. It skips the more expensive 80 direct checks at the final phase.

The default uses 16 workers on systems with fork and one elsewhere. For a serial replay use `python three-ten/verify_ig.py --workers 1`. The script imports helpers from complete-deformation and marked-paths/checks. Only `--generate` rewrites the JSON file. Rebuild the PDF by running pdfLaTeX three times on main.tex from this directory.

## Further spectra

[Exact spectrum tests](spectra.py) · [Results](spectra.log)

Section 7 gives a general reconstruction for even index and simple nonzero spectrum. It reduces the analytic inputs for IG(3,12) to 16 columns. On IG(3,2n) with $n$ congruent to 1 modulo 3 the grading forces at least $(2n-2)/3$ zero values. The small spectra on IG(3,14), IG(4,10) and LG(5,10) have zero multiplicities 4, 3 and 2. Section 8 proves that the zero factor on IG(4,10) is the truncated polynomial algebra $\mathbb C[x]/(x^3)$. Its Gamma marking requires further work.

Theorem 6 gives a separate obstruction for **every even $k$ with $2\le k<n$**. The grading automorphism has trace of absolute value strictly between zero and one. Semisimplicity would make this trace a count of fixed primitive idempotents. Consequently no small point of IG(k,2n) is semisimple in this range. The argument is independent of the Gamma integrality input.

Theorem 8 gives a tame holomorphic arc on the big germ of IG(4,10). In local coordinates the three central values are $3t\lambda/4$ for $\lambda^3=t$, and the 77 remaining values stay fixed. The proof uses the computed compressed grading and generic big semisimplicity. A circle on this arc gives four consecutive cyclic shifts of the central triple. Theorem 9 determines its Euler pairing as the directed $A_3$ chain up to signs in a suitable chamber.

Proposition 10 reduces the orbit comparison to the 77 exterior indices and the integral Euler complement between the two exterior lists. The 16 possible semiorthonormal triples in that complement up to signs are all related by mutations. The exterior calculation and a mutation comparison with the reference are still needed for IG(4,10).
