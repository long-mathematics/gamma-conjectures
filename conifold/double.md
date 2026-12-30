# A flat conifold branch cannot end by merging two factors

30 December 2026. Proposed obstruction for independent review. We use the [period positivity argument](period.md), the [simple-root amplitude](fluctuations.md) and the genus-one Getzler relation. Assume $H^{\mathrm{odd}}(X)=0$ throughout this note.

Let $\tau(s)=\tau_*+sD$ be a real divisor line. Suppose the scalar inverse radius is constant at $T>0$ and is a simple eigenvalue of $A=c_1(X)\star$ for $-\delta<s<0$. At $s=0$ suppose $T$ is a root of algebraic multiplicity **two**. Then the two-dimensional generalized eigenspace, a summand of the quantum algebra, is **split** over $\mathbb C$. In particular the idempotent norm $g$ on the constant branch has no pole at this endpoint. The argument leaves open a switch to a different simple summand at a split crossing. It places no simplicity condition at the other eigenvalues.

A consequence for the [flat-direction test](fluctuations.md) is the following. Suppose $T$ is simple at the parameter in question. For each nonzero integral candidate in that test, oriented with positive pairing on some covering class, follow the constant root in the positive direction. A collision at finite distance is necessary. If its first meeting has multiplicity two, the two factors must remain split, even if higher multiplicities occur farther along the line. A double first meeting at a pole of $g$ excludes the candidate.

## 1. The two-dimensional algebra near the endpoint

We give a local version of the genus-one constraint on a two-dimensional factor. For related results see [Janda, Theorem 2.2.2](https://arxiv.org/pdf/1505.03419v3#page=6), which treats a smooth discriminant of a generically semisimple Frobenius manifold. We keep the other factors arbitrary. The identity we use is [Lin, equation (27)](https://arxiv.org/pdf/1805.10952v5#page=9), with ordinary primary insertions.

Take the formal Frobenius manifold in flat coordinates about $\tau_*$. The genus-zero product and the genus-one primary derivatives are defined there. Indeed at fixed insertion list the dimension formula bounds the anticanonical degree. Divisor insertions from the shift are summed by the divisor equation, with the usual finite degree-zero terms. These identities thus hold coefficientwise at the specified small parameters. On the small divisor line the product is analytic. Let $\eta$ denote the constant Poincaré form and $\nabla$ its flat connection. Use $E$ for the Euler field and $\mu$ for the centered cohomological grading. At divisor points $E=c_1$. For multiplication operators $C_a$ the flatness and homogeneity identities give
$$
              \nabla_a C_E=C_a+[C_a,\mu].                        \tag{4}
$$
Indeed $(\nabla_a C)_E=(\nabla_E C)_a$ by symmetry of fourth derivatives, and the Euler field has flat linear part $(1-n/2)I-\mu$.

Let $P$ project onto the isolated two-dimensional group for $C_E$ and $e=P1$. This is a formal projector, also analytic along the small line, obtained by the coprime factorization at the endpoint. Since $P$ is a polynomial in multiplication, its image and kernel are orthogonal ideals, with nondegenerate restrictions of $\eta$. Suppose for a contradiction that the image is local at the endpoint. Choose a frame $e,v$ of the image with $v$ of trace zero for multiplication on this ideal. Cayley–Hamilton gives
$$
                      v^2=h e,\qquad h(0)=0 .
$$
Here and below the origin in the ambient formal germ denotes the endpoint. Take the frame by projecting a constant vector and subtracting half its trace times $e$, so it is analytic on the divisor line. $B=\eta(e,v)$ is a unit since $\eta(v,v)=h\,\eta(e,e)$ and the metric is nondegenerate. The series $h$ is nonzero since the factor splits with different eigenvalues on the punctured line.

### The first-order zero of $h$

We claim $dh(0)\ne0$. Let $F_j$ be the tensor of genus-zero primary derivatives of order $j$, and write $\sharp$ for raising the last index with $\eta$. Differentiating the square of $v$ gives
$$
   F_4(x,v,v,-)^\sharp=(x h)e+h\nabla_x e-2v\star\nabla_x v,\qquad
   F_4(x,v,v,v)= B\,x h+O(h),                                  \tag{5}
$$
where $O(h)$ denotes divisibility by $h$. In the second identity use $v^2=h e$. Taking $x$ in the complementary factor, compare the second formula with the first one with derivative $v$ and fourth slot $x$. It follows that $xh=O(h)$. Also $eh=O(h)$, since
$$
      F_4(v,v,v,e)=(v h)\eta(e,e)-2\eta(v,\nabla_v v)+O(h)
                  =O(h)
$$
by differentiating $\eta(v,v)=h\,\eta(e,e)$. Thus any first nonzero homogeneous part $h_k$ of $h$ is a nonzero multiple of $\omega_0^k$, where $\omega$ takes the coefficient of $v$ after projection to the frame $e,v$. This follows by applying the constant terms of the indicated vector fields to $h_k$.

Suppose $k\ge2$. Denote by $O_j$ terms of order at least $j$ in the maximal ideal. Evaluate Getzler's relation with all four arguments $v$. The following order counts are in the full formal germ.

* The genus-one terms containing $v^2$ or $v^3$ are $O_k$. The remaining genus-one term contains $F_4(v,v,v,-)=O_{k-1}$. In the genus-zero part the term with three copies of $v$ in the first four-point function is likewise $O_{k-1}$.
* The contraction of two four-point functions each with two copies of $v$ is $\operatorname{tr}(L^2)$ for $Lx=F_4(v,v,x,-)^\sharp$. Modulo $O_{k-1}$ the image of $L$ lies in the line of $v$ by (5), while $Lv=0$ modulo the same ideal. This term vanishes to order at least $k-1$.
* The five-point term, after summation over the 24 permutations, is the trace of multiplication by $F_5(v,v,v,v,-)^\sharp$. Differentiating the second identity of (5) at $x=v$ as a scalar function gives
$$
         F_5(v,v,v,v,-)= B\,d(vh)+O_{k-1}.
$$
  Indeed the four terms differentiating the vector fields contain $F_4(v,v,v,-)$, and differentiating $O(h)$ costs at most one order. In order $k-2$, $d(vh)$ is $\omega_0$ times the second derivative of $h_k$ in direction $v(0)$. At the origin $\omega_0^\sharp$ lies in the two-dimensional factor and has $e$ coefficient $1/B(0)$ by pairing with $v$. Its multiplication trace is $2/B(0)$. Thus the term of order $k-2$ in Getzler's relation is twice that nonzero second derivative. This is impossible.

This proves the claim. In particular $dh(0)$ is a nonzero multiple of $\omega_0$. No convergence theorem for a higher-genus potential is needed.

## 2. The Euler field and grading

Write $P E=u e+bv$. Over the fraction field with $\sqrt h$ adjoined the two simple values are $u\pm b\sqrt h$. By (4) their derivatives in direction $x$ equal the eigenvalues of $C_x$ there. Indeed projection to either line kills the commutator. The eigenvalues are distinct over this field by the splitting on the given line. Therefore
$$
     du(x)=\text{the coefficient of }e\text{ in }Px,\qquad
                  2h\,db+b\,dh=2h\,\omega.                       \tag{6}
$$
Since one partial derivative of $h$ is a unit, $b=h k$ with $3k\,dh+2h\,dk=2\omega$. In particular $k$ is a unit, $db(0)=2\omega_0/3$, and $C_E$ at the endpoint acts by $T I$ on the two-dimensional group.

Along the divisor line the two eigenvalues are analytic, since one is constant on an interval and hence everywhere a characteristic root, and their sum is analytic. Their squared difference is $4k^2h^3$. Thus $h$ has **even** positive order on this line. The analytic assertion about its order uses just the formal Taylor identity and the fact that $k$ is a unit. In particular $dh(D)=0$ at the endpoint, so $\omega_0(D)=0$. The difference has order at least three. The average therefore has zero derivative at the endpoint too. By (6) we obtain
$$
                                 P D=0.                           \tag{7}
$$

Let $N$ be multiplication by $v$ on the two-dimensional group at the endpoint. Compress (4) for $a=v$ to that group. The derivative of a scalar matrix in a moving frame has no frame correction at that point. Thus (6) gives
$$
                  \tfrac23 N=N+[N,P\mu P].
$$
In the null basis $e-\eta(e,e)v/(2B),v$, $N$ takes the first vector to the second and kills the second. The grading is skew for $\eta$, so its compression is diagonal in this basis. The commutator gives the two entries $-1/6,1/6$ in that order.

## 3. Two estimates on the same derivative

Let $F_t(s)=t^{n/2}e^{-Tt}G_{\tau(s)}(t)$ for real $t\ge1$. At each fixed $s<0$ sufficiently close to zero it tends to $C(s)>0$ by [the scalar estimate](fluctuations.md#the-scalar-estimate-in-a-complex-neighborhood). On this interval $C(s)^2$ is a fixed nonzero multiple of the norm of the idempotent of the constant root. That norm tends to infinity in absolute value since
$$
                  g=\eta((e\pm v/\sqrt h)/2,1)
                           =\tfrac12(\eta(e,e)\pm B/\sqrt h).
$$
Hence $C(s)\to+\infty$ as $s\uparrow0$.

For each $t$ the logarithm of $F_t(s)$ is convex by the nonnegative class expansion. Using any two fixed negative parameters with $C(s_1)<C(s_2)$ and $s_1<s_2$ gives positive slope eventually between them, hence $F_t(0)\ge F_t(s_2)$ for large $t$. Taking $s_2$ arbitrarily close to zero shows $F_t(0)\to\infty$. Comparing now to a fixed negative parameter shows
$$
             \left.\partial_s\log F_t(s)\right|_{s=0}\to+\infty.
$$
For $w>0$ let $I(w)=\int_1^\infty e^{-wt}F_t(0)\,dt$ and $J(w)=\int_1^\infty e^{-wt}\partial_s F_t(0)\,dt$. Both converge, since the scalar inverse radius is $T$ at the endpoint by continuity, with at most a linear degree factor for a divisor derivative. It follows that
$$
                  w I(w)\to\infty,\qquad J(w)/I(w)\to+\infty
                           \quad (w\downarrow0).                 \tag{8}
$$
For the second limit discard a fixed finite interval, then bound the derivative below by any prescribed positive multiple of $F_t(0)$ on the tail.

Use the rank row $L$ of the [cutoff matrix transform](residue.md#matrix-transform-and-local-form), at $\tau_*$. Near $\lambda=T$ it satisfies
$$
             L'(\lambda)(\lambda I-A)=L(\lambda)(\mu-I)
                                           -e^{-\lambda}M_1
$$
with fixed row $M_1$. The parameter equation $\partial_D M(t)=t M(t) C_D$ for the inverse calibration and $C_D1=D$ give
$$
               I(w)=L(T+w)1,\qquad J(w)=-L'(T+w)D .
$$
These identities first hold far to the right. Continue along a fixed path in $\Re\lambda>T$ avoiding other eigenvalues. The scalar integrals are holomorphic throughout this half-plane by the same degree bounds. This justifies the two identities even if other entries of the continued matrix have singularities farther right.

The residue acting on rows is right multiplication by $(\mu-I)P$. Its nonzero eigenvalues are $-7/6,-5/6$ by the grading calculation. The remaining eigenvalue zero is semisimple because the compression is invertible. The inhomogeneous term can be included by adding one constant component. Its residue row is supported on $P$, hence is in the row space of $(\mu-I)P$, so zero stays semisimple. There are no nonzero integer differences among the exponents. The ordinary regular singular expansion therefore has just convergent power series times $w^{-7/6},w^{-5/6},1$. Explicitly one diagonalizes the residue, and in each exponent $\alpha$ the degree $j\ge1$ recurrence inverts $(j+\alpha)I$ minus that residue. The inverse norms are $O(1/j)$, giving convergence by a geometric majorant.

In particular $L=O(w^{-7/6})$, and (8) implies $I(w)\sim c\,w^{-7/6}$ with $c>0$. By (7) the vector $(\lambda I-A)^{-1}D$ is bounded at $T$. The differential equation gives $J(w)=O(w^{-7/6})$, contradicting (8).

This excludes the local algebra. In the split case the two idempotents extend by the implicit function theorem for idempotents in the finite algebra. Their norms stay finite and nonzero by orthogonality and nondegeneracy. This proves the stated obstruction.
