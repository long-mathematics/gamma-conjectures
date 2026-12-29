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

These are finite algebraic checks. They do not verify the geometric inputs to the mirror theorem or the analytic identification of the principal class. Critical steps for independent review include the shift in (3), factoring out the inverse fundamental solution before taking the symbol, preservation of ambient cohomology, nilpotence on the middle complement, the use of the positive open set before specializing (9), and the phase inequality (8). The modulus conclusion has been restricted to the proved sufficient cases. The family in [the application](barez.md) uses the equations in the cited work without depending on any of its arithmetic claims.
