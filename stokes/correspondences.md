# The correspondence algebra of the Stokes projectors

29 December 2026. Proposed result, for independent review. We give a constraint on [Iritani, Conjecture 2.13 and Problem 2.16](https://arxiv.org/pdf/2307.15938v1#page=9) and on [Sanda–Shamoto, Definition 5.2](https://arxiv.org/pdf/1705.05989v2#page=32).

## Statement

Let $X$ be a smooth complex projective Fano manifold, $f=\dim X$, and $V=H^\bullet(X,\mathbb C)$. At the small origin, choose any admissible phase and a lift. Write $\Pi_u$ for the projector on the space of constant framing vectors to the **entire** Stokes summand with exponential $e^{-u/z}$ along the sum of the other summands. Use the calibration of [Sanda–Shamoto, Definition 3.5](https://arxiv.org/pdf/1705.05989v2#page=20). In particular $\Pi_u$ is defined before dividing the framing vector by the Gamma class. Use
$$
 D|_{H^j}=(\sqrt{2\pi i})^j,\qquad
 B=\widehat\Gamma_X\cup,\qquad
 P_u=D^{-1} B^{-1}\Pi_u B D.
$$
Thus $P_u$ acts on **ordinary** Chern character coordinates in [Iritani (1.6)](https://arxiv.org/pdf/2307.15938v1#page=3). Since the operators preserve parity, the choice of square root has no effect.

Let $\mathcal C_\mathbb Q\subset\operatorname{End}(H^\bullet(X,\mathbb Q))$ be the image of all rational algebraic correspondences on $X\times X$, allowing all codimensions. For a cycle $Z$ of codimension $f+j$ its action is
$$
          v\longmapsto (p_2)_*(p_1^*v\cup\operatorname{cl}(Z)).
$$
This shifts degree by $2j$. It is a unital graded algebra by the diagonal and convolution. Write $\mathcal C=\mathcal C_\mathbb Q\otimes\mathbb C$.

**Proposed theorem.** Both $\Pi_u$ and $P_u$ belong to $\mathcal C$. The same conclusion holds on the even part alone using the image of the correspondence algebra there. More generally one may work at any point of exponential type for which the Euler multiplication and calibrated series are in this algebra. This includes convergent algebraic bulk insertions on the large-radius branch whenever exponential type holds there.

**Consequences.** The following tests are equivalent for the chosen cohomology space.

1. Every corrected summand is defined over $\mathbb Q$.
2. Every $P_u$ is rational.
3. Every $P_u$ is induced by a rational algebraic correspondence.
4. There are classes of rational algebraic $K$-kernels on $X\times X$ whose actions on ordinary Chern character coordinates are the $P_u$.

The resulting operators give a decomposition by orthogonal idempotents **for composition in the cohomological image**. This makes no claim of idempotence modulo rational equivalence, existence of actual idempotent functors, or integral splitting. The [lattice tests](lattice.md) address the last distinction. No Hodge or Tate conjecture is assumed in this theorem.

## Proof

Write $t=1/z$, $A=c_1(X)\star_0$, $\rho=c_1(X)\cup$, $\mu|_{H^j}=(j-f)/2$. Let
$$
           Y(t)=S(1/t)t^\mu t^{-\rho},\qquad
           Y'=(-A+\mu/t)Y .
$$
A common scalar in the framing has no effect on the projectors. Each quantum contribution to $A$ is algebraic by evaluation of the virtual cycle with the divisor insertion. The same applies to the coefficients of $S$, now using two evaluations and a cotangent-line insertion, by [Iritani (1.5)](https://arxiv.org/pdf/2307.15938v1#page=3). In both cases the dual basis just implements Poincaré pushforward. In each Novikov degree the contributions split by codimension. In particular $A,\rho,S(1/t)$ belong to $\mathcal C$ wherever the series are initially convergent, since this is a closed linear subspace of a finite-dimensional space. At an algebraic bulk parameter the same argument uses insertions in the complex span of algebraic cycles, and the divisor exponential is also in $\mathcal C$. Along continuations inside that parameter space the same inclusions hold by linear equations. In the argument below the dimension grading enters only through
$$
               [\mu,C]=jC\quad(C\in\mathcal C_j)
$$
for homogeneous operators of degree shift $2j$. In particular one need not know whether $\mu$ itself is algebraic.

### A matrix connection

Consider on $\operatorname{End}V$ the equation
$$
                   F'=-AF+\frac{[\mu,F]}t .                    \tag{1}
$$
It preserves the constant subbundle $\mathcal C$ by the preceding observations. The solution
$$
 F(t)=Y(t)t^{-\mu}
      = S(1/t)\exp(-t\rho\log t)
$$
belongs to $\mathcal C$ by $[\mu,\rho]=\rho$ and continuation. It is invertible at every nonzero point of the cover and its inverse is in $\mathcal C$ by Cayley–Hamilton. The right factor $t^{-\mu}$ is essential here. A direct algebraicity assertion for $Y$ would already involve the separate cohomological degree projectors.

In a homogeneous basis, (1) is the direct sum over columns of the original connection tensored with regular singular rank-one systems. A column indexed by a vector of grading eigenvalue $b$ has the additional scalar solution $t^{-b}$. At the small point exponential type is available by [Chen, Theorem 1.3](https://arxiv.org/pdf/2409.03922v2#page=2), taking the symplectic class $c_1(X)$. Equation (1) therefore has the same exponential labels. Its projectors on a good sector apply the original projectors separately on every column, with the rank-one factor unchanged. Indeed scalar powers have moderate growth with moderate inverses on the sector, and the characterization by growth on the full sector in [Sanda–Shamoto, Lemma 3.6](https://arxiv.org/pdf/1705.05989v2#page=20) is unchanged by such a factor.

We justify restriction to the subbundle, including at collisions. Formally a differential submodule of a direct sum of distinct exponential twists of regular singular modules is a sum of submodules of those twists. For two twists, any failure of splitting would give a nonzero common subquotient by projecting the submodule and dividing by its intersections with the summands. After removing a common twist this would give an isomorphism between a regular singular module and one twisted by a nonconstant exponential. This is impossible by comparing lowest orders in the differential equation of the isomorphism in logarithmic lattices. The exponential contributes a nonzero scalar times $z^{-1}$ in the $z\partial_z$ equation. Subquotients of regular singular modules remain regular singular by intersection with and projection of a logarithmic lattice. For several twists, apply the same argument one summand at a time, using finite length over the differential field to exclude any common simple constituent. Thus the restricted connection on $\mathcal C$ also has unramified exponential type with a subset of the labels.

The inclusion now induces a morphism of Stokes-filtered local systems by [Sanda–Shamoto, §2.7 and Theorem 2.43](https://arxiv.org/pdf/1705.05989v2). On a good sector such a morphism is graded for the canonical splittings by their Proposition 2.2(2). In particular each projected piece of the solution $F$ in (1) has values in $\mathcal C$. The column description identifies it exactly as
$$
                          F_u(t)=Y(t)\Pi_u t^{-\mu}.
$$
Continue both solutions to $t=1$ with logarithm zero along the prescribed lift. Then
$$
                        \Pi_u=F(1)^{-1} F_u(1)\in\mathcal C .
$$
Equivalently one could evaluate anywhere and conjugate back by a grading power, since conjugation by that power preserves each homogeneous summand.

Finally $B$ and $B^{-1}$ are cup products by complex combinations of tangent Chern monomials, hence actions of diagonal correspondences. Conjugation by $D$ scales a homogeneous operator by a power of $2\pi i$. This proves the theorem. The proof works verbatim for the graded unital algebra generated just by the homogeneous operators used for $A,\rho,S$ and the tangent Chern multiplications, with the complex coefficients in $A$ or $S$ separated from the rational generators.

### Rationality and kernels

The summands are in direct sum, so rationality of all their images is equivalent to rationality of the projection operators. A rational operator in the complexification of a rational subspace belongs to the rational subspace, by extending a rational basis. This proves the third condition. For the fourth, choose a representing rational cycle $Z_u$ and take the algebraic $K$-class with
$$
             \operatorname{ch}(K_u)=Z_u\cdot p_1^*\operatorname{td}(TX)^{-1}
                     \quad\text{in }\operatorname{CH}^\bullet(X\times X)_\mathbb Q .
$$
This uses rational Riemann–Roch on the smooth product, see [Stacks, §42.57](https://stacks.math.columbia.edu/tag/0FEV). The ordinary character action of a kernel is the push-pull with $\operatorname{ch}(K_u)p_1^*\operatorname{td}(TX)$ by Riemann–Roch, so it gives exactly the desired operator. The converse follows by the same formula. If only the even part is tested, the statement concerns actions on that part, with no condition on the chosen lifts on odd cohomology.

In particular $P_u$ preserves the subspace spanned by algebraic cycle classes, even before rationality is known. For a simple eigenvalue at the small point, its entire asymptotic line lies in that complex span. Indeed the algebraic span is invariant under $A,\mu,\rho,S$, and the generalized factor of a simple eigenvalue contains a nonzero vector there, the spectral projection of the unit. To see nonvanishing, decompose the small unital commutative even algebra into the primary ideals for multiplication by $c_1$ and project its identity. An odd simple eigenline alone is impossible since any nonzero odd factor requires its even identity as well. The restricted connection has that exponential factor with multiplicity one by the formal leading matrix decomposition, as in [Sanda–Shamoto, Corollary 3.3](https://arxiv.org/pdf/1705.05989v2). Functorial splitting of the inclusion and invertibility of the restricted calibration give the asserted line. This argument does not require all eigenvalues to be simple.
