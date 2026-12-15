# An analytic mutation path on the complete symplectic flag

[Manuscript](complete-deformation.pdf) · [Source](main.tex) · [Type A₂ replay](a2.py) · [Type C check](check.py)

## What is proved in the draft

- Theorem 1 connects the fixed Samokhin–van der Kallen classes with the consecutive projective tower over the symplectic representation ring. Proposition 8 extends this to the consecutive partial flags. The word specializes to ordinary mutations of classes. Equality of the final objects with the given bundles is a different question.
- Theorem 2 uses the specific projective comparison in [Flag fibrations, §§5–6](../flag-fibrations/main.tex) to reach the fixed reference on the regular continuation of the big quantum manifold. It then applies [the matching theorem](../graded-paths/), [the winding paths](../marked-paths/) and [the quotient comparison](../quotient-flags/). The path from the reference preserves elementary restrictions on every parabolic. The consecutive quotients and the two-plane Grassmannian have synchronized analytic paths. A selected first block can share its moving canonical coordinates with the corresponding quotient.
- In type A₂ the six labels undergo thirteen right mutations. Both projective planes follow literal three-label subsets throughout. See [the transcript](a2.log) and [the original calculation](../parabolic-paths/checks/check_two_steps.py). Each restricted word is 2, 1, 2 in one-based positions.

The preparation of the reference is separate from the elementary walk. There is no bound on the size of flat parameters, and no common small quantum parameter is asserted. Other parabolics still require an analytic orbit comparison. In particular the plane marking obtained by intersection still differs locally from the actual plane flag in symplectic rank at least three.

## Review and reproduction

The proof uses [Samokhin–van der Kallen v5](https://arxiv.org/abs/2407.13653v5), [Milanov, Theorem 1.1](https://arxiv.org/abs/1702.06630v1) and [Galkin–Golyshev–Iritani, §§2 and 4](https://arxiv.org/abs/1404.6407v4). For independent review, check the mixed determinants and filtered coefficients in Lemmas 3–4, the side of the Weyl factorization in Lemma 5, the use of self-duality before taking dimensions, and the common lifts away from the exceptional divisors in Lemma 9. This AI-assisted draft has not been independently reviewed.

From the repository root with the pinned Python 3.12 environment, run

```sh
python verify.py --only complete-deformation
```

Alternatively, run `python a2.py` and `python check.py` in this directory with assertions enabled. Run pdfLaTeX three times on main.tex to build the manuscript.

The [type C transcript](check.log) uses ordinary Euler calculations modulo 1000003 in ranks two through four, including every consecutive truncation. All NumPy matrix products use reduced residues and inner dimension at most 384. Character sums use Python integers. The degree-three residual matrix in C₄ proves failure of the direct matching shortcut by exhibiting a nonsingular reduction with no singleton column after peeling. The tests do not check asymptotic estimates or prove the all-rank theorem.
