# The vertical degree-one correspondence

Assume [nonnegative multidegrees](nef.md) and work with general equations, so all partial intersections are smooth of the expected dimensions. We prove a formula in rational Chow groups. We then use its action on the full cohomology, including classes of odd degree. The method extends the [diagonal calculation for weighted intersections](../weighted/lines.md).

Fix $i$ with $r_i=1$. Write $S$ for the set of equations,
$$
 S^0=\{j:d_{ji}=0\},\quad S^+=S\setminus S^0,\qquad
 Y_{S^0}=\mathbb P^{K_i-1}\times B .
$$
Write $\pi:Y\to B$, $H=H_i$ and $A_j=\sum_{k\ne i}d_{jk}H_k$ on $B$. We use the same letters for pullbacks. Put
$$
 f=\dim Y-\dim B=K_i-1-|S^+|
   =\sum_{j\in S^+}(d_{ji}-1).
$$
No smoothness assumption on $\pi$ will be used. The sum of two-point stable-map cycles in ambient multidegree $e_i$, pushed to $Y^2$, equals
$$
 \begin{aligned}
 Z_i&=(\pi\times\pi)^*[\Delta_B]\cdot
 \prod_{j\in S^+}\prod_{a=1}^{d_{ji}-1}
 \left((d_{ji}-a)H^{(1)}+a H^{(2)}+A_j^{(1)}\right)
             - C_i[\Delta_Y].                                       \tag{14}
 \end{aligned}
$$
Here $H^{(\nu)}$ denotes pullback to the $\nu$th factor. In a product with the pulled-back diagonal either lift of $A_j$ gives the same class. The pullback of the diagonal is the intersection-theoretic class in the smooth product, including any excess contribution.

## Off the diagonal

Set $W=\mathbb P^{K_i-1}\times B$. A stable map to $W$ in the indicated degree is constant on $B$, since each projective coordinate of $B$ has degree zero. On the open set where the two values differ, no contracted tree can occur. Such a tree would have to carry both marks by stability. There is a unique parametrized line up to unique isomorphism through the two ordered points. In families this is the projectivization of the sum of the two tautological lines, with its two sections.

Thus the ambient moduli on this open set is the smooth equal-base locus in $W^2$ minus the diagonal. Its ordinary cycle is the ambient virtual cycle. Indeed the tangent along a line has no $H^1$, including the constant summand from $B$. For each $j\in S^+$ the equation of degree $d=d_{ji}$ cuts by the bundle of restrictions to the universal line. In the two endpoint coordinates it splits into $d+1$ terms with first Chern classes
$$
               (d-a)H^{(1)}+aH^{(2)}+A_j^{(1)},\qquad 0\le a\le d.
$$
The virtual cycle for maps to $Y$ is the localized top Chern class of the induced section. This is the convex zero-section identity used in [Iritani, proof of Proposition 2.4](https://arxiv.org/pdf/1101.4512v3#page=7). Here all normal summands have nonnegative degree and the tangent-normal sequence identifies the obstruction theory with the one from those equations. This accounts for every curve class pushing to the stated degree.

The endpoint equations $a=0,d$ are exactly the two conditions cutting out $Y^2$ in $W^2$. They form a regular section on $W^2$, even if their restriction to the equal-base locus is not regular. Taking their localized top Chern class there gives the refined intersection with $Y^2$. Equivalently one first takes $Y^2$ and pulls back the regular diagonal of $B$ in $B^2$. This exchange follows from commutation of the refined intersections of the two regular embeddings, or by taking the two zero sections in the direct sum in reverse order locally on $B^2$. Pushing to $Y^2$ off the diagonal and taking the remaining Euler factors gives the first term of (14).

## The diagonal coefficient

The virtual dimension is $\dim Y-1+r_i=\dim Y$. By Chow localization, the difference is a scalar times the diagonal, since $Y$ is irreducible. Pushing to the second factor, the stable-map contribution is zero by the fundamental class axiom. At cycle level, forgetting the first mark pulls back the one-point virtual class along the universal curve and the evaluation factors through that one-point space.

In the other term, only the top power $(H^{(1)})^f$ can contribute, since $\pi_*H^a=0$ for $a<f$. The first-factor coefficient of that power is $\prod_{j\in S^+}(d_{ji}-1)!$ and
$$
                \pi_*H^f=\prod_{j\in S^+} d_{ji}.
$$
For the last identity push $H^f\prod_{j\in S^+}(d_{ji}H+A_j)$ down the projective space. The product of the two coefficients is $C_i$, proving (14), also for $f=0$.

## A consequence for partial intersections

Let $V_J=\mathrm{im}(H^*(Y_J)\to H^*(Y))$ for every $J\subseteq S$. Use correspondences from the first factor to the second, so the diagonal acts as the identity on every parity. Then
$$
                (Z_i+C_i\,\mathrm{id})V_J\ \subset\ V_{J\cap S^0}.     \tag{15}
$$
Here and below a cycle in an operator expression denotes its action on cohomology.

Indeed the first term of (14) acts by sums of operators of the form
$$
     v\longmapsto H^b\pi^*\big(\eta\cup\pi_*(H^a v)\big)
$$
where $\eta$ is polynomial in the base hyperplanes. This follows from the diagonal push-pull formula for the smooth base, or the Künneth decomposition of its diagonal. For $v=\gamma|_Y$ with $\gamma\in H^*(Y_J)$, the base pushforward is a restriction from $B_J$, where $Y_{J\cap S^0}=\mathbb P^{K_i-1}\times B_J$. To see it put $Y'=Y_{J\cup S^0}$. Its square over $B\hookrightarrow B_J$ with $Y_J\to B_J$ is Cartesian and transverse, since all partial cuts are smooth of the expected dimensions. Projection from $Y'$ and base change give
$$
 \pi_*(H^a v)=
 \left[(Y_J\to B_J)_*
       \left(H^a\gamma\prod_{j\in S^+\setminus J}(d_{ji}H+A_j)\right)\right]\big|_B .
$$
The product accounts for the remaining equations cutting $Y$ in $Y'$. This proves (15). For a linear row in direction $i$, the middle product for that row in (14) is empty. Even in that case the correction on the diagonal matters.
