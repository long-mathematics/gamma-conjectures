# Lines on even quadrics

29 December 2026. Proposed theorems with AI assistance. Independent mathematical review is outstanding.

Let $Y=\operatorname{OG}(2,2n)$ for $n\ge4$. Put
$$
 N=2n-2,\qquad r=N-1,\qquad D=2N-3=2r-1,\qquad p=r/N.
$$
Thus $Q^N$ is the quadric of isotropic lines in the same vector space, $Y$ is its Fano variety of lines, $D=\dim Y$, and $c_1(Y)=rH$ for $H=c_1(U^\vee)$ with $U$ the tautological plane. At the small point take Novikov parameter one with logarithm zero.

**Proposed results.**

1. The small-point categorical Stokes comparison of [Sanda–Shamoto, Definition 5.2](https://arxiv.org/pdf/1705.05989v2#page=32) holds, including the entire zero block. Its category may be taken equivalent to the derived category of the Dynkin quiver $D_n$. Consequently the integral decomposition of [Iritani, Conjecture 2.13](https://arxiv.org/pdf/2307.15938v1#page=9) holds there and along the anticanonical line. This part does not assume integrality of nearby individual columns.
2. With the numerical Gamma II result for rational homogeneous spaces of [the flag-fibration argument](../flag-fibrations/main.tex), [Gamma Conjecture II of Galkin, Golyshev and Iritani (GGI)](https://arxiv.org/pdf/1404.6407v4#page=35) holds on the generically semisimple germ. The extra input required here is integrality of the individual Gamma-framed indices at nearby tame points. The [central argument](collection.md) explains why no assumption about a preferred integral basis of the $D_n$ summand is needed.

The proof has three ingredients. The even quadric supplies an invariant Wronskian and an odd quadric supplies the anti-invariant equation. A [third-order calculation](collision.md) separates a further collision in the invariant part, with triality used at rank four. The [categorical comparison](collection.md) orders the rectangular part of Kuznetsov–Smirnov and keeps the residual category between the two ray groups.

## 1. Spectrum, with the sign fixed

Use $H=x+y$, $P=xy$ for the roots of $U^\vee$. Write $\gamma=\prod_{a=1}^{n-2}w_a$ for the signed Euler class of $U^\perp/U$ with roots $\pm w_a$. The diagram involution interchanging the two spin nodes negates $\gamma$. We use [Perrin–Smirnov v2, Corollaries 5.3 and 5.8](https://arxiv.org/pdf/2112.12436v2#page=27), with
$$
 E_j=\sum_{b=0}^j x^{2b}y^{2j-2b},\qquad
 P\gamma=0,\quad \gamma^2=(-1)^{n-2}E_{n-2},\qquad
 (H^2-P)E_{n-2}-P^2 E_{n-3}+4qH=0.                         \tag{1}
$$
The last three relations are in the presentation with generators $H,P,\gamma$, with $q=0$ classically. Here symmetric expressions in $x,y$ denote polynomials in $H,P$ before substitution in the presentation.

**Sign caution.** In that version the sign obtained by setting $P=0$ in (5.17) and taking $H\ne0$ is $H^r=-4q$. In the root computation following (5.23) one instead finds $+4q$. We use the presentation (5.17) and give the count directly. The anti-invariant Chevalley calculation below checks the sign independently. Changing it would change the angular marking.

At $q=1$ the quotient at $H=0$ has dimension $n$, with $P^{n-1}=P\gamma=0$ and $\gamma^2=(n-1)P^{n-2}$. There are also the following points with $H\ne0$.

* At $P=0$, take $H^r=-4$ and either nonzero sign of $\gamma$. There are $2r$ points.
* For $d=1,\ldots,n-2$ take $y/x=\exp(2\pi i d/N)$ and $x^N=y^N=-4H$. There are $r$ choices for each ratio, with $\gamma=0$. Indeed $E_{n-2}=0$ since $x^2\ne y^2$, and the left side of the last equation without its quantum term equals $E_{n-1}+P E_{n-2}=-4H$. The ratios already account for unordered pairs.

These points together with the quotient at zero account for $rn+n=2n(n-1)$, the Weyl quotient size. By the Chinese remainder theorem they exhaust the algebra. Thus $A_Y=c_1(Y)\star_0$ is diagonalizable, including at zero, although the zero factor of the algebra is nonreduced. Its multiplicity there is $n$. For the spectrum write
$$
 R_0=1,\qquad R_d=2\cos(d\pi/N)\quad(1\le d\le n-2),\qquad
 u_{kd}=r(4^{1/N}R_d)^{1/p}e^{(1-2k-d)\pi i/r}.              \tag{2}
$$
Use $d>0$ once and $d=0$ twice, with the two spin labels. Indeed in the ratio case $H^r=-4(1+e^{2\pi i d/N})^N$, and (2) takes all roots as $k$ runs modulo $r$. Apart from the two spin labels the only equality is $d=N/3$ with $d=0$ when $3\mid N$. Here $d$ is even and the values coincide for the same sum $2k+d$ modulo $2r$.

## 2. The labels and rays

Write $S_Y^\pm$ for the positive spinor bundles of highest weights $\omega_{n-1},\omega_n$ in either order. Use the following bundles and sums.
$$
 E_{k,d}=\operatorname{Sym}^{d-1} U^\vee(k)\quad(1\le d\le n-2),
 \qquad E_{k,0}^{\pm}=S_Y^\pm(k-1),\qquad m=2k+d .
$$
Let $B_X(E)=\widehat\Gamma_X\operatorname{Ch}(E)$, with modified Chern character as in GGI. Set $t=s e^{i\Theta}$, $s>0$, $\Theta=\theta+\sigma\pi$ for $\sigma=0,1$, with $0<\theta<\pi/(2r)$ sufficiently small and generic. The two lists are
$$
 I_\sigma:\quad 3-n\le m-\sigma r\le n-1,\qquad 0\le d\le n-2,           \tag{3}
$$
counting both spin labels. The combined interval for $m$ has length $2r$ in integers, so for each row it gives all $k$ modulo $r$. The positive growth rates $\Re(e^{i\Theta}u_{kd})$ on this ray are exactly those of $I_\sigma$. Each distinct value has a different rate, allowing only the forced equalities in (2).

Use the notation $M_X(t)=(S_X(1/t)t^{\mu_X}t^{-c_1(X)\cup})^{-1}$ from [the odd case](../odd-lines/), so $M_X'=M_X(A_X-\mu_X/t)$ and $J_X=t^{-\dim X/2}M_X1$. For either ray, we shall test the following implication.

> Suppose a linear functional $\ell$ on the constant framing space satisfies $\ell M_Y(s e^{i\Theta})v=O(e^{c s})$ for every fixed $v$, with $c>0$ strictly between rates. Then $\ell$ kills the classes $B_Y(E)$ of all the labels in (3) of rate greater than $c$.

The cut may be below the least positive rate. We prove this first on two parts of cohomology and then at the remaining collision. It suffices throughout to allow polynomial factors in the bound.

## 3. The anti-invariant equation

Let $V^-$ be the anti-invariant part under the involution above. It has basis
$$
                        \gamma,\ H\gamma,\ldots,H^r\gamma
$$
in ordinary cohomology. Here is a direct calculation of the basis and its quantum divisor. Index Schubert classes by the orbit of $\omega_2=e_1+e_2$, the roots of $D_n$. For $i<n$ put
$$
 B_i=[e_i+e_n]-[e_i-e_n],\qquad C_i=[-e_i+e_n]-[-e_i-e_n] .
$$
These differences furnish the entire anti-invariant basis. The order by codimension is $B_1,\ldots,B_{n-1},C_{n-1},\ldots,C_1$, one in each degree $n-2,\ldots,3n-5$. In fact the length for a positive root is $r-\operatorname{ht}(\alpha)$ and for a negative one $r-\operatorname{ht}(\alpha)-1$. This follows by the chain of simple reflections from the highest root, with the step through a simple root to its negative counted once. Alternatively use [Perrin–Smirnov, §4](https://arxiv.org/pdf/2112.12436v2).

For [quantum Chevalley](https://arxiv.org/pdf/1303.6013v1#page=22), two distinct labels of inner product one are joined with coefficient one at length change $1$ or $1-r$, and opposite labels with coefficient two at $1$ or $1-2r$, with $q$ specialized to one. Indeed a difference at a root reflection is the root times the coroot degree, giving exactly these alternatives in this simply laced orbit. Invariant rows cancel on differences. Classical multiplication by $H$ takes successive entries of the list to the next with coefficient one except at $B_{n-1}\to C_{n-1}$, where the opposite signs of $e_n$ give $-2$. On this basis the only quantum additions are $C_2\to B_1$ and $C_1\to B_2$, both with coefficient one. These follow from the same-sign inner products and the length changes. Since $\gamma$ is a nonzero multiple of $B_1$ by (1) in its first possible degree, we obtain
$$
 H\star(H^j\gamma)=H^{j+1}\gamma
              -2\,\mathbf1_{j=r-1}\gamma-2\,\mathbf1_{j=r}H\gamma ,
                  \quad 0\le j\le r,\quad H^{r+1}\gamma=0.               \tag{4}
$$

Identify $H(Q^r)\to V^-$ by $I(h^j)=H^j\gamma$. The grading agrees since $D-r=2(n-2)$. Equation (4) is exactly the odd quadric equation at $q=-1$. With $Z=e^{\pi i/r}t$ the calibrated identity is
$$
           t^{-r/2} M_Y(t)\gamma
                       = I\left(e^{-\pi i h} J_{Q^r}(Z)\right).          \tag{5}
$$
To see the lift, put $G=e^{\pi i\mu_{Q^r}/r}$. Conjugating $e^{\pi i/r}A_{Q^r}$ by $G^{-1}(\cdot)G$ negates precisely the quantum terms in (4). On $V^-$ the inverse flat matrix is therefore $I e^{-\pi i h\cup} M_{Q^r}(Z)G I^{-1}$. The left exponential restores the degree-zero logarithmic term. After removing the grading, the series starts with the identity at zero and the positive powers are determined uniquely by the regular singular equation with nilpotent residue. Apply this formula to the unit of the quadric and use $G1=e^{-\pi i/2}1$. This proves (5).

Up to an overall choice of orientation the half-spin character difference is
$$
 \operatorname{Ch}(S_Y^+-S_Y^-)=e^{\pi iH}
                   \prod_{a=1}^{n-2}(e^{\pi i w_a}-e^{-\pi i w_a}).
$$
After extracting $(2\pi i)^{n-2}\gamma$, the remaining product of $\sin(\pi w_a)/(\pi w_a)$ can be calculated at $xy=0$ by (1). The combined list of squares $x^2,y^2,w_a^2$ has all positive elementary symmetric polynomials zero classically, so the remaining product here is $\pi H/\sin(\pi H)$. In the tangent Gamma factor one can likewise set $x=H$, $y=0$. The normal sequences give
$$
 \widehat\Gamma_Y\big|_{(H,0)}
   =\frac{\Gamma(1+H)^{N+1}}{\Gamma(1+2H)}
                       \frac{\sin(\pi H)}{\pi H} .
$$
These substitutions mean multiplication by $\gamma$ after symmetric evaluation. Thus
$$
 B_Y(E_{k,0}^+-E_{k,0}^-)
   =\pm(2\pi i)^{n-2} I\!\left(e^{-\pi i h}B_{Q^r}(\mathcal O(k))\right).
                                                                    \tag{6}
$$
Apply the simultaneous line and spinor estimates of [the odd quadric calculation, §2](../odd-lines/) with dimension $r$, to $Z$ in (5). Use the $r$ indices $[2-n,n-2]$ or $[1,r]$ and spinor twists $1$ or $n-1$ on the two respective rays. For the lines $|1-2k+\sigma r|\le r$, giving the required strict sector margin. The spinor is in its Mellin sector. In the inverted matrix expansion the extra spinor term has just polynomial growth. The line terms of positive rate are precisely the $d=0$ entries in (3), each with nonzero leading coefficient and its own distinct rate on this anti-invariant space. Taking the largest rates successively in (5) proves that $\ell$ in §2 kills all the corresponding differences (6) above the cut.

## 4. The invariant equation

On $Q^N$ use the hyperplane subspace spanned by $1,h,\ldots,h^N$. Its complement is the middle primitive line, anti-invariant under the orthogonal involution. On the invariant space quantum multiplication and the unit series are exactly the formulas of [the odd case, §§1–2](../odd-lines/) with dimension $N$ now even. Indeed the same polar hyperplane count computes the two corrections, grading allows no others there, and the primitive direction cannot enter by symmetry. The invariant eigenvalues are simple, with the extra zero direction in the complementary space omitted. In the spinor formula use the sum of the negative half-spinors on the quadric. Its modified character is $2^n/(1+e^{2\pi i h})$ by the Clifford exact sequences. The total spin module has dimension $2^n$. The scalar Mellin equation, upward contour and residue proof use just the hyperplane relation, $\int h^N=2$ and that character. The line-sector proof by the principal pole applies on the invariant subsystem. Equivalently use [Chow, Proposition 7.3](https://arxiv.org/pdf/2501.13221v3) and [GGI, Proposition 3.4.8](https://arxiv.org/pdf/1404.6407v4) on the whole quadric and then restrict.

For clarity the transform and its inputs in this parity are
$$
 \begin{split}
 F_d(h)&=\frac{\prod_{a=1}^{2d}(2h+a)}{\prod_{a=1}^d(h+a)^{N+2}},
       \qquad J_Q(Z)=Z^{Nh}\sum_{d\ge0} Z^{Nd}F_d(h),\\
 T&=t^p u^{1/N},\qquad Z=e^{\pi i/N}T,\qquad
 \mathcal A(v\wedge w)=\frac{v(x)w(y)-w(x)v(y)}{x-y},\\
 J_Y(t)&=\frac{e^{-\pi iH}}{\Gamma(1+H)}
       \int_0^\infty e^{-u}\mathcal A
       \left(\frac{T}{N}\frac{d}{dT}J_Q(Z)\wedge J_Q(Z)\right)\,du .
 \end{split}                                                         \tag{7}
$$
The rank-two presentation has $N+2$ coordinates in each column and the same three quadratic weights. The stable-locus argument using [Webb, equation (9)](https://arxiv.org/pdf/2109.12223v2) and [Zhou, Theorem 1.12.2](https://arxiv.org/pdf/1911.02745v2) in §1 of the odd case proves (7) on $Y$. It does not require the entire cohomology of $Q$ to be generated by the hyperplane, only that its two hyperplane substitutions satisfy the nilpotence relation on the line flag. Both do. The resulting series lies in the invariant subspace.

Use respectively the $N$ line indices
$$
             K_0=[2-n,n-1],\qquad K_1=[1,N],
$$
and the summed negative spinor at twist $l=1,n-1$ respectively. The estimates hold simultaneously throughout $|\arg T-p\Theta|\le\pi/(2N)$ with room to spare, since $|1-2k+\sigma r|\le N$ and $N\arg Z-2\pi l$ is within $\pi/2$ of $-\pi+r\theta$ or $r\theta$. Inverting the fundamental matrix on the hyperplane subspace gives scalar coefficients
$$
 f_i(T)=c_i T^{-N/2} e^{a_i T}(1+O(1/|T|)),\quad
 a_k=N4^{1/N} e^{(1-2k)\pi i/N},\quad a_*=0,\quad c_i\ne0,
$$
where the star denotes the spinor sum. Pairing two different coordinates gives $W_{ij}=(T/N)(f_i'f_j-f_i f_j')$ with nonzero leading coefficient at power $T^{1-N}$.

For two lines with indices $k<k+d$, or a spinor sum and a line $k$ at $d=0$, the exponential coefficient is $a=N4^{1/N}R_d e^{(1-m)\pi i/N}$. Extend the cosine formula to $d\ge n-1$ here. The test for a positive saddle is $a\ne0$ and
$$
                 |\arg(a e^{ip\Theta})|<p\pi/2
$$
in principal absolute argument. It selects (3) exactly. Indeed $|1-m+\sigma r|\le N-d$. For $d<n-1$ the test gives $|1-m+\sigma r+r\theta/\pi|<r/2$. For $d=n-1$ the pair is opposite, and for $d>n-1$ the negative cosine puts the argument at distance at least $d\pi/N$ from zero before perturbation. Conversely for (3) the integral endpoints $(m\pm d)/2$ belong to the respective windows. For each selected pair rotate $u=s e^{i\beta} v$, where $\beta=\arg(a e^{ip\Theta})/p$. The phase is $s e^{i\beta}(|a|v^{1/N}-v)$ with unique nondegenerate maximum at $(|a|/N)^{1/p}$. The calculation in §3 of the odd case gives
$$
              \int e^{-u} W_{ij}(T)\,du
                        =s^{-D/2} e^{t u_{kd}}(C_{ij}+o(1)),
                            \qquad C_{ij}\ne0 .                        \tag{8}
$$
The same bounds on the small endpoint and large tail apply. Unselected pairs give at most polynomial growth, by rotation to strict decay if $a\ne0$, or directly on the ray when $a=0$.

The character determinant for a line pair gives $-2\pi i B_Y(E_{k,d})$, and for a spinor sum and line gives up to a nonzero scalar
$$
            B_Y(E_{k,0}^+ + E_{k,0}^-)
                 +\text{a combination of faster line pairs}.
$$
In fact $\operatorname{Ch}(S_Y^++S_Y^-)=2^n e^{2\pi iH}/((1+e^{2\pi i x})(1+e^{2\pi i y}))$ from the spin weights. The determinant recurrence in §4 of the odd case gives corrections with endpoints $a,k$ with $k<a<l$ for $k<l$ and $l\le a<k$ for $k>l$. Their sums are closer to $1+\sigma r+r\theta/\pi$ than $2k$ on the same side and satisfy (3). For $\sigma=0$ use $3-n\le2k\le n-1$ and $l=1$. For $\sigma=1$ use $n\le2k\le3n-4$ and $l=n-1$. In either case $1\le |a-k|\le(n-2)/2<N/3$, hence the radius also increases strictly.

Thus $\ell$ kills the invariant labels above the cut by decreasing rates in (7), except that at $d=N/3$ the line pair and spinor sum must be separated. The [collision calculation](collision.md) proves this separation, including the $D_4$ exception. Combining sums and differences proves the implication of §2. The [categorical argument](collection.md) finishes the comparison.

## Verification and risks

Use Python with python-flint and assertions enabled. Run **python3 check.py** here, or **python3 verify.py --only lines/** from the repository root for both parities. See [the checker](check.py) and [expected output](check.log).

* In the cubic calculation, the coefficient formula shows $p_j(N+1,-N/2-i)$ has degree at most $2j$ in $N$ for fixed $i$. The proposed $b_i$ have degree at most $2i$. After clearing the outer denominator in the recurrence the maximum degree tested is eight, so evaluation at nine distinct integers proves the polynomial identities. A separate expansion uses $\alpha^2-\alpha+1=0$ to form the first four normalized coefficients.
* From rank four through 100 the angular test with $r\theta/\pi=1/4$ and the two sum windows give the same labels, including all 3,333 triple groups across these examples. Check every correction, the helix rotation, and through rank 18 all shifted weight tests including ties. Other rate coincidences at a special sample angle are immaterial to the test and can be avoided in the proof.
* In ranks four through 12 build both divisor matrices from [the Cartan computation](../homogeneous/rootdata.py). Check the entire anti-invariant matrix in the indicated basis, the dimension of the kernel, the characteristic polynomial of $H\star$ and the first ten scalar coefficients of $J_Y$. For the last calculation take $N=r+1$ in [the independent flat recurrence](../odd-lines/check.py). For the characteristic polynomial write it as $x^n P(x^r)$. The predicted square $P(v)^2$ is $(v+4)^4$ times the characteristic polynomial of multiplication by $-4(1+z)^N$ on $\mathbb Q[z]/(1+z^2+\cdots+z^{N-2})$. The missing ratios are $1,-1$ and the two inverse ratios give the same power. Check the repeated-root multiplicity separately.

These finite checks use alternative calculations within the same project. The main audit points are the sign in (1), the calibration of (5), equality of the two lifted exponents before the cubic subtraction, and the use of block mutations around the residual category. For the individual-column conclusion, the analytic integrality input needs separate review. The block calculation does not establish it.
