# A family with a large base degree

Consider [Sayed Barez, *Undecidable Rationality of Smooth Fano Varieties*, v1, §§6–7](https://hexagonmath.org/pdf/2612.07048v1#page=8). We only use the multidegrees and numerical constraints in (12), (16) and (17). The argument applies to any smooth complex complete intersection with those data. It requires no arithmetic undecidability assertion or generality condition on the defining coefficients beyond smoothness.

In the notation of that construction there are $h$ equations in $\mathbb P^b\times\mathbb P^m$ with bidegrees
$$
        (k_0,2)\quad(h-1\ \text{times}),\qquad (d+k_0,2).
$$
Here $k_0\ge4$, $d=q_{\rm prime}\ell$, and $b+1=d+hk_0+I_{\rm F}$ where $I_{\rm F}\ge1$ is the intended Fano index. The numerical choices there give $m+1-2h>1$ divisible by $I_{\rm F}$. In particular $m+1=a+r_{\rm aux}$ with $a=hn$ in the source's notation and $r_{\rm aux}\ge b+a+h$. Both residual coefficients are strictly positive, the dimension is at least three, and the ambient hypotheses of [the theorem](README.md) hold.

If $I_{\rm F}>1$ the scalar shift vanishes. If $I_{\rm F}=1$, only the base contributes. Write $S=d+hk_0$, so $K_1=S+1$. For any integer $v\ge1$ we have
$$
      v^v/v!\ge 2^{v-1},
$$
since the ratio of consecutive left sides is $(1+1/v)^v\ge2$. Thus $D_1/C_1\ge 2^{S-h}$. We have $S\ge4h+1$, so
$$
                 2^{S-h} > S+3=K_1+2.
$$
For example at $S=4h+1$ this is $2^{3h+1}>4h+4$ for $h\ge1$, and increasing $S$ preserves it. This proves [the sufficient condition (7)](modulus.md).

Consequently the modulus result holds for all positive real parameters in every index. At the origin this gives the original Property $\mathcal O$, Gamma I and, by [the discrete argument](../discrete/limit.md), the Apéry limit with the hypotheses there. The scalar identity, principal class and spectral bound depend only on the bidegrees. The rationality of an individual fiber plays no role.
