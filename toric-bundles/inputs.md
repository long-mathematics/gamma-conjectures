# Inputs for the toric bundle theorem

## Local uniformity at a simple value

We give an elementary observation about the parameter dependence of the strong condition. Fix a real parameter $\tau_0$ where the flat section has moderate growth on an enlarged sector after normalization by $T_0$, a **simple** eigenvalue of $A=c_1(Y)\star_{\tau_0}$. Then the same estimate holds locally uniformly in complex divisor parameters after continuing this eigenvalue. Other eigenvalues need not be simple or ordered by real part.

Write $t=1/z$ and $F=e^{T(\tau)t}s_Y(\tau,1/t)$ with the continued simple root $T$. Along bounded lifted angles the divisor flat equation for $F$ has coefficient $t(\partial_D T-D\star_\tau)$ in each constant direction $D$. Transport along a short straight segment from $\tau_0$ therefore gives
$$
         |F|\le C|t|^{M_0}\exp(C'|\tau-\tau_0||t|)
$$
on the initial sector for $|t|\ge1$. Pick a finite sequence of rays $t=re^{i\varphi}$ in that sector whose extremes still enclose a sector $|\arg t|\le\pi/2+\epsilon$ and whose successive gaps are less than $\pi$. Avoid angles with $\Re(e^{i\varphi}(T_0-u))=0$ for any other eigenvalue $u$. On each selected ray the equation is
$$
        \frac{dF}{dr}=\left(B+\frac{\mu_Y}{r}\right)F,\qquad
                       B=e^{i\varphi}(T(\tau)-A(\tau)).
$$
Split by the spectral projectors into one zero line, a stable part and an unstable part. The two nonzero parts have evolution bounded by $C e^{-c|r-s|}$ forward and backward respectively, uniformly near $\tau_0$, for example by fixed resolvent contours. On the zero line the constant evolution is the identity.

Here are details justifying removal of the small exponential loss. Start at a large $R$. Use variation of constants from $R$ on the stable and zero parts, and integrate backwards from infinity on the unstable part. The boundary term there vanishes by the previous bound after shrinking $|\tau-\tau_0|$. The resulting integral equation has the form $F=F_0+KF$, with $F_0$ uniformly bounded for fixed $R$ and kernel given by the projected evolutions times $\mu_Y/s$. It is a contraction on the space with norm $\sup_{r\ge R}(R/r)^M |F(r)|$ for large $M$ then large $R$. In fact the zero component costs $C/M$, the stable part $C/(cR)$ and the unstable part at most $2C/(cR)$ using $(s/r)^M\le e^{M(s-r)/R}$ for $s\ge r$, $M/R<c/2$. It is also a contraction with weight $e^{-c(r-R)/2}$ for large $R$, with cost $O(1/R)$ for all three parts. The polynomial solution belongs to this exponential space, as does the given section by the initial small-loss bound. By uniqueness they coincide. This proves a uniform polynomial bound on the selected rays. On intermediate sectors apply the maximum principle to each component divided by $t^M$ for a common large integer $M$, with a temporary damping factor $\exp(-\delta(e^{-i\varphi_*}t)^p)$ about the sector bisector. Choose $1<p<\pi/(\text{angular gap})$ and let $\delta\downarrow0$. This proves the observation.

With nonnegative grouped scalar coefficients and positive finite inverse radius, the scalar rate is the logarithmic limit by [the finite-window proof](../conifold/weights.md#first-proof-of-the-root-limit) through the matrix observation and [the Stirling step](../sections/scaling.md#a-weaker-scalar-input). The inverse radius is continuous by comparison of weights $e^{\pm C|\tau-\tau_0|k}$ in degree $k$ and is an eigenvalue by [the same row recurrence and Pringsheim](../conifold/weights.md#the-coefficients). It therefore follows the simple branch locally if it equals $T_0$ at $\tau_0$. These facts justify using pointwise strong estimates at simple scalar values throughout an affine space in the hypotheses of [the theorem](README.md).

## Bases and iteration

* Over a point the hypotheses hold with $T=0$. The theorem recovers the positive toric phase and gives local uniformity for all real parameters, including at coincidences of critical values.
* On a flag variety at arbitrary positive parameters the conifold value is the simple strictly rightmost Perron eigenvalue and the Gamma class is principal by [the argument with Chow's mirror](../sections/flags.md#the-lie-theoretic-chart). See [Chow, §§5–7](https://arxiv.org/pdf/2501.13221v3#page=19) and [GHIKLS, Remark 5.15(2)](https://arxiv.org/pdf/2405.16979v4#page=23) for the passage to the strong estimate. Scalar positivity follows, for example, by [Johnston, Theorem 1.1](https://arxiv.org/pdf/2501.01408v3), since the anticanonical bundle is generated and has a smooth member. The preceding observation provides complex local uniformity. Products of such factors satisfy the hypotheses by [tensor products](../sections/flags.md#products-and-toric-factors), as do products with toric factors.
* On an anticanonical line $A=\tau_0+\mathbb R\rho$ one only needs the scalar hypotheses and the strong estimate at $\tau_0$, even if the value is multiple. Indeed with $L=e^u$ the period at $\tau_0+u\rho$ is $P_Y(tL;\tau_0)$, and [anticanonical scaling](../sections/scaling.md#proof) gives $Z_{Y,\phi}(\tau_0+u\rho,z)=L^j Z_{Y,\phi}(\tau_0,z/L)$ for $\phi$ of codimension $j$. This gives the local complex extension after decreasing the angular width. It includes the corresponding lines through the parameters covered by [the complete intersection argument](../sections/README.md) whenever the scalar hypotheses there hold.
* The output hypotheses are exactly the input hypotheses for a further toric bundle with compatible directions. In particular **any Fano tower of these bundles over a product of flags** satisfies the strong modified conjecture at all real divisor parameters. The intermediate spaces are Fano by the fixed-section argument. The hypotheses at a non-simple output need no correction to run the next step.

## Mixed signs

Take $Y=Q^3\times Q^3$ with the two hyperplane classes $H_1,H_2$. Let $X$ be the quotient projective bundle of $\mathcal O(H_1-H_2)\oplus\mathcal O$. Neither summand is below the other for the nef order. After tensoring by $\mathcal O(H_2)$, the two summands are generated, so the new tautological class $P'=P+H_2$ is generated and relatively very ample. The total anticanonical class is $2P'+2(H_1+H_2)$, ample by the resulting embedding into a product with projective space. At zero the phase is
$$
        e^y+e^{-y}+3\sqrt[3]{4}\,(e^{y/3}+e^{-y/3}).
$$
Indeed the scalar coefficients on a quadric threefold are $(2d)!/(d!)^5$ in degree $3d$ by [the hypersurface transform](../sections/lefschetz.md), giving the factor $3\sqrt[3]{4}$ by Stirling. The minimizer is zero. Thus the scalar inverse radius is $2+6\sqrt[3]{4}$ and the Gamma section satisfies the enlarged-sector estimate there. No spectral ordering for the total space was used.
