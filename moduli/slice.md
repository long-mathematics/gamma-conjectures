# Discrete limits from the same maxima

Use the [split bundle](split.md) with $q_1=1,q_2=c>0$ on the real lift. Write $R=hH+B\xi$ and
$$
 J(t)=t^R\sum_{\ell\ge0} J_\ell t^\ell,\qquad G_\ell=[\mathrm{pt}]J_\ell .
$$
We work in $H^*(X,\mathbb C)/(R)$, exactly the information tested by all rows $\alpha R=0$. Write $n=N+B-2$. For the [maximizing intervals](envelope.md) use the following test
$$
 (B/g)A_k+(h/g)D_k\equiv0\pmod 2. \tag{7}
$$
Write $W$ for the winners satisfying (7). These are precisely the intervals admitting a rotation in (4), by solving the two power equations in the circle.

For $k\in W$ let $z_k=(s,r)=(X(v),vX(v))$ be its maximizing point. Set
$$
 w=(B/g,-h/g),\quad K_k=-w^t\Phi''(z_k)w>0,\qquad
 C_k=\frac{M^{(n+1)/2}}{(2\pi)^{n/2-D_k}\sqrt{K_k}}
 s^{-N/2}\prod_j |r-a_js|^{-b_j/2}.
$$
Take any integers $d_0,e_0$ with $hd_0+Be_0=g$, and put $\epsilon_k=(-1)^{A_kd_0-D_ke_0}$. This sign is independent of the choice by (7). Then as $g\mid\ell$ tends to infinity, in the quotient,
$$
 \frac{\ell!\,\ell^{n/2}}{M^\ell} J_\ell
 =
 \widehat\Gamma_X\sum_{k\in W} (-1)^{D_k}\epsilon_k^{\ell/g} C_k
 \prod_{j>k}(\sin(\pi Z_j)/\pi)^{b_j} + o(1). \tag{8}
$$
For the scalar part, independently of $W$,
$$
 \frac{\ell!\,\ell^{n/2}}{T^\ell} G_\ell\longrightarrow C_+>0,
$$
where $C_+$ is the same expression at the last solution with $M$ replaced by $T$.

To see this, restrict (6) of [the bound](envelope.md#series-and-phase-cancellation) to $hd+Be=\ell$ and take $t=\ell/M$. Each maximizing point satisfies $hs+Br=M$. On this slice the integer lattice is a translate of $\mathbb Z w$, with the nearest point on it within bounded distance of $t z_k$. The same Stirling formula and tail estimates apply, now on the compact segment $hs+Br=M$. The Gaussian sum contributes $\sqrt{2\pi t/K_k}$ at a saddle with constant character on this lattice. The character is constant precisely in (7), with value $\epsilon_k^{\ell/g}$. Otherwise translation by $w$ changes its sign and the normalized contribution tends to zero. All limiting statements use the same Gaussian domination as in two dimensions. The quotient removes $t^R$. Multiplication by $\ell!\,\ell^{n/2}t^{-\ell}/M^\ell$ gives the displayed constants by Stirling. For the scalar term restrict to $e\ge a_m d$ and repeat with $t=\ell/T$. The last solution is the unique maximum on that cone by strict concavity and stationarity. Thus the denominators are eventually nonzero.

## Consequences for Gamma I′

* If the last index is the only member of $W$, then $J_\ell/G_\ell\to\widehat\Gamma_X$ in the quotient.
* If $W$ contains any earlier index, the universal ratio prediction fails. Take the smallest positive $D_k$ among these matched winners, say $D$. Use
$$
 \alpha(f)=[H^D]f(H,-hH/B).
$$
This is a rational primitive functional since $D\le B-b_0<B$ and $D\le\sum a_j b_j<N$, so both classical relations have degree greater than $D$ after substitution. In (8) this row detects exactly one of the nonconifold terms, by strict ordering of the $D_k$, with nonzero leading factor $\prod_{j>k}(-h/B-a_j)^{b_j}$. If the last interval also wins, subtract $(\alpha\widehat\Gamma_X)[\mathrm{pt}]$ to see the nonzero constant or alternating error. If $M>T$ the ratio instead has exponential growth in absolute value at rate $M/T$.
* For even positive-degree multiplicities these cases exhaust all $c$. Thus convergence for every primitive row holds **exactly** for $c>c_0=c_R$, with a wrong limit for some row at the wall. For arbitrary multiplicities, $W$ can be empty. Formula (8) alone then gives no rate below $M$.

## A genuine intermediate chamber

Take $(a_0,a_1,a_2)=(0,1,3)$, $(b_0,b_1,b_2)=(6,2,2)$ and $h=7$, so $N=15$, $B=10$, $g=1$. The [algebraic check](split.py) isolates the roots of
$$
 v^{42}(v-1)^{34}(v-3)^{74}=c^7 .
$$
At $c=1/4,1,4$ the unique winners are respectively $0,1,2$. By the [order result](envelope.md#ends-and-order) this gives exactly two changes. In particular at the ordinary small point
$$
 20.50590<M<20.50591,\qquad 20.49735<T<20.49736.
$$
The leading point is simple and strictly separated even in modulus. The principal sheaf is the pushforward of $\mathcal O(-3,1)$ from the projectivization of $\mathcal O^6\oplus\mathcal O(1)^2$. Its support has codimension two. Thus Property $\mathcal O$ holds here, the unmodified Gamma line fails, and the primitive row in degree four witnesses exponential divergence in the discrete comparison.

Run `python3 split.py` with the [pinned dependencies](../requirements.txt) for this example and the [transcript](split.log). The script also tests both signs of the eliminant at four points on each of 48 parameter rays. It includes odd multiplicities, checks both uneliminated equations in complex balls and checks the directions of possible changes of the two comparisons with $T$. The tests do not prove the general statements.

### Testing the normalization

The [direct sum](middle.py) also evaluates the rank and the $H^2$ coefficient after setting $\xi=-7H/10$ and removing the exterior Gamma class. It uses logarithmic derivatives at positive indices and the leading Taylor coefficient of the reciprocal Gamma function at its zeros. This removes the contribution of the first chamber completely in that degree. At each reflected index Stirling contributes an extra $2\pi$ relative to an unreflected reciprocal Gamma. Omitting that factor changes the predicted amplitude here by $4\pi^2$.

The [transcript](middle.log) compares the rank to $C_+T^\ell/(\ell!\ell^{n/2})$ and the row to $(37/10)^2 C_1 M^\ell/(\ell!\ell^{n/2})$. Both normalized numbers are within $0.0001$ of one at $\ell=768000$. The last column is the row divided by the rank before normalization. This is a finite test of constants, independent of the asymptotic proof.
