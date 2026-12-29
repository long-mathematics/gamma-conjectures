# An independent argument with a nef partition

Retain the [geometric hypotheses](README.md) and assume in addition that the rays are partitioned into $I_0,\ldots,I_l$ with $H=\sum_{i\in I_0}D_i$ and $\xi_j=\sum_{i\in I_j}D_i$. This is the setting of [Galkin–Iritani, §7](https://arxiv.org/pdf/1508.00719v3#page=20). We give the scalar period, the real cycle and its deformation directly in Laurent coordinates. This route avoids the fractional Hankel contours and the use of general nonnegativity of descendants.

## Coordinates from ampleness

Write $S=\bigcup_{j\ge1}I_j$. All the rays in $S$ belong to a single maximal cone $\sigma$. Indeed use the polytope of the ample divisor with coefficients one on $I_0$ and zero on $S$. The origin belongs to it, and all the inequalities indexed by $S$ are equalities there. A vertex of this face has normal cone containing these rays. Ampleness identifies the normal fan with the fan of $X$.

Index the basis given by the rays of $\sigma$ by $a\in\sigma$ and write $b_i=\sum_{a\in\sigma}c_{ia} b_a$. All $c_{ia}$ are integers by smoothness. For $i\in I_0$ we have
$$
 m_{ij}:=-\sum_{a\in I_j}c_{ia}\ge0 .
$$
In fact the Cartier character of the nef divisor $\sum_{a\in I_j}D_a$ at $\sigma$ has values $-1$ on $I_j$ and zero on $\sigma\smallsetminus I_j$. Its pairing with $b_i$ is nonnegative on $I_0$ by global generation.

Normalize $\alpha_a=1$ for $a\in\sigma$ by torus translation, and write $t_a=x^{b_a}$. The mirror equations on the torus are $\sum_{a\in I_j}t_a=1$ for $j\ge1$. They are independent in disjoint coordinate sets, so the complete intersection is smooth. In each group choose $p_j\in I_j$, and set
$$
 R_a=t_a/t_{p_j}\quad (a\in I_j\smallsetminus\{p_j\}),\qquad
 R_a=t_a\quad(a\in\sigma\cap I_0),\qquad
 B_j=1+\sum_{a\in I_j\smallsetminus\{p_j\}}R_a .
$$
Then $t_{p_j}=1/B_j$ and $t_a=R_a/B_j$ for other $a\in I_j$. These coordinates identify the whole positive real cycle with $\mathbb R_{>0}^n$. The residue form is the product of $d\log R_a$ up to orientation. Indeed adding $w_j=\sum_{a\in I_j}t_a$ as a coordinate, the log-volume form for the group is the wedge of the ratio log-differentials and $d\log w_j$. Restrict the residue at $w_j=1$.

With $p=\{p_1,\ldots,p_l\}$ the unshifted potential is the positive Laurent polynomial
$$
 W(R)=\sum_{i\in I_0}\alpha_i
       \prod_{a\in\sigma\smallsetminus p}R_a^{c_{ia}}
       \prod_j B_j^{m_{ij}} .
$$
In log coordinates $v=\log R$ it is exponentially coercive. In fact $W+l=\sum_i\alpha_i x^{b_i}$ on the cycle, bounded below by $c_1 e^{c_2|\log t|}$ by completeness of the fan, and $v$ is linear in $\log t$. Thus zero is strictly inside the Newton polytope, and remains so on removing any constant term. The Hessian in log coordinates is positive definite, giving a unique real minimum.

## The constant term

For any $d\ge0$ expand $W^d$ and let $k_i$ count choices of the $i$th summand for $i\in I_0$. Write $C_a=\sum_{i\in I_0}k_i c_{ia}$. For a constant term the free $I_0$ variables require $C_a=0$. In $B_j^{-\sum_{a\in I_j}C_a}$ the counts of the nonconstant choices must be $k_a=-C_a$ on $I_j\smallsetminus\{p_j\}$. The count of the constant choice is then $-C_{p_j}$. These conditions are precisely $k\ge0$, $Bk=0$. It follows that
$$
 \operatorname{CT} W^d=d!\sum_{Bk=0,\ \sum_{i\in I_0}k_i=d,\ k\ge0}
 \alpha^k\frac{\prod_{j\ge1}(\sum_{a\in I_j}k_a)!}{\prod_i k_i!}.
$$
The scalar toric series therefore gives $\operatorname{CT}W=c$ and $P(t)=\operatorname{CT}\exp(t(W-c))$. In particular the coefficients after subtracting $c$ are still nonnegative. The inverse radius is $\min W-c$ by [GHIKLS, Lemma 5.9 and Theorem 5.10](https://arxiv.org/pdf/2405.16979v4#page=19). This uses only their statement on Laurent polynomials, with any lattice period allowed.

## The entire sector

By [Iritani, Theorem 5.7](https://arxiv.org/pdf/1101.4512v3#page=23), the scalar structure sheaf period at $\tau$ is the integral of $e^{-(W-c)/z}$ against the log-volume form over this real locus. The correction has this sign because the mirror map adds $c$ times the unit to $\tau$. The identity extends throughout positive parameters, by normal convergence on a neighborhood of each real point and the analytic quantum connection. Normalized $\alpha_i$ are exponentials of linear forms in the parameters. All divisor derivatives thus give Laurent polynomial amplitudes with at most inverse powers of $z$.

Write $G(v)=W(e^v)$ and $G_*=\min G$. The [bounds (4)](radius.md) for $g=\nabla\log G$ follow here directly from log-sum-exp convexity, coercivity, the positive Hessian at the minimum and the bounded set of Laurent exponents. In particular $g$ and its derivative are bounded. For $\psi=\arg z$ close to $\pi/2$ move the real log cycle to $v+i s g(v)$, $0\le s\le\eta$ small. Taylor expansion gives
$$
 G(v+i s g(v))-G_*
 =G(v)-G_*+i s G(v)|g(v)|^2+O(s^2G(v)|g(v)|^2).
$$
After rotation by $e^{-i\psi}$ the real part is bounded below by $(\cos\psi+c' s)(G(v)-G_*)$ with $c'>0$. The deformation at any fixed nearby angle below $\pi/2$ is justified by exponential coercivity, which dominates the at-most-exponential growth of the amplitudes on box faces. At $s=\eta$ the bound is strictly positive away from the minimum on an interval extending past $\pi/2$. The opposite shift works at the lower edge. In the interior use the original real cycle. A finite angular cover now gives the desired moderate growth, with the real minimum subtracted. The [detection argument](README.md#detection-of-the-flat-section) finishes the proof on all cohomology.

The original Condition 7.2 also asks about the rest of the spectrum and simplicity of the value. This argument proves the real mirror assertions (a)–(c) and the strong modified conjecture. It makes no general claim of (d) or (e).
