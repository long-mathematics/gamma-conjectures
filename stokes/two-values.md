# One residual Stokes space

29 December 2026. Proposed extension of the [Sanda–Shamoto comparison](https://doi.org/10.5802/aif.3321), for review.

A simple case of the Dubrovin type conjecture needs no tameness or construction of an exceptional basis of the residual category. The following argument includes even-dimensional ordinary complete intersections of index one. The [weighted calculation](../weighted/) gives a larger application.

## Two eigenvalues

Let $X$ be a smooth complex Fano manifold with Property $\mathcal O$ and Gamma I. Suppose the full small $c_1\star$ has just two distinct eigenvalues, the simple spectral radius $T$ and a real $v<T$. The multiplicity and Jordan blocks at $v$ are unrestricted. Then [Sanda–Shamoto, Definition 5.2](https://arxiv.org/pdf/1705.05989v2#page=32) holds with the two components
$$
 \left\langle\langle\mathcal O_X\rangle^\perp,\ \langle\mathcal O_X\rangle\right\rangle .
$$
Here the right orthogonal consists of objects $F$ with $\operatorname{RHom}(\mathcal O_X,F)=0$.

Indeed [Chen, Theorem 1.3](https://arxiv.org/pdf/2409.03922v2#page=2) supplies exponential type at this point. For a small positive angle $\theta$, the order on the labels $-v,-T$ is as written, since $\operatorname{Im}(e^{-i\theta}v)>\operatorname{Im}(e^{-i\theta}T)$. The structure sheaf is exceptional by Kodaira vanishing. By [Sanda–Shamoto, Lemma 6.11 and Proposition 6.12](https://arxiv.org/pdf/1705.05989v2#page=34), its component gives exactly the vanishing cycle at $T$ with phase $\theta$. Their Lemma 6.14 supplies the residual component at $v$ with the same phase. Explicitly, on both sides the first image is the right orthogonal to the last image for the corresponding nondegenerate pairing. Additivity gives the correct dimension, and their Lemma 5.1 identifies the pairings. Using each embedded category as its own frame now gives Definition 5.2. Their Remark 5.3 allows any generic angle.

In particular let $X$ be an ordinary smooth Fano complete intersection of index one and even dimension $n\ge4$ in projective space. Use [Ke, (3), Lemma 2.3, (5) and the end of §3](https://arxiv.org/pdf/1809.10869v1#page=3). The ambient relation has the two values $T=\prod d_j^{d_j}-\prod d_j!$ and $v=-\prod d_j!$. Each middle primitive class is acted on by $v$, and Ke proves Property $\mathcal O$ and Gamma I. Thus this application is independent of the new weighted degree-one formula. The original [Theorem 7.9 and Remark 7.10](https://arxiv.org/pdf/1705.05989v2#page=38) concern ordinary index greater than one and the odd-dimensional case of index one.

## Weighted complete intersections

For a smooth well formed weighted Fano complete intersection of dimension $n\ge2$, assume the [spectrum and Gamma I proof](../weighted/). At $r=1$ apply the two-value argument to $v=-C$. At $r>1$ with $m=n+1-r>0$ the values are precisely
$$
 0,\qquad u_k=T\exp(-2\pi i k/r),\qquad 0\le k<r.
$$
All the nonzero values are simple. Here the proof of [Sanda–Shamoto, Theorem 7.9](https://arxiv.org/pdf/1705.05989v2#page=38) applies from the choice of phases onward. To identify its inputs explicitly, put
$$
 \theta_{-u_k}=\theta-2\pi k/r,\qquad \theta_0=\theta
$$
for small positive generic $\theta$. The ordered tuple has $0$ first, then $-u_0,\ldots,-u_{r-1}$. The objects $\mathcal O_X(k)$ for $0\le k<r$ form an exceptional collection. Indeed for $0<j<r$, $H^*(\mathcal O_X(-j))=0$ by negativity and Kodaira vanishing applied to $K_X\otimes\mathcal O_X(r-j)$. Proposition 6.12 identifies the corresponding $r$ vanishing cycles. Lemma 6.14 again identifies the right orthogonal of the whole collection with the remaining cycle, at zero. This gives the tuple with identity frames.

The passage back to a common phase is important here. The two changes of splitting in the proof of Theorem 7.9 first truncate the tuple of angles at $\theta-\pi$, then compare the truncated angles with the common angle. The inversion sets computed there depend only on the ordered points $0,-u_k$ and these angles. They are unchanged by positive dilation of $T$ or by any change of the dimension of the central space. Hence the same two braid actions relate the splittings, and their Theorem 4.23 transports the framed decomposition. The geometric ingredients of their preceding lemmas for ordinary projective space are replaced here by exponential type, the displayed spectrum, and Gamma I.

Finally if $m=0$, equality of all the fractions implies equality of the multisets of degrees and weights greater than one. This follows by descending induction on the reduced denominator, counting multiples. At the largest remaining weight $h>1$ restrict to the locus of its coordinates alone. Only the equations of degree $h$ can restrict nontrivially, and there they are linear. Their square coefficient matrix must be invertible because this locus is missed. Eliminate those variables and equations and repeat, since any remaining weight stratum with a common divisor would lift into the forbidden locus. The remaining linear equations in ordinary projective space cut out $\mathbb P^n$. Use [GGI, Theorem 5.0.1](https://arxiv.org/pdf/1404.6407v4) and Sanda–Shamoto Remark 5.4, or the standard full line bundle collection with the same nonzero phases.

This comparison of subcategories only asks for the small Stokes spaces. It leaves the individual exceptional objects inside a multiple-value block undetermined whenever the finer Gamma II question is applicable.
