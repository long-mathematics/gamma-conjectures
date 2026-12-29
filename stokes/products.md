# Integral descent through products, including collisions

29 December 2026. Proposed result for [Iritani, Conjecture 2.13](https://arxiv.org/pdf/2307.15938v1#page=9). Independent review is outstanding.

Let $X,Y$ be smooth projective Fano manifolds. Use the small origins, or more generally convergent points of exponential type in the two factors at which the product is taken on the pure locus
$$
                  \tau=p_X^*\tau_X+p_Y^*\tau_Y
$$
with compatible calibration paths. Use even parameters. For the more general statement suppose the full cohomology connections used below converge there and have exponential type. At the small origins [Chen, Theorem 1.3](https://arxiv.org/pdf/2409.03922v2#page=2) supplies exponential type. Write $K_X^a=K^a_{\rm top}(X)/\mathrm{tors}$ for $a=0,1$ and similarly for $Y$. On the odd part use the splitting under the extended framing of [Iritani, Remark 1.2](https://arxiv.org/pdf/2307.15938v1#page=4).

**Proposed theorem.** The integral Stokes decomposition on $K^0_{X\times Y}$ exists if and only if the integral decompositions on $K^0_X$ and $K^0_Y$ exist and, when both odd groups have positive rank, those on $K^1_X$ and $K^1_Y$ exist too. In particular multiplication by a projective space preserves and reflects Conjecture 2.13. The test works even if several pairs of values give the same sum. It applies unchanged to rational splittings.

For the statement in both parities together, the product satisfies it if and only if each factor does. There is no claim here of categorical cancellation.

## Tensor formula

The quantum connection on the pure locus is the tensor product with our grading $\mu|_{H^j}=(j-\dim X)/2$. See [Gyenge, Theorem 4.14(i) and Corollary 4.15](https://arxiv.org/pdf/2509.07407v2). His grading $(j-2)/2$ instead adds a regular rank-one twist. In our grading dimensions add, so that extra term disappears. One can also use [Behrend's product formula](https://arxiv.org/abs/alg-geom/9710014v1) directly. For multiplication by a class pulled back from one factor, its other insertion is the unit. In each term with additional pure markings, forget the markings carrying a unit on each factor using the flat-unit rule. Keep the three distinguished markings. The joint forgetful map to the product of the two smaller marked-curve spaces has degree one, since the three distinguished markings fix the common coordinate on the smooth rational curve. The factor with the distinguished unit gives just the pairing, with no other positive terms by the fundamental-class axiom. Thus the multiplication in a pulled-back direction acts on that factor alone, also on odd inputs with the ordinary Künneth signs. The Euler field acts by the sum. The product fundamental solution along this locus is the tensor of the calibrated ones by the large-radius normalization and parallel transport. The two Gamma classes multiply.

Fix a lifted phase generic for the full product and both factors. For either parity of the factors write $P_u,Q_v$ for the projectors on the corresponding complexified $K$ groups, using only nonzero ranks. A label of one parity need not appear in the other. On the product sector the tensor of two solutions from $u,v$ has moderate growth after removing $e^{-(u+v)/z}$. Take a common sector of opening greater than $\pi$ by shrinking the extra angle. By [Sanda–Shamoto, Lemma 3.6](https://arxiv.org/pdf/1705.05989v2#page=20) or uniqueness of the analytic splitting, these tensors belong to the summand for $u+v$. They exhaust the space by dimension and the direct sum in each factor. Thus on a fixed parity pair $(a,b)$ the projector at $w$ is exactly
$$
                     R_w=\sum_{u+v=w} P_u\otimes Q_v.                \tag{1}
$$
The common generic phase suffices by phase independence in the [lattice argument](lattice.md). For the odd version the common scalar $-i$ in the pairing cancels in the block projection calculation.

The external product identifies the free lattice of each parity with the direct sum of the corresponding tensor lattices. Here is an index check avoiding any assumption of torsion-free integral cohomology. Rationally the assertion follows from the Chern character and ordinary Künneth. On each free factor the index pairing is unimodular by complex $K$-orientation, Poincaré duality and the universal coefficient theorem, in odd as well as even degree. The two parity pairs of a fixed output parity are mutually orthogonal since opposite parities have zero index on a complex manifold. On each pair the form is the tensor of the two index forms up to a fixed sign by multiplicativity, including the graded interchange in odd degrees. The determinant on the external product sublattice thus has absolute value one. Its full rank forces index one. In particular no finite-index enlargement can hide a denominator in (1).

## Separating the projectors

Work in any one parity pair where both ranks are positive. Suppose every $R_w$ is integral. Take a real linear functional on $\mathbb C$ having a unique maximum on each of the two finite sets of values, say at $u_0,v_0$. Then
$$
                       R_{u_0+v_0}=P_{u_0}\otimes Q_{v_0}.
$$
This sum is attained just once by strict maximality. If the tensor of two nonzero idempotents is integral then each is integral. Indeed take the two partial traces. The traces of the two factors are their positive integral ranks, hence both factors are rational. Write one as $\lambda M$ with $M$ a primitive integer matrix and $\lambda$ rational. The relation $M^2=\lambda^{-1}M$ forces $\lambda^{-1}\in\mathbb Z$ since the entries of $M$ have gcd one. Apply this also to the other factor. The tensor of two primitive integer matrices is primitive, so integrality of the tensor forces both denominators to be units.

For every $u$, multiply $R_{u+v_0}$ by $I\otimes Q_{v_0}$. All terms except $P_u\otimes Q_{v_0}$ vanish. The same idempotent argument gives integrality of $P_u$. Interchanging the factors gives every $Q_v$. For the rational assertion the partial trace step alone suffices. Conversely if the factors are integral then (1) is integral. Apply this to $(0,0)$ and $(1,1)$ to get the theorem, and to the mixed pairs for total $K$-theory. Each even group contains the unit and is therefore nonzero.

For tame factors with all sums distinct and vanishing odd cohomology, an integral splitting gives primitive generators with Euler squares $\pm1$. Their external products have squares given by the products of the signs. Hence topological Gamma II on the product implies it on both factors **if one factor has a known positive generator**. Conversely topological Gamma II on both factors gives it on the product. This argument alone would not exclude simultaneous negative signs in a bare lattice problem.

## Categorical direction

At the small origin a solution of the categorical Sanda–Shamoto problem on each factor gives a solution on the product. In the two given decompositions take exterior products of the component categories, meaning their idempotent-complete triangulated hulls. Order by the sum of the two heights. For a later pair and an earlier one at least one factor goes backwards in its own semiorthogonal order. The Ext Künneth formula gives the required vanishing. Pairs with equal sums but different labels are orthogonal both ways by the same test. The products generate since the original decompositions generate each factor and all external products span the product derived category. For example external products of negative powers of ample line bundles include all negative powers of the exterior ample line, which generate on a smooth projective variety. The projection kernels are the exterior products of the factor projectors, as may be checked on external products by their projection triangles. Equivalently tensor the two filtrations of the diagonal and use any total order extending the coordinatewise order. Merge equal sums. Additivity of the cohomological maps and (1) give the required whole Stokes images. Choose the components themselves as frames.

For instance in $\mathbb P^1\times\mathbb P^1$ at zero the sums of $2,-2$ have multiplicities $1,2,1$. The middle projector alone combines two labels. The extreme projector and multiplication by the isolated factor projector recover the two original rank-one projectors integrally. The argument works without separating the two Novikov parameters.

## Finite tests

Run **python3 check.py** in this directory for the [recorded checks](check.log). The program constructs rational idempotents with controlled denominators, forms the merged sums, checks projection identities and recovers each factor using partial traces and one-sided products. All 1,875 examples have collisions. In the two larger patterns the extreme pair alone is integral in 576 cases per pattern where the full splitting fails. These are tests of the linear algebra, with no assertion that the synthetic systems are quantum connections.
