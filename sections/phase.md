# Bounding the spectrum before subtracting the scalar shift

Use [the flag hypotheses](perron.md). Take imaginary divisor displacement $i\delta$ in the ambient logarithms, allowing arbitrary real $\delta=\sum_i\delta_i D_i$. If $u$ is an eigenvalue of $A_Y$ at the displaced parameter, then
$$
                \Re\big(u+c(\tau+i\delta)\big)\le T+c(\tau).
                                                               \tag{24}
$$
Equality requires $\delta_i\in2\pi\mathbb Z$ for all $i$. Here $T$ always refers to the real parameter $\tau$.

## Ambient comparison

For every positive $h$, the absolute values of the entries of $A_X(\sigma(h)+i\delta)$ are bounded by those of $A_X(\sigma(h))$, using quantum Chevalley. Its spectral abscissa is thus at most $E(\sigma(h))$. For equality, there must be a positive real eigenvalue equal to $E(\sigma(h))$. The triangle inequalities on an eigenvector must then be equalities entry by entry, by applying the positive left Perron vector of the real matrix. The absolute values of the eigenvector form a positive Perron vector. Thus along any arrow in the Schubert basis, the phase of each contributing monomial times the phase at its source equals the phase at its target.

All classical arrows have phase one. Every Schubert basis element is reached from the unit by classical arrows, since the appropriate complementary intersection with a power of the ample $\rho$ is positive on a Schubert variety. Thus the phases of the eigenvector are all equal. Each $q_i$ occurs by [Cheong–Li, Lemma 4.8](https://arxiv.org/pdf/1412.2475v5#page=12), also on each product factor. It follows that $e^{i\delta_i}=1$ for all $i$.

## The section

Use [the matrix identity (18)](matrix.md#identity-and-convergence) with this complex displacement. The bound at infinity is unchanged. On compact boxes use (20) with the spectral abscissa at the displaced ambient parameter. Hence the normalized matrix on $V$ after multiplication by $e^{t c(\tau+i\delta)}$ has upper logarithmic norm growth at most $F(h_*)=T+c(\tau)$, using the bounded inverse triangular change of basis for large $t$. For nontrivial displacement modulo periods, the bound is strictly smaller. Indeed there is a strict spectral gap at $h_*$ by the preceding argument and in a neighborhood by continuity. Outside that neighborhood use the strict loss for the real maximum and take the loss $\delta'$ in (20) sufficiently small.

Such a bound on a fundamental matrix bounds the spectral abscissa of its constant generator. To see this take the additive exterior power for all eigenvalues with largest real part, counted with multiplicity. Its strictly rightmost sum gives a nonzero leading matrix by (19), so its real part is no larger than that multiplicity times the original upper logarithmic bound. Apply this to the system on $V$ shifted by $c(\tau+i\delta)I$. The minimal-polynomial argument with $1$ in [the full-space proof](descent.md#meridians-of-the-discriminant) applies at complex parameters too. This proves (24).

## Modulus and grading

An additional displacement $i\theta H$ rotates the spectrum on $Y$ by $e^{i\theta}$ and the scalar shift by the same factor, by homogeneity. Indeed on cohomological degree $k$ put $D_0=k/2$. A curve term of residual degree $a$ in the Euler operator shifts $D_0$ by $1-a$, so the new operator is $e^{i\theta}e^{-i\theta D_0} A_Y e^{i\theta D_0}$. Choosing $\theta$ to bring the shifted value to the nonnegative real axis in (24) gives
$$
         |u+c(\tau+i\delta)|\le T+c(\tau),
$$
with equality only if $\delta_i+\theta b_i\in 2\pi\mathbb Z$ for all $i$.

At real parameters, when every $b_i\ge2$, there is no degree-one term, so $c=0$. The only peripheral eigenvalues are the rotations of $T$ by roots of unity of order $r=\gcd_i b_i$. Every such rotation occurs with the same multiplicity one by the same grading, since the Novikov weights then return to their original values. The actual Fano index of $Y$ is a multiple of $r$ by adjunction, and grading by the actual index also rotates the spectrum. Hence it equals $r$. This gives Property $\mathcal O$ at all ones and the indicated spectral assertion at all positive ambient weights.

With a nonzero shift the disk proved here has center $-c$ at real parameters. It proves no general origin-centered modulus bound of radius $T$. For one maximal quotient use [the line comparison](rank-one.md). For a separate treatment in products of projective spaces see [the angular proof](../products/peripheral.md).
