# A second displacement after an imaginary square root

Proposed argument for independent review, 29 December 2026. It extends the [first displacement test](sharp.md) for a family of faces of dimension three. At a real tuning the first displacement is purely imaginary. A further pair of monomials can nevertheless force a strictly greater real part for **all** nearby choices of the coefficients.

## Sevenfold result

Among the [445 remaining projections with imaginary leading terms](adjoint.md#sevenfolds), **100** have a rightward splitting at order $\epsilon^{5/8}$ and **32** more at order $\epsilon^{3/4}$ when all horizontal coefficients equal $\epsilon$. Each of these 132 pairs rules out the positive minimum being rightmost for small enough $\epsilon$, uniformly when the horizontal coefficients divided by $\epsilon$ range over a compact positive set. In combination with the first test this gives **14,065 of 26,500** tuned pairs with a uniform obstruction. The vertical coefficients are one throughout.

The [479 individual supports](triangle7.txt) in these 445 projections also give the shifts through order $\epsilon$ on the other 313 projections. A decision for these still involves the ordinary group of eigenvalues with linear displacement.

## Data for the local statement

Use the notation of the [support analysis](tuned.md#1-which-part-of-the-fan-controls-the-collision). In the lattice of exponents choose the opposite pair $\pm e$ and a support $R$ with even relation
$$
      e=\sum_{i\in R}c_i u_i,\qquad c_i=\pm1,\qquad
      \sum c_i=0,\qquad \#\{i:c_i=-1\}\ \text{even}.
$$
The potential is $W=z+z^{-1}+\epsilon\sum n_j$, where $z=X^e$, $n_j=b_jX^{u_j}$ and $b_j>0$ on the horizontal labels. Assume the following hypotheses.

* The polar face on $R$ has dimension three and adjoint level $\beta=2/3$. Take a facet basis consisting of the labels of $R$, two more labels $1',2'$ and a last label $w$. A further label satisfies
$$
                 u_{1'}+u_{2'}+u_{3'}=u_l+u_r,
                 \qquad l,r\in R,\quad c_l=1,\quad c_r=-1 .
$$
* For a label outside $R$ and the three displayed triangle labels write its coordinates as $(p_i;h_1,h_2;v)$. Put $d=3\sum p_i+2(h_1+h_2)$. Require $v\in\{0,\pm1\}$ and $d<0$ when $v=0$. Among labels with $v=1$ and $v=-1$ there are unique maximizers $P,Q$ of $d$ on the respective sides. Write $d_+,d_-$ for their scores and $a=d_++d_-<4$.
* In the sum $u_P+u_Q$ write the coordinates as $(p_i;h_1,h_2;0)$ and set
$$
 A=\sum p_i,\quad C=h_1+h_2,\quad a=3A+2C .
$$
When $a>0$ assume $(a,A,C)=(3,1,0)$ or $(2,0,1)$.

Define the detuning, the triangle coefficient and the last product coefficient by
$$
 \delta=\log\prod_{i\in R}(c_i/b_i)^{c_i},\qquad
 K=-\frac{b_{1'}b_{2'}b_{3'}}{b_l b_r},\qquad
 D=b_P b_Q b_{1'}^{-h_1} b_{2'}^{-h_2}
                   \prod_{i\in R}(c_i/b_i)^{p_i}.
$$
In particular $K<0$ and $D$ is real and nonzero.

At $\delta=0$ there are eight branches at this support, labeled by
$$
                 \tau^4=64K,\quad s=\tau^2/4,\quad
                 \eta^2=D\tau^A s^C .
$$
Write $\lambda=\epsilon^{1/8}$. For $a\ge0$ their values are
$$
              W=2+2s\lambda^4+2\eta\lambda^{8-a}
                              +o(\lambda^{8-a}).                    \tag{1}
$$
For $a<0$ the expansion is $2+2s\lambda^4+o(\lambda^8)$. For $a>0$ the largest real part exceeds the positive minimum even allowing arbitrary detuning in a compact positive coefficient set, for sufficiently small $\epsilon$.

## 1. Equations of the eight branches

Consider a sequence with coefficients tending to a positive tuned vector, $\delta=o(\lambda^2)$, and a critical point escaping at $R$ with $W\to2$. As in the [support calculation](tuned.md) use
$$
 t=-(z-z^{-1})/\epsilon,\qquad
 n_i=c_it+\Delta_i\quad(i\in R),\qquad
                 \sum n_j u_j=t e .
$$
We have $|t|\to\infty$ and $\epsilon t\to0$. The [upper bound on the link](adjoint.md#1-upper-bound-without-a-genericity-hypothesis) gives all remaining monomials and $\Delta_i$ of order $O(|t|^{2/3})$. That bound uses just the vector equation, $n_i/t\to c_i$ on $R$, and the compact bounds on the coefficients. The triangle product is
$$
                   n_{1'}n_{2'}n_{3'}=-K n_l n_r
                                    \sim Kt^2 .
$$
Thus all three have modulus comparable with $|t|^{2/3}$.

In the last coordinate the vector equation is equality of the sums on the two sides. On each side the label of highest $d$ dominates in modulus. Indeed after canceling the common factor $X^{\pm u_w}$ the moduli are comparable with $|t|^{d/3}$, by the facet coordinates. Hence $n_P/n_Q\to1$, $|X^{u_w}|\asymp |t|^{(d_--d_+)/6}$, and $|n_P|,|n_Q|\asymp |t|^{a/6}$. In particular these are lower order than the triangle terms. In the two triangle coordinates and then on $R$ we get
$$
 n_{1'}\sim n_{2'}\sim n_{3'},\qquad
 \Delta_i=-(\mathbf1_{i=l}+\mathbf1_{i=r})n_{3'}+o(|t|^{2/3}).
$$
The logarithmic equation reads
$$
 -\operatorname{arsinh}(\epsilon t/2)
    =\delta+\sum_{i\in R}c_i\log(1+c_i\Delta_i/t)
    =\delta-(2+o(1))n_{3'}/t.
$$
It forces $|t|\asymp\lambda^{-6}$, since for larger or smaller orders one of $\epsilon |t|$ and $|t|^{-1/3}$ would dominate the other and $|\delta|$.

Scale $T=\lambda^6 t$, $U_i=\lambda^4\Delta_i$, $S_j=\lambda^4 n_{j'}$ for $j=1,2,3$, and $Y=\lambda^{d_--d_+}X^{u_w}$. All except possibly the $U_i$ stay away from zero. Write $q=\delta/\lambda^2$. Dividing the logarithmic equation by $\lambda^2$, multiplying the vector equations by $\lambda^4$ except for the last one by $\lambda^a$, and using the triangle product gives at $\lambda=0$
$$
 \begin{aligned}
 S_1=S_2=S_3&=s,\qquad U_i=-(\mathbf1_{i=l}+\mathbf1_{i=r})s,\\
 s^3&=KT^2,\qquad 4s=T(T+2q),\\
 \lim\lambda^a n_P&=\lim\lambda^a n_Q=\eta,
                 \qquad \eta^2=DT^A s^C .
 \end{aligned}                                                     \tag{2}
$$
The last equation comes from the product and equality of the two leading terms, one proportional to $Y$ and the other to $1/Y$. Every nonmaximal term on either side has an extra positive integral power of $\lambda$. Terms with $v=0$ are absent from the last equation and have $d<0$. This gives analytic scaled equations near the stated nonzero solutions. At $q=0$ the scalar equation for $T$ has four simple nonzero roots. All earlier linear eliminations and the last quadratic equation are nonsingular. The implicit function theorem gives all eight branches. Conversely the scaled variables determine a torus point by the facet basis and the triangle relation. The logarithmic equation is equivalent locally to the equation for $t$, using the branch near one. Thus the solutions are simple and every escaping sequence as above belongs locally to these branches.

## 2. Exact cancellation and the next term

Treat $q$ as independent by using $Z=z\exp(\lambda^2 q-\delta)$ in the vertical pair and in the definition of $t$. The horizontal terms are unchanged. The true potential is recovered at $q=\delta/\lambda^2$. First put $q=0$. Multiply the horizontal terms outside $R$ and the triangle by a common factor $u\in[0,1]$. In the last equation divide out $u$ before taking $u=0$. The limiting equations (2) are independent of $u$. Thus all branches continue uniformly for small $\lambda$ along this entire compact interval, including the limiting choice of $Y$ at zero.

At $u=0$ the three triangle monomials are exactly equal to some $s_0$. Then $n_l=t-s_0$, $n_r=-t-s_0$ and all other $n_i=c_i t$ on $R$. Consequently
$$
 Z=\frac{t-s_0}{t+s_0},\qquad s_0^3=K(t^2-s_0^2),\qquad
                \epsilon(t^2-s_0^2)=4s_0 .
$$
In particular $s_0^2=4K/\epsilon$. The vertical excess over two is $\epsilon s_0$ and the sum of the horizontal terms is also $\epsilon s_0$. The corresponding value is **exactly** $2+2s\lambda^4$.

Differentiate the critical value in $u$. The derivatives of all torus coordinates drop out by criticality. This leaves $\epsilon$ times the sum of the unmultiplied monomials outside $R$ and the triangle. For $a\ge0$ it is $(2\eta+o(1))\lambda^{8-a}$ uniformly. For $a<0$ it is $o(\lambda^8)$. Integration from zero to one proves (1) and the negative-$a$ assertion.

## 3. Detuning and strict obstruction

In the same auxiliary potential the derivative of the critical value in $q$ is exactly
$$
          \lambda^2(Z-Z^{-1})=-\lambda^4 T .
$$
For $q\to0$ we therefore add $-\lambda^4 q(\tau+o(1))$ to the expansion at $q=0$, with the coefficients $K,D$ evaluated at the actual $b$. For $a>0$ choose a root $\tau$ with $-q\Re\tau\ge0$. Its real part has modulus bounded away from zero locally. Both choices of $\eta$ occur for that root. For $a=3$ the square $\eta^2$ is a nonzero real multiple of $\tau$, and for $a=2$ it is a nonzero real multiple of $s$. In both cases it is nonreal, so choose the root with strictly positive real part. Uniformly near the limiting coefficients, the resulting real excess over two is bounded below by a positive constant times
$$
                        \lambda^4 |q|+\lambda^{8-a}.
$$
This beats the $O(\epsilon)$ displacement of the positive minimum.

To see uniformity on a compact positive coefficient set, pass to a subsequence with a limiting vector. A nontuned limit gives a value strictly greater than two by the [boundary characteristic polynomial](projection.md#statement). At a tuned limit pass further so $q$ has a limit in the extended real line. Only the case of zero needed the second term above. For a finite nonzero limit (2) gives $T(T+2q)^3=64K$. The four coefficients of $\lambda^4$ in the critical values, with multiplicities, are $(T^2+qT)/2$, whose sum is $3q^2$. At least one has positive real part. Each limiting root occurs, including multiple roots, by solving the other equations at fixed $T$ with a local cube root and a local square root and using Rouché's theorem on the last scalar equation. For $|q|\to\infty$ apply the [large-detuning argument](sharp.md) at $\beta=2/3$, which gives a positive real excess asymptotic to $\delta^2$. These cases exhaust all sequences.

For $a\le0$ the same proof gives a necessary condition for rightmost dominance, $\delta=O(\epsilon^{3/4})$. If $\delta/\epsilon^{3/4}\to v$, the largest real part among these eight branches is
$$
 2+\epsilon\max_{\tau^4=64K,\ \eta^2=D\tau^A s^C}
             \Re\big(2\mathbf1_{a=0}\eta-v\tau\big)+o(\epsilon).
$$
Here use the limiting coefficients. At all ones and $a=0$ in the table $A=C=0$, so the extra real shift is two for $D=1$ and zero for $D=-1$.

## Exact geometry and reproduction

Generate the targets by [the first test](adjoint.md#sevenfolds). From this directory run

~~~sh
python triangle7.py "$folder" "$folder/targets7" --details "$folder/triangles" > "$folder/summary"
diff -u triangle7.txt "$folder/triangles"
diff -u triangle7.log "$folder/summary"
~~~

The [program](triangle7.py) checks the fan data and every hypothesis above. Each row of the [output](triangle7.txt) gives the fan index, ordered vertical labels, $a,A,C,\operatorname{sign}(D)$, the signed labels on $R$, the triangle labels and $P,Q$. Labels are zero-based. The signs on $R$ distinguish $+0$ from $-0$. At index 17685 with vertical pair $(3,6)$ the two last labels are 5 and 7, with sum equal to ray 10. Thus $a=3$, $\eta^2=\tau$ at all ones. At 17687 with pair $(5,11)$ the last sum is ray 8 of the triangle. This gives $a=2$ and $\eta^2=s$.

As a second check, reverse the vertical pair and use every facet basis containing $R$ and two triangle labels. There are six per support. The 2,874 tests give the same $a$ and unordered last pair. If the new exponents are $A',C'$, the program checks $C-C'=3m$, $A'=A+2m$ and the sign ratio $(-1)^{m+A'}$. This is exactly the change from $s^3=K\tau^2$ with $K=-1$ at all ones and $\tau\mapsto-\tau$ upon reversing the vertical pair.

The [counts](triangle7.log) use the largest $a$ for each projection. Of the 479 supports, 103 have $a=3$ and 38 have $a=2$. Several projections contain more than one support, hence the smaller counts of distinct pairs.
