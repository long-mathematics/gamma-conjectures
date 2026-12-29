# Gamma II with opposite rays spanning codimension at most one

**Proposed theorem in arbitrary dimension.** Let $X$ be a smooth complex toric Fano of dimension $n$. Suppose the rays occurring in opposite pairs span a subspace of dimension at least $n-1$. Then $X$ has the [large-radius marking property](../blowups/radius.md), hence Gamma II.

The [earlier spectral result](../toric-list/paired.md) concerns the principal line and a choice of real parameters. Here we address existence of a full exceptional collection matching a whole asymptotic basis. The proof uses the [one-ray reduction](sweep.md) and its transfer inputs. No assumption on the spectrum at unit weights enters. The analytic and categorical inputs are subject to independent review.

## A box with one equation

Consider a simple integral polytope written as
$$
       \sum_{i=1}^k z_i=c,\qquad
                 -1\le z_i\le1
$$
where some lower or upper bounds may be absent. Assume it is bounded, full dimensional in this hyperplane, smooth for its lattice, and that each vertex has just $k-1$ tight bounds. The same description applies on every positive-dimensional face after removing the fixed coordinates and changing $c$. We assume this simplicity of the presentation throughout. In particular the facets present in a face correspond to its effective bounds. Constant coordinates fixed by passing to a face are deleted.

If no coordinate has both signs as facets, the dimension $k-1$ leaves room only for a simplex. A smooth complete fan on $k$ rays in that dimension is the projective space fan. Otherwise select a coordinate $z_i$ with both signs. Write $v_i$ for its positive normal. At a vertex tight on neither sign, $z_i$ is the only free entry and hence zero by integrality. In the basis of the tight normals the equation $\sum v_j=0$ gives coefficients $\pm1$ for $v_i$, of sum $-c$. Select $v_i$ if $c\ge0$ and $-v_i$ otherwise. A vertex tight on the opposite sign gives a single coefficient $-1$. This is exactly (57). Every input in that reduction is itself a face, so induction applies.

Products of these arguments are allowed. A ray of one factor has zero coordinates in the other factors, so the required orbit closures are the corresponding products of smaller faces. More generally, suppose a polytope over such a product has one extra coordinate in an interval of positive length everywhere, with affine endpoints and a smooth normal fan. A vertex lies on exactly one of the two new facets over a base vertex. The coordinates of a vertical normal in its basis are unchanged from the base with coefficient zero on the new facet. Thus the same reductions give the property, ending at an interval. A simplex factor can be eliminated by any one of its rays, whose only expansion away from it has all entries $-1$. The argument also works with an independent extra factor already known to have the property, by removing the box factors first.

## Applying the fan description

Use [Casagrande, Proposition 7 and Lemma 6](https://arxiv.org/pdf/math/0210348v1) and the [twist calculation](../toric-list/paired.md#1-restricting-the-twist-in-corank-one). In full rank the blocks are lines, toric Del Pezzo varieties and pseudo Del Pezzo varieties. The last two have height polytopes
$$
   \sum_{i=0}^N z_i=0,\quad -1\le z_i\le1,
$$
with $N$ even, dropping just the lower bound on $z_0$ for the pseudo block. These are boxes with one equation. In corank one the rays outside the vertical span give the extra interval with endpoints $\langle a,z\rangle-1,1$. Casagrande supplies a bundle **after** a possible change of fan. We use its ray configuration and the all-ones heights of the original Fano fan. If the two outside rays do not span a cone, the interval has positive length everywhere and the preceding argument applies.

When they span a cone, there are three cases in the twist calculation. Factors absent from the twist can be removed first. In the line-axes case the height variables of the two outside rays satisfy
$$
                  y_1+y_2=\sum_{i=1}^p x_i,
               \quad y_j\le1,\quad -1\le x_i\le1 .
$$
This is a box with one equation after negating the $y$ coordinates. The two remaining cases admit the following common treatment. Write $T=\sum_{i=1}^p x_i$, with $-1\le x_i,z\le1$ and $x_0,y_1,y_2\le1$. In case A, $p=N-1\ge3$ is odd. In case B, $p=N\ge2$ is even. The two equations are
$$
 \begin{array}{c|cc}
     & T & T\\ \hline
  \mathrm A & -z-x_0 & y_1+y_2\\
  \mathrm B & -x_0   & y_1+y_2-z
 \end{array}                                                       \tag{59}
$$
where each entry in a row equals $T$. Thus in A the distinguished paired coordinate $z$ belongs to the pseudo block, while in B it is a separate line axis. These are just evaluations on the primitive generators. The equations eliminate $x_0$ and one $y$ coordinate with unit coefficients, so the evaluation model preserves the lattice. At the outset smoothness and simplicity follow from the Fano hypothesis. On faces, omit the fixed coordinates. Every vertex has exactly the remaining dimension many tight bounds and is integral.

## Removing the common variables in (59)

Fix $k$ of the $x_i$ at $-1$ in succession. Then $T=-k+\sum_{\text{remaining}}x_i$ with maximum $p-2k$. For $0\le k<\lfloor p/2\rfloor$ each remaining $x_i$ still gives both facets. To see this, the possible open range for $T$ from the other two groups is $(-2,2)$ in A and $(-1,3)$ in B. Fixing $x_i=-1$ leaves an open range $(-p,p-2k-2)$ from the common variables, and fixing $x_i=1$ leaves $(2-p,p-2k)$. Both intersect the required open range. Thus there are points where only the prescribed bounds are tight.

Take the positive ray of the next $x_i$. At a vertex missing both signs of $x_i$, this variable is zero, since it is integral. There are exactly two variables off their bounds. The other free variable must lie in one of the two other groups of (59), since the two free columns of the equations are independent. The third group is entirely tight. Express the chosen normal using the equation between $T$ and this tight group. The coefficients are signs on the other common variables and that whole group, zero elsewhere. Their sum is
$$
      T-\sum_{\text{other remaining common variables}}x_j=-k .
$$
At vertices tight on the opposite sign the expansion is the negative unit vector. Hence (57) holds.

The terminal face in the one-ray reduction sets $x_i=-1$, continuing the induction. Each other center face fixes all remaining common variables except $x_i$ and the full tight group in that equation. This forces $x_i=0$ and fixes $T$. The remaining coordinates satisfy one signed sum equation with individual bounds. After changes of signs this is exactly the box case, including a point when only one entry remains. This explains why no induction on an arbitrary polytope with two equations is needed.

For $k=\lfloor p/2\rfloor$ put $u_i=1-x_i$ for the remaining variables, $U=\sum u_i$, and $d_j=1-y_j$.

* In A we have $T=-1-U$. The other equations give
  $$
       U+(1-z)+(1-x_0)=1,\qquad d_1+d_2=3+U .
  $$
  All new variables are nonnegative and the discarded upper bounds on $u_i$ and $1-z$ are redundant. This is an interval of strictly positive length over a simplex.
* In B we have $T=-U$, hence
  $$
         U+(1-x_0)=1,\qquad d_1+d_2=2+U-z,\qquad -1\le z\le1.
  $$
  The right hand side for the $d_j$ is at least one, so this is an interval over a simplex times a line segment.

Both terminal cases follow from the positive-interval argument. This proves the proposed theorem using the explicit fans, in particular allowing both outside rays to belong to a common cone.

## Model checks

[The program](boxes.py) constructs the Del Pezzo (D), pseudo Del Pezzo (P), A and B height models for even $N$ through eight, omitting A at $N=2$. It enumerates choices of free variables and all active signs, checks integrality, simplicity, smoothness and all the missing-pair expansions at the prescribed stages of (59). A second check tries the unconstrained link recursion on the same fan. The [transcript](boxes.log) covers 15 fans with 5,219 vertices in total, up to dimension ten. The arbitrary-dimensional claim uses the face argument above.
