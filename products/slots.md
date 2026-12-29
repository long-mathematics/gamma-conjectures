# Counting shared slots

We verify the angle and size estimates for the [nonnegative modulus proof](peripheral.md). A slot means one occurrence of a row in the $i$th equation. A row has $d_{ji}$ slots. Throughout this note $i\in I$ is not large, so $C=C_i\in\{1,2\}$, $D_i=C^2$, and there is at most one doubled row. Denote by $h$ the number of shared slots and by $g$ the number of them in a row with a large column. Recall
$$
          T_0=P/C,\qquad P=p_i,\qquad
          R=C^{-1}\prod\nolimits'_{\rm shared}\frac{d_{ji}P}{L_j(p)} .
$$

## Averaging the angles

Write $d(t)=1-\cos t$. Given $h\ge2$ angles summing to $\eta$ modulo $2\pi$ up to sign, $0\le\eta\le\pi$, assign weight $1/2$ to $g$ of them, one to the rest. With $m=h+2g+\mathbf1_{g=1}$,
$$
                        \sum_j\lambda_j d(\theta_j)\ge m d(\eta/m).
$$
Take absolute values of principal representatives and reduce to total $\eta$. As in [the phase proof](origin.md#a-sharper-phase-estimate), two unweighted angles can be averaged without increasing the loss. If $g=0$ this suffices. If $g\ge2$ first average all half-weight angles among themselves. Their common value $v$ is at most $\pi/2$. Use
$$
                \tfrac12 d(v)\ge 2v^2/\pi^2\ge 3d(v/3),
$$
by the chord bound for sine on $[0,\pi/4]$ and $d(t)\le t^2/2$. Replace each half-weight angle by three ordinary angles and average.

If $g=1$, pair that angle with any ordinary angle. For their sum $w$ the weighted loss is at least
$$
                   3/2-\sqrt{5/4+\cos w}\ \ge\ 5d(w/5).
$$
The first estimate is the maximum projection of two vectors of lengths 1 and $1/2$ at angle $w$. For the second take $x=\cos(w/5)\ge(1+\sqrt5)/4>161/200$. Then $5x-7/2>0$ and the difference of squares is
$$
 (5x-7/2)^2-(5/4+\cos w)=(1-x)(16x^4+16x^3-4x^2-29x+11)\ge0 .
$$
The quartic has positive coefficients in $x-161/200$. Replace the pair by five ordinary angles and average.

## Contributions from neighbors

In any shared row there is another $k\in I$. For a row containing a large column choose that column as $k$. We have $D_k\ge1$, improved to $D_k\ge16$ for a large column (two twos or one entry at least three). Let
$$
          X_B(P)=\frac{B+\sqrt{B^2+4BP}}2 .
$$
Factoring off the self terms in the $k$th equation gives $p_k\ge B(1+P/p_k)$, with $B=1$ or 16 respectively. Indeed the contribution of this row is at least $(1+P/(d_{jk}p_k))^{d_{jk}}$. Thus $p_k\ge X_B(P)$. Consequently
$$
     1/R\ \ge\ L(P)
         :=C\prod_{j\ \rm shared}
                         (1+X_{B_j}(P)/(d_{ji}P))^{d_{ji}},\qquad
     T_0\ge 1/R.                                                       \tag{27}
$$
Here $B_j\in\{1,16\}$ denotes just the numerical lower bound in this note. The second inequality includes the remaining factors.

The function $L$ is decreasing and $P(1-1/L(P))$ is increasing. To check the latter, write $w=1/L$ as $1/C$ times a product of factors $f=P/(P+X_B(P)/d_{ji})$, repeated with their multiplicities. Since $X_B$ increases, $P f'\le f(1-f)$. Thus $P w'\le w\sum'(1-f)\le1-w$, using $\sum'(1-f)\le\log(1/w)\le1/w-1$.

## Two or more shared slots

For $h\ge2$, $m=h+2g+\mathbf1_{g=1}$, we claim
$$
                    T_0>m+1,\qquad T_0(1-R)>m.                       \tag{28}
$$
It suffices by (27) and the monotonicities to check $L(C(m+1))>m+1$. Indeed $P\le C(m+1)$ would then contradict (27). At larger $P$, use $P(1-R)\ge P(1-1/L(P))$.

Set $P=C(m+1)$ for this test. If $m\ge100$, counting each shared row once gives
$$
 \log L(P)\ge\frac{h+3g-4}{\sqrt P+4}
      \ge \frac{m-4}{2\sqrt m}\ge0.48\sqrt m>\log(m+1).
$$
To see it, $X_B(P)\ge\sqrt{BP}$, and replacing the repeated factor by $1+X_B(P)/P$ gives a logarithm at least $\sqrt B/(\sqrt P+4)$ by $\log(1+w)\ge w/(1+w)$. Counting each row once loses at most four units from the slot count with weights 1 and 4. We used $P\le2(m+1)$ and checked the last comparison at 100, after which the derivative of the left side is larger.

For $m<100$ the following is the full finite test. For $2\le h<100$ and $0\le g\le h$ giving these $m$, take $C=1,2$. Put $x=X_1(P)$ and $y=X_{16}(P)$, rounding both **down** via integer square roots as in [bounds.py](bounds.py). Use $\alpha,\beta\in\{0,1\}$ with $\alpha+\beta\le C-1$, $2\alpha\le h-g$, $2\beta\le g$, indicating a double row of the respective kind. Check
$$
 C(1+x/P)^{h-g-2\alpha}(1+y/P)^{g-2\beta}
       (1+x/(2P))^{2\alpha}(1+y/(2P))^{2\beta}>m+1.
$$
All 6,595 inequalities pass in exact rational arithmetic. The smallest ratio to $m+1$ exceeds $1.0225$. The [transcript](bounds.log) gives the minimizing counts by case.

## One shared slot

If $h=1$, the shared row has degree one at $i$. In the case without private slots and $g=0$, (27) gives $P\ge2$ by using $X_1(2)=2$. Equality forces a single other column of value two in the row, of degree one, and no other rows touching that column, since any mixed row there raises its equation strictly and a singleton linear cut was already removed. A singleton of higher degree would raise $D_k$. This is exactly the $(1,1)$ curve already handled.

In all other cases we use
$$
       T_0>2+R,\qquad T_0>5/2,\qquad
       T_0\min(1/2,1-R)>\frac{1+g}{1-\exp(-2)} .                     \tag{29}
$$
Moreover $T_0>3$ unless $g=0$ and private slots occur.

For $g=1$, $C=1$, test (27) at $P=5$ with $X_{16}(5)=20$. This gives $T_0\ge5$ and $T_0(1-R)\ge4$ by the same monotonicities. For $g=1$, $C=2$, use $T_0\ge2(1+16/(2T_0))$, hence $T_0>5$, and $R\le1/2$. For $g=0$, $C=2$, test (27) at $P=6$ with $X_1(6)=3$. This gives $T_0\ge3$ and $R\le1/2$. Here there must be a private doubled row since $h=1$.

Finally take $g=0$, $C=1$ and at least one private slot. It is mixed because all its degrees at $i$ are one and linear singleton rows were removed. Then
$$
                P\ge(1+X_1(P)/P)(1+1/P)>0.
$$
By substitution at $64/25$ this implies $P>64/25$ (use $X_1(64/25)>217/100$). Since $R\le P/(P+X_1(P))$ we have $P(1-R)\ge X_1(P)-1>7/6$. Thus (29) holds, using $1/(1-\exp(-2))<7/6$. For $P>2+R$ use $P>64/25$ if $R\le14/25$, and $(2+R)(1-R)<7/6$ otherwise.
