# What changes with Hodge markings

This is a conditional extension of the [number-field reduction](README.md). The unmarked argument does not need either input here.

**Additional question.** Suppose in addition to the algebraic data we specify finitely many rational Hodge classes on $X$ or on powers $X^j$, including classes used as correspondences. We may require membership in their spans, evaluate coefficient limits against them, or use a fixed complex combination as a bulk insertion in the convergent theory. Can counterexamples to the corresponding assertions be detected over number fields while retaining the markings?

**Proposed answer under the following inputs.** Yes, for comparisons determined by the tensors and corresponding markings of §1 of the reduction, with existential categorical conclusions of the kinds in §2 or purely analytic tests. At a number-field example the extra classes are rational Betti Hodge classes on the complex fiber. We do not require them to be Chow cycles.

* Assume Zhang–Yang's [conditional comparison, Corollary 4.2](https://hexagonmath.org/pdf/2612.01726v1) with their hypotheses (A1) and (A2). We use the pullback from a smooth projective variety over $\overline{\mathbb Q}$. This step does not invoke (A3).
* Assume Goel's [absolute Hodge preprint, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.01812v2#page=3), including the simultaneous comparison at 2. Only rational classes and even degree shifts are needed here.

## The conditional argument

Write $k=\overline{\mathbb Q}$. For a marked class $v$ on $X^j$, take $i:X^j\to Y_\mathbb C$ and $w$ on $Y_\mathbb C$ as in Zhang–Yang, where $Y/k$ is smooth projective, $w$ is a rational Hodge class and $v=i^*w$. Spread **the morphism** $i$ together with $X$, using the constant target $Y$ over the base. Do this for finitely many marks at once. We now have rational Hodge markings on every fiber by pullback. They are parallel because they come from fixed classes on the targets. The auxiliary targets may have larger dimension and need not be Fano. The quantum problem is still on the original family.

For $\sigma\in\operatorname{Aut}(\mathbb C/k)$, Goel's rational conjugate of $w$ has the same 2-adic comparison class as $w$. Indeed on $Y$ the étale class is canonically computed over the algebraically closed field $k$ by invariance under extension of algebraically closed fields. The Tate twist is unchanged since $\sigma$ fixes the roots of unity. Rational Betti comparison into the 2-adic vector space is injective. Hence $w^\sigma=w$. The normalized linear comparison $T_\sigma$ of [§1](README.md) takes $w$ to that same class by the de Rham assertion and rationality. It commutes with pullback to the conjugate variety, so it takes $i^*w$ to $(i^\sigma)^*w$.

It follows that the success open with these markings is invariant. Apply the orbit lemma of §3 of the reduction. For a comparison of analytic data alone use constancy on the spread as before. This yields the claimed reduction. One can also encode a rational Hodge morphism between pieces of tensor powers by Poincaré duality, Künneth and a Tate twist as a class on a power. The comparison respects those contractions.

The argument imposes no condition that the marked classes span *all* Hodge classes on each new fiber. Such an assertion would require separate control of Hodge jumps. Likewise an existential condition involving an unspecified new Hodge class cannot be substituted for a fixed mark without proving its openness or a suitable replacement.

## What does not follow from these assumptions

Zhang–Yang's [Theorem 1.1 and Corollary 4.4](https://hexagonmath.org/pdf/2612.01726v1) use surjectivity of the 2-adic cycle map on Galois invariants in the indicated codimension over number fields for their algebraicity implication. Their Corollary 4.1 gives finite orbit under the stated hypotheses. Finite orbit alone supplies no algebraic cycle. Goel starts with a **rational Hodge class**. A complex asymptotic vector has no automatic such rational structure after division by the Gamma factors.

There is also an algebraic argument for [the Stokes projector problem](../stokes/correspondences.md) that avoids this conditional passage altogether. It uses the special origin of the connection coefficients as algebraic correspondences. In particular a rational normalized projector in that argument does not need a further Tate assumption. This still leaves rationality, an integral lattice splitting and the realization by actual projection functors to be distinguished.
