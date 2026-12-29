# Principal Gamma classes for associated flag bundles

29 December 2026. Proposed theorem, developed with AI assistance. Independent review is outstanding.

Let $Y$ be a smooth complex Fano variety and $p:X=E\times_G F\to Y$ a Fano bundle associated to a principal algebraic bundle under a connected adjoint semisimple group $G$, with fiber any flag variety $F=G/P$. Products are allowed. No lift of the torsor to a simply connected group, convexity of $Y$, or semisimplicity of either quantum ring is required. The existing [flag draft](../flag-fibrations/main.tex) treats this line comparison for Grassmannian and quadric constructions at vertical parameter one and a projection between homogeneous spaces.

Use small divisor logarithms. Every real fiber logarithm $v\in H^2(F,\mathbb R)$ has its canonical rational-linear lift to $X$ via $H_G^2(F)$, denoted by the same letter. For example on the bundle of one-dimensional quotients of a rank-$r$ vector bundle it is the hyperplane class **minus** $1/r$ times the determinant class, for a unit fiber logarithm. Let $L\in H^2(Y,\mathbb C)$ be fixed. Put
$$
     \tau_\varepsilon=v+p^*(L+c_1(Y)\log\varepsilon),\qquad
     0<\varepsilon\ll1 .
$$
Use a consistent logarithmic lift. SR means a simple strictly rightmost Euler eigenvalue.

The [ordinary Grassmann and partial flag comparison](grassmann.md) treats all columns and gives an exceptional collection if the base has Gamma II. The [two-way convergence proof](convergence.md) allows non-Fano intermediate full flag spaces.

For [Gamma II for projective bundles](projective.md), assuming the base has Gamma II, a separate argument recovers all the ordered columns including the determinant lifts.

## Statement

If the base at $L$ has SR with value $u$, then $X$ at $\tau_\varepsilon$ has SR, with value
$$
                 T_F(v)+\varepsilon u+O(\varepsilon^2).
$$
Here $T_F(v)$ is the fiber Perron root. The principal asymptotic lines satisfy
$$
 \boxed{\quad
 [A_X(\tau_\varepsilon)]=
 [\,\widehat\Gamma(T_{X/Y})\,p^*A_Y(L)\,].
 \quad}                                                            \tag{8}
$$
In particular the principal line is the Gamma line on $X$ if and only if it is the Gamma line on $Y$ at these parameters. The result holds on the even connection, and also on full cohomology with the corresponding spectral hypothesis. The zero-dimensional base case is just the fiber statement.

More generally, in Gamma-framed indices the leading group at every sufficiently small inverse angle is $p^*H(Y)$, and each of its prefixes determined by a gap between projected **base** values is exactly the pullback of the corresponding base prefix. The group is the cluster tending to $T_F(v)$. The comparison uses all multiplicities on either side of a cut.

* [Comparison through homogeneous frames](frames.md) proves the virtual pushforward and computes the section operator on the positive fiber line. This is the step allowing arbitrary principal bundles.
* [The equivariant vertical integral](vertical.md) identifies the vector at the boundary, including all characteristic classes. The positive minimum has trivial weight by Weyl symmetry.
* [The scaled equation and the filtration](limits.md) prove the first-order formula and the equalities of cuts. Inserting the structure-sheaf factor in the Gamma framing and using multiplicativity gives (8).

### Applications

For [GHIKLS, Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30), existence of a real (respectively complex) logarithm with SR and principal Gamma ascends any finite tower of such Fano bundles. The region includes the indicated small-scale points for every real $v$ and extends along their SR components on the cover, by flatness of the leading cut or [Hu–Ke–Li–Su, Theorem 3.7](https://arxiv.org/pdf/2606.07418v1#page=14). For example start with a flag, or with a smooth Fano complete intersection satisfying the [flag section hypotheses](../sections/perron.md), subject to that proof. This includes bases with primitive cohomology.

For [Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30), existence of a topological $K$-class representing the line, also with the optional requirement of Euler square one, is equivalent on the two sides in this regime. Indeed in modified Chern coordinates the slope in (8) is precisely pullback. On topological $K$ modulo torsion the complex-oriented pushforward splits pullback since $Rp_*\mathcal O_X=\mathcal O_Y$. Ordinary Riemann–Roch gives the same splitting after complexification. Thus an integral class in the image over $\mathbb C$ is the pullback of its integral pushforward, with Euler form preserved by the projection formula. An exceptional representative downstairs pulls back to an exceptional one. The converse for **objects** needs more than the numerical statement, as in [the categorical descent discussion](../flag-fibrations/main.tex).

There is a further necessary condition for [Iritani's integral Stokes splitting](../stokes/lattice.md). Suppose the chosen base point and arbitrarily small scaled points are of exponential type on even cohomology. If the latter have the integral splitting, then the base has it. Choose a small generic inverse angle $\theta$ separating distinct base values and admissible at a sequence of the scaled points (avoid countably many angles). Use phase $-\pi/2-\theta$. Group nearby leading exponents according to the limiting base values after centering and scaling. Each prefix is the exponential cut just proved, by the sectorial splitting along that ray. The grouped summand is the subspace in its prefix Euler-left-orthogonal to the preceding prefix, meaning $\chi(w,\mathrm{previous})=0$. This follows from semiorthogonality and nondegeneracy on the blocks. Hence it is exactly the pullback of the corresponding base summand. Apply the integral projectors of this grouped splitting to pullbacks of base lattice vectors, and push down. This gives integral projectors downstairs. Phase independence follows by integral block mutations. At a tame base, normalized integral columns on the scaled spaces likewise descend, since the leading groups there are then individual lines and Euler squares are preserved.

These conclusions are local in the scale. They give no assertion of maximal modulus, or that a path to all Novikov variables one retains SR. The [split examples](../moduli/) illustrate that distinction.

## Independent algebraic test of the first-order formula

Run `python check.py` here with python-flint and assertions enabled. The [transcript](check.log) covers 58 projections from a two-node flag to a maximal quotient, including the Lagrangian fiber over $F_4/P_1$ and the Freudenthal fiber over $E_8/P_8$. It checks 4,053 nonzero first-order blocks and the vanishing pattern of all others. The largest total space has cohomology dimension $240\cdot56=13{,}440$.

The script uses the parabolic quantum Chevalley formula directly on the total flag. Write $R$ for the base index and $(r,s)$ for the total anticanonical coefficients in horizontal and added-node coordinates. In particular $s$ is the fiber index. For vertical coordinate $t^s$ the correctly lifted horizontal coordinate is $Q\varepsilon^R t^{r-R}$. Index Schubert classes by a minimal base representative times a minimal fiber representative. This is the associated graded tensor labeling by the usual parabolic Bruhat decomposition. Equivalently filter by inverse images of base Schubert cells, over each of which the Schubert decomposition is the fiber cell decomposition translated by the base representative. Any lift change inducing identity on this graded space contributes only a commutator with $1\otimes C$ at first order, zero on compression.

A Chevalley term of horizontal degree $d$ changes base degree by $\Delta$, so has exponent $D=Rd+\Delta$. The code checks $D\ge0$ and that after extra conjugation by $t$ to the fiber degree, the $t$ power is exactly $1-D$. For $D=0$ it obtains copies of $tC$ with $C$ the fiber matrix at one. For $D=1$ the horizontal degree is determined by the two base indices, so one may drop $Q^d$ on both sides. For each first-order block $B$ and corresponding base entry $k$ we test
$$
       \operatorname{tr}\big(\operatorname{adj}(z-C)(B-kI)\big)=0
       \qquad\text{at the Perron root of } C .
$$
Indeed division by the characteristic derivative gives the compression at a simple root. Take the polynomial gcd of all tests and the characteristic polynomial, then exclude any Perron root of the complementary factor by an exact Collatz lower bound and positive translated coefficients. This tests (7) for arbitrary positive vertical parameter in these examples. It does not certify the virtual comparison or the analytic calibration.
