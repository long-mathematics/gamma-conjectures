---
title: "Recovering Gamma II from a half-turn of one flat section"
subtitle: "A finite comparison criterion and its symmetry refinement"
date: "15 December 2026 · Research note for review"
geometry: margin=1in
fontsize: 11pt
header-includes:
  - \setlength{\emergencystretch}{3em}
---

## 1. The question

For a Fano manifold $X$ as in Galkin–Golyshev–Iritani [GGI, Conjecture 4.6.1], assume convergence, semisimplicity somewhere and the existence of a full exceptional collection. Work at a tame point with generic differences of canonical coordinates. This is possible by a small deformation, since the canonical coordinates are local coordinates there. Use a fixed Gamma framing and one common space of flat sections on the universal cover. Under this identification write
$$
 V=K_{\rm num}(X)\otimes\mathbb C,\qquad
 A=(a_1,\ldots,a_N),\qquad E=(e_1,\ldots,e_N)
$$
for the asymptotic basis in inverse framing and the numerical classes of a proposed full exceptional collection. The Euler pairing is $\chi$. Both bases are semiorthonormal. Fix signs, allowing shifts of the proposed objects. The task is to prove $A=E$.

The following reduction separates the Gram matrix from the position of the basis in $V$. It uses sector coefficients of a fixed flat section, which are additional analytic data. It does not determine them from the differential equation by formal algebra.

## 2. Recovering every Stokes multiplier

Rotate the ordering direction by a half-turn in the sense giving right mutations, comparing all sections by continuation in the same framing. Each original pair crosses exactly once. Choose signs at successive crossings by the mutation convention of [GGI, Sections 2.6 and 4.4], so that the local operation on a consecutive pair is
$$
 (p,q)\longmapsto(q,p-hq),\qquad h=\chi(p,q).
$$
The argument also works with the inverse convention by reversing the path. Apply the same sequence of adjacent positions to $E$, with its own Euler coefficients. This numerical calculation requires no identification with $A$. Call the successive bases $A_j,E_j$, starting at $j=0$.

Pick a test class $v$ for which, immediately before every crossing, the coefficient of the left member of the crossing pair in $E_j^{-1}v$ is nonzero. This is a finite list of complements of rational hyperplanes in $V$. The choice can be made integrally. For example take $v=\sum_i M^{i-1}e_i$ with $M$ avoiding the finitely many roots of the nonzero polynomials given by these rows.

**Lemma.** Suppose $A^{-1}v=E^{-1}v$. At each crossing require agreement of just the new left coefficient of $v$ after the crossing. Then the two initial Gram matrices are equal.

**Proof.** If $(x,y)$ are the two incoming coefficients of the same class, the outgoing coefficients are $(y+hx,x)$. Thus the new left coefficient gives $h$ exactly, since $x\ne0$. By induction there is equality of every multiplier and of the entire coefficient vector at every step.

To see that this recovers the initial matrix, let $C$ be the product of the common column operations, with the final reversed labels put back into original order. Every crossing has smaller original label on the left, so by induction the column with label $i$ is its original value plus a combination of labels greater than $i$. Thus $C$ is lower unitriangular. For either initial Gram matrix $S$, the terminal semiorthogonality says $C^{\mathsf T}SC$ is lower unitriangular. Consequently $C^{\mathsf T}S$ is both lower and upper unitriangular and equals the identity. This gives $S=C^{-\mathsf T}$. $\square$

Only the model $E$ is used in choosing $v$. There is no generic nonvanishing assumption about the unknown analytic basis. If the initial comparison fails the test already fails. The scalar data after the initial chamber comprise one number per crossing, hence $N(N-1)/2$ numbers. This reduces the number of sections followed through the walls, without claiming a reduction in the number of arbitrary Stokes multipliers.

## 3. Recovering the position of the basis

Let $D$ be tensoring by $K_X$ on $V$ and $Q=V/(D-I)V$. The full exceptional collection identifies $V$ with even cohomology by the ordinary Chern character. Under this map $D$ acts by multiplication by $\exp(-c_1(X))$. Since $(e^{-u}-1)/u$ is a unit in the truncated cohomology ring,
$$
 Q\simeq H^{\rm even}(X)/c_1(X) H^{\rm even}(X).
$$
In particular $b=\dim Q$ is the number of Lefschetz strings, or $\dim H^{2\lfloor\dim X/2\rfloor}(X)$ by hard Lefschetz. Take $v$ of Section 2 also outside $(D-I)V$ and extend its image to a basis of $Q$ by classes $v_2,\ldots,v_b$.

**Criterion.** The proposed collection matches the asymptotic basis if and only if the scalar tests of Section 2 pass and
$$
 A^{-1}v_i=E^{-1}v_i\qquad(2\le i\le b)
$$
in the initial chamber. If the Gram matrices already agree, only the initial comparisons for a generating set of $Q$ are needed.

**Proof.** Equality of Gram matrices says $T=AE^{-1}$ is an Euler isometry. Every such isometry commutes with the Serre operator, by uniqueness in the identity $\chi(x,y)=\chi(y,(-1)^{\dim X}D x)$. Hence $T$ commutes with $D$. Initial coefficient equality says $T$ fixes each of the indicated vectors, including $v$. The span $U$ of all their iterates by $D-I$ is fixed pointwise. Since $V=U+(D-I)V$, iteration and nilpotence give $V=U$. The converse is immediate. $\square$

This last step handles an actual ambiguity. When $\dim X>0$, $\exp(t\log D)$ preserves $\chi$ for every complex $t$. The identity holds for every integer $t$ by tensoring, then for every $t$ by polynomiality. These maps act trivially on $Q$ but generally move the basis. It is essential that the **full vectors** lifting a generating set be fixed. Agreement only modulo $(D-I)V$ would miss this ambiguity.

## 4. Symmetries and one vector

Suppose a finite group $G$ acts on $V$ commuting with $D$, and it is independently known for a set of generators $g$ that
$$
 A^{-1}gA=E^{-1}gE . \tag{1}
$$
For example, a geometric symmetry can carry a tame point to a point reached along a known path. If the analytic action is computed by the crossing word, the lemma supplies its multipliers. The signs and final labeling still have to be checked, and the resulting matrix must be compared with the actual geometric action on $E$. Merely having a symmetry of the target does not imply (1).

Under (1), $T$ commutes with $G$. The initial test vectors need only generate $Q$ as a $G$-module. Write
$$
 Q=\bigoplus_\lambda W_\lambda\otimes\mathbb C^{m_\lambda},
 \qquad d_\lambda=\dim W_\lambda
$$
with $W_\lambda$ distinct irreducibles. The minimum number of vectors for this spanning argument is
$$
 b_G=\max_{\lambda:m_\lambda>0}\left\lceil m_\lambda/d_\lambda\right\rceil .
$$
Indeed in each summand a vector provides at most $d_\lambda$ multiplicity directions by contraction with $W_\lambda^*$. The full endomorphism algebra on the first factor and the separate isotypic projections come from $\mathbb C[G]$. Taking generic vectors realizes all the possible ranks at once. The finitely many nonvanishing conditions of Section 2 can be imposed simultaneously since they and these rank conditions define nonempty Zariski open sets. Rational points are dense, and denominators may be cleared.

**Consequence.** If $m_\lambda\le d_\lambda$ throughout and (1) is verified, the initial expansion and the successive single scalar tests for just one section suffice. For trivial $G$ and one Lefschetz string the same conclusion holds without a symmetry check. For a smooth intersection of two quadrics of dimension $2n\ge4$, the quotient is the sum of the trivial representation and the irreducible primitive representation of $W(D_{2n+3})$. Thus $b_G=1$ for the full Weyl action, whereas $b=2n+4$. This is a count of necessary generators in this method. The two-quadric draft instead computes the central column directly and does not assume (1).

More generally, if the verified common actions include tensoring by line bundles spanning the divisor space, $T$ commutes with multiplication by every divisor, by the finite logarithm. A vector of nonzero rank generates all of $V$ under these multiplications whenever cohomology is generated by divisors. Its character is a unit. In this case one section also suffices subject to those action checks.

## 5. Example of the scalar bookkeeping

Take the projective plane and the model $(\mathcal O,\mathcal O(1),\mathcal O(2))$. The Euler matrix and initial coefficients of a test class are
$$
 S=\begin{pmatrix}1&3&6\\0&1&3\\0&0&1\end{pmatrix},
 \qquad E^{-1}v=(1,2,5)^{\mathsf T}.
$$
For the reversal word $(1,2,1)$, with numbers indicating adjacent positions, the numerical model gives
$$
 \begin{array}{c|r|c|r}
 \text{position}&h&\text{outgoing coefficients}&\text{new left coefficient}\\ \hline
 1&3&(5,1,5)&5\\
 2&-3&(5,2,1)&2\\
 1&3&(17,5,1)&17
 \end{array}
$$
The middle multiplier is $\chi(\mathcal O-3\mathcal O(1),\mathcal O(2))=6-9$. The test vector has rank eight, so it generates the single Lefschetz string. Thus for this word the three new coefficients $5,2,17$ together with the initial triple would suffice. This illustrates the numerical side of the test. The analytic statement for projective space is already a theorem of [GGI].

The accompanying script checks all reduced reversal words in ranks two through five on explicit integral upper unitriangular forms. It checks the extraction of the successive scalars and the identity $C^{\mathsf T}S=I$. These are tests of the linear algebra only.

## 6. Boundary of the result

The criterion tests a proposed exceptional collection. It leaves two geometric problems for an unrestricted proof. One must find the collection with the required wall behavior, and one must evaluate the specified coefficients of Gamma-framed sections in the canonical bases. The initial comparisons for other generators or the common action check must also be supplied when applicable.

The fixed-row and weighted-row notes in the December 15 research-radar update suggest checking the span of a chosen test vector before attempting every coefficient. The spanning step above uses only Serre duality, hard Lefschetz and finite-dimensional representation theory. No arithmetic period conjecture is assumed. The new Virasoro preprint concerns constraints on descendant invariants. Its comparison of traces at a node does not provide the sector coefficients appearing in Section 2. The criterion is independent of that preprint.

## References

- [GGI] S. Galkin, V. Golyshev and H. Iritani, [Gamma classes and quantum cohomology of Fano manifolds](https://arxiv.org/abs/1404.6407), Sections 2.6 and 4.
- X. Liu and C. Wang, [An AI-generated proof of Virasoro conjecture for Gromov–Witten invariants](https://arxiv.org/abs/2612.22837v1), Section 21, for the separate descendant comparison.
- Internal research notes, research-radar revision ee4b315e7, *One cyclic row in every degree for the cubic pair* and *Smaller fixed-row tests for the forty coordinates*.

