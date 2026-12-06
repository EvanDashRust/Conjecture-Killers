# Simultaneous routing near the two-thirds cubic-density boundary

## Statement and dependencies

Consider finite nonempty simple graphs G of minimum degree three. Write A for the degree-three vertices and H for the others, with sizes a and h. Use the following explicit necessary conditions on a globally least counterexample (order first, then edge count):

1. H is independent and every cubic vertex has a cubic neighbor.
2. If x,y are adjacent cubic vertices having just each other as cubic neighbors, they have a common neighbor in H.
3. On H draw one edge for each cubic vertex having exactly two high neighbors, joining those neighbors. The resulting simple graph Q is 2-degenerate.
4. G contains no physical simple dyadic cycle.

Conditions 1–3 follow directly from minimality. An edge inside H could be deleted and a vertex with only high neighbors could be removed. Removing x,y in condition 2 would preserve minimum degree unless some common neighbor has degree four. A square prohibits two common neighbors. In condition 3 every Q-edge has a two-edge physical realization with its own cubic interior. Distinct Q-edges with the same ends give a square. A nonempty subgraph of Q of minimum degree three would itself contain a dyadic by global leastness, and length doubles exactly in its physical realization. These are the earlier restrictions of [Bisch](https://ajbisch.github.io/papers/two_thirds_Erdos.pdf) and [Ducoffe and Dumitru](https://arxiv.org/abs/2609.28594).

**Claim.** Assuming the earlier written [weighted native cycle theorem](WeightedNativeReservoir.md), [expanding torso extraction](BoundedDegreeShoreReturns.md), [two-ended physical return argument](VertexSeparatorLimit.md) and [invariant line-packing theorem](InvariantLinePackingAlternative.md), there is an absolute epsilon > 0 such that every G under 1–4 satisfies

    a / (a+h) >= 2/3 + epsilon.

No upper bound on degree or connectivity hypothesis is imposed on G. This assertion is quantitative only in the existence of a positive gap. The deduction and its cited campaign inputs are graph-level written arguments. There is no Lean certification of the combined theorem.

## Exact accounting and physical length changes

Let t,b,c count cubic vertices with respectively 2,1,0 high neighbors. Define E as the sum over H of deg_G(v)−4 and sigma=2h−t. The number of Q-edges is t. Counting the high-to-cubic edges gives 2t+b=4h+E. Consequently

    b=2 sigma+E,         a−2h=sigma+E+c.

For h>0 a finite simple 2-degenerate graph has fewer than 2h edges. Thus every individual ratio exceeds 2/3. To disprove a uniform gap one would need a sequence with h tending to infinity and sigma+E+c=o(h). All subsequent negligible quantities refer to this sequence.

Only o(h) of the t cubic interiors have a cubic neighbor counted in b or c, since these latter vertices have at most 3(b+c) incidences. The others occur in disjoint pairs x,y as in condition 2. At their common high vertex v there are two Q-edges vw,vu, physically v-x-w and v-y-u, together with the true edge xy. Here u,w,v are distinct by simplicity and square exclusion. Each such Q-edge belongs to exactly one pair. The degree in G of all high vertices of degree greater than four sums to at most 5E. Delete these vertices from Q and mark as unpaired any surviving edge whose mate was lost. Call the resulting graph K. It has maximum degree four, h−o(h) vertices, 2h−o(h) edges and only o(h) unpaired edges. A dyadic in K would double to a simple dyadic in G. The degree bound now applies on the auxiliary graph even for unbounded original degrees.

Give K a degeneracy ordering and orient each edge forward. Outdegree is at most two; the sum of its deficits from two is o(h). All but o(h) vertices have degree four and outdegree two, hence indegree two. Delete o(h) arcs where needed so indegrees also do not exceed two. The bipartite graph of tails and heads is the union of two matchings: alternate colors along its paths and even cycles. It still has 2h−o(h) edges and each matching has size at most h, so either matching has h−o(h) edges. Mark the paths obtained by projecting one matching back into K. They are vertex-disjoint directed paths since the underlying orientation is acyclic. In any local weak limit almost surely each vertex has one marked incoming and one marked outgoing edge, and no finite directed cycle is possible. The marking thus spans by physical double rays.

## Ruling out a nonhyperfinite sequence of K

Use the bounded-degree recursive cut extraction: failure of hyperfiniteness supplies disjoint expanding pieces of growing minimum order covering at least a fixed positive fraction of all sites, with a common cut lower bound C s/log²(2s). This cut extraction and the subsequent [centroid and torso construction](ExpandingSubcubicTorso.md) require only a bound on degrees, as checked in the first two paragraphs of [the general-degree version](BoundedDegreeShoreReturns.md). We use neither its subsequent ownership argument nor ambient 3-connectivity. In each piece we get a simple 3-connected native graph F of linear order with the same form of cut lower bound, realized by genuine paths in K of uniformly bounded length, private apart from native ends. These subdivisions in different pieces are disjoint. The total number of slots (native edges) is Omega(h). Choose one K-edge on each slot. Only o(h) choices can be unpaired. Thus on a subsequence some single growing piece at each stage has unboundedly many paired choices: the number of pieces is o(h).

Normally stretch each K-edge into its actual length-two path in G. Consider the mate of a chosen K-edge vw at its apex v. The following three cases concern membership in the chosen native subdivision of that piece.

* **Unused mate vu.** Replace v-x-w by v-y-x-w on this slot. The fresh site y belongs to no raw path. The weight increases by one.
* **Mate on the same slot.** The two chosen Q-edges are consecutive at v on the simple slot path. Replace x-v-y by the true edge xy. The weight decreases by one; v was an interior vertex of that slot.
* **Mate on a different slot.** The common high site v must be a native end of both slots, since their interiors are private. Subdivide those two distinct adjacent native edges at x and y and join the new vertices by the true edge xy. The three edges vx,vy,xy now have unit weight.

At least one case occurs unboundedly often in one sequence of pieces. Retain unboundedly many choices with pairwise disjoint native neighborhoods of their slots and mate slots where applicable. Each slot has bounded physical length and native degree is bounded; each pair belongs to at most two choices. In the unused case two choices cannot use the same fresh site unless they used the same partner edge, which the pairing excludes. The retained changes therefore have private physical realizations.

In the first two cases pass to a common original weight and direction of change by the uniform length bound. Change half the retained instances and leave the others in their original state. Two consecutive positive weights now occur divergently. The gcd of the divergent weights is one. Apply the first assertion of the weighted native cycle theorem to get a genuine dyadic in the private physical subdivision in G.

In the third case the modified native graph is still simple and 3-connected. For one change, deleting both new vertices leaves the old graph minus two edges, connected by 3-edge-connectivity. Deleting one new and one old vertex uses 2-connectivity of the old graph minus that vertex, losing at most one additional old link; the other new vertex still attaches to an old endpoint. For two old deletions, the connected old survivor lifts along the replacement links. At least one of the three distinct old endpoints v and its two native neighbors survives, and x,y are joined to one another. The same argument applies sequentially to the disjoint changes. Stretch lengths and degree remain bounded. To transfer the cut bound, assign x,y to the fiber of v. Fibers are connected, of uniformly bounded size, and each original native edge has a link between its two fibers. A partial fiber contributes a crossing edge. For a cut with smaller side s, if there are at least a fixed small multiple of s partial fibers, the bound is immediate. Otherwise round each fiber to its old vertex's side, leaving at least a fixed multiple of s old vertices on both sides. At most a bounded number of old crossing edges are charged to each partial fiber or actual crossing edge. The old cut bound gives the new one (s/log²(2s) is increasing for large s). The modified graphs have unboundedly many actual unit-weight native links. The same weighted theorem supplies a physical dyadic. This exhausts nonhyperfinite sequences.

## Ruling out a hyperfinite sequence

Pass to a subsequential uniform-vertex limit of the degree-bounded K, with its orientation and matching marks. It is unimodular and invariantly amenable by hyperfiniteness. It is 4-regular with exactly two incoming and two outgoing arcs at every vertex, acyclic as a directed graph, and contains no finite undirected dyadic. All statements follow by finite-neighborhood transfer. The component is infinite, since a finite component of such a directed graph has a source.

Deleting at most two vertices cannot trap any nonempty finite component T. A singleton would need four distinct exterior neighbors. In a larger connected T take a source and a sink of its induced acyclic orientation. They are distinct and both require two distinct exterior neighbors, inward at the source and outward at the sink. With at most two exterior sites, these four edges give a physical square. This verifies the local separation condition directly, without a 3-connected-cap assumption in the original finite graph.

Invariant amenability gives at most two ends almost surely by the invariant spanning-tree implication used in [the end argument](OneEndedCubicLimit.md). The two-ended event would have the stationary connected guards of finite mean spacing constructed there. The [general-degree two-ended argument](VertexSeparatorLimit.md) uses precisely the absence of finite components behind two sites, minimum degree three, simplicity, and these guards. It forces a finite physical dyadic. In the one-ended event the no-finite-trap assertion above makes the infinite host 3-connected. Our nonempty invariant packing of actual double rays now contradicts dyadic-freeness by the [line-packing theorem](InvariantLinePackingAlternative.md). Both alternatives are impossible, establishing the claim.

## Remaining obligation

The argument excludes concentration at the published density boundary. It provides no numerical epsilon and gives no contradiction when the graph is cubic. Away from the boundary the projected paths can end at a positive density of vertices, and unpaired edges can occupy every slot of an expanding torso. A continuation needs to route through the specific cubic components at these ends or to replace the paired-edge changes with other physical changes there. No resolution of the unrestricted problem follows.
