# Recovery of the base filtration

Keep the [notation of the statement](README.md). This gives the small-point comparison in detail. We use the convention of [the flag draft, Sections 1 and 4](../flag-fibrations/main.tex), allowing half-integral base degrees on full cohomology. The even connection can equally be treated alone.

## The leading matrices

Identify $H(X)=H(Y)\otimes H(F)$ by homogeneous equivariant lifts. Write $D_\varepsilon=\varepsilon^{\deg_Y/2}$, where $\deg_Y$ is cohomological degree. Conjugate the small Euler matrix at
$$
 \tau_X=v+p^*(L+c_Y\log\varepsilon),\qquad c_Y=c_1(Y),
$$
by $D_\varepsilon$ and call the result $A^\varepsilon$. Put
$$
 M^\varepsilon=\varepsilon^{-1}D_\varepsilon
          (p^*c_Y\star)D_\varepsilon^{-1},\qquad C=c_1(F)\star_{\exp v}.
$$
Then
$$
 A^\varepsilon=1\otimes C+\varepsilon A_1+O(\varepsilon^2),
 \qquad M^0|_{H(Y)\otimes\psi}=(c_Y\star_{\exp L})\otimes 1.             \tag{5}
$$
In the second formula the space is preserved. All expansions are analytic at zero. To see this, consider multiplication by a class of base codimension $k$, with input and output of base codimensions $a,o$. In the rescaled product, including $\varepsilon^{-k}$, the power is
$$
             c_Y\cdot\beta+o-a-k.
$$
The dual to an output starts in base codimension $b-o$ with the product dual, by triangularity of the pairing. Total base codimension is therefore at least $a+k+b-o$. An excess over $b+c_Y\cdot\beta$ means the fiber conditions have codimension below $D$, giving zero by [(1)](frames.md). At power zero use only the product dual and the equality in (1). In the divisor operators the powers are integral by parity. Small products are finite sums by the Fano degree bound.

For $c_R$ and $\beta\ne0$ the base conditions forget its marking, giving zero at power zero by the unit axiom as explained after (1). In degree zero on the base the constant term is the vertical product $1\otimes C$. For $p^*c_Y$ the base degree zero term is base cup multiplication, since the vertical marking has fiber class one. At positive base degree the two endpoint insertions give the weighted section operator from [the frame argument](frames.md#why-the-leading-character-is-one-at-every-positive-parameter). On the line $\psi$ this is the identity on every component. This proves (5), since $p^*c_Y\star$ after conjugation carries a factor $\varepsilon$. No comparison between different connected components of a moduli space is required.

## Exponential cuts

In inverse variable $t=1/z=e^{i\theta}s$ the column equation is
$$
 y'=(-e^{i\theta}A+\mu/s)y,\quad s>0 .
$$
At any cut $a$ away from all $\Re(e^{i\theta}u)$, the space of columns $O(e^{-as})$ has dimension the total multiplicity above $a$. Its values at fixed $s>0$ vary analytically with $A$ while the cut remains clear. Indeed put $w=e^{as}y$ and split the constant part $a-e^{i\theta}A$ into stable and unstable parts. For given stable data at $s_0$, integrate the stable equation forwards from $s_0$ and the unstable equation backwards from infinity. The two integral kernels on the corresponding half intervals are bounded by $C e^{-c|s-r|}$ locally uniformly in $A$, including Jordan blocks by spectral separation. The perturbation $\mu/r$ gives a contraction on bounded functions for large $s_0$. Bounded solutions satisfy these equations by variation of constants. Continue to finite $s$ by the ordinary equation.

In a flat framing each such cut space is locally constant in the parameters. One can move a cut a little without changing the space, by dimension and nesting. On a short path, flat transport and its inverse cost at most $e^{Cs\,\mathrm{length}}$, absorbed by that margin. Apply these two statements also to cuts depending continuously on the parameters. They require no asymptotic normal form within a group.

At the unscaled horizontal boundary the matrix is triangular by base degree with diagonal $1\otimes C$. Take $|\theta|$ small and a cut just below the projected top $T$, including this whole group alone. At fixed $t$ remove the classical horizontal exponential from the calibration. The result is analytic at horizontal scale zero, with value $S_0$ from [(2)](vertical.md). For clarity the horizontal radial divisor equation has constant residue $-t\,p^*c_Y\cup$, since base divisors pair trivially with vertical curves. After removing the exponential on the right, Taylor recursion at each order $n>0$ uses $nI+t\operatorname{ad}_{p^*c_Y\cup}$, invertible with inverse of norm $O(1/n)$ for bounded $t$. This proves convergence by a geometric majorant with the prescribed vertical initial matrix. Equivalently use the small fundamental solution at large radius and continue in vertical logarithms by the polynomial divisor equations. The log-free boundary framing is invertible.

For a flat index in this leading group at small positive horizontal scale, apply any local analytic annihilator of the group at fixed $t$. The resulting polynomial in the logarithm of the scale, with analytic coefficients, vanishes. Every coefficient vanishes by taking the first nonzero Taylor order. Thus the log-free boundary value is in the same growth group. Conversely all pullback indices have such boundary values by (2), since remaining base cup multipliers have at most polynomial-logarithmic growth and the vertical calibration is base-linear. As the framed group is constant along the small interval and has rank $\dim H(Y)$, invertibility proves that **its full index space is exactly the pullback**.

## Keeping the first-order scale

For an index $w$ in modified Chern coordinates use
$$
 s_w^Z(\tau,z)=(2\pi)^{-\dim Z/2}S_Z(\tau,z)
             z^{-\mu_Z}z^{c_1(Z)}\widehat\Gamma_Z w .
$$
Put $x=\varepsilon t$, and form
$$
 Z_{\varepsilon,w}(x)=
   e^{Tx/\varepsilon}\varepsilon^{\mu_Y}
   s_{p^*w}^X(\tau_X,\varepsilon/x).
$$
Locally uniformly on a sector about the positive $x$ axis away from zero,
$$
 Z_{\varepsilon,w}(x)\longrightarrow s_w^Y(L,1/x)\otimes\psi.          \tag{6}
$$
Indeed add $c_Y\log u$ to $L$ and take the radial equation in $u$. Its matrix for $u\partial_u$ is $-x M^\varepsilon(u)$, with residue $-x c_Y\cup$. After removing $u^{-x c_Y\cup}$ on the right the analytic transport normalized to the identity converges to that for $M^0$ by the same Taylor recursion, uniformly on compact $x$ sets, then by ordinary transport up to $u=1$. On the leading eigenspace (5) gives exactly the base equation.

The initial data before the $u$-exponential are
$$
 (2\pi)^{-b/2}x^{\mu_Y}
 \left[
   \left(e^{-L-c_Y\log x}\widehat\Gamma_Y w\right)
            \cdot e^{Tt}t^{-\mu_Y}R(t)
 \right],
$$
where the dot denotes base cup multiplication. This follows by commuting cup factors through the grading and using $\log x=\log t+\log\varepsilon$. Thus (2) gives the base initial data with no change of $w$. This proves (6), also for the $x$ derivative by holomorphy.

Let $P$ be the projector to the leading fiber line tensored with the identity. Project
$$
 \partial_x Z_{\varepsilon,w}=
   \left(-\frac{A^\varepsilon-T}{\varepsilon}+\frac{\mu_X}{x}\right)Z_{\varepsilon,w}.
$$
Since $P(1\otimes C-T)=0$, $P\mu_XP=\mu_Y P$ by skew-adjointness of the fiber grading on a simple self-adjoint eigenspace, and the limits span, (6) implies
$$
             P A_1 P=(c_Y\star_{\exp L})\otimes P_F .                 \tag{7}
$$
Here $P_F$ is the fiber projector. In particular the relative part of the Euler matrix cannot contribute an extra first-order scalar. The nearby group, after translation by $T$ and division by $\varepsilon$, has the limiting characteristic polynomial of the base.

## Passing a cut through the limit

Convergence on compact sets alone would not justify a growth condition at infinity. Fix a small angle $\theta$, and take any gap between projected heights on the base. For the constant generator $-e^{i\theta}(c_Y\star)$ choose a growth cut $a$ in the gap. Choose $\eta>0$ small and norms on the slow and fast sides in which the Hermitian parts are at most $a-3\eta$ and at least $a+3\eta$ respectively, by Jordan scaling. Block diagonalize $A^\varepsilon$ for the whole leading cluster and its complement via the analytic spectral projector and a constant change $I+O(\varepsilon)$. By (7) the scaled first block is the base generator plus $O(\varepsilon)$. Add the complement to the fast side. Its actual constant generator has Hermitian part bounded below by $c/\varepsilon$ in a fixed norm for some $c>0$, again by Jordan scaling at $\varepsilon=0$ before division. The remaining terms have norm $O(\varepsilon+1/s)$ for $x=e^{i\theta}s$.

For sufficiently small $\varepsilon$ and large fixed $s_0$, denote the slow and fast component norms by $S,F$. The cone $F\ge S$ is forward invariant on $s\ge s_0$. At equality away from zero, $(F^2-S^2)'>0$ by the stated strict bounds. Inside the cone $F$ grows at least at rate $a+\eta$. Hence a column with bound $O(e^{as})$ must satisfy $F<S$ throughout that tail unless zero.

The indices for this cut are constant for all small positive $\varepsilon$, by the gap and local constancy. They are pullbacks by the whole-group comparison. For each fixed such index, take (6) at every $s\ge s_0$. On the limiting base column $F\le S$, so the differential inequality for $S$ gives growth at most $a-\eta$. Thus the index belongs to the corresponding base prefix. Equality of dimensions gives equality of the two prefixes. Taking every separated cut completes the comparison. At a simple rightmost base value the first cut suffices, even with arbitrary coincidences in the slower spectrum.
