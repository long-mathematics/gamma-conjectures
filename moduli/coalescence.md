# Two columns at the real collision

This note supplies the endpoint argument for [the discrete comparison](coefficients.md). Let $c_0>0$ and suppose the smaller chamber has a simple rightmost satellite. At $c=c_0$ there are **two distinct reduced points** with the largest real part, both with critical value $T$. The [classification](README.md) gives strict inequalities against all other points there. Indeed $c_0<c_*$, so (2)–(3) are unramified and the uniqueness comparison among satellites still applies. Write $d=\dim X$, $R=c_1\cup$ and $\mu$ for the centered grading.

We claim that the limit
$$
 \lim_{t\to+\infty}t^{d/2}e^{-Tt}J_X(\tau+c_1\log t,1)
$$
exists and is the sum of **nonzero** multiples of $\widehat\Gamma_X$ and $\widehat\Gamma_X\operatorname{Ch}(V)$ of [the two chambers](class.md). This addresses a collision of critical values. We do not define a simple principal line there.

## Uniform removal of the first-order term

Use the local parameter $s=\log c$ with $q_1=1$, and abbreviate $A=c_1\star$, $C=\xi\star$. The calibrated flat matrix and its inverse are
$$
 F=S(\tau,1/t)t^\mu t^{-R},\qquad M=F^{-1}.
$$
Then
$$
 F_t=(-A+\mu/t)F,\quad F_s=-t C F,\quad
 M_t=M(A-\mu/t),\qquad M1=t^{d/2}J_X(\tau+c_1\log t,1)
$$
by [GHIKLS, (24) and the proof of Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=29). Compatibility gives $A_s=C+[C,\mu]$.

Let $P(s)$ have columns the primitive idempotents, without normalizing their norm, so $P^{-1}1$ is the all-ones column. These columns are holomorphic locally because the points are reduced and the algebra is their product. Put
$$
 U=P^{-1}AP=\operatorname{diag}(u_i),\quad
 D=P^{-1}CP=\operatorname{diag}(d_i),\quad
 B=P^{-1}\mu P,\quad H=P^{-1}P_s .
$$
We have $B_{ii}=0$ by skew-adjointness for the Poincaré pairing and orthogonality and nondegeneracy of the idempotent lines. For $i\ne j$ compatibility gives
$$
 (u_j-u_i) H_{ij}=(d_i-d_j) B_{ij}.
$$
At a collision of distinct points we have $d_i\ne d_j$. In fact $d_i=y_i$ under the toric divisor correspondence, also seen by differentiating the eigenvalue, $d_i=\partial_s u_i=y_i$. The pair $(u_i,y_i)$ recovers $(x_i,y_i)$. Consequently $K_{ij}=B_{ij}/(u_i-u_j)$ extends through every collision in this neighborhood by $-H_{ij}/(d_i-d_j)$. The eigenvalue functions of distinct points cannot agree identically by the derivative identity. Put $K_{ii}=0$.

For $t$ large let $Y=MP(I+K/t)$. Multiplying out the derivative gives
$$
 Y_t=Y(U+E),\qquad \|E(t,s)\|\le C_1/t^2 .
$$
Indeed the first-order coefficient is $[U,K]-B=0$. All bounds are uniform on a small compact real parameter interval, including the coincident values.

## The leading columns

Write $r(s)=\max_i\operatorname{Re}u_i(s)$ and $Z=e^{-t r(s)}Y$. Right multiplication by $e^{(t-v)(U-rI)}$ is contractive for $t\ge v$ in the Euclidean operator norm. Variation of constants and Gronwall therefore give a uniform bound on $Z$ using $\int_{t_0}^\infty C_1/v^2\,dv=C_1/t_0$. A column with $u_i=r$ has derivative $O(t^{-2})$. Its limit exists, uniformly on the closed side where it leads, hence is continuous up to the wall. At a fixed parameter any column with $\operatorname{Re}u_j<r$ tends to zero by the same integral formula, since the forcing is integrable and the corresponding exponential decays.

At the wall the two limiting leading columns are independent. To see this first choose the normalized fundamental solution $Z(t_0)=I$ at large $t_0$. Its two column limits differ from the corresponding coordinate vectors by at most $O(1/t_0)$. The actual normalized fundamental solution differs by a fixed invertible left multiplier, so independence persists. Finally $e^{-rt}M1=Z(I+K/t)^{-1}P^{-1}1$ has limit the sum of these columns. By continuity from the separate leading sides and [GHIKLS, Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30), their lines are exactly the ones claimed. Neither contribution disappears.

The same proof works for a locally split small quantum algebra whenever the coalescing idempotents are distinguished by a divisor and the leading columns can be approached individually. One may use different divisors to remove different off-diagonal entries.
