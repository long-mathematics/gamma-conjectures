# Exact amplitudes at the first two walls

Take $X_n=\mathbb P_{\mathbb P^n}(\mathcal O\oplus\mathcal O(n))$ for $n=1,2$ with $q_1=1,q_2=c$. Here $a=n$, $b=p=h=1$. Take the primitive functional $l$ with $l(H)=2$, $l(\xi)=-1$, zero on other degrees. Then $l\widehat\Gamma_X=0$. The [real parameter expansion](coefficients.md) includes $e^{(\log c)\xi}$, so one must subtract $\log c$ from the ratio calculated using the series without this factor.

Put
$$
 r=\frac{(2n+1)(\sqrt{2n+1}-1)}8,\qquad
 s=\frac{(2n+1)(\sqrt{2n+1}+1)}8,\qquad
 D(t)=t^{n(n+1)}\big(2(n+1)t+n(2n+1)\big).
$$
The [modulus wall](radius.md) is $c_R=27/1024$ for $n=1$ and $c_R=3125/4096$ for $n=2$. At the wall,
$$
 \frac{lJ_k}{G_k}=
 (-1)^{nk}\,2\pi(2n+1)\sqrt{\frac{D(r)}{-D(-s)}} + O(1/k).
 \tag{1}
$$
The positive amplitudes are approximately $9.7572481284$ and $4.5835219100$. In particular neither the two-cycle in the first example nor the nonzero constant in the second example can be removed by changing the normalization of the principal class.

## Critical values and the pairing

The two real roots of $t^{2n+1}(t+n)=c_R$ are $r,-s$. Substitution gives $u(-s)=(-1)^n u(r)$ for $u(t)=t^n(2t+2n+1)$, and the displayed rational values of $c_R$. These are the crossings from the modulus criterion. Indeed the critical points have $x=t^n,z=t^{n+1},y=z+nx$. At $-s$ we have $v=y/(nx)=1-s/n<0$. This is the real satellite, continued from $v=0$ as $c$ increases. Along $v<0$ the magnitude $|v|(1-v)^K$ increases strictly as $v$ decreases. At the crossing $|w|<s_*$, which follows also by substitution into $|w|=c_R/n^{2+2n}$ and $K=2n+1$. All other points outside the positive orbit and the satellite have strictly smaller modulus.

For the general family of [the chamber proof](README.md), consider the two equations
$$
 f=x^N-q_1(y-ax)^{ab},\qquad j=y^p(y-ax)^b-q_2 .
$$
Where all points are reduced, the squared Poincaré norm of a primitive idempotent at $(x,y)$ is the reciprocal of
$$
 \mathcal D=\det \frac{\partial(f,j)}{\partial(x,y)}
 =x^{N-1}y^{p-1}z^{b-1}(NB y-pha x),\qquad z=y-ax .
$$
Here and below the norm is bilinear. One can verify the trace directly. At a fixed solution $(x_0,y_0)$ form the determinant of the two rows
$$
 \left(\frac{F(x,y)-F(x_0,y)}{x-x_0},
       \frac{F(x_0,y)-F(x_0,y_0)}{y-y_0}\right)
 \quad(F=f,j).
$$
This polynomial vanishes at all other solutions since the matrix kills $(x-x_0,y-y_0)^t$ there. Its value at the given point is $\mathcal D$. Its sole term of total degree $d=N+B-2$ is $x^{N-1}y^{B-1}$ since $ab<N$. Evaluating at the quantum divisors $H,\xi$ and pairing with the unit gives one, by the grading and the classical top intersection. This identifies the norm by invariance of the pairing. The presentation follows from the toric mirror: the group values $x,y$ represent divisor multiplication, or one may recover them by differentiating $u$ in $\log q_1,\log q_2$. For the present two examples $\mathcal D=D(t)$.

## Normalizing the satellite

We give the normalization argument so that the sign in (1) can be checked without choosing an orientation of a thimble. Along a smooth path of parameters in SR let $u$ stay real rightmost, and write $e$ for its primitive idempotent, $\Delta=(e,e)$. Then
$$
 L=\lim_{t\to+\infty}e^{-tu}M(t)e,\qquad
 dL=\tfrac12 L\,d\log\Delta, \tag{2}
$$
where $t$ now denotes the positive radial variable and $M$ is the inverse flat matrix in [the coalescence argument](coalescence.md). Indeed, for a path coordinate $\sigma$, $M_\sigma=t M C_\sigma$ with $C_\sigma$ quantum multiplication by the parameter derivative, and $C_\sigma e=u_\sigma e$. Differentiating the normalized expression leaves just $e^{-tu}M e_\sigma$. Its limit is the coefficient of $e$ in $e_\sigma$ times $L$, which is $(e,e_\sigma)/\Delta$ times $L$. These limits can be passed through the integral in $\sigma$ on compact subarcs: the normal form in the coalescence argument gives uniform boundedness and pointwise convergence, with all other columns decaying. In the application below every point is reduced since $|w|<s_*$. The only possible critical collision of points from the elimination would have $|w|=s_*$. Thus (2) holds all along the path. At a collision of leading **values**, take the one-sided column limits proved there.

Start on the auxiliary ray $q_1=(-1)^n,q_2=-c$ for small $c$, with logarithms $i\pi n,-i\pi+\log c$. Here the satellite has $x,y>0$ and $z<0$. For general $a,b,p,h$ on the analogous signed ray the [positive weight](class.md#where-the-weight-concentrates) has Hessian at the maximum satisfying
$$
 \det(-f'')=\frac{pha x-NB y}{x y (ax-y)}>0 .
$$
Here $f$ denotes the entropy function (5) of the class calculation. Its second derivative in the first variable is negative near $c=0$. Stirling, uniformly near the maximum, gives the leading weight prefactor
$$
 (2\pi t)^{b-(d+2)/2}
 x^{-N/2} y^{-p/2}(ax-y)^{-b/2}
$$
evaluated at the stationary point. The two-dimensional lattice sum supplies $2\pi t/\sqrt{\det(-f'')}$. In detail, on a window of radius $t^{-2/5}$ in the scaled variables the cubic remainder in the exponent is $O(t^{-1/5})$. Rescaling by $\sqrt t$ yields the Gaussian Riemann sum. The rest of a fixed small neighborhood is bounded by a polynomial times $e^{-C t^{1/5}}$ relative to the leading exponential, and the outer region was bounded in the class calculation. Using $x^N y^p(ax-y)^b\det(-f'')=(-1)^b\mathcal D$ gives the scalar factor
$$
 (2\pi)^{b-d/2}/\sqrt{(-1)^b\mathcal D}
$$
after multiplying by $t^{d/2}e^{-tu}$. For our two cases $b=1$, multiplication by the sign and sine power in the [reflection formula](class.md#the-series-and-its-sign), followed by $l$, therefore gives
$$
 l L=\frac{(2\pi)^{-d/2}\,2\pi(2n+1)}{\sqrt{-\mathcal D}}.
$$
Indeed $l(Z)=-(2n+1)$ and no higher terms contribute.

Continue by reversing [the rotation path](coefficients.md#rotating-a-peripheral-point) and approaching the wall. In these examples $-\mathcal D=n x^d(1-(1+K)v)$ with $x=\lambda(1-v)^n$. The arguments of $1-v$ and $1-(1+K)v$ have continuous principal choices in the inversion disk. The phase of $\lambda$ is $-\arg U(w)$, chosen continuously from zero and returning to zero at the negative real $w$ since $U(-|w|)>0$ and $\operatorname{Im}U>0$ on the upper semicircle. There is no square-root sign change. A change of logarithms has no effect on $l L$ because the satellite class has rank zero. At the end common rotation is $(-1)^n$, changing $\mathcal D$ by $(-1)^{nd}=1$. Thus (2) gives the same formula with $\mathcal D=D(-s)$.

## The positive column and the ratio

For the scalar period the toric constant-term integral of $\exp(tW)$ at the positive point gives $(2\pi)^{-d/2}/\sqrt{D(r)}$ as coefficient of $t^{-d/2}e^{Tt}$. In detail, on the real angle torus only the zero angle has real part $T$ since the steps generate the lattice. The linear term vanishes and the negative angular Hessian is the logarithmic Hessian of the potential at the positive point. For the variables of [GHIKLS (26)](https://arxiv.org/pdf/2405.16979v4#page=33) its blocks are $x(I+\mathbf 1\mathbf 1^t)$, $-nx\mathbf 1$ and $n^2x+z+y$. The determinant is $D(r)$ by the Schur complement. Local Gaussian integration gives the stated constant. For $n=2$ the satellite has rank zero, so the positive column accounts for the entire scalar limit at the collision. In both cases $l$ kills the Gamma line of the positive column, using continuity at $n=2$.

Apply (2)–(3) of the [discrete criterion](coefficients.md#multiple-peripheral-phases) to both rows. The surviving phase for $l$ is $(-1)^n$ and for the scalar it is $1$. Taking the ratio proves (1).
