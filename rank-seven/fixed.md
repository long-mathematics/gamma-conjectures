# Optional fixed-point continuation

This is a second implementation of the [continuation](transport.md#continuation) and of its two-dimensional Jordan variant. It shares the input, Fourier data, analytically zero diagonal at simple poles and row norm checks with [the Arb implementation](transport.cpp). There is no change to the calibration, sector, branch, truncation test or extraction of integers. The CPU implementation remains available for every case. The fixed-point implementation trades extra absolute precision for integer matrix products on a GPU.

## Scope and build

[The host](fixed.cpp) calls [the kernels](fixed.cu). Build with assertions, ordinary host rounding, binary64 with gradual underflow, and CUDA support for upward rounded binary64 operations. Avoid fast math. For example, with a CUDA 13.1 installation under /usr/local/cuda and a device of compute capability 8.6, run these commands from this directory.

~~~sh
nvcc -std=c++17 -O3 -arch=sm_86 -c fixed.cu -o "$folder/fixed.o"
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra fixed.cpp "$folder/fixed.o" \
  -o "$folder/fixed" -lflint -lgmp -lmpfr \
  -L/usr/local/cuda/lib64 -Wl,-rpath,/usr/local/cuda/lib64 -lcudart
"$folder/fixed" "$model" "$path_prefix" "$output_prefix"
~~~

Supply the same three paths as to the CPU implementation. An optional fourth argument gives the extra bits of precision, default 185. The executable computes **every** seed in the specified input model, ignoring old output. For a cross-check use disjoint output directories. Use the same paths for both transports and compare each resulting complex interval before extracting integers. Neither code needs an output from the other.

The checks include $N\le704$, $K+b<4096$ for Taylor order $K$, sufficient precision of the input coefficient balls, and at most 144 digit positions. A value too large for its allocated positions aborts the calculation. Increase the input precision or use the CPU implementation if a check fails.

## Stored centers and arithmetic

Let $B=2^{22}$, $F=\lceil(p+\text{extra})/22\rceil$, $\delta=B^{-F}$ and $L=F+11$, where $p$ is the precision specified in the model. A real center denotes
$$
    \delta\sum_{i=0}^{L-1}a_i B^i .
$$
Both real and imaginary components have the last digit zero. A multiplier has positions $0,\ldots,F$. Conversion of a midpoint to an integer in units of $\delta$ costs at most one unit per component. Multiplier radii are checked to be at most one unit per component. In complex modulus a stored multiplier thus differs from the true multiplier by at most $4\delta$.

Centered carries give digits of size at most $B/2$. Division by a positive integer $d$ uses long division from high to low with the nearest quotient at each position. Indeed for the incoming remainder $t$ and digit $a$ one writes $a+Bt=dq+t'$ with $|t'|\le d/2$. Thus the quotient digits have size at most $B/2+B/(2d)+1/2<B$ when $d\ge2$. The top digit stays zero. For $d=1$ no division is needed. The final lost remainder costs at most $\delta/2$ per component. In particular one can bound **all** digit magnitudes by $B$, including the output of division. Vector centers have modulus less than $2^{222}$ and exact multipliers have modulus less than $2^{23}$.

For a matrix row we form only the convolution levels $F,\ldots,F+L-1$. There are no terms above them. At any level the absolute sum for either component is at most
$$
    2\cdot704\cdot144\,B^2<2^{62}.
$$
The smaller scalar, addition and chain operations fit this bound as well, allowing for a single added digit in the chain operation. The carry is less than $2^{42}$ by induction, so centered normalization fits signed 64-bit arithmetic. The kernel checks for both an outgoing carry and a nonzero last digit after each normalization. The total omitted part in either component is bounded by
$$
    2\cdot704\cdot144\, B^2\,\delta/(B-1)
$$
by summing the negative powers of $B$. Consequently the local complex error in applying one exact matrix to one stored center is less than
$$
    \left(704\cdot 4\cdot 2^{222}+2^{43}\right)\delta
    < 2^{235}\delta .
$$
This includes multiplier error, discarded levels and rounding on division. The initial center is handled separately.

## Propagation

Each of the three true matrices for the Fourier transform, the grading blocks and the inverse transform has row norm at most $704\cdot2^{23}<2^{33}$. Applying their product $C$ to a **stored** center therefore introduces less than
$$
   2^{235}(1+2^{33}+2^{66})\delta<2^{302}\delta
$$
of local error. For an ordinary row the integer linear combination before the step ratio is exact. Its stored center is checked for overflow. Multiplication by the ratio, of modulus less than $3/8$, and division by $d\ge1$ leave the local error below $2^{304}\delta$. The same allowance more than covers a direct row at a pole or the extra scalar multiplication and addition in a Jordan block. Summation of centers uses exact carries.

For each step choose a power-of-two error unit $u\ge2^{304}\delta$. This can be enlarged to keep the input radii representable. An error $e_l$ means that the displacement of the exact entry from its center has **complex modulus** at most $u e_l$. Initialize from the sum of the two input radii divided by $u$, rounded upward, plus one unit for conversion. Every conversion of a positive magnitude to a binary64 upper bound is checked by converting back with a lower bound. Zero may be left zero.

Let $q_l=h/(z-U_l)$, $a=b+1-d$, with $d=j$ at ordinary points and $d=b+j$ for the initial step at a pole. Bound propagated error using the *true product* $C$, including all input uncertainty. The entries of $|C|$ are bounded from the directly assembled rows, using invariance of complex modulus under the unit phases. The kernels evaluate with upward rounding
$$
    e'_l=1+\frac{|q_l|}d
        \left(|a|e_l+\sum_m |C_{lm}| e_m\right).
$$
For a Jordan pair, first add $X'_{\rm source}/z$ to $X'_{\rm target}$ and increase the latter error by $1+|1/z|e'_{\rm source}$. On the initial step compute the omitted seed row $i$ last, with its diagonal exactly zero. Its error is bounded by $1+\sum_{m\ne i}|C_{im}|e'_m/j$. Errors of terms contributing to the sum are added upward. The host requires finite positive output bounds for the sum and last term. Each bound in complex modulus can be used as an error in each component of the corresponding Arb output.

Finally the row sum of the absolute resolvent times $|h|$, including any Jordan entry, is less than $3/8$ on the ordinary rows. Beyond the chosen order the other factor is bounded by two in row norm. The omitted pole row, when present, cannot increase that maximum since $\|C\|_\infty/j\le1$. As in the CPU code, add three times the maximum enclosed modulus of the last term to each component and apply the exact first-step factor $h^b/b!$ in ball arithmetic.

## Shorter products and larger matrices

In both modes, after centered carries we record the largest index with nonzero digit in either component. It is an upper bound for the corresponding index after long division, since the initial remainder is zero. Thus every subsequent convolution can stop at that index. A zero vector entry can skip the entire product. An ordinary row, the additional Jordan operation and the omitted seed row all update this bound when producing a new entry. The very first input to each step uses the full range.

For a step with large input uncertainty, an additional optional reduction shortens the low end of the computation. To enable it, append **adaptive** after the extra bit count, for instance

~~~sh
"$folder/fixed" "$model" "$path_prefix" "$output_prefix" 185 adaptive
~~~

The default limits and estimates above apply without this argument. In the additional mode take $N\le1792$, with unchanged $L\le144$. Choose the error unit $u$ as before with initial minimum $2^{306}\delta$. Take the largest integer $0\le c\le F$ such that
$$
                         2^{306} B^c \delta\le u.
$$
Throughout that Taylor step keep only vector positions $c,\ldots,L-1$, without changing multiplier positions or the nominal value of a digit. The returned last term has zeros inserted at the omitted positions. The accumulated sum may retain all low positions of the original input, since no further term contributes there. This is an exact addition to the original rounded input.

Write $\eta=B^c\delta$. Truncating the input for use in term one costs at most $4\eta$ in complex modulus including conversion. Thus the initial unit suffices for both versions of the input. For all new terms the same proof as above applies with the following explicit changes.

* A multiplier digit has magnitude at most $B/2$ including the midpoint conversion at ties. The bound for either component at any level is $1792\cdot144 B^2<2^{62}$. All levels below $F+c$ together cost at most $1792\cdot144 B^2\eta/(B-1)$ in each component. Long division through digit $c$ costs at most $\eta/2$ per component.
* The multiplier error is still at most $4\delta$. Thus a row of any of the three matrix operations acting on a stored center has local error below $(1792\cdot 4\cdot 2^{222}+2^{43})\eta<2^{235}\eta$.
* Each row norm is less than $2^{34}$, so all three successive products cost less than $2^{235}(1+2^{34}+2^{68})\eta<2^{304}\eta$. The ratio, division, possible seed row and Jordan step are covered by the corresponding unit additions with $u\ge2^{306}\eta$. The linear combination before multiplication by the ratio is exact on the retained digits. The $C$ used to propagate existing error is unchanged.

On the test with seed 8 of $B_7/P_7$, omitting the zero high positions gave byte-identical results to the original program at 185 extra bits. With the additional mode all entries overlapped in comparisons for that seed and for the following three controls. The $E_6/P_4$ test uses a two-dimensional Jordan block in the plus summand.

| Space or summand | Seed, from zero | Steps | Coordinates | Comparison |
| --- | ---: | ---: | ---: | --- |
| $E_6/P_4$ plus | 36 | 77 | 408 | CPU balls |
| $E_7/P_2$ | 11 | 103 | 576 | Original fixed point |
| $C_8/P_3$ | 15 | 128 | 448 | Original fixed point |

These comparisons concern only the transport on the supplied paths. They give no mathematical certificate for the choice of reference collection or its identification with the transported solutions.
