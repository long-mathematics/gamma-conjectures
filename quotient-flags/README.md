# Asymptotic flags on the line and two-plane quotients

[Manuscript](quotient-flags.pdf) · [LaTeX](main.tex) · [Central order](central.py) · [Checks](check.py)

Theorem 1 separates two meanings of analytic identification for the proper quotients of the two-step flag.

* On projective space the centred flag agrees with the local quantum flag after the specified divisor lift.
* On the symplectic two-plane Grassmannian in ranks at least three, near the positive small point at sufficiently small generic positive inverse angle, the two flags disagree already at rank three. The discrepancy survives integral divisor lifts. The quadric in rank two gives agreement at zero twist.
* On the regular analytic continuation of the big quantum manifold each admissible intersection flag can be attained. This uses the mutation comparison and interval theorem of [marked paths](../marked-paths/). The path may leave the original convergence domain. Separate paths on the quotients suffice for this assertion.

Theorem 2 gives the actual local plane flag on the negative second special Schubert slice. The exterior lists specify prefixes on one side and suffixes on the other. Lemma 3 computes the middle prefixes. It compares the monodromy of horizontal paths with radial paths in a half-plane. This simplifies the noncrossing partition description of [the earlier draft, §3](../seven/main.tex) to an explicit permutation of the residual generators.

The analytic comparison and the continuation argument do not use the all-rank matching checker. The application to the fixed reference in §4.3 uses [the matching theorem](../graded-paths/). The result concerns the two proper quotients and leaves the full flag Gamma II problem open.

## Reproduction

Use the repository Python 3.12 environment with assertions enabled.

```sh
python central.py 6
python check.py
```

The first command prints a critical index, two cyclic vertices and the twist of the symmetric power for each step. The vertices encode radial differences. The final twist replaces the last radial edge by the complementary edge. The second command checks that this gives the same prefixes through rank 100. It independently follows horizontal lifts using numerical polynomial roots through rank 16. See the [transcript](check.log). This diagnostic has no role in the proof. The numerical angle is chosen within the central order chamber only.

Compile main.tex using pdfLaTeX three times. For independent review, prioritize the Gamma normalization in (1), the moving-frame estimate in §3.2, the sheet labels of Lemma 3 and the scope of continuation in §4.2. This AI-assisted research draft has not received independent mathematical review.
