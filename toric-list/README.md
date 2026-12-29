# The principal Gamma line on smooth toric Fanos through dimension seven

29 December 2026. Proposed computer-assisted results, developed with AI assistance and awaiting independent review. The classification counts are an external input. The universal questions remain open here.

**Real existence.** Every smooth complex toric Fano variety of positive dimension at most seven has a real divisor logarithm at which the small Euler operator has a simple strictly rightmost eigenvalue and the principal line is $[\widehat\Gamma_X]$. In fact one can also arrange that the simple positive mirror value is the spectral radius and that its index rotations are the entire peripheral spectrum. This addresses the existence parts of [GHIKLS, Question 6.12](https://arxiv.org/pdf/2405.16979v4#page=30) in these dimensions. It does not describe all components of the region.

**At the logarithm zero.** We obtain the following table. In the labels, O means Property $\mathcal O$, R means SR without Property $\mathcal O$, and C means no simple strictly rightmost eigenvalue. In each case $+$ means that the largest positive real eigenvalue is the positive mirror minimum $T$, and $-$ means it is larger. Only the first four columns have a principal line.

| Dimension | O+ | O− | R+ | R− | C+ | C− | Total |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2 | 5 | 0 | 0 | 0 | 0 | 0 | 5 |
| 3 | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| 4 | 112 | 4 | 8 | 0 | 0 | 0 | 124 |
| 5 | 721 | 34 | 101 | 1 | 9 | 0 | 866 |
| 6 | 5884 | 338 | 1122 | 41 | 225 | 12 | 7622 |
| 7 | 51726 | 3355 | 12669 | 461 | 3650 | 395 | 72256 |

Under SR the sign $+$ is equivalent to having the principal Gamma line. Thus **four is the smallest toric dimension with a failure of Gamma I under Property $\mathcal O$**. The [fourfold argument](four.md) gives all four exceptional sheaves and an elementary radius-seven example. This gives the exceptional-object assertion of [Question 6.13](https://arxiv.org/pdf/2405.16979v4#page=30) at zero through dimension four. The [orbit closure criterion](boundary.md) adds all 35 cases in dimension five, so every fivefold with SR at zero has a proposed exceptional representative as well. The [sixfold classification](six.md) gives 7,385 more, with the 379 nonstandard classes represented by 263 prime divisors, 114 pairwise intersections and two unions. The [sevenfold classification](seven-sheaves.md) gives all 68,211 in dimension seven. In two cases a prime divisor meets the union of two others. This gives proposed exceptional representatives for every SR point at zero through dimension seven. For comparison [GHIKLS, Theorem 1.1](https://arxiv.org/pdf/2405.16979v4#page=3) gives a family of failures under Property $\mathcal O$ starting in dimension five, and failures of $\mathcal O$ with the Gamma line starting in dimension four. Our table makes no novelty claim about any individual example.

## A dimension-free family

The [opposite-ray theorem](paired.md) handles every dimension when the opposite pairs span a subspace of codimension at most one. The positive mirror minimum is strictly rightmost at all ones. The [large-imbalance bounds](paired-estimates.md) complement a finite [root test](paired.py). A [transition starting in dimension 19](paired-discrete.md) gives the sheaf on the opposite ray and the exact exponential rate and leading constant in a divergent discrete ratio.

For an arbitrary pair the [projection argument](projection.md) gives the full limiting characteristic polynomial at the associated nef boundary. It transfers real SR Gamma parameters whenever the projection is simplicial, including multiple lifts of a ray. A square face can give a strictly larger positive eigenvalue. The [nef value](adjoint.md) determines the order of a faster displacement in arbitrary dimension. The [sharpness argument](sharp.md) treats simultaneous tuning via a [nonzero critical value lemma](nonzero.md) for Laurent polynomials. Even when the weights force [a collision at two](tuned.md), a segment of lattice length one obstructs the Gamma line. The [exact calculation](collision.md) decides all 2,801 tuned projections through dimension six at equal horizontal weights. The five failures at linear order include both a simple real leader different from the positive minimum and a conjugate tie. In dimension seven a [second displacement](triangle7.md) at order $\epsilon^{5/8}$ or $\epsilon^{3/4}$ brings the count with a uniform obstruction to 14,065. In dimension six the [three-quarter scale](strips.md) gives the local boundaries of the Gamma region in 32 projections with imaginary leading displacements.

## Reading the certificates

For dimension seven see the [sevenfold proof and replay](sevenfold.md), including the [20,530 weights](sevenfold.csv), counts by Picard rank and index, and the extra root-squaring test. At zero, Picard rank at least ten suffices for SR with the Gamma line in dimension seven. There are failures at rank nine.

The [witness list](witnesses.csv) contains exactly the 1,895 cases outside O+ in dimensions three through six. Unlisted rows use all ones. The number is the integer in the filename of the [Paffenholz smooth reflexive list](https://polymake.org/polytopes/paffenholz/www/fano.html), starting at zero. Rank means total cohomology dimension. In the last column read each character as a base-36 digit $h_i$ in the order of the **facet rows** in the source file. Preserve leading zeros. With $D_i$ the corresponding invariant divisor take
$$
            \tau=(\log2)\sum_i h_iD_i.
$$
This is the assertion at a specified logarithm. The parameters do not require a choice of basis in the Picard group. The classes so obtained also work on their connected SR components for the Gamma line by [Hu–Ke–Li–Su, Theorem 3.7](https://arxiv.org/pdf/2606.07418v1#page=14). For the four O− cases in dimension four it suffices to double the coefficients on the rays of smallest lattice width, keeping the others one.

### Mathematical reduction

Use the mirror polynomial $W=\sum_i a_i y^{b_i}$ with $a_i=2^{h_i}$, or $a_i=1$ in the classification. The facet convention is $1+\langle b_i,z\rangle\ge0$ after rescaling. Writing $x_i=a_i y^{b_i}$, the Jacobian algebra has relations $\sum b_i x_i=0$ and
$$
   x^u=(a^u/a^v)x^v \quad\text{whenever }\sum_i u_i b_i=\sum_i v_i b_i.
$$
The toric mirror theorem identifies this algebra with small quantum cohomology and $W$ with the Euler class, including multiplicities. See [GHIKLS, §7.3 and Theorem 7.7](https://arxiv.org/pdf/2405.16979v4#page=37) and [Givental](https://arxiv.org/pdf/alg-geom/9701016v2). Multiplying Laurent coefficients by a torus substitution leaves the logarithmic class unchanged. The strictly convex proper function $W(e^y)$ on the real logarithmic space has a unique minimum, giving a simple critical point. The Euler value there can in principle have other preimages.

When the minimum value is simple rightmost the Gamma statement follows directly from the positive thimble in Theorem 7.7. Conversely, the rank of the small $J$ function on the anticanonical ray is the constant term of $\exp(tW)$, by the toric formula. It is bounded by $\exp(tT)$ on the torus of the positive minimum. If the simple rightmost value is larger, [Proposition 6.10](https://arxiv.org/pdf/2405.16979v4#page=30) forces the principal class to have rank zero. This excludes the Gamma line.

### Exact reduction of products

Here are details of the monomial basis in [shelling.py](shelling.py). Write $m_\sigma$ for the functional taking value one on a maximal cone's generators. Order the cones lexicographically by $m_\sigma$, equivalently by a single generic linear functional on the finite vertex set. For each cone take $I_\sigma$ to be the rays whose opposite wall leads to an earlier neighbor. In its dual basis these are precisely the columns whose first nonzero coordinate is positive, since the neighboring vertex differs by a negative multiple of that column.

For any cone-supported monomial, take the first maximal cone containing its support. Its support contains $I_\sigma$, since otherwise an earlier neighbor also contains it. Conversely every subset of that cone containing $I_\sigma$ has this cone first. Indeed the vertices compatible with the subset form a face of the dual polytope. If the current vertex were not first there, one of the edges in that face would decrease the generic linear function. The missing ray for that edge would belong to the subset, impossible.

For a noncone monomial with nonnegative exponent $u$, take a cone containing $b=\sum u_i b_i$, found by maximizing $m_\sigma(b)$. Its coordinates $v$ there are nonnegative integers. The monomial relation above reduces the degree strictly, since $\sum v_i=m_\sigma(b)<\sum u_i$. This also allows one to start with ordinary monomials, as even a negative lattice exponent has such a cone representative. For a cone monomial containing a factor beyond $\prod_{i\in I_\sigma}x_i$, eliminate that occurrence using the linear relation paired with its dual coordinate. Every term retains the prescribed subset and gains a ray outside the cone. It has later first cone or drops degree. The two operations therefore terminate. The spanning list has size the number of maximal cones, the cohomology dimension, so it is a basis.

For multiplication by $W$ the implementation starts with $\sum_j(1-m_\sigma(b_j))x_j$ and chooses the first extra factor. The replay also starts with the unaltered sum and chooses the last extra factor, requiring the full matrices to agree. These calculations use exact integers or rationals. The gcd $r$ of $1-m_\sigma(b_j)$ is the Fano index, since the invariant divisors off a maximal cone give an integral Picard basis. All these computations are checked on the unimodular matrices.

### How the comparisons are certified

The bounds in [spectrum.py](spectrum.py) use a numerical proposal for a logarithmic test point $y$. No convergence assertion for this proposal is required. Evaluate $v_i=a_i e^{b_i\cdot y}$ with real balls. The sum is an upper bound on $T$. Round the entries down to nonnegative dyadic rationals and express the resulting gradient as a nonnegative combination of generators of a cone. Subtract those coefficients to obtain $0\le w_i\le v_i$ with $\sum_i w_i b_i=0$, checking every inequality and equality exactly. For any $z$,
$$
          W(e^{y+z})\ge\sum_i w_i e^{b_i\cdot z}
                        \ge\sum_i w_i .
$$
Thus the last sum is a certified lower bound.

For $d$ clearing the multiplication matrix denominators take the integer characteristic polynomial of $dW$. Its form is $X^{N\bmod r}Q(X^r)$, checked directly, with $N$ the rank. Use FLINT complex ball isolation with multiplicities on $Q$. At a nonzero root $z$ the modulus and maximum real part of the associated eigenvalues are respectively
$$
       |z|^{1/r}/d,\qquad
       (|z|^{1/r}/d)\cos(\arg(z)/r),\qquad |\arg z|\le\pi .
$$
The interval for $T$ contains one positive candidate, simple in the computation. Compare the **largest positive** candidate to all remaining roots by each of these measures. A non-real simple rightmost value is impossible for a real polynomial. For $\mathcal O$ one requires the positive candidate to be simple and strictly greater in modulus after removing its own rotations. Every decision uses a strict ball inequality or exact multiplicity. An unresolved comparison stops the test. The comparisons after full root isolation use 100 bits, with a higher working precision in the optional sevenfold root-squaring test.

### Completeness and reproduction

The counts are those of [Øbro, Theorem 1.1 and the table on page 15](https://arxiv.org/pdf/0704.0049v1#page=15). The small cases in dimensions one and two are constructed directly. For the larger lists, each row gives a primitive generator. For the negative of every supplied vertex the test checks all inequalities, the number of tight inequalities and unimodularity. Every ridge occurs twice. Hence these are all facets of the convex hull of the generators, by connectedness of its facet graph, and zero is interior. No ray is omitted. To test distinctness use the multiset of sorted slack rows as an invariant. A hash is used only to select candidate pairs. On each collision test all matches for a fixed facet against the second fan and all permutations of a lattice basis, comparing the entire ray sets. These checks together with the published counts suffice for exhaustiveness.

Run the standalone checks with Python 3.12, python-flint 0.8.0 and NumPy 2.3.5. The first two commands need only the repository. The pass through dimension six needs the four original archives locally in a scratch directory. The loader checks their SHA-256 values and reads the XML members in memory without extracting paths.

```sh
python four.py
python direct.py
folder="$(mktemp -d)"
for d in 3 4 5 6
do
    name="fano-v${d}d.tgz"
    curl --fail --location "https://polymake.org/polytopes/paffenholz/data/smooth-fano/$name" --output "$folder/$name"
done
python table.py "$folder" > "$folder/replay.log"
diff -u table.log "$folder/replay.log"
```

The [standalone transcript](check.log) includes a separate check at each interpolation point of the fourfold proof. The [list transcript](table.log) includes every selected parameter, also those that change only Property $\mathcal O$. The code in this section checks all the rows in dimensions three through six from the original archives. It does not need stored floating-point estimates. Do not run it with assertions disabled.
