# Gamma markings on IG(4,10) and LG(5,10)

[Draft](four-ten.pdf) · [LaTeX](main.tex) · [Verifier](verify_four.py) · [Transcript](check.log)

The proposed proof reconstructs the exterior Gamma indices by rotation and the central lattice by Euler orthogonality. It obtains an actual marking in a suitable chamber on the four-plane space and up to order over zero on the Lagrangian space.

| Space | Seed columns | Exterior columns | Central rank | Word from the fixed reference |
| --- | ---: | ---: | ---: | --- |
| IG(4,10) | 11 | 77 | 3 | [187 right and 115 left](ig410.json) |
| LG(5,10) | 5 | 30 | 2 | [116 right](ig510.json) |

The signed numbers in `word` act at the absolute one-based position and its successor, with positive for right mutation and negative for left. The target `columns` are in the fixed reference up to independent signs. The separate list `sweep` acts on Plücker twists of `sector`, ordered from −3 through 3 or from −2 through 3. It recovers the exterior list before the central insertion. The extra direct checks in the log use positions in that exterior list.

## Dependencies and limits

- The enclosures identify exact integers under [numerical integrality](../flag-fibrations/main.tex), proposed theorem 6. The integer replay does not require that assertion. All results await independent review.
- On IG(4,10) the [splitting and central pairing](../three-ten/main.tex) give a circle of tame points with eight crossings. The four triples before an upper crossing exhaust the chain possibilities. The certificate selects one of these triples. Its occurrence is proved without determining the starting argument in flat coordinates.
- On LG(5,10) the [Kresch–Tamvakis presentation](https://arxiv.org/abs/math/0306337v1) gives semisimplicity. The half-integer exponent in the dual Laplace expansion matters here.
- Together with the other three maximal comparisons, [Grassmann bundle inheritance](../flag-fibrations/main.tex) implies Gamma II for every symplectic partial flag in ten dimensions. That implication is conditional on those companion arguments. Fixed-reference compatibility on all nonmaximal quotients remains a stronger question.

## Reproduce

Use Python 3.12, the root requirements and assertions. Run from the repository root.

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python verify.py --only four-ten
```

The checker uses python-flint 0.8.0 with 680-bit ball arithmetic. Only the explicit `--generate` option to `verify_four.py` rewrites the JSON files. For a serial replay of one case use `python four-ten/verify_four.py --workers 1 --k 5` or replace 5 by 4. It imports character and mutation helpers from complete-deformation and marked-paths/checks. Run pdfLaTeX three times on main.tex inside this directory to rebuild the draft.
