# Recovering the spectrum with multiplicities

For nonnegative multidegrees see the [general formula](faces.md). Here every entry of the degree matrix is positive.

Under [the hypotheses on the product](README.md) define
$$
  R_q=\mathbb C[x_1,\ldots,x_s]\big/
    \left(x_i^{K_i}-q_i\prod_jL_j(x)^{d_{ji}}\right)_{i=1}^s.
$$
Use complex $q_i\ne0$, with multiplication parameters grouped by their ambient degrees. Let $A_R$ be multiplication on this explicit algebra by $u(x)=\sum r_i x_i-c(q)$ and $A_Y=c_1(Y)\star_q$ on the full cohomology. Write $N_X=\prod_i K_i$ and $N_Y=\dim H^*(Y,\mathbb C)$, including odd cohomology.

**Claim.** There is an identity of ordinary characteristic polynomials
$$
        (v+c(q))^{N_X}\det(v-A_Y)
           =(v+c(q))^{N_Y}\det(v-A_R).                               \tag{9}
$$
More precisely, away from the **joint** origin the ambient algebra agrees with $R_q$, even at multiple solutions. The joint origin may have a different length. A point with $u(x)=-c(q)$ need not be the joint origin.

First $R_q$ has dimension $N_X$. For any degree-compatible monomial order the leading monomials $x_i^{K_i}$ are pairwise coprime, since the terms on the right have degree $K_i-r_i$. Division is confluent. Equivalently the only overlap of two different rules requires a multiple of both leading powers, and applying the other rule to the remaining displayed power brings both results to the same product. Total degree strictly decreases. Thus the monomials in the rectangular box $0\le a_i<K_i$ are a basis, also over the ring of Laurent polynomials in the $q_i$.

Let $R$ denote this parameter algebra before specializing. There is a surjection to the ambient quantum ring over the same parameter ring, sending $x_i$ to the element of multiplication $M_i$. This follows from (4) and triangular generation in [the proof of simplicity](README.md#the-positive-solution-is-simple-if-present). We show its kernel vanishes on the open set where all $x_i$ and $L_j(x)$ are invertible. On that open set the equations uniquely eliminate all $q_i$:
$$
                   q_i=\frac{x_i^{K_i}}{\prod_j L_j(x)^{d_{ji}}}.
$$
Thus the localization is the polynomial algebra in $x$ with just those factors inverted. In particular it is reduced.

Take any member of the kernel and evaluate its representative at a strictly positive real $x$, with the $q_i$ given above. For those parameters $x$ is precisely the unique positive solution. By [occurrence](README.md#occurrence-and-the-principal-class) and the calculation on the extra cohomology, this point occurs in the ambient factor. Our element vanishes there. After clearing denominators it vanishes identically since a polynomial vanishing on the positive real open set is zero. The kernel has therefore vanished upon localization.

The isomorphism of localized algebras survives specialization to any nonzero parameters by base change. With positive multidegrees, if any $x_i$ or $L_j(x)$ vanishes at a joint solution, all $x_i$ vanish by the equations. We have thus accounted for every finite local algebra except that of the origin. On the latter, $u(x)$ differs from $-c(q)$ by a nilpotent. All additional cohomology also has this sole possible value by the polynomial argument in the main proof. Dimension comparison proves (9). This reasoning avoids extending an equality just for distinct roots through a collision without tracking algebraic multiplicity.

For computation, one can get $N_Y$ from weak Lefschetz, Poincaré duality and the topological Euler characteristic. Let $b$ be the number of ambient monomials in the rectangular basis with $2\sum a_i<n$. Then
$$
 N_Y=2b+(-1)^n(\chi_{\mathrm{top}}(Y)-2b),\quad
 \chi_{\mathrm{top}}(Y)=[H_1^{K_1-1}\cdots H_s^{K_s-1}]
      \prod_i(1+H_i)^{K_i}\prod_j\frac{L_j(H)}{1+L_j(H)}.
$$
The second identity is adjunction and Gauss–Bonnet, with the class of the complete intersection included. See [the finite tests](checks.md).
