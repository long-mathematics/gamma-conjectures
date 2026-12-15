---
title: "Gamma Conjecture II"
subtitle: "Scalar growth criteria and the limits of a divisor-orbit approach"
date: "14 December 2026"
fontsize: 11pt
geometry: margin=23mm
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
toc: false
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{microtype}
  - \usepackage{xcolor}
  - \definecolor{NavyBlue}{RGB}{25,55,95}
  - \setlength{\emergencystretch}{3em}
---

## Status and scope

**This note does not prove Gamma Conjecture II in general, and establishes no new Fano case.** It gives a complete proof of a useful scalar criterion, an exact obstruction to a proposed construction using only divisor monodromy, and a calculation identifying the missing directions in a concrete remaining family. The scalar criterion is an elementary consequence of the established Stokes framework and categorical mutations; no claim of priority is made.

The earlier suggestion that global Gamma-I and a general exponential-period comparison would automatically settle Gamma II was too optimistic. The missing assertion is a compatibility between a specific integral structure, an exponential-growth filtration, and exceptional objects. It cannot be replaced by the existence of an integral lattice or by an Euler-pairing calculation.

The literature search conducted for this note found no general resolution as of the date above. In the 2026 global Gamma-I paper [HKLS], the Strategy-Theorem retains the simultaneous asymptotic identification in assumption (4.c). Its propagation theorem therefore cannot be used to omit that identification. The paper proves the del Pezzo cases by verifying its hypotheses geometrically.

## 1. Precise setting

Let $X$ be a smooth complex Fano manifold of dimension $d$. Assume its big quantum product is convergent and has a tame semisimple point $\tau$: multiplication by the Euler field has distinct eigenvalues $u_1,\ldots,u_N$, where $N=\dim H^{\mathrm{even}}(X,\mathbb C)$. Assume also that $D^b(X)$ admits a full exceptional collection of length $N$.

Write $s_E(z)$ for the Gamma-framed flat section associated with an object $E$, in the usual normalization in which the flat bilinear form satisfies

$$
\mathcal B(s_E,s_F)=\chi(E,F).
$$

Let $A_j$ denote the cohomological class corresponding to a normalized canonical solution $y_j$. Gamma II asks for a full exceptional collection with

$$
A_j=\widehat\Gamma_X\operatorname{Ch}(E_j).
$$

Here $\operatorname{Ch}(E)=\sum_p(2\pi i)^p\operatorname{ch}_p(E)$. This avoids ambiguities from the overall normalization of a displayed central connection matrix. The conventions and standard Stokes properties used below are those of [GGI, Sections 2.5-2.6 and 4.6].

Choose a real angle $\theta$ such that the numbers

$$
\lambda_j=\operatorname{Re}(e^{-i\theta}u_j)
$$

are pairwise distinct, and order them as

$$
\lambda_1>\lambda_2>\cdots>\lambda_N.
$$

Put $\phi=\theta-\pi/2$. Since

$$
\operatorname{Im}(e^{-i\phi}u_j)=\lambda_j,
$$

the phase $\phi$ is admissible and this is the upper triangular Stokes ordering. The canonical sections satisfy

$$
y_j(z)=e^{-u_j/z}(\Psi_j+O(z)),
\qquad
\mathcal B(y_i,y_j)=0\ (i>j),
\qquad \mathcal B(y_i,y_i)=1.
$$

Their asymptotic sectors have opening greater than $\pi$, so the ray $\arg z=\theta=\phi+\pi/2$ is inside them. A branch on the universal cover of $\mathbb C^\times$ is fixed throughout.

Define the scalar central charge and its growth rate by

$$
Z_E(z)=(2\pi z)^{d/2}(1,s_E(z))_X,
\qquad
\ell_\theta(E)=\lim_{r\downarrow0}r\log|Z_E(re^{i\theta})|.
$$

A nonzero constant factor or a fixed power of $z$ does not change this rate. Below we prove that the limit exists whenever $s_E\ne0$.

## 2. Scalar growth determines the last surviving exponential

**Lemma 2.1.** Let $s=\sum_jc_jy_j$ be a nonzero flat section, and let

$$
\kappa(s)=\max\{j:c_j\ne0\}.
$$

Then the scalar central charge of $s$ has growth rate $-\lambda_{\kappa(s)}$ along the chosen ray.

**Proof.** Let $e_j$ be the primitive idempotents of the semisimple Frobenius algebra. Distinct idempotents are orthogonal for the Poincare pairing, because

$$
(e_j,e_k)_X=(e_je_k,1)_X=0\qquad(j\ne k).
$$

Nondegeneracy implies $q_j=(e_j,e_j)_X\ne0$. Since $1=\sum_ke_k$, a normalized idempotent $\Psi_j=e_j/\sqrt{q_j}$ satisfies

$$
(1,\Psi_j)_X=\sqrt{q_j}\ne0.
$$

Thus the scalar projection onto the unit sees every canonical exponential. Set $\kappa=\kappa(s)$. For $j<\kappa$, along $z=re^{i\theta}$,

$$
\left|\frac{e^{-u_j/z}}{e^{-u_\kappa/z}}\right|
=\exp\left(-\frac{\lambda_j-\lambda_\kappa}{r}\right)\longrightarrow0.
$$

Consequently,

$$
Z_s(z)=(2\pi z)^{d/2}e^{-u_\kappa/z}
\left(c_\kappa\sqrt{q_\kappa}+O(r)
+O(e^{-\delta/r})\right)
$$

for some $\delta>0$ when faster terms occur. The bracket tends to a nonzero number, so it has no zeros for sufficiently small positive $r$. Taking $r\log$ of the absolute value gives $-\lambda_\kappa$. The contribution of the power of $z$ tends to zero. This proves both the formula and existence of the limit. $\square$

In particular, the possible rates of nonzero flat sections form the finite set $\{-\lambda_1,\ldots,-\lambda_N\}$. An exceptional object has a nonzero section because its self-pairing is one.

## 3. Semiorthogonality removes triangular ambiguity

**Lemma 3.1.** Let $a_1,\ldots,a_N$ and $b_1,\ldots,b_N$ be semiorthonormal bases for a bilinear form $B$, meaning that each has diagonal pairings one and pairings zero below the diagonal. Suppose

$$
b_i=c_i a_i+\sum_{k<i}d_{ki}a_k,
\qquad c_i\ne0.
$$

Then $b_i=\varepsilon_i a_i$ for signs $\varepsilon_i\in\{1,-1\}$.

**Proof.** For $i=1$, self-pairing gives $c_1^2=1$. Inductively assume $b_j=\varepsilon_ja_j$ for $j<i$. For each $j<i$, semiorthogonality gives $B(b_i,a_j)=0$. The term involving $a_i$ vanishes, and therefore

$$
\sum_{k<i}d_{ki}B(a_k,a_j)=0\qquad(j<i).
$$

The restricted Gram matrix is upper triangular with diagonal one and is invertible. All $d_{ki}$ vanish. The remaining self-pairing equation gives $c_i^2=1$. $\square$

The assumption of semiorthogonality is essential. A single-ray asymptotic estimate alone permits adding faster-decaying solutions. The lemma explains why a full exceptional collection eliminates those additions in the correct order.

## 4. A sufficient criterion using only scalar upper bounds

**Theorem 4.1.** In the setting of Section 1, suppose a full exceptional collection $(E_1,\ldots,E_N)$ satisfies

$$
\limsup_{r\downarrow0}r\log|Z_{E_i}(re^{i\theta})|
\le-\lambda_i\qquad(1\le i\le N).
$$

Then, after individual shifts, its Gamma-framed sections are exactly the canonical sections for phase $\phi=\theta-\pi/2$. In particular, Gamma II holds at that point and phase.

**Proof.** Expand $s_{E_i}=\sum_jc_{ji}y_j$. Lemma 2.1 says that the upper bound is equivalent to $\kappa(s_{E_i})\le i$. Thus $c_{ji}=0$ for $j>i$.

The sections $s_{E_i}$ form a basis: their Gram matrix is upper triangular with diagonal one, so they are linearly independent, and there are $N$ of them. Therefore the upper triangular matrix $(c_{ji})$ has no zero diagonal entry.

Both bases are semiorthonormal. For the Gamma basis this is Hirzebruch-Riemann-Roch in the Gamma normalization and exceptionality; for the canonical basis it is the Stokes property. Lemma 3.1 gives $s_{E_i}=\pm y_i$. Shifting an object by one changes its $K$-class and its Gamma section by a sign without affecting fullness or semiorthogonality. This gives the asserted equality. $\square$

The last upper bound is automatic, since $-\lambda_N$ is the largest possible rate of any nonzero flat section. Thus only $N-1$ nontrivial upper bounds are needed. The theorem does not require explicit leading constants or a separate computation of the Stokes matrix. Its input is still an exact asymptotic assertion about the prescribed Gamma sections.

### An exponential-integral form of the hypothesis

Suppose a scalar representation for an already specified $Z_{E_i}$ gives, along the chosen ray,

$$
|Z_{E_i}(re^{i\theta})|
\le C_i r^{-M_i}e^{-\lambda_i/r}
\qquad(0<r<r_0).
$$

Then Theorem 4.1 applies. For example, a Laplace representation with
$\operatorname{Re}(e^{-i\theta}W)\ge\lambda_i$ on its contour and a polynomial bound on the remaining absolute integral supplies such an estimate. The exact identification of this integral with the Gamma central charge is part of the required input. An integral with the same differential equation but an unidentified integration cycle is insufficient.

## 5. Distinct rates suffice without prescribing the order

**Theorem 5.1.** At the fixed tame point and generic ray, the following are equivalent:

1. Gamma II holds at phase $\phi=\theta-\pi/2$.
2. Some full exceptional collection has pairwise distinct scalar growth rates $\ell_\theta(E)$.

In the second direction, at most $N(N-1)/2$ adjacent mutations, followed by shifts, produce a collection realizing the canonical basis.

**Proof.** The first statement immediately implies the second by Lemma 2.1.

Conversely, let $(E_1,\ldots,E_N)$ have distinct rates. Write $\kappa_i=\kappa(s_{E_i})$. The labels $\kappa_i$ are a permutation of $1,\ldots,N$. If adjacent labels form an inversion $\kappa_i>\kappa_{i+1}$, apply a right mutation to the corresponding exceptional pair. On $K$-classes, using a convention differing from the alternate convention only by a shift, this replaces

$$
([E],[F])\longmapsto
([F],[E]-\chi(E,F)[F]).
$$

The first section has label $\kappa(F)$. The second still has label $\kappa(E)$, because the subtracted section has strictly smaller support index and cannot cancel the coefficient of $y_{\kappa(E)}$. Thus the labels swap, and no growth rate is lost.

Adjacent mutations preserve a full exceptional collection. Repeating the operation sorts the labels, with at most the inversion count $N(N-1)/2$ mutations. The sorted collection satisfies the hypotheses of Theorem 4.1, which completes the proof. $\square$

This is a reformulation of the missing compatibility, not a proof of its existence. A general solution would have to construct such a collection or prove that a suitable mutation sequence can separate all growth rates. When two objects have the same rate, the subtraction used above need not cancel their common leading exponential. The sorting proof gives no general procedure for resolving such ties.

Distinctness does not follow from fullness. For example, at a phase where the Gamma-II basis for $\mathbb P^1$ corresponds to $(\mathcal O,\mathcal O(1))$, the full exceptional collection $(\mathcal O(1),\mathcal O(2))$ has sections $y_2$ and $2y_2-y_1$, because $[\mathcal O(2)]=2[\mathcal O(1)]-[\mathcal O]$. Both have support index two and the same rate along the chosen ray.

## 6. Exact limitation of a divisor-orbit construction

Let

$$
H=H^{\mathrm{even}}(X,\mathbb Q),\qquad
A\subset H
$$

be the subalgebra generated by divisor classes, and let $\mathfrak m=A_{>0}$. Start with classes $v_1,\ldots,v_r$. Allow line-bundle tensoring and rational linear combinations of the resulting classes. These generate exactly

$$
M=Av_1+\cdots+Av_r.
$$

To see this, tensoring by a line bundle with first Chern class $D$ acts on the ordinary Chern character by multiplication by $e^D$. Conversely, the rational span of all these exponentials is an algebra and contains $D$ by the finite nilpotent logarithm

$$
D=\log(e^D)=\sum_{k=1}^{d}\frac{(-1)^{k+1}}k(e^D-1)^k.
$$

It therefore contains $A$.

Shifts, finite sums, cones, and mutations only form integral linear combinations of existing $K$-classes. They cannot enlarge the containing $A$-module. This assertion concerns those explicit operations; it does not include arbitrary direct-summand extraction, additional geometric functors, or general quantum monodromy.

**Theorem 6.1.** The minimum number of arbitrary cohomological seeds needed to generate $H$ under the preceding operations is

$$
\mu_A(H)=\dim_{\mathbb Q}(H/\mathfrak mH).
$$

For seeds required to come from exceptional objects, this is a necessary lower bound, not an existence theorem.

**Proof.** The images of any module generators must span the displayed quotient. Conversely, choose lifts of a basis of that quotient and let $M$ be the module they generate. Then $H=M+\mathfrak mH$. The quotient $Q=H/M$ satisfies $Q=\mathfrak mQ$. Since $\mathfrak m$ is nilpotent, iteration gives $Q=0$. This is the nilpotent form of Nakayama's lemma [Stacks]. $\square$

Gamma multiplication is invertible and commutes with divisor multiplication. The modified Chern character conjugates the action by a grading rescaling. Consequently the same dimension bound applies to Gamma-framed classes.

### Picard rank one

If the divisor algebra is generated by an ample class $h$, then

$$
A=\mathbb Q[h]/(h^{d+1}),\qquad
\mu_A(H)=\dim(H/hH).
$$

Hard Lefschetz decomposes even cohomology into strings under multiplication by $h$. Each primitive vector starts one string and contributes one dimension to $H/hH$. Hence

$$
\mu_A(H)=\sum_{p=0}^{\lfloor d/2\rfloor}
(b_{2p}-b_{2p-2})
=b_{2\lfloor d/2\rfloor}
=\max_p b_{2p},
$$

where $b_{-2}=0$.

Starting specifically from $\mathcal O_X$ gives only $A$, of dimension $d+1$. Thus a single structure-sheaf Gamma-I section, line-bundle Galois twists and mutations cannot supply a full basis whenever $\dim H>d+1$.

### A sharp check in a known case

For $Q^4\cong\operatorname{Gr}(2,4)$, the even Betti numbers are $(1,1,2,1,1)$. The divisor subspace has dimension five, whereas $H$ has dimension six and $\mu_A(H)=2$.

Writing $p$ for a suitably signed primitive middle class gives

$$
H=\mathbb Q[h]\oplus\mathbb Qp,\qquad hp=0.
$$

The two half-spinor bundles have ordinary Chern characters

$$
\operatorname{ch}(S_\pm)=\frac4{1+e^h}\pm\frac p2
=2-h+\frac{h^3}{12}\pm\frac p2.
$$

Thus $\mathcal O_X$ and one half-spinor supply two rational seed orbits spanning $H$. The standard spinor formulas and cohomology presentation are in [HK]; the identification with the Grassmannian is also discussed in [KP]. Gamma II is already known for this variety. The example obstructs a proposed proof strategy, not the conjecture.

## 7. A concrete remaining family: intersections of two quadrics

Consider

$$
X_n=Q_1\cap Q_2\subset\mathbb P^{n+2},\qquad
n\ge4\text{ even},
$$

with a smooth intersection. The existence of a full exceptional collection is recorded in [PS, Corollary 1.12]. Hu proves convergence and generic tame semisimplicity of big quantum cohomology, while small quantum cohomology is not semisimple [Hu]. These are therefore appropriate examples for the big-quantum formulation. No proof of Gamma II for this whole family was located in the present search.

The tangent-bundle sequence and degree give

$$
c(TX_n)=\frac{(1+h)^{n+3}}{(1+2h)^2},
\qquad \int_{X_n}h^n=4.
$$

Thus

$$
\chi_{\mathrm{top}}(X_n)
=4[h^n]\frac{(1+h)^{n+3}}{(1+2h)^2}.
$$

For completeness, the coefficient substitution $h=u/(1-u)$ in the residue gives

$$
[h^n]\frac{(1+h)^{n+3}}{(1+2h)^2}
=[u^n]\frac1{(1-u^2)^2}.
$$

If $n=2m$, the last coefficient is $m+1$. Lefschetz and duality put the only non-ambient cohomology in the even middle degree. It follows that

$$
\dim H=2n+4,\quad
\dim A=n+1,\quad
\dim H^n_{\mathrm{prim}}=n+3,\quad
\mu_A(H)=n+4.
$$

The last equality also follows directly from $H=A\oplus H^n_{\mathrm{prim}}$ and $hH^n_{\mathrm{prim}}=0$.

For $X_4\subset\mathbb P^6$, these numbers are particularly concrete:

| Quantity | Value |
|:--|--:|
| Total cohomology rank | 12 |
| Divisor-generated rank | 5 |
| Primitive middle rank | 7 |
| Minimum number of rational seed orbits | 8 |

The small Euler operator at the unit Novikov point has characteristic polynomial [Hu, Section 6.4]

$$
\lambda^{n+5}
\bigl(\lambda^{n-1}-16(n-1)^{n-1}\bigr).
$$

For $n=4$ it is $\lambda^9(\lambda^3-432)$. There are three simple nonzero eigenvalues and a zero generalized eigenspace of dimension nine. The criterion in Sections 4-5 must be applied after a tame big deformation, where that block splits. Knowing its splitting eigenvalues does not identify the corresponding Gamma sections.

The next concrete analytic target is to determine the growth rates of a specified full exceptional collection under such a deformation, with particular attention to the primitive directions. Theorems 4.1 and 5.1 describe exactly what estimates would finish that case. Those estimates have not been established here.

## 8. Why the Euler pairing cannot determine the Gamma normalization

There is a second, independent limitation on a formal proof. Define the cohomological involution by $a^\vee=(-1)^pa$ for $a\in H^{2p}(X)$. Up to a fixed nonzero dimensional factor, the Gamma pairing has the form

$$
[A,B)=c_d\int_Xe^{\pi i c_1(X)}A^\vee B.
$$

**Proposition 8.1.** A multiplicative cohomological unit $g$ with degree-zero component one preserves this pairing for every $A,B$ if and only if

$$
g^\vee g=1,
$$

or equivalently

$$
g=e^a,\qquad a^\vee=-a.
$$

**Proof.** Substitution puts $g^\vee g$ inside the integral. Nondegeneracy of Poincare pairing, and invertibility of $e^{\pi i c_1}$, show that equality for every $A,B$ is equivalent to $g^\vee g=1$. Taking the finite logarithm in the positive-degree nilpotent ideal gives $a^\vee+a=0$. Conversely this identity implies $g^\vee g=1$. $\square$

Therefore the pairing alone permits arbitrary multiplicative changes

$$
\widehat\Gamma_X\longmapsto e^a\widehat\Gamma_X,
\qquad a\in\bigoplus_{k\ge0}H^{4k+2}(X,\mathbb C).
$$

These include the cohomological degrees containing the Euler constant and odd zeta coefficients in $\log\widehat\Gamma_X$. Divisor cup-product compatibility does not remove this ambiguity, since cup multiplication by $e^a$ commutes with divisor multiplication. These changes need not preserve the grading calibration of the quantum connection; no such claim is made.

For $X=\mathbb P^1$, let $\int_Xh=1$, $h^2=0$. Its genuine Gamma class is $1-2\gamma h$. For every $a\in\mathbb C$, put

$$
\Gamma_a=1+(a-2\gamma)h.
$$

The two classes $\Gamma_a\operatorname{Ch}(\mathcal O)$ and $\Gamma_a\operatorname{Ch}(\mathcal O(1))$ have the same Gram matrix

$$
\begin{pmatrix}1&2\\0&1\end{pmatrix}
$$

for every $a$. Explicitly, in this dimension

$$
[a_0+a_1h,b_0+b_1h)
=a_0b_0+\frac{i}{2\pi}(a_1b_0-a_0b_1).
$$

Thus an Euler-matrix calculation does not fix the actual canonical connection columns. This is not a counterexample to Gamma II, and it implies no transcendence statement about $\gamma$.

## 9. What has and has not been achieved

The scalar upper-bound criterion and its mutation version have complete proofs above. The divisor-module obstruction, the exact rational seed count, and the pairing ambiguity are also proved. Their value is to identify requirements that a successful argument must satisfy and to reduce unnecessary normalization work.

The global assertion still missing is existence of a full exceptional collection whose Gamma central charges have distinct rates on a generic ray. Even constructing an integral basis in cohomology does not prove that it comes from such a collection. Conversely, merely having a full exceptional collection does not prove the required exponential cancellations.

Numerical agreement is particularly delicate here. A nonzero coefficient of a slower exponential dominates as $r\downarrow0$, however small that coefficient is. Numerical integration can suggest a contour or mutation sequence, but finite precision cannot certify the vanishing required by Theorem 4.1.

This attempt therefore leaves general Gamma Conjecture II open. It supplies a precise scalar target for further exponential-integral work and shows why new primitive input is necessary beyond a single structure-sheaf Gamma-I orbit.

## References

**[GGI]** S. Galkin, V. Golyshev, H. Iritani, *Gamma classes and quantum cohomology of Fano manifolds: Gamma Conjectures*, arXiv:1404.6407. Relevant parts: Sections 2.5-2.6 and 4.6. <https://arxiv.org/abs/1404.6407>.

**[HKLS]** J. Hu, H.-Z. Ke, C. Li, Z. Su, *Gamma conjecture II via global Gamma-I*, arXiv:2606.07418 (2026). Relevant parts: Strategy-Theorem, Remark 1.3, Theorems 3.7 and 3.10. <https://arxiv.org/abs/2606.07418>.

**[HK]** X. Hu, H.-Z. Ke, *Gamma conjecture II for quadrics*, arXiv:2103.15143. Relevant parts: Sections 3-4 and 6.2. <https://arxiv.org/abs/2103.15143>.

**[Hu]** X. Hu, *Big quantum cohomology of even dimensional intersections of two quadrics*, arXiv:2109.11469, version 2 (2022). Relevant parts: convergence and semisimplicity theorems; Section 6.4. <https://arxiv.org/abs/2109.11469>.

**[PS]** V. Przyjalkowski, C. Shramov, *Hodge level for weighted complete intersections*, arXiv:1801.10489. Relevant part: Corollary 1.12. <https://arxiv.org/abs/1801.10489>.

**[KP]** A. Kuznetsov, A. Perry, *Homological projective duality for quadrics*, arXiv:1902.09832. Relevant part: Example 2.3. <https://arxiv.org/abs/1902.09832>.

**[Stacks]** The Stacks Project, Section 10.20, *Nakayama's lemma*, Lemma 10.20.1(9)-(12). <https://stacks.math.columbia.edu/tag/07RC>.
