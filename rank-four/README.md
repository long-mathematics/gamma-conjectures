# Gamma markings on IG(3,8) and LG(4,8)

[Manuscript](rank-four.pdf) · [Source](main.tex) · [Ball arithmetic and word replay](certify.py) · [Projective bundles](bundles.py) · [Expected transcript](check.log)

The draft compares the small quantum system directly to the fixed Samokhin–van der Kallen reference. This bypasses the cancellation problem of [Parabolic Gamma markings, Proposition 8](../parabolic-orbits/). No general cancellation result follows. This AI-assisted calculation and its mathematical inputs await independent review.

| Space | Dimension of the system | Signed word from the reference |
| --- | ---: | --- |
| IG(3,8) | 32 | [371 right moves, then the left move at 23](ig3.json) |
| LG(4,8) | 16 | [91 right moves](ig4.json) |

In each JSON file `columns` is a list of column vectors in exceptional order, expressed in the reference basis. A positive integer in `word` applies a right mutation at that one-based position and its successor. A negative integer applies the inverse at the absolute position. Shifts account for independent signs. The two zero-value columns on IG(3,8) are sorted lexicographically after sign normalization.

## What is conditional

- Lemma 3 converts a finite spectral-plane pairing into Euler coordinates. The interval computation uses 480-bit complex balls, 215 terms after the initial term on each Taylor step and an expansion through order 85 at the common endpoint. It includes bounds on both discarded tails. Every coordinate is within 1e-12 of the listed integer, up to signs and the coincident ordering.
- Identifying the coordinates exactly uses the **integrality assertion of [Flag fibrations, proposed theorem 6](../flag-fibrations/main.tex)**. The integer mutation replay itself is independent of this assertion. Neither a high-precision approximation nor the unitriangular Euler matrix alone would prove analytic equality.
- For the rank-four deduction, Proposition 4 uses projective transfer and the shorter [interval and quadric argument](../parabolic-orbits/main.tex). It avoids the repeated two-plane estimates of that draft. Synchronization uses the [continued-path construction](../complete-deformation/). The paths can have separate quantum parameters.
- Review the quantum matrix against [Buch–Mihalcea, Theorem 8.1](https://arxiv.org/abs/1303.6013v1), the half-turn and coalescence against [Galkin–Golyshev–Iritani, §§2–4](https://arxiv.org/abs/1404.6407v4), and the parabolic basis against [Samokhin–van der Kallen, §14](https://arxiv.org/abs/2407.13653v5).

## Reproduce

Use Python 3.12 with assertions enabled and the root requirements, including python-flint 0.8.0. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python verify.py --only rank-four
```

For separate runs, use `python rank-four/certify.py` and `python rank-four/bundles.py`. The first command compares both recomputed matrices and words to the JSON files. Only the explicit `--generate` option rewrites them. The second command reconstructs each projective block matrix and checks the two triangular orders. Both scripts import earlier helpers from the repository. To rebuild the paper, run pdfLaTeX three times on main.tex inside this directory.
