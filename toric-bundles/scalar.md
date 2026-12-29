# Identifying the scalar conifold value

Use (3)–(6) of [the fan calculation](fan.md). Let $S(y)=\sum_i x_i(y)$ and $N_i$ be independent Poisson variables of means $t x_i(y)$ for real $y,\lambda$ and $t>0$. The scalar part of (4) gives the exact identity
$$
 P_X(t;\lambda)=e^{t S(y)}
 \sum_\beta g_\beta e^{\theta(y)\cdot\beta}t^n
                  \Pr\{\mathsf B(N+\ell)=0\}.                 \tag{7}
$$
Indeed a surviving tuple $k$ has $k_i\ge0$ and unique $d$ with $Dd=k+\ell$ by the lattice sequence. Its contribution has scalar denominator $\prod k_i!$ and
$$
          \theta(y)\cdot\beta+\sum_i w_i(y) k_i
                     =\tau\cdot\beta+v^\mathsf T d.
$$
Its anticanonical degree is $n+\sum_i k_i$.

Here and below one can first group $\beta$ by $n$ and the linear functional it defines on the direction space of $A$, incorporating the weight at any chosen origin of $A$ into the coefficient. In a group the vector $\mathsf B\ell$ is constant by the direction hypothesis. For each $k$ the remaining weight on the total parameter space is common and positive for real parameters. Thus the stipulated nonnegativity transfers, including after grouping on the new space. If the base coefficients are nonnegative class by class, so are the total ones. We use grouped sums in probability measures below.

## Upper and lower bounds

By Hölder and the logarithmic limit, $T_Y$ is convex on $A$. The function $G=S+T_Y\circ\theta$ is proper since $S\ge c_0 e^{h(y)}$ with $c_0>0$, and has positive definite Hessian since the rays span, $x_i>0$ and $T_Y$ is analytic and convex. Thus there is a unique minimizer $y_0$, and it depends real analytically on $\lambda$ with local holomorphic continuation by the implicit function theorem. At the minimizer write $x=x(y_0)$ and $m_*=\nabla_y(T_Y\circ\theta)(y_0)$. Then
$$
                               \mathsf B x+m_*=0 .
$$
Equation (7) and the base rate immediately bound the upper logarithmic rate by $G(y_0)$.

For the lower bound give the grouped degrees the probability weights proportional to $g_\beta e^{\theta(y_0)\cdot\beta}t^n$. For every fixed $\delta>0$ the probability that $|\mathsf B\ell/t-m_*|\le\delta$ tends to one. Indeed the logarithmic moment generating function of $\mathsf B\ell$ divided by $t$ tends at $u$ to
$$
 T_Y(\theta(y_0+u))-T_Y(\theta(y_0)).
$$
Its gradient at zero is $m_*$. Exponential Markov bounds at small positive and negative multiples of each coordinate vector give the claim.

For any such degree take a nearest integer vector $k'$ to $tx$. Its defect $\mathsf B(k'+\ell)$ is integral of norm $O(1+\delta t)$. Subtract the defect in a fixed unimodular cone basis from the coordinates of $k'$ on that cone. This gives an integral $k$ satisfying the constraint with $|k-tx|\le C(1+\delta t)$. For small fixed $\delta$ and large $t$ it is strictly positive. Stirling bounds the logarithm of its Poisson probability from below by
$$
 -t\sum_i \left[\frac{k_i}t\log\frac{k_i}{t x_i}-\frac{k_i}t+x_i\right]
                  -O(\log t)\ \ge\ -C'\delta^2t-O(\log t).
$$
The estimates are uniform over the selected degrees. Substituting in (7), taking the lower limit, then sending $\delta$ to zero proves
$$
                  \lim_{t\to\infty}t^{-1}\log P_X(t;\lambda)=G(y_0).
$$
The same proof applies over a point with zero defect before rounding and deterministic base degree.

For nonnegative $p_j$ with $P(t)=\sum p_j t^j/j!$, the upper logarithmic rate equals $\limsup p_j^{1/j}$ when the latter is finite. The upper bound is by an exponential majorant. For a lower bound use $t=j/L$ on a subsequence with $p_j\ge L^j$ and apply Stirling for each positive $L$ below the limsup. Finiteness here follows from (5) and the factorial estimate. This identifies (2) with precisely the inverse radius in the conjecture. It also proves its local holomorphic extendibility.
