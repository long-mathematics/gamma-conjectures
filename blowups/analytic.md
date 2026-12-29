# Convergence of the blowup decomposition coefficient by coefficient

This is a proposed proof in the Fano case of the analyticity in [Iritani, Remark 1.5](https://arxiv.org/pdf/2307.13555v3#page=2). We use his [Theorem 5.18 and §5.8.2](https://arxiv.org/pdf/2307.13555v3#page=58) as formal results. The distinction between convergence in the parameters and convergence in $z$ matters.

Let $Y=\operatorname{Bl}_Z X$ with $X,Z,Y$ smooth complex projective Fano, $Z$ connected of codimension $r\ge2$. Assume even cohomology only and convergence of the big quantum products of $X,Z$ near a small logarithm on each. A point is allowed. Put $c=c_1(X)$, take exceptional weight one, and put
$$
                Q_h^\beta=h^{c\cdot\beta}\exp(L\cdot\beta).
$$
As usual the weights on $Z$ use pushforward by $i:Z\to X$. Write $b$ for the full bulk on $Y$.

**Claim.** The blowup product and the target maps of the decomposition are analytic in $(h,b)$ at $(0,0)$. For the isomorphism $\Psi=\sum_{k\ge0}\Psi_k z^k$ all coefficients are analytic on a common neighborhood and there are constants $C,R$ such that
$$
                    \|\Psi_k\|\le C R^k k! .                       \tag{28}
$$
The same holds for its inverse. The estimates are locally uniform in $L$. This gives ordinary big convergence for $Y$. There is no semisimplicity or proportionality hypothesis.

## 1. The target products

We recall the convergence estimate for a Fano factor $F$. In coordinates of integral divisors write $w$ for exponentials of divisor parameters. Ignore the unit. The coefficient of any monomial of total order $j$ in the other variables in a multiplication matrix is a Laurent polynomial in $w$. Its exponents have size at most $C(j+1)$. Indeed the dimension axiom gives
$$
           c_1(F)\cdot\beta=\sum_{\ell=1}^j(d_\ell-1)+O(1)
$$
for the contributing curves, with $d_\ell\ge2$ the complex codimensions. The bounded term comes from the three fixed entries. Ampleness controls every divisor degree by this degree on effective curves. The finitely many matrix entries cause no uniformity issue.

Convergence on one polydisc bounds those Laurent polynomials there by $C_1^{j+1}$. Clearing negative powers and using Taylor estimates for polynomials of degree at most $C_2(j+1)$ gives bounds $C_3^{j+1}$ on any compact divisor torus region. This proves big convergence near each small logarithm. It also bounds the individual Laurent coefficients by a geometric sequence, by integration on the unit circles. Divisors distinguish numerical degrees. Equivalently one can group all invariants by their free homology class and always work with these weights.

For our horizontal weights on $F=X,Z$, each exponent of $h$ is at least $\delta j-C_4$ for some $\delta>0$, by ampleness of $c$ and $i^*c$. Hence for sufficiently small $h$ we can allow **any prescribed bounded set** of higher bulk entries. The number of monomials of order $j$ is polynomial in $j$. In particular the two products converge near the possibly shifted initial parameters of (5.45). At $h=0$ both products are cup products by the string and degree-zero axioms.

## 2. The initial positive series

Use the complete direct sum of target spaces, denoted $T$. Write $P=\Psi|_{h=b=0}$, with $P_0$ invertible. We can specialize as formal series by the grading, as in [the truncation argument](README.md#finite-truncation-of-the-formal-comparison). The constant matrices are invertible by Theorem 5.18 and the graded inverse. We first show
$$
             \|P_k\|+\|(P^{-1})_k\|\le C_0 R_0^k k! .               \tag{29}
$$

Here is a direct proof avoiding stationary phase estimates. At $h=b=0$ use the $z\partial_z$ equations (5.41)–(5.43). On each target the connection is
$$
 z\partial_z-(\alpha I+N)/z+\mu ,
$$
where $\alpha$ is its scalar Euler value and $N$ is cup product by a class of strictly positive degree. Let $D$ be the diagonal codimension on each target. Applying $z^D$ to the dependent variable changes this connection to
$$
                    z\partial_z-S/z+A(z)
$$
with $S$ diagonal scalar by blocks and $A$ analytic at zero. Indeed a degree-raising term of step $d\ge1$ gains $z^d$.

On the source apply $z^D P_{\le l}$, using the Taylor polynomial of $P$ through some $l>2\dim X+2$. Its transformed connection has form $z\partial_z-S/z+B(z)$ with $B$ analytic. To see this, the remaining formal gauge to the target is
$$
               G=z^D P P_{\le l}^{-1} z^{-D}=I+O(z^2).
$$
The source after this finite change is meromorphic, and the displayed formal identity determines its polar part. Thus
$$
        z\partial_z G=[S,G]/z+G B(z)-A(z)G .
$$
In the coefficient of $z^k$, the part between distinct scalar blocks determines that part of $G_{k+1}$ by division by nonzero constants. The equal-scalar part determines that part of $G_k$ for large $k$ by inversion of $kI$ plus a fixed operator, with inverse norm $O(1/k)$. Explicitly, using the first relation at $k-1$ and then the second at $k$, for $g_k=\|G_k\|$ and a suitable $a\ge1$ this gives
$$
        g_k\le C_5\left(k g_{k-1}+
                     \sum_{j=1}^k a^j g_{k-j}\right)
           \quad(k\ \text{large}).
$$
Induction gives $g_k\le C_6 R^k k!$ by taking $R$ large. Undoing the bounded Laurent shifts and finite change preserves this estimate after increasing $R$. For inversion use the submultiplicative norm $\sum_k\|P_k\|/(R^k k!)$ and invert around the constant term, increasing $R$ again. This proves (29).

## 3. The negative series, with arbitrarily small type

Use the independent target coordinates $u=(t,s_0,\ldots,s_{r-2})$ of (5.47), so the full parameters are the constants (5.45) plus $u$. The inverse coordinate change $b=b(h,u)$ initially exists formally by (5.35) and Theorem 5.18(7). Use the target fundamental matrix $M$ on p. 61 of Iritani in these coordinates, pulled back in Novikov variables to $h$. It has constant $z$-coefficient $I$ and only nonpositive powers, and $M|_{h=u=0}=I$. For **any** sufficiently small $\eta>0$ on a sufficiently small polydisc,
$$
      \|M_{-j}\|+\|(M^{-1})_{-j}\|\le C_7\,\eta^j/j!,
         \qquad j\ge0,                                             \tag{30}
$$
with $C_7$ bounded as $\eta\downarrow0$. These coefficients are analytic.

First set $u=0$. Write $\Lambda$ for cup product by $c$ or $i^*c$ on the corresponding components, and let $C(h)=\Lambda+\sum_{d\ge1}C_d h^d$ be their quantum multiplication matrices. Then
$$
        h\partial_h M=z^{-1}(M C(h)-\Lambda M).
$$
The operator $\mathcal L(B)=B\Lambda-\Lambda B$ is nilpotent, say $\mathcal L^a=0$. To get the $h^d$ coefficient for $d>0$, apply
$$
    \sum_{\ell=0}^{a-1}\frac{\mathcal L^\ell z^{-1-\ell}}{d^{1+\ell}}
$$
to $\sum_{j=1}^d [h^{d-j}]M\,C_j$. For the inverse the equation is $h\partial_h M^{-1}=z^{-1}(M^{-1}\Lambda-C(h)M^{-1})$, giving the same bound.

Expanding this recursion gives a composition of $d$ with partial sums $d_i$ in increasing order, and $1\le k_i\le a$ powers of $z^{-1}$ acquired at step $i$. With $k=\sum k_i$, the product of denominators satisfies
$$
                  \prod_i d_i^{k_i}\ge k!/a^k .
$$
Indeed $d_i\ge i$, and every one of the next $k_i$ factorial factors is at most $ai$. There are at most exponentially many choices in $d$, and the $C_j$ have geometric bounds by §1. The resulting norm is bounded by $A^{d+1}/k!$ for a fixed $A$, with $k\le ad$. Summing in $d$ gives (30) by shrinking the $h$ disc. For general $u$ transport on the segment from zero to $u$. The parameter connection has bounded analytic coefficients times $z^{-1}$, so iterated integration gives $(C_8\|u\|)^k/k!$ for the transport and inverse. Combining the two estimates by the binomial formula proves (30). It also proves that in the joint Taylor series each fixed parameter order has only finitely many negative powers.

## 4. A convergent equation for the positive factor

Write $\pi_+$ for projection to nonnegative powers and $\pi_-$ for strictly negative powers. The equation of [Iritani, §5.8.2](https://arxiv.org/pdf/2307.13555v3#page=62) for the required positive series $D_*(h,u,z)=\Psi(h,b(h,u),z)$ is
$$
                \pi_+(P^{-1} M D_*)=I .                            \tag{31}
$$
It has a unique formal solution by induction in the parameter order, since $M=I$ at order zero. To see directly why the normalization holds, the formal product $P^{-1} M D_*$ intertwines the pulled-back blowup connection in $h,u$ with the constant nilpotent residue connection. The initial gauge $P$ intertwines the two cup residues by the horizontal equation at $h=b=0$. Starting with $I$, the radial recursion in §3 in the source framing and then transport in $u$ give $I$ plus strictly negative powers. This uses the absence of regular $z$ terms in the parameter matrices in flat coordinates.

Set $B=\pi_+(M D_*)$. Since $M$ and $M^{-1}$ preserve strictly negative series, $D_*=\pi_+(M^{-1} B)$. Equation (31) becomes
$$
           B=P+\mathcal K B,\qquad
           \mathcal K B=P\pi_+\big(P^{-1}M\,\pi_-(M^{-1}B)\big).      \tag{32}
$$
The negative projection **inside** this equation is essential. Successive differentiations of an unrestricted positive series could lose radius at every step.

Fix $R>2R_0$ in (29), with $R_0\ge1$. Use the Banach space of positive series with norm
$$
                 \|B\|_R=\sum_{k\ge0}\frac{\|B_k\|}{R^k k!},
$$
with sup norms of holomorphic functions on our polydisc. For $\|B\|_R\le1$ and $R\eta<1/2$, the coefficient at $-j$, $j\ge1$, of $\pi_-(M^{-1}B)$ is bounded by
$$
         C_7\sum_{l\ge0}\frac{\eta^{j+l}R^l l!}{(j+l)!}
                           \le 2C_7\eta^j/j!.
$$
After left multiplication by $M$ this is at most $2C_7^2(2\eta)^j/j!$. After $P^{-1}$ and $\pi_+$ the coefficient at $k\ge0$ is thus bounded by
$$
        2C_0 C_7^2 R_0^k k!
               \left((1-2R_0\eta)^{-k-1}-1\right).
$$
Dividing by $R^k k!$ and summing gives $O(\eta)$ by two geometric sums. Left multiplication by $P$ is bounded in this space. Thus $\|\mathcal K\|<1$ on a sufficiently small fixed polydisc. This proves convergence of (32).

Finally $\pi_+(M^{-1}B)$ has the required factorial bound, with $R$ enlarged. Indeed the same estimate including $j=0$ gives a constant times $R^k k!(1-R\eta)^{-k-1}$. All projections above agree with the formal equations by absolute convergence and the finite negative range at each parameter order. The result is therefore the prescribed formal $D_*$. Inversion as in §2 works uniformly after shrinking the polydisc to keep the constant term invertible.

## 5. Recovering $b$ and the multiplication

Take the gauge identity for $z\nabla$ in any coordinate $u_i$ or the direction $h\partial_h$ at **$z=0$**. It expresses the source multiplication matrix in the pulled-back connection as
$$
                  (D_*)_0^{-1}\,C_{\rm target}\,(D_*)_0 .
$$
All terms are now analytic. Apply to the source unit. The results are respectively $\partial_{u_i} b$ and $p^*c+h\partial_h b$ by (5.41), where $p:Y\to X$. These derivatives and $b(0,0)=0$ recover an analytic $b$ by integration, using divisibility by $h$ for the radial difference. The formal inverse Jacobian at zero is nonsingular, so the analytic inverse theorem gives the target parameters as analytic functions of $(h,b)$. Inverting the Jacobian in the multiplication formulas proves the required convergence of all source multiplications, and substitution gives (28). At small nonzero $h$ this includes variation of every divisor. The Fano estimate of §1 applied now to $Y$ propagates big convergence to all small logarithms.

### Varying the Novikov weights

All estimates hold uniformly for bounded $L$, since only §1 uses it in the target series, the initial matrices are independent of it, and the coordinate Jacobian at zero is fixed. In particular they hold on the whole unit torus of $\exp L$. For a coefficient of $z^k$ and fixed Taylor monomial $b^\nu$, the $h^d$ coefficient is a finite sum over horizontal degrees with $c\cdot\beta=d$. Integrating on that torus separates the free classes and gives the bound
$$
            C R^k k! A^{d+|\nu|}
$$
by Cauchy estimates in $h,b$. There are polynomially many possible lattice degrees at each $d$ by ampleness. This also gives normal convergence of the coefficient sums for $|Q^\beta|\le\epsilon^{c\cdot\beta}$ and sufficiently small bulk, using free degrees. The same argument applies to the target maps. On restoring exceptional weight $q$ near one on a fixed lift, the grading prescribes its exponent entry by entry, bounded in absolute value by $C'(1+d+k+|\nu|)$, since its degree is $2(r-1)>0$. These powers cost only an increase of the geometric constants. The formal identities therefore persist coefficientwise in $z$.

The factorial estimate allows a divergent series in $z$. It gives analytic parameters, including at the horizontal boundary, without asserting an analytic splitting of the Stokes data. Independent review of the factorization and its application to the graded completion is open.

## Consequence for semisimplicity

If both input germs are generically semisimple, so is the blowup germ. Indeed the determinant of the trace pairing of the product on either factor is analytic and nonzero somewhere in the connected small-parameter region of §1. The locus where it vanishes has empty interior. At fixed sufficiently small $h\ne0$, variation of each target bulk allows all coordinates independently. These neighborhoods of the shifted bulk are in the same connected region, by the bounded-set estimate of §1 and a segment to zero. The simultaneous nonvanishing locus is therefore dense. Apply the differential algebra isomorphism of [Iritani, §5.9](https://arxiv.org/pdf/2307.13555v3#page=62), now analytic. Tame points are dense there since the canonical coordinates vary independently on the semisimple locus.

## Check on the order of factors

[The exact test](factor.py) uses a two-dimensional nilpotent residue, noncommuting perturbations and a positive series with factorial growth. It computes both transports from the radial equations, checks their inverse identity, solves (32), and independently solves (31) by parameter order. All 140 retained nonzero matrix coefficients agree. The two truncations are by $h$ degree and by $3\deg_h+\deg_z$, both additive and nonnegative on the series tested. This checks the projections and multiplication order in a model, leaving the analytic estimates for mathematical review.
