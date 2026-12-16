# Gamma Conjecture II for symplectic flags of rank six

[Working draft](rank-six.pdf) · [Source](main.tex) · [Integer replay](replay.py) · [Analytic verification](analytic.py) · [Character check](characters.py)

We propose a computer-assisted proof for every nonempty subset of dimensions in type $C_6$. The argument is AI-generated and awaits independent review. It uses the **arbitrary-rank integrality input** of Corollary 5 in the [rank-four and rank-five manuscript](../ranks-four-five/) and the comparison arguments there. The earlier [Lagrangian note](../lg6/) supplies the separate calculation on $LG(6,12)$ and the extension to arbitrary subspace insertions, both included in this draft. There is no claim here for every symplectic rank.

## What the reduction does

Fix the largest retained dimension $k$. Establish the conjecture on the maximal quotient and then insert the other dimensions in decreasing order. A relative Grassmannian is taken inside the smallest currently retained subspace. This gives $2^{k-1}$ types for each $k$, including the maximal quotient itself. These counts overlap earlier results.

| Largest dimension | Quotient | Types | Seed columns | Twist range | Nonzero columns | Central columns | Signed moves |
| ---: | --- | ---: | ---: | --- | ---: | --- | ---: |
| 1 | Projective 11-space | 1 | — | — | — | — | Galkin–Golyshev–Iritani |
| 2 | [IG(2,12)](ig2.json) | 2 | 5 | −5 to 5 | 55 | 5 after 47 | 748 |
| 3 | [IG(3,12)](ig3.json) | 4 | 16 | −4 to 5 | 160 | 0 | 5,125 |
| 4 | [IG(4,12)](ig4.json) | 8 | 26 | −4 to 4 | 234 | 6 after 226 | 11,975 |
| 5 | [IG(5,12)](ig5.json) | 16 | 24 | −3 to 4 | 192 | 0 | 6,273 |
| 6 | [LG(6,12)](../lg6/certificate.json) | 32 | — | direct | 63 | 1 after 30 | 215 |

The sector argument in Section 2 compares lists computed at different lifted phases. One must first turn a sector split by the middle ray to that ray. Sweeping each half separately, then moving the central block to the end while preserving all exterior entries, allows the split portions to be reunited. The final list of Plücker translates is generally a mutation of an asymptotic basis. Its order alone does not define a common phase.

## Reproduction

Use the [pinned environment](../requirements.txt) with Python 3.12 and assertions enabled from the repository root. For the fast checks run

```sh
python verify.py --only rank-six/
python verify.py --only lg6/
```

The [integer transcript](check.log) tests the supplied Euler form $G$, Plücker operator $L$, seeds $D_0$ and central columns. Each input matrix is an array of sparse columns, with one-based row numbers. The verifier concatenates consecutive $L^jD_0$, inserts the indicated central block at the specified cut, checks determinant and Euler matrix and replays every word from the identity up to column signs. A positive letter $i$ sends the adjacent columns $v,w$ in positions $i,i+1$ to $w,v-(v^tGw)w$. A negative letter acts by the inverse at its absolute position.

For each nonempty central block the [orbit checker](orbit.py) factors the symmetrized form over the rationals, enumerates all square-two vectors up to sign, extends every semiorthonormal list and compares the resulting set of bases with the orbit of the identity. This addresses the ambiguity from moving to a nearby tame point. The fast checks assume the supplied analytic input matrices.

To check those inputs, run the following longer calculations. The number of workers is adjustable. Parallel transport uses Unix fork.

```sh
python rank-six/characters.py 2 3 4 5
for k in 2 3 4 5; do
    python rank-six/analytic.py "$k" --workers 8 || exit 1
done
python lg6/verify_lg.py --workers 8 --out regenerated.json
cmp lg6/certificate.json regenerated.json
(cd lg6 && python check_zero.py)
```

The character check uses only Weyl alternation and exact integer series for the pairings. It shares the signed permutations and raw reference characters with the analytic code. The latter obtains both reference matrices by the half-turn identity and then computes the outgoing seed columns from the quantum Chevalley operator. The bound at infinity for the four-plane calculation uses twice the norm of term 200. The uniform majorant at 201 is below $3/5$ and exceeds $1/2$.

## Review priorities

1. Check the rotation identity, the direction of the mutations and the separation of forward rays from omitted poles in Proposition 2. This is the step that extends the sector computation to the other columns.
2. Check the dependence on integrality and the outgoing contour in the earlier manuscript. An interval containing one integer identifies the index only after integrality is proved.
3. Check the generalization of the relative comparison to arbitrary insertions, especially the dimension drop for lower-degree lifts and the separation of equal sums by higher elementary symmetric polynomials.
4. Check the reference descent against the Samokhin–van der Kallen conventions. Neither the integer replay nor agreement between the two Euler computations independently establishes this categorical identification.

To build the paper, run three passes of `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex` in this directory.

## Verification record, 16 December 2026

The four intermediate calculations used 71 interval transports. The two- and three-plane verifier runs recomputed the frame, calibration at infinity and rays together. The larger four- and five-plane runs computed those parts in stages, saving interval enclosures between stages. The final check recomputed the spectrum and seed order, then paired the saved frames and transported vectors with the endpoint series. A full single-command run for each of the two larger cases has not been repeated. The separate exact character calculation agreed with the two reference matrices in all four cases. The corrected four-plane calibration was recomputed before the final pairing.

The central lists modulo signs numbered 1,296 on the two-plane quotient and 31,250 on the four-plane quotient. In each case one orbit exhausted all lists. The integer replay includes every central column. The earlier clean Lagrangian run regenerated its certificate byte for byte, and the additional zero-column check agreed.

These are automated checks. They do not certify the geometric input, the contour argument or the relative comparison. The rank-six working draft has not been submitted.
