# Verification and points to challenge

These tests were run during development. They provide alternative mathematical and computational checks. They share some of the inputs and were made by the same research assistant. Independent review remains outstanding.

## Reversing the calculation

[The first program](recover.py) computes lifts, finds eigenvectors and takes intersections. [The second](audit.py) starts with the proposed classes. It conjugates the whole Lie algebra into those coordinates, reverses the generator order and obtains the two stabilizers by rational row reduction on the line equations. It checks triangularity on **every basis element** of each stabilizer. This includes absence of all off-diagonal terms in the entire zero block.

In that basis the trace on either stabilizer is just the ordinary dot product of the diagonals. The program solves the dual equations directly on the diagonal space. It checks agreement of the two answers, separation by the two coefficient systems $3^j$ and $(-5)^j$, the order for the first one inside ties, and all strict height comparisons at 256 bits. No lift or eigenvector extraction is used in this test. In particular a choice of trace radical correction has no effect on any of these diagonals.

For the diagonal answers $m_{ij}$ form the polynomial
$$
              \prod_i\left(y-\sum_j x^j m_{ij}\right)
                     \quad\text{in }\mathbb Q[x]/(\Phi_r(x))[y].
$$
All coefficients match those of the characteristic polynomial of $A$ after scaling the roots. The coefficient in degree $N-r$ determines the $r$th power of the scale. One must keep this power in the cyclotomic field. The test checks conjugation invariance there and positivity at $x=e^{-2\pi i/r}$. It compares every coefficient, including all higher powers of the scale. The two Cayley plane calculations are also compared in ordinary Schubert coordinates via $1\leftrightarrow6,\ 3\leftrightarrow5$. Both the Euler operator and all individual moment columns agree up to the allowed column signs.

## Euler form by specialization

[The localization program](euler.py) takes as input the raw weight multiplicities used in [the reference](reference.md). At a fixed point with tangent exponents $v$ along $2\rho^\vee$ the denominator is $\prod_v(1-t^{-v})$. Use the common denominator over all positive roots at the identity. For $v<0$ the required change to a positive absolute exponent in the denominator contributes $-t^v$ in the numerator. The remaining factors in the complementary root multiset are $1-t^{-b}$ with $b>0$. Divide these by $x$ when setting $t=1+x$. Exactly $f$ orders of vanishing remain to cancel in the common denominator. Hence it suffices to extract the coefficient of $x^f$ after summing the adjusted numerators and divide by the product of all positive root exponents. The quotient is regular by the equivariant Euler formula. Dualizing the first character negates its exponents. For the twisted check add the exponent of $w\omega_k$ to the second character. The program repeats the projection by direct column elimination and compares both results with the calculation by characteristic classes.

## Transport check

For each orbit of simple nonzero values use the member in the sector of center $0.11$ and half-angle $\pi/r$. The outgoing angle is $0.13$. The two paths below calculate only those columns. The exact proof of the full list is independent of these integrations. Both use the same calibration, comparison at infinity and root data. In particular neither provides a separate audit of the input character formulas.

[seeds.py](seeds.py) uses the full spectral matrix $V$ and solves for $C=V^{-1}\mu V$. It compares that solution to the Fourier transform of the residue degree matrices. It also checks the twist and half-turn pairing of the actual Gamma frame. Use the integrated equation and endpoint formula in [the transport note](../rank-seven/transport.md) and the full recurrence in [flags45.py](../anc/flags45.py), with $b=\lceil f/2\rceil$. The two segments run from $u$ to $u+120e^{i\delta}$ and then to $384e^{i\delta}$. At working precision 800 bits and order $K=400$, all ordinary step ratios are below $0.37$ and $0.37(1+\|C\|_\infty/K)<1/2$. The initial pole row is supplied after the other rows by its zero diagonal. Its factor $\|C\|_\infty/j$ is below one in the tail. Thus the last maximum term bounds the remaining tail. The comparison at infinity includes the geometric remainder after order 320.

For a second path after running [the reference and dense calculations](README.md#verification), use a C++17 compiler with OpenMP and FLINT 3 with GMP and MPFR.

~~~sh
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra ../rank-seven/transport.cpp -o "$scratch/rays" -lflint -lgmp -lmpfr
python3 transport.py "$scratch" "$scratch/rays" 920 500 1 E61 E66 E77
~~~

Here the intermediate distance is 110 and the Taylor recurrence uses cyclic transforms with separate propagation of the input radii. The second segment stays beyond all poles in projection, since their moduli are below 50. The maximum final coordinate radius was below $2^{-524}$ in all three calculations. Both integrations isolate the same seven columns up to sign, and the exact reconstruction matches them. An interval containing an integer by itself would leave a gap in proving integrality.

## Outstanding review

* Check the use of SVK on the parabolic, especially the full flag cone, passage to summands, reversal of order and the diagram opposition in type $E_6$.
* Check the convention for the equivariant restrictions and cup product. Both programs testing the Lie action use the same root data.
* Check the Lie normalization at the regular singularity and on a sector of opening greater than $\pi$. A leading asymptotic on just one ray would give a weaker statement.
* Challenge the signs in the half-turn, the selected lifted twists for each ray and the use of two different auxiliary sectors. The argument about the trace radical must exclude mixing within tied blocks. Matching a characteristic polynomial alone would give no such conclusion.
* Verify the mutation convention and the change from normalized lines to ordered objects. The standard-library checker realizes both sorting sequences on classes. The categorical step uses the actual full reference collection and the mutation triangles.
