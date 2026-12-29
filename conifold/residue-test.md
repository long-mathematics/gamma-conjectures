# Testing the two continuations past a rank-zero pole

The [numerical check](residue.py) uses the projective bundle $X=\mathbb P_{\mathbb P^2}(\mathcal O\oplus\mathcal O(2))$ with parameters $q_1=1$ and $q_2=c$ and real logarithms. It computes the full transforms, including the components where the largest eigenvalue is visible. See [the output](residue.log). The underlying formula for the expected exceptional class is in [the real chamber calculation](../moduli/README.md). This test is separate from that calculation. It uses the small quantum connection and continuation through the complex plane.

## Matrix input

Write $H$ for the base hyperplane, $Y$ for the tautological quotient class and $E=Y-2H$. The classical frame is
$$
                         1,\ H,\ Y,\ H^2,\ HY,\ H^2Y .
$$
In the quantum monomial frame write $x,y$ for $H,Y$. The relations are $x^3=(y-2x)^2$ and $y(y-2x)=c$ by the [toric mirror](../moduli/README.md#the-basic-comparison). The respective quantum monomials give the displayed classical basis with $H^2$ replaced by $H^2-E$.

For the last assertion use the hypergeometric $J$-column and divisor derivatives as in [the tangent argument](../moduli/base.md#the-hypergeometric-modification-on-tangent-vectors). At degree $(d,e)$ they insert $H+dw$ and $Y+ew$ in the column with spectral variable $w$. For two derivatives the only correction in the selected monomials is from $(1,0)$ and two $H$ derivatives. Indeed the hypergeometric factor there starts with $-E/w^2$ from $E(E-w)/(H+w)^3$, and terms with $d+2e=2$ have either $d=0$ or a negative toric index costing one more inverse power. The columns have no positive powers, so their constant terms are the quantum products. Applying a $Y$ derivative after the two $H$ derivatives adds no derivative of the correction, which only depends on $q_1$. In degree $(1,0)$ the remaining term is $-EY=0$. In $(0,1)$ the two $H$ derivatives bring no powers of $w$, and the other positive degrees through degree three with $d>0$ all have a negative toric index. Thus the top monomial is the classical point.

## Initialization and transport

Use [the notation of the two-path test](residue.md). To avoid the cutoff in (4) compute
$$
          F_2(\lambda)=\int_0^\infty e^{-\lambda t}t^2M(t)\,dt .
$$
This converges initially for large real $\lambda$, since $M=t^{3/2}e^\tau t^\rho U(t)$ and $U$ has poles of order at most three. For each column of codimension $m$ set $U_k$ equal to zero for $k<-m$ and the identity column for $k=-m$. For $k>-m$ use
$$
                 (k+m+\rho)U_k|_m=(U_{k-1}A)|_m .
$$
This is [the homogeneous recursion](../sections/lefschetz.md#a-coefficient-bound-with-a-free-input) and determines the entire calibration at zero. The series for $F_2$ multiplies each $U_k$ on the left by
$$
        e^\tau\Gamma(k+9/2+\rho)\lambda^{-k-9/2-\rho}.
$$
For transport, $F_2'(\lambda)(\lambda I-A)=F_2(\lambda)(\mu-3I)$. Thus the Taylor matrices at $\lambda$ are given by
$$
         B_{j+1}=B_j(\mu-(3+j)I)(\lambda I-A)^{-1}/(j+1).
$$
At a simple value $u$, taking $(\lambda-u)^3F_2(\lambda)1/2$ recovers the pole coefficient of $\mathcal J$ in the limit. Indeed $F_2$ differs from $L''$ by an entire matrix.

## Controls

At $c=1/64,1/8$ there is a larger positive real eigenvalue. Both paths continue past it to the conifold value. As a negative control the larger pole is detected separately with rank zero and its column agrees after normalization with
$$
        \widehat\Gamma_X\frac{e^{-2\pi iH}-e^{2\pi i(H-Y)}}{2\pi i}
$$
by the expected divisor sequence for $\mathcal O_E(-H)$. At $c=1$ the conifold value is already rightmost. For all three parameters the check compares the two results at $T$ with the full Gamma vector and compares the scalar coefficient with $g=(P1,1)$ obtained directly by spectral projection. The different contours use different step sizes and truncation orders. The numerical tolerances are consistency tests. Midpoint arithmetic, omitted Taylor tails and the finite distance to the pole preclude a rigorous error claim.
