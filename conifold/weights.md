# Periods at arbitrary positive real weights

The statements in the [period](period.md) and [growth](growth.md) notes admit a parameter version. We give two different proofs of the root limit. The first uses neither integrality nor a regular singularity theorem. The second gives the sharper powers, logarithms and concentration, even for transcendental weights.

## The coefficients

Fix a smooth complex Fano manifold of positive dimension $n$. Take $\tau\in H^2(X,\mathbb R)$ and $q=e^\tau$, with Laurent monomials $q^\beta=e^{\int_\beta\tau}$. A basis of the free integral divisor lattice gives torus coordinates. Torsion curve classes are summed for the same monomial. Set
$$
 a_0(q)=1,\qquad a_k(q)=\sum_{c_1\cdot\beta=k}p_\beta q^\beta,\qquad
 \widehat G_q(x)=\sum_{k\ge0}a_k(q)x^k,\qquad G_q(t)=\sum_{k\ge0}a_k(q)t^k/k!.
$$
The cycle formula gives nonnegative coefficients in each Laurent polynomial. For a fixed integral divisor $D$, both $M c_1+D$ and $M c_1-D$ are ample when $M$ is sufficiently large. Thus the exponents in each coordinate are $O(k)$. On any compact set in the complex torus, the absolute values are bounded by $C^k a_k(1)$. At positive real $q$ there is a reverse bound $C^{-k}a_k(1)$. The estimates in [the radius proof](radius.md) give
$$
 0<T(q)=\limsup a_k(q)^{1/k}<\infty.
$$

Use the even cohomology algebra, $A(q)=c_1\star_q$, $D_0|_{H^{2j}}=j$. The same regularized row recurrence and system hold:
$$
 b_0=[\mathrm{pt}],\quad b_{k+1}=b_k A(q)(I+D_0/(k+1))^{-1},
 \quad a_k=b_k 1,\qquad
 x B'(I-xA(q))=B(xA(q)-D_0),\quad B=\sum b_k x^k .
 \tag{1}
$$
This follows by replacing $S(1/t)$ with $S(\tau,1/t)$ in [the row calculation](radius.md#a-row-of-the-regularized-quantum-connection). The rank functional removes the divisor exponential, so the constant row is unchanged, and the divisor equation multiplies each degree by $q^\beta$. Alternatively (1) follows from the two flat equations of [GHIKLS §6.2](https://arxiv.org/pdf/2405.16979v4#page=29). The matrix $A(q)$ has Laurent polynomial entries over $\mathbb Q$ because only finitely many degrees contribute. These identities continue to complex weights. By the same Pringsheim argument,
$$
 T(q)\in\operatorname{Spec} A(q)
$$
for every positive $q$.

## First proof of the root limit

For a fixed $q$ put $C(k)=A(q)(I+D_0/(k+1))^{-1}$, viewed as a rational matrix in $k$. Set
$$
 p_0(k)=1_X,\qquad p_{j+1}(k)=C(k)p_j(k+1),
$$
so $b_k p_j(k)=a_{k+j}$. Choose the first $m$ independent columns up to the **first** dependence over $\mathbb C(k)$. Their span $W$ is stable under $v(k)\mapsto C(k)v(k+1)$ by that dependence, so it contains all later columns. Write $P(k)$ for the matrix of the first $m$ columns.

Choose the row minor $P_I$ whose nonzero determinant vanishes to smallest order at infinity. The columns are regular there. Then $Q=P P_I^{-1}$ is regular there too by Cramer's rule, with rows $I$ equal to the identity. Consequently
$$
 C(k)Q(k+1)=Q(k)M(k)
$$
where $M$ is just the rows $I$ of the left side, and $M(k)$ tends to a finite matrix. For all sufficiently large integers $k$ the row $v_k=b_k Q(k)$ obeys $v_{k+1}=v_k M(k)$. Since $b_kP(k)=v_k P_I(k)$, its norm is comparable to $\max_{0\le j<m}a_{k+j}$ up to polynomial factors in $k$, by rationality of $P_I$ and its inverse. In particular its limsup root is $T(q)$.

Here is the elementary matrix observation needed to turn this into a limit. If $v_{k+1}=v_k M_k$ with $M_k\to M_\infty$ and limsup root $L>0$, choose $0<c<L$ different from all moduli in the limiting spectrum. Split the row space into fast and slow generalized eigenspaces for right multiplication, above and below $c$. In adapted norms the minimum stretch on the fast space is $>c+\delta$ and the slow norm is $<c-\delta$ for some $\delta>0$, by Jordan scaling. The fast space must be nonempty, or the limsup would be below $c$. With the maximum norm on the sum, for large $k$ the cone where the fast norm is at least the slow norm is forward invariant, with norm increasing by a factor at least $c$ at each step there. This follows by bounding both perturbation components by $(\delta/2)\|v_k\|$. If the cone were never entered the slow norm would bound the total by a factor less than $c$ at every step, contradicting $L$. The sequence cannot hit zero. Therefore the liminf root is at least $c$, proving the limit as $c\uparrow L$.

It follows that the maximum of $a_i$ on every window of $m$ consecutive indices starting at $k$ has $k$th root tending to $T(q)$. To remove the window, write $r$ for the support gcd. For a fixed covering class $\gamma$ of degree $e$ the [gluing bound](gluing.md) gives
$$
 a_{k+e}(q)\ge q^\gamma [M_0(e+1)]^{-e}a_k(q)
$$
for $k>0$, where $M_0$ is the multiple used for the embedding. Every sufficiently large multiple of $r$ occurs. For $r\mid k$, use a window $[k-B-m+1,k-B]$ with $B$ beyond that threshold and shift a maximizing supported index up to $k$. Only finitely many supported shifts occur and the factors have positive minimum. This proves
$$
 \lim_{r\mid k,\ k\to\infty} a_k(q)^{1/k}=T(q). \tag{2}
$$
The [marked argument](index.md) identifies $r$ with the Fano index. The window argument gives (2) with the actual support gcd independently of that identification.

## Shape of the growth rate

The function $F(\tau)=\log T(e^\tau)$ is convex and globally Lipschitz in any fixed norm. Indeed $k^{-1}\log a_k(e^\tau)$ on supported degrees is convex by Hölder and has uniformly bounded gradient by the linear exponent bound. Taking the limit proves the assertion, with convergence locally uniform by equicontinuity. We have
$$
 F(\tau+s c_1)=F(\tau)+s .
$$
The function $T$ is a continuous selection of positive real roots of $\det(TI-A(q))$. On a connected open set where the distinct roots stay locally separated with fixed multiplicities it is real analytic by the square-free polynomial and the implicit function theorem. At a simple value its differential in the direction $D$ in logarithmic parameters is the eigenvalue of $D\star_q$ on the simple line. In fact the divisor flatness identity gives $\partial_D A=C+[C,\mu]$ for $C=D\star_q$, and pairing with the rank-one projector kills the commutator since $C$ commutes with the projector.

In particular at a differentiability point the distributions of $\beta/k$ with probabilities $p_\beta e^{\tau\cdot\beta}/a_k(q)$ concentrate exponentially outside each fixed neighborhood of $\nabla F(\tau)$ as $r\mid k\to\infty$. For one coordinate, the logarithm of the exponential moment at tilt $s$ divided by $k$ tends to $F(\tau+sD)-F(\tau)$ by (2). Apply Markov with small positive and negative tilts and then use finitely many coordinates. Every subgradient pairs to one with $c_1$ and belongs to the closed convex hull of normalized covering classes by the same linear support bounds.


## Why a power-log expansion persists at transcendental weights

The next argument uses the integrality in [the period note](period.md#denominators-from-finite-rotations). We spell out the passage from arithmetic to analytic weights. A value of a Laurent polynomial at arbitrary complex numbers need not be algebraic, so one cannot just call the specialized series a $G$-function.

**Claim.** For every complex torus point $q_0$, every analytically continued germ of $\widehat G_{q_0}$ near a nonzero finite singularity has a convergent power-log expansion with rational exponents, bounded below, and bounded logarithmic degree.

At algebraic torus points the series is a $G$-function. Indeed, all its coefficients lie in a fixed number field. Each conjugate is exponentially bounded by the Laurent exponent bound and the corresponding bound at $1$. Multiplication by an integer power $D^{Ck}$ clears the denominators of all terms through degree $k$: take $D$ clearing each weight and its inverse, use the linear exponent bound and use integral $p_\beta$. Holonomicity follows from (1). Thus the claim at algebraic points follows from the regular singularity and rational exponent theorem for $G$-functions, as in [the growth note](growth.md#leading-terms). See [Garoufalidis, §2.2](https://arxiv.org/pdf/0708.4354v3#page=5).

For the general case take the irreducible locus $Z$ of $q_0$ over $\overline{\mathbb Q}$, meaning the common zeros in the torus of the Laurent polynomials over $\overline{\mathbb Q}$ vanishing at $q_0$. Its defining ideal is prime and $q_0$ avoids every proper algebraic subvariety of $Z$ defined over $\overline{\mathbb Q}$. We can therefore shrink to any nonempty Zariski open subset over that field. In particular $Z$ is smooth at the chosen point. Take a small connected analytic coordinate ball $U$ in this smooth locus. Algebraic points are dense in $U$: project by suitable coordinate functions to a space of the same dimension with nonsingular differential, shrink the chart and lift algebraic points. The lifts are isolated zeros of algebraic equations over $\overline{\mathbb Q}$ and hence algebraic.

Make a scalar differential equation of positive order $m$ with coefficients in $\overline{\mathbb Q}(Z)(x)$ for the chosen series, using a linear dependence of the successive derivatives of the unit column under (1). No minimality is required. After clearing denominators take polynomial coefficients. Avoid the proper algebraic loci where the leading coefficient vanishes identically or its distinct roots change multiplicity. More explicitly, take its square-free part in the function field and exclude the zeros of its discriminant and the denominators in that calculation. This gives locally holomorphic labels for the roots, one of which is the singularity $\xi(q)$ in question. The coefficients of the original series are holomorphic in $q$ with uniform exponential bounds on compact sets. Continue from its disk to a small punctured disk in the moving coordinate $w=x-\xi(q)$ along a fixed path with a short moving end, missing all other singularities. After shrinking $U$, this gives joint holomorphy on the product of $U$ with the universal cover of $0<|w|<\delta$. This follows by analytic dependence for an ordinary linear equation along compact path segments. Any chosen continuation at $q_0$ can be treated this way by a small perturbation avoiding extra apparent singularities.

Write the equation locally, after a common power of $w$ is removed, as
$$
 \sum_{j=0}^m A_j(q,w)(w\partial_w)^j F=0,
 \qquad P_q(v)=\sum_j A_j(q,0)v^j\not\equiv0.
$$
Use the least order in $w$ among the coefficients in this Euler form. The orders, degree of $P_q$ and multiplicities of its distinct roots are locally fixed after shrinking. These quantities are computed over a finite algebraic extension of $\overline{\mathbb Q}(Z)$ adjoining $\xi$, so the same genericity assertion applies: for a nonzero algebraic function exclude the zeros and poles of its norm and the branch locus before choosing a label. The distinct indicial roots can therefore be labeled holomorphically on $U$. A constant indicial polynomial in $v$ would allow no nonzero local power-log solution at dense algebraic parameters, and hence cannot occur for this germ.

Each **nonconstant** holomorphic root function has real values only on a closed subset of empty interior, by the open mapping theorem. Outside the union of these finitely many subsets we still have a dense set of algebraic parameters in $U$. At any of these parameters, group the convergent $G$-function expansion of our germ by exponents modulo integers, combining equal powers. Each nonempty group starts at an exponent which is a root of $P_q$. To see this, insert its lowest power and highest logarithm there into the equation. Distinct groups cannot cancel since all coefficient shifts are integral. The starting exponents are rational. They must therefore come from the **constant rational** roots in our list. The logarithmic degree is less than $m$: a group of degree $j$ gives at least $j+1$ independent continuations by the triangular action of a turn on the logarithms. Groups of different phase separate by polynomials in local monodromy. All continuations solve the same order-$m$ equation.

Take a common denominator $L$ of the constant rational roots and a fixed lower integer bound $-M$ for these roots multiplied by $L$, with $M\ge0$. At the dense parameters just obtained, after $w=z^L$ the pullback has the form
$$
 \sum_{j=0}^{m-1} f_j(q,z)(\log z)^j,\qquad z^M f_j(q,z)\text{ holomorphic at }0.
$$
To extend the assertion, let $\Delta$ mean the difference after a full turn in $z$. The identity $\Delta^m F=0$ on the cover extends by continuity from the dense set. Thus $\Delta^{m-1} F/((2\pi i)^{m-1}(m-1)!)$ defines a single-valued holomorphic coefficient $f_{m-1}$ on the punctured disk, jointly with $q$. Subtract $f_{m-1}(\log z)^{m-1}$ and repeat downwards. At the dense points this recovers the given coefficients, so all Laurent coefficients below $-M$ vanish there. They depend holomorphically on $q$ by Cauchy's integral on a fixed small circle and thus vanish everywhere on $U$. This proves the claim at $q_0$.

This proof concerns the analytic continuations of the **scalar period**. It makes no assertion of regular singularity for every auxiliary differential equation used to annihilate it. In particular it avoids inferring that a nonminimal scalar equation is a $G$-operator just because one solution is a $G$-function.

## Second proof and concentration

Return to $q>0$. The claim gives exactly the local expansions at the circle of convergence used in [the growth note](growth.md). Its coefficient transfer, recurrence of unit phases, Poisson averaging and Vandermonde argument apply, with the weighted gluing estimate above. Thus there exist $\alpha\in\mathbb Q$, $b\in\mathbb Z_{\ge0}$ and $C>0$ depending on $q$, such that
$$
 G_q(t)\sim C e^{T(q)t} (T(q)t)^\alpha (\log (T(q)t))^b,\qquad
 a_k(q)\asymp T(q)^k k^\alpha (\log k)^b\quad(r\mid k,\ k\to\infty).
$$
In particular (2) follows again, as do the exponential concentration estimate of [Lu–Ke–Hu](https://arxiv.org/pdf/2605.16051v1#page=4) and the Gaussian limit there described in [the growth note](growth.md#poisson-averaging). Constants in these asymptotics are for fixed $q$. Uniform estimates through a change of spectral type would require a separate analysis.
