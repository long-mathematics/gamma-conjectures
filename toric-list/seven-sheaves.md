# Principal sheaves on toric Fano sevenfolds

29 December 2026. Proposed computational proof for review. Use [the sevenfold census](sevenfold.md) at logarithm zero with the same fan numbering and ray labels.

## Claim and certificates

For every one of the 68,211 smooth toric Fano sevenfolds with a simple strictly rightmost Euler value we give an exceptional sheaf $V$ with
$$
              [A_X]=[\widehat\Gamma_X\operatorname{Ch}(V)].
$$
This treats [GHIKLS, Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30) in this dimension at the indicated point. As in [dimension six](six.md), an important part of the statement is the explicit sheaf and its support. There is no assertion about a choice of a principal line at the remaining 4,045 points without SR.

| Support | With Property $\mathcal O$ | With SR but without $\mathcal O$ | Total |
| --- | ---: | ---: | ---: |
| Whole variety | 51,726 | 12,669 | 64,395 |
| Invariant prime divisor | 2,027 | 278 | 2,305 |
| Intersection of two invariant prime divisors | 1,328 | 171 | 1,499 |
| Union of two invariant prime divisors | 0 | 10 | 10 |
| A divisor intersected with a union of two others | 0 | 2 | 2 |
| **Total** | **55,081** | **13,130** | **68,211** |

The positive mirror cases use $\mathcal O_X$, exceptional by Kodaira vanishing. The [nef wall certificates](wall7.md) treat 2,209 of the remaining cases. Here we treat the other 1,607 by the dual differential equation. The [coverage check](supports7.py) compares the disjoint union of both lists with the entire O− and R− part of the census.

The [dual data](dual7.json) have rows
$$
 [j,\mathcal G,\text{precision},N,M,\text{mode}]
$$
giving the fan number, a list of groups of invariant prime divisor labels, precision in bits, Taylor order, endpoint order and a choice of continuation basis. Each group $G$ defines the divisor $E_G=\sum_{a\in G}D_a$. Write
$$
 i:Z=\bigcap_{G\in\mathcal G} E_G\hookrightarrow X,\qquad
 V=i_*\mathcal O_Z\left(\tfrac12\sum_GE_G\right).
$$
The two exceptional shapes with two equations and reducible support are
$$
       3860:\ D_1\cap(D_2\cup D_5),\qquad
       15494:\ (D_0\cup D_1)\cap D_{10}.
$$
The numbers with a single reducible equation are 1480, 1486, 1487, 1488, 1640, 2641, 2648, 14450, 21653 and 22344. The [transcript](dual7.log) denotes a sum inside one group by an addition sign. The coefficients following **half** give a divisor whose **negative** supplies the indicated twist after restriction.

## The support and the twist

[The geometric verifier](support.py) checks that the groups are nonempty and disjoint, and that their union $S$ belongs to one cone. Locally in a toric chart the equations are products of distinct coordinates in disjoint sets, with any missing factors units. Where all equations vanish they form a regular sequence. The scheme is reduced, and its components are intersections obtained by choosing one divisor in each group.

Take a maximal cone $\sigma$ through $S$. If $L_{ji}$ is coordinate $i$ of ray $j$ in this basis, the character relations give
$$
    \sum_{i\in S}D_i\sim -\sum_{j\notin\sigma}
                  \left(\sum_{i\in S} L_{ji}\right)D_j .
$$
Delete terms disjoint from **every** component of $Z$, tested by the cone criterion. All remaining coefficients are even. This supplies a single lift of the desired half on the whole scheme. By the Koszul resolution,
$$
        \operatorname{ch}(V)=\prod_{G\in\mathcal G} 2\sinh(E_G/2).         \tag{1}
$$
Indeed the discrepancy of the twist from the rational half is disjoint from the support and annihilates the Koszul product. Equivalently, a divisor disjoint from the support has trivial restriction and its line bundle acts as the identity on the pushforward. This proves the same rational identity by taking the finite logarithm of that action. The program evaluates (1) using ordinary products over the rationals through codimension seven.

## Exceptionality including both reducible shapes

In the self-Ext calculation the twist cancels. Applying the dual Koszul resolution on $Z$ leaves zero differentials and summands $\mathcal O_Z(\sum_{G\in\mathcal I}E_G)$ in degrees $|\mathcal I|$ for all sublists $\mathcal I$. We show that the empty sublist contributes $\mathbb C$ in degree zero only, and every other sublist contributes zero.

For a single group $G$, the untwisted structure sheaf of the union has the usual alternating resolution by the structure sheaves on its nonempty intersections, with the first term consisting of the one-divisor pieces. This is exact by the coordinate description, or by checking monomials. Tensor the resolutions over the groups. There are no higher Tor terms between different groups, by the disjoint coordinate sets. Every resulting intersection is a nonempty smooth complete toric variety, with only constants in its structure sheaf cohomology. The complex on constants is the tensor product of simplex cochain complexes, giving the assertion for the empty sublist.

For a twisted group the sheaf $\mathcal O_{E_G}(E_G)$ has a filtration with factors
$$
             \mathcal O_{\bigcap_{i\in U}D_i}\left(\sum_{i\in U}D_i\right)
                  \qquad(\varnothing\ne U\subseteq G).
$$
Indeed adjoining $D_b$ to $E_A$ gives an inclusion of $\mathcal O_{E_A}(E_A)$ with quotient $\mathcal O_{D_b}(E_A+D_b)$. The latter contains $\mathcal O_{D_b}(D_b)$ with quotient $\mathcal O_{D_b\cap E_A}(D_b+E_A)$. Induction applies also to the restricted arrangement. Tensor these filtrations with the untwisted resolutions, again using disjoint coordinates between groups. It suffices to prove acyclicity on the strata $\bigcap_{j\in W}D_j$ for
$$
 W=\bigcup_{G} U_G,\qquad
 \mathcal O\left(\sum_{a\in I}D_a\right),\qquad
 I=\bigcup_{G\in\mathcal I} U_G,\qquad
 \varnothing\ne U_G\subseteq G,\quad\mathcal I\ne\varnothing .
$$

### Weight-by-weight vanishing

Use the star of the cone $W$ in the quotient lattice. Its rays $b_j$ are computed in a basis through $W$ by dropping those coordinates, and the coefficients $c_j$ of the restricted divisor are $-\sum_{a\in I}L_{ja}$. We recall the negative-support test, compare [Altmann, Buczyński, Kastner and Winz, Proposition V.5](https://arxiv.org/pdf/1808.09312v1#page=24).

For a lattice character $m$ put $T=\{j:c_j+\langle m,b_j\rangle<0\}$. Use the affine cover by maximal cones. In weight $m$ the Čech complex is the relative cochain complex of the full simplex of maximal cones modulo the union, over $j\in T$, of the simplices of cones containing ray $j$. Indeed the weight occurs on an intersection exactly when the common cone contains no such ray. The nonempty intersections of these latter simplices are simplices, so their union has the homotopy type of the induced simplicial complex on $T$. If this complex is nonempty and contractible all the relative cohomology vanishes.

The verifier certifies contractibility by a common vertex or by deleting a vertex when both its deletion and its link have been certified contractible. This recursion is sufficient since the original complex is the union of the deletion and the cone over the link, glued along the link. The empty realization is never certified this way.

For every remaining candidate $T$ it suffices to find a relation $\sum_j v_j b_j=0$ with all negative entries in $T$ and all positive entries outside $T$, such that
$$
                  \sum_j v_j c_j < \sum_{v_j<0}|v_j|.
$$
In fact adding $\langle m,b_j\rangle$ inside the left sum would leave it unchanged and make it at least the right side by integrality. The program tries both signs of relations from an independent set of rays and one more ray, and checks the relations explicitly. It requires that no candidates remain. Thus the vanishing includes weight zero, higher cohomology and also the possibility $T=\varnothing$.


## Continuing from the simple value alone

We use [the flat matrix construction and Laplace pairing](dual.md), §§1–2, with $d=7$ and $b=d/2$. In (3) use the positive real branch of $r^b$. Interpret $b!$ as $\Gamma(b+1)$, in particular in the rescaled limit of the Laplace integral. The logarithmic expansion near zero and the separated estimate at infinity are unchanged. We give the modified continuation in detail, since no eigenbasis for the other values is required.

Let $A$ be the flat Euler matrix, $H$ the codimension matrix, $C=b-H$, $p$ the characteristic polynomial, $U$ the simple rightmost value, and $J$ the ordinary Poincaré matrix. [The resolvent program](resolvent.py) computes
$$
 v=\frac{(p(x)/(x-U))(A)1}{p'(U)},\qquad
 P=\frac{v v^\mathsf{T}J}{v^\mathsf{T}Jv},\qquad
 R=(UI-A+UP)^{-1}-P/U .
$$
The polynomial quotient is evaluated before substitution. Even on nontrivial Jordan blocks away from $U$ the numerator vanishes with the necessary multiplicity. Thus $v=P1$ is the nonzero projection of the unit. Self-adjointness, simplicity and nondegeneracy of the pairing give the indicated projector and $PCP=0$. The operator $R$ is inverse to $UI-A$ on the complementary summand and zero on the image of $P$.

Solve
$$
 (wI-A)h'=(b+C)h,\qquad h(U+r)=r^b(v+O(r)).
$$
At the first step of length $\delta$, let $x_k$ be the coefficient after removing $r^b$, already multiplied by $\delta^k$. Then
$$
 x_0=v,\qquad
 x_{k+1}=\frac{\delta}{b+k+1}
          \left(I+\frac{PC}{k+1}\right)R(C-k)x_k.                 \tag{2}
$$
Indeed the complementary equation determines $(I-P)x_{k+1}$. The next projected equation then gives $(k+1)P x_{k+1}=PC(I-P)x_{k+1}$. After summing, multiply by $\delta^b$. For any later step with origin $w_0$, take $R=(w_0I-A)^{-1}$ and
$$
                  x_{k+1}=\frac{\delta}{k+1}R(C+b-k)x_k.           \tag{3}
$$
Here $x_0$ is the current value of $h$.

### Local error verification

In the direct mode and for $k\ge N>d$, a componentwise majorant for the term map divided by $\delta$ is
$$
           Z=|R|+|PCR|/(N+1)
$$
at the first step, and $|R|$ subsequently, since the diagonal ratios have modulus at most one. Absolute values of matrices are entrywise.

The other mode uses a real invertible basis $T$ chosen afresh at each step. The program proposes a matrix by numerical QR operations, treats its binary64 entries as dyadic numbers, and computes its inverse in Arb. With $D=d+1-H$ put
$$
 B=T^{-1}RT,\quad U'=T^{-1}RDT,\quad F=T^{-1}PCRT,\quad G=T^{-1}PCRDT .
$$
In these coordinates (2) has step matrix divided by $\delta$
$$
           -B+\frac{U'}{b+k+1}
           +\frac1{k+1}\left(-F+\frac{G}{b+k+1}\right).
$$
For (3) it is $-B+U'/(k+1)$. Use the sum of the corresponding absolute terms with every denominator replaced by $N+1$, retaining both factors in the last term. Between steps apply $T^{-1}T_{\rm old}$ and restore the final coordinates by $T$.

Both modes verify $Zt\le Kt$ with positive weights $t$, $0<\delta$ and $\delta K<1/2$. In the norm $\max_i |x_i|/t_i$ the tail after $N$ is bounded by the norm of term $N$. The program adds this bound times $t_i$ in coordinate $i$. These tests also give convergence on a neighborhood of each segment. All origins after the initial value are real and strictly greater than $U$.

## Endpoint and isolation

Use [the expansion at the endpoint](dual.md#4-evaluation-at-the-other-endpoint) with $d=7$. For the starting terms $0\le r\le7$ on $|x|=1/2$,
$$
 |\Gamma(r+1+x)|\le \Gamma(r+1/2)+\Gamma(r+3/2)<2^{14}.
$$
For the first inequality split the Gamma integral at one. The ratio bound $(r+1/2)/(4(r-l-1/2))$, $0\le l\le7$, $r>l$, is below five through order eight, below two at orders nine and ten, below one at eleven through fifteen, and below $1/2$ from sixteen onwards. Hence $2^{37}$ bounds the scalar norm through fifteen. The tail after order $M\ge16$ costs at most $2^{37}2^{-(M-15)}$ times the same weighted input bound and the Cauchy sum through degree seven. The [implementation](dual.py) includes this radius.

Finally [the real normalization and integral thimble argument](dual.md#5-why-intervals-determine-the-exact-class) applies without any even-dimension assumption. The parity used there is the parity of a certified nonzero component after removal of Gamma. The degree-seven coefficient of the single-variable Todd series is zero, and the normalization check uses $\Gamma(b+1)^2$. The program requires radii below $2^{-24}$ and unique integers after Euler normalization and multiplication by the factorials. It compares all coordinates, including zeros, with (1), allowing just one global sign. Across the 1,607 rows this tests 147,266 coordinates.

## Reproduction

Run from this directory with assertions enabled and [the pinned packages](../requirements.txt), using the same **input** path as in [the wall replay](wall7.md#replay). The two scripts each support **--part** with a residue and modulus. A complete run must include every residue exactly once. Sort the combined output numerically by the first field.

~~~sh
python dual7.py "$input" > "$folder/dual7.log"
python supports7.py --logs "$folder/wall7.log" "$folder/dual7.log"
~~~

The last command checks complete coverage, labels, ranks, groups, lengths of the twist vectors and isolation counts. Use **--data-only** for a fast check of the two lists against the census. This coverage check presupposes execution of the actual proofs. Different numerical proposals for a basis or for weights can change step counts or subdivisions. Only a run satisfying all the interval checks supplies a certificate.

For an additional check on the twelve reducible cases and the prime divisor in case 647 use the [spectral basis comparison](cross7.py).

~~~sh
python cross7.py "$input"
~~~

This replaces the reduced resolvent and both continuation modes by the spectral frame of [the sixfold calculation](dual.md#3-real-taylor-steps), keeping the half-integral exponent in the recurrence. It shares the gauge, endpoint pairing and integral normalization. It therefore tests the continuation, with no claim of independence for those shared parts. Several of these cases lost precision on the first attempt with a 780-bit spectral basis. Failure to isolate with a given precision is inconclusive. The script gives separate precision and order choices for the difficult cases.
