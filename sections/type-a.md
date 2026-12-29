# A multigrading of the positive mirror in type A

This is a direct path calculation in [Chow's positive chart, Definitions 4.19–4.21 and Lemma 4.22](https://arxiv.org/pdf/2501.13221v3#page=16). We use the chart for the flag variety of subspaces of dimensions $p_1<\cdots<p_s$ in $\mathbb C^n$. Set $p_0=0$, $p_{s+1}=n$, $m_i=p_i-p_{i-1}$ and $r_i=m_i+m_{i+1}$. The anticanonical coefficients in the fundamental divisor basis are $r_i$. This follows from the tangent filtration with terms $\operatorname{Hom}(V_a,V_b)$, $a<b$, for the successive quotients of ranks $m_a$.

**Claim.** There is a reduced word and a coloring of its variables by $1,\ldots,s$ with the following property. In the superpotential
$$
 W=\sum_a x_a+\sum_{i=1}^s q_i P_i(x),
$$
every Laurent monomial of $P_i$ has total degree $1-r_i$ in color $i$ and zero in each other color. Thus assigning degree $r_i$ in color $i$ to $q_i$ makes every term of $W$ have degree one in exactly one color.

This is useful for a line bundle with several nonzero degrees, also when those degrees are not proportional to the anticanonical coefficients. For degrees $d_{ij}\ge0$ of the $j$th bundle and $\sum_j d_{ij}<r_i$, substitute
$$
 q_i\longmapsto q_i\prod_j h_j^{d_{ij}},\qquad
 x_a\longmapsto x_a\prod_j h_j^{d_{ij}/r_i}\quad(a\text{ of color }i).
$$
Then every term of the potential picks up exponents that are nonnegative and have sum strictly below one.

## Word and variables

Use elementary upper root factors $I+x E_{a,a+1}$ for the simple letter $a$. The parabolic longest element reverses each of the consecutive blocks of lengths $m_i$. Thus $w=w_0^P w_0$ writes the blocks in reverse order with increasing entries within each block.

For $b=2,\ldots,s+1$, take in increasing order the integers $u=p_{b-1}+1,\ldots,p_b$. At time $u$ append the letters
$$
 u-1,\ u-2,\ \ldots,\ u-p_{b-1}.
$$
Index their variables $x_{u,k}$ for $1\le k\le p_{b-1}$, so the letter is $u-k$. The product of the simple permutations, multiplied successively on the right in one-line notation, moves each new entry left past exactly the earlier blocks. It ends at $w$, and every swap creates an inversion. Thus the word is reduced.

For $j=1,\ldots,s$ take the nested sets of variables specified by
$$
 k\le p_j,\qquad u-k\ge n-p_{j+1}+1 . \tag{1}
$$
The last set is everything. Give a variable the color of the first set containing it.

## The minor for $P_i$

Write $x$ for the product of the elementary upper root factors in this word. For a cut $p=p_i$ the two minors needed have row set $[p]=\{1,\ldots,p\}$. The denominator column set is $w^{-1}([p])$. The numerator column set is $w^{-1}([p-1]\cup\{p+1\})$, sorted increasingly. Their ratio gives $P_i$ up to a sign.

Indeed use the factorization $x\dot{(w^{-1})}=b v$ with $b$ lower triangular and $v$ upper unipotent in Chow's twist, using the lift of the inverse permutation obtained by reversing the word of simple lifts. Then $v_{p,p+1}$ is the ratio of the first $p$ row minors of $x\dot{(w^{-1})}$ in columns $[p-1]\cup\{p+1\}$ and $[p]$, by triangularity. In the notation of Definition 4.19,
$$
 t\iota(b)= (t\iota(v)^{-1}t^{-1})\,t\dot w\,\iota(x).
$$
Here $\iota$ fixes the elementary upper factors, reverses products and inverts diagonal matrices. For the standard simple reflection lifts it takes $\dot{(w^{-1})}$ to $\dot w$. The two characters in Definition 4.1 give $\sum_a x_a$ and a sum whose $q_i=\alpha_p(t)$ coefficient is $-v_{p,p+1}$. Terms at Levi simple roots have $\alpha_p(t)=1$ and are independent of $q_i$. This proves the ratio assertion. Signs from the monomial representative and column reorderings do not affect degrees. Positivity of the Laurent coefficients is in Chow's Lemma 4.22.

By Cauchy–Binet the minor of $x$ is a sum over $p$ ordered particles starting at positions $1,\ldots,p$ and ending at the specified column set. At a letter $a$ one may stay or move one particle from $a$ to the vacant position $a+1$, acquiring that letter's variable. All contributions have coefficient one before collecting like monomials. Before time $p+1$ nothing can move. At each later time a particle moves at most once since the letters decrease. In the denominator each particle must move $n-p$ times. The unique path moves all particles at every remaining time in decreasing order of position. Particle $a$ then uses $x_{u,k}$ with $k=p+1-a$. These letters exist since the block preceding time $u>p$ ends at or beyond $p$.

Put $m=m_i$ and $q=m_{i+1}$ in the rest of the argument, where $q$ now denotes a block size. The denominator endpoint set is $[n-p+1,n]$. In the numerator, remove $n-p+m$ and insert $n-p-q+1$. Consequently the first particle skips exactly $q$ times, particles $2,\ldots,m$ skip once each, and all higher particles never skip. This counts the displacement of each particle in the sorted final set.

## A telescoping cost

Fix a cumulative set $j$ from (1). For any integers $u,k$ put $T_{u,k}=1$ if its two inequalities hold, and zero otherwise. This extension outside the actual word is only for bookkeeping. A particle with original row index $k=p+1-a$ that has already skipped $g$ moves uses $x_{u,k+g}$ when it next moves at time $u$.

A skip at time $v$ with current row $k'$ costs the following amount of cumulative degree relative to moving then and at every later time from that row,
$$
 D_{v,k'}=T_{v,k'}+\sum_{u>v}^{n}\left(T_{u,k'}-T_{u,k'+1}\right).
$$
For several skips on a particle sum these costs, incrementing $k'$ after each skip. This identity telescopes by comparing the formal schedules with the first zero, one, two and subsequent skips inserted. Intermediate schedules need not be feasible paths. Only the initial and final schedules enter the difference.

For $k'<p_j$ we have $T_{u,k'}=T_{u+1,k'+1}$, so $D_{v,k'}=T_{n,k'}=1$. For $k'>p_j$ it is zero. For $k'=p_j$ it is
$$
 D_{v,p_j}=\min(n-v+1,p_{j+1}-p_j).
$$
The rows at skips in the numerator are precisely $p-m+1,\ldots,p+q-1$, once each. For $j<i$ the total cost is zero. For $j>i$ it is $m+q-1$. For $j=i$ the rows below $p$ cost $m-1$, and row $p$ occurs at the first skip of the first particle. Its time $v$ satisfies $n-v+1\ge q$, so it costs $q$. Higher rows cost zero. Thus the loss in cumulative degree is $r_i-1$ for all $j\ge i$ and zero otherwise. Taking consecutive differences gives exactly the multigrading claimed.

This argument concerns the indicated chart in the Lie-theoretic mirror. It uses no identification with a different toric degeneration of the partial flag.
