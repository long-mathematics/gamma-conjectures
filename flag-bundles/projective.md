# Gamma II for projective bundles

Working proof for independent review. Let $Y=\mathbb P_B(V)$ parametrize **lines** of a rank $r\ge2$ algebraic vector bundle, with projection $\pi$, $p=c_1(\mathcal O_Y(1))$, $\rho=c_1(V)$, $c=c_1(B)$ and $d=r-1$. Assume $B,Y$ are smooth complex projective Fano. The bundle need not split.

**Proposed theorem.** If $B$ has Gamma II on a convergent generically semisimple quantum germ containing small parameters then $Y$ also has Gamma II. A realizing collection comes from the projective bundle formula by mutations. One may iterate this along any Fano tower. Small semisimplicity on $B$ is unnecessary.

This is an existence result. For explicit unit-parameter matrices in the quadric fourfold bundle case see [Xiaobin Li, Theorem 1.1](https://arxiv.org/pdf/2610.13331v1#page=2). Our formal input is [Iritani and Koto, Theorem 5.1, §§5.7–5.8](https://arxiv.org/pdf/2307.03696v4#page=27). We give the coefficientwise analytic step and the identification of the marked solutions.

## Convergence and the comparison arc

Tensor $V$ by a sufficiently negative line bundle at the outset so $V^\vee$ is generated, as in Iritani–Koto Remark 1.2. This changes the hyperplane lift by a base line and the determinant by its compensating multiple, leaving the variety unchanged. Use the resulting $p,\rho$. The identity $c_1(Y)=r p+\pi^*(c+\rho)$ fixes the convention.

Set the vertical weight to one and $Q^\beta=h^{c\cdot\beta}\exp(L\cdot\beta)$ for a fixed logarithm $L$ on $B$. At this weight (5.2) uses exactly $Q^\beta$ on each target. The graded completion in Remark 5.3 allows this substitution at each fixed coefficient of $h$, bulk and $z$, since the vertical power is prescribed by the degree. Use the decomposition $\Phi$ and target coordinates $\varsigma_j$ of Theorem 5.1. At zero horizontal and bulk parameters, the coordinate Jacobian and the constant gauge coefficient have invertible leading Fourier matrices with triangular higher-degree corrections by parts (5) and (6).

The [convergence proof for the blowup factorization](../blowups/analytic.md) applies in full with these substitutions. Here are the precise inputs to the proof.

1. There are $r$ targets $B$. Use independent variables $s_j=\varsigma_j-\varsigma_j^\circ$ as in (5.13). Their products are analytic near the possibly nonzero constants by the dimension and ampleness estimate of §1 there. At $h=0$ their products are classical, so the nonscalar parts of Euler multiplication strictly raise degree.
2. Put $P=\Phi|_{Q=\mathrm{bulk}=0}$ at vertical weight one. The $z\partial_z$ equations are exactly of the form used in §2 there. After the finite source gauge and codimension shear they have a common scalar-by-block polar term. Thus $P,P^{-1}$ have the bounds (29).
3. Use $M$ following (5.13) of Iritani–Koto. Its horizontal residue is the direct sum of cup multiplication by $c$. Equations in $h\partial_h,s_j$ give the arbitrarily small negative type (30) by the same nilpotent recurrence. The initial $P$ intertwines the residues. The factorization at the end of §5.8 is precisely (31), so the contraction (32) gives an analytic gauge coefficient at every $z$ order, with uniform factorial bounds.
4. Applying the constant gauge conjugation to the unit recovers the derivatives in $s_j$ and the radial derivative plus $\pi^*c$ of the inverse parameter map. Thus §5 there proves analytic convergence of the parameters and of the big product on $Y$. By the differential isomorphism in §5.7 of Iritani–Koto, generic semisimplicity ascends, as in [the blowup argument](../blowups/analytic.md#consequence-for-semisimplicity).

It follows that some arc $\pi^*(L+c\log h)+h v$ is tame for all small nonzero $h$, by choosing $v$ off the first nonvanishing homogeneous term of the Euler discriminant. Each target is then tame and gives exactly one group of eigenvalues. Use the notation
$$
   \theta_k=2\pi k/r,\quad \eta_k=e^{-i\theta_k},\quad
   j\equiv-k\bmod r,\quad 0\le j<r,\quad
   \alpha_k=r\eta_k,\quad L_k=L+i\theta_k\rho .
$$
By Theorem 5.1(4) the constant scalar and divisor components on target $j$ are $\alpha_k$ and $-2\pi i j\rho/r$. We add $2\pi i(k+j)\rho/r$ to the divisor lift in its calibration to obtain $L_k$.

Choose a small generic $\theta$ avoiding the projected ties of all leading Puiseux differences of the total spectrum. Use GGI phase $\phi=-\pi/2-\theta$ and take
$$
 J=\{k:|\theta_k-\theta|<\pi/2\},\qquad
 K=\{k:|\theta_k-\theta-\pi|<\pi/2\}.
$$
Their union comprises $r$ consecutive integers with all of $J$ first. No endpoint is allowed. We use the time ray with angle $\theta$ for $J$, and $\theta+\pi$ for $K$.

## The marked vertical solutions

We prove the boundary formula needed to fix all the indices. For comparison see [the vertical estimate in the rank-six draft](../rank-six/main.tex). Use roots $u_i$ of $V$, write $w=\eta_k t$ with $\log w=\log t-i\theta_k$, and work on $|\arg t-\theta_k|<\pi/2$. For column index $\mathcal O_Y(k)\otimes\pi^*b'$ in the modified Chern character convention, the initial fiber factor is
$$
        w^{-rp}\prod_i\Gamma(1+p+u_i)
       =t^{-rp}e^{2\pi i k p}\widehat\Gamma(T_{Y/B}).
$$
In cohomology over the base take the solution $P(w)=\sum_{a=0}^d P_a(w)p^a$ with this logarithmic initial term and equation
$$
       \mathcal D P=p\star_{w^r}P,\qquad
       \mathcal D=-(w/r)\partial_w,\qquad
                       \prod_i(p+u_i)=w^r .
$$
Indeed vertical maps lie in fibers and give the equivariant projective product specialized to $V$. The hyperplane powers through $d$ are classical for this multiplication by the fiber degree bound. One may also use the small vertical presentation on [p. 1 of Iritani–Koto](https://arxiv.org/pdf/2307.03696v4#page=1). The divisor equation with the grading gives this rescaled equation. In detail, the vertical calibration at $z=1/t$ conjugated by $t^{-\mu_Y}$ moves the fiber weight to $t^r$ at $z=1$. Removing $t^{-rp}$ on the initial class supplies the divisor exponential. The other logarithmic multiplier is pulled back from the base and commutes with the vertical product.

The last coefficient is
$$
           P_d(w)=\frac1{2\pi i}\int_{\Re s=1/2}
                         w^{-rs}\prod_i\Gamma(s+u_i)\,ds.           \tag{38}
$$
Check first with distinct small roots. Shifting right by one in the equation for the integral gives $\prod_i(\mathcal D+u_i)P_d=w^rP_d$. The residues at $s=-u_i$ give the leading coefficient of the interpolant of the displayed logarithmic initial class at $p=-u_i$, since the Lagrange denominators cancel the linear Gamma factors. Higher poles occur at integer translates to the left. The solution with this initial term is unique by Frobenius recursion. The other coefficients are given by
$$
             P_a=\sum_{b=0}^{d-a} c_b(V)\mathcal D^{d-a-b}P_d .
$$
These identities follow by successively equating coefficients in the projective equation, starting at $p^d$. Analyticity in the small roots on a common contour allows specialization to cohomology.

For positive $w$, Mellin convolution gives
$$
 P_d(w)=w^\rho\int_{\mathbb R^d}
            \exp\left(\sum_i u_i x_i-w\sum_i e^{x_i}\right)\,
                               dx_1\cdots dx_d,\qquad x_r=-\sum_{i\le d}x_i .
$$
It continues to $\Re w>0$ by the exponential growth of the phase in the logarithmic coordinates. The minimum at zero is $r$, with Hessian $I+\mathbf1\mathbf1^\mathsf T$ of determinant $r$. On closed subsectors the Gaussian expansion therefore gives
$$
        P_a(w)=\frac{(2\pi)^{d/2}}{\sqrt r}
                e^{-r w} w^{\rho+d/2-a}(1+O(1/|w|)).
$$
For the error one can localize on a fixed neighborhood of zero, use a real analytic Morse change of variables, and integrate the constant and linear terms of the amplitude against the complex Gaussian. The linear term vanishes and the quadratic remainder costs $O(1/|w|)$ relative to the Gaussian scale. Applying $\mathcal D$ a fixed number of times inserts the leading powers of $w$ since the phase at zero is $r$. The error after removing $w^\rho$ is uniform for small complex roots, hence holds in cohomology by Cauchy estimates.

At fixed $t$ the horizontal logarithm is removed on the right by $u^{c\cup}$ while varying $h'=h u$. At $u=0$ the resulting column is
$$
 Y_k b'=(2\pi)^{-\dim Y/2}t^{\mu_Y}
             P(w)\,\pi^*\!\left[
            e^{-L-c\log h-(c+\rho)\log t}\widehat\Gamma_B b'\right].
$$
Here and below the exponents in cohomology use cup products. This formula follows from the chosen initial class and $c_1(Y)=rp+\pi^*(c+\rho)$. In particular $w^\rho$ leaves the base multiplier $e^{-L_k-c\log h-c\log t}$. The sign in $L_k$ is fixed by this identity.

Use $D_N$ for the $j$th row of $\Phi$ through $z$ order $N$. With the branch $\log\lambda_j=2\pi i j/r$ at weight one, homogeneity and Theorem 5.1(6) give
$$
 t^{-\mu_B}D_N(0,1/t)(p^a\pi^*)t^{\mu_B}
             =r^{-1/2}\lambda_j^{a-d/2}I+O_N(1/|t|).
$$
Indeed every term after the first raises output codimension plus $z$ order by at least one relative to input base codimension. Also $t^{\mu_Y}p^a\pi^*=t^{a-d/2}p^a\pi^*t^{\mu_B}$. Thus the scalar after summing the $r$ terms is
$$
          \kappa_k=\frac1r\sum_{a=0}^d
                  e^{2\pi i (k+j)(a-d/2)/r}
                     =(-1)^{d(k+j)/r}.
$$
A different square-root convention can change a row sign. At $|t|=h^{-1/q}$ for any fixed positive $q$, we obtain
$$
       e^{\alpha_k t}t^{-\mu_B}D_N(0,1/t)Y_k
       =\kappa_k(2\pi)^{-\dim B/2}
                e^{-L_k-c\log h-c\log t}\widehat\Gamma_B\cup
          +O_N(|t|^{-1}(1+\log |t|)^C).                            \tag{39}
$$

## From the leading group to the ordered collection

On direction $\theta_k$ group $k$ is strictly first with fixed gap. The boundary solutions just computed give the entire leading cut, by dimension and the exponential estimate. The log-free extraction and translated-ray argument of [the blowup proof, §2](../blowups/germs.md#2-restriction-to-a-group) identify that group at nonzero $h$ with the constant indices $e^{2\pi i k p}\pi^*H(B)$ and a graph over its Riesz space on the assigned ray. The restriction of $D_N$ has uniformly bounded inverse before grading. There is no middle quotient in this application.

Specifically all hypotheses of [(34)–(37)](../blowups/germs.md#3-the-comparison-at-a-slowly-growing-time) now hold.

* The two parameter matrices on the target are Euler multiplication and multiplication by $c+h\partial_h\varsigma_j$. On the source the horizontal class is $\pi^*c+h v$. The corresponding radial residues at zero are cup multiplications. The $z$ gauge gives the time and radial errors $O_N(|t|^{-N-1})$ and $O_N(|t|^{-N})$ by Theorem 5.1(1).
* Choose $q>2(\dim H(B)+\dim Y+2)$ in (39). That equation supplies the second input to (36), and classical multiplication on the target supplies the first. The regular radial recursion gives (35) on this arc. For the target asymptotic solution use [the polynomial bound](../stokes/arcs.md) and $|t|\,|u_i-\alpha_k|\to0$ at that starting time to obtain (37).
* With bound exponent $c'$ in (33) and projected gap exponent $g$, choose $(N+1)/q>2c'+g+1$. The graph norm on the tail for each internal prefix after normalization is $O_N(h^{(N+1)/q-2c'-g})$. The fixed index subspace must thus equal the target prefix in the limit. The opposite ray gives the corresponding suffixes for $K$.

Use [Orlov's projective bundle formula in the indexing of Shen–Shoemaker, Theorem 1.1 with $s=0$](https://arxiv.org/pdf/2502.08762v2#page=3). Begin with the $r$ blocks $\mathcal O(k)\otimes\pi^*(-)$ in increasing integer order. In each block take an input realization at the corresponding target marking, allowed by [GGI, Remark 4.6.3](https://arxiv.org/pdf/1404.6407v4#page=36). The $J$ blocks form the first segment. Apply [prefix sorting](../blowups/collection.md#sorting-actual-objects) there by right mutations of passed entries, then suffix sorting on the $K$ blocks by left mutations of passed entries. The raw prefixes and suffixes give the corresponding Stokes flags by the preceding argument. Upper triangularity and the unit diagonal recover each vector from its flag up to sign. This proves the proposed theorem.

For example one obtains the existence assertion for every $\mathbb P_{Q^n}(\mathcal O\oplus\mathcal O(a))$, $n\ge2$ and $0\le a<n$, by [Hu and Ke, Theorem 6.1](https://arxiv.org/pdf/2103.15143v1). In the lines convention twist to $\mathcal O(-a)\oplus\mathcal O$, so $c_1(Y)=2p+(n-a)H$ is ample by the relative embedding and global generation of the dual. Non-split examples include $\mathbb P_{\mathbb P^n}(T\mathbb P^n)$ for $n\ge2$ via the incidence flag of lines and two-planes. The statement also applies over [even intersections of two quadrics](../gamma-ii-quadrics/) subject to the proof and inputs there.

## Independent spectral test

Take $B=\mathbb P^{m-1}$ and $V=\bigoplus_{i=1}^r\mathcal O(-a_i)$ with $0=a_1\le\cdots\le a_r$ and $A=\sum a_i<m$. These give Fano bundles by the same embedding argument. At $L=0$, $h>0$, vertical weight one, write $h s$ for the base variable and $y$ for the hyperplane. The [toric mirror presentation](../toric-list/README.md) gives
$$
       s^m=\prod_i(y-a_i h s)^{a_i},\qquad
       \prod_i(y-a_i h s)=1,\qquad
       \lambda=(m-A)h s+r y .
$$
The branch labelled by $k$ and $l\in\{0,\ldots,m-1\}$ starts at
$$
       s=u+O(h),\quad u=\exp((2\pi i l-i\theta_k A)/m),
       \qquad y=\eta_k+(A/r)hu+O(h^2).
$$
The limiting equations are nonsingular, so the first separation after the fiber value is $m h u$. This agrees with the divisor phase $i\theta_k\rho$. The integer labels are fixed by these leading terms. The unordered set alone cannot distinguish shifts by a base line bundle.

[The checker](projective.py) takes $h=2^{-48}$ and $\theta=\pi/673$. For all $2\le m,r\le8$ it enumerates the indicated nondecreasing weights, and at the predicted centers uses interval inclusion for the fixed-inverse Newton map as in [the blowup test](../blowups/germs.md#a-check-with-unequal-horizontal-scales). The $m r$ projected values in each case are strictly separated in the predicted order, exhausting the cohomology rank. It also checks the row signs in (39). These tests cover 658 bundles and 23,940 values. They check the spectral conventions and leave the analytic Gamma identification for mathematical review.
