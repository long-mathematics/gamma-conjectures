# Geometric input and exact matrices

Use the simply connected group, the negative Borel and the maximal parabolic of omitted node $k$. Let $f$ be the dimension, $r$ the Fano index, $N$ the number of Schubert cells, $L$ the positive generator of the Picard group and $H$ multiplication by $c_1(L)$ in ordinary cohomology. We use complex codimensions. Let $A$ be quantum multiplication by $c_1(X)$ at one. The files [rootdata.py](rootdata.py) and [basis.py](basis.py) construct the matrices below. In the data files matrices are lists of columns. Each column is a dictionary of its nonzero entries with row numbers starting at one.

## Divisors

Use the Cartan matrix with entries $\langle\alpha_i^\vee,\alpha_j\rangle$. The horizontal chain in $E_n$ is $1,3,4,\dots,n$ with $2$ attached to $4$. In $F_4$ the first two simple roots are long. We store weights in fundamental coordinates. Generate the root and coroot pairs by starting with the simple pairs and applying the same reflection to both members. At the identity the tangent weights are the positive roots outside the Levi. Their sum is $r\omega_k$.

Index the minimal right representatives by $v=w\omega_k$. The stabilizer of $\omega_k$ is $W_P$. Starting from $\omega_k$ reflect on the left at a positive simple pairing, which raises coset length by one. Indeed this pairing tests the sign of $w^{-1}\alpha_i$ outside the Levi. At zero the coset does not change. If the coset changes, the reflection stays minimal since the only positive root made negative by $s_i$ is $\alpha_i$. The same argument identifies left descents by negative pairings. The enumeration takes increasing length and then lexicographically least reduced word, a refinement of Bruhat order. Write $h_w=\ell(w)$, $\mu_{ww}=h_w-f/2$. The Poincaré form $J$ pairs the cosets $wW_P$ and $w_0wW_P$.

For each positive non-Levi root $\alpha$ put $d=\langle\alpha^\vee,\omega_k\rangle$. The other endpoint of this edge has label $w\omega_k-dw\alpha$. By [Buch and Mihalcea, Theorem 8.1](https://arxiv.org/pdf/1303.6013v1#page=22) the entry in $A$ from the first to the second gets $rd$ if the length change is $1$ or $1-rd$, and zero otherwise. For $H$ add $d$ only at length change one. In the minuscule cases $d=1$ and we write $A=r(H+Q)$. Thus $Q$ has degree $1-r$. The code checks adjointness for $J$.

## The projected classes

The [dual Schubert construction](schubert.md) gives a second input basis with the same triangular projection and a computation that avoids enumerating the weights.


Write $\lambda_w=\sum_{s_iw<w}\omega_i$ and $\epsilon_w=w^{-1}\lambda_w$. Before projection use the virtual bundle with character
$$
                    T_w=P(-\epsilon_w)^* .
$$
Here we use [Samokhin and van der Kallen v5](https://arxiv.org/pdf/2407.13653v5) (SVK). For the dual character start with the dominant weight $-w_0\lambda_w$. Apply Demazure induction along a shortest word sending this weight to $-\epsilon_w$, with the rightmost operator acting first. This follows from [SVK Definitions 3.1–3.2 and Lemma 3.3](https://arxiv.org/pdf/2407.13653v5#page=18) and the rank-one Euler formula
$$
           D_i p=\frac{p-e^{-\alpha_i}s_i p}{1-e^{-\alpha_i}}.
$$
Equivalently use the word for $w^{-1}w_0$, omitting any right stabilizer of the dominant weight. In particular the opposition involution in $E_6$ is retained. The program moves $-\epsilon_w$ to the chamber by successively reflecting a negative coordinate and then applies the induction operators in reverse sequence. On $e^\nu$, with $a=\langle\alpha_i^\vee,\nu\rangle$, take the shifts by $-l\alpha_i$ for $0\le l\le a$ if $a\ge0$. For $a<0$ subtract those for $a+1\le l\le-1$. Finally negate weights to dualize. Each output is checked for Levi invariance. This also follows since the Levi nodes are left descents of $w^{-1}w_0$. A Levi invariant virtual character gives a virtual homogeneous bundle.

Here is the argument that the projection used in the calculation gives the required objects. On the full flag, triangle (25) and Lemma 10.3 of [SVK §10.2](https://arxiv.org/pdf/2407.13653v5#page=47) give
$$
                   T_w-X_w\in\sum_{v\prec w}R(G)X_v.
$$
Indeed the cone belongs to the strictly earlier hull. Its consecutive components have $K$ groups $R(G)X_v$ by the semiorthogonal decomposition of [Theorem 12.5](https://arxiv.org/pdf/2407.13653v5#page=52). This accounts for closure under summands. Forget equivariance. For a minimal representative, $T_w$ descends by the Levi check. Pullback of the quotient reference objects gives exactly the retained full flag objects by [Theorem 14.7](https://arxiv.org/pdf/2407.13653v5#page=56). Pullback is split by derived pushforward by the structure sheaf cohomology of the flag fiber. The ordinary classes on the quotient have the retained objects as a basis by [Theorem 14.5](https://arxiv.org/pdf/2407.13653v5#page=56), in **reverse** enumeration for exceptional order. Thus expansion in the full flag basis has zero entries at discarded indices. The same unit triangular comparison holds in the quotient.

Consequently to recover $X_w$ subtract earlier columns from $T_w$ until all pairings with the earlier columns in the first entry vanish. This determines the result uniquely since the preceding restricted form is invertible. Reverse the columns at the end. The first label before reversal gives $T_e=X_e=\mathcal O$. Thus the last coordinate in the ordered reference is the structure sheaf.

## Computing the frame

Use the cocharacter $\tau=2\rho^\vee$, the sum of all positive coroots. In particular $\alpha_i(\tau)=2$. For a reduced expression $w=s_{i_1}\cdots s_{i_p}$ define $\beta_j=s_{i_1}\cdots s_{i_{j-1}}\alpha_{i_j}$. The restriction matrix $E_{w,v}$ is the sum over reduced subwords for $v$ of the products of $-\beta_j(\tau)$ at the chosen positions. This follows by expanding the simple reflections as $1-\alpha_i\partial_i$ for the ordinary divided differences $\partial_i=(1-s_i)/\alpha_i$. In moving coefficients past the prefixes, their transforms are the corresponding prefix actions. More explicitly, expand by the last letter, writing $w=w'-(w'\alpha_{i_p})w'\partial_{i_p}$. The divided differences satisfy the nil-Coxeter relations by the projective-line push-pull formula, so only reduced subwords survive. This is the equivariant basis dual to the functionals given by evaluating $\partial_v$ at $\tau$. After forgetting equivariance, a divided difference removes a right descent of a Schubert class by the flag projection formula, so the same-degree coefficients give the ordinary Schubert coordinates. The reversed subword scan can discard nonminimal suffixes because every suffix of a minimal representative is minimal.

For clarity one can apply this argument first to a homogeneous Levi-invariant polynomial $p$ of degree $d$. Its restriction vector is $((w p)(\tau))_w$. Every nonminimal divided difference has a reduced word ending in a Levi letter, which kills $p$. Inversion by $E^{-1}$ therefore gives the specialized coefficients, and precisely rows $h_v=d$ survive ordinary specialization. The same rule for multiplication on a degree-$b$ input retains the degree-$b+d$ output. It also works for an arbitrary homogeneous Schubert combination by lifting it with the indicated columns of $E$, since all changes of lift vanish upon ordinary specialization.

The reference data store $C_{wj}=h_w!\operatorname{ch}_{h_w}(X_j)_w$. Weight moments along the fixed-point cocharacters and inversion by $E$ give these integers. The ordinary Euler matrix $G$ and line twist matrix $L$ in the reference are computed by Hirzebruch–Riemann–Roch and the exponential of $H$. The exact routines [in the rank-seven calculation](../rank-seven/reference.py) use the tangent weights of this root system. We check $L^\mathsf{T}GL=G$, $(-1)^f GL^{-r}=G^\mathsf{T}$, and the action of $L$ on the Chern characters. The separate [localization calculation](euler.py) evaluates the Euler pairings by the Weyl character formula at $t=1+x$ and performs triangular elimination by direct column operations. See [the verification note](audit.md).
