# No infinite edge prices on a single limiting rim

This is a relative localization theorem. The root is sampled on a family of long disjoint circuits, possibly of sublinear total order in the ambient graphs. Tightness at a uniform graph vertex would not imply this result.

Use the bounded-degree line limits with all the price and discrepancy marks of [variation on one circuit](line_variation.md). On the invariant event that the limiting component satisfies the following conditions, almost surely **every edge in it has finite lower and upper prices**.

1. The component is 2-connected, contains just one decorated line P, and every nonempty finite set has at least three outside neighbors.
2. There is a fixed T such that every simple ear with ends \(P_i,P_j\) and open interior off P has at most \(T|i-j|\) logical edges.

This second property follows when using [maximum packings](logical_fans.md) with scores between one and T and just one visible line. Indeed a fixed longer replacement would improve a single rim in score while avoiding every other rim by finite transfer. The neighbor property follows under sparse damage relative to the number of rim sites and the corresponding unmarked-neighbor hypothesis. The claim below is conditional on the stated line properties. In particular we do not assume that a unique visible line has been proved for arbitrary scores.

## Infinite prices separate the feet into levels

Condition on the invariant event above if it has positive probability. Almost surely, fix a converging finite realization with every fixed discrepancy finite. Call the edges of infinite limiting lower price red. Every other edge has finite limiting upper price as well. Indeed each edge lies on a finite cycle by 2-connectivity. The sum of all nonbare excesses on that cycle is bounded by its number of bare edges, by the independent interval test in the approximating graphs. From now on an uncolored edge means an edge which is not red.

Suppose there is a red line edge. On this invariant event the red line edges have strictly positive asymptotic frequency along both tails almost surely, by stationarity and the ergodic theorem. On the invariant event of zero conditional frequency, the expected indicator at every fixed position is zero, which excludes any occurrence. The consecutive stretches of P between red edges are therefore finite. We call the vertex sets of the components of P after removing red edges its levels. An uncolored path connecting two sites of P can meet just one level. Split the path at successive line visits and apply the finite discrepancy property to every off-line segment. A segment crossing a red line edge in its corresponding line interval would have diverging lower price.

Consider a component Y off P, and let its feet be its neighbors on P. They meet at most three different levels. Indeed take two distinct feet i,j in different levels and a simple ear through Y. Let \(s_{ij}\) be the sum of lower prices on the line segment between the feet, measured along the approximating graphs. The ear has lower price \(s_{ij}+O(1)\). The simple cycle formed with that segment therefore has lower price \(2s_{ij}+O(1)\), tending to infinity. Its signed cost is at most its fixed logical length. By the two-sided power test its lower price is within a bounded additive error of a dyadic. Thus
\[
                              2s_{ij}=D_{ij}+O(1) .             \tag{1}
\]
The error may depend on the chosen finite pair and ear.

Four feet in increasing level order would yield (1) for all six pairs. Two diverging powers whose sum differs from a third power by only a bounded amount must eventually be equal, with the third exactly their double. For distinct summands the distance from their sum to any power is at least the smaller summand. Hence all three consecutive pairs have equal powers eventually. Their sum, three times that power, is not within bounded distance of a power. This contradicts the outer pair. Thus the feet are finite in number.

Every vertex outside P lies on some finite simple ear to P by two-connectivity. To justify the finite use of two disjoint paths, take one path from that vertex to P. For every other site of this path including the final site, add a finite path to P avoiding that site. In the finite union no one such site separates the vertex from P. Use the two-fan theorem and trim at first arrivals. Equivalently add a new common sink at the terminal sites and apply vertex Menger. Thus each Y is finite by the ear length bound, its finite foot span and local finiteness. Include chords as additional single-edge ears in the following construction.

## Retain whole components in a line interval

For an integer n take the line segment from \(-n\) to n, with all components off P whose feet are entirely there, all their incidences to P, and all chords with both ends there. This gives a finite connected graph H. Mark the two end sites and every site on the segment with a missing incidence. Also mark all articulation sites of H. These are on the segment. Indeed every off-line vertex lies on an ear to the segment within its retained component. For an articulation separating two sites of the line the articulation itself must lie on the line, while a component separated off the line at just one site would contradict the full-star condition there. Call the number of marks z. All other sites have full stars, so every nonempty set missing the marks has at least three different outside neighbors in H.

Almost surely the number of line sites of H whose levels meet even **one** mark is \(o(n)\). To see this, from a position i consider its whole level, all components and chords with a foot on that level, and all their feet. For each site of the level also consider a finite path in the full component between its two line neighbors avoiding that site. Such a path exists by 2-connectivity. Include all line visits and all feet of any component or chord it uses in the radius test. Use the least index radius admitting all these tests, so the resulting finite variable is stationary. If the entire tested interval is kept, the bypasses lie in H and none of the tested sites is an articulation, since a detached component missing the line cannot occur. Apart from a strip of fixed width r at the two ends, a position on a level with a mark needs this variable to be at least r. The ergodic theorem and then conditional monotone convergence as r increases prove the assertion. In particular \(z=o(n)\). No mean bound on level sizes, component sizes or indexing radii was used.

## Apply the finite two-cost proof with a different charge

Fix this finite H before taking a realizing graph. Designate all its red edges as the link set F. Along the realization their interval widths tend to infinity, since each upper endpoint exceeds twice the lower. All other edge prices are eventually their finite values. Thus the [price assignment for two costs](weighted_turn_charge.md#how-to-obtain-the-prices) applies to H. In fact all simple path orders in the quotient and all lower-priced light turns are bounded by constants depending only on this fixed H. The three-neighbor test here is on H itself, as just proved. There is no order license on H needed in the two-cost proof.

Use the calculation **before** (5) is substituted in [that argument](weighted_turn_charge.md#finish-the-count). It gives
\[
                         |F|\le311z+63\sum_K t_K ,              \tag{2}
\]
where the sum runs over all nonbridge blocks U of H containing links and their two-exit nonbridge light blocks K, and \(t_K\) counts the fewest bare edges between its exits within K. We need to charge these counts to line sites rather than the order of physical pieces outside the line.

Each such K has a marked site off its exits, and all projected marks in U are actual marked line sites since every articulation of H was marked. Every block of H lies on the block chain between the two ends of the segment. Indeed a block off that chain would give a nonempty region off the segment attached at a single site, which is impossible by the neighbor test. Consequently the segment passes through each U. At a marked nonexit in K at least one of the segment edges is in U. This edge belongs to K because a nonexit cannot have another incidence within U outside K. Thus K meets the line at least twice.

All line sites of K occur in a single level by the uncolored path test. Within that level the line interval between its first and last K sites lies entirely in K. It is a simple path between sites of U so it lies in U, and it uses no red edge, so it lies in the same light block. Write h for the span of this interval. From each exit one can reach the interval within K in at most \(Th\) steps. For an exit off the line take a simple path within K between the extreme sites visiting the exit by 2-connectivity. The section at that exit between consecutive hits of P is an ear, so the bound follows from the span. Therefore
\[
                               t_K\le(2T+1)h .
\]
These line intervals are pairwise edge-disjoint by the two block decompositions. Each meets a mark, and each is within a level meeting that mark, so their total span is \(o(n)\). This and (2) give \(|F|=o(n)\), contradicting the strictly positive frequency of red line edges.

Thus almost surely there are no red edges on P. A red edge off P would belong to an ear between distinct line sites, impossible by the finite discrepancy statement. To see the ear property, subdivide that edge once and use the same two-fan argument as for a vertex off P. Subdivision preserves 2-connectivity here as the edge is not a bridge. This proves the result.

## Scope

The proof controls fixed neighborhoods in the single-line limiting event. It does not bound first moments of the resulting finite prices. It also does not exclude further visible lines, prove the required ambient speed inequality, or remove the one-defect comparison assumptions in steps used to produce a line law.
