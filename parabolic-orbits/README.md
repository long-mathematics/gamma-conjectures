# Parabolic Gamma markings in type C

[Manuscript](parabolic-orbits.pdf) · [Source](main.tex) · [Exact tests](check.py) · [Transcript](check.log)

## Status

The question is whether the fixed Samokhin–van der Kallen basis on each parabolic quotient belongs to the mutation orbit of an actual Gamma-framed asymptotic basis. The proposed proofs use regular continuation in big canonical coordinates, with separate paths and synchronized exchanges. They do not give a common Novikov path. The all-parabolic problem remains open.

- **Theorem 1** gives a shorter argument for intervals starting at 1 or 2, including the indicated final quadric extension. It uses the [complete flag](../complete-deformation/), [quotient](../quotient-flags/) and [tower](../flag-fibrations/) drafts.
- **Theorem 2 and Proposition 5** are the algebraic core. The two-plane filtered exceptional bases form one equivariant mutation orbit. A decomposition by the smaller Weyl group gives filtered coefficient bases on the initial maximal quotient in all dimensions.
- **Proposition 6 and Theorem 7** give the additional argument for arbitrarily many successive jumps of size one or two, counting from zero. For instance this covers the flag of dimensions 2, 4, 6 in every symplectic rank at least six. No condition is imposed after the last retained dimension.
- **Proposition 8** compares any quotient after adjoining ordinary flag fibers. Removing those fibers from the comparison remains open. In rank four the two maximal tests are IG(3,8) and LG(4,8). The first has 32 classes and the second 16. Their refinements have 192 and 384 respectively.

## Independent review

This is an AI-assisted research draft. The proofs and the companion inputs await independent review. Check the signs at the cyclic wrap, the use of the forest argument only on constant pairings, the integral leading symbols, and the direction of the Demazure cancellation. For the extension in §5 check the half-turn pairing with the relative grading, the hyperplane insertion at horizontal degree zero, uniform estimates at the central collision, and the section invariant with free vertical marks. The horizontal product comparison must hold with the vertical bulk fixed.

The principal external inputs include [Samokhin–van der Kallen v5](https://arxiv.org/abs/2407.13653v5), [Coates–Givental, Theorem 2 and §9](https://arxiv.org/abs/math/0110142v2), [Li–Liu–Yu–Zhang](https://arxiv.org/abs/2610.28418v1), [Galkin–Golyshev–Iritani](https://arxiv.org/abs/1404.6407v4) and [Milanov](https://arxiv.org/abs/1702.06630v1).

## Reproduction

From the root in the pinned Python environment run

```sh
python verify.py --only parabolic-orbits
```

The tests use exact integer arithmetic. In ranks 2 through 12 they check the degree histogram and sum, cyclic specialization, lower orthogonality, distinguished pairing and final mutation of Proposition 6. They use the cyclic, dimension and an additional reciprocal specialization. The ordinary Euler calculation is compared to Weyl dimensions through rank six. In ranks 2 through 4 the script checks every ordered pair in the zero Hecke calculation and groups diagonal operators by descent set. The finite tests do not verify the analytic argument or establish the general theorem. Run pdfLaTeX three times on main.tex for the manuscript.
