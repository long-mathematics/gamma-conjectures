# Lie algebra and solutions at the two ends

We use the [geometric input](reference.md) and the calculation in [minuscule.py](minuscule.py). Everything below concerns the two minuscule spaces, with both presentations of the Cayley plane included. Denote the cohomology by $V$. Matrices on $V$ use Schubert coordinates. A subscript on an endomorphism denotes the shift of complex codimension. We use $J$ for the bilinear Poincaré form. An additional positive Hermitian metric will only be used in the linear algebra.

## A normal Euler operator

For a fundamental-coordinate label $w$, let $F_i$ send it to $s_i w$ if $w_i=1$, and to zero otherwise. Put $E_i=F_i^\mathsf T$ and $K_i=\operatorname{diag}(w_i)$. We have
$$
 [E_i,F_j]=\delta_{ij}K_i,\quad [K_i,F_j]=-C_{ij}F_j,\qquad
 (\operatorname{ad} F_i)^{1-C_{ij}}F_j=0\quad(i\ne j),
$$
with the Cartan matrix convention of [the reference](reference.md). These are direct tests in the program. Transposition gives the raising relations. This is a nonzero representation of the simple Lie algebra of the indicated type, hence is faithful. Call its image $\mathfrak g$. The code takes all iterated brackets of the $F_i$ with one further simple generator, keeping one vector per root and testing equality up to sign for duplicates. Together with their transposes and the $K_i$ this gives 78 or 133 independent matrices, as checked by rank. In particular we can test membership by a rational rank calculation. The grading $\mu$ is in the span of the $K_i$.

We have $H=\sum_i F_i$. Write $\theta=\sum c_i\alpha_i$ for the highest root. The quantum term $Q$ of $A/r=H+Q$ is the transpose, up to sign, of the bracket for $\theta$, with $\sum c_i=r-1$. Direct checks give
$$
             [Q,Q^\mathsf T]=\sum c_i K_i,\qquad
             [F_i,Q^\mathsf T]=0.
$$
For each $w$ write $\omega_k-w=\sum m_i\alpha_i$. Make the weight basis orthogonal with squared norms
$$
          \prod_i(s c_i)^{m_i},\qquad
          s=\left(\prod_i c_i^{-c_i}\right)^{1/r}.
$$
Then $F_i^\dagger=s c_i E_i$ and $Q^\dagger=s Q^\mathsf T$. Indeed an arrow of $Q$ increases the weight by $\theta$, so the ratio of squared norms is $\prod_i(s c_i)^{-c_i}=s$. It follows that $\mathfrak g$ is closed under adjoints and $[A,A^\dagger]=0$. In particular the complex trace pairing $\operatorname{tr}(XY)$ is nondegenerate on $\mathfrak g$. Its orthogonal projection commutes with adjoints and with the adjoint Lie action. The latter follows by cyclic invariance of trace.

## Quantum multiplication and primitive lines

Put $a=2\pi/r$, $\omega=e^{ia}$, $D=e^{ia\mu}$. We have $DAD^{-1}=\omega A$. Write
$$
 \mathfrak h=\ker(\operatorname{ad}A|_{\mathfrak g}).
$$
Normality implies that $\mathfrak h$ is closed under adjoints, by using the eigenspace decomposition of $A$. Compute this kernel in each residue degree for conjugation by $D$. The nonzero parts have dimension one, in the following degrees.

| Type | Residues |
| --- | --- |
| $E_6$ | $1,4,5,7,8,11$ |
| $E_7$ | $1,5,7,9,11,13,17$ |

The program tests every pair of basis elements for commutation. Thus $\mathfrak h$ acts by simultaneously unitarily diagonalizable matrices. We explain why these are **quantum** multiplication operators. For a basis element $X$ of residue degree $d$ we have
$$
                  X=X_d+X_{d-r},\qquad x=X_d 1.
$$
Using the ordinary product from the restriction matrix, we check $X_d=x\cup$. The operator $x\star$ at one also commutes with $A$ and has the same highest part. All its corrections lower degree, by the virtual dimension formula. If $X-x\star$ were nonzero, its highest homogeneous part would strictly lower degree and commute with $H$, by taking the highest possible degree in the commutator with $A$.

Such a map vanishes. A primitive vector in degree $b$ is killed by $H^{f-2b+1}$. On any lower nonnegative degree that power is injective by hard Lefschetz, so the map must kill the primitive vector. Its entire Lefschetz string is then killed. This proves $X=x\star$.

Take the computed primitive integer kernel rows in increasing residue order. The linear combination with coefficients $1,2,4,\ldots$ has square-free characteristic polynomial by a gcd calculation in every presentation. This single quantum multiplication operator generates an algebra of dimension $N$ isomorphic over $\mathbb C$ to $\mathbb C^N$. Quantum multiplication is faithful by evaluation at the unit. Thus the full small algebra is semisimple. Its primitive idempotent lines are the joint weight lines of $\mathfrak h$, including those with repeated $A$ value. In particular these lines are mutually orthogonal for the auxiliary metric as well as for $J$.

Convergence of the big product near this point follows from semisimplicity of the small product by [Cotti, Remark 6.3 and Theorem 6.6](https://arxiv.org/pdf/2011.04498v4). We use the analytic sectorial solutions of [Galkin, Golyshev and Iritani (GGI), Proposition 2.5.1](https://arxiv.org/pdf/1404.6407v4). For background on the minuscule representation description see [Golyshev and Manivel, §8](https://arxiv.org/pdf/1106.3120v1). Here the root actions and their compatibility with quantum multiplication have been tested directly.

## The Gamma frame

Use the reference basis of $K=K_0(X)\otimes\mathbb C$. Let $p_j(TX)$ be the sum of the $j$th powers of the ordinary tangent Chern roots. Define the frames $g,B:K\to V$ by
$$
\begin{aligned}
 g(v)&=(2\pi)^{-f/2}\widehat\Gamma_X
                    \sum_{j\ge0}(2\pi i)^j\operatorname{ch}_j(v),\\
 B(v)&=\exp\left(-\sum_{\substack{j>0\\j\ \mathrm{even}}}
          \frac{B_j}{2j\,j!}p_j(TX)\right)\operatorname{ch}(v),
\end{aligned}
$$
where $B_j$ is a Bernoulli number. The key equality is
$$
                        g^{-1}\mathfrak g g=B^{-1}\mathfrak g B. \tag{1}
$$
Scale degree $j$ by $(2\pi i)^{-j}$. This normalizes $\mathfrak g$ since it has a homogeneous basis. On the left frame this removes the grading factors in the Chern character and scales the terms of $\log\widehat\Gamma_X$. The series
$$
         \log\Gamma(1+x)=-\gamma x+
                  \sum_{j\ge2}(-1)^j\zeta(j)x^j/j
$$
then gives exactly the displayed even terms by Euler's evaluation. For **every odd** $j\le f$, including one, the cup matrix of $p_j(TX)$ belongs to $\mathfrak g$. To check this, multiply row $w$ of the restriction matrix by the sum of $j$th powers of the tangent weights there evaluated at $2\rho^\vee$. Invert the restriction matrix on the left, retain shift $j$, and check membership by rank among the bracket matrices of degree $j$. This also tests vanishing above the possible root heights. Thus the other factor is an exponential of a Lie element and normalizes the Lie algebra. The scalar factor is immaterial. This proves (1) and exhibits a rational model for the left side.

## Fundamental matrices normalize the Lie algebra

Write $t=1/z$ on the logarithmic cover. The equation is $Y'=(-A+\mu/t)Y$. Its calibration at zero in $t$, in [GGI, Proposition 2.3.1](https://arxiv.org/pdf/1404.6407v4), takes the form
$$
 \mathcal Y(t)=t^\mu F(t^r)t^{-rH},\qquad
 q\frac{dF}{dq}=-(H+qQ)F+FH,\qquad F(0)=I.
$$
Indeed, substitution first gives the equation for $F$ in $t$ with exponents divisible by $r$ on the right in its coefficients. The recurrence for the coefficient at $t^l$ uses $l+r\operatorname{ad}H$, invertible for $l>0$ by nilpotence, so the other powers vanish.

Conjugation by $F$ on $\operatorname{End}V$, denoted by $U$, satisfies
$$
         qU'=-\operatorname{ad}(H+qQ)U+U\operatorname{ad}H .
$$
Restrict the domain to $\mathfrak g$ and project the target to $\operatorname{End}V/\mathfrak g$. The induced equation has initial value zero. Its positive coefficient operators are once again positive integers plus nilpotents, because the two nilpotent actions commute. Hence this projection vanishes. Continuation gives the normalization for all $t$, including the other factors since $\mu,H\in\mathfrak g$.

For an admissible sector $s$ at infinity in $t$, identify the column space of the GGI sectorial solution with $V$ by sending the column labels to the corresponding normalized idempotents. The resulting fundamental matrix is
$$
              F_s(t)=(I+o(1))e^{-tA}
$$
on a sector of opening greater than $\pi$. It too normalizes $\mathfrak g$. For an $\operatorname{ad}A$ eigenvector $X\in\mathfrak g$ of value $\beta$, the solution $F_s X F_s^{-1}$ of the induced equation is $e^{-t\beta}(X+o(1))$. Project to $\mathfrak g^\perp$ for trace. This projection commutes with the equation, so the result is $F_s C F_s^{-1}$ with constant $C$, and is $e^{-t\beta}o(1)$. Multiply by $e^{t\beta}$ and strip off the two factors tending to the identity. The component $C_\nu$ for $\operatorname{ad}A$ at $\nu$ would give $e^{t(\beta-\nu)}C_\nu=o(1)$. For $\nu=\beta$ this forces $C_\nu=0$ immediately. Every other component grows along some interior ray if nonzero. Since $\operatorname{ad}A$ is diagonalizable, this proves the assertion.

In consequence, for $s_v(t)=\mathcal Y(t)g(v)$ we have a constant isomorphism
$$
           R_s=F_s^{-1}\mathcal Y g,\qquad
           R_s(B^{-1}\mathfrak g B)R_s^{-1}=\mathfrak g.
$$
For the line twist we also have the exact identity
$$
                    s_{L^jv}(t)=D^j s_v(e^{-iaj}t).
$$
Indeed on substituting into the calibration the residual factor is $e^{2\pi i jH}$ on the input of $\mathcal Y$, as required by the graded Chern character. In particular this convention fixes the sense of rotation in [the two filtrations](rays.md).
