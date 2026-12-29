# Gamma II on the rank-seven symplectic Grassmannians

29 December 2026. Working evidence with AI assistance, subject to independent review.

## Three-planes

There is a [certificate](ig3.json) for $\operatorname{IG}(3,14)$. The [short replay](replay.py) is an exact integer calculation. It verifies a comparison with all 280 target columns, using 50,422 adjacent mutations and allowing independent shifts. The analytic calculation of the target has separate hypotheses and a separate reproduction procedure below.

| Dimension | Index | Nonzero values | Sector size | Zero multiplicity | First twist | Cut |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | 12 | 276 | 23 | 4 | −6 | 260 |

### Conditional implication

Use the [rank-six manuscript](../rank-six/main.tex), especially Section 3 on rotation and Section 4 on the reference and integrated pairing, with rank changed to seven. The needed assumptions are as follows.

1. The asymptotic indices are integral on the nearby tame locus and specialize for isolated outgoing values. Use Corollary 5 of the [ranks four and five manuscript](../ranks-four-five/main.tex) in arbitrary rank. The specialization argument of Lemma 6 there is applied beyond the ranks of its section, as explained in Section 1 of the rank-six manuscript. Only a separated simple eigenvalue, local analytic continuation and nearby integrality are needed for that extension. They are essential when turning intervals into exact indices.
2. The sector rotation in Section 3 of the rank-six manuscript applies with the lifted phases specified below. Its analytic inputs include the tame mutation rule of [Galkin–Golyshev–Iritani](https://arxiv.org/pdf/1404.6407v4) and generic semisimplicity and convergence for flags from [Li–Liu–Yu–Zhang](https://arxiv.org/abs/2610.28418v1).
3. The triangular elimination identifies the reference with classes of the full collection of [Samokhin and van der Kallen](https://arxiv.org/abs/2407.13653v5) in the conventions of Section 4 of the rank-six manuscript. The two Euler calculations below have this common input.

Under those inputs the computation gives Gamma II for $\operatorname{IG}(3,14)$. For the three additional dimension sets with maximum three, use also the insertion theorem of the rank-six manuscript. This last implication does not enter the single-quotient computation.

Here is the argument from the certificate. Write $G$ for the reference Euler form and $L$ for the Plücker twist. Write $D$ for the 23 normalized outgoing indices in decreasing height at phase $0.11279$ in the open sector of center $0.08903$ and width $2\pi/12$, in radians. The sector proposition makes
$$
 M=(L^{-6}D,L^{-5}D,\ldots,L^5D)
$$
the exterior list after numerical mutations, up to signs. Place the four central indices after the first 260 exterior columns. With $M=(M_+,M_-)$ at this cut, they belong to
$$
 \{z\in\mathbb Z^{280}: z^\mathsf{T} G M_+=0,\quad M_-^\mathsf{T}Gz=0\}.
$$
The replay inserts the supplied four columns $Z$ and checks that $T=(M_+,Z,M_-)$ is unimodular and $T^\mathsf{T}GT$ upper unitriangular. Expansion in $T$ shows that $Z$ is a basis of the displayed lattice, since the two triangular exterior submatrices are invertible. The central matrix $Z^\mathsf{T}GZ$ is the identity. Every integral vector of self-pairing one is a signed coordinate vector in this basis. Hence every possible central list is obtained by signs and permutations, all realized by shifts and orthogonal swaps.

A positive letter $j$ acts on columns in positions $j,j+1$ by $(v,w)\mapsto(w,v-\chi(v,w)w)$. A negative letter acts by its inverse. The JSON stores each run as a pair of signed endpoints, read inclusively in decreasing steps of one. Row labels and positions are one-based. The replay reverses this word from $T$ and obtains a diagonal sign matrix, with 154 negative entries. A forward replay also matched every column. These moves lift to mutations of the full reference collection. Reversing the central and sector moves gives the desired asymptotic list.

### How the word was found

The exterior columns determine a projector onto the central complement at the end of the list. Take the column lattice of
$$
 I-M(M^\mathsf{T}G^\mathsf{T}M)^{-1}M^\mathsf{T}G^\mathsf{T}
$$
by Hermite normal form. Reduction of its symmetrized Euler form gives four orthogonal roots. To pass the center left over $v$, replace $Z$ by $Z-v(v^\mathsf{T}GZ)$. The specified cut makes a large common part of the two ordered bases visible.

In the transition matrix from one list to the other, a column supported at one row with entry $\pm1$ gives a common class up to sign. Move that entry of each list to the front by positive mutations, keeping the selected vector fixed. The new comparison on the remaining columns deletes this row and column, since the mutations only change other vectors by the selected vector. The Euler form on the remainder is the Schur complement at the selected entry. Repetition reduces the initial problem to 23 dimensions. When no common column is visible, short mutations on **either** list expose further matches. In this case the successive residual sizes before those short words are 23, 18, 17, 14, 12, 11, 7 and 6. Concatenating the operations on the first list with the inverse of the operations on the second gives the certificate. Verification does not depend on this search heuristic.

## Reproduction

Use Python 3.12 with the [pinned packages](../requirements.txt). The integer replay only needs python-flint. Run the commands from this directory with assertions enabled.

```bash
python3 replay.py
```

The [expected transcript](check.log) is small. To regenerate the inputs, use a scratch directory outside the checkout with several gigabytes free. The transport also needs a C++17 compiler, OpenMP and development headers for FLINT, GMP and MPFR. The recorded run used Python-FLINT 0.8.0 with FLINT 3.3.1 and native FLINT 3.4.0. The worker count can be changed.

```bash
scratch=$(mktemp -d)
workers=4
python3 geometry.py 7,3
python3 weights.py "$scratch" "$workers" 7,3
python3 reference.py "$scratch" 7,3
python3 weyl.py "$scratch" 7,3
python3 assemble.py "$scratch" frame 7,3
python3 infinity.py "$scratch" 7,3
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra transport.cpp \
  -o "$scratch/transport" -lflint -lgmp -lmpfr
python3 rays.py "$scratch/transport" "$scratch/7-3" 7 3 1060 560 "$workers"
python3 assemble.py "$scratch" pair 7,3
python3 confirm.py "$scratch" 3
```

The verification of the complete characteristic polynomial is included in the first and last commands. To compare selected rays against the older dense Python transport using an intermediate point at distance 120 instead of 110, run `python3 dense.py "$scratch" 7 20`. These indices are zero-based. In a second run the dense transport matched both seed 7 (83 steps) and seed 20 (18 steps), with maximal index enclosure errors below $2^{-262}$ and $2^{-718}$ respectively. This checks the transport and path choice with the same geometric inputs. The full forward calculation is substantially longer than the integer replay.

See the [analytic details](transport.md) for the coordinate change, rounding and truncation bounds. The scripts contain parameter choices for further cases in progress. A parameter choice alone carries no conclusion.
