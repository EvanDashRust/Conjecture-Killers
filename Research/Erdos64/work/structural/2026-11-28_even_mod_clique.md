# Even cycle lengths modulo three in subdivisions of a clique

Let K_t, t≥6, have a positive integer length l_e on each edge, realized by replacing that edge with a path having disjoint internal vertices. Suppose **each even simple cycle** of the resulting ordinary graph has length divisible by three. Then at most two of the original edges have length not divisible by three. In particular the physical graph has at least 2·(t(t−1)/2−2) vertices of degree two. The two exceptions are possible: give two distinct edges lengths 1 and 5, and every other edge length 6. Any even cycle contains both exceptions or neither. The bound on the number of exceptions is sharp; the vertex count lower bound is not asserted sharp.

For a six-vertex clique let p_e=l_e mod 2, w_e=l_e mod 3. A simple circuit with even p-sum gives an actual even simple cycle after subdivision, so its unsigned edge indicator has zero dot product with w over F3. Changing p on a cut preserves every circuit parity. In particular, an appropriate vertex cut switch makes all five star edges at vertex zero have parity zero. This leaves 1,024 normalized signatures.

In each signature all but at most two of the fifteen standard unit vectors lie in the F3-span of indicators of even simple circuits. Consequently at most two entries of w are nonzero. For t>6, any three candidate exceptional edges have at most six distinct endpoints and occur together in a K6, which precludes all three.

The Lean file `2026-11-28_EvenCliqueSix.lean` checks the finite span statement constructively. The first theorem checks explicit linear combinations for at least thirteen distinct standard basis vectors in each of sixteen switching/permutation representatives. It checks distinctness of the listed circuit vertices, length at least three, the K6 vertex bounds, circuit parity, and all fifteen coordinates of each F3 relation. The second theorem checks that the representatives cover all 1,024 normalized signatures by a vertex permutation followed by a cut switch. The Python generator emits witnesses; the Lean predicates verify the actual data. Replay command:

```
lean +leanprover/lean4:v4.33.1 work/structural/2026-11-28_EvenCliqueSix.lean
```

Both theorems report `propext` as their sole dependency. Direct finite-field analysis in `2026-11-28_even_mod_skeleton.py` independently classifies the 1,024 cases by the pair (nullity, number of potentially nonzero coordinates): 904 of (0,0), 15 of (1,1), 105 of (1,2).

In a subdivision of a simple 3-connected clique every path of length r≥2 replacing an edge is a series class with b=1. Thus each of its r−1 actual degree-two vertices remains compulsory under arbitrary Whitney rearrangements. This rules out a broad way to seek a sparse deficiency set on a core of high treewidth while shielding even cycles by divisibility alone.
