# Gamma II for ordinary Grassmann bundles

Proposed theorem, for independent review. Let $\pi:X=\operatorname{Gr}_B(k,V)\to B$ parametrize $k$-subspaces of a rank $r$ vector bundle on a smooth complex projective Fano base, $1\le k<r$. Assume $X$ is Fano. If $B$ has Gamma II on a convergent generically semisimple germ containing small parameters, **so does $X$**. The realizing collection can be obtained by mutations from the relative Kapranov construction.

This extends the insertion argument in [the rank-six paper, §3](../rank-six/main.tex). In that proof the total spaces of certain associated bundles and the base were homogeneous. Two inputs change here. We prove convergence by [running the formal projective factorization in both directions](convergence.md). We compute the limiting product using a **virtual** pushforward to the base. We include the normalization and the tail argument to specify precisely what is transferred. For the line case see also the different [projective proof](projective.md).

## 1. A comparison with a homogeneous flag bundle

Write $S$ for the tautological rank $k$ bundle on $X$, $p_i$ for the roots of $S^\vee$, $H=\sum p_i$, $c=c_1(B)$, $\rho=c_1(V)$, $f=k(r-k)$, $b=\dim B$. The relative first Chern class is $rH+k\rho$. Twist $V$ by a sufficiently negative line bundle before fixing notation, so that $V$ is a subbundle of a trivial vector bundle of rank $N>r$. Embed $B$ by its classifying map together with a projective embedding into
$$
    Z=\operatorname{Gr}(r,N)\times\mathbb P^M,\qquad
    Z'=\operatorname{Fl}(k,r;N)\times\mathbb P^M .
$$
Thus $X=B\times_Z Z'$. Both ambient varieties are smooth projective homogeneous, and the two horizontal embeddings are regular with the upper normal bundle pulled back from $N_{B/Z}$.

Use genus zero with $n\ge3$ ordered markings. Fix a free class $\beta$ on $B$ and $H$-degree $a$ on $X$. Write $M_X,M_B$ for the corresponding spaces of stable maps, using all lifts with these data, and $M_{Z'},M_Z$ for the ambient degrees. Write $q:M_X\to M_B$ for projection and stabilization. For products $\eta$ of fiber Schur classes at the markings, of total codimension $e$, put
$$
            D=f+r a+k\rho\cdot\beta .
$$
Then
$$
 q_*(\eta\cap[M_X]^{\rm vir})=
       \begin{cases}
          0 & e<D,\\
          b_\eta[M_B]^{\rm vir} & e=D .
       \end{cases}                                                 \tag{40a}
$$
In general a locally constant coefficient suffices.

Here are details of the use of virtual pullback. The square on moduli is Cartesian after taking the indicated open and closed degree parts. In fact the projected map on the unstabilized source factors through the universal contraction followed by the stable map to $B$. Conversely factorization of the stabilized map gives a map to the fiber product on the original source, still stable. These statements hold for families. If different base degrees have the same ambient image, first take their union in the bottom left and then restrict to the part $\beta$. The pullback obstruction theory for the lower horizontal embedding uses the sections of the pullback of $N_{B/Z}$ in obstruction degree. This bundle is generated as a quotient of $TZ|_B$, so $H^1$ vanishes on genus-zero trees. The upper theory is its pullback because contraction has derived pushforward of the structure sheaf equal to the structure sheaf. The normal obstruction maps correspond as well: over a square-zero extension the upper ideal is pulled from the lower and its image on the source is the pullback under contraction of the lower normal obstruction. Both normal triangles are the triangles of stable map theories over prestable curves. This gives the compatibility of the two pullbacks. See [the frame argument](frames.md#a-universal-diagram) and [Manolache, Theorem 4.1, Corollary 4.9, Proposition 5.4 and the proof of Proposition 5.22](https://arxiv.org/pdf/0805.2065v2#page=23).

Thus we may push forward from $M_{Z'}$ to $M_Z$ first, and then apply virtual pullback. All the Schur insertions have ambient lifts. The ambient spaces of maps are smooth of expected dimension since the targets have generated tangent bundles, and nodes smooth independently. In particular any component has a dense smooth-domain locus. The pushforward before pullback is zero for $e<D$ by dimension, and a scalar times each component for $e=D$. The lower pullback of the fundamental class is the virtual class. This proves (40a) without assuming that any base moduli space of $B$ is smooth.

### The section factor

For the saturated coefficient with just one output fiber test and $\beta\ne0$, we calculate over a general map $g:\mathbb P^1\to Z$ in each component. The classifying tautological bundle $W$ pulled back to this line has balanced splitting. Indeed its highest degree line gives a lift into the homogeneous projective bundle of lines of the ambient tautological bundle. On the general splitting stratum that degree is fixed. The morphism of Hom schemes for projection is a morphism of smooth schemes of finite type for the fixed degrees. Over the general point it has surjective differential at every lift, by generic smoothness on dominating components and omission of the others. Since the tangent of the total target is generated, the tangent sequence forces $H^1(\operatorname{Hom}(\ell,W/\ell))=0$ for a highest degree line $\ell$. Thus the degrees differ by at most one.

After twisting on $\mathbb P^1$ the bundle is $\mathcal O(1)^h\oplus\mathcal O^{r-h}$, $0\le h<r$ and $h\equiv\rho\cdot\beta\bmod r$. Put $s=\min(k,h)$ and $d_0=\max(k,h)$. The maximum possible degree of a $k$-subbundle is $s$ by the exterior power. For degree $s-u$ with $u\ge0$ the relative dimension equals
$$
                    D=f-s(r-d_0)+ru .
$$
Only smooth lifts contribute to a saturated pushforward. The ambient boundary has strictly smaller dimension and its fiber at the general marked map has dimension at most $D-1$, or is empty. Evaluation cycles of dimension $D$ can be computed using general representatives of the test at the fixed output fiber.

For $u=0$ all lifts are constant subspaces in the high summands after untwisting when $h\ge k$, and for $h<k$ they contain those summands with constant quotient in the trivial part. Their relative tangent summands have degrees at least $-1$, so evaluation gives the indicated Grassmannian with multiplicity one. This locus is complete: varying the constant subspace gives a projective family of smooth lifts. For $u>0$ a pushforward with $D>f$ is already zero. Otherwise $ru\le s(r-d_0)$ implies $u<s$ and $u<r-d_0$. At least $s-u$ summands of a lifted subbundle have degree one, and the value of the lift meets the high space in dimension at least $s-u$. This has Schubert codimension at least
$$
              (s-u)(r-d_0-u)>s(r-d_0)-ru ,
$$
the difference being $u(d_0-s+u)$. Thus the image has smaller dimension than $D$ and contributes zero. A boundary lift cannot have larger total subbundle degree than the maximum on the main component because the fiber bubbles have nonnegative hyperplane degree. The calculation applies to every ambient component with the given degrees.

With fiber Novikov variable one the resulting output class is
$$
       T_h=
       \begin{cases}
         (p_1\cdots p_k)^{r-h} & h\ge k,\\
         s_{((r-k)^h)}(p) & h<k .
       \end{cases}                                                 \tag{41}
$$
These are the top Chern classes for inclusion in the high space or containment of the high space, respectively. This coefficient depends only on $\rho\cdot\beta$ modulo $r$.

## 2. Scaled product and its convergence

Use the Schur lifts for the $k$ by $r-k$ rectangle. They split the grading into base and fiber codimension $K_B,K_F$. Write $\mu_B=K_B-b/2,\ \mu_F=K_F-f/2$. At vertical logarithm zero choose
$$
 Q_\epsilon^\beta=\epsilon^{c\cdot\beta}e^{L\cdot\beta},\qquad
 \tau_X=\sum_j\epsilon^{1-j}\pi^*\tau_j+
                   \epsilon a_0\widetilde h,\qquad
 D_\epsilon=\epsilon^{K_B}.                                       \tag{42}
$$
Here $\tau_j$ has base codimension $j$, and $\widetilde h$ is a generic linear combination of the elementary symmetric functions of $p$ of degrees $2$ through $k$, zero if $k=1$. These functions are Schur lifts. Transport the product by $D_\epsilon$, so the transported product of $v,w$ is $D_\epsilon(D_\epsilon^{-1}v\star D_\epsilon^{-1}w)$.

The transported product extends analytically to $\epsilon=0$ for $e^L$ sufficiently small in the ample direction and small $\tau,a_0$. To prove this, let two inputs have base codimensions $j_1,j_2$, the output have base codimension $o$, and take $l$ extra insertions of base codimensions $j'_i$, including zeros for the vertical perturbation. The exponent of $\epsilon$ is
$$
       m'=c\cdot\beta+l-\sum j'_i+o-j_1-j_2 .
$$
The base conditions, including the dual output, have total codimension at least $j_1+j_2+\sum j'_i+b-o$. Indeed the inverse of the Schur pairing adds only nonnegative base codimensions to the leading fiber dual, by inversion modulo the nilpotent ideal of positive base classes. The virtual base dimension is $b+c\cdot\beta+l$. For $m'<0$ the remaining fiber codimension is strictly less than $D$ of (40a), so the contribution vanishes. For $m'=0$ only the leading fiber dual contributes, and (40a) applies with equality.

For convergence, [the two flag towers](convergence.md#flags) give large-radius convergence of $X$. By the relative-degree estimate in that proof, with $rH+k\rho$ in place of the projective relative class, the vertical weight can be set to one for small horizontal weights and bulk. Explicitly $|H\cdot\alpha|\le C(1+c\cdot\beta+l)$ for a contributing class $\alpha$ over $\beta$, and a fixed ample degree on $X$ is bounded by a constant times this same expression. The absolute majorant at $\epsilon=1$ therefore works for $|\epsilon|\le1$ after transport, by nonnegativity of $m'$. Arbitrary mixed insertions with base codimension $j'$ scaled by $\epsilon^{1-j'}$ obey the same bound, using (40a) before imposing base factors. Thus at each nonzero $\epsilon$ there is an actual open analytic neighborhood, even for the possibly large entries in (42). Scaling bulk to zero connects to the same germ. This also proves the asserted analytic dependence with derivatives by taking slightly smaller parameter discs.

At exponent zero an extra pure fiber marking kills the term: its base marking is the unit and may be forgotten, by the fundamental-class axiom. The coefficient of (40a) descends along that forgetful map, which is proper with connected fibers. The same reasoning for a pure fiber input kills terms with $\beta\ne0$ or with extra marks. For zero base degree and three marks one obtains ordinary fiber quantum multiplication by that input. Indeed the family of vertical maps gives the equivariant fiber theory over $B$, and only its part of base degree zero remains. Thus multiplication by the fiber classes is the small Grassmannian multiplication. To determine everything by associativity it remains to multiply two base classes. At $\beta=0$ the answer is classical by the unit axiom on the fiber, and at $\beta\ne0$ formula (41) gives the base term multiplied by $T_h$ because the only fiber test is at the output.

Choose a small generic inverse angle $\theta$, put
$$
  \alpha_j=\frac{(k-1)\pi+2\pi j}{r},\qquad
  \lambda_j=e^{i\alpha_j},\qquad
  W=\{j\in\mathbb Z:|\theta+\alpha_j|<\pi\}.
$$
Exclude endpoints, so $W$ comprises $r$ consecutive integers. Fiber characters correspond to the $k$-subsets $J$ of $W$ and evaluate Schur lifts at their $\lambda_j$. This is the usual small Grassmannian presentation, or follows from [GGI, Remark 6.2.6](https://arxiv.org/pdf/1404.6407v4) and the simultaneous exterior eigenbasis below. At $J$ the class (41) has value $(\prod_{j\in J}\lambda_j)^{-h}$. In the first case use $(\prod_{j\in J}\lambda_j)^r=1$. In the second subtract $r$ from the first $h$ exponents in the numerator alternant and move those rows to the end. The sign is $(-1)^{h(k-1)+h(k-h)}=1$. Hence the limiting product is the direct sum of base products at
$$
              (L_J,\tau),\qquad L_J=L-i\left(\sum_{j\in J}\alpha_j\right)\rho .
                                                                    \tag{43}
$$
This calculation retains the exponentiated shifts. Their lifts are fixed next.

## 3. Lifts and the vertical estimate

For $J=(j_1<\dots<j_k)$ use
$$
  E_J=\Sigma_{(-j_a-k+a)_{a=1}^k} S^\vee,\qquad
  U_J=r\sum_{j\in J}\lambda_j,\qquad N_0=\binom{k}{2}.
$$
A negative last part of the weight means a determinant twist. Let $F_J$ solve
$$
 t\partial_t F_J=-r(H\star_{t^r})F_J,\qquad
 F_J\big|_{\rm initial}=t^{-rH}\widehat\Gamma(T_{X/B})\operatorname{Ch}(E_J)
$$
in the vertical theory, with the indicated full logarithmic initial term. Put $W_J(t)=(2\pi)^{-f/2} t^{\mu_F}(t^{-k\rho} F_J(t))$. On an open sector about the chosen ray,
$$
       e^{U_J t}W_J(t)=
        \exp_\cup\left(i\sum_{j\in J}\alpha_j\,\rho\right)
                  (\psi_J+O(1/|t|)).                                  \tag{44}
$$
Here $\psi_J$ are orthonormal fiber eigenvectors belonging to the indicated characters. The error is in the finite base coefficient algebra **before** applying a base grading.

We recall the details needed for the sector and the lifts. The projective solution $P(T)$ in [the Mellin formula (38)](projective.md#the-marked-vertical-solutions) satisfies
$$
      (2\pi)^{-(r-1)/2}T^{a-(r-1)/2-\rho}e^{rT}P_a(T)
             =r^{-1/2}+O(1/|T|).
$$
It suffices to extend this to closed subsectors of $|\arg T|<\pi$. For the system of the displayed components the constant part is the centered cyclic matrix with eigenvalues $r(1-\zeta)$, $\zeta^r=1$. The coefficient of $1/T$ is $\operatorname{diag}(a-(r-1)/2-\rho)+r\rho\,e_{r-1} e_{r-1}^{\mathsf T}$ in zero-based indexing, by the polynomial relation for $p$. Its Fourier diagonal is zero. In the Fourier basis remove the off-diagonal part with $I+K/T$ by division by the constant differences. For the resulting diagonal constant $B_0$ and remainder $R(T)=O(1/|T|^2)$ solve
$$
             v(T)=v_0-\int_0^\infty e^{-s B_0}R(T+s)v(T+s)\,ds
$$
with $v_0$ the specified limit on the zero line. Every nonzero diagonal value has positive real part. On the stated subsectors $\int_0^\infty |T+s|^{-2}\,ds=O(1/|T|)$, and all successive integrals are bounded by the corresponding powers divided by factorials. This gives the continued solution by uniqueness on the positive axis and analytic continuation. The construction works in the finite coefficient algebra.

Take $T_j=\lambda_j t$ with $\log T_j=\log t+i\alpha_j$. The chosen window ensures the common sector. By [Cotti and Varchenko, (7.19), Proposition 7.14 and Theorem 7.16](https://arxiv.org/pdf/2409.09657v1) the vertical solution equals
$$
           (2\pi i)^{-N_0}
              \frac{\det(P(T_{j_a})(p_i))_{i,a}}
                   {\prod_{i<l}(p_i-p_l)} .
$$
Indeed $T_j^r=(-1)^{k-1}t^r$ and passing to dual roots negates both divisor operators. Vertical maps are the associated family of maps into the Grassmannian, so the equivariant formula specializes by the Chern classes of $V$. At the initial term put $y_i=e^{2\pi i p_i}$. The Schur character is $\det(y_i^{-j_a})/\Delta(y)$ for $\Delta(y)=\prod_{i<l}(y_i-y_l)$. The extra factor
$$
       \frac{\Delta(y)e^{-\pi i(k-1)H}}{(2\pi i)^{N_0}\Delta(p)}
          =\left(\prod_{i,l}\Gamma(1+p_i-p_l)\right)^{-1}
$$
gives precisely the tangent correction by the reflection formula. This verifies the initial normalization.

The alternant lowers degree by $N_0$ and $k(r-1)-f=2N_0$. Substitution gives (44) with $\psi_J$ equal to $i^{-N_0}$ times the exterior image of the vectors with coefficients $r^{-1/2}e^{i\alpha_j((r-1)/2-a)}$. The signed pairing cancels the square of $i^{-N_0}$. The first $k$ power sums have joint eigenvalues the corresponding sums over $J$ by the exterior action, and separate the subsets by Newton identities. Hence every multiplication preserves these lines, including at a repeated $U_J$. Evaluation of the alternants at a subset kills every other line by finite geometric summation, and evaluating the unit fixes the characters as stated in §2.

## 4. Comparing all prefixes

Fix the ray as above, also separating distinct $U_J$ by projection. A cut strictly between projected values selects solutions decaying above that cut. We use the [two-kernel estimate](limits.md#exponential-cuts): weight by $e^{\mathrm{cut}\,|t|}$ and integrate forward on the stable and backward on the unstable subspace. Uniformly bounded spectral splittings with an exponential gap give a contraction on a sufficiently late tail for a uniformly $O(1/|t|)$ remainder. This proves the dimension, extension in parameters with a fixed gap, and local constancy of the cut in the calibrated indices. For the latter, tighten the weight inside the gap and transport over sufficiently short parameter paths in the two directions. The cost is at most an exponential with rate bounded by a constant times path length.

First take zero bulk. At the horizontal boundary the Euler operator is triangular in base degree with the small fiber Euler operator on the diagonal. The whole-group cuts persist. Their indices are the sums of the copies
$$
           \operatorname{Ch}(E_J)\,\pi^*H(B)
$$
above the cut. Indeed the log-free limiting matrix has columns for these copies given by
$$
  (2\pi)^{-b/2} t^{\mu_B}
     \left(e^{-L-c\log(\epsilon t)}\widehat\Gamma_B\,w\,W_J(t)\right)
$$
with an index $w$ on $B$, using the radial variable $u$ that changes $L$ by $c\log u$. The base grading acts on all the coefficients. The formula follows by the divisor equation since pullback multipliers commute with the vertical calibration. By (44) at the boundary these columns have the asserted exponential rates, and they are independent by the relative basis below. Conversely take a holomorphic annihilator of a cut and apply it to a fixed index in that cut. Its expression in the radial variable is a polynomial in $\log u$ with analytic coefficients, since the horizontal residue on the right is nilpotent cup multiplication. Vanishing for all small positive $u$ forces each log-free boundary value to be in the corresponding boundary cut. Invertibility of the log-free matrix gives equality by dimension. These whole-group index spaces stay fixed during variation of the scaled bulk in (42), since the transported Euler matrix tends uniformly to the fiber matrix.

Put $x=\epsilon t$ and denote calibrated columns by $s_I^X(t)$, with initial class $\widehat\Gamma_X I$ in the GGI normalization. For $U_J=U$ the limit at fixed nonzero $x$ near the ray is
$$
    e^{Ut}\epsilon^{\mu_B}s^X_{\operatorname{Ch}(E_J)\pi^*w}(t)
       \ \longrightarrow\
       e^{-x a_0 h_J}s^B_w(L_J,\tau,x)\otimes\psi_J,\qquad
       h_J=\widetilde h(\lambda_j:j\in J).                           \tag{45}
$$
To prove this, first take zero bulk and again vary $u$. In the transported equation the radial coefficient is $-x$ times transported multiplication by $c$, with residue $-x c\cup$ independent of $\epsilon$. After removing the logarithm, the normalized radial transport converges on compact $x$ sets: at Taylor order $l\ge1$ invert $l+\operatorname{ad}(x c\cup)$, whose inverse has norm $\le C/l$ by nilpotence. Taking $e^L$ sufficiently small gives a common positive radius greater than one for the coefficients in $u$. If their norms are bounded by $M R^{-l}$ for $R>1$, the scalar majorant solves $g'=CMg/(R-u)$, $g(0)=1$. Hence convergence passes to $u=1$. The log-free initial columns above with (44) give exactly the lifts (43), since $\epsilon^{\mu_B} t^{\mu_B}=x^{\mu_B}$. By §2 the radial transports tend to the base ones on the indicated lines. The subsequent scaled base bulk equations have the same limits, since the power in (42) cancels the base grading and $1/\epsilon$ in time. Finally transport in $a_0$ tends to multiplication by $\exp(-x a_0 h_J)$ on the $J$th line. The limit is locally uniform and holomorphic in $x$ on the indicated sector, so it holds for one derivative as well.

Let $A_X$ denote the Euler multiplication matrix. Analyticity and (42) give
$$
          D_\epsilon A_X D_\epsilon^{-1}
           =1\otimes A_F+\epsilon A_1+O(\epsilon^2)
$$
where $A_F$ is the small fiber Euler operator. The first correction is most easily computed **on an entire repeated eigenspace**. In the $x$ equation of the left side of (45), center by $U$ and project to the fixed eigenspace of $1\otimes A_F$ at $U$. The polar term in $\epsilon$ drops out exactly. The compression of $\mu_F$ is zero by [GGI, Lemma 2.4.4](https://arxiv.org/pdf/1404.6407v4#page=10), also at equal values, since the small fiber algebra is semisimple. The limiting columns span this eigenspace at each $x$. By (45) and its derivative, the compression of $A_1$ is therefore
$$
                    \bigoplus_{J:U_J=U}
                       (A_B(L_J,\tau)+a_0 h_J I).                  \tag{46}
$$
Choose small data tame at all the finitely many translated base points simultaneously. This is possible by analyticity and density, since each translation is an invertible divisor translation within the small-weight domain. Within an equal-sum group the elementary symmetric functions of degrees two through $k$ separate the subsets together with the shared sum. Thus $h_J$ are pairwise distinct there for a generic choice. Small generic $a_0$ and a choice of angle within the original open window now separate all projected values in (46). For $k=1$ no splitting is necessary beyond the base. Hence the total spectrum is simple for small $\epsilon>0$. Indeed project first to the analytic whole-group Riesz spaces, subtract their limiting scalars and divide by $\epsilon$. The limiting matrices (46) are simple. This supplies diagonalizers of the transported operators and inverses bounded uniformly down to zero.

For a cut inside the $U$ group discard the preceding **whole** groups, already in the cut. Its remaining index subspace in the direct sum of the $U_J=U$ copies is constant for small positive $\epsilon$. In centered $x$ coordinates the diagonalizers just obtained give a uniform projected gap at the selected cut, since the other groups recede at rate $1/\epsilon$. The perturbation from the grading is uniformly $O(1/|x|)$. Apply the two-kernel estimate on a common tail to any fixed index of this remaining subspace. The weighted supremum norm is bounded by a fixed multiple of the norm at the beginning of the tail, bounded by (45). The bound passes to the limit at every fixed point of the tail. Thus the index lies in the sum of the corresponding base prefixes in (46). Dimensions agree by the fixed-gap argument. All total prefixes are consequently the interleaved raw spans of the base prefixes in these copies.

## 5. Objects

Let $m=\max W$. Adding $m$ to every part of the weight of $E_J$ gives all partitions in the $k$ by $r-k$ rectangle exactly once. On each fiber, ordering by partition size therefore gives [Kapranov's collection in the form of Kuznetsov–Smirnov, Theorem 3.1](https://arxiv.org/pdf/1802.08097v3#page=9) up to a common determinant twist. Thus the functors $E_J\otimes\pi^*(-)$ are fully faithful and semiorthogonal in this order, by derived pushforward and fiberwise base change. They are full: in the common right orthogonal all pushforwards against the $E_J^\vee$ vanish, so by base change every derived fiber vanishes. In particular the copies of the base indices are independent and exhaustive, also directly by the fiberwise Chern character basis and Leray–Hirsch.

In copy $J$ take a realizing full collection for $B$ at the translated marking, using [GGI, Remark 4.6.3](https://arxiv.org/pdf/1404.6407v4#page=36). Choose entries successively in the total projected order, moving each left by right mutations of the intervening unselected objects through it. The selected one does not change. Unselected classes still agree up to sign with their original entries modulo the selected span. This realizes precisely the raw prefix spans of §4. The normalized line at each step is uniquely recovered up to sign by Euler orthogonality to its predecessors from the left and unit self-pairing. This proves the assertion.

The result iterates through Fano towers of ordinary Grassmann bundles. By duality $V\mapsto V^\vee$ it includes quotient conventions. In particular **any ordinary partial flag bundle in a vector bundle with Fano total space** has Gamma II if the base does. Indeed choose the specified subspaces from the smallest upwards, each time using the remaining quotient bundle. Each coarser partial flag space is a smooth projective image of the Fano total space, so is Fano by [Fujino–Gongyo, Theorem 4.7](https://arxiv.org/pdf/1003.1483v2#page=12). This uses only steps of the chosen partial flag in the categorical argument. The auxiliary full flag in [the convergence proof](convergence.md) can have additional steps and need not be assumed Fano.

## Exact test of the section factors

[The checker](grassmann.py) evaluates in the cyclotomic ring at a primitive $2r$th root and uses the complete symmetric recursion independently of the shifted alternant. For $h<k$ the Jacobi–Trudi matrix of (41) is lower triangular: its strictly upper entries have indices between $r-k+1$ and $r-1$ and are verified to vanish. The code checks the value of (41) in every residue class, the rectangle of categorical weights and separation by all elementary symmetric functions. Through rank 13 this gives 16,356 columns, 196,428 section tests and 1,033 groups of equal sums, the largest with 24 labels. See [the transcript](grassmann.log). These are finite consistency tests. The virtual pushforward, scaled convergence and uniform tail comparison need independent mathematical review.
