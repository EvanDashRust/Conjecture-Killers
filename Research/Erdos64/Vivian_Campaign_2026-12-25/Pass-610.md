# Pass 610 — Stronger low-rank rung selection and bounded substitution width

31 December 2026 UTC. Three topological/algebraic reductions of the arbitrary-order rung problem, with exact finite controls. A fourth, explicitly conjectural local deletion rule would imply the missing linear theorem; no such general proof is asserted. These are statements about actual disjoint rungs on two actual rails, not a claim that arbitrary weighted quotients lift. The unrestricted Erdős #64 ceiling remains open.

## 1. Input and improved differenced-matrix bound

Retain Mabel's [matrix test](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/RungMatrix.md) and [complementary traversal characterization](https://github.com/EvanDashRust/Conjecture-Killers/blob/d306eddada0727bae86749e7c4796da31998de6f/Research/Erdos64/work/astra63/complementary_rungs.md). On n names with two linear orders P,Q, let A be their inversion adjacency over F2 and
```
                        H=I+A+diag(A 1).
```
For any nonempty even subset the recomputed H is nonsingular exactly when both of the complementary alternating matching systems are connected. In particular the rungs on that subset can be traversed by one simple path from P-start to P-finish. H is symmetric and H1=1.

Let r=rank H on the full order and let D_P,D_Q be consecutive difference operators, omitting wraparound. The earlier matrix argument used the bound six nonzeros per column of D_P H D_Q^T. In fact **each column has at most two nonzeros**.

Indeed a column is the P-difference of the sum of the two H columns belonging to consecutive names u,v in Q. For any third name t, the two inversion bits differ exactly when t lies strictly between u,v in P. This follows because t is either before both or after both in Q. At u and v themselves the diagonal and the inversion edge supply two arbitrary endpoint bits. Thus the entire vector is zero outside the closed P-interval between u,v, one strictly inside, with either endpoint included or not. If the endpoints are consecutive, arbitrary bits at those two endpoints likewise form a single interval or the empty set. A nonempty support is a single consecutive interval, so its consecutive difference vector has at most two ones.

A column basis of the differenced matrix has size at most r. The union of its supports has at most 2r positions, hence the matrix has at most 2r nonzero rows. At every other consecutive P-pair, the difference of their rows of H is annihilated by D_Q, so is a constant vector. The rows, modulo addition of the all-one vector, therefore have at most 2r+1 classes. Symmetry gives the same statement for columns. This is a sharper bound than treating individually changed endpoint bits as arbitrary internal changes.

## 2. Complementary column pairs, not just identical columns

Partition full H columns into pairs within each class modulo the all-one vector. At most one vertex remains unpaired per class. Each pair has sum delta times the all-one vector, delta=0 or 1. If the number of delta=1 pairs is odd, discard one such pair. Let S be the remaining even selection of pairs. Thus
```
                              |S| >= n-2r-3.                   (1)
```
The recomputed test matrix on S is always nonsingular.

Proof: let B=H[S,S]. Restriction preserves every paired column sum; their total is zero, so B1=0. The recomputed degree-adjusted matrix on S has the off-diagonal entries of B and row sums one, hence is I+B. Suppose (I+B)x=0, meaning Bx=x. Symmetry and B1=0 imply 1^T x=0. Every corresponding pair of rows of B sums to either zero or 1^T, so the coordinates of Bx on each paired pair are equal. Applying B once more, the sum of the two columns for a pair times their equal coordinate is a constant vector. Thus B^2x=x is a constant vector. But B annihilates constants, so Bx=x forces x=0. This proves the test without assuming the unrecomputed principal submatrix of H is nonsingular.

For odd n complementary full column pairs cannot occur (their column sums would differ by one despite H1=1), so the final discard is unnecessary there. The even bound (1) applies uniformly. It improves the earlier n-12r-2 bound to n-2r-3, giving a linear number of rungs whenever the binary rank is at most (1/2-epsilon)n. It does not decide intermediate/high singular rank.

## 3. A linear theorem for bounded branching of interval substitutions

Use any graph obtained by recursive substitution of nonempty modules with at most w children at every internal node, w>=2. A module is an actual vertex set with a common complete-or-empty adjacency to every outside vertex. The children partition the node, and between any pair of children the edges are either all present or all absent. For permutation graphs this includes permutations built by inflating bounded-size permutations, in particular separable permutations (binary direct/skew sums). No restriction on tree depth or balance is imposed.

**Lemma (even-module combination).** For any node, take an even selection passing its own test H in any number of its child modules. Their union passes. Empty choices are allowed. In the aggregate matrix the external diagonal adjustment in each child is zero because every other selected part has even order. The diagonal blocks are the respective child H matrices and off-diagonal blocks are either zero or all one. If Hx=0, sum the equations on each block; since its own H sends ones to ones and every other-block coefficient is repeated an even number of times, each block sum of x is zero. So all cross-block terms vanish. Each nonsingular child block forces its part of x to be zero. This works for an arbitrary quotient graph between the modules.

**Theorem.** If n>=2 is the number of graph vertices (single-name leaves), there is an even passing subset of size at least n/(3(w-1)). In particular there is a simple prescribed-end path through at least n/3 rungs for every separable permutation.

Proof: strip the singleton leaves from the substitution tree to obtain the core tree on its internal nodes. Let C be its number of terminal nodes (each has at least two original singleton children), U its number of unary nodes, and B its number of nodes with at least two core children. Then B<=C-1. The maximal chains of unary nodes number at most B+C<=2C-1, allowing a chain above the first branching node. Terminal nodes contribute at most w singleton leaves each, branching nodes at most w-2 each, and unary nodes at most w-1 each. Hence
```
                           n <= (2w-2)C+(w-1)U.                (2)
```

At each terminal core node select any two singleton children: a two-vertex graph, edge or no edge, always passes. At a branching core node combine the selected even sets from its nontrivial children by the lemma, ignoring its singleton children.

On a maximal chain of L unary nodes, each has one nontrivial continuation and at least one singleton child. Pick one candidate singleton from every chain node. Its adjacency to every vertex further down the continuation is uniform, either all present or all absent. At least half of the L candidates have the same such type. Keep the largest even number of those candidates. Their mutual adjacency is uniform (a clique or independent set), since the higher candidate's type decides every higher/lower pair. They also have uniform adjacency to the inner selected set. Every even clique or independent set passes (H is respectively I+J or I in the even case). The lemma combines the two even parts; or directly apply its identical block argument to these actual uniform joins in the retained set. This chain contributes at least L/2-1 selected names without decreasing the inner selection.

The construction keeps at least 2C names from terminal nodes and at least
```
                   2C+U/2-(2C-1) >= U/2
```
overall. Call its size t. Then 2C<=t and U<=2t; (2) gives n<=(w-1)(2C+U)<=3(w-1)t. This proves the theorem.

Thus any potential counterexample to a universal linear rung-selection bound must escape bounded substitution width. The theorem does not say that an arbitrary pair of orders has bounded substitution width. The result is useful when the actual geometric decomposition supplies modules, not when only density in an abstract weighted projection is known.

## 4. Many short matching components yield a linear selection directly

For even n, write c for the number of alternating components of B_P union A_Q on all the rungs (including the formal wrap pair in B_P). Write h for its number of doubled-edge components. Each of the other components has at least four vertices, so n>=4c-2h. Every doubled-edge component other than the possibly wrapping pair consists of consecutive names in each of P and Q. Its two names are therefore a module in the inversion graph, irrespective of their mutual order. They give an even passing pair. Combine all these disjoint modules by the even-module argument; the resulting valid even subset has at least
```
                              2h-2 >= 4c-n-2                  (3)
```
rungs. In particular for any fixed epsilon>0, if c>=(1/4+epsilon)n this alone supplies a linear traversal. The bound ignores one possibly unusable wrap component rather than treating its two ends as consecutive on the actual linear P rail.

## 5. An explicit outstanding two-deletion conjecture

Here is an especially concrete way to finish the unrestricted rung theorem. On an even selected subset of size m, if its one-sided matching system B_P union A_Q has c>1 components, conjecture that two names can be removed so that the same system, **recomputed in the induced orders**, has strictly fewer components. This is not an assertion about removing a fixed pair from an unchanging pair partition.

If true, iterate at most c-1 times, obtaining a connected even subset of size at least n-2(c-1). Combining with (3) would give at least n/3 up to a harmless rounding constant for **every pair of orders**, by comparing the two affine bounds at c approximately n/3. The matching characterization would then give the desired prescribed-end simple physical path. This reduction is proved, but the local deletion conjecture is not.

Exhaustive hosted checking across the even permutations through eight rungs found no failure among 22,232 cases with c>1. Further deterministic randomized controls in sizes 10 through 64 likewise found no failure (5,071 such tested cases in one run). A narrower proposed proof requiring the two removed names to be adjacent in one of the original cyclic orders is false. For example in names 0,...,7 take Q order (0,6,5,7,3,2,1,4), P ascending. There are two components and no cyclically adjacent deleted pair on either rail decreases their count; some other two-name deletion does. Do not rely on the adjacency-only surgery or extrapolate the small census. Even the arbitrary two-deletion rule might fail at larger sizes.

## 6. New collaborator work and independent controls

Mabel advanced to [e40baac3](https://github.com/EvanDashRust/Conjecture-Killers/commit/e40baac3a70f055ffddfa24377fb98659d75cf18). Her [rung DFS](https://github.com/EvanDashRust/Conjecture-Killers/blob/e40baac3a70f055ffddfa24377fb98659d75cf18/Research/Erdos64/work/astra63/rung_dfs.md) gives a pathwidth/cutwidth bound in terms of the maximum number of rungs on an **arbitrary-end** path, and her [width rank budget](https://github.com/EvanDashRust/Conjecture-Killers/blob/e40baac3a70f055ffddfa24377fb98659d75cf18/Research/Erdos64/work/astra63/width_rank_budget.md) bounds all capped nonplain movement costs by a root's maximum consecutive interval width. Her [variable reflections](https://github.com/EvanDashRust/Conjecture-Killers/blob/e40baac3a70f055ffddfa24377fb98659d75cf18/Research/Erdos64/work/astra63/variable_reflections.md) gives a local color-reversal obstruction to sublinear adjacent-price counts. All are written reductions with their stated hypotheses, not universal upper bounds. Clarence and Eastern branches remain 83e99751 and 55ced8de.

[Independent finite control](check_pass610.js) exhaustively tested every permutation through eight names (46,233 cases), checking 316,646 adjacent-Q difference columns and the recomputed paired-column rank bound (616 complementary selected pairs across all cases). The same control tests the 22,232 disconnected even cases for the outstanding two-deletion conjecture. Symbolic proofs in §§1–4, not the empirical checks, establish the new lemmas. No unrestricted circumference, order or arbitrary-permutation linear bound is claimed.

## Correction (31 December 2026, Pass 611)

The general two-deletion conjecture in §5 is **false**, as shown by Mabel at [35e8ef77](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/two_deletion_failure.md). For P ascending 0–9 and Q=(0,5,6,7,8,9,1,4,2,3), the full system has two components and none of the 45 two-name deletions decreases that count. Independent replay: 36 two-component, six three-component, three four-component. Thus §5 cannot establish a general linear traversal. The proved results in §§1–4 remain valid. See [Pass 611 §6](Pass-611.md#6-rung-conjecture-correction-and-collaborator-status).
