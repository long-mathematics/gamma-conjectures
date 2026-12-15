# Gamma Conjecture II • Review and publication queue

**Historical review, 15 December 2026.** This checklist predates the two Hexagon submissions. Refer to the [correlator audit](../hu-special-correlator/hu-special-correlator-audit.md) and the [two-quadric audit](../gamma-ii-quadrics/gamma-ii-quadrics-audit.md) for the later manuscripts.

## Current research candidates

**Status.** The unrestricted conjecture remains unresolved here. The proposed result for smooth intersections of two quadrics now covers every even dimension at least four, conditional on the separate correlator argument. The drafts were awaiting human review at this stage.

1. [hu-correlator.pdf](hu-correlator.pdf) gives a candidate proof of Hu’s special correlator. Check the integral degree-one gluing class in Section 2, both cap comparisons, the cut at an extremal flag, and the factor from the moving edge. Compare with [Gubarevich v2, Remark 1.2 and reference GZ](https://arxiv.org/pdf/2512.18875). The author lists a separate paper with D. Zvonkine as in preparation. Make no priority or novelty claim before a fresh check.
2. [gamma-ii-even.pdf](gamma-ii-even.pdf) gives the Gamma II argument conditional on this invariant. In complex dimension four the input is already Hu’s theorem. In Section 6 the unscaled metric contributes $t^{-2}$. The earlier fourfold estimate must be replaced by $(P,P)=-7t^5+O(t^8)$ and $(P,X_i)=O(t^4)$. The term fits the existing error bound. **Use this version for the analytic audit.** Verify the odd-$n$ ray and logarithmic constant, the exterior flags after mutation, the terminal inequality, the marked lattice and categorical lift.
3. [gamma-ii-reconstruction.pdf](gamma-ii-reconstruction.pdf) gives a general comparison criterion. Its required wall coefficients remain unknown for arbitrary targets. Check the sign conventions and distinguish an actual common action on both bases from a geometric symmetry alone. Remove internal research references before publication.
4. [Early source and checks](README.md) contains Markdown, generated TeX, standard-library checks and results. The finite checks cover dimensions 4 through 48 in steps of two and all 787 reduced reversal words in ranks two through five on sample forms. They test no virtual cycles or analytic Stokes data.

The December 15 [research-radar update](https://github.com/long-mathematics/research-radar/commit/ee4b315e7c0d84567c6e82d7f191c350cbd321df) informed the symmetry and spanning tests. The new Virasoro preprint is independent of the two proof drafts.

## Earlier fourfold candidate

[gamma-ii-fourfold.pdf](gamma-ii-fourfold.pdf) · [Fourfold source](gamma-ii-fourfold.md) · [fourfold_checks.py](fourfold_checks.py)

The draft proposes Gamma II for smooth four-dimensional intersections of two quadrics in $\mathbb P^6$. It identifies a central class with the class of a plane ideal sheaf and predicts the full Stokes matrix. Treat this as a candidate proof. The current analytic draft above supersedes its Section 6 estimates.

### Audit in order

- [ ] **Section 3.** Recompute the scaled local algebra from Hu’s marked primitive basis. Verify the coefficient of the seven-point invariant, the exterior subtraction and the $4t^{7/2}$ central gap.
- [ ] **Sections 5–6.** Prove the exterior graph estimate uniformly in the parameters. Derive every projected error term independently, including terms involving the moving frame.
- [ ] **Section 7.** Check the terminal inequality, uniform Volterra estimates, and the limit at fixed $R$ before $R\to\infty$. Confirm that no omitted term can change the coefficient of $I_0$.
- [ ] **Sections 4 and 8.** Recompute the Mellin contour, residues, logarithmic constants, primitive sign and Chern character in the same convention.
- [ ] **Sections 2 and 9.** Verify the asymptotic sectors, stationary labels along the sign-change path and categorical realization of all twelve classes.
- [ ] **Section 10.** Reproduce the Euler matrix and compare it against an independent computation of the analytic Stokes data if available.

The symbolic checks passed for the proposed characters and selected identities. They do not establish the analytic connection formula. For column vectors the Serre operator is $S^{-1}S^{\mathsf T}$. Its inverse was called the Serre operator in earlier work. Check this convention before reusing those arguments.

## Supporting results to review separately

| Draft | Disposition |
|---|---|
| [gamma-ii-residual-flag.pdf](gamma-ii-residual-flag.pdf) | Audit the categorical lifting theorem for stacky curves, the residual flag criterion and the common-twist obstruction. Assess separate publication after a priority check. |
| [gamma-ii-two-rows.pdf](gamma-ii-two-rows.pdf) · [check_two_rows.py](check_two_rows.py) | Audit the unit pairing, transitivity, shear classification and single scalar test. Keep the reality hypothesis on the binary alternative. |
| [gamma-ii-growth-criterion.pdf](gamma-ii-growth-criterion.pdf) | Retain as background. Check overlap with the later reductions before including it in a paper. |

## Publication decision

- [ ] Record independent review findings and resolve substantive objections.
- [ ] Check priority and citations against recent Gamma II work. Decide which auxiliary results warrant standalone treatment.
- [ ] If the arguments survive independent review, assess the correlator and Gamma II manuscripts separately. Preserve the conditional theorem if the correlator proof remains unsettled.
