# The integral on the toric fiber

Keep the fan and matrices of [the statement](README.md), and fix $z>0$. Let $p_i$ be independent complex exponents. With the real logarithms $w_i=a_i+b_i\cdot y$ put
$$
 I_p(a)=\int_{\mathbb R^f} e^{-\sum_i x_i/z}\prod_i x_i^{p_i}\,dy .
$$
This is entire in $p$ and holomorphic near real $a$ by the growth of $\sum x_i$. The measure is ordinary lattice Lebesgue measure.

For each $\sigma$ with complement $C$, define
$$
 P^*=-zD_C^{-1}p_C,\qquad q_i=p_i+(DP^*)_i/z,\qquad q_C=0 .
$$
The star and $q$ depend on $\sigma$. Define the series
$$
 F_\sigma=
 e^{-a^\mathsf T D P^*/z}
 \sum_{\delta\in\mathbb Z^r,\ D_C\delta\ge0} e^{a^\mathsf T D\delta}
 \prod_{i\in C}\frac{(-1)^{n_i}}{n_i!z^{n_i}}
 \prod_{i\in\sigma} z^{q_i-n_i}\Gamma(q_i-n_i),
 \qquad n=D\delta.                                        \tag{8}
$$
We claim
$$
                              I_p=\sum_\sigma F_\sigma .    \tag{9}
$$
The formula holds at generic $p$ and extends by continuation with cancellation of the apparent poles. We supply a proof to fix all constants and signs.

For $i\in\sigma$ avoid $q_i\in\mathbb Z$ for now. On compact subsets the Gamma recurrence bounds $\Gamma(q_i-n_i)$ by an exponential in $1+|n_i|$ times $(-n_i)!$ for $n_i<0$ or $1/n_i!$ otherwise. Also
$$
 \sum_i n_i=\sum_{i\in C}(1-b_i\cdot u_\sigma)n_i\ge c|\delta|
$$
for $c>0$. The same multinomial estimate as for [the cone series](fan.md#convergence) proves normal convergence with all derivatives in $a$.

## A bound on the number of solutions

Use $\mathcal D_i=-z\partial_{a_i}$ and
$$
             Q_s=\prod_i\prod_{j=0}^{s_i-1}(\mathcal D_i+zp_i+zj)
             \quad (s\in\mathbb Z_{\ge0}^m).
$$
The integral and each series satisfy
$$
 \mathsf B\mathcal D\,I=0,\qquad
 Q_{l_+}I=e^{a\cdot l} Q_{l_-}I
            \quad(l=l_+-l_-\in\ker_{\mathbb Z}\mathsf B).  \tag{10}
$$
Here $l_+,l_-$ are the positive and negative parts. For the integral use translation in $y$, then multiplication by $x^s$ inside the integral. For the series, $\mathcal D_i+zp_i$ has eigenvalue $z(q_i-n_i)$ on the term with index $n$. Each product shifts the scalar factor in (8) from $n$ to $n-s$ by the Gamma recurrence, with a zero factor for an index becoming negative on $C$. Pair the left term at $n$ with the right one at $n-l$ to obtain (10).

We show directly that the space of analytic solution germs at any real $a$ has dimension at most the number of maximal cones. In the top order of the equations write $X_i$ for the symbol of $\mathcal D_i$. Besides $\mathsf B X=0$, the symbols include every minimal nonface monomial. Indeed, for a minimal set $J$ of rays in no cone, express $\sum_{i\in J} b_i$ as a nonnegative integral combination $\sum_j c_j b_j$ on a cone by completeness and smoothness. Its coefficient sum is strictly smaller than $|J|$ by pairing with that cone's vertex. The supports are disjoint. If $j\in J$ and $c_j>0$, remove $b_j$ from both sides. The remaining left support belongs to a cone, so its value under $h_K=\max_\sigma u_\sigma\cdot(\,\cdot\,)$ is $|J|-1$, whereas the right value is smaller. This is impossible. Thus the highest monomial in the corresponding equation in (10) is $\prod_{i\in J}X_i$.

For clarity, order the vertices of $K$ by increasing generic linear height. For any monomial with support on a cone, take the first vertex $\sigma$ of $K$ incident to all facets in the support. At $\sigma$ let $R_\sigma$ be the facets there whose opposite incident edges go down in height. The support contains $R_\sigma$. Indeed omitting such a facet leaves a descending edge on the face. Conversely a support contained in $\sigma$ and containing $R_\sigma$ has first vertex $\sigma$, since the tangent cone of that face has no descending edge. Unless the monomial is the squarefree product on $R_\sigma$, remove one variable leaving $R_\sigma$ in the support. Use $\mathsf B X=0$ and invertibility of $\mathsf B_\sigma$ to express the removed variable by variables outside $\sigma$. Every resulting monomial vanishes by a nonface relation or has strictly later first vertex. This reduces the symbol quotient to at most one monomial per vertex, including the empty product at the lowest vertex.

The same reduction expresses every Taylor derivative of a solution at a point in terms of those selected derivatives. For a multiple of a top relation differentiate its equation by the extra monomial. Any terms involving derivatives of coefficients or lower orders are of strictly smaller order. Induction first on order, and within each order from the last vertex back, proves the claimed dimension bound.

## Independent series and determination of the coefficients

Set $a\mapsto a+\mathbf 1\log s$, $s>0$. The series has the form $s^{\alpha_\sigma}$ times a convergent power series in $s$ with nonzero constant term, where
$$
 \alpha_\sigma=-\sum_i (DP^*)_i/z
           =\sum_i (1-b_i\cdot u_\sigma)p_i .
$$
The last equality uses $q_C=0$ and $\mathsf B D=0$. Distinct vertices give distinct linear forms since the rays span. Avoid the additional hyperplanes where any difference is integral. The series are linearly independent by their different monodromies around $s=0$. A dependence of germs would continue along the positive line and give such a dependence near zero. Thus they form a basis of germs, and the coefficients in the expansion of $I_p$ are holomorphic locally in generic $p$ by solving a nonsingular minor of the Taylor data.

Fix one $\sigma$ and first impose $\Re q_i>0$ for all $i\in\sigma$. This is a nonempty open region, since $p_\sigma$ can be chosen freely after $p_C$. Then for $\sigma'\ne\sigma$,
$$
 \Re(\alpha_{\sigma'}-\alpha_\sigma)
       =\sum_{i\in\sigma}(1-b_i\cdot u_{\sigma'})\Re q_i>0.
$$
Change variables on the scaled integral to $x_i$ for $i\in\sigma$. The measure becomes $\prod_{i\in\sigma} dx_i/x_i$ by unimodularity. At fixed such $x_i$, every $x_j$ off $\sigma$ tends to zero as $s^{1-b_j\cdot u_\sigma}$ times a fixed positive factor. The power in the integrand factors exactly as
$$
       s^{\alpha_\sigma} e^{-a^\mathsf T D P^*/z}
                   \prod_{i\in\sigma}x_i^{q_i}.
$$
After dividing by the first two factors the integral converges to $\prod_{i\in\sigma}z^{q_i}\Gamma(q_i)$ by dominated convergence, dropping the off-cone decays for the majorant. Thus the coefficient of this series is one. The complement of the locally finite complex hyperplanes is connected, so this coefficient is one throughout it. Doing this separately for every cone proves (9). In particular no choice of a simultaneous region of dominance for the different vertices is required.
