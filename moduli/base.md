# The divisor spectrum over a Fano base

29 December 2026. Proposed proof with AI assistance, pending independent review.

Let $Y$ be any smooth complex Fano manifold of dimension $d_Y>0$. Let $H$ be an integral ample class with $c_1(Y)=NH$, and choose degrees and multiplicities as in [the split case](split.md). Thus
$$
 X=\mathbb P_Y\left(\bigoplus_{j=0}^m\mathcal O_Y(a_j H)^{b_j}\right),\quad
 h=N-\sum_j a_j b_j>0,\qquad c_1(X)=hH+B\xi.
$$
There is a trivial summand, $m\ge1$ and $B=\sum b_j$. This is the quotient convention. Both $H$ and $\xi$ on $X$ are nef, and a positive combination is ample by relative ampleness and nefness. We use even cohomology, as in [GGI](https://arxiv.org/pdf/1404.6407v4). Degrees are grouped by intersection with $H$ on $Y$ and with $(H,\xi)$ on $X$, so the parameter may be just a slice of the Kähler moduli.

## Proposed rule

Let $C=H\star_0$ on $V=H^{\rm even}(Y,\mathbb C)$, at all Novikov variables one. Its nonzero eigenvalues form complete orbits under rotation by the $N$th roots of unity, with equal multiplicities. Use one representative $\nu$ per orbit with algebraic multiplicity $m_\nu$, and write $m_0$ for the zero multiplicity. For any nonzero $q_1,q_2$ on the indicated slice, the joint list for $H\star,\xi\star$ on $X$ is as follows.

* Each nonzero orbit gives $m_\nu$ copies of the entire projective-space system
$$
 x^N=q_1\nu^N\prod_j(y-a_jx)^{a_jb_j},\qquad
 \prod_j(y-a_jx)^{b_j}=q_2. \tag{9}
$$
Use local lengths, including at collisions.
* Zero gives $m_0$ copies of $x=0$, $y^B=q_2$.
* In every case the Euler value is $h x+B y$.

In particular the full divisor characteristic polynomial requires only the spectrum on the base. There is no generation hypothesis on $H$, no assumption of semisimplicity, and no rank-one Picard restriction. The [principal class application](transfer.md) has additional hypotheses.

## The hypergeometric modification on tangent vectors

Use $z$ for the connection variable. Write $Z_j=\xi-a_j H$. At the divisor input on the base, an inverse fundamental solution column has the form
$$
 S_Y^{-1}\phi=e^{H\log(q_1)/z}\sum_{d\ge0}q_1^d B_d(z)\phi .
$$
Here $\phi\in V$ and $B_0=1$. Define the column $W_\phi$ by pulling back to $X$, appending the factor $e^{\xi\log(q_2)/z}$ and replacing the sum by
$$
 \sum_{d,e\ge0} q_1^d q_2^e B_d(z)\phi
 \prod_j \left(\frac{\prod_{l=-\infty}^{0}(Z_j+lz)}
 {\prod_{l=-\infty}^{e-a_jd}(Z_j+lz)}\right)^{b_j}. \tag{10}
$$
Infinite products here mean cancellation before evaluation. Negative $e$ would give the full classical relation $\prod_j Z_j^{b_j}=0$.

We claim
$$
 W_1=J_X,\qquad W_\phi=S_X^{-1}V_\phi(z),\qquad
 V_\phi(z)\in H^{\rm even}(X)[q_1,q_2,z]. \tag{11}
$$
Moreover $V_\phi(0)$ has leading classical term $\pi^*\phi$ and all other terms have smaller codimension for homogeneous $\phi$.

For detail, use the cone statement of [Brown, Corollary 1](https://arxiv.org/pdf/0901.1290v1#page=4) on $zJ_Y$ with a full primary parameter before setting it to the divisor slice. For the conventions also compare [Iritani–Koto, Example 3.5](https://arxiv.org/pdf/2307.03696v4), taking the dual of the quotient bundle when projectivizing lines. We only need Brown's cone statement. The cone argument is the [tangent argument for sections](../sections/lefschetz.md#the-derivative-at-the-divisor-slice) with the modifying factors replaced by (10).

Explicitly, after removing the classical exponential, a term of $W_\phi$ of degrees $(d,e)$ and output codimension $l$ carries $z^{a-l-hd-Be}$ for input codimension $a$. This follows from the divisor and grading axioms and the total degree of the products in (10), also when an index is negative. For $zW_1$ only $hd+Be=1$ could correct the polynomial part in positive degree. This requires $d=1,e=0,h=1$, and the negative factor for $a_m$ has zero scalar component. Therefore the cone point is $zJ_X$ by its prescribed polynomial part. The derivative of the full primary family along $\phi$ at this point is (10) with its exterior exponentials. It lies in the polynomial tangent span of $S_X^{-1}$ by the cone property. Multiplying by $S_X$ cancels the classical exponentials. The grading formula still holds for $V_\phi$, with nonnegative powers of $z$ only. Thus only finitely many $(d,e)$ occur and the strict drop in positive degrees follows. This proves (11). One may work formally with independent Novikov coefficients throughout, and insert the divisor exponentials by the divisor equation. Only finite polynomial identities will be evaluated at nonzero parameters in the symbol argument.

## Two operator equations

Write
$$
 H\star_Y=\sum_{l\ge0}q_1^l C_l,\qquad
 D_1=z\partial_{\log q_1},\quad D_2=z\partial_{\log q_2},\quad T_j=D_2-a_jD_1.
$$
Then the identities on the modified columns are
$$
 \prod_j T_j^{b_j} W_\phi=q_2 W_\phi,
$$
$$
 D_1 W_\phi=\sum_{l\ge0}q_1^l
 \prod_j\left(\prod_{i=0}^{a_j l-1}(T_j-iz)\right)^{b_j} W_{C_l\phi}. \tag{12}
$$
The first shifts $e$ by one. At $e=0$ the boundary term vanishes because the shifted product contains every $Z_j$. For the second use $D_1 S_Y^{-1}=S_Y^{-1}(H\star_Y)$ as an equation on columns. The modification commutes with $D_1$. Shifting the original base degree from $d$ to $d+l$ multiplies the modifying factors by the falling products displayed, since $T_j$ on a term acts by $Z_j+(e-a_jd)z$. This explains the order with $q_1^l$ on the left.

Strip off $S_X^{-1}$ using (11), then set $z=0$. Indeed on a polynomial vector to its right, $D_i$ becomes $D_i$ plus the corresponding quantum divisor, so the derivative terms disappear. Denote the two commuting divisors by $x,y$ and write
$$
 L(x,y)=\prod_j(y-a_jx)^{b_j},\qquad P(x,y)=\prod_j(y-a_jx)^{a_jb_j},\qquad
 C(p)=\sum_l p^l C_l.
$$
The assignments $\phi\mapsto V_\phi(0)$ give a surjection of modules
$$
 \operatorname{coker}\left(xI-C(q_1P(x,y)):
          \mathcal R\otimes V\to\mathcal R\otimes V\right)
 \longrightarrow H^{\rm even}(X),\qquad
 \mathcal R=\mathbb C[x,y]/(L(x,y)-q_2). \tag{13}
$$
Indeed (12) gives the relations, and the vectors $y^j V_\phi(0)$ for $0\le j<B$ and a homogeneous basis of $V$ have leading terms $\xi^j\pi^*\phi$. These form a basis by the projective bundle theorem and triangularity, since every positive-degree correction to divisor multiplication increases codimension by strictly less than one.

## Multiplicities

The grading operator $D$ acts by codimension. Since $C_l$ shifts it by $1-Nl$, for $p=\lambda^N\ne0$
$$
 C(p)=\lambda\lambda^{-D}C\lambda^D .
$$
Taking $\lambda$ an $N$th root of unity gives the asserted rotations, and
$$
 \det(xI-C(q_1P))=x^{m_0}\prod_{\nu}(x^N-q_1\nu^N P)^{m_\nu}.
$$
The affine curve $L=q_2$ is smooth by homogeneity and $q_2\ne0$. The determinant has only finitely many zeros there. For each nonzero orbit the [elimination](split.md#equations) gives exactly $NB$ points with lengths. The divisor $x=0$ gives $B$ simple points by $y^B=q_2$. At each point the local ring on the curve is a discrete valuation ring, so the cokernel length is the vanishing order of its determinant, by diagonal reduction. Thus the total dimension on the left of (13) is
$$
 Bm_0+NB\sum m_\nu=B\dim V=\dim H^{\rm even}(X).
$$
This proves the isomorphism and the rule, including every algebraic multiplicity. In particular no cyclicity of the unit for the two displayed divisors was used.

## Finite checks of (13)

The [test script](bases.py) compares two Euler characteristic polynomial calculations. One reduces $y^B$ via the fiber relation and $x\phi$ via the base matrix at $q_1P$. Each replacement decreases lexicographically the triple of total degree including the base codimension, the exponent of $y$, and the exponent of $x$. The other uses just the base characteristic polynomial and a resultant with $y=(u-hx)/B$. They agree in the [recorded examples](bases.log), using the hyperplane sum on products of projective spaces and [quantum Pieri on Grassmannians](https://arxiv.org/pdf/1404.6407v4#page=42). Here the arguments of the power example mean $k$ copies of $\mathbb P^{N-1}$, and the Grassmannian example is $\operatorname{Gr}(k,N)$. The four parameter pairs are $(1,1),(-2,3),(2,0),(0,1)$. The polynomial identities specialize to the axes by continuity. We use the simple curve argument for multiplicities only away from $q_2=0$.

These checks exercise the algebra of the proposed module and the elimination at repeated values. They do not independently verify the cone or the identification of the module with the actual quantum divisors.
