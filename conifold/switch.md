# A change at a double root must change the slope

30 December 2026. Proposed result for independent review. Keep the assumptions of [the double-root argument](double.md), in particular $H^{\rm odd}=0$. Write $T(s)$ for the scalar inverse radius on a real divisor line and suppose that $T(s)=T$ is constant and simple immediately to the left of $0$, with multiplicity two at $0$.

**Claim.** Either $T(s)=T$ to the right as well, or its right derivative is strictly positive. In the second case the two summands are split, both have positive scalar pole coefficients at the crossing, and the limiting distribution of $D\cdot\beta/t$ there has two atoms at the two slopes.

**Consequence.** Suppose the scalar inverse radius is everywhere differentiable on the real divisor space and its multiplicity is never greater than two. Then at every point where it is simple its Hessian is positive definite and the Hessian of its logarithm has kernel exactly $\mathbb R c_1(X)$. One can also use just these hypotheses along the candidate lines from [the kernel test](fluctuations.md#a-gaussian-limit-and-an-exact-degeneracy-test). No gap to other eigenvalues in real part is required.

Indeed a nonzero null vector would give a constant segment. The characteristic polynomial at that constant value vanishes identically along the line, with derivative in the spectral variable nonzero at the starting point. This derivative has only finitely many zeros on each compact subinterval. By continuity the scalar branch stays constant until such a meeting. At each meeting differentiability and the claim force continuation as the same constant, simple again for small nonzero distance. This contradicts the lower bound from multiples of a covering class in [the fluctuation argument](fluctuations.md#where-another-root-must-meet-the-scalar-branch).

## The two pole coefficients

By [the double-root obstruction](double.md) the factors are split. Let $P_1,P_2$ be their analytic projectors, $\lambda_1=T$ and $\lambda_2=T+\Delta(s)$. They are real on the real line since the isolated root and its complementary root in this group are real and simple for small $s\ne0$. The projectors extend analytically by lifting the two idempotents. The gap $\Delta$ has some finite order $m\ge1$ at zero. If the scalar branch switches to $\lambda_2$, convexity gives $\Delta(s)>0$ on the right. The branch cannot switch more than once in this neighborhood.

The compression of $\mu$ to $P_1+P_2$ vanishes at the crossing. Indeed each diagonal entry vanishes by skew-adjointness, and for the off-diagonal entries use (4) of [the double-root argument](double.md#1-the-two-dimensional-algebra-near-the-endpoint). The two idempotents lift also over the full formal germ by the implicit function theorem on their factor. Differentiating the eigenvalue identities at the scalar matrix yields zero off-diagonal entries for every derivative of $C_E$ compressed to the group. Taking the derivative along one idempotent in (4) gives the assertion. In particular
$$
             \|P_i\mu P_j\|\le K |s|,\qquad i\ne j\in\{1,2\}.
$$

Use the same cutoff transform row $L(\lambda,s)$ as in [§3](double.md#3-two-estimates-on-the-same-derivative), with the rank functional and continued from the right. Near the crossing put
$$
       U_i=(\lambda-\lambda_i)L P_i,\qquad
       V=L(1-P_1-P_2).
$$
At $s=0$ the residue of the equation for $L$ acts by $(\mu-I)(P_1+P_2)$, with square its negative. Thus $U_i$ have limits there, denoted by $A_i$, and $V=O(1+|\log|\lambda-T||)$ on the branch from the right. This follows by the same radial estimate as [the simple-pole calculation](residue.md#matrix-transform-and-local-form), which uses this residue identity and applies also in rank two.

Here are two continuity facts we will need for real $s$ tending to zero.

* At the **larger** of $\lambda_i(s)$, the pole row for that index tends to $A_i$.
* For $\lambda=T+w$ with $w>0$, $|\Delta(s)|\le w/2$ and $|s|=O(w^{1/m})$, both $U_i\to A_i$ and $w V\to0$.

To prove them, start a fixed small distance to the right of the larger root, using a fixed continuation from infinity above any intervening eigenvalues. For the scalar this agrees with the exterior series, because the path outside the small disk can be taken with real part uniformly greater than $T(s)$. On the real segment to the right of the larger root set $x=\lambda-\max(\lambda_1,\lambda_2)$, $d=|\Delta|$. Use subscripts $+,-$ for the larger and smaller roots in the following bounds, where primes denote $\lambda$ derivatives. Projecting the row equation and using $P_i\mu P_i=0$ gives
$$
 \begin{aligned}
 \|U_+'\| &\le K(1+\|V\|+|s|\|U_-\|/(x+d)),\\
 \|U_-'\| &\le K(1+\|V\|+|s|\|U_+\|/x),\\
 \|V'\| &\le K(1+\|V\|+\|U_+\|/x+\|U_-\|/(x+d)).
 \end{aligned}                                                     \tag{9}
$$
All constants may be fixed on a sufficiently small disk since the other block resolvent is bounded.

For detail, first integrate from a fixed small $b$ down to $x\ge d$. Let $M$ bound the two $U$ norms on a truncated interval $[x,b]$. Gronwall on the last inequality gives $\|V(y)\|\le K_1(1+\|V(b)\|+M\log(b/y))$ there. In the first two inequalities the coefficients of $M$ after integration are at most $K_2(b+|s|\log(b/d))$. Choose $b$ small and then $s$ small, using $d\asymp |s|^m$, to absorb this term. Thus $M$ stays bounded independently of $s$ and $V$ is uniformly at most logarithmic. Comparison first at fixed small $x$ and then down to $d$ gives both limits for $x\to0$, $x\ge d$. Indeed the remaining variation below a fixed $\epsilon$ is bounded by $K_3(\epsilon(1+|\log\epsilon|)+|s|\log(b/d))$. This proves the second fact.

On $0<x<d$ let $M_+$ bound $U_+$ on a truncated interval with upper end $d$. Gronwall for $(V,U_-)$ in (9) now costs only a fixed factor since $\int_0^d(1+1/(x+d))\,dx$ is bounded. The resulting bound is
$$
 \|V(x)\|+\|U_-(x)\|\le K_4(1+|\log d|+M_+\log(d/x)).
$$
Integration for $U_+$ costs at most $K_5(d+|s|)(1+|\log d|+M_+)$. This absorbs $M_+$ and tends to zero, proving the first fact. In particular these arguments do not assume that the smaller simple-pole expansion is uniform through the meeting.

## No higher-order switch

Suppose the scalar branch switches on the right, so $\Delta(s)=a s^m+O(s^{m+1})$ with $a>0$. Let $\sigma_i=A_i1$. For $s>0$ the larger simple pole contributes the positive scalar amplitude on branch 2. By (2) of [the fluctuation argument](fluctuations.md#the-scalar-estimate-in-a-complex-neighborhood), the square of that amplitude is a constant nonzero multiple of the idempotent norm on this interval. The norm has a nonzero finite limit. The first continuity fact therefore gives $\sigma_2>0$.

If $m$ were even, the second value would also be larger on the left. There the scalar transform is holomorphic at this value, by the radius of its exterior series. Its pole coefficient must be zero, contradicting the same continuity fact from the left. Thus $m$ is odd. The first value is larger on the left and the argument for the second on the right gives $\sigma_1>0$ as well.

For small $w>0$ define a probability by weighting classes and times $t\ge1$ proportionally to
$$
         e^{-(T+w)t}t^{n/2} p_\beta e^{\tau_*\cdot\beta}
                                      t^{c_1(X)\cdot\beta}/(c_1(X)\cdot\beta)!\,dt .
$$
Take $s=r w^{1/m}$ for small fixed real $r$. Then $|\Delta(s)|<w/2$. The moment generating function at $r$ of $w^{1/m}D\cdot\beta$ is exactly
$$
       \frac{L(T+w,s)1}{L(T+w,0)1}
            \ \longrightarrow\
       \frac{\sigma_1+\sigma_2/(1-a r^m)}{\sigma_1+\sigma_2} .
$$
This is the second continuity fact. Both scalar integrals converge at these parameters. The bounds for both signs of $r$ imply tightness and convergence of moments on a smaller interval, as in the proof of (3) in [the fluctuation argument](fluctuations.md#a-strict-lower-bound-in-the-remaining-directions). If $m>2$, the displayed limit has zero second derivative at zero and is nonconstant. This is impossible for the moment generating function of a probability. We obtain $m=1$, proving the slope assertion.

## The two atoms at fixed time

With $s=0$ the scalar inverse Laplace calculation gives
$$
        t^{n/2}e^{-Tt}G_{\tau_*}(t)\longrightarrow \sigma_1+\sigma_2 .
$$
For each fixed $k\ge1$ the $k$th derivative of the inverse calibration in the parameter direction has top term $t^k M(t) C_D^k$ by the parameter equation. All other terms are $t^j M(t)$ times fixed matrices with $j<k$. Take the rank row and apply to the unit. The cutoff transform of the result thus has top term $(-1)^k\partial_\lambda^k L\, C_D^k1$. The local polar expansion gives
$$
    k!\frac{\sigma_1\lambda_1'(0)^k+\sigma_2\lambda_2'(0)^k}{(\lambda-T)^{k+1}}
      + O\!\left(|\lambda-T|^{-k}(1+|\log|\lambda-T||)\right).
$$
Indeed $C_D$ acts on each factor by the indicated derivative, by (4) away from zero and continuity. Differentiate the expansion in the spectral variable by Cauchy's estimate on disks of radius proportional to $|\lambda-T|$ on bounded angular branches. The same estimate also holds for the full scalar transform since the lower cutoff term is entire.

For clarity, the differentiated scalar exterior series still converges for $|\lambda|>T$ as $|D\cdot\beta|=O(c_1(X)\cdot\beta)$ on nonzero classes. Move the inverse contour as in [the scalar argument](residue.md#scalar-asymptotics). For the remainder use a circle of radius $1/t$ about $T$ and both sides of the negative horizontal slit outside this circle. The integral is $O(e^{Tt} t^{k-1}(1+\log t))$ by scaling $\lambda-T$ by $t$. Dividing by the scalar period and by $t^k$ gives convergence of the moments of $D\cdot\beta/t$ to those of
$$
           \frac{\sigma_1}{\sigma_1+\sigma_2}\,\delta_0+
           \frac{\sigma_2}{\sigma_1+\sigma_2}\,\delta_a .
$$
The second moment gives tightness, and higher even moments allow passage to all moments along subsequences. The two-atom law is determined already by the vanishing expectation of $x^2(x-a)^2$ together with its mean. This proves the fixed-time statement.

These estimates give an obstruction to degeneracy of the Hessian. They do not exclude transverse switches in general. The use of the genus-one relation in the nonsplit case is the reason for the even-cohomology restriction here.
