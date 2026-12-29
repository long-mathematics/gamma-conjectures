# A second exact calculation at a linear collision

Use the setting of [the tuned pair comparison](collision.md). This is a method to recover the full polynomial of linear displacements at $2$ **without** interpolating the whole two-variable characteristic polynomial. It can also certify that no earlier displacement occurs in that group. The method uses lattice changes over a power series ring. The calculation assumes no semisimplicity of the given limiting matrix.

Let $A(t)$ be the $n$ by $n$ polynomial matrix of Euler multiplication in [the nef model](projection.md#5-matrix-test), with the two opposite weights equal to one and all other weights $t$. We check both orders of reduction and require over the integers
$$
           \det(\lambda I-A(0))=(\lambda-2)^L(\lambda+2)^{n-L}.
$$
We seek
$$
                  P(y)=[t^L]\det((2+t y)I-A(t)) .                   \tag{1}
$$
The lower $t$ coefficients must vanish. Then the degree $L$ polynomial accounts for all $L$ roots approaching $2$, with multiplicities: apply the argument principle on fixed disjoint small circles in $y$ around the roots after dividing by $t^L$. The coefficient of $y^L$ is $4^{n-L}$.

## Changing the lattice

Work over a prime field with $p>n$ odd. Keep a list of coefficient matrices for the current conjugate of $A(t)$. Write $A_0,A_1$ for its first two coefficients. Test
$$
                  N=(A_0-2I)(A_0+2I)^8 .
$$
If $N\ne0$, use the invariant space $\operatorname{im} N$ first in a basis, by reduced row echelon form of $N^\mathsf T$. After a permutation the change of basis is
$$
              S=\begin{pmatrix} I&0\\ U&I\end{pmatrix}.
$$
Conjugate by $S$, then multiply the first basis vectors by $t^{-1}$. This multiplies the upper right block by $t$ and divides the lower left block by $t$. Invariance ensures the latter block has zero constant term, also checked in the calculation. The characteristic polynomial is unchanged over the rational function field, and the matrix is still polynomial. Repeat. If a proper nonzero image cannot be used, or if more than $n$ changes would be needed, this test makes no decision.

An optimization after a change uses just the first $k$ columns of the next $N$, for $k$ the preceding image dimension. The new constant matrix is lower block triangular. Its lower diagonal block is the old quotient action, on which the polynomial defining $N$ vanishes. Hence the last $n-k$ columns of the next $N$ are zero. The code recomputes the full polynomial identity before accepting termination.

At $N=0$ set $P_+=(A_0+2I)^8/4^8$. The $+2$ part is semisimple and $P_+$ is its projector. The code checks $P_+^2=P_+$ and $\operatorname{tr} P_+=L$. In the split basis the first $L$ rows of $(2+t y)I-A(t)$ are divisible by $t$. After dividing them and setting $t=0$ the resulting matrix is upper block triangular, the lower block has determinant $4^{n-L}$, and the upper block is $yI-P_+ A_1$ restricted to the positive part. Thus the lower coefficients vanish modulo this prime, and
$$
              P(y)=4^{n-L} y^{-(n-L)}\det(yI-P_+A_1)               \tag{2}
$$
in the prime field. The low coefficients removed by the division are checked to vanish. The exponent eight is a convenient test on this data. Its sufficiency is checked by the stopping identity in every run.

## Reconstruction over the integers

For each row of the original matrices take three plus the sum of the absolute values of **all** its entries in all layers. The product over rows bounds the sum of absolute values of the coefficients of the full determinant by the Leibniz formula. Three covers the terms $2+t y$. The transpose gives another bound, so take the smaller one. The program uses proven primes above $2^{26}$ and below $2^{27}$ until the CRT modulus exceeds twice this bound. This proves the vanishing statements over the integers and uniquely recovers (1) by centered residues. The required number of changes may depend on the prime. The reported depth is the maximum.

[The C++ program](saturate.cpp) uses FLINT modular matrices, the [Hessenberg reduction](hess.hh) for ranks at most 256 and FLINT characteristic polynomials above that. In the short reduction, simultaneous row operations and inverse column operations give upper Hessenberg form. Each principal determinant is expanded in the last column. An accumulated sum uses at most 256 products of residues below $2^{27}$ plus one residue, fitting in unsigned 64 bits. In the row update the approximate quotient uses $\lfloor v2^{32}/p\rfloor$ multiplied by a residue $x$ and divided down by $2^{32}$. It undershoots $\lfloor xv/p\rfloor$ by at most one because $x<2^{27}$. Thus the residual is below $2p$ and the two subtractions suffice.

## Cross-check in dimensions four through six

[The driver](saturate.py) compares (1) with the exact same coefficient extracted by full interpolation, including its scalar. The two calculations share the fan, multiplication matrices, projected minimum and root-isolation routines. They differ in the extraction of the polynomial. In all **1,685** rows of [the earlier list](collision.log) with no faster displacement, the coefficients and the comparison with the positive minimum agree. The five failures all recur in dimension six. The maximum depth over this check is 39. See [the transcript](saturation.log).

[A separate test](sat_examples.py) uses $2I+\operatorname{diag}(1,t,\ldots)tB\operatorname{diag}(1,t,\ldots)^{-1}$ with a lower Hessenberg $B$, so its linear displacements are exactly the roots of $\chi_B$. It adds negative blocks with Jordan lengths up to eight, then mixes the two sides by integer shears. The [eight examples](sat_examples.log) give the prescribed coefficients even at the change of characteristic-polynomial method from rank 256 to 257. A ninth case with characteristic equation $(\lambda-2)^2=t$ is required to stop without a certificate.

Use the [same inputs as before](collision.md#replay), FLINT and a 64-bit build. From this directory, with the input directory in the shell variable **folder**, run

~~~sh
g++ -O3 -std=c++17 -Wall curvefast.cpp -o "$folder/curve" -lflint -lgmp
g++ -O3 -std=c++17 -Wall saturate.cpp -o "$folder/saturate" -lflint -lgmp
python sat_examples.py "$folder/saturate" > "$folder/examples"
diff -u sat_examples.log "$folder/examples"
python saturate.py "$folder" "$folder/saturate" --controls --curve "$folder/curve" > "$folder/control"
diff -u saturation.log "$folder/control"
~~~

To print individual control rows add **--details** followed by a filename. The seven-dimensional mode uses the hashed input to [the second displacement calculation](triangle7.md) with **--targets** and the optional **--part** and **--parts** for partitioning. It prints fan, two ray indices, result, rank, depth, degree and the SHA-256 digest of the space-separated increasing integer coefficients followed by one newline.
