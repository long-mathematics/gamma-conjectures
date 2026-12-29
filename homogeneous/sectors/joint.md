# Recovering integral columns at the same eigenvalue

A proposed method for [the sector comparison](README.md), retaining the nearby integrality hypothesis there. It applies in particular to the maximal isotropic Grassmannian $B_6/P_6$. The code is [joint.py](../joint.py).

## The invariant of an outgoing block

Suppose the analytic quantum product is semisimple at the parameter under consideration. The Euler eigenvalues may coincide. Fix an admissible phase for the distinct values. In the eigenspace for a value $u$ of multiplicity $l$ write $\Psi$ for the normalized primitive idempotents in a choice of order and signs, and let $J$ be the Poincaré pairing. Assume the outgoing calibrated indices in the Gamma frame are integral, with matrix $U$ in an integral reference and with Euler matrix $G$ on that reference. We have
$$
        \Psi^t J\Psi=I_l,\qquad U^t G U=I_l .
$$
Indeed [GGI, Lemma 2.4.4, Proposition 2.5.1, Lemma 2.5.4 and Corollary 2.6.6](https://arxiv.org/pdf/1404.6407v4#page=11) apply also at a coincidence of canonical coordinates. The asymptotic fundamental matrix is holomorphic locally with the idempotent markings. Orthogonality within the group follows from the two Stokes orders at equal value. Equivalently change the order within that group when using triangularity. Integrality follows from the same calibrated comparison nearby under the stated hypothesis, since ordered columns continue and have discrete values in the fixed lattice.

Take **any** matrix $V$ of $l$ independent columns spanning this eigenspace, and compute their images $Y$ by the same outgoing prescription, extended linearly. The symmetric tensor in reference coordinates
$$
             M=Y (V^t J V)^{-1} Y^t                               \tag{1}
$$
is exactly $U U^t$. All transposes are ordinary transposes. To see this write $V=\Psi R$ so $Y=UR$, and cancel $R(R^tR)^{-1}R^t=I$. Thus the matrix to isolate is integral even if individual columns of $Y$ are not.

The lattice image of $M$ equals the lattice span of $U$, because $U^t$ has integral right inverse $G U$. In any integral basis of that image the restriction of the Euler pairing is thus isometric to the ordinary dot product. Its shortest nonzero vectors are exactly the desired columns up to signs. Alternatively **any** factorization $M=H H^t$ into $l$ integral columns with $H^tGH=I_l$ determines the same list up to a signed permutation. The image equality applies twice and integral orthogonal matrices are signed permutations. For $l=2$, take the nonzero rows in a row Hermite form of $M$ and transpose. Gauss reduction on the induced symmetric binary form yields such a factorization. All identities are checked directly.

This removes the need to separate individual idempotents analytically at a nonzero repeated value. It only determines their unordered set of indices. That is sufficient because equal-value indices are mutually Euler orthogonal. Permuting adjacent such objects by mutations has exactly the desired effect on their classes.

## The test on $B_6/P_6$

The variety is minuscule, so [Chaput–Manivel–Perrin, Corollary 1.2](https://arxiv.org/pdf/0710.1224v1#page=2) gives semisimplicity at $q=1$. Its rank is 64, its index is 12 and its dimension is 21. For $A=c_1\star$ the [quantum Chevalley calculation](../rootdata.py) gives characteristic polynomial $x^4 P(x^{12})$, with
$$
 P(y)=(y-2282521714753536)(y+35664401793024)^2
       (y^2-96365213644750848 y+1271949555254253506135064576).
$$
Use the same sector center $0.11$ and phase $0.13$ as in the other comparisons. The four exterior groups in the sector have multiplicities $2,1,1,1$. The exact check on the residue-zero operator $B=A^{12}|_{V_0}$ uses its characteristic polynomial $yP(y)$ and $B Q(B)=0$, where $Q$ is the monic squarefree part of $P$. For a simple value $u$ use $(Q/(y-u^{12}))(B)B1$ in this residue. At the double value use the two-dimensional rational kernel of $B+35664401793024$. Successive applications of $A/u$ fill in all other residues. The other sectors are rotations. The zero space uses the separate integral kernels in each residue. Invertibility is checked in complex balls.

Use the [integrated transport](../../rank-seven/transport.md) in these spectral coordinates. Write $C$ for the grading operator $\mu$ in the spectral frame. On the diagonal block for $u$ one has $C_{uu}=0$, by GGI Lemma 2.4.4 and a change of basis. Thus in the first Taylor step all coordinates over $u$ can be omitted together and then restored by
$$
           (X_j)_u=-(C X_j)_u/j\quad (j\ge1).
$$
The right hand side uses only the already computed complementary coordinates. This follows by equating coefficients in $(\lambda-A)B'=(b-\mu)B$ after factoring out $(\lambda-u)^b/b!$, $b=11$. The leading vector is the chosen column of $V$.

In [the replay](../joint.py) the working precision is 1120 bits, with 650 terms after the constant on each step. The distinct projected heights differ by more than $0.204$, the nonzero radii are below 50, and $\|C\|_\infty<104$. Travel first by $120e^{0.13 i}$, then straight to $384e^{0.13 i}$. For every regular denominator, the step divided by the denominator has modulus below $0.37$. For subsequent coefficients after the truncation the contraction factor is below $0.37(1+104/650)<1/2$. In the singular first step this estimate holds for complementary coordinates. The restored coordinates have maximum norm at most $104/j$ times that complementary norm. The last coefficient thus bounds the omitted tail in each coordinate, as used in the interval inflation. The code carries the Poincaré Gram matrix through (1) after endpoint calibration. A unit test on an integral matrix alone would not identify the analytic block. The isolating intervals and the integrality hypothesis are both required.
