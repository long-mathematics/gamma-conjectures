# Transferring the real chamber and the exceptional sheaf

Use the setup of [the divisor spectrum](base.md). Suppose now that $N$ is the Fano index of the base $Y$, and that $Y$ satisfies Property $\mathcal O$ and Gamma I at the small point. Set
$$
 \rho=\operatorname{spr}(H\star_0\text{ on }Y),\qquad
 c=q_2/q_1^{B/h},\qquad c'=c/\rho^{NB/h}
$$
with positive $q_i$ and real logarithms. In spectral formulas we divide the eigenvalues by $q_1^{1/h}$. Use the notation $M,T$ for the [projective-space functions](envelope.md) evaluated at $c'$, multiplied by $\rho^{N/h}$. Thus $T=h x_++B y_+$ comes from (9) with $q_1=1$, $q_2=c$ and $\nu=\rho$. Use the winners at $c'$.

## Claims

* The region of the real slice giving SR and the Gamma line is a single interval $c>c_0$. Below it any principal class has rank zero. There is a separate threshold $c_R\ge c_0$ for the conifold orbit to be the entire simple peripheral spectrum. The comparison uses all base eigenvalues in (9), and the threshold values need not be the projective-space ones after rescaling.
* $c_R>0$, and $c_0>0$ for $m\ge2$. For $m=1$, $c_0>0$ exactly when some nonzero orbit on the base admits a root with positive real part of
$$
    x^h=\nu^N\prod_{j>0}(-a_j)^{a_j b_j}. \tag{14}
$$
* The sharp phase bound, the sign test (4) and the principal formula (5) hold on this bundle, with the same rescaling of heights and the same $F_k$ formed over $Y$. In particular when the positive-degree multiplicities are even, $c_R=c_0$ and one obtains all the real chambers, their principal sheaves and the failure of SR at changes. On this slice the discrete ratio test in [the coefficient calculation](slice.md) also holds in this even case, with the same sharp threshold.

These assertions use only the base hypotheses specified above. For example one may take a rational homogeneous base $G/P$ for simple $G$, with the line bundle of index polarization and $N>\sum a_j b_j$, using [Cheong–Li](https://arxiv.org/pdf/1412.2475v5) and [Chow, Theorem 1.3](https://arxiv.org/pdf/2501.13221v3#page=2). No collection on the base is required.

## Spectrum and crossings

The only orbit with $|\nu|=\rho$ is the positive orbit and $m_\rho=1$. The corresponding system is the one in [the sharp bound](envelope.md) after dividing $x,y$ by $\rho^{N/h}$ and replacing $c$ by $c'$. At other phases keep $|q_1|=1, |q_2|=c$. For nonzero $\nu$, before rescaling, the maximum modulus over phases on this branch system is the maximum of
$$
 \Phi_{|\nu|}(s,r)=\Phi(s,r)+Ns\log|\nu|. \tag{15}
$$
This follows either by the rescaling just used or by direct differentiation. It increases strictly with $|\nu|$ since every maximum is at $s>0$. The zero group has modulus $Bc^{1/B}<T$. Hence only the positive orbit can give a point on the circle of radius $M$, with exactly the sign conditions of (4).

At positive $q$ the [crossing argument](split.md#crossing-the-conifold-value) with $T$ uses only the second equation of (9), common to all systems. Equality in the derivative test at a tie forces a common rotation of $(x_+,y_+)$, implying $|\nu|=\rho$ by the first equation. Therefore it is one of the excluded simple rotations. The derivative of every other competing branch at a tie is strictly smaller for both comparisons. Large $c$ is covered by the phase bound. The positive orbit gives the claimed initial signs for modulus and, for $m\ge2$, for real parts. When $m=1$, only the branches tending to nonzero $x$ at $v=0$ can require an additional test, as follows.

For a branch with $v\to a_m>0$ one has $|u|=O(c^{a_m/(h+B a_m)})$. For $|\nu|<\rho$ the leading absolute coefficient is strictly smaller than that of $T$ since it is proportional to $|\nu|^{N/(h+B a_m)}$. For $\nu=\rho$ an equality of leading real parts requires a positive leading $x$. In the rescaled variables of [the end analysis](split.md#crossing-the-conifold-value), put $a=a_m$, $l=h+Ba$, $\delta=c^{h/(b_m l)}$, $x=c^{a/l}w$, $v=a+\delta z$. At $\delta=0$, the possible $z$ at fixed positive $w$ are rotations of the positive solution. By (3), or direct expansion,
$$
 \frac{u}{c^{a/l}}=l w(0)+b_m w(0)z(0)\delta+O(\delta^2).
$$
Indeed the logarithmic derivative of $w^l$ from $v^{ -a b_0}$ gives $l w'(0)=-b_0 w(0)z(0)$. Thus only the positive branch leads in real part near zero. Branches at $v=0$ have $u=h x(0)+O(c^{1/b_0})$, where $x(0)$ satisfies (14). Since $1/b_0>a/(h+Ba)$, a zero limiting real part is insufficient. This proves the initial test and the assertions about spectral thresholds.

## Base coefficients in the bundle series

Let $d_Y=\dim Y$ and use
$$
 J_Y(t)=t^{NH}\sum_{d\ge0} a_d t^{Nd}.
$$
The [coefficient theorem](../discrete/limit.md) and its [contour derivation](../discrete/contour.md) give, for a nonzero constant $C_Y$,
$$
 a_d=\frac{(N\rho)^{Nd}}{(Nd)!}
 (d/\rho)^{-d_Y/2-NH}
 \left(C_Y\widehat\Gamma_Y+O(d^{-1})\right). \tag{16}
$$
It is important to use the vector statement before quotienting by the anticanonical class. Here $Nd$ runs through all multiples of the actual base index.

Equation (11) of [the module proof](base.md) at $z=1$ gives, with pullbacks implicit,
$$
 J_X(t)=e^\tau t^{hH+B\xi}
 \prod_j\Gamma(1+Z_j)^{b_j}
 \sum_{d,e\ge0} q_1^d q_2^e t^{hd+Be}
 \frac{a_d}{\prod_j\Gamma(1+e-a_jd+Z_j)^{b_j}} .
$$
Normalize $|q_1|=1$ and $|q_2|=c$. Reflect negative indices as in [the series proof](envelope.md#series-and-phase-cancellation). Formula (16) gives the exponential weight $e^{t\Phi_\rho(s,r)}$ at $(s,r)=(d/t,e/t)$, up to polynomial factors, with the same coercive bound at infinity. Indeed the factorial and $(N\rho)^{Nd}$ yield $-Nf(s)+Ns\log\rho$ after removing the $\log t$ terms. The formula also supplies a global bound by a fixed power of $1+d+e+t$ times that exponential, treating $d=0$ separately. This proves convergence and the same localization at the winners. For the rank term use just $e\ge a_m d$. Its exponential upper bound is $T$ since (15) on this cone has a strictly concave maximum at the positive point.

On a compact interior neighborhood of a winner the scalar prefactor, excluding $C_Y$, the lattice sign, the fixed sign $(-1)^{D_k}$ and the exterior cohomology, is
$$
 t^{-(d_Y+B+1)/2}
 \frac{(s/\rho)^{-d_Y/2}}{\sqrt{2\pi N s}}
 (2\pi)^{D_k-B/2}\prod_j|r-a_js|^{-b_j/2}. \tag{17}
$$
This is strictly positive for the real variables. The nilpotent powers of $t$ cancel. In addition to $\widehat\Gamma_Y$, the relative Gamma product and the fixed sine factors, the remaining limiting factor is
$$
 e^\tau (s/\rho)^{-NH}\prod_j|r-a_js|^{-b_j Z_j}.
$$
At the saddle it is $e^{i\operatorname{Im}\tau}$ by stationarity of (15). By the relative Euler sequence the two Gamma factors multiply to $\widehat\Gamma_X$. The same Gaussian sum and lattice translation as in [the split case](envelope.md#series-and-phase-cancellation) now give (5) whenever there is exactly one match at $\zeta=1$. Indeed the two-dimensional sum supplies $t$ in (17), leaving $t^{-\dim X/2}$. The Koszul computation applies unchanged. In the self-Ext argument the negative line bundles on the base have degrees $-N<j<0$ in units of $H$. They are acyclic by Kodaira vanishing applied to $K_Y\otimes\mathcal O((N+j)H)$ and negativity in degree zero.

For large real $c$ this proves the Gamma line. It persists on the full connected interval of SR for the positive point by [Hu–Ke–Li–Su, Lemma 3.6 and the proof of Theorem 3.7](https://arxiv.org/pdf/2606.07418v1#page=14). For smaller $c$ below the first threshold a principal value, if present, has real part larger than $T$. The rank bound on the series then forces rank zero by [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30).

## Primitive rows

For even $b_j$ at positive degrees, the lattice calculation on $hd+Be=\ell$ uses (17) instead of the projective-space prefactor. Each winning interval still has a positive amplitude times the same common nonzero $C_Y$, and every character is trivial. The scalar denominator has the last solution with the same common factor. The exponent of $t$ in (17) is $-(\dim X+2)/2$ as required. The Fano index of $X$ is $\gcd(h,B)$ by the Picard splitting and the primitivity of $H$.

To detect a nonconifold winner of smallest positive omitted multiplicity $D$, substitute $\xi=-hH/B$, project to codimension $D$ and pair with $H^{d_Y-D}$ on $Y$, dividing by $\int_YH^{d_Y}$. This is well defined on the projective bundle ring in the indicated degree since $D<B$. Also $D\le N-1\le d_Y$ since $\chi(Y,\mathcal O_Y(jH))$ has the $N-1$ distinct roots $-N<j<0$ just used and is nonzero at zero. The functional kills multiplication by $c_1(X)$ and takes the same nonzero value on the leading omitted product as before. The [discrete conclusions](slice.md#consequences-for-gamma-i) follow, including divergence for $c<c_R$ and a wrong limit at the wall.

## Example over an ordinary Grassmannian

At $q_1=q_2=1$ take
$$
 Y=\operatorname{Gr}(2,5),\qquad X=\mathbb P_Y(\mathcal O\oplus\mathcal O(2H)^2),
$$
where $H$ is the Plücker class. Thus $N=5$, $h=1$, $B=3$ and $\dim X=8$. By [GGI, §§6.2 and 6.7](https://arxiv.org/pdf/1404.6407v4#page=42) one has $\rho=2\cos(\pi/5)$ and the required base hypotheses. Write $b=\rho^5=(11+5\sqrt5)/2$, so $11<b<12$.

For the conifold point write $z=y_+-2x_+>0$. The equations give $x_+=bz^4$ and $z^3+2bz^6=1$, hence $z<1$ and $x_+<b^{1/3}/2^{2/3}<2$. Thus $T=7x_++3z<17$. But on the edge $r=0$ the weight (15) has value $16b>176$ at $s=16b$. Its maximum is strictly greater still. Only two intervals are possible, so the first wins uniquely. With index one this gives a positive simple eigenvalue strictly dominating all others in modulus. The principal line is
$$
 [\,\widehat\Gamma_X\operatorname{Ch}(i_*\mathcal O_Y(-2H))\,]
$$
for the section of trivial quotients $i:Y\hookrightarrow X$. Indeed $\xi$ restricts to zero there. In this example Property $\mathcal O$ holds, ordinary Gamma I fails for rank reasons and the degree-four primitive functional has a discrete ratio with exponential rate $M/T>10$.
