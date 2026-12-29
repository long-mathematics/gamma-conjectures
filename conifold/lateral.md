# Lateral solutions and the Gamma normalization

We finish [the two-path test](residue.md), keeping its notation. The construction uses the same elementary Laplace dual as [GGI, §2.5 and Proposition 3.4.8](https://arxiv.org/pdf/1404.6407v4#page=22). We relate its two directions to the two continuations of the **inverse** fundamental solution.

## Constructing the two columns

Let $B=T I-A$ and prescribe $v\in P H^{\rm even}$. We want $f=e^{Tt}s(t)\gamma$ satisfying
$$
                         f'=B f+\mu f/t .
$$
Solve for a column $H$ holomorphic at $u=0$ by
$$
          (u+B)H'=-(I+\mu)H,\qquad B H(0)=-\mu v .       \tag{7}
$$
The complement of $P$ in $H(0)$ is determined since $P\mu P=0$. With $H=\sum h_j u^j$, impose $P(j+1+\mu)h_j=0$ to determine $P h_j$ and use
$$
              (j+1)B h_{j+1}=-(j+1+\mu)h_j
$$
for the next complement. The steps have bounded norm, giving convergence near zero. The only other potential singularities are $u=\lambda_j-T$ for eigenvalues $\lambda_j\ne T$. At infinity the coefficient matrix is $O(1/u)$, giving polynomial growth on rays and uniformly on closed angular intervals free of singularities.

Choose all sufficiently small positive angles $\alpha$, or all sufficiently small negative ones, avoiding every nonzero singularity. Define
$$
      f_\pm(t)=v+\int_0^{\infty e^{i\alpha}}e^{-ut}H(u)\,du,
                     \qquad |\arg t+\alpha|<\pi/2 .          \tag{8}
$$
Here $+$ uses $\alpha>0$. Integration by parts gives the required equation using (7). Contour rotation identifies the integrals for angles of the same sign on their overlaps. Each defines a strong solution on a sector of width greater than $\pi$ slightly displaced from the positive $t$ axis, with $f_\pm=v+O(1/t)$ on closed subsectors. Write $\gamma_\pm(v)=e^{-Tt}M(t)f_\pm(t)$, constant by flatness.

## Which continuation measures the column?

Write $\mathcal R_\pm$ for the two matrices in (5) of [the residue calculation](residue.md). We claim
$$
                        \gamma_\pm(v)=\mathcal R_\pm v .   \tag{9}
$$
For $\Re\lambda$ large multiply the equality $M(t) f_\pm(t)=e^{Tt}\gamma_\pm(v)$ by $e^{-\lambda t}$ and integrate from 1 to infinity. By (8) and absolute convergence this gives
$$
 \frac{e^{-(\lambda-T)}}{\lambda-T}\gamma_\pm(v)
         = L(\lambda)v+
            \int_0^{\infty e^{i\alpha}} L(\lambda+u) H(u)\,du .
                                                               \tag{10}
$$
For the plus sign continue with $\Re\lambda\ge T$, $0<\Im\lambda<\delta$. Choose $\delta$ and $\alpha>0$ so small that for $\Re(\lambda+u)$ up to the largest real part of the spectrum, $\Im(\lambda+u)$ lies strictly below every positive imaginary part of a spectral point. It is strictly positive. Thus the paths $\lambda+u$ continue the same upper branch, with no collisions. On the tail $\Re(\lambda+u)$ is large and the cutoff in $L$ supplies exponential decay by its defining integral. The lower path is identical with imaginary parts reversed.

Now approach $\lambda=T\pm i s$ as $s\downarrow0$. For small $u$ on the ray we have $|u\pm i s|\ge c(|u|+s)$. By (5) and analytic $H$ the integral in (10) is $O(1+|\log s|)$, since away from zero the chosen ray stays clear of all other singularities. Multiplying by $\pm i s$ proves (9). In particular the vectors $a_\pm$ in [the statement](residue.md) are exactly $\gamma_\pm(p)$, because $\mathcal R_\pm P=\mathcal R_\pm$ and $P1=p$.

## Uniqueness on a wide sector

Here are details to exclude invisible exponentially small terms. Suppose $f'=B f+\mu f/t$ is polynomially bounded on a sector of opening greater than $\pi$. On slightly smaller closed subsectors it tends to a common $v\in\ker B$, with $O(1/t)$ error. Indeed a bound $O(|t|^k)$ implies the derivative bound $O(|t|^{k-1})$ by Cauchy, so $Q f=O(|t|^{k-1})$ for $Q=I-P$ by invertibility of $B$ on the complement. The equation $(P f)'=P\mu Q f/t$ then improves the bound on $P f$ to $O(1+|t|^{k-1})$ for $k\ne1$, or $O(1+\log |t|)$ for $k=1$. Iterate, bounding a logarithm by a half power. Once bounded, $Q f=O(1/t)$ and $(P f)'=O(1/t^2)$. Integration along rays and arcs proves the common limit.

If the limit is zero, $f$ vanishes. For detail, start with a bounded closed subsector of angles still spanning more than $\pi$ and $|t|\ge R$. For an arbitrary integer $N\ge1$ use $N$ successive angular shrinkages of size $b/N$ on each side, increasing the inner radius at each step by a factor $1+b/N$. Choose fixed $b$ small enough to leave opening greater than $\pi$. Write $\|f\|_j$ for the supremum of $|t|^j|f|$ on the $j$th domain. On the next domain, Cauchy on circles of radius $b'|t|/N$, $b'$ sufficiently small, gives
$$
        \|Q f\|_{j+1}\le C N\|f\|_j,\qquad 0\le j<N .
$$
The weight variation is bounded since $j\le N$. Integrating the equation for $P f$ from infinity gives $\|P f\|_{j+1}\le C\|Q f\|_{j+1}/(j+1)$. Thus $|f|\le\|f\|_0(C'N/|t|)^N$ on a common final sector beyond $R e^b$. Choosing $N$ proportional to $|t|$ with small constant gives exponential decay there. After rotation this sector contains the closed right half-plane outside a disk. The integral of $e^{wt} f(t)$ on an upward vertical line sufficiently far right is holomorphic for $|\Im w|$ small. Moving the line arbitrarily far right shows it is zero for small real $w$. By the identity theorem it is zero for all real $w$, so Fourier uniqueness gives $f=0$.

If the strong estimate holds with any class $\gamma$, apply this result to compare its normalized solution with (8) at the same limit. The overlap with each lateral sector still has width greater than $\pi$, by taking small angles. Thus $\gamma=\gamma_+(v)=\gamma_-(v)$. Conversely if the two classes agree, their common solution is bounded on a sector centered at zero of width greater than $\pi$ by the union of the two estimates. For the Gamma class the rank is one, so $v=p/C$ by (9) and [the scalar result](residue.md#scalar-asymptotics). This proves (2).

## Local invariance and the scalar obstruction

For a divisor direction $D$ put $C_D=D\star_\tau$. On the initial right half-plane $\partial_D M=t M C_D$, hence $\partial_D L=-L' C_D$. The simple eigenvalue derivative is $T'_D p=C_D p$ by [divisor flatness](weights.md#shape-of-the-growth-rate). Choose a local analytic branch with a fixed continuation path bypassing the other eigenvalues. At fixed small $w$ differentiate $wL(T+w)$ with the moving argument. Its derivative kills $p$, since it is $wL'(T+w)(T'_D-C_D)$. Passing to the holomorphic limit in (5) gives
$$
              (\partial_D\mathcal R)p=0,\qquad
              \partial_D(\mathcal R p)
                    =\mathcal R\,\partial_D p
                    =\frac{\partial_D g}{2g}\,\mathcal R p. \tag{11}
$$
The second equality uses $P=(p,-)p/g$. At nearby real parameters $T$ stays the scalar branch by continuity under positive weights. The fixed path may change its position relative to other eigenvalues, but for the **rank** one can always take its part outside a small disk around $T$ in $|\lambda|>T$. For example bypass intervening real points by small upper semicircles with real parts bounded strictly above $T$. This stays in the exterior for small real perturbations. In the disk the pole coefficient is single-valued by (5). Thus the rank of this continued column is the same scalar $C$ throughout the neighborhood by (6) of the residue calculation. Taking rank in (11) proves local constancy of (3).

Finally, if (2) holds the strong solution with $v=p/C$ has limit $v$ after exponential normalization on both imaginary rays. Pair its values at $t$ and $e^{\pi i}t$ for $\arg t=-\pi/2$. The exponentials cancel. Unitarity and anticommutation of $e^{\pi i\mu}$ with $\rho$ give
$$
 (v,v)=(e^{\pi i\mu}e^{-\pi i\rho}\widehat\Gamma_X,\widehat\Gamma_X)
        =(2\pi)^n\chi(\mathcal O_X)=(2\pi)^n .
$$
For the middle equality use the Gamma reflection formula on each Chern root and Hirzebruch–Riemann–Roch, as in [GGI, Lemma 3.4.6](https://arxiv.org/pdf/1404.6407v4#page=21). The last equality uses Kodaira vanishing. This proves $\mathcal N=1$ with the unscaled calibration used here.
