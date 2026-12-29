# Four toric fourfolds with a different principal sheaf

Proposed proof for independent review. We use the [list convention](README.md), with zero-based labels for both polytopes and rays. The [standalone check](four.py) needs no external data. It gives the primitive rays, reconstructs the fan from their convex hull and tests the identities below.

At the small point with all variables one, exactly four smooth toric Fano fourfolds in the list have SR with principal class different from Gamma. **All four satisfy Property $\mathcal O$.** Write $D_i$ for the toric divisors in the order of the corresponding row array in [four.py](four.py). Put $D=D_i$ for the distinguished divisor, $i_D:D\hookrightarrow X$ the inclusion, and $H$ the restriction of the divisor in the column headed $H$. Let $E$ be the sum of the divisors in the indicated set.

| Number | $i$ | Summands of $E$ | $H$ | Fiber rays in the link | Base rays in the link | Separating radius $R$ |
| ---: | ---: | --- | ---: | --- | --- | ---: |
| 9 | 5 | 3 | 6 | 0,1,6 | 2,4 | $117/20$ |
| 11 | 3 | 2,7 | 5 | 0,4,5 | 1,6 | $37/5$ |
| 12 | 7 | 3,6 | 1 | 0,1,2 | 4,5 | $73/10$ |
| 13 | 6 | 2 | 5 | 0,1,5 | 3,4 | $15/2$ |

In each case, on the whole real path $\tau=E\log s$, $0<s\le1$, we obtain
$$
          [A_X(\tau)]=[\widehat\Gamma_X\operatorname{Ch}(V)],
          \qquad V=(i_D)_*\mathcal O_D(-H).                    \tag{1}
$$
This gives an exceptional object as in [GHIKLS, Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30). For the other 120 smooth toric Fano fourfolds the real principal class at all ones is Gamma by the [spectral table](README.md). Their structure sheaf is exceptional. All 124 consequently admit an exceptional representative at this point. This is a statement about the principal line, with no claim of a full exceptional collection matching a whole asymptotic basis.

## One failure directly from a Laurent polynomial

Here is a short check for number 13 independent of the one-parameter calculation. Its potential is
$$
 W=x^{-1}+y^{-1}+w^{-1}+z^{-1}+z/x+xyw^2+w .
$$
The smooth Fano check amounts to taking the seven exponent vectors in the displayed order. In the fan, maximal cones take one of $2,6$, one of $3,4$ and two of $0,1,5$. The twelve associated matrices are unimodular and the supporting linear functional at value one on each takes values strictly less than one on all remaining rays. The cones close up along every ridge. Thus this is a smooth Fano fan of total cohomology dimension twelve, with the displayed mirror at all ones.

The critical equations in logarithmic coordinates are
$$
 x=z^2,\qquad a=(1+z)/z^2=1/y=xyw^2,\qquad w=\delta a/z,\quad
 w^{-1}=w+2a,\qquad \delta\in\{1,-1\}.
$$
Equivalently $z^6=(1+2\delta z)(1+z)^2$ and the value is
$\lambda=5a+1/z+2\delta a/z$. No zero of either sextic has $z=0,-1$. These eliminations also work on the local algebras since $wz/a$ has square one. For $\delta=-1$ a sign change gives $49/100<z<1/2$. Hence
$$
             \lambda>(5-200/49)\,6+2>7\ge \min_{\mathbb R_{>0}^4} W .
$$
The last inequality uses the point with every coordinate one.

In the two degree-six quotient rings take the characteristic polynomials of multiplication by $\lambda$. In order $-,+$ these are
$$
\begin{aligned}
 h&=u^6-6u^5-27u^4+202u^3-594u^2-3228u+8981,\\
 g&=u^6+2u^5-11u^4-142u^3-186u^2-436u-91 .
\end{aligned}
$$
For instance substitute the formula for $\lambda$, clear $z^{18}$ and divide by the corresponding sextic. Both remainders vanish and $h,g$ are square-free with the full product also computed by the ring test. Equivalently take the determinant using the companion matrix for $z$. For $p(u)=A(u^2)+uB(u^2)$ put $\mathcal Gp(v)=A(v)^2-v B(v)^2$. Its roots are the squares with multiplicities. In $\mathcal G^2 h$ on $|v|=7^4$ the term of degree five exceeds the sum of all other absolute terms. In $\mathcal G g$ on $|v|=7^2$ the term of degree six does so. Both inequalities are integer checks in [four.py](four.py). Rouché gives exactly one root outside radius seven, the positive one above, with multiplicity one. This proves Property $\mathcal O$ and SR. The positive mirror minimum is strictly smaller, so [GHIKLS, Proposition 6.10 and Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=30) and the scalar growth bound give failure of Gamma I. Formula (1) identifies what replaces it.

## Uniform separation

Now take all four rows. Write $c=c_1(X)$. Both $E$ and $c-E$ are nef. For each cone, subtract the linear function with the prescribed coefficients on its rays. All remaining coefficients of either divisor are nonnegative. In particular the polynomial
$$
 P(s,u)=\det(u-c\star_{E\log s})
$$
has coefficient of $u^k$ of degree at most $N-k$ in $s$, where $N=\dim H(X)$. Indeed a multiplication term of curve class $\beta$ changes codimension by $1-c\cdot\beta$. Around a principal minor the changes sum to zero, while $0\le E\cdot\beta\le c\cdot\beta$. This proves the degree bound, also when products are written in another basis. At zero use the specialization retaining the classes of $E$-degree zero.

The direct [interpolation and reciprocal test](path.py) gives the following exact data. At the positive integers $1,\ldots,N+1$ use Laurent coefficients $s$ on the summands of $E$ and one elsewhere, reducing products by the two orders in [shelling.py](shelling.py). Interpolate in $s$. Write $R=a/b$ in lowest terms, $f=b^N P(s,az/b)$ and $f^*=z^N f(s,1/z)$. The resultant $Q(s)=\mathrm{Res}_z(f,f^*)$ with fixed degrees $N,N$ has degree at most $2N^2$. It is interpolated at $0,\ldots,2N^2$, restoring the factor $\mathrm{lc}(f)^{N-\deg f^*}$ if the reciprocal degree drops.

| Number | $P(0,u)$ | $\deg Q$ |
| ---: | --- | ---: |
| 9 | $(u-6)(u+2)^5(u-2)^6$ | 144 |
| 11 | $u^7(u-8)(u^2+2u+5)^2(u+1)^4$ | 320 |
| 12 | $u^7(u-8)(u+2)(u+1)^7$ | 320 |
| 13 | $u^7(u-8)(u+1)^4$ | 144 |

The [direct mirror check](direct.py) verifies the characteristic polynomials at all 60 interpolation points independently of the product reduction. It uses a row of the adjugate to propose weighted monomial values $a_j(x)/h(x)$ at each root of the proposed polynomial for $x=d u$, with $d$ the common matrix denominator. It checks square-freeness and invertibility of all numerators and the denominator modulo that polynomial. Then it verifies the linear critical equations and the sum $u$ as polynomial congruences. Dividing the proposed values by the Laurent coefficients, it checks every multiplicative identity expressing a ray in one unimodular basis, clearing denominators. Thus each root gives an actual torus critical point. There are $N$ distinct values at every sample, exhausting the dimension. In all, 856 critical points are covered by the exact identities.

All coefficients of $(1+t)^{\deg Q}Q(t/(1+t))$ have the same strict sign. Thus $Q$ has no zero on $[0,1]$. For real $s$, a root on the unit circle for $f$ would yield a common root with its reciprocal by conjugation. Consequently there is exactly one root of $P$ outside $R$ throughout this interval. It stays real, positive and simple by continuity. This proves the spectral claims. The positive minimum at $s=1$ is below $R$, as checked by substitution of a positive test point in [spectrum.py](spectrum.py), and decreasing $s$ cannot increase it.

## Why the boundary calculation determines the interior line

The principal line is constant for $0<s\le1$ in flat coordinates, by the separated gap, as in [Hu–Ke–Li–Su, Lemma 3.6](https://arxiv.org/pdf/2606.07418v1#page=14). For fixed inverse variable $t$ factor the classical $s$-exponential off the small calibration. The residue is classical multiplication by $-tE$, by the divisor axiom. The log-free part $L_s(1/t)$ is analytic at zero by the regular singular recursion, whose positive-degree inversions are integers plus nilpotent commutators. Thus the flat columns in ordinary cohomology coordinates are
$$
             \Phi_s(t)e^{-E\log s},\qquad
 \Phi_s(t)=L_s(1/t)t^\mu t^{-c}.
$$
The grading moves the logarithmic factor to the right exactly as written. The log-free matrices are invertible at $s=0$, also by the unitary relation with $-1/t$ and the cancellation of the classical exponentials. They satisfy $\Phi_s'=(-c\star_s+\mu/t)\Phi_s$ through zero. At fixed $t$ the line of fastest columns is analytic at zero by the separated-cut argument in [the filtration proof](../flag-bundles/limits.md#exponential-cuts). For any constant principal index apply analytic annihilators of that line and extract the logarithm-free term at zero. It vanishes, since a polynomial in $\log s$ with analytic coefficients which vanishes identically has all coefficients zero. The index therefore spans the fastest line also in the log-free frame at zero.

Let $J_0(t)$ mean the toric $J$ series at $c\log t$ retaining only degrees with $E\cdot\beta=0$. It satisfies
$$
                         t^2 J_0(t)=\Phi_0(t)^{-1}1 .
$$
This follows by taking the log-free term in the grading identity in [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30). Its projective limit is the boundary principal index. Indeed the boundary product is unital Frobenius by specialization. Its simple top projector sends the unit to a nonzero idempotent. In the inverse equation the top component therefore grows as $e^{u_0t}$ with nonzero coefficient in that index direction. Explicitly, for $u_0=6$ or 8 let $P_0$ be that projector. The top $1/t$ term vanishes since $P_0\mu P_0=0$ by skew-adjointness. Eliminate the off-block $1/t$ terms by $I+K/t$, using the spectral gap. The fast original column is then $e^{-u_0t}(\psi+O(1/t))$ for a top vector $\psi$, by integrability of the top remainder and backward integration on the complement. In $e^{-u_0t}\Phi_0^{-1}$ the complementary row equation for each row has an exponentially stable constant part. Variation of constants bounds the rows and makes their complementary coordinates tend to zero, since the top and cross remainders are integrable. Their top limits exist. Multiplying by the rescaled fast column shows the limiting map takes $\psi$ to the original fast index. Since $P_0 1\ne0$ the claimed projective limit follows.

## The degree-zero series

Write $k_l=D_l\cdot\beta$. The [toric mirror formula](https://arxiv.org/pdf/alg-geom/9701016v2#page=5) gives
$$
 J_0(t)=t^c\widehat\Gamma_X\sum_{E\cdot\beta=0}
             \frac{t^{\sum k_l}}{\prod_l\Gamma(1+k_l+D_l)}.          \tag{2}
$$
The summation is over effective degrees. There is no scalar mirror correction since degree one with all $k_l\ge0$ would put a single unit vector in the kernel of the ray matrix. On a negative entry $k_l=-b<0$ apply
$$
 \frac1{\Gamma(1-b+D_l)}
       =(-1)^{b+1}\frac{\sin(\pi D_l)}{\pi}\Gamma(b-D_l).
$$
In particular the negative labels must share a cone for the term to survive.

Solving $\sum k_l b_l=0$ for the primitive rays $b_l$ and imposing the extra degree-zero condition gives the following table, in the fixed order. The free coordinates $n,r,h$ are nonnegative integers because they are intersections with nef divisors. The variable $h$ occurs only in rows 11 and 12.

| Number | $(k_l)$ | Free labels in order |
| ---: | --- | --- |
| 9 | $(n,n,r,0,r,-2n,n)$ | 6,4 |
| 11 | $(n,r,-h,-2n,n-r+h,n,r,h)$ | 5,1,7 |
| 12 | $(n-r,n,n+h,-h,r,r,h,-2n)$ | 1,5,6 |
| 13 | $(n-r,n,0,r,r,n,-2n)$ | 5,4 |

The normalizations of the free labels give saturated integral coordinates. All the degrees used below for lower bounds occur. Indeed when the negative support is contained in a cone, any nef divisor may be represented nonnegatively with coefficients zero on that cone, proving nonnegative pairing. More concretely for the saddle terms one may use curves in $D$. The link has a $\mathbb P^2$ fiber over $\mathbb P^1$, as checked below. For 9 it is the product. In 11, 12 and 13 the sum of the two base rays is one fiber ray. The degree vectors with $h=0$ and $n\ge r$ are nonnegative integer combinations of the fiber line and the relation on the two base rays. The latter relation uses the section whose two-ray relation has coefficient $-1$ on the indicated fiber ray and zero on the other two. It is obtained by fixing a two-ray fiber cone containing that ray. For 9 use independently the two product lines. Pushing forward these curves gives the indicated degrees, including the normal degree.

If $n>0$, the negative coordinate $-2n$ forces $h=0$, since $D$ is disjoint from every summand of $E$. For 9 all the remaining entries are nonnegative. For the other rows they consist, after omitting zeros, of $n,n,r,r,n-r$. The case $n-r<0$ must still be bounded.

Set $g(a)=a(\log a-1)$ for $a>0$ with $g(0)=0$ and extend it oddly to $\tilde g$ on the line. Write $x=n/t$, $y=r/t$, $z=h/t$. The absolute scalar weights in (2) after reflection, taking $\Gamma(b)$ for a reflected entry and $1/k!$ for a nonnegative entry, have logarithm
$$
              -t\sum_l\tilde g(k_l/t)+O(\log(2+n+r+h)).
$$
The remaining cohomology factors, including $t^c$, are bounded by a fixed power of $1+\log(2+n+r+h+t)$ by the finite Taylor expansions of log Gamma at positive integers. The support on each of the indicated faces has positive linear degree controlling $n+r+h$. Therefore the rate tends to $-\infty$ at least as fast as $-c'(x+y+z)\log(x+y+z)$ for some $c'>0$ at infinity, by radial scaling. This controls the infinite tails even with the polynomial factors.

For $n>0$ the rates and their unique maxima are

| Number | Rate | Maximizer $(x,y)$ | Maximum |
| ---: | --- | --- | ---: |
| 9 | $g(2x)-3g(x)-2g(y)$ | $(4,1)$ | 6 |
| 11, 12, 13 | $2x\log 2-2g(y)-\tilde g(x-y)$ | $(6,2)$ | 8 |

The first uses $g(2x)=2g(x)+2x\log2$. In the second, for $x\ge y$ the variables $x-y$ and $y$ separate. For $x<y$ fix $y$. The expression is convex in $y-x$ and bounded above by the maximum at the ends, at most four. At $n=0$ the rates for 9 and 13 are respectively $-2g(y)$ and $-g(y)$. For 12 it is $-g(y)-g(z)$. For 11 the rate is $-2g(y)-\tilde g(z-y)$, bounded by three when $z\ge y$ and by two on $0\le z\le y$ by convexity in $y-z$. Thus no missing face can match the leading contribution.

There is an exponential gap outside any fixed small neighborhood of the displayed maximum. Inside it the only reflected factor is the one for $D$, with constant sign $(-1)^{2n+1}=-1$. The positive scalar weights there have sum at least $\exp(tu_0-O(\log t))$ by rounding to the nearest integer degrees. After dividing by this sum, the cohomological factors converge in the weighted average to
$$
     -\widehat\Gamma_X\frac{\sin(\pi D)}{\pi}
        \prod_{l\notin E_{\rm lab}} |k_l^*|^{-D_l},                \tag{3}
$$
where $E_{\rm lab}$ is the set of labels of $E$ and $k^*$ the table evaluated at the maximizing scaled inputs. This follows from the uniform Gamma-ratio estimate for positive arguments proportional to $t$, shrinking the neighborhood. The zero labels in $E_{\rm lab}$ can be dropped even in the $t^c$ factor since $D D_l=0$ there. The product of powers in (3) is one on $D$. Indeed its logarithm evaluates to zero on both generators of the curve space of $D$ by the two stationary equations, using the coordinates above. Thus (3) is projectively $\widehat\Gamma_X\sin(\pi D)$ and is nonzero already in codimension one.

## The sheaf

In the quotient by the distinguished ray the three fiber rays sum to zero and span a primitive plane, while the two remaining rays have opposite primitive projections. The maximal link cones take two of the first three and one of the last two. This gives a $\mathbb P^2$-bundle over $\mathbb P^1$, trivial on the two base affine charts by splitting the lattice there. The divisor $H$ has degree one on a fiber. In the original lattice an integral linear form has value one on the distinguished ray, two on the $H$ ray, zero on the other neighbors and $-1$ on each non-neighbor. Therefore $D|_D=-2H$. These identities are all tested directly on the rays in [four.py](four.py).

Let $\widetilde H$ denote the indicated divisor before restriction. The divisor resolution gives
$$
 \operatorname{Ch}(V)=
 e^{-2\pi i\widetilde H}(1-e^{-2\pi iD})
     =2i\sin(\pi D),
$$
since $(D+2\widetilde H)D=0$. This proves (1). The self-Ext sheaves are the pushforwards of $\mathcal O_D$ and $\mathcal O_D(-2H)$ in degrees zero and one. The second is acyclic on every projective-plane fiber and the first has only one global cohomology dimension in degree zero. Hence $V$ is exceptional, has Euler square one and has rank zero. In particular (1) differs from the Gamma line.
