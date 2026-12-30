# Curve-class fluctuations and a test for a flat conifold value

30 December 2026. Proposed results for independent review. The analytic input is the [scalar pole calculation](residue.md) and its [normalization](lateral.md). The geometric inputs are the [cycle formula](period.md), the [attachment inequality](gluing.md) and the [marked sphere argument](index.md). We work with the small product of a smooth complex Fano manifold $X$ of dimension $n>0$.

Write $A=c_1\star_{e^\tau}$, $T=T(e^\tau)$ for the positive scalar inverse radius, and use *additive* real divisor parameters $\tau$. The assumption at the point under consideration is that **$T$ is an algebraically simple eigenvalue** of $A$ on even cohomology. There is no restriction on eigenvalues of larger real part or modulus. Write $P$ for the projector at $T$ and $g=(P1,1)$ for the Frobenius norm of the idempotent. In particular $g\ne0$.

## Statements

Include the zero class with $p_0=1$. For $t>0$ put a probability on the curve lattice by
$$
   \Pr_t(\beta)=\frac{p_\beta e^{\langle\tau,\beta\rangle}t^d}{d!\,G_\tau(t)},
            \qquad d=\langle c_1,\beta\rangle .
$$
Here $G$ is the ordinary scalar period. Use the free quotient of homology for the random vector, summing over torsion when appropriate. Derivatives below are in $\tau$.

1. The mean, covariance and Gaussian limit are
$$
 \begin{aligned}
  \mathbb E_t\beta &= t\,dT+\tfrac12 d\log|g|+O(t^{-1}),\\
  \operatorname{Cov}_t(\beta)&=t\,H+\tfrac12\nabla^2\log|g|+O(t^{-1}),
                     \qquad H=\nabla^2 T,\\
  \frac{\beta-t\,dT}{\sqrt t}&\ \Longrightarrow\ \mathcal N(0,H).
 \end{aligned}                                                     \tag{1}
$$
In particular $H$ is positive semidefinite. The anticanonical degree has mean $tT-n/2+O(1/t)$ and variance $tT+O(1/t)$. This statement uses the ensemble with the factorial, with all degrees present together.
2. $H(D,D)=0$ holds exactly when $T(\tau+sD)$ is **constant** for all sufficiently small $s$. The kernel is a rational subspace and can be recovered by a finite Laurent-polynomial test. On it the form $\nabla^2\log|g|$ is **positive definite**.
3. A flat direction forces a finite singularity. More precisely take a nonzero integral $D$ in the kernel and a covering class $\gamma$ with $D\cdot\gamma>0$, reversing $D$ if necessary. In the formula for $g$ continue the eigenvalue as the constant $T$, and put $z=e^s$ on the line $\tau+sD$. The resulting rational function $g(z)$ must have a pole at a real $z_*>1$. The characteristic polynomial has a repeated root at $T$ there. If $D$ has both signs on covering classes, there must also be a pole in $0<z<1$.
4. Consequently $H$ is positive definite if $T$ is simple everywhere on the positive real torus. More generally it suffices that the scalar inverse radius be real analytic everywhere and simple at the given point. Then $\nabla^2\log T$ has precisely the unavoidable kernel $\mathbb R c_1$.

Thus a degeneracy at a simple conifold requires more than vanishing curvature at one point. It requires an exact segment, and places restrictions on the norm of the idempotent along that segment.

## The scalar estimate in a complex neighborhood

Let $u$ vary near zero in the complexified divisor space. Shrink to a polydisc on which $T(u)$ denotes the simple analytic continuation of $T(0)=T$ at $\tau+u$. By [continuity](weights.md#shape-of-the-growth-rate) it is the scalar branch on the real slice. We claim, uniformly after shrinking, that
$$
     t^{n/2} G_{\tau+u}(t)e^{-tT(u)}
          = C(u)+O(1/t),\qquad C(0)>0,\qquad
      \frac{C(u)^2}{C(0)^2}=\frac{g(u)}{g(0)}.                    \tag{2}
$$
For the last ratio use the local constancy in [the lateral calculation](lateral.md) for real $u$, followed by holomorphic continuation. This uses no identification of the full residue with the Gamma class.

Here are details for uniformity in the first estimate. In the exterior of the disk of radius $T(\Re u)$ use the scalar series
$$
 \int_0^\infty e^{-\lambda t}t^{n/2}G_{\tau+u}(t)\,dt
 = \sum_{j\ge0}\frac{\Gamma(1+n/2+j)}{j!}\,
                         a_j(e^{\tau+u})\lambda^{-1-n/2-j}.
$$
The integral identity initially holds for $\Re\lambda>T(\Re u)$. The powers use the branch in the right half-plane. Absolute values of the Laurent coefficients are bounded by the real-weight terms. This gives local uniform convergence in the exterior with fixed slack by [the linear exponent bound](weights.md#the-coefficients), and uniform decay $O(|\lambda|^{-1-n/2})$ at infinity.

Choose a small disk around $T$ isolating the root. Continue the matrix transform along a fixed path from the right into this disk with the outer part a positive distance to the right of $T$ and away from all the eigenvalues at $u=0$. Use the exterior series for the scalar, so bypasses of other poles give the same germ. The local system (4)–(5) of [the pole calculation](residue.md#matrix-transform-and-local-form) gives a holomorphic coefficient $C(u)$ of $(\lambda-T(u))^{-1}$. After removing the pole the jump around $T(u)$ is holomorphic in the disk and uniformly bounded on a smaller disk. Indeed the difference is a homogeneous row with zero pole, to which the convergent recurrence there applies with uniform majorants. Entire contributions at the lower cutoff have no jump.

Choose $b>0$ small and shrink the parameter polydisc so that the portion of $|\lambda|\le T(\Re u)$ to the right of $\Re\lambda=T-b$ lies strictly inside that smaller disk. Cut horizontally to the left from $T(u)$ to the vertical line. The exterior series and the local continuation agree on their overlap in this half-plane by continuation from the right. To see the geometry, one can take the disk centered at $T$, choose $b$ much smaller than the square of its radius divided by $1+T$, and keep $|T(u)-T|\ll b$. The overlap is connected, with the part of the cut in the exterior, if any, excluded. Moving the inverse Laplace contour as in [the scalar proof](residue.md#scalar-asymptotics) now gives (2). The two sides of the cut contribute at most a constant times $e^{t\Re T(u)}/t$. The rest of the displaced contour costs $O(e^{(T-b)t})$. In particular the holomorphic remainder in (2) can be differentiated on any smaller polydisc by Cauchy's formula.

## A Gaussian limit and an exact degeneracy test

Take the logarithm of the ratio $G_{\tau+u}(t)/G_\tau(t)$ at the origin. This is the cumulant generating function of the random class. By (2) it equals
$$
 t(T(u)-T)+\log(C(u)/C(0))+O(t^{-1}).
$$
Differentiation gives the first two identities in (1). Using $u=iD/\sqrt t$ and canceling the linear term gives convergence of the centered characteristic functions to $\exp(-H(D,D)/2)$, proving the last identity. In the $c_1$ direction use $G_{\tau+s c_1}(t)=G_\tau(te^s)$ so $T(s c_1)=e^s T$ and $C(s c_1)=e^{-ns/2}C(0)$.

Suppose $H(D,D)=0$. If the analytic function $T(sD)$ has a first nonlinear term $a s^l$ then $l>2$. The variable
$$
                  Y_t=(D\cdot\beta-t\,dT(D))/t^{1/l}
$$
tends to zero in mean square by (1). Yet its characteristic function tends to $\exp(a(i v)^l)$ at each fixed frequency $v$, a contradiction. Thus $T(sD)=T+s\,dT(D)$ locally. An eigenvalue cannot be nonconstant affine in a log parameter. Indeed substituting this expression into
$$
     \det(\lambda I-A(e^{\tau+sD}))
                       =\sum_\alpha e^{s D\cdot\alpha} f_\alpha(\lambda)
$$
gives a finite sum of polynomials in $s$ times distinct real exponentials after collecting equal exponents. Each polynomial must vanish identically, by taking the largest exponent first as $s\to+\infty$. The exponent-zero group contains the unique monic top term in $\lambda$. This forces $dT(D)=0$, proving the equivalence in assertion 2.

For an exact kernel test, use the finitely many exponents of this determinant in the free curve lattice, **including zero**. All weights at the given $\tau$ have been absorbed into $f_\alpha$. For each partition of this finite list such that
$$
                     \sum_{\alpha\in B} f_\alpha(T)=0
                   \quad\text{for each part }B,
$$
take the linear subspace perpendicular to all within-part differences. Its directions preserve the constant eigenvalue, which remains the scalar branch locally by simplicity. Conversely every kernel vector gives such a partition by grouping equal exponents. The kernel is therefore a finite union of rational subspaces. Being a real vector space it is one of them. This procedure requires exact tests of the indicated coefficients. It is also possible simply to differentiate the simple algebraic root twice and compute its nullspace.

## A strict lower bound in the remaining directions

For clarity, the classes of covering maps generate the free homology lattice. To see this, in the [marked sphere proof](index.md) take *any* integral sphere class of strictly positive Chern number $a$ in place of the chosen class of number $r$. The same proof applies with $\mathcal O(a)$ in the splitting of the chosen smooth bundle. Keeping the relative homology computation in that proof before applying $c_1$ gives the class as a difference of the output and the sum of the inserted spheres, all constant or covering. Every class is spherical by simple connectivity. An arbitrary integral class is the difference of two of positive Chern number by adding a large multiple of one fixed covering class. This argument also works before killing torsion.

For $D$ in the kernel the laws of $D\cdot\beta$ converge to a law $\nu$. Its moment generating function near zero is
$$
              M(s)=C(sD)/C(0),\qquad M(s)^2=g(sD)/g(0).           \tag{3}
$$
Indeed (2) gives uniform exponential moments for small real $s$ of both signs. These imply tightness and passage to the limit for smaller $s$ on every weakly converging subsequence. Uniqueness of a law with a given moment generating function near zero proves convergence, also of moments.

Choose a covering class $\gamma$ of degree $c$ with $h=D\cdot\gamma>0$ after orienting $D\ne0$. Write $m$ for the embedding multiple in [the attachment estimate](gluing.md). For any covering class $\beta$,
$$
  \Pr_t(\beta+\gamma)
     \ge e^{\tau\cdot\gamma}
             \left(\frac{t}{m(d+c)}\right)^c \Pr_t(\beta).
$$
Use the estimate on $0<d\le (T+\delta)t$ with fixed $\delta>0$, sum against a bounded continuous nonnegative test function of $D\cdot(\beta+\gamma)$, and pass to the limit. The restriction costs vanishing probability by (1). Addition is injective, also if we first sum over the classes with torsion. Letting $\delta$ decrease to zero gives, as measures,
$$
       \nu\ \ge\ b\,(\operatorname{translation}_h)_*\nu,\qquad
       b=e^{\tau\cdot\gamma}(mT)^{-c}>0.                           \tag{4}
$$
Thus $b<1$ since a probability cannot be invariant under a nonzero translation. The variance of $\nu$ is at least $b h^2/(1-b)$ by applying (4) to the squared distance from its mean. It equals $\tfrac12\nabla^2\log|g|(D,D)$ by (3). This proves the strict assertion in 2.

## Where another root must meet the scalar branch

Now $D$ is integral. On the one-parameter subgroup the entries of $A$ are Laurent polynomials in $z=e^s$. The norm $g(z)$ is rational by the adjugate formula at the constant root $T$. It can only have a pole on $\mathbb C^*$ at a multiple root of the characteristic polynomial at $T$.

The limiting law is carried by integers. By (4) any positive atom gives a tail bounded below along a positive arithmetic progression with ratio $b$. Thus the series for $M(\log z)$ over the nonnegative integers has a finite radius $R$, with
$$
                      1<R\le b^{-1/h}.
$$
The negative part is holomorphic in a neighborhood of the real interval $[1,R]$. By Pringsheim the sum cannot be holomorphic at $R$. Its square is the rational function $g(z)/g(1)$ by (3), with the argument now multiplicative. The sum is bounded below by a positive constant as $z\uparrow R$, by any single atom. If the rational function were regular there, it would have a strictly positive finite limit and hence a local holomorphic square root agreeing with the series on the interval. Therefore it has a pole, as claimed. Reversing $D$ gives the second statement. This test concerns the continuation of the **constant** root, even if it has ceased to be the scalar branch before $R$.

Finally, if the scalar inverse radius is real analytic everywhere, a local constant segment continues on its full real line. This is impossible for nonzero $D$. Indeed $j\gamma$ is a covering class for each $j\ge1$ by precomposition and $p_{j\gamma}\ge1$ by [integrality](period.md). Thus $T(\tau+sD)\ge \exp((\tau+sD)\cdot\gamma/c)$, unbounded for $s\to+\infty$. Everywhere-simple $T$ is real analytic by the implicit function theorem. For $F=\log T$, use
$$
        \nabla^2 F(D,D)=T^{-1}H(D-dF(D)c_1,D-dF(D)c_1)
$$
from homogeneity. This proves 4. The argument leaves open whether a flat direction can actually occur at a simple value when analyticity fails elsewhere.

## A two-variable check with a larger positive eigenvalue

Use the [same projective bundle and frame as the Laplace test](residue-test.md). Write the two weights as $q_1,q_2$. The scalar period is the sum over $k,j\ge0$ of
$$
       \frac{a^k b^j}{k!^3(2k+j)!\,j!},\qquad
            a=q_1 q_2^2 t^5,\quad b=q_2 t^2 .
$$
Indeed these are the nonnegative toric degrees $k,k,k,2k+j,j$ in the hypergeometric formula. The class coordinates are $k,2k+j$.

Put $c=q_2/q_1^2$. The six branches are indexed by roots of $r^5(2+r)=c$ with $x=q_1 r^2$ and $y=q_1 r^2(2+r)$. The positive root gives
$$
          T=q_1r^2(5+2r),\qquad
          g=\frac1{2q_1^3 r^6(5+3r)} .
$$
For the norm use interpolation modulo $Q(r)=r^5(2+r)-c$. In the frame $1,x,y,x^2,xy,x^2y$ the trace against the unit selects the last coefficient by the homogeneous grading of the quantum product. Here $x^2y=q_1^3 c r$ and the first five span $1,r^2,r^3,r^4,r^5$. The coefficient of the linear term of the Lagrange idempotent at $r$ is $c/(r^2 Q'(r))$, as required. In additive coordinates the derivatives of $r$ are $-2f,f$ with $f=r(2+r)/(2(5+3r))$. These give the five entries of the mean and covariance predictions directly.

Run [fluctuations.py](fluctuations.py) with python-flint. It takes $q_1=1$, $r=1/2,3/4$ and checks that each spectrum has a larger real value than $T$. Independently of the spectral calculation, it sums the period, the two first and the three second moments over $0\le k,j<N=10t+72$ with interval arithmetic. Every omitted term has $k+j\ge N$, and each moment multiplier is at most $27\cdot 2^{k+j}$. Use $(2k+j)!\ge k!^2 j!$ and bound the remaining tail by the full sum with $a,b$ replaced by $4a,4b$ times $27\cdot 2^{-N}$. The product of exponential series, retaining just equal-index terms in each group, gives the upper bound
$$
                27\cdot 2^{-N}\exp(5(4a)^{1/5}+2\sqrt{4b}).
$$
The [transcript](fluctuations.log) gives the ceiling of $10^7$ times each maximum absolute error in (1) after the constant term. All eight pairs of bounds include these tails. This tests the amplitude corrections in a regime where the largest real eigenvalue would give the wrong leading term.
