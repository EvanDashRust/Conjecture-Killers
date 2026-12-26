# Pass 234 addendum — Effective ceiling even with arbitrarily many unicyclic components

**Status: OPEN.** The effective projection bound in [Pass 234](Pass-234.md) can avoid charging the first independent cycle in each component of the exterior. In particular, **deleting any two sites in an actual least two-defect witness leaves at least one component of cycle rank at least two**.

Use the notation of Pass 234 and set

    eta = sum over components K of F of max(r(K)-1,0).

Thus eta is exactly zero for a pseudoforest: every component is a tree or unicyclic (isolates count as trees). No maximum degree restriction is imposed. Write c_tree for the number of nontrivial tree components of F. The last three rank/component terms in (5) are exactly

    8f-8c_T-6c_C = 8eta - 8c_tree + 2c_C.                       (9)

Indeed a non-pure-cycle component with an edge pays eight times (rank minus one), while a pure degree-two cycle pays two. An isolated site contributes neither term. Every pure cycle with no original terminal participates in the triple packing at least once (its order is at least three and all its vertices belong to W). Pure cycle components failing to give a triple must each contain at least one of the b original terminals of exterior degree two. Therefore, with the actual disjoint packing used in Pass 234,

    c_C <= q+b.                                                  (10)

Combining (5), (9), (10), and e+b<=2 gives the new bound

    |J| <= t + 6m+5q +10 +8eta -8c_tree -5I.                     (11)

The two physical projections remain as before, so m,q<=P(t). In particular, for t>=2,

    |J| <= 23t-23 +8eta -8c_tree -5I.                            (12)

This is an explicit ceiling even if the exterior has arbitrarily many independent unicyclic components. It is not necessary to bound their total number separately. It improves the Pass 234 estimate when the first cycles in the components account for a large fraction of f.

For t=2, P(2)=1, so if eta=0, (11) gives |J|<=2+6+5+10=23, contradicting the independent least-two-defect lower bound M>=24. For t=1 or 0 the same estimate is at most 11. Hence a least order or least-rank two-defect witness has **pseudoforest deletion number at least three**, in addition to feedback vertex number at least four. Any two-vertex odd transversal still leaves a component with at least two independent cycles. This does not assert a small pseudoforest deletion set must exist.

We also computed the exact small-hub maxima for the revised score 6m+5q, using the same pair of weighted graph projections and all the literal mixed cycle exclusions. These are necessary-condition bounds, not constructions:

| t | max 6m+5q | pseudoforest order ceiling from (11) |
|---:|---:|---:|
| 2 | 11 | 23 |
| 3 | 22 | 35 |
| 4 | 33 | 47 |
| 5 | 45 | 60 |

The score maxima and the new component identity/inequality are reproduced in the separate JS receipt. The t=2 exclusion is independent of enumeration. No growing hypotheses, unrestricted solution, or Lean certification are asserted.
