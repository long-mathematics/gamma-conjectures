# The change at codimension three

Keep the [blowup notation](README.md), now with connected smooth center of codimension $r\ge3$, and assume both varieties Fano. Set $m=r-1$, $L_\epsilon=p^*(L+c\log\epsilon)$. Equivalently use $p^*L+m E\log\epsilon$, with exceptional curve weight $\epsilon^{-m}$. Write $U_X=c\star_{\exp L}$. All statements concern the given logarithmic lift and sufficiently small positive $\epsilon$.

**Proposed results.**

* For $r=3$, suppose $U_X$ has a simple strictly rightmost eigenvalue $T$, and the eigenvalues on $Y$ approaching the two points $\pm2i$ have real parts separated below the continuation of this leader by at least $a\epsilon$ for some $a>0$. Then the principal index transfers by pullback exactly as in [codimension two](README.md). In particular this holds whenever $\Re T>0$ and $\det N_{Z/X}$ has strictly positive degree on every nonconstant rational curve in $Z$. A point center satisfies this condition. If $X$ has index at least two the positivity of $\Re T$ follows from the simple rightmost hypothesis by the rotation symmetry of the graded small product.
* For $r\ge4$, whenever the principal index on $Y$ exists it **cannot** lie in $p^*H(X)$ in the Gamma framing. In particular this degeneration cannot supply the Gamma line in Question 6.12. This conclusion is uniform for $L$ in a compact set. It leaves other regions of parameters open.

Here a continued leader means the simple eigenvalue coming from the base group by (11) below. No analyticity of the full formal decomposition and no semisimplicity of the complementary groups is assumed. We include the proof for review.

## Spectral groups

Take the same variable $h$ as before. At $h=0$ the small Euler matrix $A(0)$ on $Y$ has one group at zero of dimension $\dim H(X)$, and one of dimension $\dim H(Z)$ at each of the numbers
$$
                 \alpha=-m\lambda,\qquad (-\lambda)^m=-1 .
$$
This is [Iritani, Remark 5.21](https://arxiv.org/pdf/2307.13555v3#page=62). It also follows from (7) in the [vertical argument](integral.md). The exceptional part of $E\star$ shifts the powers and closes the cycle with sign $(-1)^r$ to leading order. To see this, give $p^*H^{2k}(X)$ degree $k$ and each $J_\ell H^{2k}(Z)$ degree $k$. The pullback-to-exceptional map can preserve this degree, the reverse map raises it, and the exceptional diagonal action is the indicated cycle. The pullback $p^*c$ raises degree.

The base group has the following spectrum as a multiset at $h=\epsilon$:
$$
             \epsilon\,\operatorname{Spec}(U_X+\sigma I+O(\epsilon)). \tag{11}
$$
Indeed the [finite truncation proof](README.md#finite-truncation-of-the-formal-comparison) up to (2) applies without change. The first component of Theorem 5.18 still starts on pullbacks with the identity and has negative powers of $q$ in the other terms at horizontal degree zero. Now $\deg q=2m$, which only improves the gain in the rescaled initial value. In particular $\tau(0)$ starts in codimension $r$ and $\sigma$ remains the coefficient of $h$ in the unit component. On $Y$ the class $c_1(Y)=p^*c-mE$ is used throughout.

## Why codimension four and higher are different

If $m\ge3$ the largest real part among the extra points is $m\cos(\pi/m)>0$. Fix a cut $b>0$ strictly below it and distinct from all limiting real parts. The index space of columns $O(e^{-bt})$ is constant for small positive $h$ by the transport argument. It is also constant on a bounded convex neighborhood of any given compact set of $L$ once $h$ is small enough, since the gap persists uniformly by polynomial dependence.

If a nonzero pullback index belonged to this space then its log-free boundary column would belong to the corresponding cut at $h=0$. This follows by the same holomorphic annihilator argument as in [the first comparison](README.md#the-two-scales). But that column equals
$$
 (2\pi)^{-\dim X/2} t^{\mu_Y}
      \left[V(t)\,p^*(e^{-L-c\log t}\widehat\Gamma_X w)\right].
$$
By [(6)](integral.md) the multiplier $V(t)$ tends to one. All other factors after pullback have inverses of at most polynomial growth in $t$ and $\log t$, and pullback is injective. Exponential decay is impossible. Every principal index would belong to this positive cut, proving the second assertion.

## Two tilted rays for codimension three

At $m=2$ the two additional groups have limiting values $\alpha=\pm 2i$, so a fixed gap on the positive ray is unavailable. Choose $0<\theta<\pi/2$. For each sign of $\theta$ use the inverse ray in direction $e^{\pm i\theta}$. Real parts of projected values at the limit are $0,\pm2\sin\theta$. On each ray take the cut at $-\sin\theta$, excluding just the group with negative projection. Let $W_\alpha(h,t)$ be the space so obtained when $\alpha$ is excluded, evaluated at **positive real** $t$ by continuation. Work throughout in a small disc about $h=0$.

For $t$ sufficiently large, each $W_\alpha$ is a graph of size $O(1/t)$ over the sum of the two included Riesz spaces, uniformly in $h$. To prove this, start on the translated ray $t+e^{\pm i\theta}s$, $s\ge0$. The growth cut there gives the same space by ODE transport between parallel rays. For each fixed translation the cost stays bounded as $s\to\infty$ by the bounded coefficient and fixed path length. On the translated ray the perturbation has norm $\le C/t$. The two-kernel integral equation with constant projections for the tilted operator now gives the asserted graph and holomorphic dependence on $h$. In particular
$$
                    W=W_{2i}\cap W_{-2i}
$$
is a holomorphic space of dimension $\dim H(X)$ and is an $O(1/t)$ graph over the base Riesz space, by transversality. These spaces are invariant under the inverse-$z$ evolution, including at finite positive $t$.

At $h=0$ all log-free boundary columns with pullback index belong to both spaces by (6) and the polynomial growth of the base cup factors along the tilted rays. They span the intersection by dimension. At small $h>0$ the two tilted cut spaces are each locally constant in the flat framing because their gaps remain open. For any index of their intersection the log-free boundary column is therefore in $W(0,t)$ by extraction of the constant log coefficient. The invertibility of the boundary framing proves that exactly the pullback indices span the intersection. This assertion continues to complex $h$ near zero in the same sense as in codimension two.

We must still place the desired **real-ray** line in that intersection. Fix $\epsilon>0$ sufficiently small and put $h=\epsilon$. Choose a real cut separating the continued base leader strictly above all the other eigenvalues. Denote the cut by $b_\epsilon$. For each excluded group split into its Riesz space and the sum of the others. In the order (others, excluded) write a solution as $(v,w)$, the equation as $y'=H(t)y$ and $W_\alpha$ as the graph of $K(t)$. Then
$$
     \frac{d}{dt}(w-Kv)=(H_{22}-K H_{12})(w-Kv)
                       =(-A_\alpha+O(1/t))(w-Kv),
$$
where $A_\alpha$ is the restriction to the excluded group. The first equality follows by differentiating the invariant graph, which is smooth since the column equation is smooth and the first projection is invertible. The second uses the constant Riesz splitting.

All eigenvalues of $b_\epsilon I-A_\alpha$ have positive real part. Multiplying the quotient solution by $e^{b_\epsilon t}$, a bounded solution must vanish. Indeed in a fixed Hermitian norm for this $\epsilon$ the Hermitian part of the limiting matrix is strictly positive, by scaling the Jordan chains, and this persists on a tail. Hence every solution satisfying the cut belongs to $W_\alpha$ for each $\alpha$. This argument avoids inferring growth on one ray directly from an estimate on another.

Take $b_\epsilon=\epsilon(b+\Re\sigma)$ with $b$ sufficiently close to but below $\Re T$, using the assumed gap and (11). Its line is constant in the framing on the small interval. On $W$ use the first-component truncation $D_N$ exactly as in [the uniform estimates](README.md#uniform-comparison-on-the-tail). It has uniformly bounded inverse before grading by the graph estimate just proved. Equations (3) and (4) hold, and (5) follows by the same radial recursion with (6) in the log-free data. Passing this real cut to the limit by the last argument of that proof identifies the index as $p^*w$ whenever the base index is $w$.

## A geometric sufficient condition for the gap

Suppose now $r=3$ and $\rho=c_1(N)$ has positive degree on every nonconstant rational curve in $Z$. Then at $h=\epsilon$ the group at $\alpha$ has spectrum
$$
      \alpha+\epsilon\,\operatorname{Spec}
                (c_1(Z)\cup+\sigma_\alpha I+O(\epsilon)),             \tag{12}
$$
where $\sigma_\alpha$ is the coefficient of $h$ in the scalar part of the corresponding center bulk $\varsigma_\alpha(h)$.

To see this, take the corresponding row of the formal decomposition at $z=0$. Its constant map on the $\alpha$ Riesz space is invertible, by the isomorphism and the distinct limiting eigenvalues on the three target factors. Subtract $\alpha I$ on the center. Conjugate by $\epsilon^{\mu_Z}$ and divide by $\epsilon$, as for (1). A class $\beta$ contributing to a nonconstant genus-zero invariant on $Z$ now has the additional factor
$$
 \epsilon^{c\cdot i_*\beta-c_1(Z)\cdot\beta}
              =\epsilon^{\rho\cdot\beta}.
$$
This follows from (5.40) in the decomposition theorem at $q=1$ and adjunction. Every such exponent is strictly positive, since the domain is a tree of rational components. The divisor term of $\varsigma_\alpha(0)$ acts by the divisor equation, has bounded weight, and has zero Euler coefficient. Its higher-codimension terms have positive order after grading. The scalar is removed before scaling except for its positive horizontal terms, leaving $\sigma_\alpha I$ at order zero. Thus the remaining limiting product is classical. To use only finite orders, truncate the row and the target Euler matrix in $h$ above degree $2\dim X+4$. At fixed $h$ order only finitely many effective center classes occur by ampleness of $i^*c$. The restriction of the truncated row to the corresponding Riesz space has bounded inverse. The truncation error times $\epsilon^{-1-\dim Z}$ tends to zero at least linearly, proving (12) for the actual spectrum.

**All three scalar shifts vanish.** If no rational curves of $c$-degree one exist this is immediate at first horizontal order in the Euler matrices, or follows by the argument below. Any such curve must avoid $Z$. Otherwise, if it is not contained in $Z$, its strict transform has anticanonical degree at most $1-2$, contradicting the Fano condition. If it lies in $Z$, the pullback of $N$ to its normalization has a line summand of degree $\ge1$ by splitting and the positivity of $\rho$. The corresponding curve of lines in the exceptional divisor again has anticanonical degree at most $1-2$.

Consequently
$$
         A'(0)=p^*U'_X(0)p_*,
         \qquad U_X(h)=c\star_{Q_h}.
$$
Indeed the degree-one horizontal stable maps have exactly one nonconstant component downstairs, avoid the center, and admit no attached exceptional component. The maps and virtual classes agree on the isomorphic open sets, with the same divisor pairing. The derivative has image in $p^*(\ker i^*)$, since evaluation is proper with image disjoint from $Z$. This subspace lies in the base Riesz space at zero, by the cup rule for $E$ and nilpotence of $c\cup$.

The derivative of the trace of an isolated group is the trace of the constant Riesz projector times $A'(0)$. Indeed the projector derivative is off-diagonal in the initial splitting. Thus the two satellite trace derivatives vanish and the base one is $\operatorname{tr} U'_X(0)$. By grading, $\operatorname{tr}U_X(h)=h\operatorname{tr}U_X$. Comparing (11) and (12), using nilpotence of $c_1(Z)\cup$, gives $\sigma=\sigma_{2i}=\sigma_{-2i}=0$. The limiting eigenvalues of the nilpotent term in (12) are all zero, so the satellite real parts are $o(\epsilon)$. This is sufficient for the asserted gap when $\Re T>0$.

## Consequences and checks

For real $L$ and $r\ge4$ the conclusion is stronger. There is **no simple strictly rightmost eigenvalue** on this path for small $\epsilon$. All values with maximal real part must be near the nonreal pair $m\exp(\pm\pi i/m)$. Since the matrix is real, conjugation always gives a distinct value at the same height.

For the blowup of a coordinate $\mathbb P^{n-r}$ in $\mathbb P^n$, a direct toric check at $L=0$ uses the Laurent polynomial
$$
     \sum_{j=1}^n x_j+x_1\cdots x_r+
                        \epsilon^{n+1}/(x_1\cdots x_n).
$$
Indeed subdividing the cone of the first $r$ basis vectors adds their sum, and the two curve relations give the prescribed weights. At a critical point the first $r$ coordinates coincide at $x$, any remaining ones equal $x+x^r$, and
$$
 x^r(x+x^r)^{n-r+1}=\epsilon^{n+1},
 \qquad W=(n+1)x+(n-r+2)x^r.
$$
There are $n+1$ solutions with $x/\epsilon$ tending to the $(n+1)$st roots of unity. Each $x_0$ with $x_0^{r-1}=-1$ attracts $n-r+1$ solutions with displacement of order $\epsilon^{(n+1)/(n-r+1)}$. Their values tend to $(r-1)x_0$ with error $o(\epsilon)$. This gives both the required ordering for $r=3$ and the conjugate obstruction for $r\ge4$.

For an application without a torus action, start from any Fano with a known real Gamma point and positive leading eigenvalue. Blow up in codimension three with the positive normal determinant condition, retaining Fano, or in codimension two retaining Fano. Under the same positive normal determinant condition in a codimension-two step the degree-one exclusion and base trace argument above still apply, with the penalty 1 in place of 2. A zero anticanonical degree also contradicts ampleness. Thus the base shift in (2) vanishes for those steps too, and the transfer iterates in any order under the stated positivity and Fano conditions.
