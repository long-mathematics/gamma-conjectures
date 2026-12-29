# Lines on odd quadrics and Gamma II

**Proposed theorem.** Let $n\ge 3$ and let $Y=\operatorname{OG}(2,2n+1)$ parametrize isotropic two-planes for a nondegenerate quadratic form over $\mathbb C$. Gamma Conjecture II holds at its small point. More precisely the construction below gives an ordered full exceptional collection in the mutation orbit of a twist of Kuznetsov's collection, up to individual shifts. Independent review is outstanding.

We use [Galkin, Golyshev and Iritani (GGI)](https://arxiv.org/pdf/1404.6407v4), in particular §4.5 and Conjecture 4.6.1. The argument uses the **Wronskian of the odd quadric** and an ordinary Laplace integration. The extra spinor row of the collection comes from the eigenvalue zero on that quadric. On $Y$ all values will be nonzero and simple. We do not assume integrality of any Stokes matrix or of any asymptotic class.

Put
$$
 N=2n-1,\qquad r=N-1,\qquad p=r/N,\qquad D=2N-3.
$$
Let $Q=Q^N$ be the quadric of isotropic lines in the same space. Write $h$ for its hyperplane class, $U$ for the tautological plane on $Y$, $x,y$ for the roots of $U^\vee$ and $H=x+y$. Thus $c_1(Q)=Nh$, $c_1(Y)=rH$, and $\dim Y=D$, by the normal sequences for a quadric and for the section of $\operatorname{Sym}^2 U^\vee$ on $\operatorname{Gr}(2,N+2)$. These hyperplane classes are primitive. The cohomology ranks are $N+1$ and $2n(n-1)=rn$ by the cell decompositions, the second using the Weyl quotient by type $A_1\times B_{n-2}$.

The [relative argument](relative.md) extends the construction to two-plane steps over an odd orthogonal flag, with the base dependence of the spinor matched to the section operator.

## 1. The two series

Use the modified character $\operatorname{Ch}(E)=\sum_i e^{2\pi i e_i}$ for Chern roots $e_i$ and put $B_X(E)=\widehat\Gamma_X\operatorname{Ch}(E)$. At the small point of a Fano $X$ of dimension $f$, use
$$
 A_X=c_1(X)\star_0,\quad \rho_X=c_1(X)\cup,\quad
 M_X(t)=(S_X(1/t)t^{\mu_X}t^{-\rho_X})^{-1},
 \qquad \mu_X|_{H^{2i}}=i-f/2 .
$$
All arguments are lifted. By GGI, Proposition 2.3.1 and Definition 3.6.3,
$$
 M_X'=M_X(A_X-\mu_X/t),\quad J_X(t)=t^{-f/2}M_X(t)1,\quad
 s_E(t)=(2\pi)^{-f/2}M_X(t)^{-1} B_X(E).
$$
Here $s_E$ is flat in inverse connection coordinate $t$. Set
$$
 F_d(z)=\frac{\prod_{j=1}^{2d}(2z+j)}
               {\prod_{j=1}^d(z+j)^{N+2}} .
$$
The two small $J$-functions in (3.6.7) of GGI are
$$
 J_Q(Z)=Z^{Nh}\sum_{d\ge0} Z^{Nd} F_d(h),
$$
$$
 J_Y(t)=t^{rH}\sum_{d,e\ge0}(-1)^{d+e} t^{r(d+e)}
 \frac{x-y+d-e}{x-y} F_d(x) F_e(y)
             \prod_{j=1}^{d+e}(H+j).
 \tag{1}
$$
Combine the summands for $(d,e)$ and $(e,d)$ before dividing.

Here are details on (1), since a comparison in ambient cohomology alone could lose information. Use the complete-intersection quasimap formula of [Webb](https://arxiv.org/pdf/2109.12223v2), Theorem 1.1.7 and Corollary 1.1.9, equation (9). Take the space of pairs of vectors with the change-of-frame action of $\mathrm{GL}_2$, choosing the standard weights for the coordinates and the determinant linearization. The equations of isotropy have weights $2x,x+y,2y$. The open set of independent pairs is the stable and semistable locus with free action, and its zero set is the smooth frame space over $Y$. The affine zero set is a complete intersection. The independent stratum has dimension $2(N+2)-3$ and the dependent stratum has dimension at most $N+2$ by choosing an isotropic vector and a ratio, so the three equations have the required height. The rank-one presentation of $Q$ uses the same argument with one equation of weight $2h$.

For the torus lifts that meet the stable locus both column degrees are nonnegative integers. Indeed a nonzero coordinate section is required in each column, and the stabilizer at evaluation is trivial. The lifts of total degree $d+e$ give ordered pairs, with no Weyl division. All defining weights have nonnegative degree there. The coordinate weights supply the two denominator products, the equations the three numerator products, and the two roots $\pm(x-y)$ supply
$$
 (-1)^{d-e}\frac{x-y+(d-e)z}{x-y}
$$
at loop parameter $z$. The anti-invariant division is the one in Webb, Remark 2.2.4. On the full-rank open set the torus quotient is an affine bundle over the flag of a line in the plane. Multiplication by $x-y$ on pulled-back base classes is injective by the projective bundle formula. Thus the result determines the class on $Y$ itself.

Restoring $z$ on every integer shift, the symmetric regular quotient in total positive degree $m$ has order at most $z^{-rm}$ at infinity by homogeneity and nonnegative cohomological degree. For $Q$ the bound is $z^{-Nm}$. Consequently $[zI-z]_+=0$ for both. By [Zhou](https://arxiv.org/pdf/1911.02745v2), Theorems 1.12.1 and 1.12.2, the small quasimap expression equals the small stable-map series. Set $z=1$, insert the anticanonical degree and the divisor exponential to get (1).

Define a linear map on the ordinary exterior square by
$$
 \mathcal A(u\wedge v)=
 \frac{u(x)v(y)-v(x)u(y)}{x-y}.
$$
On the flag, one root is pulled back from $Q$ and has $(N+1)$st power zero. The other satisfies the same identity by root interchange in the projective bundle presentation. Alternating division and the injectivity just noted therefore make this well-defined on $H(Q)=\mathbb C[h]/h^{N+1}$.

Set $T=t^p u^{1/N}$, $Z=e^{\pi i/N}T$, $\partial_T^{\log}=T\,d/dT$. Then
$$
 J_Y(t)=\frac{e^{-\pi iH}}{\Gamma(1+H)}
  \int_0^\infty e^{-u}
   \mathcal A\left(\frac{\partial_T^{\log} J_Q(Z)}N
                       \wedge J_Q(Z)\right)\,du .
 \tag{2}
$$
Indeed the derivative and alternation give the factor $x-y+d-e$. The rotation contributes $e^{\pi iH}(-1)^{d+e}$, and the integral of $u^{H+d+e}$ gives $\Gamma(1+H+d+e)$. All products outside the integral are cup products. The coefficient of $F_d$ in any fixed cohomological degree is bounded by a fixed polynomial in $1+d$ times $4^d/(d!)^N$, by factorial comparison and logarithmic differentiation. These estimates give normal convergence on compact lifted $t$-sets under the integral, with logarithmic powers at zero and growth bounded by a polynomial times an exponential in $|T|$ at infinity. They apply also to the differentiated series. In particular one may rotate the integration ray separately for any fixed scalar coordinate of the integrand through angles of absolute value less than $\pi/2$.

## 2. Simultaneous estimates on the quadric

On $Q$ the small divisor product is
$$
 h\star_q h^j=h^{j+1}
       +2q\,\mathbf1_{j=N-1}+2qh\,\mathbf1_{j=N},\qquad 0\le j\le N .
$$
Only these two corrections are allowed by degree. Their coefficients agree by the Frobenius pairing and the first uses $h^{N-1}=2[\mathrm{line}]$. A line through a general point meeting a given general line is unique and transverse, since the polar hyperplane meets the given line in a single reduced point and the span is isotropic. This computes the degree-one invariant by the divisor axiom and homogeneity. Hence $1$ is cyclic, $h^{\star(N+1)}=4h$ at $q=1$, and $A_Q$ has simple spectrum
$$
       0,\qquad L e^{2\pi i j/N}\quad (j\bmod N),
                \qquad L=N4^{1/N}.
$$

For a line bundle the estimate on the indicated lift is
$$
 s_{\mathcal O(k)}(Z)=e^{-L e^{-2\pi i k/N} Z}
          (\psi_k+O(1/|Z|)),\qquad
 |\arg Z-2\pi k/N|<\pi+\pi/N.
 \tag{3}
$$
Here and below estimates are uniform on closed subsectors, and $\psi_k$ is a nonzero eigenvector for the indicated rate. In fact the spectrum gives Property O. By [Chow](https://arxiv.org/pdf/2501.13221v3), Proposition 7.3, and GGI, Proposition 3.4.8, the structure sheaf section on the positive ray is
$$
 Z\int_L^\infty e^{-\lambda Z}B(\lambda)\,d\lambda,
 \qquad B'=-(\lambda-A_Q)^{-1}\mu_Q B
$$
with $B$ regular at $L$ and $B(L)\ne0$. Rays out of $L$ of directions $|\beta|<\pi/2+\pi/N$ miss all other poles, including zero. Polynomial growth at infinity follows from the regular singular equation. Rotation on overlaps and expansion near the endpoint give (3) for $k=0$ on the union of $|\arg Z+\beta|<\pi/2$. The twist follows from
$$
 s_{\mathcal O(k)}(Z)=e^{2\pi i k\mu_Q/N}
                    s_{\mathcal O}(e^{-2\pi i k/N}Z).
$$
Indeed the rotated equation agrees by the grading of the divisor product, and after removal of $Z^{\mu_Q}$ the degree-zero term at zero acquires $e^{2\pi i k h}$ by the divisor equation.

Let $S_Q^-$ be the negative spinor, the kernel of Clifford multiplication by the tautological isotropic line in the constant spin module. Its quotient is $S_Q^-(1)$ since multiplication by any nonzero isotropic vector has equal kernel and image. In particular
$$
 \operatorname{Ch}(S_Q^-(l))=\frac{2^n e^{2\pi i l h}}{1+e^{2\pi i h}}.
$$
We claim
$$
 s_{S_Q^-(l)}(Z)=\psi_*+O(1/|Z|),\qquad
 -N\pi/2-2\pi<N\arg Z-2\pi l<N\pi/2 ,
 \tag{4}
$$
where $\psi_*$ is nonzero in the zero eigenspace (its sign can depend on $l$).

We give the scalar calculation to fix the lift and the normalization. This specializes the [odd quadric fiber calculation](../flag-fibrations/main.tex) to a point. Put $f=(2\pi)^{N/2}Z^{-\mu_Q}s_{S_Q^-(l)}(Z)$, $w=\int_Q f$, $\delta=Z\partial_Z/N$. Then $-\delta f=h\star_{Z^N} f$, with degree-zero logarithmic term $Z^{-Nh}B_Q(S_Q^-(l))$. Pairing with the powers of $h$ gives
$$
 (-\delta)^j w=\int_Q h^j f\quad(0\le j<N),\qquad
 (-\delta)^N w=\int_Q (h^N+2Z^N) f,
 \qquad (-\delta)^{N+1} w=2Z^N(-2\delta-1)w.
$$
These rows through order $N$ recover the vector. For $0<c<1/2$ one has
$$
 w=\int_{\Re z=c}
 G(z)\frac{2^n e^{2\pi i lz}}{1+e^{2\pi i z}} Z^{-Nz}\,
                   \frac{dz}{2\pi i},
 \quad G(z)=2\sqrt\pi\,4^{-z}\frac{\Gamma(z)^{N+1}}{\Gamma(z+1/2)}
 =\frac{2}{z^{N+1}}\frac{\Gamma(1+z)^{N+2}}{\Gamma(1+2z)} .
$$
The upward line converges with logarithmic derivatives in exactly the open sector used in (4), by Stirling on both ends. The scalar equation follows by shifting one unit using $z^{N+1}G(z)=2(2z+1)G(z+1)$ and periodicity. The apparent pole at $-1/2$ in the shifted expression cancels. Shifting the original line slightly to the left of zero gives the degree-zero term by the last expression for $G$, $\int_Q h^N=2$ and the normal sequence of $Q$. The remainder and its first $N$ logarithmic derivatives vanish to positive order there. This determines the solution by the nilpotent residue at zero, or by triangular reconstruction and regular singular uniqueness.

Shift instead to $\Re z=1/2+2/N$. Only the simple pole at $1/2$ is crossed. Its negative residue contributes $c_l Z^{-N/2}$ with $c_l\ne0$, and the new integral is $O(|Z|^{-N/2-2})$ with every fixed number of logarithmic derivatives. Returning to $s$ gives
$$
 (s,1)_Q=(2\pi)^{-N/2} Z^{N/2} w .
$$
Its ordinary derivatives of orders $1$ through $N$ tend to zero with error $O(1/|Z|)$. By the flat equation the corresponding rows on $s$ pair against $(-A_Q)^j1+O(1/|Z|)$ for $0\le j\le N$. Cyclicity and self-adjointness now give (4), including the nonvanishing.

Fix $0<\theta<\pi/(2r)$ generic. For $\sigma=0,1$ respectively write $\Theta=\theta+\sigma\pi$ and use the following list of $N$ lines and one spinor on $Q$.
$$
 \begin{array}{c|cc}
 \sigma & k\in K_\sigma\ \text{for }\mathcal O(k) & l\ \text{for } S_Q^-(l)\\ \hline
 0&[1-n,n-1]&1\\
 1&[1,N]&n
 \end{array}
$$
All indices are integral. On the simultaneous sector
$$
            |\arg T-p\Theta|\le \pi/(2N)
 \tag{5}
$$
and a small open enlargement, (3) and (4) both apply to $Z=e^{\pi i/N}T$. Indeed $|1-2k+\sigma r|\le N$, while $N\arg Z-2\pi l$ differs from $-\pi+r\theta$ by at most $\pi/2$. Denote the objects by $P_i$ and their rates in $T$ by
$$
 a_k=L e^{(1-2k)\pi i/N},\qquad a_*=0 .
$$
Their leading vectors form a basis. In particular the constant framing classes $B_Q(P_i)$ form a basis. Inverting the matrix of flat sections in that basis gives
$$
 J_Q(Z)=\sum_i B_Q(P_i) f_i(T),\qquad
 f_i(T)=T^{-N/2}e^{a_i T}(c_i+O(1/|T|)),\qquad c_i\ne0 .
$$
All unit coordinates in the eigenbasis are nonzero by cyclicity. On removing the displayed power and exponential the differentiated error is $O(|T|^{-2})$ by Cauchy's formula on the enlargement. Thus each unordered pair, oriented once, contributes a scalar Wronskian
$$
 W_{ij}(T)=\frac{T}{N}(f_i'f_j-f_i f_j')
     =T^{1-N}e^{(a_i+a_j)T}
       \left(\frac{(a_i-a_j)c_i c_j}{N}+O(1/|T|)\right).
 \tag{6}
$$
At zero the $f_i$ and their logarithmic derivatives have at most logarithmic powers by (1).

## 3. The two lists of exponential terms

For two lines take $k<b$ and put $d=b-k$. For the spinor followed by a line $k$ use $b=k$, $d=0$. In both cases put
$$
 m=k+b,\qquad j=1-m,\qquad j_\sigma=j+\sigma r,\qquad
 R_0=1,\qquad R_d=2\cos(\pi d/N)\quad(d>0).
$$
Then $a=a_i+a_j$ in (6), using the pair indices there, equals $L R_d e^{(1-m)\pi i/N}$. It never vanishes since $N$ is odd. Define
$$
 I_\sigma=\{(k,d): 0\le d\le n-1,\quad 3-n\le 2k+d-\sigma r\le n\},
 \qquad
 u_{kd}=r(4^{1/N}R_d)^{1/p}e^{(1-2k-d)\pi i/r}
 \quad ((k,d)\in I_\sigma).
 \tag{7}
$$
Every pair in the indicated list is in its window. For $\sigma=0$ the endpoints are $(m\pm d)/2$ with $3-n\le m\le n$ and $d\le n-1$, hence at least $2-n$ and at most $n-1$ after integrality. For $\sigma=1$ both are translated by $n-1$.

Take $t=s e^{i\Theta}$, $s>0$. In each window the inequality
$$
         |\delta_a|<p\pi/2,\qquad
         \delta_a=\arg(a e^{ip\Theta})\in[-\pi,\pi]
$$
selects exactly $I_\sigma$. Indeed $|j_\sigma|\le N-d$. For $d<n$ the condition reduces to $|j_\sigma+r\theta/\pi|<n-1$, or $1-n\le j_\sigma\le n-2$ (wrapping near $\pi$ cannot affect the test). For $d\ge n$ the negative cosine adds a half-turn to an angle of absolute value at most $(N-d)\pi/N$ before the perturbation. The resulting distance from zero is at least $d\pi/N$ before perturbation, which rules out the inequality. There is no equality.

For a selected label put $\beta=\delta_a/p$ and rotate $u=s e^{i\beta}v$, $v>0$, in its scalar integral in (2). Estimate (5) holds on the whole rotated ray. The phase is
$$
 s e^{i\beta}g(v),\qquad g(v)=|a|v^{1/N}-v,
 \qquad v_0=(|a|/N)^{1/p},\qquad g(v_0)=r v_0.
$$
It has a unique nondegenerate maximum of real part at $v_0$, and $e^{i\beta}g(v_0)=e^{i\Theta}u_{kd}$. Therefore
$$
 \int_0^\infty e^{-u} W_{ij}(t^p u^{1/N})\,du
    =s^{-D/2} e^{t u_{kd}}(C_{kd}+o(1)),\qquad C_{kd}\ne0 .
 \tag{8}
$$
In detail, the leading amplitude in (6) near the saddle is a nonzero constant times $s^{1-N}v^{(1-N)/N}$. The Jacobian $s$ and the Gaussian factor $s^{-1/2}$ give the power $3/2-N=-D/2$. Rescaling by $\sqrt{s}$ gives a convergent Gaussian with nonzero integral since $\cos\beta>0$. Below $v=s^{-N}$ the change $v=s^{-N}w$ and the logarithmic bound give $O(s^{1-N})$. Above that cutoff the estimate in (6) with an enlarged upper bound applies down to $|T|=1$. The amplitude power of $v$ is integrable at zero, and outside a fixed neighborhood of $v_0$ there is a strict gap with linear decay at infinity. This controls the entire remainder. For an unselected label choose $\beta$ just inside $\operatorname{sgn}(\delta_a)\pi/2$ so that $\cos(\delta_a+\beta/N)<0$. The same estimates give at most polynomial growth.

Each $d=0,\ldots,n-1$ occurs $n-1$ times on each ray by parity. In the union $m$ ranges over $2r$ consecutive integers, hence gives $r$ different phases for each $d$. The positive radii $R_d$ for $d>0$ are strictly decreasing. Equality to $R_0$ requires $d=N/3$, then odd, so these phases have opposite parity to the spinor phases. All $rn$ numbers in (7) are distinct. Choose $\theta$ in the indicated interval off the finitely many ties of their heights $h_\theta(u)=\Re(e^{i\theta}u)$. The first set has positive heights and the second negative.

## 4. The framing classes

Let $S_Y$ be the positive spinor in [Kuznetsov](https://arxiv.org/pdf/math/0512013v2), display (4) and §6. Set $X_1=e^{2\pi i x}$ and $X_2=e^{2\pi i y}$. Then
$$
 \operatorname{Ch}(S_Y)=\frac{2^n X_1 X_2}{(1+X_1)(1+X_2)} .
$$
Indeed on the Levi the positive spinor has the first two weights $1/2,1/2$ and all independent half-signs on the remaining coordinates, by its definition as the pushforward from maximal isotropic flags and Borel–Weil. Multiplying by the character of $\bigwedge^\bullet U$ gives all spin weights of the constant ambient module. This distinguishes the two spinor normalizations used here.

Denote the initial labels on $Y$ by
$$
 E_{k,d}=\operatorname{Sym}^{d-1} U^\vee(k)\quad (d>0),
 \qquad E_{k,0}=S_Y(k-1).
$$
For each pair in (6) take the constant class
$$
 C_{ij}^{\rm fr}=
 \frac{e^{-\pi iH}}{\Gamma(1+H)}
                 \mathcal A(B_Q(P_i)\wedge B_Q(P_j)).
$$
The normal sequences and the Grassmannian tangent class give
$$
 \widehat\Gamma_Q(x)\widehat\Gamma_Q(y)
   =\widehat\Gamma_Y\Gamma(1+H)
             \Gamma(1+x-y)\Gamma(1-x+y),
 \qquad
 \widehat\Gamma_Q(x)=\frac{\Gamma(1+x)^{N+2}}{\Gamma(1+2x)} .
$$
Euler reflection converts the prefactor of the character determinant to $2\pi i\,\widehat\Gamma_Y/(X_1-X_2)$. For lines $k<b$ the result is $-2\pi i B_Y(E_{k,d})$. For a spinor and a line the character quotient is
$$
 D_{lk}=\frac{2^n}{X_1-X_2}
 \left(\frac{X_1^l X_2^k}{1+X_1}-\frac{X_1^k X_2^l}{1+X_2}\right).
$$
At $l=k$ this equals $-\operatorname{Ch}(S_Y(k-1))$, and at $l=k+1$ it equals its positive. The equality
$$
 D_{a+1,k}+D_{a,k}=2^n\frac{X_1^a X_2^k-X_1^k X_2^a}{X_1-X_2}
$$
therefore expresses $D_{lk}$ as a signed spinor plus a combination of line pairs with endpoints $a,k$. For $l>k$ use $k<a<l$, and for $l<k$ use $l\le a<k$.

**Triangularity.** Every such correction to a selected spinor belongs to the same selected set and has strictly greater $\Re(e^{i\Theta}u)$ there. Subtract $\sigma(n-1)$ from both endpoints, reducing to $l=1$ and $3-n\le 2k\le n$. For $k<1$ the corrections have $k<a\le0$, and for $k>1$ they have $1\le a<k$. Thus $k+a$ is strictly closer to $1+r\theta/\pi$ than $2k$ is, on the same side. Its sum lies in the window and $1\le |a-k|\le (n-2)/2<N/3$. Its radius factor exceeds one. Both the cosine and the radius in the positive rate
$$
 r(4^{1/N}R_d)^{1/p}\cos\left(\pi(1-m+\sigma r)/r+\theta\right)
$$
increase strictly. Consequently the flags of decreasing growth on each ray are unchanged by replacing all selected $C_{ij}^{\rm fr}$ by $B_Y(E_{k,d})$.

## 5. A full collection before ordering by rates

Assign sum $m=2k+d$ to $E_{k,d}$, including $d=0$. We claim that the union of the two lists, in increasing order of sums with appropriate tie order, is a full exceptional collection. In particular the first list comes before the second. This is a categorical statement about the bundles themselves.

By [Kuznetsov, Theorem 7.1 and display (4)](https://arxiv.org/pdf/math/0512013v2), there is a full rectangular collection with blocks
$$
 \mathcal O(q),U^\vee(q),\ldots,\operatorname{Sym}^{n-2}U^\vee(q),S_Y(q)
 \tag{9}
$$
for $r$ consecutive integers $q$, allowing a common twist. Their sums are $2q+1,\ldots,2q+n-1,2q+2$. Sort by increasing sums stably, retaining original order on ties. Any inversion is completely orthogonal. The reverse Ext vanishes by exceptionality. For the forward Ext use Borel–Weil–Bott in the standard orthonormal coordinates for $B_n$, with $\rho=(n-1/2,n-3/2,\ldots,1/2)$.

* For an earlier $E_{k,d}$ and a later $E_{k',d'}$, both $d,d'>0$, an inversion requires $k'>k$ and $k'+d'<k+d$. In the tensor of the dual of the former with the latter the second coordinates are $k'-k-d+1+c$ for $0\le c\le\min(d-1,d'-1)$ by the rank-two tensor rule. They are at least $2-d$ and at most $k'+d'-k-d\le-1$. After adding $\rho$ each repeats a trailing coordinate.
* For an earlier $E_{k,d}$, $d>0$, followed by $S_Y(k+t)$, an inversion has $t\ge0$, $d>2t+2$. The shifted second coordinate is $n+t-d$, among the trailing $n-2,\ldots,1$. There is no other type of inversion.

These singular weights give the required vanishing. Adjacent exchanges of the orthogonal pairs preserve the actual objects. Begin the rectangle at $q_0=2-n$, so the maximum in its first block is $3-n$. After sorting, move the initial segment of sums below $3-n$ to the end by inverse Serre rotation, in order. This adds $r$ to the twists and $2r$ to the sums, up to shifts that can be removed individually. All sums now lie in
$$
                    [3-n,\,3n-2].
$$
Indeed the original maximum is $3-n+2r-2$, and the smallest translated sum is at least $2q_0+1+2r$. Sort again, still stably. Any new inversion is between an earlier retained block and a translated block whose twist exceeds all retained twists, so the same vanishing computation applies. For each fixed $d$ this operation takes exactly one representative of each $k$ modulo $r$ into the specified interval. It yields exactly $I_0$ followed by $I_1$.

The Euler matrix of this full collection is upper unitriangular. By Riemann–Roch (GGI, Lemma 3.4.6) the classes $B_Y(E_{k,d})$ are independent. By §4 the same holds for the selected framing classes, even though the two expansions of $J_Y$ use different windows.

## 6. Recovering the spectrum and both flags

We derive the small spectrum to avoid assuming semisimplicity in the saddle argument. Fix a selected label on one ray and a constant linear functional $\ell$ killing the other selected framing classes on that ray and equal to one on the chosen one. By (2), (6) and (8), with $\lambda_0=e^{i\Theta}u_{kd}$ of positive real part,
$$
 \ell M_Y(s e^{i\Theta})1=e^{s\lambda_0}(C+o(1)),\qquad C\ne0 .
$$
In particular any unselected integrals are absorbed by this error. Set $P(s)=M_Y(s e^{i\Theta})$ and $\widehat P(\lambda)=\int_1^\infty e^{-\lambda s}P(s)\,ds$. For sufficiently large real part it converges by the first order system. Integration by parts using $sP'(s)=P(s)(s e^{i\Theta}A_Y-\mu_Y)$ gives
$$
 \widehat P'(\lambda)(\lambda I-e^{i\Theta}A_Y)
     =\widehat P(\lambda)(\mu_Y-I)- e^{-\lambda}P(1).
$$
The transformed equation permits analytic continuation along every path avoiding the spectrum of $e^{i\Theta}A_Y$. The scalar integral for $\ell\widehat P1$ itself converges on $\Re\lambda>\Re\lambda_0$ and satisfies
$$
       \lim_{\epsilon\downarrow0}\epsilon\,
               \ell\widehat P(\lambda_0+\epsilon)1=C
$$
by the exponential estimate. If $\lambda_0$ were ordinary, continue from the right half-plane inside this domain avoiding the finitely many system singularities to a small disk about $\lambda_0$. The scalar continuation agrees with the integral by uniqueness, contradicting this limit. Thus every $u_{kd}$ is an eigenvalue. By the count and separation in §3 the whole spectrum is simple, so the small algebra is semisimple. The projections of $1$ onto all eigenlines are nonzero, since these are the primitive factors of a unital algebra.

For the analytic germ one may now use [Cotti](https://arxiv.org/pdf/2011.04498v4), Remark 6.3 and Theorem 6.6, on convergence from semisimplicity, or [Li, Liu, Yu and Zhang](https://arxiv.org/pdf/2610.28418v1) for flag varieties. Order (7) by decreasing $h_\theta$ and take
$$
                         \phi=-\pi/2-\theta .
$$
This is admissible and $\Im(e^{-i\phi}u)=h_\theta(u)$. The arguments of $z=1/t$ on the two rays are $\phi+\pi/2$ and $\phi-\pi/2$. Both are **inside** the sector of GGI, Proposition 2.5.1. Let $A_1,\ldots,A_{rn}$ be the corresponding asymptotic classes of §4.5 of GGI. Inverting the factored fundamental matrix as for $Q$ expresses $J_Y$ on each ray as a sum of these constant columns with respective coefficients
$$
           s^{-D/2}e^{s e^{i\Theta}u_{kd}}(c+o(1)),\qquad c\ne0 .
$$
For a positive cut between growth rates, a functional killing the columns above the cut gives growth below the cut, so (8) forces it to kill all selected framing classes above the cut, successively from largest rate down. The two spans have equal dimension by independence. Including the cut between zero and the lowest positive rate, and using §4, gives equality of all **prefix** spans within $I_0$ and all **suffix** spans within $I_1$ with the corresponding ordered $B_Y(E_{k,d})$. On the second ray decreasing growth is reverse height order.

## 7. Obtaining the ordered objects

Start with §5. In the first part, take the desired first label to the front by adjacent categorical mutations that on classes read
$$
                 (v,w)\longmapsto (w,v-\chi(v,w)w)
$$
up to shifts. Repeat inside the remaining first part in the desired order. After each move the unchosen classes still equal their original labels modulo the chosen span, up to sign. Thus every prefix span of this part is the required one. In the second part work from the right, moving the desired last label to the end by the inverse operations, then continuing on the shortened interval. This preserves the required suffix spans. All operations preserve fullness.

By GGI, Proposition 2.6.4, §4.5 and Lemma 3.4.6, the analytic and the mutated geometric lists are both semiorthonormal for the same bilinear pairing. Within the first part a line is uniquely determined in its prefix by vanishing against the preceding prefix in the second slot. Within the last part use its suffix and vanishing against the later suffix in the first slot. These linear conditions cut out lines since the shorter triangular Gram matrices are nonsingular. Unit self-pairing leaves only a sign, removable by a shift. This proves the proposed theorem.

The argument also supplies the two-step isotropic flag of dimensions $1,2$ under the projective bundle transfer in the [flag-fibration argument](../flag-fibrations/), since that flag is $\mathbb P_Y(U)$, is homogeneous Fano and has fiber $\mathbb P^1$. The theorem on $Y$ itself uses no transfer result.

## Checks and limits

Run **python3 check.py** here with python-flint for the [recorded checks](check.log).

* At ranks 3 through 100, construct the two sets independently by angular selection with $r\theta/\pi=1/4$ and by the two sum intervals. Test separation, the helix rotation by a prefix move and every spinor correction. This sample angle only tests selection and strict inequalities for the corrections. The proof can perturb it off all remaining height ties.
* Through rank 18 inspect every pair reversed by either sort and all of its shifted second weights.
* Through rank 12 construct $H\star$ directly by [quantum Chevalley](../homogeneous/rootdata.py) from the Cartan matrix. If $P$ is the characteristic polynomial of $(H\star)^r$ on degrees congruent to zero modulo $r$ in complex codimension, the prediction is
$$
 P(v)^2=(v+4)^2\det(vI+4(1+z)^N)
 \quad\text{on }\mathbb Q[z]/(1+z+\cdots+z^{N-1}).
$$
Indeed the two ratios $z$ and $z^{-1}$ give the same $-4(1+z)^N$ for each unordered pair, and the spinor gives $-4$. All degree blocks have size $n$ in these tests. Check this identity, squarefreeness and the constant term.
* In the same ranks compare the scalar part of (1) through curve degree ten to the flat recurrence. For the row of scalar coefficients of $t^{-D/2}M_Y(t)t^{\deg}$, where $\deg$ is complex codimension, the equation is $q\partial_q R=R(H\star_q)$ with $q=t^r$. Its degree-zero row is projection onto the unit. Write $H\star_q=H\cup+\sum_{j>0}q^j H_j$. Solve $R_m(mI-H\cup)=\sum_{j>0}R_{m-j}H_j$ by triangular substitution. The entry on the unit is the desired scalar coefficient. The series calculation separately evaluates the removable diagonal at $x=y=0$ by differentiation.

These computations are consistency checks from the same project. In an independent audit, in particular challenge (1) on the nonabelian stable locus, the lower endpoint in (4), the half-turn in (7), the signs and indices in the spinor recurrence, and conversion of the two flags to one full collection. The numerical tests alone cannot establish any analytic identification.

## A comparison in the full integral lattice

[compare.py](compare.py) tests the candidate classes against the [42 transported columns](sectors.json) for $3\le n\le9$. It uses $q=0,\dots,r-1$ in (9) as a fixed integral basis, including the positive spinor last in each block. These are the coordinates in the file. Each column is stored sparsely with one-based indices.

The fast test computes the Euler matrix $G$ directly from the characters by Borel–Weil–Bott. For $\chi(E_{k,d},E_{k',e})$, set $a=k'-k$. The table gives the first two weights before adding $(a,a)$ and the remaining $n-2$ coordinates of each summand. Repetition exponents denote a list.

| Condition | First two | Tail | Range |
| --- | --- | --- | --- |
| $d,e>0$ | $(e-1-j,j-d+1)$ | $0^{n-2}$ | $0\le j<\min(d,e)$ |
| $d=0<e$ | $(e-1/2,1/2)$ | $(1/2)^{n-2}$ | once |
| $e=0<d$ | $(-1/2,1/2-d)$ | $(1/2)^{n-2}$ | once |
| $d=e=0$ | $(0,0)$ | $1^j,0^{n-2-j}$ | $0\le j\le n-2$ |

The last row follows from the Clifford description of the tensor square of the spin representation in odd dimension $2n-3$. Its endomorphism algebra is the even Clifford algebra, which as a representation is the sum of even exterior powers. Duality replaces the higher powers by the complementary odd powers. The signed dimension polynomial for highest weight $\lambda$ is $\Delta(\lambda+\rho)/\Delta(\rho)$ with $\Delta(x)=\prod_i x_i\prod_{i<j}(x_i^2-x_j^2)$. It gives zero at singular weights. Repeating after increasing $a$ by one gives $GL$ for the line twist $L$.

At $\theta=1/(2r)$ sort by the two heights of §6 and do the prefix and suffix moves of §7. In this step a desired vector is kept fixed as it passes other entries. Then increase the phase in $z$ from $-\pi/2-\theta$ to $13/100$. The change is less than $\pi$, so exactly the inverted pairs cross, each once. At a crossing the earlier pole has larger forward projection since the derivative of the height is minus that projection. Its vector stays fixed and the later vector changes. Thus the operation at every crossing is
$$
               (v,w)\mapsto(w-\chi(v,w)v,v).
$$
One can sort directly by moving each desired next label to the front of the remaining list. Indeed any reduced sorting words differ by commutations and braid relations, which these operations satisfy. Multiple simultaneous crossings can also be separated by a small tame perturbation with the end orders unchanged. The program checks the three ordered Gram matrices, identifies the sector representatives by the independently isolated characteristic roots and compares every coordinate up to sign.

Run **python3 compare.py** in this directory for the short test. The [transcript](compare.log) is included. For regeneration, run the following in **homogeneous**, using [the transport setup](../homogeneous/sectors/README.md#reproduction).

~~~sh
scratch=$(mktemp -d)
python3 basis.py "$scratch" B32 B42 B52 B62 B72 B82 B92
python3 euler.py "$scratch" B32 B42 B52 B62 B72 B82 B92
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra ../rank-seven/transport.cpp \
  -o "$scratch/rays" -lflint -lgmp -lmpfr
python3 transport.py "$scratch" "$scratch/rays" 960 535 1 B32 B42 B52 B62
python3 transport.py "$scratch" "$scratch/rays" 1170 660 1 B72 B82 B92
python3 ../odd-lines/compare.py "$scratch"
~~~

With that argument the same test also computes the Chern moments of the geometric labels at every fixed point, changes basis to the projected reference, and compares the two Euler matrices and the two line operators. It expresses the calibrated transport outputs directly in the rectangle and checks equality to the supplied file **before** the sign comparison with the prediction. The maximum coordinate radius in the transported reference indices is below $2^{-383}$ throughout this range. The test is sensitive to the spinor twist, the order of the two half-plane moves, the lift of the phase and the direction of the Stokes mutations. It shares the Cartan and Chern conventions with the transport computation. Agreement is a test of the proposed proof, with no integrality assumption added to that proof.
