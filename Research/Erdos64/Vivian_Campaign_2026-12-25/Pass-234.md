# Pass 234 — An effective finite ceiling from a low-rank exterior

**Status: OPEN.** We give an explicit upper-order bound at the actual least two-defect witness when deleting a specified set leaves a small-cycle-rank graph, with no restriction on the deleted vertices' degrees or on the exterior maximum degree. In particular, **no set of at most three vertices can leave a forest**. The latter conclusion uses the independent lower bound of 24 for a two-defect witness. This is a finite comparison, not the growing embedded statement, and does not assume a low-rank exterior exists.

## 1. Extremal comparison and two simultaneous power projections

Use J for the least order M two-defect witness (with fewest edges), or the least cycle-rank R_2 two-defect witness (with least order tie-break). Both are simple, 2-connected, with precisely two nonadjacent bivalent terminals; all other degrees are at least three. The rank comparisons and transfer of physical projections are in [Pass 226](Pass-226.md). The independent lower bound |J|>=M>=24 is in the principal's [finite handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/FiniteHandoff.md) and its ordinary-link calculation. We do not assume M equals the one-defect minimum.

Let Y be ANY set of t sites and F=J-Y. Denote by f=e(F)-|F|+c(F) its **total cycle rank**, including isolates as components. Denote by I,L,B its numbers of sites of degree zero, one and at least three respectively, and by D its number of degree-two sites. Let c_C count connected components of F that are pure degree-two cycles; let c_T count all other components with an edge (whether trees or not). Thus c(F)=I+c_C+c_T.

A terminal of F-degree one has exactly one actual Y neighbor; let e count those terminals. A terminal of F-degree two has no Y neighbor; let b count those terminals. Hence e+b<=2. Every isolate, and every leaf except those e special terminal leaves, has at least two distinct actual Y neighbors. Choose two for each of these sites. The resulting

    m = I+L-e                                                     (1)

physical length-two paths have disjoint interiors in F. They project to a simple graph G_2 on Y, since two paths on the same pair would form a physical 4-cycle. A logical dyadic cycle lifts at scale two to a physical dyadic.

Now let W be the set of nonterminal F-degree-two sites together with the e terminal leaves. Every W vertex has an actual Y neighbor; W is disjoint from the preceding interiors. The induced F[W] has maximum degree two. Partition each of its path or cycle components in order into disjoint triples of consecutive sites, leaving at most two unused per component. Let q be the resulting number of triples. Each triple has a length-two physical path inside F; choose any actual Y neighbor at each end. They must be distinct (otherwise the triple and the common hub form a 4-cycle). We obtain q physical length-four paths with mutually disjoint interiors and disjoint from all the selected length-two paths. They project to a simple graph G_4 on Y: two paths on the same pair would form an 8-cycle, and any logical dyadic lifts at scale four.

Both G_2 and G_4 are 2-degenerate. For M, a nonempty minimum-degree-three subgraph on at most t<M vertices would be a strictly smaller witness; if F is empty the claimed size estimate is immediate. For R, lift such a logical subgraph through its private paths. Subdivision preserves cycle rank. The lifted subgraph is proper in J: a minimum-degree-three simple logical graph has at least six edges, each with a private interior vertex bivalent in the lifted graph, whereas J has only two bivalents. Since J is 2-connected, any proper edge subgraph has strictly smaller total cycle rank (a missing edge imposes a nontrivial zero-coordinate condition on the cycle space). The logical graph would therefore supply a witness of rank below R. In particular

    m,q <= P(t),    P(t)=0 for t<=1,  P(t)=2t-3 for t>=2.         (2)

More is true jointly: every simple cycle on distinct sites of Y choosing an available weight 2 or 4 at each edge must have nondyadic total weight. Its literal physical lift is simple by the globally disjoint interiors. Edges of both weights on a pair are allowed (their 2-cycle has price six). For example a triangle with two weight-two edges and one weight-four edge is forbidden by its physical price eight. This constraint is not obtained by considering the two monochromatic projections separately.

## 2. A count of degree-two chains, including terminal leaves

Suppress the degree-two chains in all non-isolated, non-pure-cycle components of F; retain the original leaves and branch vertices as the skeleton. This merely counts a multigraph, allowing parallel skeleton edges and loops. Write X=sum_{deg_F(v)>=3}(deg_F(v)-2). By the degree sum identity,

    X = L+2f-2(c_T+c_C),  B<=X.                                   (3)

The skeleton has exactly (L+2B+X)/2=L+B+f-c_T-c_C edges. Count the potential W runs on each such edge (internal degree-two sites, plus an endpoint if it is a terminal leaf) and one additional cyclic run per pure cycle component. Distinct skeleton edges cannot join through W: branch sites are omitted and a terminal leaf has only its own incident edge. Empty runs may be counted. Removing the b unmarked degree-two terminals can increase the number of nonempty W components by at most b. Thus their number is at most

    L+B+f-c_T+b.                                                 (4)

This handles skeleton loops, disconnected F, isolated sites and a path with two terminal leaves. In particular |W|=D-b+e and the triple packing above give

    D-b+e <= 3q+2(L+B+f-c_T+b).

Insert this and (3) in |J|=t+I+L+B+D, substituting L=m+e-I from (1):

    |J| <= t + 6m+3q + 5e+3b -5I +8f -8c_T -6c_C.               (5)

This is a finite bound using actual simple paths; no asymptotic, bounded maximum degree, or fixed-hub theorem is needed. In particular using e+b<=2 and (2), for t>=2 we have

    |J| <= 19t-17+8f -5I -8c_T -6c_C.                             (6)

If F is a forest and has an edge, c_T>=1, so

    |J| <= 19t-25  (t>=2).                                        (7)

If F consists only of isolates, |J|=t+I<=t+P(t), since each isolate supplied a length-two opening. If F is empty, |J|=t. These cases also satisfy (7) when t>=2. For t<=1 the forest bound from (5) is at most t+2 when an edge is present, otherwise at most t. Thus any feedback vertex set in a least witness has size at least (|J|+25)/19 once t>=2, and the bound is completely effective.

The comparison also implies a necessary residual-cycle-rank bound f>=(|J|-19t+17)/8 for t>=2. Negative right sides are vacuous. It charges the rank that has to remain after removing any small set, not only a monochromatic hub set.

## 3. Three forest-deleting vertices are impossible

For t=3, G_2 and G_4 each have at most three edges. If m=0 or 1, then 6m+3q<=15. If m=2, its two edges are incident and G_4 cannot use the missing third pair: that would lift a weight 2+2+4 triangle. Hence q<=2 and the score is at most 18. If m=3, every pair completes such a triangle with the other two weight-two edges; q=0, so the score is again at most 18.

If F is a forest with an edge, (5), e+b<=2 and c_T>=1 therefore give

    |J| <= 3+18+10-8 = 23.

The empty or isolated-only case is smaller. This contradicts the independent M>=24. For t=2 the monochromatic bounds already give at most 2+9+10-8=13, and t<=1 was handled above. **Every actual least-order or least-rank two-defect witness has feedback vertex number at least four.** The statement is conditional only on a least witness existing; it holds even with triangles and unbounded degrees. In particular a two-site odd transversal from [Pass 233](Pass-233.md) is not allowed to delete every cycle.

For reference the exact finite weighted-graph score maxima from the accompanying enumeration (each monochromatic graph must be simple, dyadic-free and 2-degenerate; every mixed physical price test is enforced) are:

| t | max 6m+3q | forest order ceiling from (5), if it has an edge |
|---:|---:|---:|
| 2 | 9 | 13 |
| 3 | 18 | 23 |
| 4 | 27 | 33 |
| 5 | 39 | 46 |

All of these are necessary-condition maxima, not examples of least witnesses. The hand proof at t=3 does not depend on the enumeration.

A separate degree-sum check is useful if the removed sites are known to have bounded degree. Write b_Y for the original bivalents in Y, E_Y and E_F for the sums of original positive degree excess deg_J(v)-3 on Y and F, and e_Y for the number of J edges inside Y. Because the two original defects give |J|+E_Y+E_F=2r(J), and e(J)-e(F)=3t-b_Y+E_Y-e_Y,

    |J| = 2f+4t+E_Y-E_F-2b_Y-2e_Y-2c(F)+2.                       (8)

Thus for a feedback vertex set with nonempty F, |J|<=4t+E_Y. In the subcubic subcase this reduces to |J|<=4t; with the separately established subcubic lower bound 36 from the same finite handoff, t>=9. This is only an arithmetic corollary for the subcubic subcase, not a claim that a general minimum is subcubic.

## 4. Local word control and reproducibility

As an auxiliary exact control, take a simple path of sites with one actual Y contact at each site (choose one if several). Retain just these path and contact edges. A word of hub labels specifies this subgraph; no assumptions about its other ambient incidences are needed. Up to relabeling and before adding anything else, exhaustive prefix extension gives maximal dyadic-free word lengths 2,5,8,11,13,16,20 for t=1,...,7. Every new simple cycle after extending a prefix uses its last path vertex, which has degree two in the retained subgraph. The replay enumerates simple paths between its two neighbors, avoiding that vertex, and rejects exactly when that path plus two has dyadic length. Canonical first-appearance labeling is exhaustive under relabeling. Every branch terminates before the explicit length cap. The word maxima are additional local constraints, not used in (5)-(8).

The other replay checks (4) and (5) as literal graph-count identities on all 33,868 labeled simple graphs with at most six sites and 738,051 choices of zero, one or two designated terminals. It includes disconnected graphs, pure cycles and isolates. The weighted projection replay generates all simple cycles of the complete hub graph (up to cyclic orientation), all their 2/4 price assignments, and the two separate 2-degeneracy tests. The finite receipts and runnable native JavaScript are included. They do not certify the unrestricted graph deduction or a Lean formalization.

## 5. Remaining gap

The result supplies a **numerical ceiling** for a specific structural parameter of a genuine finite minimum, not a ceiling independent of that parameter. To close the conjecture one must force a small such exterior rank, prove a wholly dyadic-free rank-decreasing surgery, or find another finite comparison valid at every actual witness. The principal's [updated handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/e873b4146479981d057c52f273599fd9ea3918dc/Research/Erdos64/work/astra63/ViseHandoff.md) now explicitly records the growing contradiction under E with no finite-to-growing bridge. No use of E was made here. Unrestricted Erdős #64 remains open.
