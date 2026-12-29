# A blowup transfer for Gamma II

Proposed proof for independent review. This also gives a different regime for [the principal-class question](#the-principal-object-at-negative-exceptional-weight). We use [Iritani's formal decomposition, Theorem 5.18](https://arxiv.org/pdf/2307.13555v3#page=58), [Orlov's blowup formula in the indexing of Shen and Shoemaker, Theorem 1.1](https://arxiv.org/pdf/2502.08762v2#page=3), and [GGI, §§2.5–2.6 and 4.6](https://arxiv.org/pdf/1404.6407v4). For the vertical comparison see also [Shen and Shoemaker, Theorem 1.4](https://arxiv.org/pdf/2502.08762v2#page=5). We will need the **internal** order of the blocks at nonzero horizontal weights.

Let $p:Y=\operatorname{Bl}_Z X\to X$ be a blowup of smooth complex projective varieties with smooth connected center $i:Z\to X$ of codimension $r=m+1\ge2$. Assume $X,Y,Z$ are Fano, allowing a point center. Use $E$, $j:E\to Y$, $\pi:E\to Z$, $c=c_1(X)$, $c_Z=c_1(Z)$ and $\rho=c_1(N_{Z/X})$. Assume
$$
                   i^*c=s c_Z,\qquad s>0.
$$
Take $s=1$ for a point. Thus $\rho=(s-1)c_Z$. Use a logarithmic small quantum parameter $L$ on $X$ and
$$
          L_\epsilon=p^*(L+c\log\epsilon),\qquad 0<\epsilon\ll1
$$
on $Y$. Use even cohomology and the index convention in which $v$ denotes the column with initial class $\widehat\Gamma v$.

**Claim.** Suppose the Euler spectra on $X$ at $L$ and on $Z$ at $i^*L$ are simple, and [Gamma II](https://arxiv.org/pdf/1404.6407v4#page=35) holds at these points. Then $Y$ has simple Euler spectrum at $L_\epsilon$ and satisfies Gamma II there. The full exceptional collection can be obtained by mutations from a blowup collection. In particular the criterion on $Z$ applies to simple small spectra in Picard rank one without choosing the restriction of $L$ in a special chamber. The proof uses two different horizontal scales, even when $s<1$.

No extra big convergence hypothesis is needed at a simple small spectrum. Indeed the formal products at such a Fano point exist coefficientwise, by the dimension bound at any fixed number of nondivisor insertions and the divisor equation. If $A$ denotes Euler multiplication, then $1,A1,\ldots,A^{n-1}1$ form a basis for $n=\dim H$. The eigenvalues are distinct and every idempotent occurs in the unit. Multiplication by any flat basis class $\phi_i$ is therefore $C_i(A)$, a polynomial in $A$ with coefficients analytic in its entries, obtained by expanding $\phi_i$ in that cyclic basis. The flatness identity $\partial_i A=C_i+[C_i,\mu]$ gives an analytic ODE on each radial segment, with analytic dependence on its direction. This realizes the given formal product by uniqueness of its radial coefficients. Odd cohomology is absent under the full exceptional collection hypotheses, and hence on $Y$ too. For a one-dimensional factor a point has the evident one-object convention.

The [semisimple extension](coalescence.md) allows repeated Euler eigenvalues on either input, with realization at a nearby tame point. The [general transfer on germs](germs.md) also allows nonsemisimple small points and arbitrary anticanonical restriction.

## Orders and statements to be proved

For $k\in\mathbb Z$ write
$$
 \theta_k=(2k+1)\pi/m,\quad \alpha_k=m e^{-i\theta_k},\quad
 L_k=i^*L+i\theta_k\rho,\qquad
 \Phi_k(F)=j_*(\mathcal O_E(k)\otimes\pi^*F).
$$
By proportionality, all the $L_k$ differ from $i^*L$ by anticanonical translations. Spectrum scales by the scalar exponential of the translation parameter and the marking rotates with the inverse ray. Explicitly the column at $L+a c_1$ is $e^{-a\mu}$ times the column at $L$ evaluated at $e^a t$ with the continued logarithm. This follows from homogeneity of the calibration and the divisor exponential. Thus the center hypotheses hold at all these lifts.

Use an inverse ray $t=e^{i\theta}R$ with $\theta$ generic and sufficiently close to zero, in particular $|\theta|<\pi/m$. The GGI phase is $\phi=-\pi/2-\theta$. The ordering is decreasing $\Re(e^{i\theta}u)$, which equals $\Im(e^{-i\phi}u)$. Use the two sets
$$
  J=\{k:|\theta_k-\theta|<\pi/2\},\qquad
  K=\{k:|\theta_k-\theta-\pi|<\pi/2\}.
$$
Their union is an interval of $m$ consecutive integers $-a,\ldots,m-1-a$, with $0\le a\le m$. Their order as integers has $J$ before $K$. Choose $\theta$ so all projected heights of the distinct limiting points $0,\alpha_k$ differ and all projected heights within the lists on $X$ and $Z$ at the indicated lifts differ. This excludes only finitely many local directions.

The three comparisons we need are as follows.

1. The positive-height groups $J$ give a **prefix** in projected order. In any of its groups the prefix flag is the transported center prefix at $L_k$, modulo the preceding full groups. Transport uses $\Phi_k$ on modified Chern characters.
2. After that prefix, the group tending to zero gives the base prefix flag at $L$, transported by $p^*$ modulo the positive groups.
3. The negative-height groups $K$ give a **suffix**. Read in reverse on the ray $\theta+\pi$, they give the analogous center flags, starting at the very end.

Prefix and suffix refer to spans. On the two rays these are exactly the decay flags of the same marked basis by [GGI, Proposition 2.5.1](https://arxiv.org/pdf/1404.6407v4), since both boundary rays are inside its slightly enlarged sector. The formula $\Phi_k$ on cohomology is in [the vertical calculation](satellite.md). We establish these statements using cuts, without assuming that the formal splitting converges.

## The center groups and their internal scale

Write $Q_h^d=h^{c\cdot d}\exp(L\cdot d)$ as in [the first proof](README.md). At exceptional weight one the small matrix $A(h)$ tends to groups $0,\alpha_k$ of sizes $\dim H(X)$ and $\dim H(Z)$ respectively by [the spectral calculation](higher.md#spectral-groups). For a chosen $k$ take $j_0=k\bmod m$ between 0 and $m-1$. Denote the corresponding row of the formal map by $D$ and the target bulk by $\varsigma(h)$. The constant divisor part of the bulk is $i\theta_{j_0}\rho$, and its scalar part $a(h)$ satisfies $a(0)=\alpha_k$. Write $\Lambda=i^*c$. In (5.43) of the decomposition theorem the two target matrices are
$$
 C=(c_Z+(1-d_Z)\varsigma)\star,\qquad
 M=(\Lambda+h\partial_h\varsigma)\star ,
$$
where $d_Z$ is the codimension grading. The product uses the indicated bulk and weights $Q_h^{i_*\beta}$. Subtract the scalar $a(h)$ from $C$ and $h\partial_h a$ from $M$. At $h=\epsilon u$, conjugate both remainders by $\epsilon^{s\mu_Z}$ and divide by $\epsilon^s$. The resulting leading terms are
$$
                     U_k(u),\qquad s\,U_k(u),                         \tag{19}
$$
where $U_k(u)$ denotes $c_Z\star$ at weights $u^{\Lambda\cdot\beta}\exp(L_k\cdot\beta)$.

In fact $\Lambda=s c_Z$ exactly cancels the degree scaling of center curves. The remaining bulk has the limiting divisor above, the other divisor terms are $O(\epsilon)$, and higher terms have a further factor $\epsilon^{s(d-1)}$ in codimension $d\ge2$. The unit shift is already removed. This gives (19) with error $O(\epsilon^{\min(1,s)})$. The exponents in $u$ are integral. All estimates apply to finite jets. The constant divisor is handled by the divisor equation and at any fixed horizontal order only finitely many center degrees occur. Equivalently one can compute the scaled limits coefficientwise and retain a polynomial in $u$, since the small center product is finite.

Use total degree $N$ in $h,z$ for $D_N$ and degree $N$ in $h$ for $C_N,M_N,a_N$, taking for example
$$
              (N+1)\min(1,s)>4(1+s)(1+\dim X).
$$
The two unscaled intertwining residuals [displayed in the base proof](README.md#finite-truncation-of-the-formal-comparison) are $O((|h|+|z|)^{N+1})$ with target grading $\mu_Z$. This follows from (5.41) and (5.43), including the $z$ equation. At $z=0$ the restriction of $D_N$ to its spectral group has bounded inverse by the constant isomorphism and spectral separation. Thus at $h=\epsilon$ the group has spectrum
$$
          a_N(\epsilon)+\epsilon^s
              \operatorname{Spec}(U_k(1)+O(\epsilon^{\min(1,s)})).    \tag{20}
$$
The truncation error after the indicated operations costs at most a factor $\epsilon^{-s(1+\dim Z)}$. Together with [(11)](higher.md) this proves simplicity and all strict height comparisons used here. The scalar $a_N$ must be retained since some of its terms can be larger than the internal scale.

### Isolating a group on its own ray

First use $t$ of argument $\theta_k$. This group is strictly first with a fixed gap for $h$ small. Let $W_k(h,t)$ be the corresponding space of solution values, continued to other $t$ on the logarithmic cover. Its indices are exactly $\Phi_k H(Z)$. Indeed for $h=0$ the log-free boundary values of those columns have rate $\alpha_k$ by [(15)–(16)](satellite.md). They are independent by the blowup formula, or directly by the triangular map to the first exceptional coordinate. For $h\ne0$ the cut space has constant indices on the small positive interval. Extracting the log-free term as in [the first proof](README.md#the-two-scales) gives inclusion at the boundary and hence equality by dimension. The radial logarithm acts on these indices by restriction of $c$ to $Z$.

At $t$ on either required ray with $|\arg t-\theta_k|<\pi/2$, this space is an $O(1/|t|)$ graph over the $k$th Riesz space, uniformly for small complex $h$. Start the integral equation on $t+e^{i\theta_k}v$, $v\ge0$, as in [the translated-ray argument](higher.md#two-tilted-rays-for-codimension-three). This uses the fixed gap on the central ray $\theta_k$. In particular the restriction of $D_N$ to $W_k$ has uniformly bounded inverse on the tail before grading. The same conclusion holds at large $t$ along any closed subsector of this half-sector.

Along the chosen ray a cut between projected eigenvalues inside this group gives, on $W_k$, the rank predicted by the corresponding number of eigenvalues. Indeed take coordinates on the fixed $k$th Riesz space by projection along the other groups. Invariance and the graph estimate give there the equation with constant part the restriction of $-A(h)$ in the $t$ variable and perturbation $O(1/|t|)$. At fixed $h$ the [integral equation for a cut](../flag-bundles/limits.md#exponential-cuts) applies. These subspaces in the flat framing are independent of small positive $\epsilon$ since they are intersections of the whole cut space and the constant group of indices on the central ray. No uniform gap within the group in the original unscaled coordinates is needed.

### Internal comparison

Put $x=\epsilon^s t$, $h=\epsilon u$. For a column $y$ with index $\Phi_k b$ take the transform
$$
          g=e^{t a_N(h)}\epsilon^{s\mu_Z}D_N(h,1/t)y.
$$
The transformed equations, first at $u=1$ on $|x|\ge x_0>0$ and second at each fixed nonzero $x$ for $|u|\le2$, have the respective forms
$$
 \begin{split}
 \partial_x g&=(-U_k(1)+\mu_Z/x+O(\epsilon^{\min(1,s)}))g,\\
 u\partial_u g&=(-xs U_k(u)+O_x(\epsilon^{\min(1,s)}))g .
 \end{split}                                                          \tag{21}
$$
Here the radial equation is used on the punctured disc, with left coefficient extending holomorphically across zero. The scalar exponential cancels exactly in estimating either residual. The first division is by $\epsilon^s$, the second by $z=\epsilon^s/x$. The graded condition number costs at most a factor $\epsilon^{-s\dim Z}$. Thus the chosen truncation and (19) give these uniformities including on complex $x$ rays with the indicated argument.

Apply the radial equation to the matrix with the right factor $u^{\Lambda\cup}$ on the indices $b$, so an extra right term $G(\Lambda\cup)$ occurs. The log-free initial value converges by [(18)](satellite.md). The constant coefficient in the matrix recursion tends to $G\mapsto -x(\Lambda\cup)G+G(\Lambda\cup)$, nilpotent. Therefore the [Taylor recursion argument](README.md#recovering-the-marked-columns) gives the limit at $u=1$,
$$
                         g\ \longrightarrow\
                    \kappa_k s^Z_b(L_k,1/x).                          \tag{22}
$$
Take a fixed index in a transferred cut at height $\Re(e^{i\arg x}a_N(\epsilon))+\epsilon^s b_0$ where $b_0$ is a strict center cut. Multiplication of $g$ by $e^{b_0|x|}$ gives a bounded solution at each fixed $\epsilon$. The first equation of (21), parametrized by $|x|$, now has fixed separated constant part and perturbation uniformly small on a sufficiently late tail. As in [the base tail argument](README.md#passing-the-cut), its supremum is bounded by a uniform multiple of the norm at the initial point of the tail. This norm stays bounded by (22). The limit therefore satisfies the desired center cut. Equality follows from dimension.

This establishes the internal comparisons. The $W_k$ for $k\in J$ are pointwise independent on a tail by the graph estimates and hence independent in the framing. Taking their sums above a given positive cut, with the indicated partial group if present, exhausts the full cut by dimension. For $K$ apply the same argument on the ray $\theta+\pi$. These are assertions 1 and 3.

## The middle group as a quotient

On the ray $\theta$ let $W_+$ denote the cut containing all the positive groups alone and $W_{\ge}$ the cut also containing the base group. Choose cuts fixed within the limiting gaps, including the empty or full space when appropriate. Then in the flat framing
$$
 W_+=\bigoplus_{k\in J}\Phi_k H(Z),\qquad
 W_{\ge}=W_+\oplus p^*H(X).                                           \tag{23}
$$
For the second assertion, at $h=0$ the log-free pullback columns have at most polynomial growth by [(6)](integral.md), and the positive columns are in the desired space by the same tilted-ray and graph arguments above. Together they are independent by the blowup formula. Extract the constant logarithmic coefficient for indices at small $h>0$ and compare dimensions. The classical logarithms act separately on each summand. This proves (23) also under continuation to small complex $h$.

We give the error estimate on this quotient. It is important since a representative in $p^*H(X)$ can have a large component in $W_+$. Write $D_N^X$ for the base row of the truncated formal comparison and $C_N^X$ for its Euler matrix. Uniformly for $t$ on this ray sufficiently large and $h$ sufficiently small,
$$
          \|D_N^X(h,1/t)|_{W_+(h,t)}\|
              \le C(|h|+|t|^{-1})^{N+1}.                              \tag{24}
$$
To prove this, put $t=e^{i\theta}R$. The actual solution starting in $W_+$ at $R$ has norm at $S\ge R$ bounded by $C e^{-2\delta(S-R)}$ times its initial norm for a fixed $\delta>0$. Use the two-kernel integral equation with cut $2\delta$ in the fixed gap. The backward evolution for the target equation with constant Euler term $C_N^X(h)$ and grading term $\mu_X/S$ costs at most $C e^{\delta(S-R)}$. Indeed the limiting Euler matrix $C_N^X(0)$ is nilpotent since the constant bulk starts in codimension $r$. In a fixed Jordan scaling it is arbitrarily small, and one then takes $h$ small and $R$ large. The image under $D_N^X$ solves this target equation up to the unscaled first residual times the original column. Integrate backwards from infinity. The boundary term vanishes by the two bounds and boundedness of the polynomial $D_N^X$. The integral of the residual gives (24).

Let $P_+(h)$ be the constant-in-$t$ Riesz projector of $A(h)$ for the positive groups. Represent each class in $W_{\ge}/W_+$ by the unique element $v$ of $W_{\ge}$ with $P_+v=0$. This has bounded projection norm, since $W_+$ is an $O(1/|t|)$ graph over the image of $P_+$. The representatives themselves form an $O(1/|t|)$ graph over the base Riesz space by the corresponding estimate on $W_{\ge}$. Hence $D_N^X$ restricted to them has uniformly bounded inverse before grading.

For either derivative $\partial_t$ or $u\partial_u$, let $H$ be the actual left matrix of the equation on $Y$. A representative of a flat class satisfies
$$
                   \partial v=Hv+f_+,\qquad f_+\in W_+ .
$$
This follows by invariance of both cut spaces. Differentiating $P_+v=0$ gives $P_+f_+=-(\partial P_+)v-P_+Hv$. The inverse of $P_+|_{W_+}$ is uniformly bounded. Thus $\|f_+\|\le C\|v\|$ for the first derivative and $\|f_+\|\le C_x |t|\|v\|$ for the second. The holomorphic radial coefficient extends through $u=0$ by the graph descriptions. These estimates still hold for the left coefficient with the radial logarithm removed on the right.

Apply $\epsilon^{\mu_X}D_N^X$ with $x=\epsilon t$. By (24) these corrections cost at most $O(\epsilon^{N-\dim X})$ on the tail in the $x$ equation, and $O_x(\epsilon^{N-\dim X})$ at each fixed $x\ne0$ in the radial equation. Thus [(3)–(4)](README.md#uniform-comparison-on-the-tail) still hold. In the log-free initial value at $h=0$ the subtracted positive component is bounded by a constant times the norm of the original log-free column at $t=x/\epsilon$. This norm is $O_x(\epsilon^{-\dim X/2})$ by (6) and cancellation of $\log\epsilon+\log t$. Its projected contribution tends to zero by (24). The radial recursion therefore gives [(5)](README.md#recovering-the-marked-columns) on this quotient.

Use any internal base cut. The earlier space contains $W_+$ and lies inside $W_{\ge}$. Its projection to $H(X)$ in (23) is fixed along the small interval. The same real-parameter tail estimate, now along $x=e^{i\theta}|x|$, gives inclusion of these projected indices in the appropriate base cut. Indeed the representative map has bounded norm on the tail, and so preserves the growth bound for each fixed $\epsilon$. The transformed equation has the uniform perturbation estimate just proved. Equality by dimension proves assertion 2.

## Sorting actual objects

Use the blowup collection in the order
$$
      \Phi_{-a},\ldots,\Phi_{-1},\quad p^*,\quad
                       \Phi_0,\ldots,\Phi_{m-1-a}.
$$
Each symbol denotes a block. On $X$ choose a Gamma II realization at $L$ and phase $\phi$, and on each copy of $Z$ choose one at its $L_k$ and that same phase, using [GGI, Remark 4.6.3](https://arxiv.org/pdf/1404.6407v4#page=36) to change markings by mutations. These functors preserve the indicated indices by Riemann–Roch. The portion containing $J$ and the base is an initial segment and the portion containing $K$ is the rest. This follows from $\theta$ being close to zero, so that all negative integers in the interval belong to $J$.

In the initial segment select individual entries in the desired prefix order, positive groups then base. Move each next entry left over the intervening unselected ones by **right mutations of the entries it passes**. Their classes change, up to signs, by multiples of the selected entry. Inductively every unselected class agrees with its original modulo the selected classes. Thus the resulting prefixes are precisely the reordered raw prefix spans of assertions 1 and 2. In the final segment work from the right using left mutations of the passed entries, giving exactly the raw suffix spans of assertion 3. These operations preserve fullness and exceptionality.

The resulting classes agree up to signs with the normalized analytic indices. On the first part, each line is recovered inside its prefix by imposing vanishing of the pairing from that line to all preceding ones. On the last part do the dual construction from the suffix. In either case the triangular systems have unit determinant. Diagonal pairing one leaves only signs, by the Gamma pairing identity and the upper triangular Stokes pairing. This proves the claim.

## The principal object at negative exceptional weight

This consequence does **not** require either input Gamma II assertion, or simple spectrum on $X$. Retain the Fano and proportionality hypotheses. Fix $k\in\mathbb Z$ and a real $\theta$ with
$$
                 |\theta-\theta_k|<\min(\pi/2,\pi/m).
$$
On $Y$ take
$$
               \tau=p^*L+mE(\log\epsilon-i\theta).
$$
If $Z$ has simple strictly rightmost eigenvalue at
$$
           i^*L+i(\theta_k-\theta)\rho
$$
and its principal class is $[\widehat\Gamma_Z b]$, then the principal class on $Y$ is
$$
                           [\widehat\Gamma_Y\Phi_k b].                 \tag{25}
$$
Indeed apply anticanonical translation by $-\log\epsilon+i\theta$ on $Y$ to the earlier parameter with $L$ replaced by $L-i\theta c$. The $k$th limiting group is strictly first in projection and has positive height. The center cut argument (19)–(22) requires only a strict internal cut. The translation by $i\theta c_Z$ in interpreting its inverse ray gives the claimed center logarithm by adjunction. No comparison with the base beyond its limiting height zero is needed.

At $\theta=\theta_k$ the exceptional weight is $-\epsilon^{-m}$ and the specified lift uses $-i(2k+1)\pi E$. A Gamma point on the center gives the object $j_*\mathcal O_E(k)$. More generally an exceptional object on $Z$ giving the center class yields its exceptional image under $\Phi_k$. Full faithfulness for every $k$ follows by tensoring a blowup block by the restriction of an exceptional-divisor twist. This gives a family for [Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30). Shifting $k$ by one at the central angle changes the lift by $-2\pi i E$ and the object by tensoring with $\mathcal O_Y(-E)$, as required.

## Applications and a check on conventions

For $X=\mathbb P^n$ and a linear center $\mathbb P^{n-r}$ all the hypotheses hold by [GGI, Theorem 5.0.1](https://arxiv.org/pdf/1404.6407v4). Indeed $Y$ is Fano since $H-E$ resolves the linear projection and the graph gives an embedding by the two factors $H,H-E$. The anticanonical class has strictly positive coefficients in these factors.

Take $L=0$, $l=n-r+1$. In the [explicit toric polynomial](higher.md#consequences-and-checks), near $x_0=e^{-i\theta_k}$ the first perturbation satisfies
$$
       (x+x^r)^l=\epsilon^{n+1}x^{-r},\qquad
       W-mx_0=l(x+x^r)+O((x-x_0)^2).
$$
Thus dividing by $\epsilon^{(n+1)/l}$ gives the $l$ limiting corrections $l\exp(i(r\theta_k+2b\pi)/l)$ for $0\le b<l$. This checks the **sign** in (17) since $\rho=rH|_Z$. Near zero, $W/\epsilon$ tends to the $n+1$ base values. The [finite test](check.py) takes $\theta=\pi/673$ and $\epsilon=2^{-20}$. In all 66 cases $2\le r\le n\le12$, the root balls match the predicted labels uniquely to within $1/256$ after these translations and scalings. The comparison of every pair of actual projected values agrees with the order from the limiting groups and the scaled corrections. The [transcript](check.log) also counts the two sets of exceptional blocks. This tests the order and phase arithmetic only.

A second family is the blowup of $\mathbb P^n\times\mathbb P^n$ in the graph of a morphism $f:\mathbb P^n\to\mathbb P^n$ given by sections of $\mathcal O(d)$ with no common zero. Assume $n\ge2$, $d\ge1$ and
$$
                         n+1>(n-1)d .
$$
This includes every diagonal and the graph of any quadratic endomorphism of the plane. The graph ideal is generated after twisting by $\mathcal O(d,1)$ by the minors $f_i y_j-f_j y_i$, as is seen where a fixed $f_i$ is nonzero. The blowup embeds over the product into its product with a projective space by the Rees construction. Its final hyperplane class is $dH_1+H_2-E$. Now
$$
  c_1(Y)=(n-1)(dH_1+H_2-E)+(n+1-(n-1)d)H_1+2H_2,
$$
so $Y$ is Fano. Here $s=d+1$. Take distinct suitably scaled positive parameters on the two factors so all sums of Euler values are distinct. Only finitely many scale ratios need be avoided. The product has Gamma II by taking exterior tensor products of the projective-space bases at a common generic phase. The product connection and calibration on the sum locus factor, as in [the flag argument](../flag-fibrations/main.tex), and the order by sum of heights refines the product partial order. The center is a projective space with simple spectrum at every finite lift. This proves the claimed Gamma II application and also gives (25) on the negative exceptional lift.
