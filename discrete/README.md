# The discrete Gamma conjecture and Apéry limits

29 December 2026. Research notes developed with AI assistance. These arguments are available for independent mathematical review. No priority or external verification is claimed.

| Question | Proposed answer | Evidence |
| --- | --- | --- |
| [Galkin–Iritani, Conjecture 3.11](https://arxiv.org/pdf/1508.00719v3#page=9) for every Fano manifold | False on $\mathbb P_{\mathbb P^n}(\mathcal O\oplus\mathcal O(n))$ for every $n\ge3$ | [Two arguments](bundles.md). The short one uses the known principal class for even $n$. The direct one treats all $n\ge3$ and gives exponential divergence. |
| [GGI, Theorem 3.7.1 and Remarks 3.7.2–3](https://arxiv.org/pdf/1404.6407v4#page=26) | The full ratio limit follows from Property $\mathcal O$ and a nonvanishing leading denominator. The error decays exponentially for classes killed by $c_1$. | [Coefficient recurrence](limit.md) and [a second derivation of the leading term by contour integration](contour.md) |
| Discrete Gamma I′ assuming Property $\mathcal O$ and Gamma I | The predicted limit follows, including for the flag varieties covered by Cheong–Li and Chow. | [Coefficient theorem](limit.md#result) |
| Positivity in every multiple of the index | Fails in degree one for index one. The limit argument requires eventual nonvanishing. | [Scalar coefficients](bundles.md#the-coefficients) |

For the full vector a logarithmic renormalization is needed. With $k$ a multiple of the index and $G_k$ the scalar coefficient, the second and third rows imply
$$
 (k/T)^{c_1\cup} J_k/G_k\longrightarrow\widehat\Gamma_X
$$
under the hypotheses of the third row. Compare [Hugtenburg, Theorem C](https://arxiv.org/pdf/2402.10867v1#page=2), which treats an Apéry reformulation using hypotheses on coefficient growth and concentration.

## Reproduction and scope

Run `python3 check.py` from this directory with assertions enabled. The [recorded output](check.log) separates rational identities from a floating-point diagnostic. The script solves the two toric shift equations in a ring of dual numbers and compares the resulting primitive and scalar coefficients with the factorial sums through degree 100 for $1\le n\le8$. It checks the predicted eventual sign starting at $2n+1$ over this range. It also estimates the step in the logarithm of the absolute ratio at degrees 100 and 20,000. The latter uses scaled terms and log factorials. Neither the sample nor the numerical diagnostic is used to prove the limits.

The most sensitive points to check are the lack of extra assumptions in Conjecture 3.11, the class of the negative section, the strict cutoff before extending the alternating sum, and the placement of the grading operator on the right in the coefficient equation. The two approaches to the bundle share the normalization of $J$. The two proofs of the coefficient asymptotic share the quantum differential equation and a simple peripheral spectrum. These cross-checks leave independent review open.
