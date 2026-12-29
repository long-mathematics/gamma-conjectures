# The collision at the positive vertical value

Proposed extension of [the opposite-pair projection](projection.md), 29 December 2026. This concerns the existence problem [GHIKLS, Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30) along a specified real path. We distinguish failure on the path from failure of existence. See also the [nef value theorem](adjoint.md) for the general bound and the [Hodge argument](sharp.md) for sharpness at arbitrary tunings.

We retain the notation of that projection. The dimension is $d+1$. The potential is
$$
 W=z+z^{-1}+\epsilon P_z,\qquad n_j=a_j z^{h_j}y^{b_j},\qquad P_z=\sum n_j ,
$$
with $a_j>0$ fixed and $\epsilon>0$ tending to zero. Its positive critical value is
$$
                T=2+\epsilon\min_{y>0}P_1(y)+O(\epsilon^2) .         \tag{1}
$$
Indeed solve the vertical equation and the horizontal equations divided by $\epsilon$ near the positive minimum. At zero the vertical derivative in log coordinates is two and the horizontal Hessian is positive definite. We ask whether $T$ is simple and strictly rightmost for all small enough $\epsilon$. If so its principal line is Gamma by the positive thimble [GHIKLS, Theorems 7.5 and 7.7](https://arxiv.org/pdf/2405.16979v4#page=39).

An even relation with $z_F\ne 1$ already prevents this, by the [limiting characteristic polynomial](projection.md#statement). Hence assume that all even relations are tuned to $z_F=1$, as happens at $a_j=1$. There can now be additional values approaching two. The multiplicity at the limit alone does not decide the question.

## 1. Which part of the fan controls the collision?

For a tuned relation put $R=\{i:c_i\ne0\}$ and extend $c$ by zero. Collect facets with the same support. In the original lattice
$$
             e=\sum_{i\in R}c_i u_i,\qquad c_i=\pm1,\qquad
             \sum c_i=0,\qquad \prod (c_i/a_i)^{c_i}=1 .
$$
The last product runs over $R$. Define the face $H$ of the original polar by requiring height one on $R$. It has dimension $r=d+1-|R|$ and every height on it vanishes on $e$. Write $J$ for the labels outside $R$ tight somewhere on $H$. Each vertex of $H$ corresponds to an original facet containing $R$, hence has precisely $r$ more labels. Their images are a basis modulo the span of $R$. This is because the original facet is a lattice basis. Thus $H$ is a smooth lattice polytope with these primitive facet normals in the quotient. In particular the normals at its vertices give complete cones in the quotient. A label tight at a vertex but outside $R$ defines an actual facet of $H$, by simplicity.

Here are two consequences.

* If $r=0$, every escaping value at this support has a finite first displacement, given in (5) below.
* If $r=1$, let $\ell$ be the integral length of $H$. For $\ell=1$ the path **always fails**, even with exact tuning. Three critical points at this support give
$$
   W=2+A\epsilon^{2/3}+O(\epsilon),\qquad 4A^3=27K^2,               \tag{2}
$$
where the nonzero real number $K$ is specified below. One of the three displacements is strictly positive. For $\ell\ge2$ the displacements are of order at most $\epsilon$, with an explicit finite list of possible coefficients. In dimension five all even relations have $r=1$.

We first prove estimates valid for arbitrary $r$. Consider a sequence of critical points with $W\to2$. By [the compactness argument](projection.md#2-compactness-and-possible-limits), $z\to1$ and $\epsilon n_j\to0$. For bounded $y$ in the torus the displacement in (1) is replaced by the value of $P_1$ at a critical point, up to $o(\epsilon)$. Here and below bounded in the torus includes the inverse coordinates.

If $y$ escapes, the largest modulus among the $n_j$ tends to infinity. After passing to a subsequence the ratios of all $n_j$ to that modulus converge. The surviving labels belong to one projected facet, by applying its supporting-height argument to the logarithms as in [the first-order test](projection.md#4-the-first-order-test). The horizontal equation forces the limiting vector to be a nonzero multiple of the unique relation. In particular the survivors are exactly one $R$. The full critical equation now reads
$$
 \sum n_j u_j=t e,\qquad
 t=-\frac{z-z^{-1}}{\epsilon},\qquad
 |t|\to\infty,\quad n_i=c_i t+\Delta_i\ (i\in R),\quad
 \Delta_i=o(|t|),\quad n_j=o(|t|)\ (j\notin R).
$$
Put $S=\max_{l\in J}|n_l|$, taking zero for an empty list.

For $j\notin R\cup J$ take a vertex of $H$ for which the image of $u_j$ lies in the cone of its tight quotient normals. In the basis there write
$$
        u_j=\sum_{i\in R}p_i u_i+\sum_l q_l u_l,\qquad
        q_l\ge0,\quad L=\sum q_l,\quad \alpha=\sum p_i+L\le0 .
$$
Indeed the last integer is the height at the vertex and is strictly below one. Monomial identities give
$$
                  |n_j|=O\big(|t|^\alpha(S/|t|)^L\big).              \tag{3}
$$
Only the terms with $L=\alpha=0$ can have a nonzero limit. Denote the sum of these limits by
$$
           C_0=\sum_{\{j:L=\alpha=0\}}a_j\prod_{i\in R}(c_i/a_i)^{p_i}.
$$
For these terms $u_j$ belongs to the span of $R$, and $p$ is independent of the vertex. The two vertical labels do not occur in this sum or in $P_z$.

Independence on $R$ gives $\Delta_i=O(1+S)$. For any height $w$ equal to one on $R$ one has $w(e)=0$, so
$$
 \sum_{i\in R}\Delta_i=-\sum_{j\notin R} w(u_j)n_j,\qquad
 P_z=\sum_{j\notin R}(1-w(u_j))n_j .
$$
Tuning and the exact identity $z=\prod_{i\in R}(n_i/a_i)^{c_i}$ give
$$
 -\operatorname{arsinh}(\epsilon t/2)
     =\log z=\sum_{i\in R}c_i\log(1+c_i\Delta_i/t)
     =\frac{\sum\Delta_i}{t}+O((1+S)^2/|t|^2).                   \tag{4}
$$
Use the branches near zero for the inverse hyperbolic sine and near one for all logarithms. If $S$ is bounded, $\epsilon t^2$ stays bounded and $W=2+O(\epsilon)$. In particular, for $r=0$, $\sum\Delta_i=o(1)$ by (3), so $\epsilon t^2=o(1)$ and
$$
                    W=2+\epsilon C_0+o(\epsilon).                   \tag{5}
$$

## 2. A simplex in any dimension

Suppose $H$ is an $r$-simplex, $r\ge1$. Put $m=r+1=|J|$. Every set of $m-1$ normals is a basis of the quotient lattice, so the positive primitive relation in that quotient has all coefficients one. In the **original** lattice set
$$
 \sum_{l\in J}u_l=\sum_{i\in R}\kappa_i u_i,\qquad
 k=\sum\kappa_i,\qquad
 K=\prod_{l\in J}a_l\prod_{i\in R}(c_i/a_i)^{\kappa_i},
 \qquad \ell=m-k .
$$
At a vertex of $H$ the omitted normal has slack $\ell$, necessarily a positive integer. For $m=2$ this is the length used in (2). The mean height $w$ of the vertices takes value $k/m$ on $J$.

The quotient equation and (3) give $n_l=s+O(S/|t|)$ for all $l\in J$, with $s$ any one of the $n_l$. Indeed every off-link term nonzero in the quotient has $L\ge1$. The kernel on $J$ is the constant vector. Hence $|s|\sim S$. The product identity gives
$$
             \prod_{l\in J}n_l=K t^k\prod_{i\in R}
                    (1+c_i\Delta_i/t)^{\kappa_i},\qquad
             s^m\sim K t^k .                                      \tag{6}
$$
For $k\le0$ we have $\sum\Delta_i=o(1)$ by the mean height and (3), and $\epsilon t^2=o(1)$ by (4). Thus for $k<0$ we again get (5), and for $k=0$ the list of possible first displacements is
$$
                        C_0+m\sigma,\qquad \sigma^m=K .              \tag{7}
$$
This proves in particular the stated necessary bounds for long segments.

For $0<k<m$ there are exactly $D=2m-k$ escaping critical points at this support, all nondegenerate for small $\epsilon$. Using $\lambda=\epsilon^{1/D}$, their values satisfy
$$
 W=2+\frac D2\,\sigma\lambda^{2\ell}+o(\lambda^{2\ell}),\qquad
 \sigma=\frac{\tau^2}{2k},\qquad \tau^D=(2k)^m K .                  \tag{8}
$$
They are counted as points even when some leading values agree. The exponent $2\ell/D$ is less than one. The coefficients in (8) are nonzero and form a regular polygon of order $D/\gcd(2,D)$. At least one has positive real part unless $D=4$ and $K<0$. The length-one segment gives (2), with analytic expansions in $\epsilon^{1/3}$.

To prove this, (3) and the mean height give $\sum\Delta_i\sim-ks$. Equation (4) now implies $\epsilon t^2\sim 2ks$. Together with (6) this bounds $\lambda^m t,\lambda^k s$ above and away from zero in modulus and gives the displayed leading equations.

For existence and simplicity introduce a separate variable for $t$ and set
$$
    t=\lambda^{-m}T',\qquad
    n_i=c_i t+\lambda^{-k}U_i,\qquad n_l=\lambda^{-k}S_l\ (l\in J).
$$
The monomials on $R$ and on any $m-1$ of $J$ are torus coordinates up to constants. Use (6) as the single additional monomial identity, with equality in its product formula. Express the other terms in these variables using (3). They are analytic near each proposed limit since $m\alpha-\ell L\le0$, and the leading coordinates are nonzero. For each term one may use the vertex chosen for that term, since (6) identifies all the choices.

Multiply the full vector equation by $\lambda^k$ after subtracting $t e$, multiply the product equation by $\lambda^{mk}$, and divide the logarithmic equation in (4) by $\lambda^\ell$. These equations are analytic, with limits
$$
  \sum_{i\in R} U_i u_i+\sum_{l\in J}S_l u_l=0,\quad
  \prod S_l=K(T')^k,\quad
  -T'/2=\sum U_i/T'.
$$
The linear equation gives $S_l=\sigma$, $U_i=-\kappa_i\sigma$. The remaining two give (8) with $T'=\tau$, all simple roots. Thus the implicit function theorem constructs precisely the branches claimed. Any further branch would have a subsequence giving one of these same nonsingular limits. The product equation and the equation defining $t$ eliminate the two auxiliary variables with nonzero derivative for each small nonzero $\lambda$. This proves nondegeneracy in torus coordinates.

Finally $P_z\sim\ell s$ and $z+z^{-1}=\sqrt{4+\epsilon^2 t^2}$ on this branch. Their contributions in order $\lambda^{2\ell}$ are $\ell\sigma$ and $\tau^2/4$, giving (8).

## 3. The purely imaginary leading pair

The exceptional possibility in (8) has $m=3,k=2,K<0$. Set
$$
              B_2=\sum_{i\in R}c_i\kappa_i^2,\qquad
              B_3=\sum_{i\in R}\kappa_i^3 .
$$
For each of $\tau^4=64K$, $\sigma=\tau^2/4$ we obtain
$$
       W=2+2\sigma\epsilon^{1/2}
              -\frac{B_2\tau^3}{32}\epsilon^{3/4}+O(\epsilon).
$$
If $B_2\ne0$, one of the cubic coefficients has positive real part and the path fails. If $B_2=0$, the expansion instead reads
$$
       W=2+2\sigma\epsilon^{1/2}
          +\left(C_0+\frac{(2-B_3)K}{6}\right)\epsilon
          +O(\epsilon^{5/4}).                                     \tag{9}
$$
The leading displacement then has zero real part, so the real coefficient in parentheses matters.

Here are the details. Use $\lambda=\epsilon^{1/4}$, $T'=\lambda^3 t$, $S'=\lambda^2 s$, $x=s/t=\lambda S'/T'$. From the quotient equation, $n_l=s+O(\lambda)$. We have $\Delta_i=-\kappa_i s+O(1)$, with $\sum(\Delta_i+\kappa_i s)=O(\lambda)$ by the mean height and (3). For the sum estimate, terms of height zero in the span of $R$ have zero coefficient. The product identity and (4) give
$$
 \begin{split}
 \log\frac{(S')^3}{K(T')^2}&=-B_2x-\tfrac12 B_3 x^2+O(\lambda^3),\\
 \lambda T'/2-\lambda^3(T')^3/48
        &=2x+\tfrac12 B_2x^2+\tfrac13 B_3 x^3+O(\lambda^4).
 \end{split}
$$
The $O(1)$ corrections to $\Delta_i$ in the second line contribute only $O(\lambda^4)$ by the sum estimate. Write $T'/\tau=1+t_1\lambda+t_2\lambda^2+\cdots$ and $S'/\sigma=1+s_1\lambda+s_2\lambda^2+\cdots$. Then
$$
     3s_1-2t_1=-B_2\tau/4,\qquad
     2t_1-s_1=B_2\tau/16 .
$$
If $B_2=0$ we have $t_1=s_1=0$ and
$$
     3s_2-2t_2=-B_3\tau^2/32,\qquad
     2t_2-s_2=(4+B_3)\tau^2/96 .
$$
On a critical branch $dW/d\epsilon=P_z=s+C_0+O(\lambda)$ by the mean height formula. Integration gives the stated expansions.

## 4. Polygon faces

Let $r=2$. For $0\le b\le1$ define $H(b)$ in the affine space of heights equal to one on $R$ by $w(u_j)\le b$ for $j\in J$. Only the link inequalities are used. Thus $H(1)=H$. We prove the following alternatives for polygons with at least four sides.

* If $H(0)\ne\varnothing$, every escaping branch at this support has $W-2=O(\epsilon)$.
* Otherwise $H$ is a quadrilateral of lattice width one in the direction of some facet normal. There are branches with $W-2$ of order $\epsilon^{2/3}$ and positive real part. This prevents strict dominance of (1).

### Shrinking the polygon

Write $v_j$ for the primitive normals in cyclic order in the quotient lattice, oriented so consecutive determinants equal one. Write $v_{j-1}+v_{j+1}=a v_j$ at a fixed normal $j$ (here $a$ is an integer independent of the mirror coefficients). With $H(1)$ of integral edge length $L_j$ there, its signed length between the two neighboring intersections at level $b$ is
$$
                       L_j-(2-a)(1-b).
$$
Indeed this is the slack for $j+1$ at the intersection of $j-1,j$, measured in primitive steps by the determinant-one condition. It is positive at $b>0$ if $a\ge1$. If $a\le0$ it is positive whenever there is a strictly feasible height. To see this, the expression $w(u_{j-1})+w(u_{j+1})-a w(u_j)$ is constant and strictly below $(2-a)b$ there.

Hence for every strictly feasible $b>0$ all edges persist. In detail the intersections of successive lines give a closed path of positive edge lengths with its successive normals in strictly increasing cyclic order. It bounds a convex polygon with precisely those sides. One can check each supporting inequality along the path since the increments of its linear functional change sign only at the two opposite directions. At the first non-strict level, take limits of these vertices.

If $H(0)\ne\varnothing$, all $b>0$ are strictly feasible by interpolation. Each signed length is at least $b$ for $b\le1$ by linearity. Suppose $S$ grows without bound on a subsequence. Use $b=\log S/\log|t|$. The log absolute torus coordinates divided by $\log|t|$ give height $1+O(1/\log|t|)$ on $R$. Correct them to one there with a change of the same order by independence. The link heights are at most $b+O(1/\log|t|)$. Those for which $n_j/S$ has nonzero limit are equal to $b$ up to this error, passing to a further subsequence. Perturb the right sides of the link inequalities by $O(1/\log|t|)=o(b)$ so the corrected height is feasible and those labels are tight. The signed lengths stay positive, as they change by only $o(b)$. The tight normals are therefore independent. But dividing the quotient equation by $S$ and using (3) gives a nontrivial dependence. This contradicts unboundedness. Now apply (4).

If $H(0)=\varnothing$, let $b_*>0$ be its first feasible level as $b$ increases. The limiting polygon is a segment or a point. In the point case all the integers $a$ are nonpositive since every signed length vanishes. Each pair of successive turning angles then sums to at least $\pi$, by the sign of $\det(v_{j-1},v_{j+1})$. Summing gives at most four sides, and for four we have $a=0$ throughout. Thus all lengths were one and $b_*=1/2$.

In the segment case precisely two edges remain of positive length, with opposite normals. Indeed the limiting path goes along the segment and back, and the normals are distinct. At any zero-length edge $j$ one has $a\le0$ and the slack sum above vanishes. Thus both neighboring inequalities hold with equality on the whole segment, and $a<0$ would require the same of $j$, impossible for adjacent independent normals. It follows that the disappearing sides are each between the two persistent ones, so there are exactly four sides and $a=0$ on the disappearing sides. Again $b_*=1/2$. The persistent normals are opposite with width one. Conversely such a width makes $H(0)$ empty.

### The branches at width one

In a quotient basis name the four rays $p,q,v,w$ with images
$$
              (1,0),\ (-1,0),\ (0,1),\ (a,-1).
$$
Here $p,q$ have width one, and by switching them take $a\ge0$. Such a basis follows from the cyclic determinants. Write the two relations upstairs as
$$
 u_p+u_q=\sum_{i\in R}\kappa_i u_i,\qquad
 u_v+u_w=a u_p+\sum_{i\in R}\nu_i u_i .
$$
Let $K=a_p a_q\prod(c_i/a_i)^{\kappa_i}$ and
$M=a_v a_w a_p^{-a}\prod(c_i/a_i)^{\nu_i}$. We have $\sum\kappa_i=1$. Put $k=\sum\nu_i$, $h=2k+a$. At $b_*=1/2$, heights on $v,w$ sum to $h/2$. Thus $h<2$ for a segment, and $h=2$ with $a=0$ for a point.

Set $\lambda=\epsilon^{1/6}$ and use
$$
 t=T'/\lambda^4,\qquad
 n_i=c_i t+U_i/\lambda^2,\qquad
 (n_p,n_q)=(P,Q)/\lambda^2,\qquad
 (n_v,n_w)=(V,W')/\lambda^h .
$$
The reduced equations are analytic near nonzero leading $T',P,Q,V,W'$. Indeed take the monomials for $R,p,v$ as coordinates and the two product identities for the remaining link terms. Terms from (3) are analytic since every nonnegative power belonging to a link label in the chosen cone brings a factor $\lambda^2$ or $\lambda^{4-h}$ in addition to $\lambda^{-4\alpha}$. The second quotient equation is multiplied by $\lambda^h$, which could have negative exponent. Every off-link term in that equation has a positive exponent of $v$ or $w$ in (3), so still vanishes at least to order four.

Scale the other components of the vector equation by $\lambda^2$, and divide the logarithmic equation by $\lambda^2$. The quotient equations give $P=Q$ and $V=W'$ at zero (when $h=2$ we have $a=0$). The remaining vector equation determines all $U_i$ uniquely. The product and logarithmic equations become
$$
 P^2=K T',\qquad V^2=M P^a(T')^k,\qquad
 (T')^2/2=P+\mathbf 1_{h=2} V .
$$
For $h<2$ the nonzero solutions have $(T')^3=4K$, with two simple choices of $V$ for each. For $h=2$, take a ratio $d'=V/P$ with $(d')^2=M/K$ and $1+d'\ne0$. Then $(T')^3=4K(1+d')^2$. These are again simple solutions. In either case the implicit function theorem gives branches with
$$
                 W=2+\tfrac34 (T')^2\epsilon^{2/3}
                         +o(\epsilon^{2/3})
$$
using the limiting $T'$. This follows by using a height in $H(1/2)$ in the formula for $P_z$. For each chosen ratio the three leading coefficients include one with positive real part. No assertion about additional branches with zero coefficient is needed.

## 5. Allowing the weights to vary

The length-one obstruction cannot be bypassed by a small adjustment of the horizontal coefficients. More generally, let the simplex of §2 have $0<k<m$. Assume $k$ is odd or $K>0$. The sign of $K$ depends only on the labels of the relation. For **any compact subset of the strictly positive coefficient orthant**, the positive point fails to be strictly rightmost for every coefficient vector in that subset once $\epsilon$ is sufficiently small. There is no continuity or rate requirement on the choice of vector.

To prove uniformity, take a sequence with coefficients tending to a positive vector $a^0$, writing $a$ for a member of the sequence. If the relation at $a^0$ is not tuned, a value tends to a real number strictly greater than two. This follows from the limiting characteristic polynomial, also continuous in the coefficients up to $\epsilon=0$ by the nef matrix formula. Thus suppose $z_F(a^0)=1$.

Construct a real curve of solutions in the torus to the vector equation $\sum n_j u_j=t e$ **before** imposing the last equation for $t$. Fix a label $l_0\in J$, and use a positive variable $v$ tending to zero. In the coordinates of §2 put
$$
     t=v^{-m}T',\qquad
     n_i=c_i t+v^{-k}U_i,\qquad n_l=v^{-k}S_l,\qquad S_{l_0}=1 .
$$
Use just the vector and product equations of that section. At zero their unique linear solution for the link and the corrections is $S_l=1$, $U_i=-\kappa_i$, and the last equation is $K(T')^k=1$. By the sign hypothesis it has a nonzero simple real root $\tau_0$ at $a^0$. The real implicit function theorem gives an analytic family near $(0,a^0)$ with $T'$ of constant sign. No fractional powers of negative torus coordinates are needed, since the chart uses a lattice basis.

Along this family, uniformly for nearby $a$, the vertical coordinate is real positive and
$$
 \log z=\log z_F(a)-\frac{k}{T'}v^\ell+o(v^\ell),\qquad
 P_z=(\ell+o(1))v^{-k}.
$$
These follow from the exact monomial identity and the mean height, with $\ell=m-k$. For the given $\epsilon,a$ solve
$$
              \log z+\operatorname{arsinh}
                   \big(\epsilon T'/(2v^m)\big)=0 .                 \tag{10}
$$
At any fixed sufficiently small $v_0>0$ the left side eventually has sign opposite to $\tau_0$. As $v\downarrow0$ for fixed $\epsilon,a$ it has the sign of $\tau_0$. There is a root in between, and such roots tend to zero along the sequence. Indeed at $\epsilon=0,a=a^0$ the sign is strictly opposite to $\tau_0$ throughout $(0,v_0]$, uniformly away from zero on compact subintervals.

At this critical point $W\ge 2+\epsilon P_z$ because $z>0$. Here $P_z$ tends to positive infinity, whereas $T\le2+\epsilon\sum a_j$ by evaluating at the identity. Thus a real value strictly exceeds $T$. Compactness and the subsequence argument give the asserted uniformity.

In particular for a length-one segment the obstruction holds for **all comparable positive horizontal weights**. Approaching zero or infinity in some coefficient ratio, or taking another direction in the parameter space, remains possible.

## 6. A trace argument and the exceptional scale

In fact the uniform obstruction of §5 holds for **every** simplex with $0<k<m$ except possibly the purely imaginary case of §3. It also holds for the width-one polygons of §4. Here the competing value need not be real.

Use the same sequence reduction and put $\delta=\log z_F(a)$, so $\delta\to0$. Begin with the simplex. Keep $\ell=m-k$, $D=2m-k$, $\lambda=\epsilon^{1/D}$. Near nonzero $T'$ the scaled vector and product equations of §2, without the logarithmic one, solve for the other variables analytically. Indeed their limits give $U_i=-\kappa_i\sigma$, $S_l=\sigma$, $\sigma^m=K(T')^k$ with $\sigma\ne0$. This works over the complex numbers and with the coefficients as parameters. The logarithmic equation now uses
$$
         \log z=\delta+\sum_{i\in R}c_i\log(1+c_i\Delta_i/t).
$$

If $\delta/\lambda^\ell\to q$ finite, divide the logarithmic equation by $\lambda^\ell$. The limiting equation is
$$
   k\sigma=T'(T'+2q)/2,\qquad
   (T')^\ell(T'+2q)^m=(2k)^m K .
$$
Here and in the limiting equations $K$ is evaluated at the limiting coefficients. Both $T'$ and $T'+2q$ are nonzero. Every root gives critical points nearby. Indeed choose the analytic determination of $\sigma$ specified by the first equality. On a small circle around the root the scalar analytic equation converges uniformly to a function nonvanishing on the circle. Rouché's theorem gives nearby zeros even at a multiple root.

The limiting coefficient of $W-2$ divided by $\lambda^{2\ell}$ is
$$
              F(T')=\frac{(T')^2}4+\ell\sigma
                    =\frac{D(T')^2+4\ell q T'}{4k} .
$$
The sum of these coefficients, with multiplicity over the degree-$D$ polynomial, equals $m q^2$. Indeed $D\ge3$, the first two power sums are $-2mq$ and $4m q^2$, and $D-2\ell=k$. For $q\ne0$ there is a coefficient of strictly positive real part. At $q=0$ use (8).

If $|\delta|/\lambda^\ell\to\infty$, pass to a fixed sign of $\delta$ and do the vector and product scaling with $v=(\epsilon/|\delta|)^{1/m}$ in place of $\lambda$. Then $v^\ell=o(|\delta|)$. Divide the logarithmic equation by $|\delta|$. Its limit is $\operatorname{sgn}(\delta)+T'/2=0$. Any product determination near this nonzero solution works. Thus $z+z^{-1}=2+\delta^2(1+o(1))$ and $\epsilon P_z=O(|\delta|v^\ell)=o(\delta^2)$. Since $\delta^2\gg\epsilon$ with diverging ratio, there is again failure. These two alternatives exhaust sequences after subselection.

For a width-one polygon, use the scaling of §4 and first suppose $\delta/\epsilon^{1/3}\to q$. In the segment case put $K'=K$. In the point case choose one of the ratios $d'$ with $1+d'\ne0$ and put $K'=K(1+d')^2$. For $T'$ fixed the remaining scaled vector and product equations have a simple solution by the same two nonzero square-root choices as in §4. The equation for $T'$ and the leading coefficient are now
$$
             T'(T'+2q)^2=4K',\qquad
             F(T')=3(T')^2/4+qT' .
$$
The trace is $2q^2$. At $q=0$ use the three cubic roots. When $|\delta|/\epsilon^{1/3}\to\infty$, replace $\lambda$ in the polygon scaling by $(\epsilon/|\delta|)^{1/4}$. Its square is $o(|\delta|)$, so the same simple limiting vertical equation and dominance by $\delta^2$ apply. This completes the uniform obstruction.

### How close to tuning in the imaginary case?

Suppose $m=3,k=2,K<0$ and $B_2=0$. For a sequence with the positive point strictly rightmost we necessarily have
$$
                            \delta=O(\epsilon^{3/4}) .              \tag{11}
$$
More precisely, along $\delta/\epsilon^{3/4}\to u$ the maximum real part among the four branches is
$$
 2+\epsilon\left(C_0+\frac{(2-B_3)K}{6}
                  +\frac{|64K|^{1/4}}{\sqrt2}|u|\right)
                  +o(\epsilon) .                                   \tag{12}
$$
The coefficients on the right use the limiting vector. This describes the obstruction from these four branches only. For instance a coefficient strictly larger than $\min P_1$ forces failure.

To prove the bound, the two preceding regimes first imply $\delta=o(\lambda)$ for $\lambda=\epsilon^{1/4}$. The scaled implicit equations near each simple root at $q=0$ are analytic in the independent arguments $\lambda,a,q$, with the vertical logarithm using $\lambda q$ in place of $\delta$. For $q=0$ this amounts to using $z/z_F(a)$ in the vertical pair, keeping the horizontal monomials unchanged. This is a legitimate auxiliary potential, so the calculation of (9) holds there for all nearby $a$. For $q=\delta/\lambda$ we recover the original potential.

The analytic quotient $(W-2)/\lambda^2$ has leading function $F$ above. Differentiating the limiting polynomial at $q=0$ gives $dT'/dq=-2m/D$, hence $dF/dq=-\tau$. The four $\tau$ have real parts $\pm |64K|^{1/4}/\sqrt2$. Uniformly near the limiting vector, the real shift from the $q=0$ values is therefore
$$
                  -\lambda\delta\Re\tau+
                       O(\delta^2+\lambda^2|\delta|).
$$
If $|\delta|/\lambda^3$ were unbounded, some branch would beat the order-$\epsilon$ displacement along a subsequence. This proves (11). Substitution of (9) gives (12). See the [32 sixfold applications](strips.md) for an exact local SR test.
