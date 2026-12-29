# Signed flags and the type A suffix

We remove the bundle-ratio restriction of [the torus-weight calculation](flags.md#gradings-for-the-bundle-shifts) in types B and C, and in type D when at most one spin node is omitted. We work with the mirror root system. The argument treats both members of the dual B/C pair. All positions and node numbers start at one. This result uses a specific factorization of the parabolic word.

## The inequality that suffices

Use the omitted nodes as colors. A coordinate of color $k$ receives the vector $\lambda_k=(d_{kj}/r_k)_j$ from the bundle degrees. For one Laurent monomial of $P_i$ let $\ell_k$ be **minus** its total exponent in color $k$. Its torus weight gives $\sum_k\ell_k=r_i-1$. The desired conclusion follows if
$$
                    \ell_k\le0\ (k\ne i),\qquad \ell_i\le r_i . \tag{14}
$$
In fact the weight of this term of $q_iP_i$ under the bundle substitution is
$$
           (r_i-\ell_i)\lambda_i+\sum_{k\ne i}(-\ell_k)\lambda_k,
$$
a convex combination of vectors with nonnegative entries and sum strictly less than one. It suffices that every omitted color appears on at least one coordinate when checking the column condition. In B and C we will get the stronger equality $\ell_k=(r_i-1)\delta_{ik}$.

## Weights of the two minors

Lift root subgroups to the simply connected cover for this calculation. In the representation of highest weight $\omega_i$ of the mirror group, $P_i$ is, up to a fixed nonzero scalar, the ratio of the two generalized minors with highest row and extremal columns
$$
       w^{-1}s_i\omega_i\quad\text{and}\quad w^{-1}\omega_i .
$$
Indeed in $x\dot{(w^{-1})}=bv$ from [the twist calculation](flags.md#gradings-for-the-bundle-shifts), the highest row sees the lower factor $b$ only by its diagonal coefficient. In that row of $v$ the column $s_i\omega_i=\omega_i-\alpha_i$ gives a nonzero multiple of its simple character, and the highest column gives one. The lifts do not affect degrees.

In a product of root factors, each contributing monomial is given by a weight path, also called a trail. Starting at $\omega_i$, a letter $j$ with exponent $m$ takes the current weight $\nu$ to $\nu-m\alpha_j$, $m\ge0$. The endpoint is the column weight. This follows by expanding the root exponentials. We use [Berenstein–Zelevinsky, Theorem 5.8(i)](https://arxiv.org/pdf/math/9912012v1#page=21) and [Proposition 9.3](https://arxiv.org/pdf/math/9912012v1#page=35). In the dominance order the path is bounded below by the forward iteration of $\nu\mapsto\min(\nu,s_j\nu)$, and above by the backward iteration of $\nu\mapsto\max(\nu,s_j\nu)$ from the endpoint. For a reduced word the forward path from a dominant weight is given by the inverse prefix acting on that weight, since each prefix times the next simple root is positive. For the denominator the backward bound gives the same path. Hence its monomial is unique. The losses $\ell_k$ are the denominator degrees minus the numerator degrees.

## Word construction

Use the standard orthogonal coordinates $e_1,\ldots,e_n$ for the rank $n$ root system, with $\alpha_j=e_j-e_{j+1}$ for $j<n$. The last simple root is $e_n,2e_n,e_{n-1}+e_n$ respectively in B, C, D. In D with exactly one spin node omitted, use the diagram automorphism to make it node $n$. Denote the omitted nodes by
$$
              p_1<\cdots<p_s=u,\qquad p_0=0.
$$
In D we have either $u\le n-2$ or $u=n$ and $p_{s-1}\le n-2$. Write $J$ for the set of all nodes except $u$. Use
$$
 w=w_0^P w_0=U V,\qquad
 U=w_0^J w_0,\qquad V=w_0 w_0^J w_0^P w_0 .
$$
The lengths add by the longest-element length formulas in the full group and in the Levi of $J$. Let $\theta=-w_0$, the identity on the coordinate space except in odd D where it negates $e_n$. Set $f_j=\theta(e_j)$, so $\theta$ also relabels the simple roots.

Use any reduced word for the prefix $U$. For $V$ use the [type A word](type-a.md#word-and-variables) on the first $u$ coordinates in the $f$ basis, with cuts
$$
          p'_j=u-p_{s-j}\quad(1\le j<s),\qquad p'_0=0,\quad p'_s=u.
$$
Indeed $w_0^J$ reverses the first $u$ positions in the A component and the other Levi components cancel in $w_0^J w_0^P$. In that A component the product is full reversal times within-block reversal, which is within-block reversal for the reversed block sizes times full reversal. The outer conjugation relabels it by $\theta$. A suffix letter $j$ therefore acts in direction $f_j-f_{j+1}$.

Color the prefix letter $\theta(j)$ by $p_i$ when $p_{i-1}<j\le p_i$ for $i<s$, and by $u$ on all remaining nodes. Every node occurs in the prefix since its left inversions include the highest root. Color the suffix by the rule in the type A proof at the cuts $p'_j$, renaming its color $j$ as $p_{s-j}$. If $s=1$ the suffix is empty.

## The nonterminal minors

Take $i=p_d<u$. The omitted node $i$ belongs to $J$. No left inversion of $U$ equals $\alpha_i$, since $U^{-1}\alpha_i=\theta(\alpha_{u-i})$ is positive. The numerator trail agrees with the denominator through the prefix. To see this, if $w_k$ denotes the prefix of length $k$ of the full word, the positive roots $w_{k-1}\alpha_{j_k}$ in order are its distinct left inversions. Exactly one is $\alpha_i$, and its position lies in the suffix. In the greedy backward path from $w^{-1}s_i\omega_i$, apply each reflection back to that position, stopping just after the exceptional letter. Indeed $s_i$ preserves every other positive root, so these backward steps have nonpositive input pairing with the simple coroot and implement the maximum rule. At the exceptional position $k$ the weight is
$$
 w_k^{-1}s_i\omega_i=w_{k-1}^{-1}\omega_i,
$$
and the maximum step leaves it there. The earlier backward steps agree with the denominator. The two bounds now coincide throughout the prefix.

At the junction the common extremal weight $U^{-1}\omega_i$ is $-f_{u-i+1}-\cdots-f_u$. As a highest weight for the suffix A group this is its fundamental weight for cut $u-i$, modulo the constant vector. The numerator before the suffix permutation uses $U^{-1}s_i\omega_i=s_{\theta(u-i)}U^{-1}\omega_i$. Thus the suffix minors are the fundamental type A minors at that cut. More explicitly the junction weight space is one-dimensional, and the highest row there generates under the A root operators the dual of the exterior-power representation for that cut. This also follows by taking the face of the weight polytope where the sum of the first $u$ coordinates is $-i$. Its weights are the negative $i$-subsets, all extremal, and each suffix lowering moves one particle in the complementary subset one step to the right.

The [type A path calculation](type-a.md) gives degree loss $r_i-1$ in color $i$ alone. The equality of the anticanonical coefficients also follows from $\sum\ell_k=r_i-1$. This proves the asserted exact grading for every nonterminal minor.

## The terminal minor

Now $i=u$. The denominator at the junction is the lowest weight $\nu_0=w_0\omega_u$, fixed by the suffix. All its suffix exponents vanish. In the $f$ basis the first $u$ coordinates of $\nu_0$ are $-1$, except for the spin cases B and D at $u=n$, where they are $-1/2$. These are the minimum possible values in the weight polytope by the signed permutation description of the Weyl orbit. Weight differences have integral coordinates.

Put $a=p_{s-1}+1$. The numerator ends at $\nu_0+\gamma$ with $\gamma=-w^{-1}\alpha_u=\theta w_0^P\alpha_u$. Within the last block the Levi reversal takes $u$ to $a$. Computing the other coordinate gives
$$
 \gamma=\begin{cases}
  f_a+f_{u+1} & u<n,\\
  f_a & u=n,\ \mathrm B,\\
  2f_a & u=n,\ \mathrm C,\\
  f_a+f_{a+1} & u=n,\ \mathrm D.
 \end{cases}
$$
For $u<n$ the tail Levi longest element negates $e_{u+1}$, also for the two-node D tail. Every case has zero coefficients on $\theta(\alpha_j)$ for $j<a$.

Read the first $u$ coordinates of the numerator path in excess of $\nu_0$ as particle counts. They are nonnegative integers. During the suffix a letter $j$ moves the indicated number from $j$ to $j+1$. Thus each particle ends at $a$, except that in the last D case one ends at $a+1$. A suffix variable has time $v$, row $k$ and letter $j=v-k$ in the [type A construction](type-a.md#word-and-variables). A particle cannot move twice at the same time, since the letters decrease. A move at $j$ for a particle ending at $b$ requires at least $b-j-1$ later times. Therefore
$$
               k=v-j\le u-b+1\le u-a+1=p'_1
$$
when there is a suffix. In the type A coloring the row inequality now holds for **every** cumulative set. The color depends only on the letter condition
$$
                  j\ge u-p'_{t+1}+1=p_{s-t-1}+1
$$
for cumulative set $t$. Consequently every move with $j<a$ is colored exactly like the corresponding prefix root. A move at $j=a$ is possible only in the last D case, at most once, and has suffix color $p_{s-1}$.

For $j<a$ the total loss at the letter over the whole word is zero, by the coefficient of $\theta(\alpha_j)$ in $\gamma$. Thus in the prefix and suffix these degrees cancel color by color. All remaining prefix letters are terminal in color. The only possible further loss in a nonterminal color is **minus one** from the extra D move, since it appears in the numerator only. As the total loss is $r_u-1$, this proves (14), and the exact grading in B and C. When $s=1$, total loss alone suffices.

This proves the column and row requirements of [the transfer](transfer.md) for the asserted classical cases. Neither the coloring argument nor its tests for a particular word exclude other charts in the two-spin case.
