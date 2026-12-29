# A two-plane step in an odd orthogonal flag

29 December 2026. Proposed argument with AI assistance, for independent review.

Let $V_0$ be a complex quadratic space of dimension $2m+1$ with nondegenerate form. Use the indexing of $B_m$ by the dimensions of isotropic spaces. We obtain the following extension of [the calculation for lines on odd quadrics](README.md).

**Claim.** Suppose Gamma II holds for a partial isotropic flag $Y$ whose largest dimension is $a$. Allow $Y$ to be a point, with $a=0$. It then holds after adjoining an isotropic $(a+2)$-plane containing the last subspace, if $a+2\le m$.

Consequently it holds whenever the chosen dimensions, beginning from zero, increase by one or two at every step. There is no condition on the difference from the last dimension to $m$. More generally one can begin at **any** established largest quotient, refine to the left by ordinary Grassmannians and take any such sequence of steps to the right. The single steps and the final transfer use [Flag fibrations, the one-ray criterion and the orthogonal flag theorem](../flag-fibrations/main.tex). In particular the conclusion uses the analytic and categorical inputs there and the absolute two-plane argument. No assumption on numerical Gamma II for the total space is needed.

## 1. The coefficient ring and the character to be matched

Write $U$ for the last tautological space on $Y$, $V=U^\perp/U$, $n=m-a$, and
$$
     X=\operatorname{OG}_Y(2,V),\qquad F=\operatorname{OG}(2,2n+1).
$$
If $n=2$ this is the spin embedding of the maximal quotient of $B_2$ as a projective three-space. It is a projective bundle by the spin module described below, so the projective case of the flag theorem applies. Assume $n\ge3$. Write $N=2n-1$, $r=N-1$ and $D=2N-3$, as in the [absolute calculation](README.md). Use $H=x+y$ for the relative Plücker class, $x,y$ the roots of the dual relative tautological plane. The relative anticanonical class is $rH$.

The ambient spin module has a subbundle $\Sigma$ annihilated by all of $U$. It gives the Clifford module on $V$ with determinant parameter $\det U$. This follows in a hyperbolic splitting from the top exterior power in the spin model on $U\oplus U^\vee$. Put $d=c_1(\det U)$, write the formal roots of $V$ as $0,\pm u_1,\ldots,\pm u_n$, and put
$$
  R=\operatorname{im}\big(H^*(B\operatorname{SO}(2n+1),\mathbb C)
                    \longrightarrow H^*(Y,\mathbb C)\big),\qquad
  B=\prod_j2\cos(\pi u_j).
$$
Then $R$ is a finite local algebra, concentrated in even **complex codimensions**, and $\operatorname{Ch}(\Sigma)=e^{\pi i d}B$. The common Clifford kernel of the relative plane, twisted by its Plücker line, gives the relative positive spinor. Indeed in the splitting for the plane, the kernel has the determinant half-weight, and twisting gives the dual half-weight. With $X_i=e^{2\pi i x_i}$, $(x_1,x_2)=(x,y)$, its character is
$$
               e^{\pi i d}B\frac{X_1 X_2}{(1+X_1)(1+X_2)} .
$$
On the associated quadric of lines the negative spinor has character $e^{\pi i d}B/(1+e^{2\pi i h})$.

For the initial labels $E_{k,j}$ of [§4](README.md#4-the-framing-classes), let $D_i=0$ on ordinary labels $j>0$, and $D_i=\pi i d$ on spin labels $j=0$. Here the $i$ in the scalar $\pi i$ denotes the imaginary unit. Normalize a relative character by multiplying it by $e^{-D_i}$. This is a formal operation on cohomology and does not require a square root of $\det U$. The normalized characters are over $R$, in the free Leray module given by equivariant lifts of a homogeneous basis. This module embeds in cohomology on the total space since the lifts are part of a Leray–Hirsch presentation. We use the splitting principle only for symmetric expressions in the roots.

## 2. Vertical solutions

Take the small vertical parameter one at zero logarithm and horizontal curve degrees zero. For a normalized character $b$ use the vertical vector
$$
 W_b(t)=(2\pi)^{-D/2}t^{-\mu_Y}L_0(1/t)t^{\mu_X}t^{-rH}
                            \widehat\Gamma(T_{X/Y}) b.
$$
Here $L_0$ is the calibrated fundamental solution with the horizontal classical exponential removed. Use the analogous notation on the quadric. We recall the details of the [coefficient calculation for a two-plane step](../parabolic-orbits/main.tex), §5, as the parity will matter.

In graded lifts, $t^{-\mu_Y}$ removes the base grading, and the map $b\mapsto W_b$ is $R$-linear. Indeed one can commute the grading through the calibration using the dimension axiom, giving the vertical solution at connection parameter one with parameter $t^r$, multiplied on the output by the fiber grading $t^{\mu_F}$ and the constant $(2\pi)^{-D/2}$. In this convention the coefficient functions of the ungraded character are held fixed. The equation at infinity is
$$
          W'=(-A_F+\mu_F/t+O(t^{-2}))W.
$$
The last term is polynomial in $1/t$. A coefficient from equivariant multiplication raising base codimension by $j$ acquires $t^{-j}$. No term with $j=1$ occurs. Vertical stable maps and evaluations are associated to those on the fiber, so the coefficients are the corresponding equivariant pushforwards. These statements apply to the full vector.

Write $g_t$ for fiber integration in this basis, multiplying each coefficient of base codimension $j$ by $t^{-j}$. For actual classes $E_i,E_j$ with the indicated normalized characters $b_i,b_j$,
$$
    g_t(W_{b_i}(e^{\pi i}t),W_{b_j}(t))
               = e^{D_i-D_j}\operatorname{Ch}(\chi_{X/Y}(E_i,E_j)).       \tag{1}
$$
Indeed, after restoring both base gradings, the first acquires also the half-turn on coefficients, trivial on $R$. The calibration cancels by the two-point relation. The remaining half-turn dualizes the first Gamma factors and character, and contributes $e^{\pi i rH}$. Gamma reflection and relative Riemann–Roch give (1), with the codimension-$D$ pushforward factor $(2\pi i)^{-D}$. In particular one must first remove the odd base exponential from the spinor. Formula (1) is equivalently the relative Todd pairing of the two normalized characters.

For simple Euler values use an asymptotic basis normalized by the ordinary Poincaré form on the sector containing $\theta$ and $\theta+\pi$ from [§6](README.md#6-recovering-the-spectrum-and-both-flags). The $R$-valued solutions have the form $e^{-u_i t}(\psi_i+O(t^{-1}))$ with $\psi_i$ constant over the ground field. The sector construction works over $R$. To recall it, diagonalize the leading matrix and eliminate the off-diagonal $1/t$ term by $I+K/t$. The diagonal is zero by skew-adjointness. For the centered equation $y'=-(A_F-u_i)y+C(t)y$ with $C=O(t^{-2})$, take the Laplace transform of a Borel germ $b(s)$ added to $\psi_i$. The germ satisfies
$$
 (A_F-u_i-s)b=\widehat C(s)\psi_i+\widehat C*b,\qquad
 \widehat{t^{-k}}=s^{k-1}/(k-1)! .
$$
The inverse costs at most $O(1/|s|)$ at zero and $\widehat C=O(|s|e^{c|s|})$. Contraction on a small disk and then with a sufficiently large negative exponential weight on rays about $-\theta-\pi/2$ gives the solutions, since these rays miss all nonzero differences. At infinity the inverse is $O(1/|s|)$ too. Laplace integration yields the stated sector on both sides, with a positive angular margin. These estimates use any fixed finite-dimensional norm. Evaluating (1) in the limit on the two rays gives an upper unitriangular Gram matrix for this basis in decreasing height order. The simple spectrum of $F$ was established in [the absolute proof](README.md#6-recovering-the-spectrum-and-both-flags).

## 3. The two flags with coefficients

We need equality of the two flags over $R$ itself. Agreement after killing positive base classes would be insufficient.

Use the two series and the Wronskian identity of [§1](README.md#1-the-two-series) with the following substitutions. Replace each denominator $(z+j)^{N+2}$ in $F_d(z)$ by
$$
                 (z+j)\prod_a((z+j)^2-u_a^2).
$$
Use the same substitution in Gamma factors, that is, the product over the $N+2$ ambient weights. The equivariant formula follows on the same affine complete intersection from [Webb, Theorem 1.1.11](https://arxiv.org/pdf/2109.12223v2), with the orthogonal torus commuting with the frame group. The equation weights are unchanged, and the two column degrees are nonnegative on every lift meeting the stable locus. For the comparison with stable maps use [Ciocan-Fontanine and Kim, Corollary 7.3.2, Conjecture 6.2.1(ii)](https://arxiv.org/pdf/1304.7056v3#page=46). Apply the untwisted statement directly to the affine isotropy zero locus. It is a local complete intersection with smooth free stable locus as checked for the absolute formula. Its quotient is projective with isolated torus fixed points, and the anticanonical degree is $r$ times the determinant degree, or $N$ times line degree on the quadric. Thus all positive degrees have index at least two. The coefficients are nonlocalized before specialization, by projectivity and the regular alternating division. The comparison in torus equivariance determines the orthogonal one by restriction to the maximal torus.

For the quadric the relation in the lift module is $\prod_a(h^2-u_a^2)=0$, by the projective quadric formula or orthogonal complement of the line pair. Both roots $x,y$ satisfy it on the incidence space by pullback and interchange. As before multiplication by $x-y$ is injective on the submodule pulled back from the plane space. This verifies the alternating map. Integrating term by term gives the same Wronskian identity since the additional equation has weight $H$. Finite jets in the $u_a$ add only polynomial or logarithmic factors to the convergence estimates. The $J$ used here is the inverse of the vertical calibration at parameter one applied to the unit. Inverting the factored matrix for $W$ and multiplying it by $t^{-D/2}$ and the corresponding constant therefore gives this $J$. In particular the leading scalar on each primitive direction has nonzero reduction, since the unit has nonzero projection there.

Here are the estimates needed for the Wronskian. The [odd quadric vertical computation](../flag-fibrations/main.tex), in the sections on the scalar equation and Mellin integrals, gives the normalized structure sheaf with constant leading vector at the positive simple value $L=N4^{1/N}$. The expansion extends to $|\arg Z|<\pi+\pi/N$. In fact the preceding Borel construction for the column at $L$ works on any closed ray interval inside $|\arg s|<\pi/2+\pi/N$, since the other values minus $L$ lie outside that open interval. The solutions agree on overlaps by deformation and agree on the positive ray with the fastest solution of the same normalization. This last uniqueness follows from the gap after centering and the backward integral equation at infinity. Twisting uses the ordinary grading rotation on the fiber **after** evaluating the vertical calibration at $Z^N$. The coefficient parameters remain fixed. Thus it replaces $Z$ by $e^{-2\pi i k/N}Z$ and multiplies the output by $e^{2\pi i k\mu_Q/N}$.

For the spinor the Mellin kernel in the [odd quadric formula](README.md#2-simultaneous-estimates-on-the-quadric) is now
$$
 2\sqrt\pi\,4^{-s}
 \frac{\prod_a\Gamma(s+u_a)\Gamma(s-u_a)}{\Gamma(s+1/2)}
 \frac{B e^{2\pi i l s}}{1+e^{2\pi i s}}Z^{-Ns}.
$$
The pole at $1/2$ gives a nonzero constant times $Z^{-N/2}$ independent of the roots because $\Gamma(1/2+u)\Gamma(1/2-u)=\pi/\cos(\pi u)$. The shift to $\Re s=1/2+2/N$ crosses no further pole. Logarithmic derivatives are controlled on the same strict angular subsectors by Stirling on small circles in the roots. The scalar recovers the vector by the cyclic rows, since after grading they reduce at infinity to the ordinary rows and hence are invertible there. These are the same estimates as (3)–(5) of the absolute computation.

It follows by matrix inversion that the coefficients in the $J_Q$ expansion, in the basis of normalized Gamma-framed labels, have the asymptotics of (6) there with nonzero leading constants. The phases, derivative estimates and the two saddle selections in (7)–(8) are unchanged. The estimates for the integrals hold in a norm on $R$, since at zero there are at most powers of the logarithm, and the leading Gaussian at every selected saddle has invertible coefficient. In the framing calculation the only character change is $2^n\mapsto B$. In particular the correction to a spinor is still a combination over $R$ of labels with strictly greater growth on the same ray.

For precision about extracting a flag, at any positive cut project the Wronskian expansion of $J_F$ to the quotient by the span of the analytic columns above that cut. In the analytic expansion the quotient has lower exponential growth. Divide by the highest selected exponential with its scalar power, and take the limit. Invertibility forces the corresponding framing class to project to zero. Subtract that whole term in the quotient, then repeat. The two resulting spans agree since their reductions have the same dimension and their generators are independent modulo the maximal ideal. For the first ray these are prefixes of the positive half. For the second ray these are suffixes of the negative half.

Perform [the two sorting procedures](README.md#7-obtaining-the-ordered-objects) by relative mutations, starting at the relative bundles of the sorted, rotated collection in §5 there. At a crossing retain the type of each transported label. Indeed a coefficient for subtracting $E_j$ from $E_i$ has modified character in $e^{D_i-D_j}R$ by (1) with the two objects in the appropriate order. More explicitly, the coefficient is $\chi_{X/Y}(E_j,E_i)$ or $\chi_{X/Y}(E_i,E_j)^\vee$ respectively. Dualization negates $D_j-D_i$ and fixes $R$. Factoring $e^{D_i}$ after the move therefore gives a normalized character over $R$ again. Relative mutations exist by taking the cones with derived relative Hom coefficients. They commute with fiber restriction by proper perfect base change. The resulting perfect complexes form a full exceptional collection on each fiber.

These normalized characters have unitriangular pairing by (1) and the relative semiorthogonality. They have the two prescribed flags by the mutation rules. Successive left orthogonality on prefixes and right orthogonality on suffixes determine the corresponding lines over $R$ because the required triangular systems have unit determinant. The square of each remaining factor is one by (1), hence the factor is $\pm1$ in the local complex algebra. Restoring the actual characters proves
$$
           e^{u_i t}t^{-\mu_Y}R_i(t)
              = \pm e^{D_i}\otimes\psi_i+O(t^{-1})
$$
on an open sector about $\theta$. Here $R_i$ is the vertical section before removing the base grading, in the notation of the one-ray criterion.


## 4. The section sign

We check that for every base curve class $\beta$ the section operator at one acts on the corresponding primitive direction by $e^{-\langle D_i,\beta\rangle}$.

In $\operatorname{SO}(2n+1)$ the cocharacters are integer vectors in paired coordinates. By the multiplicativity and conjugation argument of [Flag fibrations, the base degree calculation](../flag-fibrations/main.tex), or [Iritani, §3](https://arxiv.org/pdf/1411.6840v2), their section operators at one are multiplications, and the signed permutations identify all unit cocharacters with the same involution. The parity of their sum on $\beta$ is $\langle d,\beta\rangle\bmod 2$. Indeed the spin lift and the square root of the determinant have the same closing obstruction around the equator in the spin group with central scalar.

Consider the unit cocharacter with bundle $\mathcal O(1)\oplus\mathcal O^{2n-1}\oplus\mathcal O(-1)$ on a line. The section with maximum tautological degree one consists of the positive summand together with a constant isotropic line in the middle. To see this, the two splitting degrees are at most one and zero, respectively, by the ambient bundle. At equality the positive summand is forced, and the second is constant modulo it. There is no room for vertical bubbles. The vertical tangent bundle on such a section is an extension with factors
$$
    (\mathcal O(-1)\oplus\mathcal O)^{\oplus(N-2)}
       \quad\text{and}\quad \mathcal O(-1),
$$
from the orthogonal quotient and the exterior square. In particular it is unobstructed. At the specified end evaluation gives the cycle $Z$ of planes containing a fixed isotropic line with multiplicity one. Its codimension is $r$. Lower tautological degrees decrease that codimension by multiples of $r$. The section element is therefore $[Z]+c$ for a scalar $c$.

Use Schubert labels $w\omega_2=\pm e_i\pm e_j$, $i<j$. At the negative reference line, $Z$ is the opposite Schubert variety of label $-e_1+e_2$. Indeed the opposite orbit of that point is contained in $Z$ and has the required dimension, since its length is $r$ as checked below. The Weyl element $v_1$ for the cominuscule node 1 changes the sign of the first coordinate only. This is $w_0 w_0^{P_1}$. By [Chaput–Perrin, Theorem 1.1](https://arxiv.org/pdf/2012.04938v1#page=2) specialized nonequivariantly at one, multiplication by $[Z]$ permutes the labels by that sign change. In particular its square is one. Since $1,[Z]$ are independent and the section element also squares to one, $c=0$.

The negative eigenspace has the following basis in the indicated order, where $\sigma$ denotes the Schubert class.
$$
    v_b=\sigma_{e_1+b}-\sigma_{-e_1+b},
    \qquad b=e_2,e_3,\ldots,e_n,-e_n,\ldots,-e_3,-e_2 .
$$
In that order the first terms have lengths $0,\ldots,r-1$ by simple reflections increasing the length. The negatives of the corresponding labels in reverse order give the second terms, with lengths $r,\ldots,2r-1$ by Poincaré duality. Multiplication by $H$ acts as a weighted cyclic shift with coefficients
$$
          1,\ldots,1,2,1,\ldots,1,-2,
$$
the first 2 at $b=e_n$. In detail the negative space is invariant and has one generator in each residue degree. Use [Buch–Mihalcea, Theorem 8.1](https://arxiv.org/pdf/1303.6013v1#page=22) on the first terms. Before the last step the next positive-first label occurs by a simple reflection of pairing one, or two at the short root. Its negative-first partner has length too large. At the last step $e_1-e_2$ reflects to $-e_1+e_2$ by the long simple root with pairing two, contributing $-2$ on the difference. To reach $e_1+e_2$ instead requires changing the sign of coordinate two, a short-root reflection of degree two. Its length change would have to be $1-2r$, whereas it is $1-r$. This excludes the quantum shortcut. These are all possible terms on the negative space.

Consequently there $H^{\star r}=-4$. In (7) of the [absolute proof](README.md#3-the-two-lists-of-exponential-terms) precisely the $r$ spinor labels have $(u_i/r)^r=-4$. Indeed a positive distance $j$ could give the same modulus only at $j=N/3$, an odd integer when it occurs. That gives $+4$. Since the spectrum is simple, the sign is negative exactly on the spinor labels. This proves the required match for every $\beta$.

All the hypotheses of the one-ray transfer are now in place. There is no vector-bundle restriction in its proof beyond the use of perfect relative kernels with the indicated fiberwise collection. For these kernels the relative Hom, projection formula and base change argument are the same. This proves the claim.

## Tests and scope

Run the [section test](relative.py) from this directory with Python and python-flint, using the versions in the [repository](../requirements.txt). It constructs the entire divisor matrix, checks commutation, the ordered shift, and equality of the negative space with the kernel of $H^{\star r}+4$ in ranks 3 through 12. The [output](relative.log) is a consistency check. The uniform proof uses no extrapolation. An independent audit should check the half-turn after normalization, the equivariant comparison on the isotropy zero locus and the contour margins in the two windows. Longer jumps need a separate argument.
