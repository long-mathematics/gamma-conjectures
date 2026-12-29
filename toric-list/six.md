# Principal sheaves on toric Fano sixfolds

29 December 2026. Proposed proof using exact arithmetic and balls, for independent review. We use the [numbering and spectral census](README.md) and take logarithm zero.

## Result

Of the 7,622 smooth toric Fano sixfolds, 7,385 have a simple strictly rightmost eigenvalue. In each of those cases we give a sheaf $V$ with
$$
                   [A_X]=[\widehat\Gamma_X\operatorname{Ch}(V)]
$$
and prove that $V$ is exceptional. Here are the supports.

| Support | Number | Sheaf |
| --- | ---: | --- |
| $X$ | 7,006 | $\mathcal O_X$ |
| One invariant prime divisor | 263 | Half normal line on the divisor, pushed forward |
| Intersection of two invariant prime divisors | 114 | Half normal determinant on the intersection, pushed forward |
| Union of two invariant prime divisors | 2 | Half normal line on the union as a Cartier divisor, pushed forward |

The last two cases occur at numbers **78 and 975**. The 237 cases outside SR have no principal line in this sense.

The question is [GHIKLS, Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30). For toric Fanos in general, the integral thimble already follows from their Theorems 7.5 and 7.7 and Iritani's integral structure. The [nearby Gamma II method](../stokes/) with Fang–Zhou also addresses abstract existence of exceptional objects. The assertion here identifies actual sheaves. The verification does not require a whole exceptional collection or a categorical equivalence.

## How to find the sheaf

The O+ and R+ entries use $\mathcal O_X$. The [boundary data](boundary6.json) give 345 rows, 238 with one label and 107 with two. Use [the boundary formula](boundary.md) on the indicated intersection. For 13 of the rows the separating numerator is given as a pair $[a_0,a_1]$, denoting $(1-s)a_0+s a_1$. The [dual data](dual6.json) give the other 34 rows. The format is
$$
       [j,\text{kind},S,\text{precision},\text{Taylor order},\text{marked rays}].
$$
Use the indicated intersection for kind **face**, or the reduced union for kind **union**. In both sets of rows, the corresponding [boundary](boundary6.log) and [dual](dual6.log) transcripts give a vector after the word **half**. Restrict the line bundle with the *negative* of these divisor coefficients to the support, then push forward.

For the unions this reads as follows, with the divisor labels in the source order.

| Number | Support $Z$ | Line bundle restricted to $Z$ |
| ---: | --- | --- |
| 78 | $D_1\cup D_6$ | $\mathcal O_X(-D_0-D_9)$ |
| 975 | $D_2\cup D_5$ | $\mathcal O_X(-D_9-D_{10})$ |

For 78 we have $D_1+D_6=D_5-2D_0-2D_9$ in the Picard group, with $D_5$ disjoint from the union. For 975 the relation is $D_2+D_5=D_0-2D_9-2D_{10}$, with $D_0$ disjoint from the union. This explains the square roots in the table. The transcript uses the equal classes $D_2=D_0$, $D_4=D_9$ for 78, and $D_4=D_9$, $D_1=D_{10}$ for 975.

## Geometry for the dual data

Let $Z$ be a face intersection with labels $S$. Using a maximal cone $F$ containing $S$, let $L_{ja}$ be the coefficient of its $a$-th basis ray in ray $j$. Then
$$
       \sum_{a\in S} D_a =
        -\sum_{j\notin F}\left(\sum_{a\in S} L_{ja}\right)D_j .
$$
Delete terms disjoint from $Z$. The remaining coefficients are even, as tested by [six.py](six.py). Thus half the determinant of the normal bundle exists, with a lift to $X$. Here "half" means a square root. For a union take the same sum on the left but delete a term only if the divisor misses **both** components. This gives the square root of the normal line of the whole Cartier divisor.

For a face let $M_I=\sum_{a\in I}D_a|_Z$, for each nonempty subset $I\subseteq S$. As in [the orbit closure proof](boundary.md), strict positivity of
$$
 1-\sum_{a\in F\setminus S}L_{ja}-\sum_{a\in I}L_{ja}
$$
on every such $F$ and every $j$ in the link but off $F$ gives ampleness of $-K_Z+M_I$. In the full-set case this also follows from adjunction. To rule out sections we certify that at least one such pair $(F,j)$ has $L_{ja}\le0$ for all $a\in F\setminus S$ and $\sum_{a\in I}L_{ja}>0$. The relation in the quotient lattice, with coefficient one on $j$ and $-L_{ja}$ on the remaining basis rays, gives a degree pairing nonnegatively with all invariant prime divisors of $Z$ and negatively with $M_I$. An effective class would have an invariant effective representative. Thus $H^0(Z,M_I)=0$. Kodaira gives vanishing in higher degrees. The local Ext calculation in the orbit closure proof applies.

For $Z=D_a\cup D_b$ put $W=D_a\cap D_b$. The individual divisors and $W$ are nonempty smooth complete toric varieties. The structure sheaf sequence for the union gives $H^*(Z,\mathcal O_Z)=\mathbb C$ in degree zero alone. The same negative-degree tests on each of the three strata, each time using the **full** defining set of the stratum, give acyclicity of
$$
   \mathcal O_{D_a}(D_a),\qquad
   \mathcal O_{D_b}(D_b),\qquad
   \mathcal O_W(D_a+D_b).
$$
Indeed the adjoint line is the restriction of $-K_X$ in each case. The two sequences
$$
\begin{aligned}
 0&\longrightarrow \mathcal O_{D_a}(D_a)
 \longrightarrow \mathcal O_Z(D_a+D_b)
 \longrightarrow \mathcal O_{D_b}(D_a+D_b)\longrightarrow0,\\
 0&\longrightarrow \mathcal O_{D_b}(D_b)
 \longrightarrow \mathcal O_{D_b}(D_a+D_b)
 \longrightarrow \mathcal O_W(D_a+D_b)\longrightarrow0
\end{aligned}
$$
give acyclicity of the normal line on $Z$. Even though $Z$ is singular, the defining equation is a nonzerodivisor. The resolution of its structure sheaf twisted by the lifted half line gives local self-Ext sheaves $\mathcal O_Z$ and $\mathcal O_Z(D_a+D_b)$ in degrees zero and one, respectively. This proves exceptionality.

For either kind, let $E_i$ be the classes of the defining equations. A union has one equation of class $D_a+D_b$. The Koszul resolution gives the following ordinary Chern character
$$
                  \operatorname{ch}(V)=\prod_i 2\sinh(E_i/2).
$$
Indeed the lift differs from $\frac12\sum_i E_i$ only by terms disjoint from the support, which annihilate the Koszul product. The comparison with the integral principal line is the [dual calculation](dual.md). For the two unions the distinction between a single hyperbolic sine of a sum and a product is already visible in codimension one.

## Reproduction

From this directory, with the packages in the [list instructions](README.md), run

```sh
python boundary.py 6
python six.py
```

Supply the folder containing the checked sixfold archive as the final argument of each command to check the marked bases against the original input as well. Both commands verify the common coverage condition. Their two lists, without repetitions, must partition the O− and R− cases in the spectral census. Each proof uses the full fan reconstructed from its marked rays. Neither process reads a transcript to make any mathematical decision.
