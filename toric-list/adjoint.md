# The nef value and the speed of a spectral collision

Proposed theorem for review. This gives an arbitrary-dimensional extension of [the tuned projection](tuned.md). It relates the local spectral exponent to the nef value of a lattice polytope. Here the nondegeneracy assertion is generic on one tuning hypersurface. The [persistence argument](sharp.md) gives sharpness at **every** tuning, including simultaneous tuning, without asserting simplicity of the resulting critical points.

## Statement

Take the setting of [the opposite-pair projection](projection.md). Use the original lattice $N$, horizontal labels $u_j$ and vertical rays $\pm e$. Fix an even special relation with support $R$ and coefficients $c_i=\pm1$ on $R$ such that $\sum c_i u_i=e$. We assume positive fixed horizontal coefficients tuned on $R$, so
$$
                          \prod_{i\in R}(c_i/a_i)^{c_i}=1 .
$$
The potential is $W=z+z^{-1}+\epsilon\sum_j n_j$, with $n_j=a_j X^{u_j}$ and $z=X^e$. Write $H$ for the face of the original polar at height one on $R$, with dimension $r>0$. It is smooth in its affine lattice. Write $\tau$ for its nef value in [Di Rocco, Haase, Nill and Paffenholz, Definition 1.10 and Lemma 1.12](https://arxiv.org/pdf/1105.2415v3#page=7). Thus $1/\tau$ is the first inward lattice displacement of all facets at which the normal fan changes, including loss of dimension.

Consider critical points **escaping at $R$** in the sense of [the support estimates](tuned.md#1-which-part-of-the-fan-controls-the-collision). Their normalized horizontal vector tends to $c$ after division by $t=-(z-z^{-1})/\epsilon$, with $z\to1$, $|t|\to\infty$. We extend $c$ by zero.

1. For every such choice of coefficients the escaping values satisfy
$$
            W-2=O\left(\epsilon^{\min(1,\,2/(1+\tau))}\right).       \tag{1}
$$
2. If $\tau>1$, for generic coefficients there are nondegenerate critical points at this support with nonzero leading displacement of order exactly $\epsilon^{2/(1+\tau)}$. Here generic means outside a proper algebraic subset of the tuning hypersurface. One can even fix the coefficients on $R$ and take the other horizontal coefficients generic.
3. If $\tau>1$ and $\tau\ne3$, for those coefficients some such value has real part **strictly above the positive minimum** for all small positive $\epsilon$. The obstruction persists under any variation of the horizontal coefficients tending to that vector, including variations leaving the tuning hypersurface. Thus [the toric positive-line criterion](https://arxiv.org/pdf/2405.16979v4#page=39) cannot apply with a strictly dominant positive point on these paths. At $\tau=3$ the same conclusion holds if one of the leading critical values $A$ defined in §4 has $A^3$ outside the negative real axis.

These are local statements about one support. If a different relation is untuned one may already have a stronger obstruction at order one in the original values. The bound in (1) does not exclude competition at linear order. The point face $r=0$ has its separate [linear bound](tuned.md#1-which-part-of-the-fan-controls-the-collision).

## 1. Upper bound without a genericity hypothesis

Use the labels $J$ outside $R$ defining the facets of $H$, and their quotient vectors $v_j$ in $N/\langle R\rangle$. The lattice on $R$ is a direct summand because it is part of a facet basis. For $b\le1$ let $H(b)$ be the heights $w$ with
$$
                 w(u_i)=1\quad(i\in R),\qquad
                 w(u_j)\le b\quad(j\in J).
$$
This is the adjoint polytope at inward displacement $1-b$. Put
$$
            b_0=1-1/\tau,\qquad \beta=\max(0,b_0).
$$
For $\beta<b\le1$ each vertex is the intersection for the same basis of quotient normals as at $b=1$. All other slacks there are at least $b-\beta$. Indeed they depend affinely on $b$, are nonnegative at $\beta$ and are integers at least one at $1$.

Write $S=\max_{j\in J}|n_j|$. We claim $S=O(|t|^\beta)$. Otherwise take a subsequence with $S/|t|^\beta\to\infty$ and with convergent ratios $n_j/S$ on $J$. Set $b=\log S/\log|t|$, which lies in $(\beta,1)$ eventually. The log absolute torus coordinates divided by $\log|t|$ give the heights $1+O(1/\log|t|)$ on $R$. Change them by $O(1/\log|t|)$ to get a height equal to one there. This assigns values at most $b+O(1/\log|t|)$ on $J$, with equality up to this error for every nonzero limiting ratio.

Adjust the right sides on $J$ by $O(1/\log|t|)=o(b-\beta)$ to make this point feasible and every such label tight. All the old basis intersections remain feasible with all other slacks strictly positive. These are still all vertices since their normal cones cover the dual space. Therefore the indicated normals are independent. This contradicts the quotient of the critical equation divided by $S$, since [estimate (3)](tuned.md#1-which-part-of-the-fan-controls-the-collision) makes every off-link contribution negligible.

It follows from (4) there that $\epsilon |t|^2=O(|t|^\beta)$, and from the height formula that $\sum n_j=O(|t|^\beta)$. Thus $|t|=O(\epsilon^{-1/(2-\beta)})$ and
$$
          |W-2|=O(\epsilon^2|t|^2+\epsilon |t|^\beta)
               =O(\epsilon^{2(1-\beta)/(2-\beta)}).
$$
This proves (1).

## 2. The first dependent normals

Assume $\beta=b_0>0$. We select a face $F$ of $H(\beta)$, allowing the whole polytope, and use all the indices $J_1$ tight on its relative interior. Write $E_1$ for the real span of their quotient vectors. Our choice will have the following property. For generic nonzero complex coefficients $d_j$, the Laurent polynomial
$$
                 \sum_{j\in J_1} d_j Y^{v_j}                        \tag{2}
$$
on the torus of $E_1$ has a nondegenerate critical point of nonzero value. Use the saturated lattice on each real rational subspace. Passing to a finite-index lattice generated by the exponents has no effect on this existence statement, by the finite étale torus map.

If $H(\beta)$ loses dimension, take the whole polytope. Then zero is interior to the convex hull of the tight normals in their span. Otherwise a direction nonpositive on all and negative on at least one would give a feasible displacement freeing an inequality tight everywhere. With positive $d_j$ a unique positive critical point exists by coercivity and the positive log Hessian. It has positive value. This gives generic existence as well. Indeed the locus of coefficients admitting a nonzero-valued nondegenerate critical point is constructible by projection, and contains a complex open neighborhood by the implicit function theorem. Hence it contains a dense Zariski open set.

Suppose $H(\beta)$ is full-dimensional. Choose a dependent active set minimal under inclusion. One exists since adjacent old vertices coalesce at the first change, by [Lemma 1.12](https://arxiv.org/pdf/1105.2415v3#page=7). Use the corresponding face $F$. The cone generated by the active vectors is pointed. On each proper face of this cone the active vectors are independent. Indeed the normals on that face are precisely the active labels of a larger primal face, by moving slightly within the inequalities.

We claim that the configuration
$$
                    \mathcal B=\{0\}\cup\{v_j:j\in J_1\}
$$
consists of all the vertices of a simplicial polytope which is not a simplex. The origin is a vertex by pointedness. Any $v_j$ in the convex hull of the other vectors and zero would give a redundant inequality for $H(\beta+s)$, $0<s<1-\beta$. In coordinates centered at a relative interior point of $F$ all these inequalities have common right side $s$. But all of them are genuine facets at this level. Facets of $\operatorname{conv}\mathcal B$ through zero are simplices by the proper-face assertion. Any other facet has an exposing functional with maximum one. Move from a relative interior point of $F$ by $s$ times an extension of that functional. For small positive $s$ the labels on the exposed facet are tight at a feasible point of $H(\beta+s)$ and are therefore linearly independent. This proves simpliciality. There are more than $\dim E_1+1$ vertices by dependence.

### Why the conormal map has full rank

Here is a useful consequence of [Furukawa and Ito, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/1605.05801v2#page=2). A configuration consisting of the vertices of a simplicial polytope other than a simplex is nondefective. Work in the lattice generated by differences. If defective, the theorem gives a Cayley presentation with $p+1$ layers, and a projection with kernel dimension $c<p$ on the space of differences within the layers, after which the layer difference spaces are in direct sum.

Any proper subcollection of layers lies on a proper face, by the Cayley coordinates. Its points are affinely independent by simpliciality. Choose a nonzero affine dependence of the entire configuration. Within each layer its coefficients sum to zero, and its vector contribution is nonzero. In fact it must use every layer, and the individual layers are affinely independent. The vector contributions sum to zero, so after projection each is zero by the direct sum property. But any $p$ of them are independent by affine independence on the corresponding proper subcollection. The kernel thus has dimension at least $p$, a contradiction.

For clarity, consider the affine conormal parametrization on the dense torus. Write $s=\dim E_1$, $n=|J_1|$ and let $V$ be the matrix of the $n$ nonzero exponents. Parameters are a torus point $Y$ and a vector $q\in\ker V$. They give hyperplane coefficients
$$
             d_j=q_jY^{-v_j},\qquad d_0=-\sum q_j .
$$
The source is irreducible of dimension $n$. The closure of the image is the affine cone over the projective dual because the torus is dense in the smooth locus. Nondefect gives image dimension $n$, hence generic differential rank $n$ in characteristic zero. A tangent vector with fixed coefficients has $\dot q_j=q_j\langle v_j,\dot{\log Y}\rangle$, so its kernel is identified with the kernel of $V\operatorname{diag}(q)V^\mathsf{T}$. Thus the log Hessian is generically nonsingular. Every coefficient, including $d_0$, can be taken nonzero. In fact a coordinate vanishing identically on the dependence space would make the configuration a pyramid, and a pyramid with simplicial base facet would be a simplex. Therefore a suitable critical point exists, and constructibility and the implicit function theorem give generic existence for the $n$ coefficients of (2).

## 3. Choosing a full flag of exponents

Let $\bar u_j$ denote the image of any horizontal ray in the quotient by $R$. We now complete $E_1$ to a strictly increasing flag ending in the whole quotient. We use successive optimizations of affine heights. For related recursive constructions for positive Laurent polynomials see [Judd and Rietsch, Theorems 3.4–3.5 and §4](https://arxiv.org/pdf/1911.04463v3). We supply the argument because the coefficients at our leading critical points can have either sign or be complex.

At a rational point of the relative interior of $F$, the labels in $J_1$ have height $\beta$. All other horizontal labels outside $R$ have smaller height. For a label not in the link this follows using the cone expression in [the support estimate (3)](tuned.md#1-which-part-of-the-fan-controls-the-collision), since its height is at most $\alpha-(1-\beta)L\le0$ in that notation.

Suppose $E_i$ has been chosen with current height $w$. Vary $w$ by functionals killing $R$ and $E_i$. Minimize the maximum height on **all** horizontal labels whose quotient vectors are outside $E_i$. If there are no such vectors we have finished. Otherwise their further projections positively span the remaining quotient, since the original fan is complete and $\pm e$ vanish there. Thus the maximum is coercive in the allowed directions. Take a rational point of the relative interior of the minimizing polytope. Let $J_{i+1}$ be the maximizing labels and $E_{i+1}$ the span of their vectors together with $E_i$. The new maximum is strictly smaller than the previous one because the old point already gave strict inequalities on this list. The projected maximizing vectors contain zero in the relative interior of their convex hull. Otherwise one can move nonpositively on all, strictly negatively on at least one, contradicting either minimality or that the active inequalities hold throughout the minimizing face.

All earlier heights on the corresponding subspaces are preserved. Thus after finitely many steps there is a rational $w$ and a flag
$$
       0=E_0\subset E_1\subset\cdots\subset E_s=N_{\mathbb R}/
              \operatorname{span}_{\mathbb R}R
$$
with strictly decreasing maxima $\beta=\beta_1>\beta_2>\cdots>\beta_s$. The vectors outside $E_{l-1}$ of height exactly $\beta_l$ are precisely those in $J_l$, and they span $E_l$ modulo $E_{l-1}$. The later maxima need not be positive.

## 4. The leading systems

Choose an integral basis of $N$ extending the $u_i$ on $R$ and adapted to the flag in the quotient. This is possible using the saturated sublattices. Write a ray outside $R$ as $(p_j,v_j)$ in this basis, with $v_j$ its quotient vector, and denote by $v_{jl}$ the block of quotient coordinates belonging to the $l$th step. Use quotient torus coordinates $Y=(Y_1,\ldots,Y_s)$ in the same blocks. Define
$$
       d_j=a_j\prod_{i\in R}(c_i/a_i)^{p_{ji}},\qquad
       A_l(Y)=\sum_{j\in J_l}d_jY^{v_j}.
$$
The leading systems are the log critical equations of $A_l$ **in the block $Y_l$ only**, with the earlier blocks substituted. These are triangular since the later blocks do not occur in $A_l$.

For generic coefficients we can solve with each diagonal log Hessian nonsingular and $A=A_1(Y)$ nonzero. At the first step this is §2. At every later step the projected exponents contain zero in the interior of their convex hull in the new block. Once earlier blocks are fixed, the new coefficients are independently adjustable by nonzero factors. Thus positive coefficients in that block give a nondegenerate critical point. This argument produces a complex solution with invertible block triangular Jacobian, so constructibility and the implicit function theorem once again give a nonempty Zariski open set of coefficients. The $J_l$ are disjoint. All $d_j$ can be varied independently with the data on $R$ fixed. Positive real coefficient vectors are Zariski dense. No assertion that a particular all-ones vector belongs to this open set is required.

In what follows a **single** solution of these leading systems with the stated nondegeneracy and nonzero $A$ suffices. This is a checkable condition at nongeneric vectors as well.

## 5. Lifting to the full critical equations

Clear the denominators of $w$ on the chosen basis by $M>0$. Put
$$
 k=M\beta,\qquad \ell=M-k,\qquad D=2M-k,\qquad
 \lambda=\epsilon^{1/D},\qquad h=T'/\lambda .
$$
Here $k$ is an integer since the maximum occurs on rays, and $0<k<M$. Put $t=h^M$. In the original torus set
$$
 n_i=c_i h^M+h^k U_i\quad(i\in R),\qquad
 X^b=h^{Mw(b)}Y_b
$$
for each basis element $b$ outside $R$. Thus for every horizontal label $j\notin R$ we have
$$
    n_j=h^{Mw(u_j)}d_jY^{v_j}
                \prod_{i\in R}(1+c_i h^{-\ell}U_i)^{p_{ji}} .
$$
All powers of $h$ are integral. Impose the vector equation $\sum n_j u_j=t e$. Divide its $R$ components after cancellation by $h^k$ and its block $l$ components by $h^{M\beta_l}$. Near $T'\ne0$ these equations extend analytically through $\lambda=0$, since every term with a nonzero block $l$ has height at most $\beta_l$. At zero the quotient equations are exactly the leading systems, and
$$
          U_i=-\sum_{j\in J_1}p_{ji}d_jY^{v_j},\qquad
          \sum U_i=-\beta A .
$$
For the last identity apply $w$ and use $\sum_{j\in J_1}v_jd_jY^{v_j}=0$. The scaled vector equations have a simple solution in $U,Y$ for $T'$ near any fixed nonzero value.

The last equation is
$$
 0=\operatorname{arsinh}(\epsilon h^M/2)
               +\sum_{i\in R}c_i\log(1+c_i h^{-\ell}U_i) .
$$
Divide by $h^{-\ell}$. The limiting equation is $(T')^D=2\beta A$. Every root is simple, so the implicit function theorem gives a branch at each root. These are nondegenerate critical points for nonzero sufficiently small $\epsilon$. Indeed $h$ locally parametrizes the auxiliary $t$ with nonzero derivative, and the new torus coordinates are invertible for fixed $h$. The added scalar equation eliminates $t$ locally with nonzero derivative at fixed original torus point. Some parametrizations can describe the same branch when $M$ is not primitive.

The vertical contribution is $2+\lambda^{2\ell}(T')^{2M}/4+o(\lambda^{2\ell})$ and the horizontal contribution is $\lambda^{2\ell}(1-\beta)A(T')^k+o(\lambda^{2\ell})$. Consequently the leading displacement is
$$
    W-2=\lambda^{2\ell}
             (1-\beta/2)A(T')^k+o(\lambda^{2\ell}),\qquad
                   (T')^D=2\beta A ,                               \tag{3}
$$
using the limiting $T'$. This proves sharpness. The leading coefficients form a regular polygon of order $D/\gcd(D,k)$. Writing $\beta=p/q$ in lowest terms gives order $(2q-p)/\gcd(2,p)$. It is at least three except at $\beta=2/3$, equivalently $\tau=3$, when it equals two. In that case the two coefficients are purely imaginary exactly when $A^3$ is negative real. Otherwise some coefficient has positive real part. Since $2\ell/D<1$, it beats the positive value $2+O(\epsilon)$.

## 6. Stability when the tuning is relaxed

Let the coefficients approach the given tuned vector admitting a leading solution. Write $\delta=\log z_F$ at the varying vector, for the relation on $R$. The last logarithmic equation in §5 acquires the additive term $\delta$. The other scaled equations keep their analytic solutions with these coefficients as parameters.

First pass to a subsequence with $\delta/\lambda^\ell\to a$ finite. After multiplication by $2h^\ell$, the limiting scalar equation becomes
$$
                   (T')^D+2a(T')^\ell-2\beta A=0 .
$$
Every root is nonzero and is approached by solutions, by Rouché's theorem on disjoint small circles. The leading coefficient at this scale becomes
$$
  \frac{(T')^{2M}}4+(1-\beta)A(T')^k
    =\frac{2-\beta}{4\beta}(T')^{2M}
                   +\frac{(1-\beta)a}{\beta}(T')^M .
$$
The power sums of orders $M$ and $2M$ are $-2Ma$ and $4Ma^2$. Indeed in the reversed polynomial $1+2a x^M-2\beta A x^D$, the last term affects neither coefficient of those orders in the logarithm since $M<D<2M$. Hence the sum of the leading coefficients over the roots with multiplicity is $Ma^2$. If $a\ne0$ some have positive real part. If $a=0$ use (3).

Finally suppose $|\delta|/\lambda^\ell\to\infty$, with fixed sign along a subsequence. Set $h=T'/v$ with $v=(\epsilon/|\delta|)^{1/M}$. The scaled vector equations work unchanged and $v^\ell=o(|\delta|)$. Dividing the last logarithmic equation by $|\delta|$ gives the limiting equation $(T')^M/2+\operatorname{sgn}\delta=0$. Near any of its simple roots the vertical value is $2+\delta^2(1+o(1))$ and the horizontal contribution is $O(|\delta|v^\ell)=o(\delta^2)$. Again $\delta^2/\epsilon\to\infty$. The alternatives exhaust all subsequences. They prove persistence whenever (3) includes a coefficient of positive real part.

## 7. Finite checks of the exponents

For a vertex with facet basis $F$, write $u_j=\sum_{i\in F} x_i u_i$ for a nonincident link label. Up to the first change, the slack at inward displacement $s$ is
$$
        1-\sum_{i\in F}x_i-s\left(1-\sum_{i\in F\setminus R}x_i\right).
$$
The least positive zero of all these affine functions gives $1/\tau$. The [implementation](nef_value.py) uses this formula without any classification of low-dimensional faces. It records $\beta$ per support, using zero for point faces, and the minimum exponent in (1) per pair. A reported exponent one means the linear upper bound, with no assertion that it has to be attained.

The [transcript](nef456.log) covers 2,801 pairs with even circuits in the small lists. For all of them the exponent agrees with the separate [face-type calculation](links.py). The sixfold exponents $1/2,2/3,4/5,1$ occur for 137, 749, 173 and 1,483 pairs respectively. This comparison is geometric. In particular it does not use the generic theorem as a claim about coefficients all equal to one. The [spectral verifier](collision.py) tests those coefficients separately.

With the [input folder](README.md#completeness-and-reproduction), run

~~~sh
python links.py "$folder" 4 5 6 > "$folder/face-types"
python nef_value.py "$folder" 4 5 6 > "$folder/levels"
python nef_value.py "$folder" --report "$folder/levels" --compare "$folder/face-types"
~~~

### Sevenfolds

For the [sevenfold input](sevenfold.md#reproduction), in the folder under the name **smooth_fano_7d.gz**, run

~~~sh
python nef_value.py "$folder" 7 > "$folder/levels7"
sha256sum "$folder/levels7"
python nef_value.py "$folder" --report "$folder/levels7" > "$folder/summary7"
diff -u nef7.log "$folder/summary7"
python tuning7.py "$folder" "$folder/levels7" --targets "$folder/targets7" > "$folder/tuning7"
diff -u tuning7.log "$folder/tuning7"
~~~

The levels file has 26,500 rows, with SHA-256
**9e6a58ab4a2d336f42abede0524e7fd74536639614f7bb6969ff2f85044bb185**.
See the [counts by exponent](nef7.log) and [obstruction counts](tuning7.log).

Of these pairs, 6,301 have more than one even support and 2,076 have more than one with $\beta>0$. For 12,573 pairs there is a support with $\beta>0$ different from $2/3$. This test includes some cases where the largest $\beta$ is $2/3$. Apply [sharpness and stability](sharp.md) to the selected support.

The [sign check](tuning7.py) treats all 2,192 supports with $\beta=2/3$. To get the labels tight everywhere on $H(\beta)$ intersect the equality lists at the limiting old vertices. These vertices still generate the whole polytope at the first change. Indeed a point there can be approximated from the less displaced polytopes, each the convex hull of its old vertices. At level $2/3$ tightness in the chart of an old vertex is tested by assigning height 3 to its labels on $R$ and height 2 to its other labels and testing equality with 2. In all these cases exactly three labels remain tight, and their quotient vectors have rank two and sum zero. The first equations therefore say their monomials are equal. The cube of the first critical value is $27\prod d_j$ over those three labels. Its sign is independent of positive coefficients, read from the parity of the sum of the three coordinates over the negative entries of $c$ in the original facet basis. There are 1,629 positive and 563 negative supports. The positive ones rule out a further 1,360 pairs.

Thus **13,933 of the 26,500 pairs** have a uniform obstruction to strict dominance of the positive point on every compact positive coefficient set. The other pairs consist of 445 with purely imaginary first displacements from these triangles and 12,122 with at most linear shifts. The [second displacement](triangle7.md) rules out 132 further pairs from the imaginary group and brings the uniform count to 14,065.
