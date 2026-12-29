# Principal classes under a blowup in codimension two

This is a proposed transfer theorem for [Galkin, Hu, Iritani, Ke, Li and Su, Questions 6.12–6.13](https://arxiv.org/pdf/2405.16979v4#page=30). It uses the formal decomposition of [Iritani, Theorem 5.18](https://arxiv.org/pdf/2307.13555v3#page=58). The [extremal calculation](vertical.md) is related to [Shen and Shoemaker, Theorem 1.4](https://arxiv.org/pdf/2502.08762v2#page=5). Here the comparison must retain the first horizontal term in the connection and the normalization of every column. Independent review is open.

Let $X$ and $Y=\operatorname{Bl}_Z X$ be smooth complex projective Fanos, with $Z$ smooth connected of codimension two. Write $p:Y\to X$, let $E$ be the exceptional divisor, and put $c=c_1(X)$, so $c_1(Y)=p^*c-E$. Use the small product on even cohomology. For a logarithmic parameter $L\in H^2(X,\mathbb C)$ put
$$
          L_\epsilon=p^*(L+c\log\epsilon),\qquad \epsilon>0.
$$
Thus the exceptional curve has weight one. Equivalently, by simultaneous anticanonical scaling, we can use $p^*L+E\log\epsilon$, giving it weight $1/\epsilon$.

**Claim.** If $c\star_{\exp L}$ has a simple strictly rightmost eigenvalue, then so does $c_1(Y)\star_{\exp L_\epsilon}$ for all sufficiently small $\epsilon>0$, and
$$
   [A_X(L)]=[\widehat\Gamma_X w]\quad\Longrightarrow\quad
   [A_Y(L_\epsilon)]=[\widehat\Gamma_Y\,p^*w].
$$
Here $w$ is an arbitrary even complex cohomology class. More generally each strict cut by real part in the base spectrum transfers to the corresponding cut in the group of eigenvalues tending to zero, with exactly the pulled-back space of indices in the Gamma framing.

In particular a real Gamma point on $X$ gives a real Gamma point on $Y$. The construction iterates along any such sequence of Fano blowups. An exceptional object giving the base class pulls back to one giving the new class, since $Rp_*\mathcal O_Y=\mathcal O_X$ and derived pullback is fully faithful. The argument asserts nothing about the value at all ones on $Y$.

The [higher-codimension argument](higher.md) gives a transfer criterion in codimension three, and a failure of the simple rightmost condition on this real path in every codimension at least four. It uses a [single integral for all codimensions](integral.md).

For [Gamma II on a convergent germ](germs.md) we assume both inputs have Gamma II, with all three varieties Fano. This allows arbitrary anticanonical restriction. For a [specific small point in any codimension](collection.md), we impose proportional anticanonical restriction and simple spectra on the two inputs. The [extension to coalescing values](coalescence.md) needs semisimple input algebras. The [exceptional component](satellite.md) also gives a [principal object at negative exceptional weight](collection.md#the-principal-object-at-negative-exceptional-weight).

The [convergence argument](analytic.md) proves a separate claim on the formal decomposition. For Fano inputs with convergent big products it gives analytic parameters, factorial bounds on each $z$ coefficient of the splitting, and generic semisimplicity if both inputs have it. It requires neither proportional restriction nor semisimple small algebras.

## The two scales

Set $Q^d=\exp(L\cdot d)$ for curve degrees on $X$ and allow a horizontal multiplier $h$, so $Q_h^d=h^{c\cdot d}Q^d$. On $Y$ take the weights of pushforward degrees, so the exceptional weight is fixed at one. Write
$$
    A(h)=c_1(Y)\star,\qquad B(h)=p^*c\star,\qquad U_X=c\star_{\exp L}.
$$
The matrices on $Y$ are polynomials in $h$ by Fano degree bounds. We use $t=1/z$, $x=\epsilon t$ and $h=\epsilon u$. In the Gamma framing a column on $Y$ satisfies
$$
   \partial_t y=(-A(h)+\mu_Y/t)y,\qquad
   u\partial_u y=-t B(h)y .
$$
On the cohomology of a variety $V$, $\mu_V$ acts by $k-\dim_{\mathbb C}(V)/2$ on $H^{2k}$. Write $d_X$ for the operator acting by $k$.

At $h=0$, $A(0)=c_1(Y)\cup-P$ with $P$ the projection to the exceptional summand along $p^*H(X)$, and $B(0)=p^*c\cup$. In particular there are two spectral groups, at zero and $-1$, of sizes $\dim H(X)$ and $\dim H(Z)$ respectively. We write $H$ for even cohomology. The [vertical proof](vertical.md) also determines the Gamma normalization at this boundary.

For small complex $h$ let $W(h,t)$ be the values at $t$ of solutions in the first group, defined by the bound $O(e^{t/2})$ at positive infinity. This space is holomorphic in $h$. Uniformly there, it tends as $t\to\infty$ to the zero-group Riesz space of $A(h)$, with error $O(1/t)$ in graph coordinates. Indeed apply the [two-kernel integral equation](../flag-bundles/limits.md#exponential-cuts) to $e^{-t/2}y$ on the tail starting at $t$. The stable initial value is prescribed and the unstable initial value is an integral with an exponentially decaying kernel against a perturbation of norm $O(1/t)$. The bound is uniform since the unscaled gap stays open. Solutions transported over short parameter paths preserve the group, since the bound can be tightened slightly without changing its dimension and transport costs at most $e^{Ct\,\mathrm{length}}$ in logarithmic parameters.

In the framing
$$
 y=(2\pi)^{-\dim Y/2}S_Y(p^*(L+c\log h),z)t^{\mu_Y}t^{-c_1(Y)}
             \widehat\Gamma_Y\,v
$$
the index space of $W$ is exactly $p^*H(X)$. To check this, remove the classical divisor exponential from the right of $S_Y$. What remains is holomorphic at $h=0$ with value the vertical calibration. This follows from the divisor equation with constant nilpotent residue after factoring the logarithm. At positive Taylor order $j$ invert $jI+t\operatorname{ad}_{p^*c\cup}$, whose inverse is $O(1/j)$ at fixed $t$. The initial matrix is fixed by the large-radius calibration in the exceptional variable and commutes with pullback cup products by the projection formula. This argument first works for small exceptional weight and continues to one by its polynomial divisor equation.

For any index in the group along small positive $h$, apply a local holomorphic annihilator of $W$ at fixed $t$ to its column. The result vanishes and is a polynomial in $\log h$ with holomorphic coefficients. Every coefficient vanishes, by taking the first nonzero Taylor order. In particular the log-free boundary column belongs to $W(0,t)$. This boundary framing is invertible. All pullback indices have such boundary columns by the [explicit computation](vertical.md) and exhaust the dimension. This proves equality, and it continues to complex $h$ locally by the same transport argument.

## Finite truncation of the formal comparison

We give the details because [Iritani, Remark 1.5](https://arxiv.org/pdf/2307.13555v3#page=2) explicitly warns about convergence. In (5.41)–(5.42) and Theorem 5.18 of that paper take zero bulk on $Y$, $Q_h$ on $X$ and $q=1$ in the exceptional direction. Use the first component $D(h,z)$ of the formal isomorphism, with target bulk $\tau(h)$. The substitution is coefficientwise. For fixed horizontal degree, fixed $z$ order and fixed matrix entry, homogeneity determines the power of $q$, and there are only finitely many effective base classes of given anticanonical degree. Thus $D$ is a matrix of formal series in $h,z$. In particular the two formal intertwining relations can be used to any **finite total order**.

At $(h,z)=(0,0)$ the map $D$ restricts to an isomorphism of the first Riesz space onto $H(X)$. Indeed at $z=0$ it intertwines Euler multiplication. Its target at $h=0$ has only zero eigenvalues and its constant map on pullbacks is triangular with identity diagonal by Theorem 5.18(4), using the grading. It therefore kills the $-1$ group and has full rank. Also
$$
 \tau(0)\in H^{\ge4}(X),\qquad
 \epsilon^{d_X-1}\tau(\epsilon u)=u\sigma\,1+O(\epsilon),
$$
where $\sigma$ is the coefficient of $h$ in the unit component of $\tau(h)$. The first assertion follows from (6) of that theorem and homogeneity. All estimates on formal series here refer to finite jets.

Write $C(h)$ and $M(h)$ for the target matrices for the inverse-$z$ and horizontal radial equations respectively, in the convention $-C+\mu_X/t$ and $-tM$. Thus
$$
 C=(c+(1-d_X)\tau)\star_{Q_h,\tau},\qquad
 M=(c+h\partial_h\tau)\star_{Q_h,\tau}.
$$
The grading or the dimension axiom gives
$$
 \epsilon^{-1}\epsilon^{\mu_X}(C,M)(\epsilon u)\epsilon^{-\mu_X}
   = (U_X(u)+u\sigma I,\ U_X(u)+u\sigma I)+O(\epsilon),                 \tag{1}
$$
where $U_X(u)=c\star_{Q_u}$ on the base. In fact scaling replaces the bulk by $\epsilon^{d_X-1}\tau(\epsilon u)$ and the weights by $Q_u$. A unit shift leaves the product unchanged. Every other bulk component costs at least one power of $\epsilon$. At any fixed order the dimension axiom bounds the base degree after the number and degrees of bulk insertions are bounded. Equivalently in each matrix entry the scaling shifts the $h$ order by at most $\dim X+1$. This proves (1) for any sufficiently long Taylor polynomials, locally uniformly in $u$. The same argument gives a well-defined formal product before scaling since $\tau(0)$ starts in codimension two.

Fix $N>2\dim X+4$. Use the total degree $\le N$ polynomial $D_N$ in $h,z$ and order $\le N$ polynomials $C_N,M_N$ in $h$. The residuals
$$
 \begin{split}
 &\partial_t D_N-D_N A + C_N D_N
                       +z(D_N\mu_Y-\mu_X D_N),\\
 &z h\partial_h D_N-D_N B+M_N D_N
 \end{split}
$$
are $O((|h|+|z|)^{N+1})$ as ordinary polynomials, where $\partial_t=-z^2\partial_z$. This follows by the formal identities and does not require estimates on any higher coefficient.

### Spectrum

At $z=0$, $h=\epsilon$, restrict $D_N$ to the first Riesz space of $A(\epsilon)$. Its inverse is bounded there for small $\epsilon$ by the isomorphism at zero. After applying $\epsilon^{\mu_X}D_N$ and dividing the Euler operator by $\epsilon$, the error is $O(\epsilon^{N-\dim X})$. Thus by (1) the matrix on this group is similar after scaling to
$$
                          U_X+\sigma I+O(\epsilon).                   \tag{2}
$$
The other group remains near $-1$ before scaling. All strict base cuts persist and a simple leading eigenvalue remains simple. This step allows a nonsemisimple complement.

### Uniform comparison on the tail

For $|u|\le2$, $x\ge x_0>0$, take $h=\epsilon u$, $z=\epsilon/x$. The restriction $D_N:W(h,t)\to H(X)$ has uniformly bounded inverse for small $\epsilon$ by the graph estimate. Put
$$
                       T=\epsilon^{\mu_X}D_N(h,z).
$$
For $y$ in the first group its transform $g=Ty$ satisfies on the ray at $u=1$
$$
   \partial_x g=(-U_X-\sigma I+\mu_X/x+R_\epsilon(x))g,
   \qquad \sup_{x\ge x_0}\|R_\epsilon(x)\|=O(\epsilon).                \tag{3}
$$
Indeed $\partial_t=\epsilon\partial_x$ at fixed $h$, so the first residual is divided by $\epsilon$. The factor from $T$ and its restricted inverse costs at most $O(\epsilon^{-\dim X})$. The same bound applies to the second residual after division by $z$ at each **fixed** $x>0$. This yields the radial equation with left coefficient
$$
     K_\epsilon(u,x)=-x\big(U_X(u)+u\sigma I\big)+O_x(\epsilon).       \tag{4}
$$
Here the error is holomorphic and uniform for $|u|\le2$, since the restricted inverse on $W$ is holomorphic there. The two different uniformities in (3) and (4) will suffice.

## Recovering the marked columns

At fixed $x>0$ write $F_\epsilon(u)$ for the matrix of $Y$ columns with $v=p^*w$, multiplied on the right by $u^{c\cup}$ on the index $w$. It is holomorphic at zero, takes values in $W$, and satisfies
$$
 u\partial_u F_\epsilon=-tB F_\epsilon + F_\epsilon(c\cup).
$$
Put $G_\epsilon=TF_\epsilon$. The corresponding left coefficient for $G_\epsilon$ is (4). At zero we have
$$
 F_\epsilon(0)w=(2\pi)^{-\dim X/2} t^{\mu_Y}
 \left(V(t)\,p^*(e^{-L-c\log x}\widehat\Gamma_X w)\right),
$$
since $\log t+\log\epsilon=\log x$, the vertical calibration commutes with pullback multipliers and the relative class is the [vertical factor](vertical.md) $V(t)=1+O(1/t)$. At $h=0$,
$$
            \epsilon^{\mu_X}D_N(0,\epsilon/x)\epsilon^{-\mu_Y}
                        = p_*+O_x(\epsilon).
$$
Indeed a $z^j q^\ell$ entry at horizontal degree zero from codimension $i$ to $k$ has $k+j-i=-\ell$. By Theorem 5.18(4), only the identity on pullbacks has $\ell=0$ and all remaining terms have $\ell\le-1$. Consequently
$$
 G_\epsilon(0)w\ \longrightarrow\
    (2\pi)^{-\dim X/2}x^{\mu_X} e^{-L-c\log x}\widehat\Gamma_X w.
$$

This convergence persists at $u=1$ for the radial equation. In detail, put $\mathcal K_\epsilon(u)G=K_\epsilon(u,x)G+G(c\cup)$. Its constant coefficient tends to the nilpotent $G\mapsto -x(c\cup)G+G(c\cup)$. At positive Taylor order $j$ the inverses of $jI-\mathcal K_\epsilon(0)$ exist with norm $\le C_x/j$ uniformly for small $\epsilon$. Thus the regular Taylor recursions converge coefficientwise. The bounds on $|u|\le2$ give a common convergent majorant by comparison to the scalar recursion with nonnegative coefficients $C_x\sum_{r\ge1} M_x 2^{-r} a_{j-r}/j$, taking $a_i=0$ for $i<0$. The limiting radial equation has the base calibration with an extra scalar $e^{-xu\sigma}$. At $u=1$ this proves
$$
             G_\epsilon(1)w\ \longrightarrow\
               e^{-x\sigma}s^X_w(L,1/x),                              \tag{5}
$$
with $s^X_w$ the base column in the Gamma framing. The proof uses only convergence at each fixed $x$.

## Passing the cut

Let $b$ separate real parts of eigenvalues of $U_X$. The desired group on $Y$ has real parts above $\epsilon(b+\Re\sigma)$ by (2). Its index space is constant along the small positive interval by the transport estimate and lies in $p^*H(X)$. Take a fixed index $p^*w$ in it. For fixed $\epsilon$, $T$ is bounded on the tail, so $e^{x(b+\Re\sigma)}G_\epsilon(1)w$ is bounded there. Its differential equation by (3) has constant part $(b+\Re\sigma)I-U_X-\sigma I$ and perturbation $\mu_X/x+O(\epsilon)$. The stable and unstable spaces of this **fixed** constant matrix are separated from the imaginary axis.

Use the two-kernel equation again, this time with those fixed spaces, on $x\ge x_0$ for $x_0$ large and $\epsilon$ sufficiently small. The integral operator has norm $<1/2$ on bounded functions. Hence the supremum on that tail is at most a fixed multiple of the norm at $x_0$. By (5) the latter is uniformly bounded. Passing pointwise to the limit gives $s^X_w(L,1/x)=O(e^{-bx})$. Thus every index descends to the required base group. The dimensions agree by (2), which proves equality. For a simple strictly rightmost eigenvalue, a cut immediately below it gives the principal line, as in [Proposition/Definition 6.8 of the question paper](https://arxiv.org/pdf/2405.16979v4#page=29).
