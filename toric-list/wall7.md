# Exceptional indices from nef walls in dimension seven

Use [the sevenfold numbering](sevenfold.md), including the ray labels. This is the first part of the calculation of principal sheaves at logarithm zero. The [wall data](wall7.json) give 2,209 cases, consisting of 1,208 invariant prime divisors and 1,001 intersections of two such divisors. In each case the [boundary criterion](boundary.md#a-criterion) gives the principal class and proves exceptionality on the full path from the nef wall. In particular these are exceptional sheaves at the all-ones parameter.

## Reading the certificate

Each row is $[j,S,v,a,b,u,v_0]$. Recover the fan of number $j$ directly from the source. Take $Z$ to be the intersection of the invariant divisors in $S$, and $E=\sum v_iD_i$ for the path $E\log s$. The separating real part is $a/b$. In 63 cases the numerator is a pair $[a_0,a_1]$, denoting the affine function $(1-s)a_0+sa_1$. Use $u/v_0$ as the entropy threshold $R$ of the criterion. The integers after **half** in the [transcript](wall7.log) are the coefficients of a divisor whose **negative** restricts on $Z$ to the half normal determinant in that criterion.

[The verifier](wall7.py) applies the geometry, exact polynomial separation and entropy checks of [the fivefold procedure](boundary.md#exact-certificate-format). It verifies the spectral label at one and exactly one root strictly to the right of the moving line there, counted with multiplicity. The nonvanishing on that line keeps the count one throughout the closed segment. At zero there is a root with real part greater than $R$, proving the required strict lower bound for the leader. The additional techniques below concern the cost of forming the two-variable polynomial.

## Polynomial matrices and interpolation

[The two reductions](shelling.py) now compute powers of the parameter $s$ symbolically. Each noncone reduction from a monomial $x$ to its cone representative $y$ contributes exponent $\sum_{i\in x}v_i-\sum_{i\in y}v_i$, including multiplicity. It is nonnegative by nefness. The two orders give identical lists of integer matrices in
$$
       A(s)=\sum_k A_k s^k,\qquad P(s,z)=\det(zI-A(s)).
$$
Use the same degree bound $\lfloor\kappa(n-i)\rfloor$ in $s$ for the coefficient of $z^i$ as in the boundary calculation, with $n$ the rank. Thus $m+1$ nodes suffice with $m=\lfloor\kappa n\rfloor$. [The Python implementation](segment.py) evaluates at $0,\ldots,m$ and expands in the basis $\binom{s}{j}$ by forward differences. Multiplying by $m!$ clears all denominators. There are also direct comparisons with the characteristic polynomial at $0,1,-1$ in either implementation, and a comparison with the unweighted reductions.

### Optional modular implementation

[The faster program](curvefast.cpp) evaluates and interpolates the same polynomials over successive prime fields, starting just above $2^{26}$. For a bound on **every** coefficient of $P$ put
$$
 B=\min\left\{\prod_i(1+\sum_{j,k}|(A_k)_{ij}|),
               \prod_j(1+\sum_{i,k}|(A_k)_{ij}|)\right\}.
$$
Indeed both products dominate the sum of absolute values of all determinant terms by permitting repeated choices of columns or rows. Use signed Chinese remaindering with prime product larger than $2B$. All node differences are invertible.

[The characteristic polynomial routine](hess.hh) performs simultaneous row elimination and the inverse column operations to reach upper Hessenberg form $H$, with simultaneous permutations for pivoting. If the active column has no pivot, the part to clear is already zero. Let $P_k$ be the characteristic polynomial of the leading $k$ by $k$ submatrix, using zero-based row and column labels. Expand along the last column to get
$$
 P_0=1,\qquad
 P_{k+1}=zP_k-\sum_{i=0}^k H_{ik}P_i\prod_{j=i+1}^{k} H_{j,j-1}.
$$
All primes $p$ are checked to satisfy $2^{26}<p<2^{27}$ and $n\le256$. The accumulated products in a column update or a recurrence coefficient have sum at most $p+n p^2<2^{63}$. For subtractions of products with a fixed multiplier $v<p$, put $h=\lfloor 2^{32}v/p\rfloor$. For $0\le x<p$, the integer $\lfloor xh/2^{32}\rfloor$ underestimates $\lfloor xv/p\rfloor$ by at most one, so $xv-p\lfloor xh/2^{32}\rfloor$ lies in $[0,2p)$. The unreduced subtraction after adding $2p$ lies in $[0,3p)$ and needs at most two corrections. All the products used to obtain this estimate fit the unsigned 64-bit type.

## Replay

Run from this directory with assertions enabled, the Python dependencies of [the census](README.md) and the input from [the sevenfold spectral check](sevenfold.md#reproduction). Set **input** to that file path. The optional faster routine uses a C++17 compiler, 64-bit FLINT 3 and GMP.

~~~sh
folder="$(mktemp -d)"
g++ -O3 -std=c++17 -Wall curvefast.cpp -o "$folder/curve" -lflint -lgmp
python wall7.py "$input" --exe "$folder/curve" > "$folder/wall7.log"
diff -u wall7.log "$folder/wall7.log"
~~~

Omit the compilation and the **--exe** option for the Python implementation. To split the work, give **--part** followed by a residue and a common modulus. Concatenate all parts and sort numerically by the first field.
