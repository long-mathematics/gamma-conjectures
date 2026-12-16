# Rank-six integer comparisons

This checkpoint records two finite calculations. The [two-plane](ig2.json) and [three-plane](ig3.json) files give the input matrices and signed words. The [replay](replay.py) checks them using the [rank-four and rank-five conventions](../anc/flags45.py). These are candidate asymptotic bases. The calculation alone does not establish Gamma Conjecture II.

| Space | Seed count | Plücker powers | Exterior columns | Central columns | Moves |
| --- | ---: | --- | ---: | ---: | ---: |
| IG(2,12) | 5 | −5 through 5 | 55 | 5 after column 47 | 748 |
| IG(3,12) | 16 | −4 through 5 | 160 | 0 | 5,125 |

Run `python verify.py --only rank-six/` from the repository root in the [pinned environment](../requirements.txt). The output must agree with [check.log](check.log).

## What is checked

Each matrix is an array of sparse columns with one-based row numbers. Take the Euler matrix $G$, Plücker action $L$, seed matrix $D$ and central columns as inputs. The verifier checks that $G$ is upper unitriangular and $L$ is an integral isometry. It concatenates $L^jD$ for the indicated consecutive powers and inserts the central columns at the recorded cut. The result is unimodular and its Euler matrix is upper unitriangular.

Starting from the identity, a positive letter $i$ acts on the adjacent columns $v,w$ at positions $i,i+1$ by
$(v,w)\mapsto(w,v-(v^tGw)w)$. A negative letter acts by the inverse at its absolute position. Exact replay matches every target column up to sign. In the three-plane search, applying $-145,-152$ to the target made triangular elimination possible. The stored word includes the two final moves $152,145$ that undo this change.

## Analytic inputs and outstanding checks

The exploratory calculation used the small point with logarithm zero and the [finite Laplace pairing](../ranks-four-five/main.tex). The sector has width $2\pi/(13-k)$ and is centered at $0.1428$ radians for two-planes and $0$ for three-planes. The outgoing phases were $0.1917$ and $0.2635$ respectively. Seeds are ordered by decreasing height. The replay accepts these inputs without recomputing the reference frame or the intervals.

To identify the result with an asymptotic basis one must audit the calibration, justify the rotation of consecutive sectors to a common phase, and check the mutation ambiguity in the two-plane central lattice. In particular the odd index 11 can split a sector across the final height cut. One proposed approach is to rotate that sector internally, sweep the upper and lower halves separately, then move the central group past the lower half while preserving the exterior columns. The split portions can then be reunited before reversing the internal rotation. This argument needs verification near the multiple zero value.

There is no four- or five-plane certificate in this checkpoint. For the four-plane infinity series a uniform estimate with matrix norms at most 63 and dimension 26 gives a ratio bound
$63(m+63.5)/(255(m-89))$ for $m\ge201$. At 201 this is greater than $1/2$ but less than $3/5$ and it decreases thereafter. Twice the maximum entry norm of term 200 is a safe tail allowance under these bounds. Using a single copy of that norm would require a sharper estimate. The four-plane pairing must be checked with a justified allowance.
