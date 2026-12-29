# Verification and remaining checks

With [the pinned packages](../requirements.txt) and assertions enabled run the following from this directory.

~~~sh
python3 check.py
~~~

[The program](check.py) and [transcript](check.log) cover three comparisons and a negative control. In the output, “away” counts eigenvalues different from $-c$ with multiplicity. The matrix size for (9) is the number of ambient monomials before restriction. Large powers of $v+c$ are kept as integer exponents. This matters even for two factors. For example, for bidegrees $(4,2)$ and $(6,2)$ in $\mathbb P^{10}\times\mathbb P^6$ the rectangular box has size 77, the cohomology has dimension $8{,}174{,}706{,}982{,}440$ and the factor away from $-c$ has degree 33.

1. For every listed example, reduce in forward and reverse variable priority, check agreement, commutation of the multiplication matrices, and all relations as matrix identities. Compute the Euler characteristic by truncated products and recover the full dimension from weak Lefschetz. Verify that the degree away from $-c$ does not exceed that dimension.
2. For bidegree $(1,1)$ in $\mathbb P^m\times\mathbb P^m$ a smooth equation is a nondegenerate pairing, hence gives the incidence flag $\operatorname{Fl}(1,m;m+1)$. The alternate calculation uses [Buch–Mihalcea, Theorem 8.1](https://arxiv.org/pdf/1303.6013v1#page=22) directly for $m=2,\ldots,7$. A minimal permutation is determined by its first and last entries. For a transposition of positions $a<b$ the two degrees count $a$ being first and $b$ being last. Sort the middle entries after the transposition, and retain a term of coefficient $m$ times the sum of those degrees for length change one or one minus that coefficient. The characteristic polynomials agree on the full spaces.
3. For eight sets of equal columns compare to [elimination by roots of unity](modulus.md#proportional-multidegrees). The matrix of $1+\sum\zeta_i$ in the group ring of $(\mathbb Z/k)^{s-1}$ specializes under its characters to every required sum. Its powered characteristic polynomial with the indicated substitution therefore computes the product over all ratios exactly. For instance bidegree $(2,2)$ in $\mathbb P^2\times\mathbb P^2$ gives $(v-28)(v+8)^2(v+4)^{21}$ on the full 24-dimensional cohomology.
4. For [the real-parameter counterexample](modulus.md#a-failure-on-the-real-parameter-space) use a rational companion quotient, check the divisor equations, test the positive eigenvalue and verify the signs giving the second real root.

These are finite algebraic checks. They do not verify the geometric inputs to the mirror theorem or the analytic identification of the principal class. Critical steps for independent review include the shift in (3), factoring out the inverse fundamental solution before taking the symbol, preservation of ambient cohomology, nilpotence on the middle complement, the use of the positive open set before specializing (9), and the phase inequality (8). The family in [the application](barez.md) uses the equations in the cited work without depending on any of its arithmetic claims.

## An independent modulus test

Run

~~~sh
python3 origin.py
~~~

[The second program](origin.py) uses the same polynomial construction and a different test for the spectral radius. It makes no use of the phase and loss estimates in [the proof](origin.md). For each monic polynomial $P$ after removing the factor at $-c$, choose a dyadic rational $Q>c$ by an approximate fixed point search. Check $P(Q)<0$ exactly. This guarantees a positive real root larger than $Q$. It remains to count the roots exterior to $|x|=Q$.

Start with the integral polynomial proportional to $P(Qx)$ and replace $A(x^2)+xB(x^2)$ by $A(x)^2-xB(x)^2$ in each round. This squares all roots with multiplicity, up to an irrelevant scalar on the polynomial. Hence the numbers inside, on and outside the unit circle are unchanged. At degree $N$, if the coefficient in degree $N-1$ exceeds in modulus the sum of all other absolute coefficients, Rouché's theorem gives $N-1$ inside and none on the unit circle. Exactly one root is outside. Together with the sign test this proves it is positive and simple. The omitted $-c$ cannot affect this conclusion.

The implemented sequence stores integers $F$ with an upper bound $E$ for the coefficient $\ell^1$ error relative to a nonzero scalar multiple of the exact iterate. Squaring the two parts as above raises the bound to at most $E(2\|F\|_1+E)$ by submultiplicativity and addition of the two errors. For a right shift by $s>0$ divide the target by $2^s$ and bound the new error by the shifted bound rounded up plus $N+1$, allowing one per coefficient. The strict test $2|F_{N-1}|>\|F\|_1+E$ suffices by the triangle inequality on the unit circle. It also works when the represented leading coefficient has rounded to zero, because the exact degree is known.

The [transcript](origin.log) covers 379 input arrays, including 306 with a single contributing column and every $(1,1)$ case in $\mathbb P^1\times\mathbb P^m$ for $3\le m\le64$. These are finite checks on the equations. For the general proof, important points to review include the signs in (10), the small factorial exceptions, the ordering of factors in (13), and the zero and equality cases.

## Nonnegative multidegrees

Run

~~~sh
python3 faces.py
python3 hodge.py
~~~

The [geometric comparisons](examples.md) include the two correspondences on a degree-five del Pezzo surface, an example with odd cohomology and 28 comparisons to toric Jacobian algebras. The [Hodge calculation](hodge.md) gives an independent check of the cohomology numbers in the formula. Review should especially target the virtual intersection over the diagonal of the base, the passage through every partial intersection, the point class in the face argument, and projection of the exceptional loci in the multiplicity proof.

## The general modulus argument

~~~sh
python3 bounds.py
python3 missing.py
~~~

[The inequality checker](bounds.py) verifies the coefficient signs after the two substitutions in (19), the 6,595 degree comparisons in (28), and the small exponential estimates, with [exact output](bounds.log). These finite calculations enter the proof. By contrast, [the spectral tests](missing.py) give a check by a separate method. They test every root of the full rectangular algebra, even those later canceled in (17), using the integer root-squaring test above. All [139 inputs](missing.log) have a strict separation. They include rows containing a large column with one or two slots charged at half weight in another column.

Points for adversarial review include limiting zero coordinates, the number of leaves charged to the same neighbor, the distinction between the two directions of the monotonicity in (19), and the two components where the geometric index increases. The broad statement uses the geometric inputs of [the nef proof](nef.md) but does not use the formula (17) or any hypothesis about Hodge classes.
