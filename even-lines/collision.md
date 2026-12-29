# Separating equal rates in type D

Use [the notation and the cut in §2](README.md). When $3$ divides $N=2n-2$, the two spinors and one line pair share a value. Their combined small quantum multiplicity is three. Section 3 already controls the anti-invariant difference. We need both remaining directions. Leading saddle asymptotics alone give only one.

## The first distinguishing term

Let $\mathcal D=T\partial_T$. The exact scalar coordinates $f$ of the rotated hyperplane $J$-function in (7) all satisfy
$$
 \mathcal D^{N+1} f=-4N^N T^N(\mathcal D+N/2)f.                       \tag{9}
$$
This follows by the ratio of consecutive $F_d$ in (7), including the minus sign from rotation and the initial nilpotence $h^{N+1}=0$.

On a closed enlargement of the integration sector the factored calibrated flat columns have expansions in inverse powers to every finite order. For the lines expand the regular germ at the principal pole one order further as many times as necessary and bound the tail on the rotated Laplace rays as in [the quadric proof](../odd-lines/). For the summed spinor move the Mellin contour across finitely many successive positive half-integers. They are simple poles. The integrals on each shifted line have polynomial remainders of arbitrarily high order by Stirling, also after logarithmic derivatives. The scalar-to-vector reconstruction by the cyclic rows only uses ordinary derivatives of fixed order and inversion of a matrix regular and invertible at $1/T=0$. Thus the statement holds for the whole factored matrix and its inverse. Derivatives of the factored remainders have the expected bounds by Cauchy's formula.

Let $a\ne0$ be a line rate, $X=aT$. Write its scalar series, and that for zero, as
$$
 f_a=c_a T^{-N/2} e^X\left(1+\frac{b_1}X+\frac{b_2}{X^2}
                               +\frac{b_3}{X^3}+O(T^{-4})\right),
 \qquad f_*=c_* T^{-N/2}(1+O(T^{-N})).
$$
For the latter, (9) forces the coefficients of orders one through $N-1$ to vanish. For the former $a^N=-4N^N$, so the same series in $X$ works for every $a$. Here are explicit coefficient rules. Put
$$
     p_j(m,h)=[X^{m-j}] (X\partial_X+X+h)^m1.
$$
Then $p_0=1$ and $p_j(m+1,h)=p_j(m,h)+(h+m-j+1)p_{j-1}(m,h)$, with zero initial values for $j>0$ at $m=0$. In particular $p_1(N+1,-N/2-i)=-(N+1)i$. Substitution in (9) gives $b_0=1$ and
$$
 b_k=\frac1{Nk}\sum_{i=0}^{k-1}b_i\,p_{k+1-i}(N+1,-N/2-i).
$$
For a polynomial evaluation of this recurrence use falling factorials $m^{\underline a}$. The identity
$$
 p_j(m,h)=
 \sum_{l+\sum_{q\ge2}(q-1)e_q=j}
 \frac{m^{\underline{l+\sum q e_q}}h^l}{l!\prod_{q\ge2}(q!)^{e_q}e_q!}
$$
follows by extracting $m![z^m]$ in $\exp(hz+X(e^z-1))$. Through $j=4$ these are finite sums over $q\le5$. Expanding gives
$$
 b_1=\frac{(N+1)(N+2)}{24},\qquad
 2b_2=b_1^2+2b_1,\qquad
 b_1 b_2+4b_2-3b_3=\frac{3(N+1)(N+2)(N-6)(N+3)}{640}.              \tag{10}
$$
The [checker](check.py) verifies these as polynomial identities over the rationals.

Now let $a$ denote the **common sum** of rates. For the line pair the individual rates are $\alpha a,\beta a$ with $\alpha+\beta=\alpha\beta=1$, since their directions differ by $2\pi/3$. The spinor pair uses $a,0$. Put $X=aT$ in both Wronskians and divide each by its own nonzero constant leading coefficient times $T^{1-N} e^X$. The expansions through degree three in $1/X$ are
$$
\begin{array}{c|rrrr}
 &1& X^{-1}&X^{-2}&X^{-3}\\ \hline
 \text{line pair} &1& b_1& b_1^2+b_1-b_2& -2b_3+b_1 b_2+2b_2\\
 \text{spinor and line} &1& b_1& b_2-b_1& b_3-2b_2 .
\end{array}
$$
For example the cubic product contribution in the first row is $-2b_3+b_1b_2$ by $\alpha^3=\beta^3=-1$. Differentiating the two series gives the additional $2b_2$. The derivative of their common power cancels. The difference vanishes through order two, and (10) shows the cubic coefficient is nonzero for $N>6$.

Both terms have exactly the same $a$ **before integration**, since their sums $m$ agree within the window. They therefore have the same rotated contour and saddle $v_0$. For a functional killing all higher rates, its leading coefficient at this rate must vanish by the cut bound. If the two leading constants cancel with nonzero weights, divide out the constants and subtract the two Wronskians *before* applying Laplace's method. The first nonzero term just computed multiplies the leading amplitude by a nonzero constant times $(aT)^{-3}$. On the saddle neighborhood $T=s e^{i(p\Theta+\beta_0/N)}v^{1/N}$ with $\beta_0$ the common contour angle. The Gaussian coefficient is therefore nonzero at power $s^{-D/2-3} e^{tu_{kd}}$. The complement of the neighborhood retains the strict exponential gap, using the individual estimates including the small endpoint. This contradicts the cut bound. Hence both weights vanish. This finishes the induction through the collision whenever $N>6$.

## Triality at $N=6$

Here $n=4$ and $d=2$. For $m=2k$ the three bundles are
$$
                    U^\vee(k-1),\quad S_Y^+(k-1),\quad S_Y^-(k-1).
$$
They are permuted by triality since node 2 is fixed and the three other fundamental weights are permuted. The diagram automorphisms preserve the divisor and the small calibration, hence commute with $M_Y(t)$ and fix $J_Y(t)$. The bound on $\ell M_Y(t)v$ for every $v$ therefore also holds for $\ell$ composed with any diagram automorphism. Applying (5)–(6) to these functionals kills all pairwise differences of the three classes above the cut.

The span of all faster labels is invariant under triality since it is a sum of fixed line-bundle labels and whole triples. Work in its quotient. The coefficient of (8) for the present rate in $J_Y$ is a nonzero combination of the first class and the sum of the other two. Indeed both constants are nonzero and these labels are independent modulo the faster span by [the collection argument](collection.md), which is independent of the analytic separation. All faster terms have disappeared, including their lower-order corrections. The leading vector, obtained by dividing by the common factor and passing to the limit, is fixed by triality. It must therefore be a nonzero multiple of the sum of the three classes. The cut bound kills this sum. Together with the differences this gives each label separately and completes the proof in rank four.
