# Property $\mathcal O$ after a scalar shift on a maximal flag quotient

29 December 2026. Proposed proof with AI assistance. Independent review is pending.

**Claim.** Let $X=G/P$ be a complex rational homogeneous space of Picard rank one, with ample generator $D$ and $c_1(X)=K D$. Take a smooth complete intersection $Y$ of positive dimension in the expected codimension, of degrees $d_j>0$ with $\sum_j d_j<K$. Then the original Property $\mathcal O$ and Gamma Conjecture I hold for $Y$. This includes index-one residual class, all maximal parabolics including exceptional types, and arbitrary numbers of linear sections allowed by the dimension and index. The spectral comparison also holds at every positive weight $q$ for the generator, with real logarithm.

The [flag argument](perron.md) already gives the principal line, the simple rightmost eigenvalue, and the assertion on the spectral radius when $K-\sum d_j\ge2$. We treat $K-\sum d_j=1$. If $Y$ is a curve, it is a connected Fano curve and hence $\mathbb P^1$, with Euler values $\pm2$ at all ones, each simple, and with actual index two. Its degree for $D$ is two, so at weight $q$ the values are $\pm 2q$. In what follows $\dim Y\ge2$.

## A positive block on the ambient variety

Put $N=\dim X$, $M=D\star_X$ at weight one, $\lambda$ its positive Perron eigenvalue, and
$$
            A=\lambda^K,\qquad g=[q]\,\operatorname{rk} J_X(q,1).
$$
The Schubert curves of degree one in the minimal projective embedding are lines. Through every point there is a line by transitivity. They are free since the tangent bundle is generated, so $K\ge2$. The space of lines through a fixed point has pure dimension $K-2$ by the smooth evaluation of one-pointed maps, and embeds into the projective tangent space by the direction of the line. Hence $K\le N+1$. Write $L$ for the variety of all lines in $X$ and $S$ for the universal two-plane from the Grassmannian of lines of the embedding. It suffices to work with the total fundamental cycle if there are several components.

By [the coefficient calculation (26)](symbols.md#a-scalar-coefficient-of-a-divisor-power) and degree, the matrix
$$
                    R=M^K-g I
$$
is nonnegative and is multiplication by the **classical** $D^K$. The scalar $g$ is positive. More explicitly, with $e=\int_X D^N$ and two-point invariants in line degree,
$$
   e g=\langle D^{K-1}, D^N\rangle_1
        =\int_L h_{K-2}(S^\vee)h_{N-1}(S^\vee).               \tag{27}
$$
Here $h_a$ is the complete homogeneous symmetric polynomial in the two roots. For the first equality $D^{\star(K-1)}=D^{K-1}$ by degree, and the divisor axiom removes the final divisor. For the second, the universal curve is the projective bundle of lines in $S$. The two-pointed moduli map to its fiber square over $L$ by the two evaluations on the source line, with degree one on each component. Indeed distinct marks are the open dense part and coincident marks require only a three-pointed contracted twig. The free maps have the ordinary fundamental class. Push each hyperplane power down the projective bundle to obtain the formula. For positivity, fixing the second point leaves the family of lines through it. On this family $S$ contains the constant line of that point, and $h_{K-2}(S^\vee)$ restricts to the top power of the hyperplane of directions. Its degree is strictly positive.

If $N\ge K$, write $a$ for the diagonal coefficient of $R$ at $D$, the unique Schubert divisor. Similarly
$$
            e a=\langle D^K,D^{N-1}\rangle_1
                 =\int_L h_{K-1}(S^\vee) h_{N-2}(S^\vee).
$$
For $N=K$ this is exactly (27). For $N\ge K+1$ the difference $e(a-g)$ is
$$
            \int_L s_{(N-2,K-1)}(S^\vee)\ \ge\ 0.
$$
This is the two-row determinant identity. The Schur class is the class of a Grassmannian Schubert variety, and a general translate meets the line cycle properly with nonnegative degree. Thus $a\ge g$.

The Schubert matrix $M$ is irreducible by [Cheong–Li](https://arxiv.org/pdf/1412.2475v5#page=10). Every edge advances codimension by one modulo $K$. On each nonempty residue class of codimensions, $M^K$ is irreducible since paths between its vertices have length a multiple of $K$. Its positive eigenvector there is the restriction of the Perron vector. Removing $gI$ leaves the inter-vertex paths intact. For $N\ge K$ the residue block containing $D$ therefore has a positive self-loop for $R$ and is primitive. Its Perron root is $A-g$. Consequently
$$
     A\ge 2g\quad (N\ge K),\qquad A>2g\quad(N\ge K+1).       \tag{28}
$$
For the strict inequality the block also contains a class in codimension $K+1$, so its Perron root strictly exceeds that diagonal entry.

If $\nu\ne0$ is an eigenvalue of $M$, every eigenvector for it has nonzero part in the residue block of $D$, by the cyclic action on the blocks. Thus for $N\ge K$,
$$
              |\nu^K-g|\le A-g,\qquad
              \text{equality only for }\nu^K=A .             \tag{29}
$$
Here the restriction $\nu\ne0$ matters. If $N=K-1$, $R=0$, so $A=g$ and all $\nu^K=g$.

## Passing to the section

Put
$$
              B=\prod_j d_j^{d_j},\qquad C=\prod_j d_j!.
$$
The scalar shift at $q$ is $qgC$. If $u$ is any Euler value, set $x=u+qgC$. By [the eigenvalue test](symbols.md), $x$ is an eigenvalue of $D$ on the ambient variety at weight $Q=qB x^{K-1}$. When $x\ne0$, grading gives $x=Q^{1/K}\nu$ for some nonzero $\nu$ at weight one. Thus the alternatives are
$$
                 x=0\quad\text{or}\quad x=qB\nu^K.          \tag{30}
$$
The positive saddle in [the Perron formula](perron.md#formula) has $h_j=d_j x_*$ and $x_*=\lambda(qB x_*^{K-1})^{1/K}$, hence $x_*=qBA$. In particular $T=q(BA-gC)$ is the simple rightmost value on the full space.

For the nonzero alternative apply (29) and $B\ge C$:
$$
            |u|/q\le B|\nu^K-g|+g(B-C)\le BA-gC .
$$
Equality forces $u=T$, including the scalar case $N=K-1$. For the zero alternative we need $BA>2gC$.

* If $N\ge K+1$, this follows from (28).
* If $N=K$, some $d_j\ge2$ because the section has dimension at least two. Hence $B>C$ and (28) suffices.
* If $N=K-1$, $\sum_j(d_j-1)=\dim Y\ge2$. The inequality $d^d/d!\ge 2^{d-1}$ follows by successive ratios $(1+1/d)^d\ge2$. Thus $B/C\ge4$ and $A=g$ suffices.

There is therefore just one peripheral value and it is simple. Rotation by the actual Fano index at all ones forces this index to be one. This proves the remaining modulus assertion. Together with the Gamma line from the real comparison it gives the claim.

## Checks

The [Schubert calculation](diagonal.py) computes the blocks of $M^K$ with integer arithmetic, compares $g$ with the $D$ diagonal after subtraction, and checks the primitive block criterion in the [listed examples](diagonal.log). It also tests a stronger idea that would have simplified extension to coupled products. Subtraction of **twice** $gI$ can create a negative diagonal even away from the unit and point. For example on $\operatorname{Gr}(2,6)$ the original $M^6$ has an interior diagonal equal to $g=4$. Only the single diagonal at $D$ is needed for this proof.
