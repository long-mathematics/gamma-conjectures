# An outgoing calculation with a length-two Jordan block

29 December 2026. Extension of the [transport calculation](../rank-seven/transport.md) for the fourth maximal quotient in type $E_6$. The [sector argument](sectors/README.md#analytic-and-geometric-inputs) now gives a proposed conditional Gamma II comparison. It assumes the numerical Gamma II input at a nearby tame marking and the geometric reference, with the two-ray and rotation arguments there. Independent review is open.

## The exact obstruction

For $E_6/P_4$ the 720-dimensional operator $A$ has index grading modulo seven. On the successive residues $j=0,\dots,6$, the domain dimensions of $A_j$, their ranks, and the ranks after the next map are

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dimension | 102 | 102 | 104 | 103 | 102 | 103 | 104 |
| Rank | 102 | 101 | 101 | 101 | 101 | 101 | 101 |
| Two-step rank | 101 | 101 | 101 | 101 | 101 | 101 | 101 |

The multiplicity of zero in the characteristic polynomial is 13. Thus the kernel has dimension 12 and the kernel of the square has dimension 13. There is precisely one chain of length two. In the plus and minus lattices of [the diagram involution](sectors/fold.md), the ranks are 408 and 312, with respective zero multiplicities 9 and 4. Their polynomials on the nonzero orbits are squarefree of degrees 57 and 44 and the latter divides the former. The chain belongs to the plus space. There the maps on residues zero and one have ranks 58 and 57, both from spaces of dimension 58.

Take a primitive integer generator $v$ of $\ker(A_1 A_0)$ in the plus space and $w=A_0v$. Then $w\ne0$ and $A_1w=0$. In the spectral construction use $v/128,w/128$ as the first two central columns, and ordinary kernel bases for the rest. The common scale controls the norm of the grading matrix. The polynomial projection of the initial vector still works, since $A^7$ kills the generalized zero space. The program checks the equations for the two columns and that all the residue frames are invertible. In the spectral basis $A$ now has one additional matrix entry $1$ at (target, source) between the first two central coordinates.

The [two-ray proof](../stokes/README.md#two-opposite-orders) and the [pairing argument](sectors/fold.md) at the nonzero poles use only the separation of the whole central group. At each nonzero pole the restriction to the corresponding parity has one simple eigenvalue there. The two-by-two nilpotent matrix occurs away from that pole. Thus the regular outgoing germ still uses the same omitted row. The two-ray dimension argument permits generalized eigenspaces. This extension makes no diagonalizability assertion at zero.

## Resolvent and errors

Let $z$ be a step center in the Laplace plane, $h$ its increment and $J$ the nilpotent part on the center. For $z\ne0$ its resolvent factor is
$$
        h(zI-J)^{-1}=(h/z)I+(h/z^2)J,\qquad J^2=0.
$$
After applying the diagonal step formula and **before** solving the omitted row on the initial step, add the new source coordinate divided by $z$ to the new target coordinate. This implements the extra entry exactly. The [native program](../rank-seven/transport.cpp) checks
$$
             |h/z|+|h/z^2|<3/8
$$
in addition to the original bounds. It follows that the maximum row-sum bound on the resolvent factor stays below $3/8$. Thus the tail proof with the full grading norm and contraction $3/4$ is unchanged. This extra entry is enabled only by the two additional fields of the model header. The other inputs retain their old encoding.

The [test](chain_test.py) uses three nonzero poles on the unit circle and the two central coordinates. At the pole 1, with $b=1$, the only nonzero exterior coordinate is $g=z-1$. The source $u$ and target $v$, initially zero, obey
$$
          z u'=u-g,\qquad z v'-u'=v.
$$
The answers are $u=z-1-z\log z$ and $v=1-z+\log z$. With the additional entry disabled, the target vanishes. The program compares all five output balls at $z=2$ with these expressions after 29 steps. It tests both models and bounds the radii by $10^{-65}$.

## Larger norms

For the larger exceptional examples the path uses the second endpoint $\Lambda=384 e^{i\delta}$ and a first segment of length 110 if all moduli are below 50, or length 190 if they are only bounded by 90. Both points of the second segment project beyond the disk of poles in direction $e^{i\delta}$, as does the whole segment. For [the calibration](../rank-seven/infinity.py) write $a=\|A\|_\infty$, $c=\|R\|_1$ and $f=\dim X$. The same triangular solve as in [the pairing estimate](../rank-seven/transport.md#pairing) bounds the maximum-entry norm ratio at order $m>f+c$ by
$$
                     \frac{a(m+c+1/2)}{383(m-f-c)} .
$$
Indeed inversion of the right row operator costs at most $1/(m-f-c)$ by the geometric bound. The program requires $a\le150$ and takes at least 320 terms. It extends the truncation until this decreasing bound at the first omitted term is below $3/4$. Use one last-term bound for the tail if the ratio is below $1/2$, and three otherwise. The size of the last term is tested separately.

## Extraction and integral comparison

The three settings in the [sector table](sectors/README.md) use lower step thresholds of $93,70,0$ on the plus space and $90,64,0$ on the minus space, in descending priority. The recorded computation used CPU balls for 17 plus and 41 minus paths and the [adaptive fixed-point implementation](../rank-seven/fixed.md) with 185 extra bits for the other 40 plus and 3 minus paths. On plus paths 43 and 21 and minus paths 22, 16 and 32 (zero-based), all entries overlapped between the two implementations. This checks both types of resolvent. They share input and calibration.

The endpoint tail was below $2^{-944}$. The [diagram argument](sectors/fold.md) gives 44 pairs and thirteen single columns in a sector, so the seven twists give 707 exterior columns. All $720\cdot101=72\,720$ seed coordinates isolated integers with final radii below $2^{-509}$. The pure plus test excluded diagonal action on every double group. For the reference, a change in 713 reduced expressions in [K-localization](schubert_weyl.py) gives the same Euler and twist matrices.

Use twists $-4$ through $2$ and place the central group at the end. The [exact replay](sector_checks.py) checks the [285,977-letter word](sectors/E6P4.json) in both directions and the determinant-one isometry of the residual Euler form to the star with weights $(4,5,5)$. The [indefinite transitivity proof](../local-stokes/wild.md) then permits any integral upper unitriangular basis of that residual group. Thus no choice of an individual asymptotic solution in the length-two chain is required. Deletion of 4 leaves $A_2+A_1+A_2$, so the ordinary Grassmannian transfer gives all flag types containing 4.

## Reproduction

Use the [compiled transport and packages](sectors/README.md#reproduction) from this revision. For the spectral tests and model generation the following commands run in **homogeneous**. This computation can also use the original Demazure basis for $E_6/P_4$, which gives the same reference.

~~~sh
scratch=$(mktemp -d)
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra ../rank-seven/transport.cpp \
  -o "$scratch/rays" -lflint -lgmp -lmpfr
python3 chain_test.py "$scratch/rays"
python3 rootdata.py E64 E72 E88
python3 schubert.py "$scratch" E64 E72 E88
python3 batches.py "$scratch" E64
python3 batches.py "$scratch" E72
~~~

The [batch script](batches.py) uses the same input enclosures throughout each parity or quotient and partitions the jobs by the number of steps. The higher precision groups cover longer paths. The phase and sector center both equal $0.08442$ for $E_6/P_4$, $0.16883$ for $E_7/P_2$ and $0.05752$ for $E_8/P_8$, in radians. To perform the integrations and test extraction use the following. No angular choice by itself guarantees sufficiently narrow balls. In particular the last commands for a quotient require every preceding column for that quotient.

~~~sh
python3 batches.py "$scratch" E64 --exe "$scratch/rays" --workers 1
python3 batches.py "$scratch" E64 --finish
python3 batches.py "$scratch" E72 --exe "$scratch/rays" --workers 1
python3 batches.py "$scratch" E72 --finish
python3 transport.py "$scratch" "$scratch/rays" 1720 980 1 E88
~~~
