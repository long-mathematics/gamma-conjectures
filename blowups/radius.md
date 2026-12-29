# Keeping the Gamma marking through a non-Fano intermediate space

Here is a version of the [blowup](germs.md) and [projective bundle](../flag-bundles/projective.md) arguments for chains of operations. It is a proposed result for review. We need the analytic framing as well as semisimplicity. A Fano variety obtained at the end of a chain can have intermediate bases with negative anticanonical degrees.

## The input at large radius

For a smooth complex projective variety $X$, use the following three conditions.

1. The big product has [large-radius convergence](../flag-bundles/convergence.md) and is generically semisimple there.
2. $D^b(X)$ admits a full exceptional collection.
3. In the convergent germ, at a tame point and an admissible phase on the logarithmic cover, a full exceptional collection gives the ordered asymptotic indices in the Gamma framing.

A point satisfies all three. The second condition implies even cohomology with diagonal Hodge types. In the third use precisely the flat columns of [GGI, §2.3 and §4.6](https://arxiv.org/pdf/1404.6407v4), or equivalently the large-radius convention of [Iritani, §2.4 and §6.2](https://arxiv.org/pdf/1906.00801v2) on smooth toric spaces. In inverse time $t=1/z$ the constant-map calibration at divisor logarithm $\ell$ and zero higher bulk sends $b$ to
$$
       (2\pi)^{-\dim X/2} t^{\mu_X}
          e^{-\ell-c_1(X)\log t}\widehat\Gamma_X b,\qquad
                        b=\mathrm{Ch}(V).
$$
Exponentials of cohomology classes in this note use cup product. Include all positive-degree corrections by the large-radius fundamental solution. We record why this convention works on the required domains.

* Along an ample radial parameter $h$ of weight $h^{H\cdot\beta}$, remove the right factor $h^{-H\cup}$. The radial equation at zero bulk then has the constant cup residue on both sides, with the grading on the output. After conjugating by $t^{-\mu_X}$ the constant recursion operator is the commutator with a nilpotent. At positive order $j$ its shifted inverse has norm $O(1/j)$, uniformly on compact subsets of the logarithmic $t$-plane. This constructs a convergent calibration with the given constant term. The divisor equation identifies it with the formal fundamental solution by uniqueness. Flat transport gives convergence in the bulk, and the time equation continues it to every finite nonzero $t$ on the cover. This works with arbitrary bounded divisor shifts. The same argument with independent weights follows by grouping the estimates by ample degree.
* The half-turn pairing is constant by flatness. Its constant term is the Euler form by Gamma reflection and Hirzebruch–Riemann–Roch, as in [GGI, Lemma 3.4.6](https://arxiv.org/pdf/1404.6407v4). Locally on the tame locus exponential solutions give the same upper triangularity and mutations as in GGI. These steps use a flat Frobenius connection, the pairing and the analytic calibration. They require no inequality on anticanonical degrees. In particular one can transport condition 3 along paths in the tame complement, varying phases by mutations and taking shifts for signs as in GGI Remark 4.6.3. Changing a divisor lift by an integral multiple of $2\pi i$ is accounted for by a line bundle twist.
* For Fano $X$ this implies Gamma II in the usual sense. The Fano dimension bound continues the convergent germ along arbitrary finite small-parameter logarithms with sufficiently small higher bulk locally, by [the Laurent polynomial estimate](analytic.md#1-the-target-products). The third condition only needs one such realization.

## The transfer

**Claim.** The three conditions pass to an arbitrary projective bundle of lines, and to a blowup with smooth connected center of codimension at least two if both ambient and center satisfy them. All spaces here are smooth projective. The terms “base” and “source” refer to $X$ and the new total space $Y$, respectively.

Convergence and generic semisimplicity follow from [the two-way comparison](../flag-bundles/convergence.md), and Orlov supplies the collections. In the comparison replace the horizontal class used to choose the weights by any integral ample $H$ on $X$. The new locus has logarithm $p^*(H\log h)$ and bulk $h v$. The fiber line has weight one. We give the domain and normalization details for the third condition.

### Connecting the domains

The same argument will be useful for a flip. Let $H_0$ be the pullback of an ample divisor under the contraction, and let $D$ have degree one on the contracted line so $H_0+\epsilon D$ is ample for small positive rational $\epsilon$. Use $l=H_0\cdot\beta$, $k=D\cdot\beta$. Suppose
$$
               c_1(Y)=aD+R,\qquad |R\cdot\beta|\le C l,
$$
where $a$ is a nonzero integer. For the two operations here take $H_0=p^*H$ and $D$ the relative hyperplane or minus the exceptional divisor. Then $a=\operatorname{rank}V$ for lines and $a=\operatorname{codim}Z-1$ for blowups. The bound holds for pullbacks of all base divisors.

For a product coefficient with $j$ higher insertions the dimension identity gives
$$
            j-\dim Y \ \le\ c_1(Y)\cdot\beta\
               \le 2\dim Y+(\dim Y-1)j .
$$
Hence $|k|\le C'(1+l+j)$, while $k\ge -C''l$ by ampleness. Large-radius convergence bounds coefficients geometrically in $1+l+j$, also after summing the free lattice classes at fixed $l,j$. Thus weights $h^l q^k$ converge normally near $q=1$ for small $h$ and higher bulk. To enter this domain from the ample region take $0<h\ll1$ and $h^\epsilon\le |q|\le1$. Any loss from negative powers is at most $h^{-C''\epsilon l}$. Choose $C''\epsilon<1$. This supplies overlapping domains all the way to the ample ray. Unit and divisor displacements are handled by the unit and divisor equations.

For later use if $a<0$, the two inequalities $k\ge -C''l$ and $j-\dim Y\le ak+Cl$ imply $j\le C'''(1+l)$. Then **any bounded** higher bulk works after decreasing $h$. The same bounded-bulk conclusion holds for an ample horizontal divisor with no exceptional direction, by domination of $c_1$ by that divisor.

The calibration along the overlap has the expected log-free value at $h=0$. At fixed finite $t$ first work with small fixed $q\ne0$, where ample-degree convergence permits grouping by $l$ at zero bulk. For $l=0$ one gets exactly the vertical calibration. Indeed the only nonconstant curves are contracted and insertion of $H_0$ vanishes by the divisor equation. Thus the radial residue is cup multiplication by $H_0$, and the vertical calibration commutes with it after removal of the grading. The regular recursion above starting there gives the log-free extension. Transport the initial value and the solution together in $q$ to one by flatness, and then in bulk. All coefficient matrices of the transport are analytic down to $h=0$. The chosen branch is the one along positive $q$. The identity along more general lifts follows by divisor shifts. To justify the initial grouping directly, majorize the large-radius series with the ample degree proportional to $H_0+\epsilon D$ at a smaller fixed $|q|$, taking $|h|$ sufficiently small and using $k\ge-C''l$ for the terms with $k<0$.

Consequently we can use the markings on these overlapping domains. Their tame loci are path connected after restriction to a connected open tube and deletion of the analytic discriminant. At $h=b=0$ the Euler discriminant is a nonzero germ, so the straight arcs with generic $v$ used in [the comparison](germs.md#1-the-arc-and-its-markings) exist here too.

### Two different divisor classes

Only the **horizontal logarithm** changes in the proof. Wherever the exponent has a term in $\log h$ use $H$, or its restriction to the center, with the pullback on the total space. Retain the original first Chern class in every $\log t$ term and in the Euler vector field. In particular the two center factors before and after the power of $w$ in [(36)](germs.md#3-the-comparison-at-a-slowly-growing-time) are
$$
 e^{-i^*H\log h-i^*c_1(X)\log t}\,w^\rho
       =e^{-i^*H\log h-i\theta_k\rho-c_1(Z)\log t},
 \qquad w=e^{-i\theta_k}t,\quad \rho=c_1(N_{Z/X}).
$$
For the projective case replace the left second term by $-(c_1(X)+\rho)\log t$ with $\rho=c_1(V)$, and the right one by $-c_1(X)\log t$ after removing the same phase. These identities use adjunction or the relative Euler sequence. The target constant higher bulks are allowed by the bounded-bulk observation. The initial and inverse classical matrices still cost only powers of $1+|\log h|+|\log t|$.

The proof of (34)–(37) in [the germ argument](germs.md) now applies. The radial multiplication is by the horizontal pullback plus the radial derivative of the bulk. Its cup residue, the projected gaps, the holomorphic coefficient estimates, and the dual flat connection in [the polynomial bound](../stokes/arcs.md) have exactly the required hypotheses. The vertical calculations [for the middle group](integral.md), [for the center](satellite.md) and [for projectivizations](../flag-bundles/projective.md#the-marked-vertical-solutions) are unchanged after the separated exponents above. Finally the two orders of mutations give condition 3. This proves the claim.
