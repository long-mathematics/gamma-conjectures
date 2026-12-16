# Block rotation and descent on symplectic incidence flags

[Draft](block-rotation.pdf) · [LaTeX](main.tex) · [Exact checks](check.py) · [Transcript](check.log)

## What changes

- Theorem 1 proves a rigidity statement on projective bundles of arbitrary rank with the indicated positive anticanonical factor. Actual rectangular subcategories force descent up to a common line twist. The argument recovers the objects on a fiber from evaluation of their graded endomorphism algebras.
- Theorem 2 uses the [consecutive comparison](../equivariant-flags/main.tex) to formulate a sufficient induction for Gamma II on symplectic Grassmannians. Agreement of two mutation actions on objects up to shifts and internal words would give the collection on the quotient and carry the Plücker action into the next step.
- Corollary 3 gives a test using only one-sided inclusions for all projective ranks. It proves descent of the current block if the indicated derived Hom complexes vanish. It does not construct the next twist word.
- Proposition 4 supplies the incoming categorical Plücker action for the three-plane problem using the two-plane collection from [Kuznetsov's appendix, (9.10)](https://arxiv.org/abs/1705.01819v1) and the proposed [plane orbit comparison](../quotient-flags/).
- Lemma 5 relates the vertical loop to rotation. Proposition 6 excludes literal braid equality by pairwise linking between strands from different groups. Thus an argument by braid relations alone cannot give the induction. Nontrivial stabilizers of the action on collections are essential.

## What is open

The crucial equality (3) holds on classes under the analytic input. No proof is given on objects. In particular the theorem does not yet establish Gamma II for arbitrary three-planes or higher planes. The preceding [one-twist test](../equivariant-flags/) remains useful for three-planes alone.

## Verification

Run `python3 verify.py --only block-rotation` from the repository root. The test conjugates the positive twist word back to the original collection, compares every class up to sign with its determinant twist for ranks 2 through 12 and verifies reduced factors for the polygon calculation through rank 100. It uses only integer arithmetic. It cannot certify the object-level identities or the analytic input. To rebuild, run pdfLaTeX three times on main.tex. This draft requires independent review.
