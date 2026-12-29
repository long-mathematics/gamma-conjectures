# The sevenfold spectral census

29 December 2026. Proposed computer-assisted result for independent review. The [common reduction](README.md#mathematical-reduction) gives a Gamma statement from the tests below.

**Real parameters.** Every smooth toric Fano sevenfold admits a real logarithm $\tau$ where the positive mirror value is simple and strictly rightmost, the principal class is the Gamma line and the peripheral spectrum consists precisely of the rotations of that value by the index. The [20,530 witnesses](sevenfold.csv) use
$$
    \tau=(\log 2)\sum_j h_j D_j,\qquad 0\le h_j\le10 .
$$
For the other 51,726 varieties take $\tau=0$. This verifies the existence part of [GHIKLS, Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30) in dimension seven, subject to the classification and the replay. We do not claim that the size of the exponents is optimal.

**At logarithm zero.** Among 72,256 varieties we find 68,211 with SR. Of these, 64,395 have the Gamma line. The other 3,816 have principal class of rank zero. In 3,355 cases this happens under Property $\mathcal O$. Conversely there are 12,669 with the Gamma line and SR but without Property $\mathcal O$.

| Picard rank | O+ | O− | R+ | R− | C+ | C− |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 25 | 4 | 8 | 1 | 1 | 1 |
| 3 | 355 | 67 | 124 | 9 | 74 | 14 |
| 4 | 3,090 | 483 | 1,054 | 74 | 563 | 83 |
| 5 | 12,414 | 1,302 | 3,870 | 176 | 1,591 | 163 |
| 6 | 19,159 | 1,082 | 4,676 | 152 | 1,139 | 104 |
| 7 | 11,748 | 347 | 2,330 | 42 | 263 | 28 |
| 8 | 3,743 | 57 | 535 | 7 | 18 | 2 |
| 9 | 931 | 13 | 68 | 0 | 1 | 0 |
| 10 | 211 | 0 | 3 | 0 | 0 | 0 |
| 11 | 42 | 0 | 1 | 0 | 0 | 0 |
| 12 | 5 | 0 | 0 | 0 | 0 | 0 |
| 13 | 2 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **51,726** | **3,355** | **12,669** | **461** | **3,650** | **395** |

The [sheaf calculation](seven-sheaves.md) identifies exceptional representatives in all 68,211 SR cases. Of the 3,816 rank-zero cases, the [nef wall calculation](wall7.md) treats 2,209 with 1,208 prime divisors and 1,001 pairwise intersections as supports. The other 1,607 use the dual differential equation. Twelve of them have reducible support.

In particular, **Picard rank at least ten suffices for SR with the Gamma line at zero in dimension seven**. This bound is sharp. There are thirteen failures even under $\mathcal O$ at rank nine. The [transcript](sevenfold.log) also groups the results by Fano index. Five of the O− cases have index two.

## Numbering and exhaustiveness

Use the file [smooth_fano_7d.gz](https://polymake.org/polytopes/paffenholz/data/smooth-fano/smooth_fano_7d.gz) in the Paffenholz distribution. Its SHA-256 and entry count are checked in [sevenfold.py](sevenfold.py). Count the FACETS blocks from zero. In each block remove the first coordinate, one, in each row to obtain the list of ray generators. Label the rays in this order, again from zero. The last CSV column is a string of base-36 digits, including initial zeros. Each digit is one $h_j$. The rank column gives the total cohomology dimension.

The reader starts at a supporting basis and walks across ridges, proposing a new facet by replacing one ray. In the old basis a neighbor across a ridge must have coordinate $-1$ in the replaced position by smoothness. Among those candidates take the smallest slack for the old height. The verification does not require this search to be correct. Each proposed facet is checked against all generators, every generator occurs, all facets found are unimodular simplices, and every ridge belongs to two. The facet graph argument in [the common proof](README.md#completeness-and-reproduction) applies. On a collision of the invariant of sorted slack rows the additional test considers all possible images of the first facet, discarding a candidate if the multiset of its coordinate columns, individually sorted, disagrees. It then tries all coordinate permutations on the remaining candidates. All 277 comparisons certify inequivalence. The total count and the subtotals by number of rays agree with [Øbro, Theorem 1.1 and page 15](https://arxiv.org/pdf/0704.0049v1#page=15).

## A shortcut for positive instances

Take the polynomial $Q$ of index powers from the [spectral comparisons](README.md#how-the-comparisons-are-certified), let $b$ be the positive common denominator of the matrix, $r$ the index and $S>0$ the certified lower bound on the positive critical value. Test
$$
         A(z)=Q\big((255 b S/256)^r z\big).
$$
At least one root is strictly outside the unit circle. We can prove O+ by proving that exactly one root, counted with multiplicity, is outside and none is on the circle. To do so use repeated root squaring, writing $A(z)=E(z^2)+z F(z^2)$ and passing to $E(z)^2-z F(z)^2$. Indeed evaluation at $z^2$ gives $A(z)A(-z)$, so moduli are squared with multiplicity. A common nonzero scalar rescaling of the coefficients is harmless.

At any iteration it suffices that the absolute value of the coefficient of $z^{\deg A-1}$ be strictly larger than the sum of the absolute values of all other coefficients. Rouché gives the required root count. The implementation uses ball arithmetic, including in the scalings. If this sufficient test fails, use complete root isolation with multiplicities. This covers all the other labels in the table. Both at all ones and at each listed parameter the replay compares the full matrices produced by the two monomial reductions.

## Reproduction

Use the packages in [the list instructions](README.md). From this directory the following commands run the complete verification.

~~~sh
folder="$(mktemp -d)"
name=smooth_fano_7d.gz
curl --fail --location "https://polymake.org/polytopes/paffenholz/data/smooth-fano/$name" -o "$folder/$name"
python sevenfold.py "$folder/$name" > "$folder/rows"
python sevenfold.py "$folder/$name" --summarize "$folder/rows" > "$folder/report"
diff -u sevenfold.log "$folder/report"
~~~

The first Python command can be split with the option **--range** followed by two integers, start inclusive and stop exclusive. Pass all the resulting files to **--summarize** together. The latter requires every index to occur exactly once and performs the distinctness test. It assumes the row files were produced by the first command. No stored spectral estimates are used.

## Repeat calculation

A second calculation from the source and witness CSV completed all 72,256 rows in four disjoint ranges. The rows, sorted numerically on the fan label, agreed byte for byte with the first run, including all 20,530 weight strings and all slack digests. The summary and the 277 extra inequivalence comparisons agreed as well. This checks reproducibility with the same verifier. It does not constitute an independent proof review.

For the compressed source pinned by the reader the SHA-256 of the witness CSV is
~~~text
e6f54165687110af3e6cd9dd12e4b9ae0c2a13fbc3e0453eccbb23bf90eb76ca
~~~
and the SHA-256 of the sorted row output is
~~~text
944de9cb4f01e1a00140ced52ba5a3d6808c01728a5c13a19490f6117598048a
~~~
using LF line endings and the command below.

~~~sh
LC_ALL=C sort -n "$folder/rows" | sha256sum
~~~
