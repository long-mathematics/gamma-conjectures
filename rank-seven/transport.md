# Analytic inputs to the rank-seven replay

We use the outgoing solution, integrated pairing and lifted logarithm of [Section 4 in rank six](../rank-six/main.tex). This note details the changes in the computation. The [conditional implication](README.md#conditional-implication) explains the role of the integer lattice.

## Operators and reference classes

Write $f=\dim_\mathbb C X$, $r=15-k$, $H=c_1(\det U^\vee)\cup$, $R=rH$, $A=c_1(X)\star$ at the small point with Novikov variable one and logarithm zero. Let $\mu$ act by $h-f/2$ on codimension $h$ and let $J$ denote the Poincaré matrix. The signed minimal right representatives and the classical and quantum length tests are in [geometry.py](geometry.py), using [Buch–Mihalcea, Theorem 8.1](https://arxiv.org/abs/1303.6013v1). The codimension residues modulo $r$ give spaces $V_j$ and maps $A_j:V_j\to V_{j+1}$. We compute the characteristic polynomial using a cyclic product on a smallest block, removing powers of zero. The resulting identity $\det(x-A)=x^m P(x^r)$ is also tested directly over the integers.

The programs [weights.py](weights.py) and [characters.cpp](characters.cpp) apply the finite Demazure strings of Section 4 to the dominant weight and dualize. For a coroot pairing $a\ge0$ the shifts are $0,\ldots,a$ by the negative simple root. For $a<0$ subtract the strings with shifts $a+1,\ldots,-1$. The program checks multiplicities, exponent bounds, Levi invariance and degree at each cocharacter.

In [reference.py](reference.py) the cocharacters are the signed permutations $w$ of $(1,\ldots,7)$ at the fixed points, with a common formal scaling variable. For a Levi invariant polynomial the evaluations in the Schubert basis form a triangular matrix $E$. The code expands each simple reflection as $1-\alpha_i\partial_i$ and uses the reduced-subword formula. A selected reflection contributes minus the prefix transform of its root, evaluated at the regular cocharacter. The reversed scan builds the selected reduced word from its right end. Each suffix of a minimal right representative is itself minimal on the right, by the length criterion for parabolic descents. Thus intermediate indices outside the quotient can be discarded. Equivalently the change of basis is obtained by straightening the product of simple reflections with the divided-difference Leibniz rule. The full subword on the diagonal is nonzero.

For a homogeneous input of degree $d$, the rows of $E^{-1}$ of degree $d$ extract its ordinary Schubert coefficients. Indeed a lower row degree leaves positive scaling degree, which vanishes in the ordinary specialization. A higher row degree is zero before specialization. Taking moments of the exponent histograms gives $d!\operatorname{ch}_d$. The same procedure for multiplication, using the degree difference, gives the Todd and Gamma operators. The signed tangent weights are $w_i+w_j$ for $1\le i\le j\le k$, and $w_i\pm w_j$ for $i\le k<j$. The Todd calculation is rational and uses the Bernoulli expansion. Hirzebruch–Riemann–Roch gives the raw Euler matrix $G_0$ and the matrix $G_1$ with a Plücker twist in the second argument. The elimination $G_0=LU$ has unit triangular factors without permutation. Apply $U^{-1}$ on the right and reverse columns. This is precisely elimination of the earlier terms followed by reversal in the reference construction. The extremal comparison is with this ordered basis.

[weyl.py](weyl.py) independently computes both raw Euler matrices by Weyl alternation at $t=1+x$, cancelling the Levi denominator and extracting degree $f$ after dividing out $x^{49-f}$, as in rank six. It repeats triangular elimination by column operations. [confirm.py](confirm.py) also checks the half-turn identity and the twist on the calibrated Gamma columns. All three calculations use the same underlying characters.

## Diagonalization

The simple nonzero spectral orbits allow small matrices throughout [spectrum.py](spectrum.py). Choose one representative $u$ of each orbit in the stated open sector. Strict ball inequalities verify sector membership, nonzero modulus below 50, the ordering and separation of all distinct heights, including zero. With $B=A^r|_{V_0}$, the preliminary component in $V_0$ is
$$
 \left(\frac{P(x)}{x-u^r}\right)(B)B1.
$$
This means polynomial division followed by evaluation. The exact check $P(B)B1=0$ makes this a $u^r$-eigenvector. Applying $A_j/u$ supplies the other components. Nonvanishing and normalization are checked with $J$. Complete the $s$ representative columns in each residue $j$ by an integer basis over $\mathbb Q$ for $\ker A_j$, and call the resulting square frame $S_j$. All the systems for $C_j=S_j^{-1}\mu S_j$ are solved with certified inverses. The kernel dimensions sum to $m$.

Put $\omega=\exp(2\pi i/r)$. For spectral coordinates $x_{a,t}$ at the poles $\omega^a u_t$ and central coordinates $x_j^0$, the Schubert component in $V_j$ is
$$
 S_j\left((\textstyle\sum_{a=0}^{r-1}\omega^{-aj}x_{a,t})_{t=1}^s,\ x_j^0\right)^\mathsf{T}.
$$
In particular all rotated simple eigenvectors need no separate normalizations for this change of coordinates. Applying $C_j$ between the two finite Fourier transforms gives the full grading operator $C$ in the spectral basis. The simple diagonal entries vanish by skew-adjointness. For a nonzero output at rotation $a$ and nonzero input at rotation $b$ the entry depends only on $b-a$ and the two seeds. For a central input in residue $j$ the seed output gains the unit factor $\omega^{aj}$. The central rows are formed directly. These identities give the absolute row sums used below.

## Continuation

Write $b=\lceil f/2\rceil$, $\eta=b-f/2$ and $d=e^{i\delta}$. From a normalized seed $\psi_u$ continue the integrated solution
$$
 (\lambda-A)B'_u=(b-\mu)B_u,\qquad
 B_u(u+x)=x^b(\psi_u+O(x))/b!
$$
along the forward ray to $u+110d$, then to $\Lambda=384d$. The second segment has projection along $d$ greater than 60, beyond every pole. This justifies the tail deformation. The direction and endpoints are fixed. Floating point only proposes real subdivisions strictly between successive endpoints. [transport.cpp](transport.cpp) checks every ratio by interval arithmetic.

At a regular step from $\lambda_0$ of increment $h$, use
$$
 (X_j)_l=\frac{h}{\lambda_0-u_l}\,
 \frac{[(b+1-j-C)X_{j-1}]_l}{j}.
$$
On the first step remove $x^b/b!$, start at the seed coordinate vector, and replace $j$ on the right by $j+b$. Solve the omitted pole row last as $-(CX_j)_i/j$ using its vanishing diagonal, then restore $h^b/b!$. All step ratios for the other rows are below $3/8$. With order $K\ge\max(\|C\|_\infty,b+2)$ the successive terms beyond $K$ contract by at most $(3/8)\cdot2=3/4$. The pole row costs at most $\|C\|_\infty/j\le1$ times the maximum of the other new entries. Thus three times the maximum modulus of the last retained term suffices for the whole omitted tail.

The matrix product uses the Fourier transforms on the **midpoints** of the input, with the full ball matrices. The input radii are propagated separately to avoid loss from repeated transformations. For component radii bounded by $e_l$ in both real and imaginary parts, either component of the propagated error at $i$ is at most
$$
 \sum_l (|\operatorname{Re}C_{il}|+|\operatorname{Im}C_{il}|)\,e_l .
$$
For a rotated row with a central input one may replace this coefficient by $2|C_{il}|$. The native code checks finite small exponents for the upward-rounded magnitude operations. Thus both the uncertain operators and the uncertain inputs are included. Precision may vary with the Taylor term. Nothing is discarded on that account.

An [optional fixed-point implementation](fixed.md) gives a second enclosure method for these recurrences with componentwise error estimates in complex modulus. The five-plane experiment uses it for eight of the 67 seed columns.

## Pairing

Let $g=(2\pi)^{-f/2}\widehat\Gamma\,\operatorname{Ch}$ in the ordered reference. For the integrated calibration $p$ of the rank-six manuscript the answer is
$$
 G^{-1}(p(\Lambda)g)^\mathsf{T} J(\Lambda-A)B_u(\Lambda).
$$
Use $\log\Lambda=\log384+i\delta$. The boundary at infinity vanishes as $\|A\|_\infty\le88<384$. In [infinity.py](infinity.py) the row of codimension $j$ at order $m=j$ of $p$ is the corresponding row of
$$
 \frac{e^{\pi i(j-f/2)}}{\Lambda^{j+1+\eta}}
 \Gamma(j+1+\eta-R)\exp((\log\Lambda-\pi i)R).
$$
For orders $m>j$, $m\equiv j\bmod r$, the scaled terms $Q_m$ obey
$$
 [(m-j)Q_m-Q_m R]_j
 = [A Q_{m-1}((m+\eta)I-R)/\Lambda]_j.
$$
All other rows are zero. Right multiplication by $R$ is strictly triangular by codimension, so solve from high column degree to low. For $m\ge321$ the maximum entry norm ratio is bounded by
$$
 \frac{88(m+88.5)}{383(m-35-88)}<\frac12 .
$$
This follows from $\|R\|_1\le88$, $f\le35$, the bound on $A$ and geometric inversion of the row operator. Add the maximum entry bound at order 320 to every coordinate as a tail bound.

For the three-plane calculation the spectral setup uses 1560 bits, transport uses 1060 bits and 560 terms per step, and assembly uses 920 bits. The endpoint tail was below $2^{-982}$ and the maximum final ball radius below $2^{-156}$. Each coordinate isolated a unique integer within $10^{-16}$. The sign convention makes the first nonzero coordinate positive. The earlier $\operatorname{IG}(3,12)$ data, recomputed with 920 bits and order 440 for transport, recovered all 16 earlier seed columns and the same Euler form and twist. These interval tests complement the conditional mathematical arguments. In particular, proximity by itself does not establish integrality.
