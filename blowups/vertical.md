# The calibrated solution at the horizontal boundary

Use the notation of the [transfer theorem](README.md). Write $i:Z\to X$, $j:E\to Y$, $\pi:E=\mathbb P_Z(N)\to Z$ for the maps, taking lines in $N=N_{Z/X}$. Put $Jw=j_*\pi^*w$ and $e=j^*E=c_1(\mathcal O_E(-1))$. The roots of $N$ are denoted by $a,b$. We use symmetric power series in them and truncate in cohomology.

## Vertical product and Gamma ratio

Let $P$ be identity on $JH(Z)$ and zero on $p^*H(X)$. For vertical weights only, with line weight $q$, one has
$$
                     E\star=E\cup+qP.
$$
Indeed two-pointed maps of degree $m$ in the fiber have virtual dimension $\dim X-1+m$ and evaluate in $E\times_Z E$ of dimension $\dim X$. Thus all evaluation pushforwards for $m>1$ vanish. For $m=1$ the generic map through two distinct points of a fiber is unique and unobstructed by the normal line of degree $-1$, giving the fundamental class. The correspondence acts by $j_*\pi^*\pi_*j^*=-P$ since $\pi_*e=-1$. The divisor equation adds the factor $E\cdot\ell=-1$. Pullback divisors act classically.

Put $R=\widehat\Gamma_Y/p^*\widehat\Gamma_X$. To interpret a series in $E$ with constant term one and other coefficients in classes of $Z$, take $1+E f(E)$ to mean $1+j_*f(e)$, with coefficients pulled to $E$. Then
$$
 R=\frac{\Gamma(1+E)\Gamma(1+a-E)\Gamma(1+b-E)}
           {\Gamma(1+a)\Gamma(1+b)} .                                  \tag{V1}
$$
Indeed the differential of $p$ is injective as a map of sheaves with cokernel $j_*(\pi^*N/\mathcal O_E(-1))$, as seen in either chart of a two-generator blowup ideal. Riemann–Roch for $j$ gives
$$
 \operatorname{ch}(TY-p^*TX)=
 j_*\frac{e^e-1+e^{a-e}-e^a+e^{b-e}-e^b}{e}.
$$
Taking the characteristic series $\log\Gamma(1+s)$ and exponentiating gives (V1) by self-intersection. No extensions of $a,b$ to $X$ are used.

## Removing the base and the grading

Let $L_0(1/t)$ be the vertical calibration at weight one with the classical divisor exponential removed on the right. Define
$$
            V(t)=t^{-\mu_Y} L_0(1/t)t^{\mu_Y} t^{E\cup} R,\qquad t>0.
$$
The product operators in this expression use classical multiplication unless marked otherwise. We prove that
$$
                           V(t)=1+O(t^{-1})\quad(t\to+\infty).          \tag{V2}
$$
Writing $\theta=t\partial_t$, the column satisfies
$$
                       \theta V=(E\cup+tP)V .                          \tag{V3}
$$
Indeed at the horizontal boundary the vertical calibration commutes with pullback cup multipliers. In the inverse-$z$ flat equation first remove the factor $t^{-p^*c}$ on the right, cancelling the $p^*c$ part, then conjugate by $t^{-\mu_Y}$. Alternatively rescale the exceptional weight to $t$ at $z=1$ by homogeneity in the divisor equation. The initial condition is the Frobenius solution $(I+O(t))t^{E\cup}R$ with analytic prefactor equal to the identity at zero. Positive Taylor orders invert an integer minus a nilpotent commutator, so this fixes the solution.

The rules for cup multiplication are
$$
 E p^*v=J i^*v,\qquad E Jw=J((a+b)w)-p^*i_*w.
$$
The latter follows from the excess formula $p^*i_*w=j_*((a+b-e)\pi^*w)$. Write
$$
      V=1+p^*i_*k+Jg,\qquad f=1+ab\,k .
$$
The scalar system on formal parameters is
$$
  \theta k=-g,\qquad \theta g=f+(a+b+t)g,\qquad
  (\theta-a)(\theta-b)f=t\theta f.                                     \tag{V4}
$$
Here $i^*i_*$ multiplies by $ab$. We solve before specializing, keeping divisibility by $ab$ so that the first component is determined even if $i^*$ has kernel.

## An integral with normalized limit

For generic $a,b$ near zero the Frobenius constants of $f$ are read off by interpolating $t^sR(s)$ at $s=a,b$, where $R(s)$ denotes the series in (V1). Indeed replacing $E$ by either root sends the expression above to $f+s g$. The interpolation gives coefficients
$$
 \frac{b R(a)}{b-a}=\frac{\Gamma(b-a)}{\Gamma(b)},\qquad
 \frac{a R(b)}{a-b}=\frac{\Gamma(a-b)}{\Gamma(a)}
$$
of $t^a,t^b$, respectively. This calculation can be made in the free rank-two scalar system on $(f,g)$ in (V4), where the constant matrix has eigenvalues $a,b$. The initial vector is $R$ acting by that matrix on $(1,0)$, exactly as prescribed by (V3).

Writing $f=t^a U(a,1+a-b,t)$ gives the equation in (V4) and precisely these constants by [the Kummer connection formula](https://dlmf.nist.gov/13.2.E42). The [integral representation](https://dlmf.nist.gov/13.4.E4) gives for $\Re a>0$
$$
 f=\frac1{\Gamma(a)}\int_0^\infty e^{-r}r^{a-1}(1+r/t)^{-b}\,dr.
$$
In $f-1$ subtract one inside the last factor. The resulting integral is holomorphic for $\Re a>-1$, and division by $ab$ is regular since $1/\Gamma(a)$ vanishes at zero and the subtracted difference vanishes at $b=0$. For $t\ge1$ the difference divided by $b$ and its $\theta$ derivative are bounded on a fixed small parameter polydisc by $C(r/t)(1+r)^C$, by integrating the derivative in $r/t$. Consequently both $k=(f-1)/(ab)$ and $g=-\theta k$ are $O(1/t)$ there. The equation and matching constants extend to the coincident-root parameters by analyticity. Cauchy estimates give the same bounds coefficientwise for the symmetric series. Applying the two pushforwards proves (V2), with scalar one.


## Two sign checks on the blowup of the plane

* For a point center both roots vanish. The formula for the exceptional coefficient becomes
  $g=-\int_0^\infty e^{-r}/(t+r)\,dr$. Hence $g\sim-1/t$ at positive infinity and $g=\log t+\gamma+o(1)$ at zero, where $\gamma$ is Euler's constant. These agree respectively with the bounded solution of $\theta g=1+tg$ and the coefficient of $E$ in $t^E R$.
* In the [toric description](../toric-list/) take the Laurent polynomial $x+y+\epsilon^3 Q/(xy)+xy$ with $Q\ne0$. The ray relation for the exceptional line has weight one and the degree of a line on the base has weight $\epsilon^3 Q$. At critical points $x=y$, $x^3(1+x)=\epsilon^3 Q$ and the value is $3x+2x^2$. One value tends to $-1$ and the other three divided by $\epsilon$ tend to the three values $3\sqrt[3]Q$ of the base, as predicted with $\sigma=0$. This checks the side of the leading cut independently of the ODE calculation.
