# Two checks of the selected factor

The [exact checks](algebra.py) compare the functional in [the algebra presentation](ring.md) with the proposed [Jacobian formula](pairing.md) using rational matrices and quadratic numbers. See [the transcript](algebra.log). In both checks the commutative algebra is reduced, verified by invertibility of the regular trace matrix. For a polynomial $K$ giving the predicted reciprocal weight on every factor we check on a basis that
$$
                     \int_X K\star h=\operatorname{Tr}(h\star).
$$
This tests all weights simultaneously, since the right side sums the values on all factors. The left side uses only the classical integral of top-degree basis monomials after reduction.

## A double conifold value

On the [projective threefold bundle](../conifold/residue-test.md) over $\mathbb P^2$, set $q_1=1$ and $q_2=c=3125/4096$. Write $A$ for the base hyperplane, $\xi$ for the tautological quotient and $x=\xi-2A$. Suppress the quantum multiplication signs. The equations at a character are
$$
          A^3=x^2,\qquad x(x+2A)=c,\qquad u=5A+2x.
$$
Here $u$ is the Euler value. All factors have nonzero $A$ and $x$. Putting $w=x/A$ gives $A=w^2$, $x=w^3$ and
$$
  4096(w^5(w+2)-c)=(16w^2+20w-25)
                         (256w^4+192w^3+160w^2+100w+125).
$$
The two roots $w_\pm=5(-1\pm\sqrt5)/8$ of the quadratic both give $u=125/32$. The Euler characteristic polynomial translated by $125/32$ is
$$
 v^2(65536 v^4+1273856 v^3+9280000 v^2+31250000 v+48828125)/65536,
$$
so this value has multiplicity exactly two. The positive root gives the minimum of $x+c/x+3x^{2/3}$ on $x>0$. The negative root gives a different joint divisor character. The logarithmic derivative of $x-c/x+2A$ on the base branch is
$$
                        J=x+c/x+4A/3 .
$$
The base weight is $1/(3A^2)$ by the idempotent polynomial for $A^3=x^2$ at fixed $x$. Thus $K=3A^2 J$. The two weights are $1/(2w_\pm^6(3w_\pm+5))$, of opposite signs.

The code reduces to $A^i x^j$ with $i<3,j<2$, top integral $\int_X A^2 x=1$, checks all six traces and normalizes both common eigenvectors independently by evaluation. By [the saddle result](saddle.md) the normalized Gamma limit is on the **positive** joint line alone. The two-dimensional spectral projector for $u$ does not specify this line.

## A bundle with incomparable twists

For the [mixed-sign example](inputs.md#mixed-signs) over $Q^3\times Q^3$, let $s,t$ be the two base hyperplanes, $x=\xi-s+t$ and $y=\xi$. At unit parameters we obtain
$$
        xy=1,\qquad s^4=4xs,\qquad t^4=4yt,\qquad y=x+s-t.
$$
Here we use the [quadric product](../odd-lines/README.md) for each factor, scaled by its degree parameter. At fixed $x$ the two scalar equations have simple roots including zero. The weights on the base multiply, giving $4/((4s^3-4x)(4t^3-4y))$ by interpolation and the two degrees of the quadrics. The logarithmic derivative of $x-1/x+s-t$ along the corresponding branches is $J=x+y+(s+t)/3$, including the zero branches. Take $K=(4s^3-4x)(4t^3-4y)J/4$. The code checks all 32 traces on the rectangular basis $s^i t^j x^k$, $i,j<4,k<2$, with top integral $4$.

At the positive saddle $x=y=1$ and $s=t=\sqrt[3]4$. Hence (22) gives
$$
             C_X=\frac{1}{6(2\pi)^{7/2}\sqrt{2+2\sqrt[3]4/3}}.
$$
The last diagnostic sums the scalar series using the squared coefficients of a univariate product, exploiting the equality of the two quadric parameters. Indeed, with quadric degrees $i,j$ and nonnegative fiber indices $k,l$, the constraint is $i+k=j+l$. It compares two cutoffs at each scale with the predicted constant. Its ratios are floating point observations without a rigorous bound on the discarded terms. The tests check the small algebra and asymptotic normalization and do not establish the geometric cone comparison.
