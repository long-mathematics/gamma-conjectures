# A lower bound under addition of a covering class

Use the notation of [the period note](period.md). Fix a covering class $\gamma$ of degree $c>0$. For every covering class $\beta$ of degree $d>0$ we obtain the proposed inequality
$$
 p_{\beta+\gamma}\ \ge\
 \frac{(d+c)!}{d!\,[m(d+c)]^c}\ p_\beta. \tag{1}
$$
Here $-mK_X$ is the very ample bundle used to construct the weighted polynomial tuples. Integrality is not needed. In particular the factor in (1) is bounded below by $[m(c+1)]^{-c}$ for fixed $c$.

## Attaching a free curve

Take $y$ general for the relevant degrees and in the open image of the free maps of class $\gamma$. Write $e=md$, $l=mc$ and $E=e+l$. Fix any irreducible component of the open space of maps of class $\beta$ through $y$ with smooth source. At a general finite point $b$ of its marked affine line the evaluation lies in that open image, since the value at infinity is $y$. Glue a free curve of class $\gamma$ there. The resulting two-component map smooths while keeping the original marked value $y$ fixed. Indeed the obstruction group $H^1(C,f^*TX(-x))$ vanishes by normalization. On the marked component use freeness with one fixed point, and on the other use freeness and surjectivity of evaluation of sections at the node. This is the relative deformation criterion over the stack of prestable pointed curves with the evaluation fixed. In particular an ordinary smoothing of the node lifts locally to maps. No irreducibility of spaces of free curves is needed.

In the contraction for $\beta+\gamma$ the resulting tuple is the root tuple $U_i(z)$ multiplied by $(z-b)^l$ and recentered. It is therefore in the union of the closed images of irreducible-source components of class $\beta+\gamma$. Record the new attachment coordinate as well.

## The incidence locus

For each top image $Y^+$ of degree $d+c$ as in (1) of the period note, form its projective cone with an additional coordinate $b'$ of weight one. Concretely adjoin a free variable of degree one to the weighted homogeneous coordinate ring. This space has dimension $d+c-1$ and the same weighted degree as $Y^+$, since the Hilbert series is multiplied by $(1-t)^{-1}$. On it impose the equations
$$
 P_i^{(j)}(b')=0\qquad(0\le i\le N,\ 0\le j<l).
$$
They have positive weights $E-j\le E$, including the contribution from the fixed monic term of $P_0$.

For each original component with image $Y$ of degree $d$, the closed image of the attaching construction is itself a projective cone over $Y$ with one coordinate of weight one. Indeed, before the common scaling quotient, write the original variable as $z=w+lb/E$. Then
$$
 P_i(w)=U_i(w+lb/E)(w-eb/E)^l,\qquad b'=eb/E.
$$
This centers $P_0$. The inverse recovers $b$ linearly and the quotient tuple by division by the **monic** factor and translation back. Both directions are polynomial and respect the weights. More explicitly, on the ambient affine space of incidence tuples the remainder upon monic division vanishes by the displayed derivative equations. After translating back the quotient is centered by the coefficient of degree $E-1$ of $P_0$. Thus the construction is a closed embedding of the old cone times an affine line. Its weighted degree is that of $Y$.

The images just described have dimension $d-1$ and are irreducible components of the incidence locus in the union of the larger cones. To see maximality, work on the open set where the residual tuple after division has no common zero. Every tuple there gives a degree $e$ map into $X$, since the original tuple satisfies the homogeneous equations of $X$ identically, which persists under specialization and cancellation of the common factor. Its value at infinity is $y$. The free dimension count in the period note bounds this open locus by $d-2$ dimensions for the centered quotient modulo scaling and one further dimension for the attachment. Each constructed image meets this open set densely and attains that bound. Distinct original components give distinct images by the inverse construction. Passing to the finite union of the larger cones cannot increase the dimension at these generic points.

## Degree comparison

In a weighted projective stack let an integral closed substack $W$ be cut by homogeneous equations of positive weights at most $E$. The sum of the weighted degrees of the irreducible components of the intersection of codimension $c$ in $W$ is at most $E^c\deg W$. Here the degree is computed with $\mathcal O(1)$. Indeed, if $W$ is not already contained, intersect with one equation nonzero on $W$. The sum of the degrees of the reduced divisorial components is at most its weight times $\deg W$ by the Cartier divisor formula. Repeat separately on every component, stopping on branches contained in the common zero set. Every maximal component of codimension $c$ must occur after exactly $c$ proper cuts on some branch. This proof allows excess components and needs no common degree for the defining equations.

Apply this bound to each larger cone. Every attaching component occurs in at least one of them with codimension $c$. Summation and the weighted cycle formula give
$$
 \frac{p_\beta}{d!}\ \le\ [m(d+c)]^c\,\frac{p_{\beta+\gamma}}{(d+c)!}.
$$
This proves (1). Adding the fixed class $\gamma$ is injective on homology classes. Summing gives the same bound for the total coefficients $a_d,a_{d+c}$.

## The actual support

Let $S=\{d>0:a_d>0\}$ and $h=\gcd S$. By the preceding construction $S$ is nonempty and closed under addition. Hence it contains every sufficiently large multiple of $h$. For example, after division by $h$ the residues modulo any one member form a subsemigroup of a finite cyclic group that generates the group, and so every residue has a representative. Adding the fixed member fills the tails of all residues.

The Fano index $r$ divides $h$. A separate [marked sphere argument](index.md) gives equality for smooth Fano manifolds. An alternative sufficient condition is Property $\mathcal O$ and a nonzero point component of the principal class, by the [coefficient theorem](../discrete/limit.md). No general identification of these two integers is used here.
