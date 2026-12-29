# Recovering the reference from Schubert sheaves

29 December 2026. Alternative construction and verification of the [reference basis](reference.md). The geometric input remains the exceptional collection of Samokhin and van der Kallen (SVK). The weight enumeration in the earlier calculation can be omitted altogether.

## The change of basis

Use a negative Borel $B^-$, a parabolic $P\supset B^-$ and the opposite Borel $B^+$. Work in ordinary $K_0$ over $\mathbb C$. For a minimal right representative $v\in W^P$ put
$$
 Y_v=\overline{B^+vP/P},\qquad
 D_v=[\mathcal O_{Y_v}]^\vee .
$$
Duality here is perfect-complex duality in the smooth ambient variety, including its signs. The codimension is $\ell(v)$. Fix a total order extending Bruhat order, from smaller to larger.

**Proposition.** Start with the columns $D_v$. Eliminate earlier columns from the second argument of the Euler pairing, requiring $\chi(D_u,X_v)=0$ for $u\prec v$ and $X_v-D_v$ in the span of the earlier columns. Then $X_v$ is the class of the SVK object of label $v$ in the convention of [the reference calculation](reference.md). In particular reversing the resulting list gives the reference in exceptional order.

**Proof.** On the full flag first use the notation $P_v$ of [SVK, §5.3 and Theorem 5.2](https://arxiv.org/pdf/2407.13653v5#page=26). In their Schubert expansion for $P_v$, a term of label $w$ can occur only if $v w_0\le w$. Its coefficient at $w=v w_0$ is a single character. Forgetting equivariance gives coefficient one there. Their base point $x^+$ of stabilizer $B^+$ is $w_0 B^-$, so the orbit closure labeled $w$ is our $Y_{w w_0}$ on the full flag. Right multiplication by $w_0$ reverses Bruhat order. Dualizing, the columns $T_v=[P_v]^\vee$ are $D_v$ plus combinations of strictly earlier $D_u$.

For a minimal right representative $v$, the inverse image of $Y_v$ under the flat projection $G/B^-\to G/P$ is the full flag orbit closure of the same codimension and label. Indeed the inverse image over the open orbit is a flag bundle with the displayed full flag cell dense, since this cell has the right dimension. The total inverse image is reduced and irreducible by smoothness and irreducible fibers. Thus $D_v$ pulls back to its full flag counterpart. The columns $T_v$ descend at the retained labels by the Levi invariance in [the reference argument](reference.md#the-projected-classes). Both full and partial lists of structure sheaves give bases by cellular filtration, as do their derived duals. Consequently all discarded coefficients vanish in the full flag expansion of a descended $T_v$, and the triangular relation holds on the quotient.

Now the projected classes $X_v$ in [SVK, §§10, 12 and 14](https://arxiv.org/pdf/2407.13653v5#page=47) are unitriangular in $T_v$ and semiorthonormal in reverse order, as detailed in the reference argument. Hence they have the required shape and vanishings. Uniqueness follows from nonsingularity of the earlier restricted form, which is unitriangular in the corresponding projected classes. This proves the proposition.

In particular this statement concerns their classes in ordinary $K_0$. It makes no claim that the input structure sheaves or their duals form an exceptional collection.

## Computing the characters

At a fixed point $w$ use a reduced word $s_{i_1}\cdots s_{i_l}$ and write
$$
                  \beta_j=s_{i_1}\cdots s_{i_{j-1}}\alpha_{i_j}.
$$
For an ordered subset $I$ of positions let $\delta(I)$ denote its product in the idempotent 0-Hecke monoid, where a left ascent increases length and a descent leaves the label unchanged. Then
$$
       D_v|_w=\sum_{\delta(I)=v}(-1)^{|I|-\ell(v)}
                        \prod_{j\in I}(1-e^{-\beta_j}).               \tag{1}
$$
This is [Graham and Kreiman, Theorem 2.6, equation (2.2)](https://arxiv.org/pdf/1302.3009v2#page=9). Their standard positive Borel becomes our negative Borel, reversing the sign in each exponent. Derived duality at a fixed point reverses it again. For instance at a simple reflection the dual of the codimension-one class restricts there to $1-e^{-\alpha_i}$.

The [program](schubert.py) evaluates (1) at the cocharacter $\tau=2\rho^\vee$ with torus variable $t=1+x$ modulo $x^{f+1}$, where $f=\dim X$. Scan positions in reverse. At $j$ put $t_j=t^{-\beta_j(\tau)}$. On a left ascent from $u$, retain the old coefficient and add $1-t_j$ times it to the new label. On a descent, inclusion adds excess one, so the sum of omission and inclusion multiplies the original coefficient by $1-(1-t_j)=t_j$. An ascent outside the quotient can be dropped. A nonminimal right representative has a right descent in the parabolic. Prepending further ascents retains a reduced suffix with that descent, and descent steps do not change the label. Thus it can never contribute to a retained final label. This justifies the reduced state space even for the idempotent product.

Apply $(t\,d/dt)^h$ at $t=1$ to recover the $h$th moment. Its entry on $(t-1)^j$ is $j!\,{h\brace j}$ by the Stirling recurrence. The same homogeneous extraction with the ordinary subword matrix $E$ as in [the frame construction](reference.md#computing-the-frame) gives $h!\operatorname{ch}_h$. Indeed the equivariant Chern character is a lift with the displayed restrictions, so extracting rows of degree $h$ commutes with forgetting equivariance. The leading ordinary term of the dual sheaf is $(-1)^{\ell(v)}[Y_v]$, also checked in the program. All subsequent operations through Riemann–Roch and projection are exact.

## Reproduction and checks

Run **python3 schubert_checks.py** in this directory. The [short transcript](schubert.log) lists the Euler and line twist comparisons against the sector and minuscule data. The three minuscule files also contain the full Chern moments, which are compared directly. The computation uses the packages in [requirements.txt](../requirements.txt).

To compare every Chern moment including the cases whose short files omit them, run the following with a fresh scratch directory.

~~~sh
scratch=$(mktemp -d)
cases="G22 F41 F42 F43 F44 E61 E66 E77 E62 B43 B44 B55 D53 E71 E63 E64"
python3 basis.py "$scratch" $cases
python3 schubert.py "$scratch" $cases
~~~

If the reference file already exists, **schubert.py** requires equality of all three matrices and leaves it untouched. On the sixteen examples displayed, up to the 720 classes for $E_6/P_4$, the two calculations agreed exactly. This tests the opposite Borel, dual sign, placement of the longest element, parabolic restriction and projection order. Both use the same Cartan data, ordinary subword matrix and Riemann–Roch. The [localization test](euler.py) supplies a different Euler computation for the Demazure route. The agreement does not independently establish the categorical input or solve the Stokes comparison at a larger quotient.

## Direct localization with alternate words

For the adjoint $E_8/P_8$ the dual Schubert calculation is the primary input. Run the following in an empty scratch folder.

~~~sh
python3 schubert.py "$scratch" G22 F41 E88 B66 B77
python3 schubert_weyl.py "$scratch" G22 F41 E88 B66 B77
~~~

The [second program](schubert_weyl.py) takes the largest available initial descent instead of the smallest. This changes 231 of the 240 expressions on $E_8/P_8$, 56 of 64 on $B_6/P_6$ and 119 of 128 on $B_7/P_7$. It propagates signed heights by reflecting the cocharacter, and computes the restriction at a target label with a descent directly from that label and its predecessor. If $t$ is the monomial on that letter, the new target coefficient is $t a+(1-t)b$ from the old target and predecessor coefficients $a,b$. Both the class and its dual are computed by using opposite exponents.

It then computes both Euler forms by equivariant fixed-point localization, without extracting the Chern character matrix or applying the ordinary Todd operator. Specifically clear the equivariant denominator at each point by the product over all positive roots. For each negative tangent weight $-a$, $a>0$, the quotient supplies $-t^{-a}$ from $(1-t^{-a})/(1-t^a)$. For each missing positive weight $a$, divide the factor $1-t^{-a}$ by $t-1$ first. Extract degree $\dim X$ in $t-1$ and divide by the product of all positive weights. This computes the ordinary pairing because the global denominator has leading coefficient that product at the order equal to the number of positive roots. The triangular projection is then carried out on these two forms. They recover exactly the stored Euler matrix and twist. See [the transcript](schubert_weyl.log). The comparison still shares the Schubert-sheaf formula and the geometric input.
