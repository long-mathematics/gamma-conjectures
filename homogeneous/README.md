# Gamma II for the exceptional minuscule varieties

29 December 2026. Proposed proof with AI assistance. The mathematical argument and calculations await independent review.

**Claim.** The Cayley plane $E_6/P_1\simeq E_6/P_6$ and the Freudenthal variety $E_7/P_7$ satisfy [Gamma Conjecture II of Galkin, Golyshev and Iritani, Conjecture 4.6.1](https://arxiv.org/pdf/1404.6407v4#page=35). We work at the small point $q=1$ with logarithm zero. Our outgoing phase is $13/100$ radians. The result includes the individual primitive idempotents with Euler value zero. Their internal order below is fixed by a rational auxiliary operator.

| Space and data | Dimension | Index | Classes | Positions at zero | Reference moves | Analytic moves |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| [Cayley plane, node 1](E6P1.json) | 16 | 12 | 27 | 13–15 | 169 | 151 |
| [Cayley plane, node 6](E6P6.json) | 16 | 12 | 27 | 13–15 | 168 | 151 |
| [Freudenthal variety](E7P7.json) | 27 | 18 | 56 | 28–29 | 855 | 815 |

The idea is to recover the complete asymptotic flag at each of two opposite rays from the line of the structure sheaf, its line twists and their Euler duals. A Lie algebra action turns these distinguished lines into linear equations. A trace calculation fixes the diagonal parts of the solutions. Positivity forces every remaining term to move strictly toward faster decay at the given ray. The two flags determine every marked line. The Gamma class contributes rational coefficients after a change of frame preserving this Lie algebra.

## Argument

1. [Root data and the reference](reference.md) give the quantum divisor, the Poincaré form, the exceptional objects and the class matrices. The calculation uses the full collection of Samokhin and van der Kallen.
2. [The Lie algebra calculation](lie.md) proves semisimplicity and distinguishes the individual idempotent lines. It shows why odd zeta values drop out of the equations.
3. [The two filtrations](rays.md) prove the reconstruction from the rotated principal solutions and identify its phase and normalization. This step uses Gamma I on flag varieties. It does not require a theorem on integrality of the asymptotic basis.
4. [The mutation calculation](#mutations) produces a full exceptional collection with the recovered normalized columns. All required changes of basis are calculated over the rationals or integers. The angle sorting uses strict interval tests for different exponents and exact cyclotomic remainders for ties.

## Mutations

Write $G$ for the reference Euler matrix and $Z$ for the analytic columns in that basis. The calculations verify that both $G$ and $Z^\mathsf{T}GZ$ are upper unitriangular. For a column with only one nonzero entry among the unselected rows, select that column and the corresponding row if that entry is a unit. Delete the row and column and continue. [match.py](match.py) verifies that this exhausts both lists. Consequently the first $j$ selected analytic and reference vectors have the same span for every $j$.

To sort either list, move the next desired label left across the remaining tail by the adjacent operation
$$
                     (v,w)\longmapsto (w,v-\chi(v,w)w).
$$
Each unselected entry still agrees with its original value modulo the selected span. Thus every prefix of the sorted list spans its original selected subspace. The two sorted lists agree up to signs, since the left Euler orthogonal of the previous prefix in the current one is a line and both next vectors have square one. The program checks this agreement also by direct multiplication.

Perform the reference sorting on actual exceptional objects and then undo the analytic sorting. Mutations preserve fullness and exceptionality. The triangles induce the displayed rule or its inverse on $K_0$ up to signs, which commute through the word with their labels. Shifts correct the final signs. This realizes the normalized columns. The total lengths are 320, 319 and 1,670 respectively. No categorical commutativity is inferred from a zero Euler pairing. For a nearby tame marking the canonical coordinates can be separated in the chosen order by arbitrarily small perturbations, then use [GGI, Proposition 2.5.1 and Remark 4.6.3](https://arxiv.org/pdf/1404.6407v4).

## Verification

For the mutation calculation alone, run the following command in this directory with Python 3.12 and assertions enabled. It reads just the integer data and uses the standard library.

~~~sh
python3 match.py
~~~

For the Lie algebra, characteristic classes and both flags use the [pinned packages](../requirements.txt). This run takes the stored reference matrices as input and recomputes all the analytic columns. See [the expected results](check.log).

~~~sh
python3 recover.py
python3 match.py
python3 audit.py
~~~

To rebuild the reference matrices from Cartan data, including the separate localization check, run the commands below. The second line takes longer, chiefly for the Demazure strings in type $E_7$. The fourth line computes some outgoing columns independently by interval integration. The last line compares all three reference matrices and the selected columns to the reconstruction.

~~~sh
scratch=$(mktemp -d)
python3 basis.py "$scratch" E61 E66 E77
python3 euler.py "$scratch" E61 E66 E77
python3 seeds.py "$scratch" E61 E66 E77
python3 recover.py "$scratch"
~~~

The [audit note](audit.md) separates the mathematical inputs from the finite tests, gives the second transport path and identifies the remaining checks. A near-integer from integration is used only as a check here.
