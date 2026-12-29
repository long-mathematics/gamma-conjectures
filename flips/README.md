# Gamma II across a standard flip

**Proposed transfer theorem for independent review.** Consider a simple VGIT wall crossing as in [Gu–Yu–Yu, Definition 3.2 and Theorem 6.2](https://arxiv.org/pdf/2508.15770v1#page=54), over a projective contraction. Use their $X_-=X$, $X_+=X'$, $r_-=r>s=r_+\ge2$, and write $Z$ for the smooth connected wall center. Use the ordinary standard flip geometry of [the vertical calculation](family.md). In particular the contracted line has anticanonical degree $m=r-s$ on $X$ and $-m$ on $X'$.

If $X'$ and $Z$ satisfy [the three large-radius conditions](../blowups/radius.md), so does $X$. Thus a Fano output has Gamma Conjecture II. Neither input needs to be Fano. One can take mutations of a standard flip collection. We assume the common pullback of an ample integral divisor on the contraction is strictly positive off the contracted rays and induces an ample class on $Z$, with relative Picard number one on each side and the projected degree bound of §1. In particular the argument applies to the [checked toric walls](fans.md).

We use the formal isomorphism in the specified preprint, including its parameter, Novikov and grading equations. For the categorical decomposition see [Shen–Shoemaker, Theorem 1.1](https://arxiv.org/pdf/2502.08762v2#page=3), citing Belmans–Fu–Raedschelders. Their Corollary 1.5 gives strong asymptotic statements with only the extremal variable. The finer point here is to identify the **individual markings after deformation**. We use [a Mellin calculation over $Z$](family.md), the [convergent factorization](../blowups/analytic.md) and the [argument on degenerating arcs](../blowups/germs.md).

## 1. Specialization and leading terms of the formal gauge

Retain the notation of [the calculation](family.md). Thus $P=\mathbb P_Z(A)$, $Q=\mathbb P_Z(B)$ and $\rho=\rho_A+\rho_B$. In the master space of Gu–Yu–Yu (GYY) use $A=N_{F_0,-}$ and $B=N_{F_0,+}$ at the intermediate fixed component. Denote the common horizontal divisor by $H$, including its restriction to $Z$. The input cohomologies are even by their exceptional collections, and the blowup formula applied to the common resolution gives even cohomology on $X$ too.

Assign weight $h^{H\cdot\beta}$ to numerical degree $\beta$. Set the vertical line weight and its chosen fractional powers equal to one. Both operations agree on common pullbacks by GYY Lemmas 5.20 and 5.22. In the first, lift a curve on $X'$ to the resolution with zero intersection with $E$. In the second, lift a class on the fixed component along the projective bundle, changing by a fiber class. Neither changes horizontal degree. We take all constant Novikov logarithms zero. Denote the source bulk by $b$ and the combined target parameter by $\zeta(h,b)$. Use
$$
        \Psi:\mathcal H(X)\longrightarrow
             \mathcal H(X')\oplus\bigoplus_{j=0}^{m-1}\mathcal H(Z)
$$
for the GYY quantum gauge with its target parameters pulled back. Its entries have nonnegative powers of $z$.

Here and below specialization is coefficientwise. For clarity, for any fixed $h$ order, bulk monomial, $z$ order and graded entry, homogeneity fixes the anticanonical degree of a possible term. On $X$ any effective class $\beta$ has $H\cdot\beta=l\ge0$ and $c\cdot\beta\ge -C l$, since $H+\epsilon c$ is ample for small positive $\epsilon$. There are finitely many **projected** classes for bounded $l$. Indeed in the VGIT applications we use the following bound on the projection modulo the contracted line:
$$
               \|\bar\beta\|\le C_0 H\cdot\beta .
$$
It suffices that divisor classes from the target of the contraction span the hyperplane of zero fiber degree, since each such class is bounded in absolute degree by a multiple of the ample degree there. For the toric applications it also follows by finite generation of the curve cone. With the anticanonical degree fixed, the remaining (fractional) fiber coefficient is unique since $m\ne0$. Thus in the reduced monoid ring of GYY Theorem 5.26 one groups by actual exponents, with only finitely many contributing per specified coefficient. The same argument applies to the inverse and the formal identities. Before this grouping the coefficient of a given monomial is the coefficient in the reduced ring. We do not independently sum two series in opposite powers of the fiber variable.

We record precisely the boundary data at $h=b=0$. Let
$$
    \theta_k=(2k+s)\pi/m,\qquad \eta_k=e^{-i\theta_k},
       \qquad \alpha_k=m\eta_k,\qquad j\equiv k\pmod m.
$$
With $\log(-1)=\pi i$, GYY (4.3), (4.5) give $\lambda_j=-\eta_j$ and
$$
 h_{F_0,j}=\frac{2\pi i j}{m}\rho+
                          \pi i\left(\frac r m\rho-\rho_A\right)
                    =i\theta_j\rho+\pi i\rho_B .
$$
The constant scalar and divisor of $\zeta$ on $X'$ are both zero, and on $Z_j$ they are $\alpha_j,h_{F_0,j}$. Indeed the boundary specializes GYY (5.14), as in their Proposition 6.3. The remaining positive powers of $S_{F_0}^{1/m}$ have strictly negative degree in the variable and hence higher output degree. We allow the resulting bounded higher bulk throughout. The Euler matrix at this boundary has a single eigenvalue in each factor. On $Z_j$ multiplication is classical. On $X'$ all nonconstant vertical degrees have strictly negative anticanonical degree, so multiplication by a positive class strictly raises codimension even with the constant higher bulk. Thus the difference from the scalar in each factor is strictly degree raising.

Here are two consequences for the gauge. Write $D_N^F$ for row $F$ through order $N$ in $z$, retaining all horizontal coefficients. With $f=q_*p^*$ and $J_l=j_*(x^l\pi^*(-))$, the following statements refer to evaluation at $h=b=0$.
$$
 \begin{split}
 t^{-\mu_{X'}}D_N^{X'}(1/t)t^{\mu_X}
      &= f+O_N(|t|^{-1}),\\
 t^{-\mu_Z}D_N^{Z_j}(1/t) J_l t^{\mu_Z}
      &=d_{l,j}I+O_N(|t|^{-1}),\qquad 0\le l<r,\\
 d_{l,j}&=
   \begin{cases}
       q_{F_0,j}(-1)^s\eta_j^{s+l}, & l<m,\\
       0,& l\ge m .
   \end{cases}                                                     \tag{56}
 \end{split}
$$
Here $q_{F_0,j}$ is the nonzero scalar of GYY (4.5) at vertical weight one, with any consistent square-root choice.

To verify these formulas, use the lifts of GYY (5.6) for the graph inclusion $\varphi_2=p_*q^*$ and $J_l$ for $l<m$. All have degree in the equivariant variable $\lambda$ at most $r-1$ on $F_0$. By Lemma 5.10 the negative-side transform on the lifts is exactly their Kirwan value at the boundary, with no $z$ correction. Lemma 5.13 permits evaluation at master bulk zero. Here $Q_W=0$ retains the equivariant variable $S_{F_0}$, which under reduction is the inverse fiber variable. This is the same boundary used in the proof of Proposition 6.3, since all surviving curve exponents are on the fiber line. The $X'$ row of the other transform is the Kirwan projection plus positive powers of $S_{F_0}$ by Lemma 5.8. By homogeneity each latter term raises output codimension plus $z$ order above input codimension. The projection is $f$ by (3.30)–(3.31), proving the first formula.

For the $Z_j$ row the intermediate restriction of a lift of $v$ is obtained by writing $j^*v$ in the basis $1,x,\ldots,x^{r-1}$ and substituting $x=-\lambda$. This is GYY (3.26) with $x=c_1(\mathcal O_P(1))$ and the degree bound on the lifts. At zero the row acts on that polynomial by an $H(Z)$-linear operation. Indeed in the proof of GYY Lemma 5.7 the stationary transform acts only on the restriction, and removal of the target negative matrix uses cup multiplication at $Q_W=0$. At $z=0$ modulo positive classes of $Z$ the transform is $q_{F_0,j}$ times evaluation at $\lambda_j$. This follows also directly from (4.6) for monomials since the lower powers of $\lambda_j$ in the expansion on a homogeneous monomial need positive output codimension or a positive $z$ order. Thus on $J_l$ use the remainder of $C(x)x^l$ modulo $A(x)$. With positive base classes set to zero this is $(-1)^s x^{s+l}$ for $l<m$ and zero otherwise. Every other term increases base degree or $z$ order. This proves (56).


## 2. Convergence and the arc

Assume the three conditions on $X'$ and $Z$. By [the domain argument](../blowups/radius.md#connecting-the-domains) the target products are analytic for small $h$ near the constant parameters, since the $X'$ fiber degree of $c'$ is negative and $H|_Z$ is ample. More explicitly, take $D=-c'/m$ on $X'$ and $a=-m$ in that argument. The bound on the projected lattice gives the polynomial count of degrees, and the higher bulk order at fixed $l$ is at most $C(1+l)$. The products are generically semisimple on these domains by connection to the ample regions.

We spell out how the [analytic factorization](../blowups/analytic.md) applies to this new formal isomorphism.

* The differential in the source bulk of the combined target parameters is invertible at zero. Indeed the parameter connection at $z=0$ conjugates multiplication by $u$ to multiplication by the image of $u$ under this differential. A vector in its kernel gives the zero multiplication and is zero by applying it to the unit. The dimensions agree. The specialized constant gauge is invertible by the formal inverse, or by the pairing.
* For the initial gauge $P=\Psi(0,0,z)$, the proof of (29) applies with $z^D$ for the diagonal codimension on the targets. The only property of the nilpotent part needed there is that it strictly raises degree, which was checked above even on $X'$. This gives Gevrey order one for $P$ and its inverse.
* Take independent target displacements $u$ about the boundary. The radial residues at $h=u=0$ are cup multiplication by $H$ on both sides. Indeed $H$ pairs to zero with every surviving nonzero vertical degree by the divisor equation. On constant maps primary multiplication is classical. The same holds in the presence of the constant target bulk. The negative-series recursion of §3 gives arbitrarily small exponential type after shrinking the polydisc. Thus the two projections in (31)–(32) give an analytic solution coefficient by coefficient for the positive gauge with a uniform factorial bound. Only the GYY flat equations, normalization at the origin and nilpotent radial residue enter that argument.
* Applying the conjugated multiplications to the source unit as in §5 recovers the source bulk as an analytic function of $h,u$. Invert by the first bullet. This proves analyticity of the source product and of every fixed gauge coefficient near $h=b=0$. Generic semisimplicity holds, since at $z=0$ there is a direct sum of the target multiplication representations and an invertible parameter differential.
* For large-radius convergence on $X$ itself, use fixed horizontal degree $l$ and higher bulk order $d_0$. The dimension identity gives $|c\cdot\beta|\le C(1+d_0)$ and $H+\epsilon c$ is ample. All free coordinates have size $O(1+l+d_0)$. In independent divisor parameters the fixed coefficient is a Laurent polynomial of these degrees in their exponentials. On a fixed small polydisc about one its norm is at most geometric in $1+l+d_0$ by Cauchy for the analytic product. Clear negative powers and Taylor expand at one, then shift to zero by the binomial formula, costing only another geometric factor. Thus the individual coefficients satisfy the large-radius bound since any ample degree dominates $H$. The domain argument connects back to that germ. In particular generic semisimplicity holds on the germ.

On this even generically semisimple Frobenius manifold tame points are dense. The Euler discriminant is a nonzero analytic germ at $(h,b)=(0,0)$. Fix $b=h v_0$ with $v_0$ generic by its first nonzero homogeneous part. On the positive interval $0<h\ll1$ the eigenvalues are simple Puiseux branches. The exact gauge at $z=0$ identifies them in groups tending to $\alpha_j$ or zero.

## 3. Marking the groups

Take an inverse time ray $\theta$ sufficiently close to $\theta_*=(s-1)\pi/m$, avoiding projected ties for the leading terms of all pair differences. Use GGI phase $\phi=-\pi/2-\theta$, hence the order of decreasing $\Re(e^{i\theta}u)$ for the Euler values $u$. Write
$$
     J=\{k:|\theta_k-\theta|<\pi/2\},\qquad
     K=\{k:|\theta_k-\theta-\pi|<\pi/2\}.
$$
The two sets together give $m$ consecutive integers, all of $J$ first in integer order. They start at $-a$ for $0\le a\le m$, with every negative integer in $J$, since $\theta_k-\theta_*=(2k+1)\pi/m$. On $Z_j$ take the divisor lift $i\theta_k\rho+\pi i\rho_B$ for the selected $k\equiv j$. This changes the original lift by $2\pi i$ times an integral class.

On the central inverse ray $\theta_k$ the slope $\alpha_k$ has strictly greatest projection, and (55) gives its full leading cut in the index framing, namely $\Phi_k K_0(Z)_\mathbb C$. On the ray $\theta$ the classes of $\mathcal F K_0(X')_\mathbb C$ have polynomial growth at the boundary by (52). Hence together with the $J$ cut they exhaust the space up to and including the zero group by dimension and the standard flip semiorthogonal decomposition. These comparisons are for the **log-free** boundary, with the factor from the horizontal logarithm omitted. The functors commute with the corresponding horizontal cup multipliers on the indices by projection formula.

For clarity we detail the passage from this boundary to individual markings. All estimates below use the [cut and quotient argument](../blowups/germs.md#2-restriction-to-a-group).

1. The cut on each central ray is constant in calibrated coordinates on the positive interval by flatness and a fixed gap to the other groups. At finite sufficiently large time it is holomorphic down to $h=0$ by the fixed-gap integral equation. After removal of $h^{-H\cup}$ the source calibration extends there, by [the domain argument](../blowups/radius.md). For a vector in the constant cut, applying a holomorphic annihilator to that calibration times its polynomial in $\log h$ gives zero. Taking the constant coefficient in the limit proves inclusion in the boundary cut, hence equality by dimension. The same reasoning applies to the cuts before and after the middle group. The translated-ray estimate of [the group proof](../blowups/collection.md#isolating-a-group-on-its-own-ray) puts each selected $\Phi_k$ within graph norm $O(1/|t|)$ of its Riesz space on the assigned ray, $\theta$ for $J$ and $\theta+\pi$ for $K$. This uses that the assigned ray differs from its central ray by strictly less than $\pi/2$. Thus summing these independent groups identifies the positive cut on $\theta$. The middle group, modulo this positive cut, has raw indices $\mathcal F$ as asserted.
2. Restrict $D_N^F$ to the corresponding group, or on the middle quotient to representatives with vanishing positive Riesz projection. The restrictions have uniformly bounded inverses for large $|t|$ and small $h$ before grading. The time and radial errors are exactly those of (34), $O_N(|t|^{-N-1})$ and $O_N(|t|^{-N})$. For the quotient, the row for $X'$ kills the positive cut to order $O_N(|t|^{-N-1})$ by integrating the defect backwards with the fixed exponential gap. At $h=0$ the $X'$ Euler matrix is nilpotent, so the backward cost on this factor can be taken arbitrarily small in exponential rate. These statements use the formal time and radial identities with all analytic parameter coefficients retained.
3. At the log-free boundary, compare the two calibrations after $e^{\alpha t}t^{-\mu_F}$ on the target output. The $X'$ calculation is (52) followed by (56), with an error $O_N(|t|^{-1}(1+|\log t|)^C)$. Projecting to the representatives does not change this bound for sufficiently large $N$ by the preceding bullet and the polynomial size in (52). On $X'$ itself the vertical negative degrees give lower powers in this normalization. Explicitly the grading sends the negative vertical curve weight to $t^{-m}$ and a bulk term of codimension $l\ge2$ to $t^{1-l}$, leaving the classical $e^{-c'\log t}$ on the index. This follows either by conjugating the divisor and bulk equations or by the dimension identity for each calibration term. The log-free vertical series converges there at the scaled values by the large-radius recursion. On $Z_j$ all positive degrees are suppressed at the boundary.
4. For the $Z_j$ comparison use (55) and
$$
           t^{\mu_X}J_l=t^{l-(m-1)/2}J_l t^{\mu_Z}.
$$
The factor $w^\rho$ in the saddle has already been absorbed into the shift in (55). Combining with (56) and the two normalization powers of $2\pi$ gives the scalar
$$
 \kappa_k=\frac{i^s}{\sqrt m}
     \sum_{l=0}^{m-1}d_{l,j}\,e^{i\theta_k(l-(m-1)/2)}
   =i^s\sqrt m\,q_{F_0,j}(-1)^s
                    \eta_j^s e^{-i\theta_k(m-1)/2}.
$$
It is nonzero, and its square is one since $q_{F_0,j}^2=(-1)^s\eta_j^{1-r-s}/m$ by (4.5). Thus the leading matrix on each factor is the target Gamma matrix times a scalar, equal to one on $X'$. The residual error after grading is $O_N(|t|^{-1}(1+|\log t|)^C)$. Reinstating the horizontal logarithm costs only additional logarithmic powers by projection formula.

These checks give exactly the initial estimates (36) of [the arc comparison](../blowups/germs.md#3-the-comparison-at-a-slowly-growing-time). For precision, take $T=h^{-1/q_0}$ with $q_0>2(\dim H(X)+n+2)$ and fix $|t|=T$ on the assigned ray. Vary $h'=h u$ and remove the right factor $u^{-H\cup}$. After grading, the constant radial operator is the commutator with nilpotent cup multiplication by $H$ up to $O_N(T^{n-N}+T^{1+n-q_0})$ on $|u|\le2$. The positive Taylor recursion gives the same boundary comparison at $u=1$ with an error tending to zero even after multiplication by the inverse classical matrix. This proves (35). All within-group Euler displacements from the limiting scalar are $O(h^{1/\dim H(X)})$, so (37) follows at this time.

Let $g$ bound the gap exponents and $c_0$ the exponent in [the uniform polynomial bound (33)](../stokes/arcs.md) on the target fundamental matrices after exponential removal and their inverses. Take the fixed $N$ so large that $(N+1)/q_0>2c_0+g+1$ and all preceding polynomial losses are absorbed. After this normalization the time equation on $|t|\ge T$ has diagonal constant part and perturbation $O_N(h^{-2c_0}|t|^{-N-1})$. The cut graphs have norm $O_N(h^{(N+1)/q_0-2c_0-g})$ by the two exponential kernels of [the tail argument](../blowups/germs.md#4-exact-flags-from-arbitrarily-small-errors). The flags on the index side are constant along the arc. Taking the limit at the starting time identifies **each** prefix on $J$, then each prefix modulo $J$ on $X'$, and the reverse prefixes on $K$ with the stated functor images of their target flags. This step avoids assuming a uniform asymptotic expansion as the inner gaps shrink.

## 4. The collection

Use the collection in block order
$$
   \Phi_{-a},\ldots,\Phi_{-1},\quad\mathcal F,\quad
                           \Phi_0,\ldots,\Phi_{m-1-a}.
$$
Take realizations at the corresponding target parameters, lifts and phase, available by the three input conditions and transport through the tame locus. The $J$ blocks and $\mathcal F$ together form the initial part. Move the selected entries into their projected order from the left by right mutations of the entries they pass. In the final $K$ part sort from the right by left mutations of the passed entries. As in [the sorting proof](../blowups/collection.md#sorting-actual-objects), this preserves the reordered raw prefix and suffix spans, respectively. Upper triangularity and unit diagonal then recover each normalized class up to sign, handled by shifts. This proves the proposed transfer.


## Finite controls

The calculation in [check.py](check.py) has two parts. First it checks the divided difference cancellation in (46)–(51) on 480 integer polynomial examples including repeated and coincident roots. Then it solves the restriction of the vertical differential equation by power series at zero with small distinct rational roots for all $2\le s<r\le6$. This uses no inverse Mellin integration.

For precision, in the Frobenius column with exponent $-x_i$, $x_i=-a_i$, the zeroth coefficient is the $i$th unit vector. If $M$ is the moment of the preceding coefficient (sum of the entries divided by the corresponding $A'(x_l)$), the new entry is $-e^\lambda v C(x_l)M/(n+x_l-x_i)$ when powers of $v$ are included. Partial fractions give the new moment as $e^\lambda v C(x_i-n) M/A(x_i-n)$. After order $N$ the absolute ratio is bounded by $v(N+1/4)^s/(N-1/4)^r<1$, giving a geometric tail for every component.

On the graph row the predicted restriction is the unique degree less than $s$ interpolant of $H$ on the roots of $C$. For the exceptional row include the Euler factor $C(x_l)$ and the scalar and powers in (55). The [transcript](check.log) reports the largest relative deviations from these leading predictions at $v=36^m,72^m$. Each maximum drops by more than 40 percent. The larger-scale deviations are below $1/6000$ and $1/200$ respectively. The script also checks the square of the normalization on the lifted phases. These are finite tests of signs and constants. The limits and transfer require the arguments above.
