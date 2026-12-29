# A chain criterion, a linear test and an obstruction in one chart

We use the notation of [the signed flag proof](classical.md) and its generalized-minor description. The Dynkin diagram here is for the mirror group. The criterion below is independent of the direction of an edge at the deleted node.

## Branching diagrams

Choose an **omitted** node $u$. Delete it from the full diagram. Require that each remaining component containing at least one omitted node is a chain of type A and was joined to $u$ at one end of that chain. Other components have no restriction. Then the exact degree grading holds with no proportionality condition on the bundles.

In particular this gives all $E_6,E_7,E_8$ parabolics omitting the trivalent node. It gives all $F_4$ parabolics with at least one endpoint of the double edge omitted. It also gives every type D flag omitting the branch node, including flags omitting both spin nodes as well. Another application takes the largest omitted node on a B or C chain oriented with the multiple edge last.

**Proof.** As before set $J=I\setminus\{u\}$, $\theta=-w_0$ and
$$
     w=U V,\qquad U=w_0^J w_0,\qquad V=\theta(w_0^J w_0^P)\theta^{-1}.
$$
After relabeling by $\theta$, the suffix $V$ is a product over the active chains (the ones containing omitted nodes). On one such chain label its nodes $1,\ldots,D-1$ with $D-1$ next to $u$. Let its omitted nodes be $p_1<\cdots<p_b$ and put $p_0=0$, $p_{b+1}=D$. Use the [type A word](type-a.md) with reversed block sizes, thus cuts $p'_i=D-p_{b+1-i}$ for $1\le i\le b$. As in [the signed proof](classical.md#word-construction), rename the suffix color $i$ as $p_{b+1-i}$. In the prefix use color $p_i$ at letters $\theta(j)$ with $p_{i-1}<j\le p_i$ for $1\le i\le b$. Do this on each active chain and use color $u$ for every remaining prefix letter.

For a nonterminal minor, the [backward bound at the exceptional inversion](classical.md#the-nonterminal-minors) gives equality with the denominator path up to the junction. Indeed $U^{-1}$ takes each chain simple root to the $\theta$-relabeling of its reversal. For $i=p_d$ the weight $U^{-1}\omega_i$ on the relabeled Levi is dominant with pairing one at $D-i$ and zero at every other Levi node. It is extremal, so generates the irreducible fundamental representation of this A chain and is trivial on other components. The numerator column uses the corresponding simple reflection before the suffix permutation. Hence the suffix gives the type A minors, with degree loss in just the required color.

For the terminal minor the junction denominator weight $\nu_0=w_0\omega_u$ is already lowest and fixed by the suffix. The numerator endpoint is
$$
            \nu_0+\theta w_0^P\alpha_u.
$$
At every stage of its suffix write the numerator weight as $\nu_0+\theta\delta$. The coefficient of $\alpha_u$ in $\delta$ is one, because this is true at the endpoint and all suffix letters lie in the relabeled Levi. Moreover **every** simple-root coefficient of $v\delta$ is nonnegative for each $v\in W_J$. Indeed $\theta v\theta^{-1}$ fixes $\nu_0$, permutes weights, and every weight dominates the lowest weight.

On an active chain put $m=-\langle\alpha_{D-1}^\vee,\alpha_u\rangle>0$. Let $c_j$ be the coefficient of its $\alpha_j$ in $\delta$ for $1\le j<D$. Set $c_0=0$, $c_D=m$. The $D$ integers
$$
                   c_j-c_{j-1},\qquad 1\le j\le D
$$
are nonnegative. In fact reflection in chain node $j$ takes $c_j$ to $c_{j-1}+c_{j+1}-c_j$, swapping just the two consecutive differences. The chain Weyl group gives every permutation, and the first difference is nonnegative under all of them. Thus these are particle counts. A suffix letter moves particles one step to the right. At the numerator endpoint the particles are all at $a=p_b+1$, since the Levi longest element for $P$ reverses the last block and the original vector $\delta=\alpha_u$ has all $m$ particles at $D$.

For a move at letter $j=v-k$ with time $v$ and row $k$, reaching $a$ requires $k\le D-a+1=p'_1$ as in [the terminal path argument](classical.md#the-terminal-minor). Thus every move occurs at $j<a$ and has the same color as the corresponding prefix root. The total loss on each such root is zero, since its coefficient in $w_0^P\alpha_u$ is zero. This proves separate cancellation on every active chain. Only color $u$ remains and its loss is $r_u-1$. All colors occur since all letters occur in a reduced word for $U$. This proves the criterion.

## A linear degree test for every root system

Even when the preceding criteria do not apply, the [torus-weight argument](flags.md#gradings-for-the-bundle-shifts) has the following more flexible form. Write
$$
      w_0^P\alpha_i=\alpha_i+\sum_{k\in I_P} C_{ik}\alpha_k
        \qquad (i\notin I_P).
$$
Let $d_i$ be the row of bundle degrees and $\mathcal S=\{x\in\mathbb R_{\ge0}^l:\sum x_j<1\}$. Choose vectors $z_k\in\mathcal S$ on the Levi nodes such that
$$
      z_i=\tfrac12\left(d_i-\sum_{k\in I_P} C_{ik}z_k\right)
                      \in\mathcal S\qquad (i\notin I_P).
$$
Assign $z_j$ to coordinate letters $\theta(j)$. By the weight calculation, a term of $q_iP_i$ then has exactly weight $z_i$. Every nonzero bundle column occurs on a word letter by this equality of degree data and full support. This proves the section result whenever these finitely many linear inequalities are feasible. The equal-ratio criterion is the choice giving $z_j=d_i/r_i$ on each of the relevant connected groups.

For instance, in $D_n$ with just the two spin nodes omitted the two degrees $d_+,d_-$ have $r_+=r_-=n$, and both rows $C$ have a one at each of the $n-2$ remaining nodes. Take $b$ to be the coordinatewise minimum of $d_+$ and $d_-$. If $\sum_j b_j<n-2$ and each row has total excess above $b$ at most one, use $z_k=b/(n-2)$ on the Levi. Thus arbitrary sets of common summands of total degree at most $n-3$ can be combined with a degree-one summand on each separate side. The two separate summands may also involve other factors of a product.

## A genuine obstruction to the method in one positive chart

Consider $D_5$ with omitted nodes $4,5$ and the reduced word
$$
                     43215321432534.
$$
Name its variables in order $a,b,c,d,e,f,g,h,i,j,k,l,m,n$. Here the letters $h$ and $n$ denote chart variables. In the Laurent support, ignoring positive numerical coefficients, one finds
$$
 U=\frac{q_4}{dgjl},\qquad
 V=\frac{q_4 n}{cdfil},\qquad
 R=\frac{q_4 kmn}{cdfgijl},\qquad
 S=\frac{q_5}{hkmn}.
$$
These follow by [the minor formula](classical.md#weights-of-the-two-minors). For direct verification the denominator exponents in the two spin modules are respectively $11111110110100$ and $00001111111111$. Add each listed Laurent exponent to its denominator. In each resulting binary string, reflecting at the ones from the highest weight always uses a simple coroot pairing of one and ends at $w^{-1}s_i\omega_i$. Such a path is nonzero by the simple root string, with all intermediate weights extremal. See the [explicit check](chains.py).

There is a short relation
$$
                  \frac{d\,l\,U V}{h\,n\,R S}=\frac{q_4}{q_5}.
$$
For one bundle of bidegree $(4,0)$ the residual class has bidegree $(1,5)$, hence is ample. Under a shift by a parameter $H_1$ for this bundle, the right side acquires degree four. Whatever real powers of $H_1$ are used to rescale the chart variables, the four numerator terms on the left would each need degree strictly below one and the four denominator terms degree at least zero. This is impossible. This excludes all monomial rescalings meeting (4) in this chart. It does not disprove the Gamma estimate and says nothing about a different chart. The [matrix argument](perron.md) now handles this section independently of the chart.
