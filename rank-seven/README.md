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

## Four-planes

The [four-plane certificate](ig4.json) compares all 560 columns on $\operatorname{IG}(4,14)$ subject to the [conditional inputs](#conditional-implication). Take the 50 ordered seeds at phase $0.22667$ in the sector of center $0.25260$ and width $2\pi/11$. Put the ten central columns at the end of $(L^{-5}D,\ldots,L^5 D)$.

| Dimension | Index | Nonzero values | Sector size | Zero multiplicity | First twist | Cut |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 34 | 11 | 550 | 50 | 10 | −5 | 550 |

### The whole central lattice

Write $T=(M,Z)$ for the displayed list, $E=Z^\mathsf{T}GZ$. The [replay](replay.py) verifies that $T$ is unimodular with upper unitriangular Euler matrix. Thus $Z$ is a basis of the full integral lattice $z^\mathsf{T}GM=0$, by expansion in $T$. The replay also checks the integral matrix $P$ stored in the certificate under `tubular_change`. It satisfies
$$
 |\det P|=1,\qquad P^\mathsf{T}EP=E_{\rm tub},
$$
where $E_{\rm tub}$ is the two-center upper unitriangular matrix in the [elliptic calculation](../local-stokes/elliptic.md). The arms have lengths $1,2,5$, ordered from the inside out. Its symmetrization has a two-dimensional radical, so the enumeration for six-planes would not terminate here. This computation checks the **bilinear** form and integral index, without assuming a local model for the zero component.

Every integral upper unitriangular central basis has a reflection factorization of the same Coxeter transformation. In the indicated elliptic lattice these factorizations are reduced and generating. The [argument for both assertions](../local-stokes/elliptic.md) uses the absence of a root in the image of $1-C$ and the generation of all radical translates, respectively. The [residue test](../local-stokes/elliptic.py) checks the first obstruction separately. [Baumeister–Wegener–Yahiatene, Theorem 1.3](https://arxiv.org/pdf/1808.05083v5#page=5) gives a single Hurwitz orbit for this tubular $E_8^{(1,1)}$ system. Lifting the moves to bases leaves just independent signs. Thus one central list suffices for every allowed analytic marking. This step uses the elliptic theorem in addition to the common inputs.

### Comparison with the reference

The 550 exterior columns leave 145 coordinates after eliminating visible matches. Short mutations on both sides followed by further elimination leave ten. At this last step the Euler form on the target remainder equals $E_{\rm tub}$. Replacing its basis by the corresponding reference vectors suggests the change of basis on the center. The actual verification only uses the resulting square matrix and the word. Forward mutation from the reference and reverse replay from $T$ both match all 560 columns with 303 negative signs. There are 173,365 mutations in 1,234 runs. This gives the conditional Gamma II comparison for the quotient and, by subspace insertion, the eight dimension sets with maximum four.

## Five-planes

The [five-plane certificate](ig5.json) covers all 672 columns of $\operatorname{IG}(5,14)$ with the [same conditional inputs](#conditional-implication). The sector has center $0.10191$ and width $2\pi/10$ with phase $0.35862$. The list of nonzero indices is $(L^{-5}D,\ldots,L^4D)$ for the 67 ordered seed columns $D$. Insert the central columns $Z$ after the first 613 exterior columns.

| Dimension | Index | Nonzero values | Sector size | Zero multiplicity | First twist | Cut |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 35 | 10 | 670 | 67 | 2 | −5 | 613 |

The resulting matrix $T$ is unimodular with $T^\mathsf{T}GT$ upper unitriangular. As for three-planes, $Z$ spans the full integral complement cut out by the two triangularity conditions. The checker finds $Z^\mathsf{T}GZ=I_2$. There are only two possible ordered central bases modulo signs, interchanged by a single mutation.

The initial common-column elimination leaves 108 columns. Short mutations on either list, interleaved with further common-column eliminations, complete the comparison in 86 additional stages. The resulting word has length 286,166, compressed to 1,548 runs. The [forward computation](../rank-six/replay.py) and the [inverse replay](replay.py) agree on all 672 columns with 326 negative signs. Subject to the inputs above this gives Gamma II on the quotient and, by subspace insertion, on all 16 dimension sets with largest member five.

## Six-planes

The [six-plane certificate](ig6.json) compares all 448 columns of $\operatorname{IG}(6,14)$, with the same [conditional inputs](#conditional-implication). Its sector has center $0.29943$ and width $2\pi/9$ at phase $0.52131$. The list is $(L^{-4}D,\ldots,L^4D)$ with $D$ the 49 ordered seeds. Insert the seven central columns after the first 399 exterior columns.

| Dimension | Index | Nonzero values | Sector size | Zero multiplicity | First twist | Cut |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 33 | 9 | 441 | 49 | 7 | −4 | 399 |

Here the central lattice is larger than the origin factor of length four. We can work with the whole lattice without determining which of its vectors belong to that factor. As for three-planes, the square matrix $T$ is unimodular and $T^\mathsf{T}GT$ upper unitriangular. The central columns $Z$ therefore span precisely the required simultaneous orthogonal complement. Put $E=Z^\mathsf{T}GZ$. The symmetrization $B=E+E^\mathsf{T}$ is positive definite, with determinant 40. The [replay](replay.py) checks the positive leading minors.

For any integral column of Euler square one the Cauchy–Schwarz inequality in $B$ gives
$$
                  x_i^2\le 2(B^{-1})_{ii}.
$$
The program enumerates every integer point in this box and tests $x^\mathsf{T}E x=1$. Up to sign there are 13 possibilities. Extend a prefix by any root $x$ having $x^\mathsf{T}E y=0$ for every previous column $y$. At length seven this gives all 26,250 lists up to individual signs. Each is automatically a basis by the determinant of its triangular Gram matrix. A second calculation starts from the coordinate list, applies all adjacent positive moves, takes representatives modulo signs and repeats until the set stops growing. The sets agree exactly. The presence of an arbitrary central basis on the analytic side therefore creates no ambiguity for the mutation comparison.

The common-column reduction at this cut leaves 67 columns. A sequence of 21 words of length one or two on the two lists, each followed by further common-column reduction, exhausts the comparison. The resulting word has length 130,161, stored in 886 runs. Forward replay by the [rank-six routine](../rank-six/replay.py) and reverse replay here match every column with the same 219 negative signs. Together with the orbit calculation, this gives Gamma II for the quotient subject to the stated inputs. The implication for all 32 dimension sets with maximum six additionally uses subspace insertion.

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

For four-planes the following disjoint lists give the three choices of working precision and step order. Use this order of commands in one scratch directory.

~~~bash
python3 geometry.py 7,4
python3 weights.py "$scratch" "$workers" 7,4
python3 reference.py "$scratch" 7,4
python3 weyl.py "$scratch" 7,4
python3 assemble.py "$scratch" frame 7,4
python3 infinity.py "$scratch" 7,4
python3 rays.py "$scratch/transport" "$scratch/7-4" 7 4 1690 980 "$workers" \
    --only 17 12 23
python3 rays.py "$scratch/transport" "$scratch/7-4" 7 4 1530 910 "$workers" \
    --only 30 21 16 37 20 32 22 29 28 39 19 41 36 25
python3 rays.py "$scratch/transport" "$scratch/7-4" 7 4 1300 750 "$workers" \
    --only 35 9 8 18 11 3 33 4 15 45 5 42 31 40 24 14 44 47 1 46 26 7 38 \
           13 48 6 27 34 2 0 10 43 49
python3 assemble.py "$scratch" pair 7,4
python3 confirm.py "$scratch" 4
~~~

The independent Weyl calculation agrees with the raw Euler matrix and twist. The assembled Gamma pairing passes the twist and half-turn checks. The endpoint tail is below $2^{-894}$ and the maximum radius on the 50 recovered seed columns is below $2^{-118}$. They have 177 nonzero integer coordinates. Some paths in this run resumed from saved intermediate balls with the same path and precision. The reproduction commands recompute them from their initial conditions.

For five-planes the three calls below use disjoint seed indices. They can all use the CPU transport. The recorded computation used the [optional fixed-point implementation](fixed.md) with 185 extra bits for the last eight indices of the second call. For a literal split, put those eight indices in a separate call at the same precision and order with the fixed-point executable. For a second check, CPU continuation was completed for all these indices as well. On the nine shared paths 43, 8, 19, 2, 4, 44, 22, 36 and 40, all 6,048 fixed-point balls contained their CPU counterparts.

~~~bash
python3 geometry.py 7,5
python3 weights.py "$scratch" "$workers" 7,5
python3 reference.py "$scratch" 7,5
python3 weyl.py "$scratch" 7,5
python3 assemble.py "$scratch" frame 7,5
python3 infinity.py "$scratch" 7,5
python3 rays.py "$scratch/transport" "$scratch/7-5" 7 5 1760 1040 "$workers" \
    --only 13 16 28
python3 rays.py "$scratch/transport" "$scratch/7-5" 7 5 1640 965 "$workers" \
    --only 26 10 30 17 21 41 33 24 29 20 37 47 12 5 50 43 8 19 2 4 44 22 36 40
python3 rays.py "$scratch/transport" "$scratch/7-5" 7 5 1330 770 "$workers" \
    --only 23 9 25 7 34 48 27 56 60 57 42 15 46 54 49 31 63 1 3 18 \
           45 11 58 51 62 39 0 53 32 61 6 64 35 14 55 52 66 59 38 65
python3 assemble.py "$scratch" pair 7,5
python3 confirm.py "$scratch" 5
~~~

The two Euler calculations agree. The endpoint tail was below $2^{-867}$ and every one of the 45,024 seed coordinates had radius below $2^{-136}$ upon assembly. The 67 columns contain 196 nonzero integers. The translated and half-turned Gamma frames reproduce the twist and Euler data.

For six-planes use the same build and scratch directory. The two transport calls below use disjoint seed indices and must run successively if using the same output folder. The spectral setup and path files are regenerated each time. Their precision is specific to each invocation.

~~~bash
python3 geometry.py 7,6
python3 weights.py "$scratch" "$workers" 7,6
python3 reference.py "$scratch" 7,6
python3 weyl.py "$scratch" 7,6
python3 assemble.py "$scratch" frame 7,6
python3 infinity.py "$scratch" 7,6
python3 rays.py "$scratch/transport" "$scratch/7-6" 7 6 1500 830 "$workers" \
    --only 9 11 19 20 28
python3 rays.py "$scratch/transport" "$scratch/7-6" 7 6 1250 737 "$workers" \
    --only 0 1 2 3 4 5 6 7 8 10 12 13 14 15 16 17 18 21 22 23 24 25 26 27 \
           29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48
python3 assemble.py "$scratch" pair 7,6
python3 confirm.py "$scratch" 6
~~~

The independent Weyl calculation agrees with both raw Euler matrices, and the assembled Gamma frame passes the twist and half-turn checks. The endpoint tail is below $2^{-896}$ and the maximum radius on the assembled 49 seed columns is below $2^{-148}$. The 49 seeds have 154 nonzero integer coordinates in total. One can run a slower dense transport check with the alternative path by adding the command `python3 dense.py --k 6 "$scratch" 11 48`.

See the [analytic details](transport.md) for the coordinate change, rounding and truncation bounds.
