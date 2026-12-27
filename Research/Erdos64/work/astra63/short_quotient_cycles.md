# Vertex-disjoint bounded cycles in the second quotient

Take a true rigid node at the actual one-defect minimum with the marker, notation and assumptions of [the weighted second quotient](weighted_second_quotient.md). Write J for the nontrivial second quotient, s,t for its two terminal groups, n for its order and X for the whole opened physical node. Suppose the total slot mean is bounded as in [the feedback theorem](low_forest_cost.md) by A. Assume also a physical order bound
\[
                              |X|\le H n .                         \tag{1}
\]
These conditions hold for a fixed child order bound h: the signed argument gives the slot mean, the two star contractions cost at most a factor twelve in logical order and each real slot uses at most h times the number of ordinary pieces plus its outer contacts. More precisely the number of children is at most the slot's maximum. This is also the fixed-h context of [Vivian 295](https://github.com/EvanDashRust/Conjecture-Killers/blob/38af22aa1c31b907f0b29ba4a95745062ee6fc0d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-295.md), whose independent contraction estimate uses a genuine return. A total maximum-price bound by itself does **not** justify (1).

**Consequence.** Under (1), for sufficiently large n there are linearly many vertex-disjoint simple cycles in J of uniformly bounded order. They lie in distinct bounded components behind a single small deletion in J. One can retain the entire physical contents of those components and their incident single slots in a uniform order bound. Only the exterior contact sites and clipped hub parts may overlap. Constants here depend on A and H and on the [physical fragmentation theorem](hyperfinite.md), including its written dependencies.

## Proof and exterior order

Write C for the coefficient in \(n\le C(f+2)\) with f the least feedback vertex number of J. Increase C and H to at least one. Apply physical fragmentation with \(\eta=1/(8CH)\) to X. It has only two possible bivalents and is below N. For large n this satisfies the low-site tolerance. The bounded comparison alternative is impossible once the fixed order cutoff plus one is strictly below N, automatic for sufficiently large n since \(|X|\ge n\). Thus deleting at most \(n/(8C)\) physical sites leaves components of order at most a fixed b.

Mark in J the group owning each deleted site, or either end of its slot if it belongs to the open interior of a single slot between groups. Include s,t. This gives a set Y of at most \(2+n/(8C)\) sites. Every component of \(J-Y\) still lifts to a connected intact subgraph of the physical graph after its deletions. Indeed each retained group's entire inner expansion survives, as does every slot whose two groups survived. Thus each component has at most b sites.

If q of those components are cyclic, deleting them entirely together with Y leaves a forest. Hence
\[
                         n/C-2\le |Y|+b q .
\]
For large n at least \(n/(2Cb)\) components are cyclic. Choosing one cycle each gives vertex disjointness without postulating that disjoint physical cycles stay vertex-disjoint after contraction. This strengthens the [edge-disjoint projection](inside_hubs.md) in the physical-volume regime.

The interiors of those components are disjoint, including all their incident single-slot interiors. Their exterior labels in other groups count at most once per external single, so their total counted physical order is at most \(|X|+2|E(J)|\le(H+4)n\). Keeping the clipped exterior hub parts as in [the opening argument](low_forest_cost.md#clipping-a-hub-without-losing-its-real-root) also costs only a linear amount: a selected low doubled leaf receives its one external single, and an F leaf can be used in at most two clips. A hub root counts once per incident component, paid by the same external singles. Discarding an upper tail of this total bill retains linearly many bounded-order components and clips. These order counts refer to the original slots before moving any joins for particular comparisons.

## Two simultaneous restrictions at those components

Each such component U has at least three single edges to Y since the capped J is 3-edge-connected. This last fact uses only contraction of connected subsets in the original 3-connected cap and the inclusion of both marker groups outside U. Keep the whole interior and the clipped arrivals in Y. Folding just the hub roots is simple or gives a price-two opening, and otherwise gives an actual power opening between two different roots. The center receives at least three incidences and all other sites are full. If at least four singles leave U, one may omit **any one** of them before the test. Its interior endpoint loses just one physical incidence, and the center still has at least three. All these comparisons have order below N. Thus the openings are available in the same bounded support, separately for every omission. This does not prescribe two simultaneous paths.

Second, some neighbor y in Y must be deficient upon deleting U with all the other sites kept. Use the [weighted deletion requirement](weighted_second_quotient.md#a-weighted-test-on-all-of-j) at both terminals and all ordinary sites. In particular y has at most two remaining neighbors and at most \(|U|+2\) neighbors originally by simplicity. Each possible y is such a witness for at most three different components. For an ordinary y of degree d at least three, each witnessed component contains at least \(d-2\) neighbors, and the components are disjoint. At either terminal there are only two incidences total. A subfamily of size at least one third can therefore have different bounded-degree witnesses in Y.

This is a coverage result. The ratio of the number of bounded components to the size of Y can depend on the fragmentation bound b. The equal-price opening projection by itself supplies no contradiction at that ratio. The argument does not require saturation of J or a bound on the number of contracted components of any one type.
