# A sharp three-quarter scale in 32 projections

Use [the tuned projection](tuned.md). The cases are specified in [the table](strips.log) by their sixfold and ordered vertical labels. These are the projections in the [fan calculation](links.py) having a triangular face with $m=3$, $k=2$ and negative $K$. All claims concern real parameters.

Fix a row and take the vertical coefficients to be one. For the other labels put
$$
       \epsilon\, a_j=\epsilon\exp(\epsilon^{3/4} v_j),\qquad
                    \epsilon>0,\quad v\in\mathbb R^{N_h},
$$
where $N_h$ is the number of horizontal labels. Write $M=\min_{y>0}P_1(y)$ with every $a_j=1$. The integer in the **floor** column is $\lfloor10^6 M\rfloor$. Each expression under **forms** denotes a linear form $L_R(v)=\sum_{i\in R} c_i v_i$. For instance **+0,-1** denotes $v_0-v_1$. These forms use the original ray labels, with the two vertical entries absent.

**Claim.** On bounded sets of $v$ the limiting region of simple strict rightmost dominance is the intersection of the strips
$$
                             2|L_R(v)|<M .                         \tag{1}
$$
More precisely, every compact subset of this region has the Gamma line and a simple strictly rightmost positive mirror value for all sufficiently small $\epsilon$. Every compact subset where some $2|L_R(v)|>M$ lacks a simple strictly rightmost value for all sufficiently small $\epsilon$.

There is also a local analytic description including the boundary. With $\lambda=\epsilon^{1/4}$ there are two real analytic inequalities per listed form
$$
              D_{R,\pm}(\lambda,v)>0,\qquad
              D_{R,\pm}(0,v)=M\pm 2L_R(v) ,                        \tag{2}
$$
whose conjunction is equivalent to SR for small positive $\lambda$. The assertion is local near every bounded $v$ at $\lambda=0$. At equality with a leading conjugate pair there is no SR. Away from intersections the walls deform as analytic graphs by the implicit function theorem. We make no decision from (1) alone at exact equality. The same estimates show that detuning a listed form by asymptotically more than $\epsilon^{3/4}$ in the logarithms destroys strict dominance of the positive point, even if the coefficients tend to one.

## Proof

The [input verifier](strips.py) computes the relations from the original facet bases and checks the complete list of even supports for each indicated pair. It checks $M>3$. For every support $C_0=0$. Each face is a triangle with one of these descriptions.

* A listed support has $k=2,K=-1,B_2=0,B_3=2$ at all ones.
* Every other support has $k\le0$.

Here $K$ varies analytically with $a$ and stays negative in the first case. The [polynomial test](collision.md) at $a=1$ checks the full ordinary linear group. Its positive member with coefficient $M$ is simple at that scale. Every other coefficient of that group has real part strictly smaller.

Consider any sequence of critical points for which $W\to2$, with $\lambda\downarrow0$ and $v$ bounded. Other limiting values stay separated to the left by the boundary characteristic polynomial and continuity. We show that, up to a subsequence, only the positive point and four branches per listed form can compete.

### Bounded horizontal coordinates

If $y$ stays in a compact subset of the torus, the limiting point is critical for $P_1$ at all ones and $(W-2)/\epsilon$ tends to its critical value. At the positive minimum the implicit function theorem gives exactly the positive branch locally. Any other **isolated** critical point at all ones contributes its positive local multiplicity to the ordinary linear group at $a=1$. Indeed solve the vertical equation near $z=1$ and divide the horizontal equations by $\epsilon$. Stability of local degree for an isolated complex zero gives this multiplicity for the perturbed equations. A zero at any other isolated point of equal real part would contradict the separation or simplicity check at $M$.

For a nonisolated point use a positive-dimensional irreducible component of the horizontal critical locus through it. The regular function $P_1$ is constant along that component by vanishing of its differential in characteristic zero. The component cannot be compact in the affine torus, so take a sequence on it escaping every compact subset. The proof of [the support estimates](tuned.md#1-which-part-of-the-fan-controls-the-collision) applies with $z=1$ and with $t$ the coefficient of $e$ in $\sum n_j u_j$. The horizontal equation suffices. The monomial relation now gives $\log z=0$ identically.

A listed support is impossible, since then (4) and (6) of that proof would give $0=(-2+o(1))s/t$ with $|s|\sim|t|^{2/3}$. For the remaining supports (3) and (6) bound the limiting modulus of $P_1$ by three. In fact it is zero for $k<0$ and at most three for $k=0$, using the mean height across the triangle and $C_0=0$. Thus nonisolated critical points are harmless.

### Escaping coordinates with $k\le0$

The support analysis passes to moving coefficients near one because the constants in the monomial estimates are uniform on compact positive sets. Every even support has $\delta=\log z_F=O(\lambda^3)$. If $k\le0$, the mean height calculation gives $\sum\Delta_i=o(1)$. The logarithmic equation gives
$$
          \epsilon |t|^2=O(|\delta|\,|t|)+o(1).
$$
Absorbing half the left side gives $\epsilon |t|^2=o(1)$ since $\delta^2/\epsilon\to0$. The vertical contribution to the linear displacement vanishes. The horizontal limiting modulus is at most three as before.

### Escaping coordinates with $k=2$

In this case $|s|\sim |t|^{2/3}$ along the sequence, with $s$ any one of the three link monomials. We have $|t|\asymp\lambda^{-3}$. Indeed the logarithmic equation gives
$$
           -\operatorname{arsinh}(\epsilon t/2)
                      =\delta-2s/t+o(|t|^{-1/3}).
$$
For $|t|\lambda^3\to\infty$ the left side would dominate both terms, and for $|t|\lambda^3\to0$ the term $2s/t$ would dominate. Thus the scaled solutions limit to those of [the simplex equations](tuned.md#2-a-simplex-in-any-dimension) at exact tuning. There are exactly four simple branches near these limits.

For each branch $W_{R,\tau}$, the real displacement is
$$
        \Re W_{R,\tau}=2+\lambda^4 \Re(\tau)L_R(v)+O(\lambda^5),
                   \qquad \tau^4=-64 .
$$
This uses $\delta=-\lambda^3 L_R(v)$, [the detuning expansion](tuned.md#how-close-to-tuning-in-the-imaginary-case) and the verified constants. The scaled equations are analytic because $\delta/\lambda=-\lambda^2 L_R(v)$. The two conjugate pairs have real coefficients $\pm 2L_R(v)$, and their leading imaginary displacements are $\pm4\lambda^2$. They are nonreal for small positive $\lambda$. On the other hand the positive value is $T=2+\lambda^4 M+O(\lambda^7)$.

Take $D_{R,\pm}$ to be the differences of $T$ and these real parts divided by $\lambda^4$, labeling the two conjugate pairs by the signs in (2). Analyticity at zero follows from the expansion. All other critical values stay strictly below $T$ in real part by the compactness and separation arguments. These statements are uniform on compact sets by the subsequence criterion. Any winning or tying nonreal value comes with its conjugate, proving the assertions about SR. The Gamma-line statement uses the positive thimble theorem as in [the projection argument](projection.md).

## Replay

Use the [same input folder](collision.md#replay) with the sixfold archive. The following commands check the geometry and recalculate the polynomial tests, with no need for a previous spectral output.

~~~sh
python links.py "$folder" 6 > "$folder/geometry6"
python strips.py "$folder" --geometry "$folder/geometry6" > "$folder/strips"
diff -u strips.log "$folder/strips"
~~~

Omitting **--geometry** runs just the [32 selected rows](strips-links.log). The optional modular implementation can be used by adding **--exe** and the executable path to the second command.
