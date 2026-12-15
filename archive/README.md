# Earlier calculations and review notes

These drafts preserve intermediate arguments and open criteria. The current manuscripts on [the correlator](../hu-special-correlator/) and [two quadrics](../gamma-ii-quadrics/) supersede the corresponding early arguments here. In particular, use the corrected order estimates in the later paper and the revised concentration argument in the correlator manuscript.

- [Scalar growth criteria](gamma-ii-growth-criterion.pdf) studies the limits of the divisor-orbit approach. See the [Markdown source](gamma-ii-growth-criterion.md).
- [The residual Stokes flag](gamma-ii-residual-flag.pdf) reduces the even two-quadric case to integral conditions on a residual flag. See the [Markdown source](gamma-ii-residual-flag.md).
- [Two rows and a primitive sign](gamma-ii-two-rows.pdf) records a reduction with outstanding scalar and integral tests. Its [algebra checks](check_two_rows.py) use SymPy.
- [The fourfold argument](gamma-ii-fourfold.pdf) includes a metric estimate later corrected in the even-dimensional draft. See the [review record](gamma-ii-publication-review.md) before reusing this proof. Its separate [symbolic checks](fourfold_checks.py) are retained.
- [Reconstruction](gamma-ii-reconstruction.pdf) records a comparison criterion whose input is unknown for a general Fano manifold.
- The [initial flag-fibration draft](flag-fibrations-initial/) is the 37-page version reviewed in the [audit of the revision](../flag-fibrations/gamma-flags-audit.md). Use the [revised manuscript](../flag-fibrations/) for the current statements.

## Original notes on the three early manuscripts


These three drafts are for review. No general proof of Gamma Conjecture II is claimed.

1. hu-correlator.md proposes an induction proving Hu’s special correlator. Check the exceptional localization calculation and the sign of the marking. The paper [Gu] announces work in preparation with D. Zvonkine. Check for overlap before making any novelty claim.
2. gamma-ii-even.md proposes a proof conditional on that correlator. The case of dimension four uses Hu’s existing calculation directly. Section 6 supersedes the metric orders quoted in the earlier fourfold draft.
3. gamma-ii-reconstruction.md gives a finite criterion for a proposed collection for a general Fano manifold. The sector coefficients it requires are still unknown in general. The private research-radar references are for internal context.

## Reproduce

The two verification scripts use the Python 3 standard library. Run both with assertions enabled. They check finite identities, without computing the analytic Stokes data or verifying the virtual cycles.

    python check_even.py
    python check_mutations.py

The Markdown files are the primary sources. The included TeX files are generated using Pandoc. Rebuild one document with the following commands, substituting the desired stem.

    pandoc gamma-ii-even.md --from markdown+tex_math_dollars --standalone -t latex -o gamma-ii-even.tex
    tectonic --keep-logs gamma-ii-even.tex
