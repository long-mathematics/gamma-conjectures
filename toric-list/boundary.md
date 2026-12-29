
## Exact certificate format

The file [boundary5.json](boundary5.json) has one row per case
$$
        [j,S,v,a,b,u,v_0,\mathrm{rays}].
$$
Here $j$ is the source number, $S$ the negative set, $v$ the coefficients of $E$, $a/b$ a separating real part, and $u/v_0$ the bound $R$ in the entropy test. The last entry records one ordered maximal cone and the coordinates of every other ray in that lattice basis, keeping source labels. This suffices for a replay independent of the original archives. With the optional input folder the code also checks the reduction from the original fan. The half vector in the transcript gives coefficients of **minus** the half normal determinant. Thus the object in (6) is obtained by pushing forward the restriction of the line bundle with the negatives of those printed coefficients.

The [checker](boundary.py) implements the following tests.

* On each maximal cone through $S$, express the other rays in the cone basis. The quotient by the $S$ coordinates gives the smooth fan of $Z$. Parity is tested in each complementary Picard basis. For $j\in J\setminus\sigma$ the slack for the divisor in condition 2 is
$$
 1-\sum_{k\in\sigma\setminus S}L_{jk}-\sum_{i\in I}L_{ji}.
$$
Positivity for all these slacks is exactly strict convexity of the divisor support function.
* Put $\kappa=\max e_j/d_j$ over the cones. Then $\kappa c-E$ is nef. The coefficient of $u^k$ in $P(s,u)$ has degree at most $\lfloor\kappa(n-k)\rfloor$ in $s$ for rank $n$, by the principal-minor argument in [the fourfold proof](four.md#uniform-separation). Interpolate at $\lfloor\kappa n\rfloor+1$ positive integers using both matrix reductions. Verify the line by expanding
$$
 \left|b^n P(s,(a+iy)/b)\right|^2=\sum_k q_k(s)y^{2k}.
$$
For every $k$ check coefficientwise nonnegativity of $(1+w)^{\deg q_k}q_k(1/(1+w))$ in $w$. The constant term in $y$ is positive at $s=0,1$ and hence strictly positive throughout. Therefore no root crosses the line. At $s=1$ count exactly one root on its right by complex balls. This proves the required simple real dominance also at the boundary. The lower bound on $U$ is tested separately there.
* For the entropy test, bisect rational simplices along a longest edge until every cell is either entirely in (5) or has an upper bound below $\log R$. On a coordinate interval $[l,h]$ majorize $-x\log|x|$ by its secant on the negative side, or a tangent at the midpoint on the positive side. If the interval crosses zero, use the tangent at $h/2$ and raise the intercept enough to dominate the value at $l$, which suffices by convexity on the negative part. Sum the affine upper bounds and check at the vertices. Use 100-bit Arb enclosures and exact rational endpoints. Splits and terminal checks are repeated in the replay. A subdivision limit or uncertain test fails the certificate.

In dimension five the [35 checks](boundary5.log) cover all 34 O− and the one R− entry of the [spectral table](README.md). This includes the case where a larger modulus exists elsewhere, so a peripheral-root calculation would be insufficient. Together with the 822 structure-sheaf lines, this gives 857 exceptional representatives. The other nine fivefolds have no SR at zero.

Run with assertions enabled in this directory. The second command additionally compares the marked ray bases to the archive specified in the [list instructions](README.md#completeness-and-reproduction).

```sh
python boundary.py 5
python boundary.py 5 "$folder"
```
