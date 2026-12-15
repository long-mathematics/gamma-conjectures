---
title: "Gamma II for even intersections of two quadrics"
subtitle: "A reduction to integrality of the residual Stokes flag"
fontsize: 11pt
geometry: margin=23mm
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{microtype}
  - \setlength{\emergencystretch}{3em}
---

## 1. Result and scope

Let $X=Q_1\cap Q_2\subset\mathbb P^{d+2}$ be smooth over $\mathbb{C}$, with $d\ge4$ even. Set
$$
 r=d-1,\quad m=d+3,\quad l=m+2=d+5,\quad N=r+l=2d+4.
$$
Here $r$ is the Fano index. We use the Gamma integral structure of Galkin, Golyshev and Iritani [GGI]. Let $\Lambda$ be the image of the numerical Grothendieck group in the flat sections under this framing. We use analytic continuation on a fixed branch. The pairing $B$ on sections restricts to the Euler pairing $\chi$ on $\Lambda$.

**Main reduction.** At a suitably chosen nearby tame point and phase, the following are equivalent.

1. The categorical Gamma Conjecture II holds.
2. All normalized canonical sections belong to $\Lambda$.
3. The $l-1$ proper nonzero steps of a specified residual growth flag meet its integral lattice in full rank with Euler determinant $+1$.
4. The full Stokes Gram matrix is integral and one residual canonical column $x$ has $\chi(x,\delta)$ odd integral and $\chi(a,x)$ integral. Here $a,\delta$ are the images of the structure sheaf and an ordinary point under the residual equivalence fixed below.

The $r$ exterior sections can be identified using Gamma I, deformation estimates and line bundles. Only the $l$ sections splitting from the small zero eigenvalue enter the integrality question. For $d=4$, this leaves eight lattice tests in rank nine. The statement concerns existence of a compatible exceptional collection. It does not prescribe a mutation orbit on all of $X$.

The crucial categorical input proved below is that **every integral semiorthonormal basis of the Euler lattice of a projective line with $m\ge5$ stacky points of order two is realized by a full exceptional collection**. The proof uses the normal factorization theorem of Cadavid and Vélez [CV, Theorem 20]. We include the argument establishing primitivity of the two-dimensional vectors to which that theorem is applied.

This is a research argument, with no claim of priority. The integrality tests are **unproved** for the general family. No solution of the unrestricted conjecture or of the fourfold case is claimed.

## 2. The residual Euler lattice

Let $C$ be the root stack obtained from $\mathbb P^1$ by taking a square root at each of $m$ distinct points. Write $\pi:C\to\mathbb P^1$ and let $D_i$ be the reduced stacky divisors. Put $a=[\mathcal{O}_C]$, $b=[\pi^*\mathcal{O}(1)]$, and $\delta=b-a$, the class of an ordinary point. Let $S_i$ be the simple sheaf with nontrivial stabilizer character at $D_i$, and put $e_i=-[S_i]$.

The root stack decomposition [BLS, Theorem 4.7] and the exceptional pair on $\mathbb P^1$ give the full exceptional collection
$$
 (S_1[1],\ldots,S_m[1],\mathcal{O}_C,\pi^*\mathcal{O}(1)).
$$
Its Gram matrix in this order is
$$
 G=\begin{pmatrix}
 I_m&\mathbf{1}&\mathbf{1}\\
 0&1&2\\
 0&0&1
 \end{pmatrix}.
$$
Indeed the nontrivial character has no invariant sections. The divisor sequence $0\to\mathcal{O}_C\to\mathcal{O}_C(D_i)\to S_i\to0$, or local duality, gives $\chi(S_i,\mathcal{O}_C)=-1$. Distinct point supports are disjoint. These computations also give $\chi(S_i,\pi^*\mathcal{O}(1))=-1$. Thus the classes are a unimodular basis. Write $L$ for this lattice.

Use coordinates $x=\sum x_i e_i+u a+t\delta$ and define the homomorphism
$$
 f(x)=(\textstyle\sum x_i-2t,u)\in\mathbb{Z}^2 .
$$
Direct calculation gives
$$
 \chi(x,y)-\chi(y,x)=\det(f(x),f(y)),\qquad
 \chi(x,x)=\sum_i(x_i+u/2)^2+(1-m/4)u^2 .
$$
In particular $\chi(x,\delta)=u$. The symmetric form $\chi+\chi^T$ has negative index one and radical $\mathbb{Z}\delta$. No vector of norm $\chi(x,x)=1$ has $f(x)=0$. Otherwise $u=0$ and exactly one $x_i$ is $\pm1$, contradicting $\sum x_i=2t$.

## 3. From a numerical basis to transvections

Take any integral semiorthonormal basis $w_1,\ldots,w_{m+2}$, meaning its Euler matrix $S$ is upper triangular with diagonal one. Let $v_i=f(w_i)$, $F=(v_1,\ldots,v_{m+2})$, and put
$$
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
 T_v x=x+\det(v,x)v,\quad U=T_{(1,0)},\quad V=T_{(0,1)}.
$$
The upper entries of $S$ are $\det(v_i,v_j)$ for $i<j$. We have
$$
 T_{v_{m+2}}\cdots T_{v_1}=I+F S^{-T}F^TJ.
$$
Indeed, applying the transvections successively adds $d_i v_i$ with $d_i=\det(v_i,x)+\sum_{k<i}\det(v_i,v_k)d_k$, so $S^Td=F^TJx$. The matrix on the right is unchanged under $F\mapsto FP$, $S\mapsto P^TSP$ for any change of basis $P$. Evaluating on the displayed standard basis gives
$$
 T_{(-2,1)}T_{(0,1)}U^m=-U^{m-4}.
$$

A right mutation of an adjacent pair sends $(v,w)$ to $(w,T_w v)$ because it replaces the first class by the first minus its Euler pairing with the second times the second. On the reversed product this is a Hurwitz move
$$
 (T_w,T_v)\longmapsto(T_w T_v T_w^{-1},T_w).
$$
The inverse move lifts by the inverse mutation. Sign changes do not affect $T_v$. These identities also hold for the abstract upper triangular form attached to any list of vectors, since the unit diagonal and the skew part determine that form. Thus Hurwitz moves preserve the congruence class of its symmetrization. A nonzero integral vector is determined up to sign by its transvection, as is immediate from $T_v-I=vv^TJ$.

## 4. Primitivity is forced by the negative index

Write $v_i=g_i p_i$, $g_i>0$, with $p_i$ primitive. Then $T_{v_i}=T_{p_i}^{g_i^2}$. Expand the vector list by replacing each $v_i$ by $g_i^2$ consecutive copies of $p_i$. The product is unchanged. Each expanded factor is conjugate in $\mathrm{SL}_2(\mathbb{Z})$ to $U$.

The expanded symmetric form still has negative index one. In the $i$th block the vectors of coefficient sum zero give positive definite, mutually orthogonal summands with no cross terms to other blocks. On the orthogonal complement use the vector with all block entries $1/g_i$ for that block. Its squared length for the symmetrization is two, and its cross terms with another such vector recover the old cross terms $g_i g_j\det(p_i,p_j)$ in the original order.

Set $h=m-4\ge1$. Theorem 20 of [CV] in case $I_h^*$ says that the expanded factorization of $-U^h$ is Hurwitz equivalent to
$$
 U^h(VU)^{3+6s},\qquad s\ge0 .
$$
Its length is $h+6+12s=m+2+12s$. If $s\ge1$ the normal form contains twelve consecutive alternating factors. The symmetric Gram matrix $B_{12}$ for this sublist has diagonal two and upper entries $\det(p_i,p_j)$ for the alternating vectors $(1,0),(0,1),\ldots$. Reversing the convention for the first vector only changes the matrix by a congruence. Direct expansion gives
$$
 \det(xI-B_{12})=(x^2-4x+2)^2
 (x^4-8x^3+8x^2+32x-32)^2.
$$
The quartic is negative at zero and positive for sufficiently negative $x$. Its square gives at least two negative eigenvalues counted with multiplicity. This contradicts negative index one on the whole space. Hence $s=0$ and $\sum g_i^2=m+2$. All $g_i$ are one.

Both the given and the standard basis therefore yield primitive factorizations of the same minimal length. By [CV] they are Hurwitz equivalent. Lifting the moves and adjusting signs brings the images of the given basis to precisely
$$
 ((1,0),\ldots,(1,0),(0,1),(-2,1)).
$$
This step acts on the lattice. The next step constructs objects.

## 5. Lifting the aligned basis to objects

Write $(e'_1,\ldots,e'_m,a',b')$ for the aligned basis. Its Gram matrix is $G$. The rank-zero norm-one calculation gives $e'_i=\pm e_j+t_i\delta$. The indices $j$ are all different by orthogonality. Reorder the original mutually orthogonal point objects accordingly. Since the first coordinate of $f(e'_i)$ is one, the only possibilities are
$$
 e'_i=e_i\quad\text{or}\quad e'_i=-e_i-\delta .
$$
Let $I$ index the second possibility. Write $a'=a+\sum c_ie_i+t\delta$. The equations $\chi(a',e'_i)=0$ give $c_i=0$ outside $I$ and $c_i=-1$ on $I$. The vector $b'-a'$ is in the symmetric radical by $G$, and $\chi(a',b'-a')=1$. Hence $b'=a'+\delta$.

Tensor the standard collection by
$$
 \mathcal{O}_C\Big(\sum_{i\in I}D_i\Big)\otimes\pi^*\mathcal{O}(t).
$$
The point simples at indices in $I$ exchange the two characters. Their two classes sum to $\delta$, by the length-two filtration of a pulled-back coarse point. The divisor exact sequences give the stated class $a'$ of the tensoring line bundle and $b'$ for its twist by $\pi^*\mathcal{O}(1)$. Thus the aligned classes are realized simultaneously. Undo the numerical operations using the corresponding categorical mutations and shifts. Fullness is preserved at every step. This proves the categorical assertion in Section 1.

## 6. The exterior parts of the growth flag

We now justify the application to $X$. Hu [Hu, Sections 5 and 6] proves convergence and generic tame semisimplicity. At the unit small point the characteristic polynomial of Euler multiplication is
$$
 x^{d+5}(x^{d-1}-16(d-1)^{d-1}).
$$
Hence the nonzero values are $u_k^0=T e^{-2\pi i k/r}$, where $T=r16^{1/r}$. Sanda and Shamoto [SS, Proposition 7.8 and Theorem 7.9] establish Gamma I and a comparison at the level of blocks for the complete intersections in question. We use the principal solution and explain the passage to the two exterior flags at a nearby tame point.

Choose $\theta$ so that the nonzero projections $\lambda_k^0=\Re(e^{-i\theta}u_k^0)$ are pairwise distinct and avoid zero. Use integer lifts $k$ with
$$
 \theta-3\pi/2<-2\pi k/r<\theta+\pi/2.
$$
There are $r$ consecutive integers. In increasing order they first give the group $P$ of positive projections and then the group $M$ of negative projections. Write $p=|P|$ and $q=|M|$. Both are positive. Use the line bundles $L_k=\mathcal{O}_X(k)$.

**Estimates at the small point.** Gamma I and [GGI, Proposition 3.4.8] give a Laplace integral for $s_{\mathcal{O}}$ along $[T,\infty)$ with regular initial value and at most polynomial growth at infinity. Thus on any fixed ray $|\arg z|<\pi/2$ its norm is at most a polynomial in $|z|^{-1}$ times $|e^{-T/z}|$. The index rotation, as also used in [SS, Proposition 6.12], gives
$$
 s_{L_k}(z)=e^{2\pi i k\mu/r}s_{\mathcal{O}}(e^{2\pi i k/r}z)
$$
at the small point with consistent branches. Indeed the factor $z^{c_1(X)}$ in the calibration supplies $e^{2\pi i k h}$ for $h=c_1(\mathcal{O}_X(1))$. The calibrated series $S$ satisfies $e^{i\alpha\mu}S(e^{i\alpha}z)e^{-i\alpha\mu}=S(z)$ for $\alpha=2\pi k/r$, since the coefficient of $z^{-j}$ in curve class $\beta$ shifts complex degree by $j-c_1(X)\cdot\beta$ and $r$ divides $c_1(X)\cdot\beta$.

With $z=\epsilon e^{i\theta}$, the estimates for $k\in P$ and $k\in M$ respectively are
$$
 \|s_{L_k}(z)\|\le C\epsilon^{-a}e^{-\lambda_k^0/\epsilon},
 \qquad
 \|s_{L_k}(e^{-\pi i}z)\|\le C\epsilon^{-a}e^{\lambda_k^0/\epsilon}.
$$
The second estimate uses the ray $\theta-\pi$ on the same cover. The choice of integer lifts puts the rotated arguments strictly in the required half-plane.

**Transport.** For $t$ in a small ball about the small point, flat transport in the $t$ variables changes either norm bound by at most $\exp(K\|t\|/\epsilon)$. This follows by integrating the flat equation along the straight segment, since the matrix of quantum multiplication along it is bounded by $K\|t\|$ in the unit interval parametrization. Take $K\|t\|$ and all changes in projected eigenvalues smaller than one quarter of the minimum spacing among the distinct small projections, including zero just once. The entire cluster at zero is kept within this tolerance. Choose $t$ tame with all projections distinct. Such choices exist arbitrarily close by generic tameness and local canonical coordinates.

Order the new projections $\lambda_1>\cdots>\lambda_N$ and use the canonical basis $y_1,\ldots,y_N$ at phase $\phi=\theta-\pi/2$. Write $F_j=\langle y_1,\ldots,y_j\rangle$. Denote by $j(k)$ the new position of the continuation of $u_k^0$. The canonical asymptotic sectors contain the ray $\theta$. A nonzero combination of these solutions has the rate of its last nonzero term because the real projections are distinct.

For $k\in P$, transport and the spectral gap give $s_{L_k}\in F_{j(k)}$. Since the line bundles are independent, those with $j(k)\le j$ span $F_j$ for $j\le p$.

For $k\in M$, use the constant pairing [GGI, equation (3.4.4)]
$$
 B(s_{L_k},y_i)=(s_{L_k}(e^{-\pi i}z),y_i(z))_X .
$$
If $i<j(k)$, the net exponent is bounded above by $(\lambda_k^0+K\|t\|-\lambda_i)/\epsilon$, strictly negative with a gap of order $1/\epsilon$. The pairing vanishes. By independence and nondegeneracy we obtain, for $N-q\le j<N$,
$$
 F_j=\bigcap_{k\in M,\ j(k)>j}\ker B(s_{L_k},-).
$$
This argument requires no estimate resolving the much smaller spacings inside the cluster.

## 7. Identifying the middle lattice

By Kuznetsov's decomposition [K, Corollary 5.7], after a common twist, we have a full semiorthogonal decomposition
$$
 D^b(X)=\langle\mathcal A,P,M\rangle,\qquad
 \mathcal A\simeq D^b(C)
$$
where the two groups of consecutive line bundles are initially ordered by increasing $k$. The pencil has $d+3$ simple discriminant points. Move $\mathcal A$ through $P$ by right mutation to get $\langle P,\mathcal B,M\rangle$ with $\mathcal B\simeq D^b(C)$. Denote the embedded numerical lattice of $\mathcal B$ by $L_B$. This is a direct summand over $\mathbb{Z}$, since concatenating full exceptional collections gives an integral basis.

Sort $P$ by increasing $j(k)$ by right mutations at inversions. This preserves every required prefix span since the earlier target in a swapped pair stays unchanged and the later one changes only by an earlier one. Sort $M$ by increasing $j(k)$ by **left** mutations at inversions. These preserve the required suffix spans by the dual argument. The line bundles in the formulas for the flags in Section 6 refer to the original labels, before mutation.

The sorted prefix spans are the canonical prefix spans. The sorted suffix spans are the canonical suffix spans as well, since both are the left annihilators of the same $F_j$. On either block a semiorthonormal basis with the same nested spans is unique up to signs. For prefixes subtract earlier terms using the invertible restricted Gram matrix and use self-pairing one. For suffixes use the reversed order and transpose the form. Thus all exterior columns are Gamma-framed exceptional classes.

The canonical middle space is exactly
$$
 L_B\otimes\mathbb{C}=
 \{v:B(v,P)=0,\ B(M,v)=0\}
 =\langle y_{p+1},\ldots,y_{p+l}\rangle .
$$
Here $P,M$ denote the spans. The equality follows by triangularity and dimension, or by expanding in the full exceptional basis. The intersection of this space with $\Lambda$ is $L_B$ by the integral direct sum. If the canonical columns are integral, the middle ones give a semiorthonormal integral basis of $L_B$. Indeed their Gram determinant is one, so the squared index is one. Sections 2–5 lift them to a full exceptional collection in $\mathcal B$. Inserting it between the exterior collections proves Gamma II. The reverse implication holds by definition.

## 8. A finite list of exact arithmetic tests

For $1\le j<l$ let
$$
 W_j=F_{p+j}\cap(L_B\otimes\mathbb{C}),\qquad D_j=W_j\cap L_B.
$$
Then $\dim_{\mathbb{C}} W_j=j$. The test at $j$ is
$$
 \operatorname{rank}_{\mathbb{Z}}D_j=j,\qquad \det(\chi|_{D_j})=+1 .
$$
The sign matters. The determinant is independent of the integral basis chosen. The endpoints $D_0=0$ and $D_l=L_B$ are automatic.

Necessity follows from an integral canonical basis. Conversely, all intersections are saturated. Choose an integral basis of $L_B$ adapted to the resulting complete flag of lattices. At step $j$ subtract an integral combination of the preceding vectors from the next vector to kill its pairings against them on the right. The preceding Gram matrix is unimodular, so this is possible over $\mathbb{Z}$. The new diagonal entry is the ratio of successive determinants, namely one. This gives a semiorthonormal integral basis with the canonical prefix spans. Triangular rigidity identifies its vectors with the canonical columns up to sign, proving the equivalence in Section 1.

For an explicit description of the missing arithmetic, take a fixed integral basis $b_1,\ldots,b_l$ of $L_B$ and write $s_{b_i}=\sum_{a=1}^l C_{ai}y_{p+a}$. Then
$$
 D_j=\{x\in\mathbb{Z}^l:\ \sum_i C_{ai}x_i=0\text{ for all }a>j\}.
$$
Exact rational relation spaces for these rows would give the saturated lattices by ordinary integer linear algebra. In this family those data already decide Gamma II by the determinant tests. A search through recurrence sequences would add no information to this decision. Finite approximations to the $C_{ai}$ do not determine the rational kernels.

## 9. The fourfold and the common-twist obstruction

Take $d=4$ and $-\pi/6<\theta<0$. In the above neighborhood, subject to distinct projected eigenvalues, $P=(\mathcal{O})$ and $M=(\mathcal{O}(1),\mathcal{O}(2))$ already have the correct order. In fact the projection of $T e^{-2\pi i/3}$ is greater than that of $T e^{-4\pi i/3}$, both are negative, and the nine small projections lie strictly between them and the positive one. Thus up to signs
$$
 y_1=s_{\mathcal{O}},\quad y_{11}=s_{\mathcal{O}(1)},\quad y_{12}=s_{\mathcal{O}(2)}.
$$
In particular $F_{10}$ is the common kernel of $\chi(\mathcal{O}(1),-)$ and $\chi(\mathcal{O}(2),-)$ in framed coordinates. The middle lattice is cut out by these two equations together with $\chi(-,\mathcal{O})=0$. By Serre duality the latter is $\chi(\mathcal{O}(3),-)=0$. There are eight proper flag tests in this rank-nine lattice.

**Common twists in every dimension above.** Use the increasing consecutive lifts of Section 6 and denote their smallest member by $k_0$. Choose any full exceptional collection of the form
$$
 (A_1,\ldots,A_l,L_{k_0},\ldots,L_{k_0+r-1}),\qquad A_i\in\mathcal A .
$$
If its common twist by $\mathcal{O}(t)$ has pairwise distinct growth rates along the chosen ray, then $t=0$. This statement concerns the indicated order and blocks before any additional mutations. It does not assert sufficiency of $t=0$.

To prove this, pair with all $M$ rows. Exactly $q$ collection columns must have a nonzero vector of such pairings, since membership in $F_{N-q}$ is equivalent to having last support index at most $N-q$, and the $N$ support indices are distinct. The last support index is detected by the scalar charge because the unit pairs nontrivially with each normalized idempotent.

For any integer $a$, the only zeros of $\chi(\mathcal{O}_X(a))$ are $-r<a<0$, by Kodaira vanishing, the existence of sections for nonnegative twists, and Serre duality. It follows that $L_{k_0+j}$ has zero pairings against every $M$ row exactly when $0\le j\le p-1$. Consequently the shifted interval $[t,t+r-1]$ must contain all $p$ such indices. Hence $-q\le t\le0$, and all $A_i(t)$ must have zero pairings against $M$.

If $t=-b$ with $1\le b\le q$, one of the $M$ rows has index $k_0+r-b$. Its vanishing on the $A_i(t)$ implies $\chi(L_{k_0+r},A_i)=0$ for every $i$. The left annihilator of the $A_i$ is exactly the span of the $r$ original lines by semiorthogonality and dimension. But the $r+1$ consecutive line classes are independent by the Vandermonde determinant on $1,h,\ldots,h^r$, since $r\le d$. This contradiction proves the claim. In particular for the fourfold the infinite family $(A_1,\ldots,A_9,\mathcal{O},\mathcal{O}(1),\mathcal{O}(2))(t)$ has only one possible parameter, zero.

**Limitation.** The proof settles the categorical lifting problem for this residual lattice. It does not establish the arithmetic comparison in Section 8. Neither a numerical match of Stokes entries nor an exceptional collection with the correct Gram matrix proves that a particular growth subspace has the required rational points.

## 10. A criterion using the Stokes matrix and two pairings

We now prove condition 4 of the main reduction equivalent to condition 2. Work throughout in inverse Gamma framing, so canonical columns are complex numerical classes. Fix the equivalence in Section 7 and the coordinates of Section 2 on the middle space. For a residual vector $y$ write
$$
 y=\sum_i n_i(y)e_i+u(y)a+t(y)\delta,\qquad
 c_i(y)=n_i(y)+u(y)/2,\qquad h=m-4.
$$
Thus $u(y)=\chi(y,\delta)$, $t(y)=\chi(a,y)-u(y)$, and
$$
 \chi(y,y)=c(y)\cdot c(y)-h u(y)^2/4.
$$
The dot product is bilinear. In this section $h$ denotes the indicated odd integer. Write $Y$ for the integral span of all canonical columns and $Y_B$ for that of the middle ones. Assume the full Gram matrix is integral. Then both lattices are unimodular, although their locations in the complex spaces are initially unknown.

**Symmetry of the two lattices.** The geometric monodromy group $W=W(D_m)$ acts on primitive cohomology by its standard reflection representation and fixes ambient classes [Hu, Section 2.2]. It preserves the true lattice $\Lambda$. Indeed topological $K^0$ modulo torsion is identified rationally with even cohomology by the Chern character. Its index pairing is integral and restricts to the unimodular Euler matrix of the full exceptional collection, whose length equals the even Betti number. Thus the collection spans that topological lattice, which is preserved by parallel transport. The Gamma class is monodromy invariant.

The group also preserves $Y$. Genus-zero invariants are invariant under geometric monodromy, so the calibrated connection at $w t$ is obtained from that at $t$ by $w$. Here $t$ denotes the deformation parameter. In a small invariant ball, join these two tame points through the tame locus, which is path connected as the complement of a proper complex analytic subset. The asymptotic bases in the common flat framing differ by mutations and signs [GGI, Sections 4.4–4.6]. One may vary the phase along the path and return to the original lifted phase. Each move is integral and invertible on the current lattice, since its coefficient is a Gram entry and the pairing stays integral. Equivariance identifies the endpoint basis with the image under $w$ up to signs and ordering. This proves $wY=Y$. The exterior spans are ambient, so $W$ preserves both $L_B$ and $Y_B$ by intersection with the middle space.

The primitive subspace lies in the middle space, by Euler orthogonality to all ambient classes. It is exactly the kernel of the skew part of the residual form. Indeed the Euler pairing in Chern character coordinates restricts on primitive classes to $(-1)^{d/2}$ times Poincaré pairing, and the kernel has dimension $m$ by Section 2. In the residual coordinates this kernel is $u=0$, $2t=\sum n_i$, with dot product in the $c$ coordinates. Its intersection with $L_B$ is the root lattice
$$
 D=\{n\in\mathbb Z^m:\textstyle\sum n_i\equiv0\pmod 2\}.
$$
The primitive projection of a general residual vector is precisely $c$, by polarizing the norm formula.

**Root lines.** Normalize the roots $\alpha$ of the monodromy representation to squared length two in the real primitive space. For either $H=L_B$ or $H=Y_B$, the intersection $H\cap\mathbb C\alpha$ is generated by some $z\alpha$. Indeed the image of $1-s_\alpha$ on $H$ is nonzero and lies on that line. The intersection has rank one because the reflection has rank-one difference from the identity also over the rationals in a basis of $H$. All roots have the same scalar $z$ up to sign by transitivity. Adjacent roots have pairing $-1$, so $z^2$ is integral. Moreover $z\alpha$ is primitive in $H$. By unimodularity some $v\in H$ pairs to one with it. Then
$$
 (1-s_\alpha)v=(v\cdot\alpha)\alpha=z^{-1}\alpha\in H,
$$
where the dot uses primitive projection. Hence $z^{-2}$ is integral and $z^2=\pm1$.

For $L_B$ the real structure forces $z=\pm1$. Thus the monodromy root lattice is contained in $D$ and equals it since both determinants are four. For $Y_B$ we conclude that it contains $D$ or $iD$ in the primitive subspace. Accordingly every $c(y)$ for $y\in Y_B$ belongs to $D^*$ or, respectively, $iD^*$. Here
$$
 D^*=\mathbb Z^m\ \cup\ (\mathbb Z+1/2)^m .
$$

**The determinant fixes the sign.** The operator with matrix $G^{-T}G$ for the full Euler matrix $G$ preserves $Y$ by unimodularity. By Serre duality it is tensor product by the canonical bundle in even dimension. Section 7 puts $r$ consecutive lines in $Y$ by undoing the exterior mutations. The operator and its inverse therefore put all line bundles $\mathcal O_X(k)$ in $Y$. Take the span $R$ of the first $d+1$ nonnegative twists. Its Euler determinant is $+4^{d+1}$. Indeed use the unitriangular change up to signs to powers of $1-[\mathcal O_X(1)]$ starting with power zero. Riemann–Roch gives zero above total power $d$ and $(-1)^j4$ for the pairing of powers $j,d-j$. The signs multiply to the sign of the reversing permutation.

If $iD\subset Y_B$, the full-rank sublattice $R\oplus iD$ of $Y$ would have negative Euler determinant, since its summands are orthogonal in both directions and $m$ is odd. This contradicts $\det(\chi|_Y)=1$. Hence $D\subset Y_B$ and all $c(y)$ lie in $D^*$. Now $R\oplus D$ has determinant $4^{d+2}$. It lies in both full unimodular lattices. Consequently $2^{d+2}Y\subset\Lambda$ by the index formula. All residual coordinates of $Y_B$ are dyadic rationals.

**At two.** Let $T_B$ be the operator $G^{-T}G$ for the residual form alone. It preserves $Y_B$. In the basis $(e_i,a,\delta)$ direct multiplication gives
$$
 (T_B^2-I)y=-h u(y)\delta.
$$
Equivalently $T_B$ fixes the primitive space pointwise and acts on $f$ by $-U^h$ as in Section 3. Thus $h u(y)\delta\in Y_B$ for every $y\in Y_B$. Pairing with $y$ shows that $h u(y)^2$ is integral. Since $h$ is odd and $u(y)$ dyadic, $u(y)$ is integral. The norm formula then forces $c(y)$ to have integer coordinates for even $u(y)$ and half-integer coordinates for odd $u(y)$. Indeed the only squared lengths modulo one in $D^*$ are zero and $m/4$, which are distinct. Hence $n_i(y)$ are integers.

**The last coordinate.** So far we have used only Stokes integrality. Now let $x$ be the column in condition 4. We have $t(x)=\chi(a,x)-u(x)\in\mathbb Z$, so $x\in L_B$. For any $y\in Y_B$ we have $y-t(y)\delta\in L_B$. Subtracting the pairing of $x$ with this vector from $\chi(x,y)$ shows that $u(x)t(y)$ is integral. Oddness and dyadic denominators give $t(y)\in\mathbb Z$. This proves $Y_B\subset L_B$, as required.

Conversely if condition 2 holds, the middle columns are a basis of $L_B$. The homomorphism $u$ is onto, so at least one basis column has odd $u$. Both pairings are integral. This completes the proof.

The criterion still requires exact integrality of the full Stokes Gram matrix. It reduces the additional central connection comparison to two scalar conditions on the same column. The argument does not supply those evaluations.

## 11. Certified precision conditional on integral Stokes entries

There is a useful distinction between the flag tests and the last criterion. Under the full Stokes integrality hypothesis alone, even **before** finding an odd column, the latter test admits a rigorous rounding bound.

Section 10 gives $2^{d+2}Y\subset\Lambda$ and proves that the residual ranks are integers independently of the last coordinate. Thus for every middle column $y$ we have
$$
 \chi(y,\delta)\in\mathbb Z,\qquad
 \chi(a,y)\in 2^{-(d+2)}\mathbb Z.
$$
Certified approximations with absolute errors strictly below $1/2$ and $2^{-(d+3)}$ respectively identify the exact pairings by rounding to the nearest grid point. For the fourfold the second grid spacing is $1/64$, so error strictly below $1/128$ suffices for both. One successful column proves the comparison. Failure on all nine columns disproves it under the stated hypothesis.

This bound applies only after proving integrality of the full Stokes matrix by independent means. Rounding the Stokes matrix itself to integers would be circular.

## References

- [GGI] S. Galkin, V. Golyshev and H. Iritani, *Gamma classes and quantum cohomology of Fano manifolds: Gamma Conjectures*, [arXiv:1404.6407](https://arxiv.org/abs/1404.6407), Sections 2–4.
- [Hu] X. Hu, *Big quantum cohomology of even dimensional intersections of two quadrics*, [arXiv:2109.11469](https://arxiv.org/abs/2109.11469), Sections 5–6.
- [SS] F. Sanda and Y. Shamoto, *An analogue of Dubrovin's conjecture*, [Annales de l'Institut Fourier 70 (2020)](https://doi.org/10.5802/aif.3321), Propositions 6.12 and 7.8, Theorem 7.9.
- [K] A. Kuznetsov, *Derived categories of quadric fibrations and intersections of quadrics*, [arXiv:math/0510670](https://arxiv.org/abs/math/0510670), Corollary 5.7.
- [BLS] D. Bergh, V. A. Lunts and O. M. Schnürer, *Geometricity for derived categories of algebraic stacks*, [arXiv:1601.04465](https://arxiv.org/abs/1601.04465), Theorem 4.7.
- [CV] J. D. Vélez and C. A. Cadavid, *Normal Factorization in SL(2,Z) and the Confluence of Singular Fibers in Elliptic Fibrations*, [arXiv:0802.0005](https://arxiv.org/abs/0802.0005), Table 1 and Theorem 20.
