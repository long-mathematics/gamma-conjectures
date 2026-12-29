# Polynomial bounds on a degenerating tame arc

This lemma is for comparisons in which even the **internal** projected gaps tend to zero. We allow a logarithmic divisor parameter going to the large-radius boundary. We use the inverse variable $t=1/z$. See [GGI, Proposition 2.5.1, Lemma 2.5.4 and (2.5.6)](https://arxiv.org/pdf/1404.6407v4#page=11).

Consider a one-parameter restriction of a quantum connection with equations
$$
       \partial_t y=(-A(h)+\mu/t)y,\qquad
       h\partial_h y=-t B(h)y ,
$$
with $A,B$ holomorphic at $0$. We assume the usual constant pairing with $A,B$ self-adjoint and $\mu$ skew-adjoint. Assume $A$ is simple for small $h\ne0$. No condition at $0$ is needed. After a ramified cover there are analytic eigenvalues $u_i$ by the convergent Puiseux theorem. Take $h>0$ and a phase $\phi$ not parallel modulo $\pi$ to the leading coefficient of any difference $u_i-u_j$. Use the normalized asymptotically exponential matrix at phase $\phi$, written
$$
                Y_h(t)=P_h(t)e^{-t U(h)},\qquad U=\operatorname{diag}(u_i).
$$

**Lemma.** There are $C,c$ independent of $h,t$ for small positive $h$ and $|t|\ge1$ on **either** ray $\arg t=-\phi\pm\pi/2$ such that
$$
                 \|P_h(t)\|+\|P_h(t)^{-1}\|\le C h^{-c}.           \tag{33}
$$

## The dual connection

Write $R=(\lambda-A)^{-1}$. Use the dual equations
$$
        \partial_\lambda f=-R\mu f,\qquad
        h\partial_h f=B R\mu f .
$$
The rightmost $\mu$ in the second equation matters. In fact the $h$ equation is $h\partial_h f=-B\partial_\lambda f$, as also follows by integration by parts in (2.5.6). Direct substitution proves integrability using $[A,B]=0$ and $h\partial_h A=B+[B,\mu]$.

Choose normalized eigenvectors $\Psi_i$ on a narrow sector about the positive parameter ray. These are the normalized idempotents up to signs. The holomorphic germ $f_i$ at $\lambda=u_i$ with $f_i(u_i)=\Psi_i$ is flat in both variables. To spell this out, if $P_i$ is the rank-one spectral projection, $P_i\mu P_i=0$. The residue $-P_i\mu$ is square zero and kills $\Psi_i$. The regular Taylor recursion determines the holomorphic germ uniquely since all positive integers avoid the residue spectrum (see also GGI Lemma 2.5.4). Put $b_i=h\partial_h u_i$, the $i$th eigenvalue of $B$. In fixed coordinate $\lambda-u_i$ the parameter coefficient is $(B-b_i)R\mu$, holomorphic here. On $\Psi_i$ its value at the center is
$$
             \sum_{j\ne i}\frac{b_j-b_i}{u_i-u_j}P_j\mu\Psi_i .
$$
This equals $h\partial_h\Psi_i$ by differentiating the eigenvector and its normalization. The parameter defect consequently solves the $\lambda$ equation with zero holomorphic initial value, proving joint flatness.

## Uniform moderate growth

Pass to $h=\xi^e$ so all roots are holomorphic in $\xi$. Use the reduced divisor
$$
                  F(\xi,\lambda)=\xi\prod_j(\lambda-u_j(\xi))=0 .
$$
The Pfaffian system has at most simple poles along each smooth part by the adjugate formula and the single logarithmic parameter derivative. Its pullback to every transversal there is regular singular. By [Novikov and Yakovenko, §2.3, Theorem 2.7 (Deligne's criterion)](https://arxiv.org/pdf/math/0212334v1#page=11) every flat section on a relatively compact simply connected semianalytic region off the divisor satisfies a bound by $C|F|^{-b}$ for some $b$. One may add components where the form happens to be regular. We use this for a fixed branch of a jointly flat section, so the constants include its normalization.

Fix $i$. Around the outgoing direction $\phi$ take a fixed small open wedge in $w=\lambda-u_i(\xi)$. Shrink the sector in $\xi$ as necessary. All other differences avoid the closed wedge by a uniform angle by the choice on leading coefficients. Each nonzero difference has modulus at least $c_0|\xi|^g$ for some common integer $g\ge0$. The continued section $f_i$ is single valued on this wedge for $\xi$ in that sector, by the holomorphic initial germs. For
$$
                        |\xi|^{g+1}/2<|w|<R_0
$$
with any fixed finite $R_0$, this is a bounded simply connected semianalytic region in the two variables. Use a slightly larger ambient domain for the coefficients. The distance to every other graph in each $\lambda$ fiber is at least $c_1|\xi|^g$, so $|F|$ is bounded below by a positive constant times a power of $|\xi|$. This gives a common power bound on this portion of the contour.

For the smaller disc cover the circle $|w|=|\xi|^{g+1}$ by finitely many angular patches with radii between half and twice that radius. The same argument applies on each patch, using continuation from the regular germ in the disc that contains no other pole. The maximum principle gives the power bound down to $w=0$. For large $|w|$ the coefficient in the $\lambda$ equation is uniformly $O(1/|w|)$. Starting a little before $R_0$, taken large, gives
$$
                  \|f_i(u_i+w)\|\le C h^{-b'}(1+|w|)^{b'}
$$
throughout a slightly smaller wedge, with an increased exponent.

## The two boundary rays

For each ray tilt the integration direction a fixed small angle inside the wedge so that $\Re(t w)\ge c_2|t||w|$. The Laplace formula for column $i$ of $P_h$ is
$$
                    t\int_0^{\infty e^{i(\phi\pm\delta)}}
                                   f_i(u_i+w)e^{-t w}\,dw ,
$$
using the tilt appropriate to the ray. The preceding bound gives (33) for $P_h$ by rescaling the integration length by $|t|$. Finally $\det P_h$ is constant in $t$ by the differential equation, $\operatorname{tr}\mu=0$ and $\operatorname{tr} A=\operatorname{tr} U$. Its square is the reciprocal determinant of the fixed pairing by the idempotent normalization at infinity. Minors give the same type of estimate for the inverse.

This argument requires analyticity of the connection coefficients up to the parameter boundary, allowing the displayed logarithmic pole. A sequence of independently chosen tame matrices with small gaps need not satisfy those hypotheses.
