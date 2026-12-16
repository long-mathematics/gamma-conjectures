# Local Stokes comparison at a smooth spectral cover

[Working draft](local-stokes.pdf) · [Connection and monodromy arguments](main.tex) · [Even-plane argument](origin.tex)

This is an AI-generated research draft awaiting independent mathematical review. It is separate from both Hexagon submissions on symplectic flags.

## Proposed result

Write $k=2d$, $h=n-k$ and $m=n-d$. On $IG(k,2n)$ the origin factor is the local algebra at the point where the positive elementary generators vanish. Theorem 9 proposes that after separating the other factors in height, the origin Stokes block lies in the signed mutation orbit of the $d$th exterior power of a bipartite type $A_m$ path matrix. Its size is $\binom{m}{d}$. This is an internal matrix comparison. It leaves the embedding into the global Gamma lattice and the construction of a full exceptional collection unresolved.

Corollary 10 predicts the following behavior of the symmetrized pairing.

| Condition | Pairing | Example |
| --- | --- | --- |
| $(d-1)(h-1)<2$ | Positive definite | $IG(4,12)$ |
| $(d-1)(h-1)=2$ | Positive semidefinite with a two-dimensional radical | $IG(4,14)$ and $IG(6,16)$ |
| $(d-1)(h-1)>2$ | Indefinite, possibly degenerate | $IG(4,16)$ |

The origin factor need not exhaust the small zero eigenspace. The calculation for $IG(6,14)$ gives dimensions four and seven, respectively. The rank-four and rank-five method of enumerating unit vectors in a positive definite Euler complement cannot extend unchanged through the two corank-two examples.

## Review guide

1. Theorem 1 compares primitive connections by identifying Higgs cohomology with forms on the spectral cover, lifting one horizontal generator and proving convergence at a collision. Check especially the identification at ramified points, the common domain of the coefficient estimates and the Volterra continuation. The proof proposes a solution of the smooth-spectrum uniqueness question in David–Hertling, Remark 7.5(ii). No priority claim is intended.
2. Theorem 5 treats one factor inside a larger ambient system. The rectangular formal map is used only after its Borel transform. Check the convolution across a meridian and the orientation of the two contour turns in Lemma 4.
3. Theorem 6 and Corollaries 7–8 give a separate monodromy test requiring no smooth spectral hypothesis. Check the passage through potentially dependent Laplace germs and the resonance at the endpoints. This argument shares Lemma 4 with the comparison theorem.
4. Section 5 uses the characteristic-zero presentation and the regularity theorem of Li, Liu, Yu and Zhang. It does not use the proposed reduction modulo two in the [earlier note](../notes/local-factors.md). Check the specialization to $q=1$, the unfolding argument along the pencil, the two free rank-one modules on the factorization space, and the opposite normalization of the Gaussian columns.

## Replay

From the repository root with the pinned Python 3.12 environment, run

```sh
python verify.py --only local-stokes/
```

- [kernels.py](kernels.py) uses the signed Weyl routines of the [submitted verifier](../anc/flags45.py). It computes the six small Euler kernels and compressed gradings, checks duality and the two resonant obstruction scalars and reports the extra polynomial after removing the rectangle weights. [Exact output](check.log)
- [exterior.py](exterior.py) builds exterior powers by minors and compares the monodromy polynomials and inertia to the partition formula in eleven examples. It uses exact congruence elimination. [Exact output](exterior.log)

The checks concern finite computations only. Neither program recovers analytic Stokes entries by numerical continuation.

To rebuild the PDF, run three passes of `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex` here. The checked-in copy is named `local-stokes.pdf`.
