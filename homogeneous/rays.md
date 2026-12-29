# Recovering the marked lines at two opposite rays

Use the [Lie algebra and frames](lie.md). The calculation is [recover.py](recover.py). We first reason in the cohomology representation where the auxiliary Hermitian adjoint is available. We only need rational equations in the reference representation to implement the argument.

## Real decay rates from the principal orbit

Let $T>0$ be the spectral radius of $A$. We use the simple eigenvalue $T$ and the fastest-decaying solution $s_{\mathcal O}$ on the positive $t$ axis. These follow from Property $\mathcal O$ on flag varieties and [Chow, Theorem 1.3 and Proposition 7.3](https://arxiv.org/pdf/2501.13221v3), with the normalization of [GGI §3](https://arxiv.org/pdf/1404.6407v4). Equivalently, $e^{tT}s_{\mathcal O}$ has at most polynomial growth there. Since $T$ is strictly rightmost, this characterizes a single line by the sectorial basis.

Put $P_0$ equal to the Hermitian orthogonal projection onto that simple eigenspace in $V$ and $P_j=D^jP_0D^{-j}$. This is the projection for eigenvalue $T\omega^{-j}$. Let $h_j$ be the trace projection of $P_j$ to $\mathfrak g$. Then $h_j$ is Hermitian, belongs to $\mathfrak h$ since $[A,P_j]=0$, and equals $D^j h_0D^{-j}$. Indeed trace projection commutes with conjugation by any normalizer. Consequently
$$
      U=\sum_{j=0}^{r-1}\omega^{-j}h_j\in\mathfrak h_1,
             \qquad U=cA,\qquad
      c=\frac{rT}{\operatorname{tr}(AA^\dagger)}>0.                  \tag{1}
$$
The middle equality uses the one-dimensional residue-one part. The last follows by pairing with $A^\dagger\in\mathfrak g$ and using $\operatorname{tr}(P_j A^\dagger)=T\omega^j$. Thus, for each ray $\arg t=\theta$,
$$
 B_\theta=\sum_{j=0}^{r-1}\cos(\theta-aj)h_j
          =\tfrac c2(e^{i\theta}A+e^{-i\theta}A^\dagger).             \tag{2}
$$
Its larger eigenvalues correspond to faster decay.

Fix $\delta=13/100$ and the main sectorial matrix $F_*$ at $z$ phase $\delta$, centered at $-\delta$ in $t$. Use both interior rays $\theta_\pm=-\delta\pm\pi/2$. For algebraic eigenvalues $u\ne v$, the heights $\operatorname{Im}(e^{-i\delta}u)$ and $\operatorname{Im}(e^{-i\delta}v)$ differ. Equality would give $e^{2i\delta}=(u-v)/\overline{(u-v)}$ algebraic, impossible by Lindemann–Weierstrass. This also verifies admissibility in advance of the interval test. Thus for either ray the zero eigenspace of $\operatorname{ad} B_\theta$ on $\mathfrak g$ is exactly $\mathfrak h$.

## The stabilizers

Write $m=r/2$ and $v_j=L^j[\mathcal O]$ in $K$. For $\theta_+$ use $j=0,\ldots,m-1$, for $\theta_-$ use $j=-m,\ldots,-1$. In either case these are exactly the integers with $|\theta-aj|<\pi/2$. Use the following lines in $K$ and $K^*$ for every such $j$.
$$
             \mathbb C v_j,\qquad \mathbb C b_{j+m},\qquad
             b_{j+m}=\chi(v_{j+m},-).                                \tag{3}
$$
We explain them in a **separate auxiliary sector** for each ray. Take a sectorial matrix $F_s$ centered arbitrarily close to $\theta$, moving to an admissible center as needed. It contains $\theta$ and all the indicated $aj$ strictly in its sector. All arguments here are lifts on the logarithmic cover.

Under $R_s$ the column $v_j$ maps to the $P_j$ line. Indeed on the ray $aj$ its flat section is the rotation of the principal one, and this eigenvalue is uniquely fastest there. The row $b_{j+m}R_s^{-1}$ is supported on the $P_{j+m}$ line. For this, use [GGI (3.4.4) and Lemma 3.4.6](https://arxiv.org/pdf/1404.6407v4) in the form
$$
                  \chi(v,w)=J(s_v(e^{\pi i}t),s_w(t)).
$$
The half-turn has positive sign in $t$, hence negative in $z$. On $\arg t=aj$, the first section for $v_{j+m}$ is fastest on its own rotated ray. Its size is $O(e^{-T|t|})$. Pairing with $F_s(t)$ on an $A$ eigenline gives a quantity tending to zero unless $\operatorname{Re}(e^{iaj}u)=-T$. Only $u=-T\omega^{-j}$ survives. The pairing is constant and the row is nonzero by nondegeneracy. In particular this argument only uses $F_s$ on the unrotated input ray. It does not require a single sector covering all $r$ directions.

Let $\mathfrak p$ be the subalgebra of $B^{-1}\mathfrak g B$ preserving all the lines (3), with row preservation interpreted by right multiplication. For a column use $Xv_j=\lambda_j(X)v_j$. For a row use $b_{j+m}X=\lambda_{j+m}(X)b_{j+m}$, with no minus sign. These give one functional for each residue modulo $r$. Transport to $\mathfrak g$ by $R_s$ and keep the same notation. The stabilizer now contains $\mathfrak h$, and for $X\in\mathfrak p$
$$
                    \lambda_i(X)=\operatorname{tr}(P_i X)
                                 =\operatorname{tr}(h_i X).
$$

## Why arbitrary trace lifts suffice

The transported $\mathfrak p$ is stable under $\operatorname{ad}B_\theta$, since $B_\theta\in\mathfrak h$. Suppose $[B_\theta,X]=\beta X$ with $X\ne0$ in this stabilizer and $\beta<0$. Then $X$ has zero diagonal in the joint orthonormal weight basis. For a unit vector $e_i$ in the $P_i$ line, we have $Xe_i=0$ at every selected column and $X^\dagger e_i=0$ at every selected row. By cyclic invariance of trace,
$$
\begin{aligned}
 \beta\operatorname{tr}(XX^\dagger)
    &=\operatorname{tr}(B_\theta[X,X^\dagger])\\
    &=\sum_i\cos(\theta-ai)
             \big(\|X^\dagger e_i\|^2-\|Xe_i\|^2\big)\ \ge 0.
\end{aligned}
$$
For the second equality $[X,X^\dagger]\in\mathfrak g$ permits replacing $h_i$ by $P_i$. The cosine is positive at the columns and negative at the rows. This is a contradiction.

It follows that $\mathfrak p=\mathfrak h\oplus\mathfrak n$ with $\mathfrak n$ strictly raising the real decay rate, including **no entries within tied blocks**. In the trace pairing $\mathfrak n$ is the radical of the restriction to $\mathfrak p$, because $\mathfrak h$ is adjoint-closed and all terms containing a strictly raising factor have zero trace. Solve, back in the rational model,
$$
         Y_i\in\mathfrak p,\qquad
         \operatorname{tr}(Y_i X)=\lambda_i(X)
                     \quad\text{for every }X\in\mathfrak p.           \tag{4}
$$
The solutions exist over $\mathbb C$ since $h_i$ works in the auxiliary sector. Hence they exist over $\mathbb Q$. Every solution in the auxiliary sector is $h_i$ plus a strictly raising matrix. The computation uses coordinates conjugated by $B$, then conjugates back. The two stabilizer dimensions are both 19 in type $E_6$ and both 33 in type $E_7$. Their trace ranks are 6 and 7 respectively.

## Taking intersections

The constant transition $F_*^{-1}F_s$ is the identity plus a strictly raising matrix for this same ray. Indeed the two fundamental solutions have the same leading identity after removing $e^{-tA}$ there. For an input of value $u$ a nonzero transition to a slower component would grow after removing $e^{-tu}$. This can also be seen entrywise by stripping off the factors tending to the identity, as in [the normalization proof](lie.md). At equal rates the transition block is the identity. Hence the description of $Y_i$ survives in the main sector under $R_*$, with identical $h_i$ for both rays.

For each ray compute the eigenvectors of
$$
                          Y=\sum_{i=0}^{r-1}3^iY_i .
$$
In each of the six calculations the characteristic polynomial has $N$ distinct rational roots. Thus the diagonal values of $\sum 3^i h_i$ separate even the primitive lines at zero. Label the eigenvectors by increasing root. In main sector coordinates any one of them is a nonzero multiple of its corresponding primitive vector plus strictly faster terms. This follows by triangular substitution in increasing order of decay rate. Consequently the diagonal entries of **each** $Y_i$ in this eigenbasis are its corresponding joint weights $m_i$, whether or not the lifts commute. They agree on the two rays and the program checks this.

By (1), $\sum_i\omega^{-i}m_i=cu$ on a line of Euler value $u$. Reduce the polynomial with coefficients $m_i$ modulo the $r$th cyclotomic polynomial, and evaluate the remainder at $\omega^{-1}$. The calculation orders the heights $\operatorname{Im}(e^{-i\delta}cu)$ decreasingly, with increasing auxiliary root within a tie. All strict comparisons are verified by ball arithmetic. Equalities, including all zeros, are certified by the remainders. This is the order of [GGI, Proposition 2.6.4](https://arxiv.org/pdf/1404.6407v4).

Let $P,M$ be the resulting ordered eigenvector matrices in the reference, from $\theta_+,\theta_-$ respectively. Since $\operatorname{Re}(e^{i\theta_\pm}u)=\mp\operatorname{Im}(e^{-i\delta}u)$, the columns of $P$ span the true **suffixes** and those of $M$ the true **prefixes**, including any partial block at zero. This last point uses both strict raising and the consistent individual weight labels. At position $j$ the suffix beginning there meets the prefix ending there in exactly the marked line.

The program finds the intersections by upper triangular column operations on $M$ to make $P^{-1}M$ lower triangular. Every pivot is checked. By [GGI, Proposition 2.6.4 and Lemma 3.4.6](https://arxiv.org/pdf/1404.6407v4), a normalized marked vector has Euler square one. This fixes the scale up to sign. The program checks rational square roots, integrality of the scaled coordinates, determinant of absolute value one, upper unitriangular Euler matrix and orthogonality in both directions inside each tie. These are outputs of the reconstruction. The [mutations](README.md#mutations) then give the categorical realization.
