# Equivariant Gamma indices on symplectic flags

[Draft](equivariant-flags.pdf) · [Source](main.tex)

The proposed theorem constructs an exceptional basis of **classes** over the representation ring of the symplectic group for every parabolic quotient. The same finite word has to work to all orders in the equivariant parameters. The argument uses actual crossings of the ordinary Euler values. A word reconstructed just from changes of numerical classes may miss a crossing whose coefficient has dimension zero.

## Review order

1. Read Sections 2–4 first at coefficient order zero. Check the one-mark computation on the general projected curve, the sign of the phase in the Mellin integral and the rescaling on the whole tail. This route to ordinary integrality is independent of the proposed mirror argument in [Flag fibrations](../flag-fibrations/). It would supply the integrality input in [rank four](../rank-four/), [IG(3,10)](../three-ten/) and [the other rank-five maximal cases](../four-ten/).
2. For higher orders check the two grading operators in (2), the coefficient half-turn in (3), the codimension count including the output coefficient and the split into all vertical groups. The statement uses the substitution dividing each torus weight by the inverse variable. The complex coefficient completion alone would be insufficient. The projective tower, the actual wall path and the untwisted summand are used to get algebraic classes.
3. Corollary 4 compares the two projective structures on the consecutive incidence variety. Assuming the preceding case, this reduces categorical realization on the next Grassmannian to cancellation of a single rank-k projective step. Proposition 5 gives the three-plane test using [Pirozhkov, Theorem 4.2](https://arxiv.org/pdf/2006.07643v1). Its hypothesis on the span of the first block must hold integrally. A single positive Plücker twist suffices since membership in that block then iterates.
4. The unresolved condition is vanishing of derived Hom after that twist. The Euler pairing already vanishes. An arbitrary word realizing the desired classes may fail on objects, as illustrated by the earlier [descent obstruction](../flag-fibrations/main.tex). No uniform proof for the higher symplectic Grassmannians is claimed here.

This is an AI-assisted mathematical draft awaiting independent review. Run pdfLaTeX three times on main.tex. The argument requires no numerical certificates.
