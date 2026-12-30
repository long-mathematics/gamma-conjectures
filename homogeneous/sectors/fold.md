# Double eigenvalues and a diagram involution

29 December 2026. A proposed extension of the [sector comparison](README.md). The same numerical Gamma II input is required. The argument uses the action on the integral lattice, including its reduction modulo two.

## A lattice lemma

Let $T$ be an involution of a finite free abelian group $K$ permuting some basis. Write $d_-(M)$ for the minus multiplicity on $M_\mathbb Q$ and $b(M)$ for the rank of $T-I$ on $M/2M$ when $M$ is a stable direct summand. Then
$$
                    b(M)\le d_-(M),\qquad b(K)=d_-(K).
$$
The inequality follows by reduction of integer minors. Each two-cycle contributes one to each side of the equality and each fixed vector contributes zero. Hence in *any* integral direct sum decomposition into stable summands we have equality on every summand, by additivity.

Suppose one summand $M$ has rank two and an ordered semiorthonormal integral basis for a symmetric form preserved by $T$. Suppose $d_-(M)=1$. The basis is orthonormal. In it $T$ is an integer orthogonal matrix, thus a signed permutation. A diagonal signed permutation has $b(M)=0$ and is excluded. Consequently $T$ exchanges the two vectors up to a common sign. If $v_+,v_-$ are the two normalized complex eigenvectors of $T$ for that form, the basis, up to signs and order, is
$$
          (v_++v_-)/\sqrt2,\quad (v_+-v_-)/\sqrt2.             \tag{1}
$$
Indeed one can take the normalized sum and difference of the two basis vectors with the exchange sign incorporated. Each normalized eigenvector in its one-dimensional eigenspace is unique up to sign.

## Application at the small point

Use a diagram automorphism fixing the crossed node of $X=G/P$. Choose the representative preserving the pinning. It preserves the Schubert stratification as a set of strata, and therefore permutes the basis of structure sheaves of Schubert varieties of $K=K_0(X)$. The basis assertion also follows by the cellular filtration, since the leading cycles form the integral Schubert basis. The action on $K$ agrees with the one in Gamma framing by functoriality. It preserves $\chi$, commutes with the small connection at zero logarithm and with $\mu$, and preserves the Poincaré form $J$.

Assume the following properties of $A=c_1(X)\star$ at this point.

* On each parity space every nonzero value is simple. We allow a generalized zero space, keeping the whole group at zero together in the two filtrations.
* Every nonzero value in the minus space is also in the plus space.

On a nonzero eigenspace take the $J$-normalized eigenvectors in each parity present. Orthogonality of the parity spaces and self-adjointness of $A$ give a nonzero square on every such line. The compression of $\mu$ to that eigenspace is zero, by parity and skew-adjointness. Each parity separately gives the ordinary regular outgoing germ at a simple pole. In the coordinate $t=1/z$, the corresponding Laplace solution is
$$
                     e^{-tu}\big(\psi+O(t^{-1})\big)
$$
on a sector of opening strictly larger than $\pi$ centered at $-\delta$ if its outgoing ray at $\delta$ misses every other distinct pole. Indeed the integration direction can be varied by a small angle in either direction. This is the simple-pole construction of [the rank-six argument, §4](../../rank-six/main.tex) on the invariant subspace. Polynomial growth at infinity follows from the logarithmic bound on the coefficient. For any two solutions at the same $u$, compute the constant Euler pairing by pairing the first at $e^{\pi i}t$ with the second at $t$ using $J$, with $\arg t=-\delta-\pi/2$. Both rays are interior. The exponentials cancel, so taking the limit gives the leading $J$-pairing. In particular on the outgoing space of a double value, $\chi$ has identity matrix in the normalized parity basis.

Here is why the relevant *integral* lattice can be recovered without following the individual idempotents through the collision. Fix a phase separating all distinct small heights. Take the [two interior rays and cutoffs](../../stokes/README.md#two-opposite-orders) and a sufficiently close tame marking. The spans of the consecutive groups at the tame point are the intersections of the two opposite rate filtrations at the small point in constant framing coordinates. The transfer bound and the dimension estimate in that argument require only the separation between groups. In particular each such span is $T$-stable, since the two rate filtrations are. Each of the constructed small solutions is in the intersection for its value by its two ray bounds. By dimension they span that intersection for every nonzero value.

Apply the numerical Gamma II input to this tame basis. Its grouped sublattices give a direct sum of $K$. Each is the intersection of its complex span with $K$, hence stable. The Euler matrix on each ordered group is upper unitriangular. For a double value its symmetry, proved above, makes it the identity, and $d_-=1$. The lemma proves (1). For a single value the unique normalized vector gives the integral index up to sign. No assertion about the labeling of the central group is needed. In particular the kernel test on $A$ is not used to infer semisimplicity of the small quantum algebra.

## Rotation and ordering

At each of the finitely many seed phases $\delta-2\pi j/r$ the same argument applies at **one common** sufficiently close marking. A generic such marking makes those phases admissible. The line twist rotates the whole small group by the calibration identity in [the sector proposition](../../rank-six/main.tex) and commutes with $T$. Thus it carries the normalized single lines and the unordered pairs in (1) exactly to their counterparts, up to signs. Within a pair the two orders differ by a mutation of coefficient zero.

To use the two half-plane sweeps in that proposition, arrange the sector boundaries and middle line to miss the distinct nonzero small values and separate distinct heights there. All members of one limiting group stay in the same piece of the sweep at a sufficiently close marking. The exclusions of inactive forward intersections use only the strict angular memberships, the compact phase intervals and the separation from zero. They still hold for these clusters. Make the perturbation generic so crossings are simple. Crossings of members of the same group are internal. Apply the sweeps and their inverses at the tame marking, undo the preparatory rotations, and slide the central block as there. This gives the list of consecutive twists with any prescribed central cut. The choice of order in each seed pair can be made before the final slide. Even a cut inside a pair is permitted.

## Computation

[fold.py](../fold.py) constructs the maps $R_\pm$ to Schubert coordinates from fixed vectors and the integral sums and differences of exchanged vectors. It computes the two matrices by retaining one row per orbit included, and verifies $AR_\pm=R_\pm A_\pm$. The pairing on the reduced coordinates is $R_\pm^\mathsf T J R_\pm$, a weighted permutation matrix. In particular a difference can have a negative weight. The code uses these actual weights when computing the square.

For each sign it checks
$$
           \det(x-A_\pm)=x^{m_\pm}P_\pm(x^r)
$$
and checks the kernel dimension, squarefreeness, nonvanishing constant term and $P_-\mid P_+$. Exact divisibility and uniqueness in the angular sector justify identifying coincident values by a unique overlap of their isolating balls. For the [polynomial eigenvector construction](../../rank-seven/transport.md#diagonalization) replace the initial vector $1$ by the vector of successive powers of three in residue zero. Its choice is justified by the same checks of annihilation, nonzero norm and invertibility.

After the two separate continuations, restore the full Schubert coordinates, apply (1) and use the **full** calibrated frame for extraction. As a second check, each shared pole's pure plus vector has a coordinate at distance greater than $1/100$ from every integer. The program shows distance between $1/100$ and $51/100$ from one integer. Every other integer is at distance greater than $49/100$. This independently excludes diagonal signs in the lattice lemma under the same integrality hypothesis.

For $E_6/P_2$ the automorphism exchanges $1,6$ and $3,5$. The dimensions are 48 and 24, the kernels have dimensions 4 and 2 and the polynomial degrees are 4 and 2. Thus there are 22 double and 22 single nonzero values. In decreasing sector height, the first and third of the four distinct plus representatives have partners. In one-based reference coordinates 31 and 32 respectively, the real parts of their pure plus indices are between $0.70$ and $0.71$. After (1), the six seed columns in the file are determined up to the allowed choices. The central orbit test and the mutation comparison are in [the tables](README.md).

For $E_6/P_4$ the same exchanges as for $E_6/P_2$ give dimensions 408 and 312. The kernel dimensions are 8 and 4, the generalized zero dimensions 9 and 4, and the nonzero polynomial degrees 57 and 44. Thus there are $7\cdot44=308$ double and $7\cdot13=91$ single nonzero values. The pure plus exclusion succeeds on all 44 shared representatives. The [resolvent and extraction check](../chain.md) includes the extra off-diagonal entry on the plus space.

For $D_5/P_3$ exchange the two spin nodes. The dimensions are 56 and 24, the kernels have dimensions 2 and 0, and the polynomial degrees are 9 and 4. There are 24 double and 30 single nonzero values. The first, second, fifth and sixth distinct representatives have partners. The excluded pure plus indices have real parts in $(0.70,0.71)$ in coordinates 23, 38 and 59 for representatives one, two and six, respectively, and in $(-1.42,-1.41)$ in coordinate 46 for representative five.

For $D_6/P_3$ the spaces of dimensions 120 and 40 have no kernel, and the polynomial degrees are 15 and 5. This gives 40 double values and 80 simple ones. The shared representatives in decreasing plus height are 1, 2, 5, 9 and 12. The pure plus coordinates 53, 78, 75, 84 and 121, respectively, have real parts near $-1/\sqrt2,-1/\sqrt2,-1/\sqrt2,-\sqrt2,1/\sqrt2$. The exclusion test uses the whole interval in each case.

For $D_6/P_4$ the two dimensions are 160 and 80, the kernel dimensions 6 and 3, and the polynomial degrees 22 and 11. There are 77 double and 77 simple nonzero values. The shared representatives are 1, 4, 6, 7, 8, 9, 11, 12, 17, 21 and 22. One-based coordinates excluding pure plus vectors are respectively 53, 74, 105, 152, 143, 99, 132, 99, 163, 169 and 216. The gaps from the nearest integer are greater than $0.29$ for these coordinates. The final test is the [integral elliptic pairing comparison](../../local-stokes/tubular.md) on the nine remaining columns.

For $D_7/P_3$ the summands have dimensions 220 and 60, with zero kernels and polynomial degrees 22 and 6. Thus there are 60 double and 160 single values. In one-based indexing the shared plus representatives are 6, 7, 9, 14, 17 and 20. The real parts of their pure plus coordinates 101, 137, 119, 133, 144 and 216 respectively are in $(0.70,0.71)$, $(-0.71,-0.70)$, $(0.70,0.71)$, $(-0.71,-0.70)$, $(1.41,1.42)$ and $(-0.71,-0.70)$. Both summands use the full calibration after restoring the coordinates. The endpoint tail was below $2^{-1018}$, and the assembled column radii were below $2^{-582}$. For the plus summand the recorded computation used the [fixed-point continuation](../../rank-seven/fixed.md) with 185 extra bits on all but one path. At plus seed 14 every coordinate overlapped a second continuation with the CPU implementation. The six minus paths used the CPU implementation.

For $D_7/P_4$ the two dimensions are 400 and 160. The kernel dimensions equal the algebraic zero multiplicities 13 and 7. The two polynomial degrees are 43 and 17, hence 153 double and 234 simple exterior values. The following rows give shared plus representatives, a coordinate for each and the approximate real parts there multiplied by $\sqrt2$. Both label rows are one-based.

~~~
1 3 6 8 9 11 12 17 19 21 23 25 26 29 30 37 38
90 151 123 253 221 189 275 244 252 317 232 376 232 339 362 349 407
-1 1 1 1 -1 -2 -1 -1 2 1 1 1 1 -2 -1 2 1
~~~

Use the three settings of the [table](README.md) in descending priority at thresholds 105, 76 and 0 steps for both parts. The [adaptive calculation](../../rank-seven/fixed.md) with 185 extra bits gave a tail below $2^{-945}$ and final radii below $2^{-537}$. On the short zero-based test paths 41 in plus and 1 in minus, all 400 and 160 fixed-point enclosures respectively contained the CPU balls. K-localization changed 552 words with the same two reference matrices. For the twenty remaining columns see [the local comparison](quadrangle.md).

For $D_7/P_5$ the summands have dimensions 432 and 240 with no kernel, of polynomial degrees 54 and 30 respectively. Thus 240 values are double and 192 are simple. The three lines below give the shared plus representatives, a coordinate for each and the approximate real parts in those coordinates multiplied by $\sqrt2$. Both label rows are one-based.

~~~
2 3 5 6 7 10 11 12 13 14 18 20 21 22 23 24 27 29 31 32 33 38 39 40 41 42 46 47 48 50
110 80 110 361 89 258 340 361 242 244 232 253 242 275 242 429 288 359 330 232 330 317 330 411 445 522 385 564 517 385
64 1 -1 64 1 -1 1 1 -1 1 1 -2 107 -2 -1 -1 -1 1 1 -1 -1 1 -1 -2 1 -1 1 -1 2 1
~~~

Use the three settings in the [table](README.md) at descending thresholds 98, 72 and 0 steps in both parts. The [adaptive calculation](../../rank-seven/fixed.md) with 185 extra bits gave a tail below $2^{-945}$ and final radii below $2^{-571}$. On zero-based plus path 53 and minus path 2 the fixed-point enclosures contained all 432 and 240 CPU balls respectively. Of the independently chosen expressions 664 differed, giving identical Euler and twist matrices.

For $D_8/P_3$ the summands of dimensions 364 and 84 have kernels of dimensions four and zero. The nonzero polynomial degrees are 30 and 7. This gives 84 double and 276 simple nonzero values. In one-based indexing the shared plus representatives are 3, 5, 10, 15, 20, 21 and 25. At the respective coordinates 171, 221, 196, 168, 227, 217 and 350 the pure plus vectors have real parts near $1/\sqrt2,-1/\sqrt2,1/\sqrt2,1/\sqrt2,-\sqrt2,-1/\sqrt2,-1/\sqrt2$. The four central classes in the certificate have identity Euler matrix.

The three plus settings in the [table](README.md) refer to paths of at least 95 steps, 74 through 94 steps, and at most 73 steps. All minus paths use the last setting after “and”. The [adaptive calculation](../../rank-seven/fixed.md) with 185 extra bits gave an endpoint tail below $2^{-923}$ and final radii below $2^{-595}$. At zero-based plus path 26 and minus path 0 all 364 and 84 coordinates respectively overlapped the CPU calculation. The independent choice of reduced words changed 439 of 448 expressions without changing either reference matrix.

For $D_9/P_3$ the two dimensions are 560 and 112, with no kernel and polynomial degrees 40 and 8. Thus there are 112 double and 448 simple values. The eight shared plus representatives are 8, 9, 14, 16, 25, 31, 35 and 38 in one-based indexing. The coordinates 267, 332, 300, 264, 264, 340, 327 and 530 respectively have pure plus real parts near $1,-1,1,19,-1,2,1,-1$ divided by $\sqrt2$.

The four plus settings apply at descending step thresholds 112, 85, 65 and 0. All minus paths use the last setting after “and”. The adaptive calculation with 185 extra bits gave an endpoint tail below $2^{-841}$ and final radii below $2^{-537}$. The fixed-point balls on zero-based plus path 39 and minus path 0 contained all 560 and 112 CPU balls respectively. The independent reduced expressions changed in 662 of the 672 positions and gave the same two reference matrices.
