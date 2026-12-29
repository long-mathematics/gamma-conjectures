# Sharpness at simultaneous tunings

Proposed theorem for review, 29 December 2026. This strengthens [the nef value bound](adjoint.md). Two issues arise when several tuning equations hold at once. The first polynomial may have degenerate critical points. Later equations, after projection to a quotient, can even lose terms by cancellation. We address the first issue by a [Hodge argument](nonzero.md) and the second by isolating groups of full critical points.

## Statement

Use the opposite pair $\pm e$, normalized potential $W=z+z^{-1}+\epsilon P_z$, and a special even relation $e=\sum_{i\in R}c_i u_i$ as in [the local analysis](tuned.md). Write $b$ for the positive horizontal coefficient vector after removing the common factor $\epsilon$, and put
$$
       \delta(b)=\log\prod_{i\in R}(c_i/b_i)^{c_i}.
$$
The product is positive since the relation is even. Fix $b^*$ with $\delta(b^*)=0$. **There is no condition on the other relations.** Assume the polar face $H$ on $R$ has positive dimension and nef value $\tau>1$. Set
$$
     \beta=1-1/\tau,\qquad
     \gamma=\frac{2(1-\beta)}{2-\beta}=\frac{2}{1+\tau}.
$$

1. At $b=b^*$ the largest modulus of the displacement $W-2$ among points escaping at $R$ has order exactly $\epsilon^\gamma$. More precisely, the upper estimate holds for every such sequence and a nonzero leading coefficient occurs for all sufficiently small positive $\epsilon$ in the sense of (2) below. This includes every all-ones specialization.
2. If $\tau\ne3$, then for **any** $b(\epsilon)\to b^*$ some critical value has real part strictly greater than the positive minimum for all sufficiently small $\epsilon$. This conclusion also holds at $\tau=3$ if one first critical value $A$ as defined below has $A^3$ outside the negative real axis.
3. In particular, at a fixed multiple tuning the fastest exponent among these supports is attained, even if all their contributions are at the same order. For a compact set of positive coefficients, one even relation with $\tau>1$, $\tau\ne3$, rules out strict dominance of the positive point uniformly for small $\epsilon$, by subsequences and [the untuned limit](projection.md).

The obstruction concerns the specified degeneration and the positive minimum. It does not decide the existence of other real parameters with the Gamma line. We do not claim simplicity at an arbitrary tuning.

## 1. A first critical value always exists

Use the first face $F$, the active labels $J_1$, the span $E_1$ of their quotient vectors $v_j$, and a basis adapted to the flag of [§§2–3 of the nef value argument](adjoint.md#2-the-first-dependent-normals). Thus if $H(\beta)$ loses dimension we use the entire polytope, and otherwise a minimal dependent active set. In the coordinates $u_j=(p_j,v_j)$ from extending the basis on $R$, let
$$
       d_j=b_j^*\prod_{i\in R}(c_i/b_i^*)^{p_{ji}},\qquad
       f_1(Y)=\sum_{j\in J_1} d_j Y^{v_j}.
$$
Use the saturated lattice on $E_1$. All active exponents are nonzero. They are distinct since the facet normals of $H$ are distinct primitive vectors.

When the first cone is pointed, the polytope of the active exponents together with zero is simplicial with exactly these vertices and is not a simplex, as proved in [the first-face argument](adjoint.md#2-the-first-dependent-normals). The nonzero vertices span affinely. Otherwise all would be on one proper facet opposite zero, which by simpliciality would make the polytope a simplex.

In the dimension-loss case zero is interior to the hull of the active vectors in their span. Every proper face has linearly independent exponents. Indeed take a functional on $E_1$ exposing it at height one and extend to the quotient. From a relative interior point of $F$ move by a small positive $s$ times this functional. At level $\beta+s$ the selected labels are tight, all others strictly slack. The resulting point is feasible in a polytope with the original simple fan. This proves independence.

Thus in both cases the [nonzero-value lemma](nonzero.md) gives an isolated log critical point of $f_1$ at a value $A\ne0$. Any such value can be used below.

We can approximate $b^*$ by positive tuned vectors at which the full system of [successive leading equations](adjoint.md#4-the-leading-systems) has a solution with invertible diagonal blocks and first value tending to $A$. Keep the coefficients on $R$ fixed. For the first block use conservation of the multiplicity of an isolated holomorphic zero in a small neighborhood of the selected point. Generic first coefficients give only simple zeros there. Indeed evaluation of the log gradient is submersive in the coefficients since the exponents span. The zero incidence is smooth of the dimension of the parameter space, so its critical images under projection lie in a proper algebraic subset by generic smoothness. The allowed real positive coordinates scaled by the fixed nonzero factors are Zariski dense in any open box. For each later block, after the previous points have been chosen, the new coefficients are separate variables multiplied by nonzero factors. The projected exponents surround zero. A positive choice of effective coefficients gives a nondegenerate minimum. By constructibility and the implicit function theorem, existence of some nondegenerate solution holds on a nonempty Zariski open set, also when certain projected exponents coincide. Choose the new positive parameters in an arbitrarily small box as before. The flag of heights is unchanged. Later solutions need not stay bounded as the coefficients approach $b^*$.

## 2. A finite list of possible limits

Let
$$
       L=\epsilon^{-1/(2-\beta)},\qquad
       \rho=L^{\beta-1},\qquad
       \rho^2=\epsilon^\gamma .
$$
Along any sequence $b\to b^*$ with $\delta(b)/\rho\to a$ finite, consider critical points in the following region, where $t=-(z-z^{-1})/\epsilon$ and $n_j=b_jX^{u_j}$. Extend $c$ by zero to all horizontal labels. Require
$$
      |z-1|\le 1/2,\quad \max_j|n_j/t-c_j|\le 1/3,\quad
                   0<l_0\le |t/L|\le l_1<\infty .                  \tag{1}
$$
The positive constants $l_0,l_1$ are arbitrary. Pass to a subsequence with $t/L\to u\ne0$. Then $z\to1$ and $n/t\to c$. To see the latter, the log absolute heights divided by $\log L$ stay bounded since the horizontal labels and $\pm e$ positively span and give bounded upper heights. Every limiting height has maximum at most one and is one on $R$. The labels surviving in $n/t$ lie on a single original face, hence are independent. The equation $\sum n_j u_j=t e$ forces the limiting coefficients to be exactly $c$.

The [upper estimate for the link](adjoint.md#1-upper-bound-without-a-genericity-hypothesis) uses the vector equation and boundedness of the coefficients and their inverses before its last scalar step. It gives $S=O(L^\beta)$ also here. Thus $n_i=c_i t+\Delta_i$ on $R$ with $\Delta_i=O(L^\beta)$. By [the off-link estimate](tuned.md#1-which-part-of-the-fan-controls-the-collision), after passage to a subsequence $n_j/L^\beta\to q_j$ off $R$ and only link labels can have nonzero limits. Let $I$ be those with $q_j\ne0$ and write $Q=\sum_{j\in I}q_j$. Projection gives $\sum_{j\in I}q_j v_j=0$.

For each integral relation $\sum_{j\in I} h_j v_j=0$, put $s_j=\sum_i p_{ji}$. Comparing powers and then coefficients in the monomial identity gives
$$
   \sum h_j s_j=\beta\sum h_j,\qquad
   \prod q_j^{h_j}=\prod(d_j u^{s_j})^{h_j}.
$$
In particular, for *any* choice of $u^\beta$ from a logarithm of $u$, the tuple $q_j/(d_j u^\beta)$ annihilates every such integral relation. It is in the image of the monomial map with exponents $v_j$ (diagonalize the lattice map and take roots in $\mathbb C^\times$). Hence $Q=u^\beta A'$ for a log critical value $A'$ of $\sum_{j\in I}d_jY^{v_j}$. Use $A'=0$ for $I$ empty. There are only finitely many choices of subsets and critical values. The latter assertion follows by constancy on each irreducible component of the algebraic critical locus.

The same relation on the powers holds for complex dependencies because the integral kernel spans the complex one. Consequently $\sum s_jq_j=\beta Q$. Taking components of the vector equation along the basis on $R$ gives
$$
       \frac{\sum_i\Delta_i}{L^\beta}\longrightarrow-\beta Q,\qquad
       \frac{P_z}{L^\beta}\longrightarrow(1-\beta)Q .
$$
The scalar identity is
$$
  -\operatorname{arsinh}(\epsilon t/2)=
       \delta(b)+\frac{\sum_i\Delta_i}{t}+O(\rho^2).
$$
Dividing by $\rho$ gives $u^2/2+au=\beta Q$. The displacement divided by $\rho^2$ tends to $u^2/4+(1-\beta)Q$.

Take the integer $M$ clearing the heights in [the original lifting argument](adjoint.md#5-lifting-to-the-full-critical-equations) and set $k=M\beta$, $\ell=M-k$, $D=2M-k$. For $T^M=u$ the two limits therefore lie in the finite list
$$
  T^D+2aT^\ell-2\beta A'=0,\qquad
  \left(\frac{t}{L},\frac{W-2}{\rho^2}\right)
     \longrightarrow \left(T^M,\frac{T^{2M}}4+(1-\beta)A'T^k\right). \tag{2}
$$
We restrict to $T\ne0$. No nondegeneracy of a truncated equation was used.


## 3. Persistence of a chosen limit

Fix any $A$ from §1 and any root $T$ of (2) with $A'=A$. It is nonzero. We show the limit pair in (2) occurs along the given sequence.

Take a small closed ball about that pair in $\mathbb C^2$ meeting the finite list of pairs only in its center. Keep it away from $u=0$ and inside the strict bounds on $|u|$ in (1), choosing those constants freely. Count critical points satisfying (1) whose displayed pair is in this ball. For all sufficiently late terms there is a fixed neighborhood of $b^*$ in which, **at the prescribed detuning of that term**, no critical point lies on the boundary of this region. Otherwise one could take ever later terms and coefficient vectors approaching $b^*$ at those same detunings with a boundary point. The strict limits for $z,n/t$ exclude the first two boundaries, and the finite list excludes the ball boundary.

At each fixed $\epsilon>0$, critical points of the full potential stay in a compact subset of the torus for coefficients in a compact positive set. Indeed for a sequence escaping the torus take a limit of normalized log absolute values and divide the gradient by the largest monomial modulus. The surviving rays must lie on one exposed proper face of the original Fano polytope and are linearly independent, contradicting the gradient equation. Here the factor $\epsilon$ is fixed throughout this compactness argument. The critical locus is algebraic, compact and affine, hence finite. The count in the region with local multiplicities is constant under coefficient paths avoiding the boundary. This follows by enclosing the finitely many zeros in disjoint coordinate balls and using invariance of the local degree of the holomorphic gradient. Compactness excludes arrivals elsewhere.

Choose one sufficiently close approximating tuned vector from §1 and impose the prescribed detuning on it by changing the logarithm of a single coefficient on $R$. The resulting vector and the actual one are joined at the same detuning by a straight segment in log coordinates inside the neighborhood, for all late terms. For the approximating vector the [lifting and detuning argument](adjoint.md#6-stability-when-the-tuning-is-relaxed) supplies points inside the ball. Indeed the first value is as close to $A$ as needed, roots of the limiting scalar polynomial persist in arbitrarily small disks by Rouché's theorem, and the later blocks are regular at this one fixed vector. Thus the count is positive at the actual coefficients as well. The argument works for arbitrarily small balls, giving the asserted limit. It requires neither uniform implicit function neighborhoods for the approximating leading systems nor simplicity at the target.

For $\delta=0$ the limiting coefficients are therefore
$$
           (1-\beta/2)A T^k,\qquad T^D=2\beta A .                    \tag{3}
$$
All are nonzero. This and the [upper bound](adjoint.md#1-upper-bound-without-a-genericity-hypothesis) prove exact order. In particular a realized group cannot disappear by cancellation against another support. At fixed coefficients one can also take a branch, by the Puiseux theorem for the algebraic critical equations with finite fibers over $\epsilon\ne0$.

## 4. Real parts and detuning

For $a=0$, (3) describes the vertices of a regular polygon of order $D/\gcd(D,k)$. If $\beta=p/q$ in lowest terms the order is $(2q-p)/\gcd(2,p)$. This is at least three except at $\beta=2/3$, where the two coefficients are purely imaginary exactly when $A^3$ is negative real. In the other cases some real part is positive. For finite $a\ne0$, summing the second entries of (2) over the $D$ roots counted with multiplicity gives $Ma^2>0$ as in [the scalar calculation](adjoint.md#6-stability-when-the-tuning-is-relaxed). In detail, the power sums in degrees $M$ and $2M$ are $-2Ma$ and $4Ma^2$, from the logarithm of $1+2a x^M-2\beta A x^D$. Since $M<D<2M$, the term of degree $D$ contributes to neither. Substitution of $\beta A T^k=T^{2M}/2+aT^M$ gives the claimed sum. We use this sum only to find a positive real part. The parametrization need not be injective.

For completeness, suppose $|\delta|/\rho\to\infty$ with fixed sign. Replace $L$ in (1) by $L'=|\delta|/\epsilon$. The same bounds yield $n/t\to c$ and $\Delta_i=O((L')^\beta)$, with
$$
       (L')^{\beta-1}/|\delta|=(\rho/|\delta|)^{2-\beta}\longrightarrow 0.
$$
After dividing the scalar equation by $|\delta|$ there is just one possible nonzero scaled limit $t/L'\to-2\operatorname{sgn}\delta$. The vertical displacement divided by $\delta^2$ tends to one and the horizontal part is $O((L')^{\beta-1}/|\delta|)=o(1)$ on this scale, using the cancellation on $R$. The same ball-count argument with the pair $(t/L',(W-2)/\delta^2)$ gives existence. For the approximating vector one uses the large-detuning lifting in [§6](adjoint.md#6-stability-when-the-tuning-is-relaxed).

In all the claimed obstruction cases the realized positive real displacement beats the $O(\epsilon)$ shift of the positive minimum. A subsequence argument exhausts all detunings. For a compact set in the last assertion of the theorem, if the limit is untuned the [limiting polynomial](projection.md#statement) has a root strictly above two. Its coefficients are continuous in the horizontal weights up to the boundary by the polynomial matrix there. This proves uniformity.

## Checks and limitations

The sharpness statement does not upgrade a degenerate solution to a Morse point. At $\tau=3$ real-part comparison may require further orders, as in the [32 imaginary examples](strips.md). At $\tau\le1$ the [linear failures](collision.md#the-five-failures-at-linear-order) preclude a general dominance conclusion from just the exponent. Verifying the theorem independently should include the proper faces at zero, the Hodge metric on a finite torus cover, the order of quantifiers in the ball-count argument and the change of scale in the final detuning case.
