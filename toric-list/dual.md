# Recovering a toric principal class by a dual differential equation

We give the proof for the 34 [sixfold checks](six.md). It is independent of the sign conditions and the deformation to a nef wall used for the other 345. Its analytic part is closely related to the [rank-seven transport](../rank-seven/transport.md) and [conifold residue](../conifold/residue.md) arguments. We include the details here, especially the recovery of the **flat** quantum matrix, the calibration and the use of integrality.

Write $d=6$, $b=d/2$, $n=\dim H^*(X)$, $c=c_1(X)$, $H$ for the diagonal codimension operator, $\mu=H-b$, $D=d-H$, and $\rho$ for cup product by $c$. Let $A=c\star_0$ in the classical cohomology basis of [the shelling](README.md), ordered as in the code. Subscripts on $D_i$ indicate invariant prime divisors, distinct from the operator $D$.

## 1. The flat matrix

Use $J(\tau)=S_X(\tau,1)^{-1}1$ as in [GHIKLS, §6.2](https://arxiv.org/pdf/2405.16979v4#page=29), and write $S_*(\tau)=S_X(\tau,1)^{-1}$. Put $\tau=\sum_i \log a_i\,D_i$, $\theta_i=\partial_{\log a_i}$. Then
$$
      \theta_i S_*=S_*(D_i\star_\tau).
$$
For nonnegative multi-indices $p,q$ with the same image under the ray matrix $B$, put $(\theta)_{\underline p}=\prod_i\prod_{l=0}^{p_i-1}(\theta_i-l)$. The identities we use are
$$
     B\theta\,J=0,\qquad
     (\theta)_{\underline p} J=a^{p-q}(\theta)_{\underline q}J .       \tag{1}
$$
The first follows from divisor relations. For the second use [the toric mirror connection, GHIKLS (32) and Remark 7.6](https://arxiv.org/pdf/2405.16979v4#page=38), pulled back to the coefficient torus. At $z=1$ the logarithmic volume maps to the unit, and the covariant derivative at $a_i$ is $\theta_i+a_i x^{b_i}$ on Laurent representatives for $W=\sum a_i x^{b_i}$. Its falling powers applied to the volume give $a^p x^{Bp}$ times the volume. This follows successively by subtracting the coefficient degree already present. A change of torus coordinates in this pullback gives the same connection on the quotient by twisted exact forms. Applying $S_*$ turns these covariant derivatives into ordinary ones, giving (1). The use of the toric mirror theorem here includes the identity mirror map for a Fano target.

Form a matrix $G$ with columns $\prod_{i\in I}\theta_i J$ for the shelling basis monomials $I$. Specialize to $a_i=t$ after differentiation. Then $tG'=G R(t)$ with $R$ computed in [gauge.py](gauge.py). In a cone reduction we use the constant-coefficient linear relations as in the classical shelling. In a noncone reduction, convert ordinary powers to falling factorials by Stirling numbers. Every resulting exponent $p$ has the original support. Choose $q$ on a cone with $Bq=Bp$. The integer $m=|p|-|q|$ is positive by strict convexity. Apply (1), factor out $t^m$ and convert the right falling powers back to ordinary ones. All further reductions are on the argument to the right of this scalar. Thus no extra derivative of a factored coefficient is taken. The total differential order strictly decreases in this step. The coefficient $R_0$ is $\rho$.

The classical shelling basis is integral. Indeed the same reductions with noncone products set to zero span the integral Stanley–Reisner presentation, and there are exactly $n$ monomials. The top monomial has degree one as a zero-cycle. The checker constructs the entire Poincaré matrix this way and tests determinant $\pm1$.

Set $A(t)=c\star_{c\log t}$. Its entry from codimension $j$ to $i$ is $t^{1+j-i}$ times the corresponding entry of $A$ and vanishes for $i>j+1$. Its constant term is $\rho$. There is a polynomial $T(t)$ with $G=S_* T$, $T_0=I$, such that $T_m$ has codimension shifts at most $-m$ for $m>0$. In fact, start with the unit and adjoin a derivative by replacing a column $v$ by $\theta_i v+D_i\star_\tau v$. A divisor product in anticanonical degree $m$ raises codimension by $1-m$ and differentiating a coefficient does not raise it. The classical term after all the derivatives is the given monomial. This proves the claim including polynomiality by Fano degree bounds.

Consequently
$$
                   tT'+A(t)T=T R(t).                                \tag{2}
$$
This determines $T$ and $A(t)$ uniquely with the indicated shifts. At order $m>0$ the unknown terms are $(m+\operatorname{ad}_\rho)T_m+A_m$. The first operator is invertible, since $\operatorname{ad}_\rho$ raises shifts by one and is nilpotent. Invert it and keep only shifts at most $-m$ to find $T_m$, because $A_m$ has shift $1-m$. This is the construction checked by exact substitution into (2), including high degrees. We also check self-adjointness and compare the characteristic polynomial with both Laurent reduction orders. Simply using the Laurent multiplication matrix in the graded quantum differential equation could give a different answer.

## 2. An invariant of two solutions

Let
$$
 s(t)=S_X(0,1/t)t^\mu t^{-\rho},\qquad M(t)=s(t)^{-1}.
$$
Then $M'=M(A-\mu/t)$. Use $U$ for the simple strictly rightmost eigenvalue and $P$ for its projector. The vector $v=P1$ is nonzero by the unit and the spectral projector polynomial. Since $A$ is self-adjoint and $\mu$ is skew, $P\mu P=0$. For large real $w$ form
$$
     L(w)=\int_0^\infty e^{-wt} t^b M(t)\,dt .
$$
The integrand has at worst logarithmic growth at zero, as seen in §4 below. Integration by parts gives
$$
                L'(w)(w-A)=-L(w)(I+D).
$$
Continue on the real ray $w>U$. Use the analytic column $h$ defined by
$$
    (w-A)h'=D h,\qquad h(U+r)=r^b(v+O(r)).                            \tag{3}
$$
The recurrence below constructs it. The column
$$
                       Y=L(w)(w-A)h(w)                               \tag{4}
$$
is constant by differentiation.

It spans the principal line. To see this, the limit $e^{-Ut}M(t)\to\mathcal R$ has $\mathcal R=\mathcal R P$ and $\mathcal R v$ a nonzero principal index. One proof uses the [separated exponent argument](four.md#why-the-boundary-calculation-determines-the-interior-line). Split off $P$, remove both off-block terms at order $1/t$ by a change $I+O(1/t)$, and use $P\mu P=0$. In the rescaled inverse equation all rows have a scalar component with integrable derivative coefficients and a complementary component with stable constant part plus $O(1/t)$. Variation of constants followed by the integral Gronwall inequality bounds the rows, the complementary components tend to zero and the scalar components have limits. The limiting map sends $v$ to the corresponding principal index by multiplication by the rescaled fast column of [GHIKLS, Proposition 6.8](https://arxiv.org/pdf/2405.16979v4#page=29), whose leading vector can be chosen as $v$. Thus $L$ converges for $w>U$ and $r^{b+1} L(U+r)\to b!\mathcal R$ by rescaling the integral. Also $(w-A)h=O(r^{b+1})$ with projected part $r^{b+1}(v+O(r))$. This proves $Y=b!\mathcal R v$.

## 3. Real Taylor steps

The [spectral frame](spectral.py) uses the square-free part $f$ of the exact characteristic polynomial. For each distinct eigenvalue $u$ of multiplicity $m$ it applies
$$
                  \frac{(f(x)/(x-u))(A)}{f'(u)}
$$
to $m$ prescribed vectors starting with the unit. The notation means to divide as polynomials before substituting $A$. We verify $f(A)$ kills each input used by checking the final column recurrence on its Krylov list. This makes each output an eigenvector. For a conjugate pair we take the real and imaginary parts at the root with positive imaginary part. The matrix $S$ of these columns has a certified inverse. In particular repeated exponents here are semisimple, a fact checked rather than assumed. Its first column is $v$. Dyadic rescaling by identical factors on each real pair leaves this first column fixed. The proposals for these factors use floating point, followed by fresh ball computations.

Write $A'=S^{-1}AS$ and $C=S^{-1}(b-H)S$, with $C_{00}=0$. Each two-dimensional block of $A'$ at $u=a+ic$ is $\left(\begin{smallmatrix}a&c\\-c&a\end{smallmatrix}\right)$. In this frame put $h(U+r)=S r^b\sum x_k r^k$. Starting with $x_0=e_0$, solve
$$
   (b+k+1)(U-A') x_{k+1}=(C-k)x_k,\qquad
   (x_{k+1})_0=(C x_{k+1})_0/(k+1).
$$
The first equation gives the complement, the second gives the missing entry by the next compatibility condition. At an ordinary center $p$ the Taylor coefficients in the same frame satisfy
$$
       (k+1)(p-A')x_{k+1}=(C+b-k)x_k.
$$

The [transport](dual.py) computes terms already multiplied by step powers. Let $K$ bound the maximum row sum of the absolute inverse blocks of $p-A'$ (omit the singular block for the initial step) and $M_C\ge\|C\|_\infty$. At a step of length $\delta$, for every $k\ge N$ the norm ratio bound is
$$
    K\delta\,\frac{M_C+N+b}{N+1}<\tfrac12.
$$
This also suffices at the first step because $M_C/(N+1)<1$, so the reconstructed first coordinate cannot enlarge the max norm bound on the complement. These estimates establish convergence and bound the entire tail after order $N$ by the max norm of the last retained term. The code adds this radius to every component. At the first step it then multiplies by $\delta^b$. All centers, inequalities and propagated entries use Arb balls. This controls the complete path to the endpoint, with no inference from two nearby numerical answers.

## 4. Evaluation at the other endpoint

We evaluate (4) at an integer $w$ larger than the spectral radius. The homogeneity of the calibration gives
$$
    t^b M(t)=S_*(c\log t)t^D
       = t^\rho\sum_{r\ge0} t^r F_r.
$$
For the first equality use the descendant formula of GHIKLS §6.2. In the coefficient with anticanonical degree $m$ and descendant exponent $k$, the output codimension exceeds the input by $k+1-m$. Thus conjugating $S_X(0,1/t)$ by $t^{-H}$ on the left and $t^H$ on the right changes $t^{k+1}$ to $t^m$. The remaining divisor exponential occurs on the left after inversion. This gives the displayed equality and the stated position of each leading column.

For column $j$ let $l=D_{jj}$. Its first coefficient is $(F_l)_j=e_j$ and all earlier ones vanish. From the equation for $M$, at $r>l$ we have
$$
          (r-l+\rho)(F_r)_j=(F_{r-1}A)_j.
$$
Termwise integration gives the sum for $L(w)$ of
$$
          Q_r=w^{-r-1-\rho}\Gamma(r+1+\rho)F_r .
$$
The formula holds initially for sufficiently large $w$, by the factorial decay from the recurrence and nilpotence of $\rho$. For example for large $r$ each step in the recurrence for $F_r$ costs at most a constant divided by $r$ in the max-entry norm. The bounds below give analytic continuation of the integrated expansion back to the chosen endpoint.

At $r=l$ the column of $Q_r$ is $w^{-r-1-\rho}\Gamma(r+1+\rho)e_j$. For $r>l$ it is
$$
       (Q_r)_j=\frac{r+\rho}{w(r-l+\rho)}(Q_{r-1} A)_j .                \tag{5}
$$
For speed, start with the column $(w-A)h(w)$ of scalar weights and apply (5) backwards. Each weight on a column becomes a degree-six Taylor polynomial in $\rho$ multiplying on the left. Add the original weights at each order. On reaching the initial term of a column, apply its accumulated polynomial to the Gamma expression above. This is finite triangular substitution in the truncated sum for (4).

Here is the remainder bound. Choose positive integer weights $b_i\ge1$ and an integer $a\ge1$ with $\sum_i b_i |A_{ij}|\le a b_j$. We use $w=4a$. Replace $\rho$ in the initial column formulas and recurrence for $Q_r$ by a scalar $x$ on $|x|=1/2$. Use the maximum absolute entry divided by its column weight. Every starting column has norm at most 4096, since
$$
    |\Gamma(r+1+x)|\le \Gamma(r+1/2)+\Gamma(r+3/2)<4096
                \qquad(0\le r\le6).
$$
For a propagated column the ratio bound against the previous matrix norm is
$$
                  \frac{r+1/2}{4(r-l-1/2)} .
$$
It is below four for $1\le r\le7$, below two at eight, below one thereafter and below $1/2$ for $r\ge14$. These strict bounds persist in a complex neighborhood of the endpoint, and work all along the real ray towards infinity. In particular through order 13 the bound is $4096\cdot4^7\cdot2=2^{27}$. The tail after order $N\ge14$ is bounded by $2^{27}2^{-(N-13)}$. Cauchy's formula costs a factor $2^k$ at degree $k$. On restoring $\rho$ and applying to the column $Z=(w-A)h(w)$, a sufficient additional factor for each coordinate is
$$
        \left(\sum_{k=0}^6 (2\|\rho\|_\infty)^k\right)
             \sum_j b_j |Z_j|.
$$
The resulting radius is included at $N=240$. This estimate requires neither diagonalizability of $A$ nor a well-conditioned eigenbasis at the endpoint.

## 5. Why intervals determine the exact class

By [GHIKLS, Theorems 7.5 and 7.7](https://arxiv.org/pdf/2405.16979v4#page=39), the principal line has a representative $\widehat\Gamma_X\operatorname{Ch}(V)$ for an integral topological $K$-class $V$ obtained from the rightward thimble at $U$. Its Euler square has absolute value one. Indeed, in their formula (36) one can turn the end of the thimble through a half turn outside a large disk and use slightly separated initial paths. The two paths from this critical value have no other intersection. More explicitly one path follows the positive real ray from $U$, the other first leaves slightly below that ray and then turns clockwise outside the disk of critical values. The latter path represents the transported class since the turn can be performed continuously at infinity. At the starting point the two descending disks in Morse coordinates are transverse real planes, so the local intersection has absolute value one. This argument does not require distinct values elsewhere. Alternatively one can perturb to nearby distinct critical values while preserving the rightmost gap. The integral thimble is the arithmetic input. Closeness to an integral class alone would not suffice.

All quantities in (4) are real. Write $Y=\alpha\widehat\Gamma_X\operatorname{Ch}(V)$ with $\alpha\ne0$. The [toric Euler sequence](https://arxiv.org/pdf/alg-geom/9701016v2#page=2) gives $\widehat\Gamma_X=\prod_i\Gamma(1+D_i)$. Put
$$
        z_j=(2\pi)^{-j}[\widehat\Gamma_X^{-1}Y]_{2j}
                  =\alpha i^j \operatorname{ch}_j(V).
$$
A certified nonzero coordinate in codimension of parity $e$ implies that $\alpha i^e$ is real, and *all* components of the other parity vanish. The real class $r$ with components $(-1)^{(j-e)/2} z_j$ in that parity and zero elsewhere therefore equals $\alpha i^e\operatorname{ch}(V)$. It follows that
$$
         \left|\int_X r^\vee r\operatorname{td}(X)\right|
                  =|\alpha|^2 .
$$
The dual reverses sign in odd codimension. We evaluate the integral with the Poincaré matrix and the Todd product over the invariant divisors. Its computed enclosure is strictly positive in every case. We also compare it with the leading-vector normalization $(b!)^2 |(v,v)|/(2\pi)^d$. This second comparison is a consistency test, unnecessary for the deduction from the Euler square.

Consequently the coordinates of $j!r_j/|\alpha|$ in the integral shelling basis are integers. This uses integrality of the Newton polynomials of the Chern classes, valid also for virtual bundles. The verifier requires each ball to have radius below $2^{-24}$ and contain a unique integer. The result agrees up to a single overall sign with the exact factorial-scaled Chern character computed from [the indicated Koszul resolution](six.md#geometry-for-the-dual-data). This proves the required equality of projective principal classes. All 1,894 coordinates, including the zero coordinates, participate in the checks.
