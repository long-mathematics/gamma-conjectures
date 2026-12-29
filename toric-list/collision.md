# Exact tests at the tuned positive collision

Use [the projection](projection.md) and [the local analysis](tuned.md). Set the two vertical coefficients to one and all the other coefficients to $\epsilon$. Count an unordered opposite pair once, with the lower ray number as $e$. We consider **only** pairs admitting an even relation. Thus additional values coalesce with the vertical value $2$. The assertion is for all sufficiently small positive $\epsilon$ on this path.

| Dimension | Pairs tested | Simple rightmost positive minimum | Faster displacement to the right | Failure at linear order |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 27 | 27 | 0 | 0 |
| 5 | 232 | 175 | 57 | 0 |
| 6 | 2,542 | 1,510 | 1,027 | 5 |

In particular **in dimension five this path works exactly when no even circuit has a polar segment of length one**. This is for the complete list of smooth toric Fano fivefolds. Among the 57 failures the numbers with one, two and three such segments are respectively 46, 3 and 8. Every one of these failures persists for arbitrary horizontal coefficients in a compact positive set by [the varying-weight argument](tuned.md#5-allowing-the-weights-to-vary). The successes refer to the specified path. On success the principal line is Gamma. Failure here means a strictly larger real part than that of the positive minimum. The fast test alone does not require simplicity of the competing leader.

In dimension six the separate [calculation from the fan](links.py) agrees with the polynomial on the fastest scale and the number of roots at it in all 2,542 cases. Of the 137 square-root splittings, 105 have a leader strictly to the right of the positive minimum. The other 32 have purely imaginary leading terms and the positive minimum wins at linear order. For those 32 see the [analytic strips](strips.md) for varying coefficients. All 749 splittings at exponent $2/3$ and all 173 at $4/5$ have a competitor strictly to the right. Of the 1,483 cases with only linear or smaller shifts, 1,478 have the Gamma line. Thus the nef exponent alone does not decide the comparison.

### The five failures at linear order

Here are the [additional exact tests](linear_leaders.py) and their [transcript](linear_leaders.log). In the table the pair is in the original zero-based ray labeling. The real and positive imaginary entries printed to six decimal places give strict lower bounds with error less than $10^{-6}$. They are coefficients in $2+\epsilon y+o(\epsilon)$. A zero imaginary part is exact.

| Fan and pair | Positive minimum coefficient | Rightmost coefficient(s) | Outcome for small positive $\epsilon$ |
| --- | ---: | ---: | --- |
| 272 (5,8), 279 (6,9), 3190 (3,8) | 6.464801 | 7.876867 | Simple rightmost, principal line different from Gamma |
| 1255 (6,9), 2038 (3,10) | 7.848295 | $7.938178\pm 1.410040 i$ | No simple rightmost value |

In the first row, up to a nonzero constant, the polynomial $A_1$ defined below is
$$
      (y^2-4)^6 Q(y)Q(-y),\qquad Q(y)=y^4+8y^3-8y^2-288y-1712 .
$$
The marked minimum comes from $Q$, the larger root from $Q(-y)$. In the second row a degree-16 irreducible factor supplies both winning roots. In both rows all listed leaders are simple at this order, with every other real part separated below them. The single real root stays simple and real, and the nonreal pair stays conjugate. The Gamma-line assertion follows from the [positive-minimum criterion](projection.md#statement). This calculation uses the direct integer characteristic polynomials in FLINT, independently of the modular interpolation used for the main list. The two checks share the fan and multiplication formulas. No claim about other paths is needed.

## The polynomial at the corner

The [calculation](collision.py) uses the [nef matrix](projection.md#5-matrix-test) with entries polynomial in $\epsilon$. Let $A(\epsilon)$ be that Euler matrix. Form
$$
           R(\epsilon,x)=\det((2+x)I-A(\epsilon))
                        =\sum_{r,k} a_{rk}\epsilon^r x^k .
$$
Compute exactly by [interpolation](segment.py), with either characteristic polynomial implementation from [the wall calculations](wall7.md). There is one change to the degree guard. For the divisor of horizontal labels $E$, let $\kappa$ be the maximum ratio of $E$-degree to anticanonical degree on each generator in [the list of lifts](boundary.py). Now $\kappa$ can exceed one. Both matrix reductions check the degree of every nonzero entry in position $(i,j)$ against $\kappa(1+d_j-d_i)$, with $d_i$ the codimension of the basis element. These checks themselves prove the interpolation bound. Indeed each principal minor of size $l$ has degree at most $\lfloor\kappa l\rfloor$ by summing on a permutation. Thus $\lfloor \kappa\dim H^*\rfloor+1$ evaluations suffice. In the optional modular implementation all interpolation nodes remain distinct modulo each prime since $16\cdot256<2^{26}$.

Write $L$ for the multiplicity of zero in $R(0,x)$. There are exactly $L$ small roots, counted with multiplicity. All other values of $W$ stay separated to the left by [the limiting polynomial](projection.md#statement). Put
$$
       \alpha=\min\left(\{1\}\cup
              \{r/(L-k):a_{rk}\ne0,\ k<L\}\right).
$$
If $\alpha<1$ take the coefficient at order $\alpha L$ after setting $x=\epsilon^\alpha u$,
$$
                  B(u)=\sum_{r+\alpha k=\alpha L}a_{rk}u^k .
$$
It has degree $L$. Near each nonzero root of $B$ there are as many scaled roots as its multiplicity, by uniform convergence on a small enclosing circle and Rouché's theorem. A certified root of positive real part proves failure since the positive minimum shifts by order $\epsilon$. For the fivefold failures the verifier additionally requires the identity
$$
                B(u)=a_{0L}u^{L-3s}(u^3-27/4)^s ,
$$
where $s$ is the number of length-one segments calculated from the original rays. This gives both the coefficient and multiplicity test of the geometric calculation.

If the leading displacements have no positive real part and $\alpha<1$, the program requires $\alpha=1/2$ and an identity $B(u)=a_{0L}u^{L-2m}(u^2+16)^m$. Substitute $\epsilon=t^2$, $x=4it+t^2 y$. At order $l$ all coefficients have phase $i^l$ up to sign, by the binomial formula. Remove that phase. Require the first nonzero polynomial to have degree $m$. Its roots now account for the entire group displaced by $4it$. The group at $-4it$ has conjugate first real corrections. Thus we can test all their order-$\epsilon$ real displacements by this polynomial.

For the remaining roots, including the case $\alpha=1$, take
$$
       h=\min_{a_{rk}\ne0}(r+k),\qquad
       A_1(y)=\sum_{r+k=h}a_{rk}y^k .
$$
The program requires its degree to equal $L$ minus the number of roots already accounted for. Applying the same circle argument to $x=\epsilon y$ proves there are no missing intermediate scales.

## Marking the positive minimum

By (1) of [the local analysis](tuned.md), $\min P_1$ is a real root of $A_1$. Drop the coordinate of $e$ in a facet containing it. The other coordinates of that facet give a lattice basis in the projection, and $P_1$ is the sum of the monomials with projected exponents, retaining coincidences. For a proposed real log point the program bounds each monomial by balls. Round the positive values to integers after a common scaling and adjust the entries at the basis rays to get a positive, exactly balanced vector. Divide by a certified upper bound for the maximum ratio of an integer to the corresponding value. The result is balanced and bounded above by the monomials at the test point. Translating that point and using $\exp(s)\ge1+s$ proves that the sum of this subvector is a global lower bound. The value at the test point gives an upper bound.

The verifier requires exactly one possible real root in this interval, with multiplicity one. It compares with the real parts of all other linear corrections, including the translated group when present. Success requires every one to lie strictly below the lower bound. Failure at linear order requires at least one to lie strictly above the upper bound. An inconclusive comparison stops the computation.

[The independent extraction of the linear polynomial](saturation.md) uses invariant lattices over power series rings and agrees coefficient by coefficient on all 1,685 cases with no faster displacement.

## Replay

Use the [input folder and pinned packages](README.md#completeness-and-reproduction). With assertions enabled run

~~~sh
g++ -O3 -std=c++17 -Wall curvefast.cpp -o "$folder/curve" -lflint -lgmp
python links.py "$folder" 4 5 6 > "$folder/geometry"
python collision.py "$folder" 4 > "$folder/four"
python collision.py "$folder" 5 --exe "$folder/curve" > "$folder/five"
python collision.py "$folder" 6 --exe "$folder/curve" > "$folder/six"
cat "$folder/four" "$folder/five" "$folder/six" > "$folder/collision"
python compare_links.py "$folder/geometry" "$folder/collision"
diff -u links.log "$folder/geometry"
diff -u collision.log "$folder/collision"
python linear_leaders.py "$folder" > "$folder/leaders"
diff -u linear_leaders.log "$folder/leaders"
~~~

Omit **--exe** to use Python with FLINT for interpolation. The code also supports a partition by fan number using **--part** with a residue and modulus. Reassemble the files sorted numerically by dimension, fan label and the two ray labels.

The [spectral records](collision.log) give dimension, fan label, the two ray labels, result and number of roots at the first scale faster than linear, zero if absent. The [fan records](links.log) give the same first four fields followed by a predicted exponent or **linear**, count and support types from [links.py](links.py). The [comparison transcript](compare_links.log) checks that the records cover the same pairs and agree in scale and count. The quick comparison presupposes the individual calculations.
