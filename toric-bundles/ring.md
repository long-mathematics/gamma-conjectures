# The small quantum algebra from the base and the fan

29 December 2026. Proposed calculation developed with AI assistance. Independent mathematical review is pending.

Let $X\to Y$ be a Fano toric bundle as in [the theorem](README.md), with its notation for $D,\mathsf B,\Lambda,U,\tau,v$. For the algebra calculation the scalar and Gamma hypotheses are unnecessary. Use arbitrary finite complex divisor lifts. Write $V=H^{\rm even}(Y,\mathbb C)$. The grading and the ampleness of $\rho=c_1(Y)$ make each small product a finite sum
$$
            \psi\star_\tau\phi=\sum_\gamma e^{\tau\cdot\gamma}
                              C_{\psi,\phi,\gamma}.
$$
In products and in the tangent equation, group degrees modulo torsion.

## Rule

Put
$$
 R=\mathbb C[x_1^{\pm1},\ldots,x_m^{\pm1}]
        /(x^{D\delta}-e^{v^\mathsf T\delta}:\delta\in\mathbb Z^r).
$$
It is the Laurent algebra of the torus $x_i=e^{a_i}t^{b_i}$, $t\in(\mathbb C^*)^f$, by the exact lattice sequence. Let $\mathcal A$ be the free $R$-module $R\otimes V$ with the following multiplication on constant vectors:
$$
       \psi\circ\phi=\sum_\gamma e^{\tau\cdot\gamma}
                          x^{\ell(\gamma)}C_{\psi,\phi,\gamma},
       \qquad \ell_i(\gamma)=\Lambda_i\cdot\gamma .              \tag{17}
$$
This is the base product at $\theta=\tau+\sum_i(\log x_i)\Lambda_i$. Its coefficients are single-valued since the twists are integral. Take the $f$ elements
$$
                      g=\mathsf B(x+\Lambda)
$$
in this algebra, where each $x_i$ multiplies the unit.

**Proposed isomorphism.** At $\lambda=\tau+v^\mathsf T P$ one has
$$
       \mathcal A/(g_1,\ldots,g_f)\ \simeq\
                     (H^{\rm even}(X,\mathbb C),\star_\lambda),
       \qquad x_i\longmapsto U_i,\quad
                      \phi\longmapsto V_\phi(\lambda,0).        \tag{18}
$$
Here $V_\phi$ is the polynomial in [equation (6)](fan.md). On divisors it is just pullback. Thus the Euler element is represented by $\rho+\sum_i x_i$. The ring gives **all** characters with their local algebra lengths, even when the base has no semisimple point or the divisor classes do not generate. The integration functional on a polynomial of total degree at most $\dim X$, counting the codimension of its coefficient in $V$, is the ordinary classical integral of its top part after $x_i\mapsto U_i,\ \phi\mapsto\pi^*\phi$. The proof will show that such polynomials span. A [local formula](pairing.md) computes this functional on a simple factor.

## A nonnegative representative

For $u\in\mathbb Z^m$ choose a maximal cone $\sigma$ containing $\mathsf B u$, and write $c(u)$ for the vector supported in $\sigma$ with $\mathsf Bc(u)=\mathsf B u$. Its entries are nonnegative integers by smoothness. Write $u-c(u)=Dd(u)$. Then
$$
        x^u=e^{v^\mathsf T d(u)}x^{c(u)},\qquad
        |c(u)|_1=u_\sigma\cdot\mathsf B u
$$
using [the dual vertex](fan.md#the-inequality). In particular:

* For $u\ge0$ the degree drops strictly if the support of $u$ lies in no cone.
* For $u=\ell(\gamma)$ with $\gamma\ne0$ effective one has $|c(u)|_1\le\kappa \rho\cdot\gamma<\rho\cdot\gamma$ by (3).

In the second case the coordinate signs of $\ell(\gamma)$ are unrestricted. This is what permits ordinary differential operators below.

## Differentiating twice on the cone

Keep the spectral variable $w$ until the tangent frame has been removed. Denote Brown's modified family by $I(s)$, with input the full base primary family $wJ_Y(\tau+s,w)$ and fixed vertical parameter. Its value at $s=0$ is $wJ_X(\lambda,w)$ and $\partial_\phi I(0)=W_\phi$ by [the fan calculation](fan.md#cone-and-polynomial-change-of-tests). All derivatives in $s$ below are at zero. Differentiating in a base divisor just differentiates the corresponding total divisor variable. Thus $V_1=1$ by the unit equation and $V_\eta=\pi^*\eta$ for any base divisor $\eta$.

We use the cone ruling and primary equations in [Brown, §§1.1, 1.3 and 4.2](https://arxiv.org/pdf/0901.1290v1#page=20). In the convention with leading term $w$, the symbol of the second derivative is
$$
     \left.S_X(\lambda,w)\,w\partial_\psi\partial_\phi I(0)
       \right|_{w=0}=V_\psi(\lambda,0)\star_\lambda V_\phi(\lambda,0).
                                                                 \tag{19}
$$
Here is the argument without assuming the base family is transverse to the entire ruling on $X$. Use the local representation $I(s)=wS_X(p(s),w)^{-1}u(s,w)$, with $p(0)=\lambda$ and $u(0,w)=1$, and $u$ polynomial in $w$ coefficient by coefficient. Indeed $w S_X(p,w)^{-1}H_X[w]$ is the ruling at $wJ_X(p,w)$, where $H_X$ is even cohomology. These coordinates work formally since after multiplication by $S_X(\lambda,w)$ their differential at $(\lambda,1)$ is $(a,b)\mapsto a+wb$ on the tangent space. The first derivative, after removing $S_X^{-1}$, is $(\partial_\phi p)\star_p u+w\partial_\phi u$. Hence $\partial_\phi p(0)=V_\phi(\lambda,0)$. Differentiating the tangent frame once more gives (19), since each derivative of the polynomial to its right has an extra $w$. Only formal jets of the big cone are used.

## Shifts of the summation variables

Write $T_i=w\partial_{U_i}$ in the **total** divisor variables, and for $b\in\mathbb Z^m_{\ge0}$ write
$$
                 [T]_b=\prod_i\prod_{j=0}^{b_i-1}(T_i-jw).
$$
In (4) a term at $(\beta,d)$ with $k=Dd-\ell(\beta)$ has $T_i$ acting by cup multiplication by $U_i+w k_i$. Hence applying $[T]_b$ replaces $L_{k_i}$ by $L_{k_i-b_i}$. This is an identity with cancelled products for all integer indices. No division by a nilpotent cup class is needed.

For $D\delta=b-b'$ with $b,b'\ge0$, shifting $d$ gives
$$
                   [T]_b W_\phi=e^{v^\mathsf T\delta}[T]_{b'} W_\phi .
$$
Indeed on the right take $d-\delta$ in place of $d$ on the left. Use (6), multiply by $S_X$, then evaluate at $w=0$. A derivative $w\partial_{U_i}$ now acts by the quantum divisor and a term divisible by $w$. With $\phi=1$ this gives every fiber binomial relation. Each $U_i$ is a quantum unit since there is an integral relation $\mathsf B b=0$ with every $b_i>0$ (express each $-b_i^{\rm ray}$ in a cone of rays and add the relations, writing $b_i^{\rm ray}$ for column $i$). This justifies Laurent exponents.

Next apply the base equation $w\partial_\psi\partial_\phi(wJ_Y)=\partial_{\psi\star\phi}(wJ_Y)$ before modification. In the summand with extra base degree $\gamma$, put $c_\gamma=c(\ell(\gamma))$, $d_\gamma=d(\ell(\gamma))$. The shift from $(\beta,d)$ to $(\beta+\gamma,d+d_\gamma)$ replaces $k$ by $k-c_\gamma$. Therefore
$$
 w\partial_\psi\partial_\phi I(0)=
  \sum_\gamma e^{\tau\cdot\gamma+v^\mathsf T d_\gamma}
                         [T]_{c_\gamma}W_{C_{\psi,\phi,\gamma}}.
$$
Exponentials introduced by the shift multiply **after** differentiation. On both sides the sums may include every integral $d$ as in (4). The falling products are valid even at a zero term. Stripping the frame and applying (19) gives exactly (17) in the image. The equations $g=0$ follow from $U+\Lambda=DP$. This proves there is a homomorphism in (18). It is surjective by the triangular basis in [the fan argument](fan.md#cone-and-polynomial-change-of-tests), since each vertical test divisor there is a linear combination of the $U_i$.

## Length without a genericity assumption

Any element has a polynomial representative by the cone reduction. Filter the polynomial span of $x^u\phi$, $\phi$ homogeneous of codimension $j$, in increasing lexicographic order of $(|u|_1+j,|u|_1)$. On the associated graded, all nonface monomials vanish by strict degree drop. Each component of $\mathsf B x$ also acts as zero there: on $\phi$ it equals the negative corresponding component of $\mathsf B(\Lambda\circ\phi)$. The classical term has strictly smaller second index, and every quantum term has strictly smaller first index after cone reduction, by the two inequalities above. These statements remain true after multiplication by a monomial.

Consequently the associated graded is spanned by the image of
$$
   \big(\mathbb C[x]/(\text{nonfaces},\mathsf B x)\big)\otimes V
                      \simeq H^{\rm even}(F,\mathbb C)\otimes V
$$
as a graded vector space, by the ordinary toric ring presentation, e.g. [Batyrev, Theorem 3.8](https://arxiv.org/pdf/alg-geom/9310004v2#page=9). Each initial segment of the filtration is finite-dimensional, and the bound on the associated graded therefore bounds the entire dimension by $\dim H_X$. Leray–Hirsch gives equality by surjectivity. This proves (18). The degree assertion for integration follows by triangularity of $V_\phi(\lambda,0)$ and the strict codimension drop of all positive-degree quantum corrections relative to cup product.
