# Two rail totals with a single spare in a bipartite graph

29 December 2026 UTC. Written variation of [the fixed-pairing argument](unbounded_pairing.md). The new result allows one extra bivalent anywhere, including on a linkage or as the common interior of a two-step rung. It compares the two possible straight-through pairings together. Bipartiteness is an assumption.

## Theorem

Let W be a finite simple bipartite graph with no square or octagon. Its four distinct ports are given in two groups of two. Each port has degree at least two, and all remaining vertices have degree at least three except possibly one **spare** z of degree two. Assume every nonempty set of nonports containing a vertex other than z has at least three distinct outside neighbors.

A linkage consists of two vertex-disjoint simple paths from the first group to the second, using all four ports. Either permutation is allowed. If a linkage exists, there are two linkages with different total lengths.

In particular take a simple 3-connected graph R and two disjoint marked edges g,h. Delete them, optionally subdivide one remaining edge once, and suppose the resulting W is bipartite without squares or octagons. There are cycles of R through g,h with different total weights, when the subdivided edge has weight two and all others weight one. Indeed 3-connectivity supplies the outside-neighbor condition before subdivision since a nonport set omits all four ports. Replacing an outside neighbor at that edge by z, or including z in the set and counting the surviving neighbor, preserves the bound. A circuit through the two edges exists by 2-connectivity. The linkage is its remainder.

## 1. Off the two rails

Assume all linkages have the same total. Take any one, orienting rails P and Q from the first group to the second. Every return between different sites of a rail, internally off both rails, has length exactly its span. In particular neither rail has chords and no site off them has two neighbors on one rail, since that would make a square.

Every component C off the rails has at most two distinct contacts on each. Indeed join any three on one side by a tree with those contacts as leaves and interior in C. The three pair distances would have to agree with distances on the rail, impossible at the middle leaf. Unless \(C=\{z\}\), there are at least three contacts overall. The singleton z would see one site of each rail.

### No nonbridge block

Suppose C has a 2-connected block D. Project each rail contact x to the set of all sites of D reachable from x by entering C and stopping at the first visit to D. If two contacts on one rail have distinct chosen projections a,b, **every** simple a,b path in D has the same length. Indeed the chosen approaches have disjoint interiors, since components outside a block attach at only one site. The resulting return has fixed length.

For any two contacts on one rail the union of their projection sets has at most two sites. A site cannot have constant prices to two other distinct sites of a 2-connected graph. A path to either one through the other would force each constant to exceed the other. Hence any point of one projection set admits at most one different point of the other. This gives the union bound, including the case of intersecting sets.

Recall a fact about constant a,b prices in a 2-connected square-free graph. There must be four distinct internal bivalents, arranged as **two disjoint pairs** with a common neighbor in each pair. For precision, descend as in [the fixed-price observation](unbounded_pairing.md#auxiliary-observation-about-exact-paths). Two internally disjoint a,b paths cannot be connected between interiors off the paths, since switching on such a connection in both directions increases the sum of the prices. The two open paths therefore lie in different components on deleting a,b. Each component with the ends restored is a chain of blocks and bridges between them, by 2-connectivity. Descend to a nonbridge block with its two chain contacts whenever possible. Its prices are constant by substitution and its internal bivalents keep their degrees in the original graph. At the last block choose two path branches. They have the same length, at least three by simplicity and square exclusion. Take their first internal vertices as one pair and their last internal vertices as the other.

With two contacts on each rail there are at most four projected sites. If the two contacts on some rail have distinct possible projections a,b, then D has at most three bivalents outside a,b, including the possible spare, a contradiction. Here a bivalent other than z has an incidence outside D and projects from a rail contact. In fact a part attached to D at only one site must reach a rail contact by the outside-neighbor condition, or be just z with a single neighbor, also impossible. If neither pair of contacts has distinct projections, the whole block attaches through at most two sites. Remove these sites and keep all the other D sites with the parts hanging from them inside C. Their boundary has size at most two, impossible. The set contains an ordinary site since a bipartite square-free block has at least six vertices.

In the two-plus-one case let the single contact be w. If the pair has just one common projection and no alternative, the same outside-neighbor contradiction works with that projection and w as boundary. Otherwise take distinct projections a,b of the pair. Every internal bivalent of D outside a,b sees w directly, with at most **one** exception. Indeed such a site can itself be z. Alternatively a part hanging there off D has only that site and w as possible outside neighbors, since the other rail's contacts project only to a,b. That part can therefore only be z. These exceptions share the single spare allowance. One of the two disjoint pairs in the fixed-price observation now sees w at both members, giving a square. Thus C is a tree.

### The shapes of the trees

A nontrivial tree C has each ordinary leaf adjacent to exactly one site of each rail. Two ordinary leaves cannot have the same two contacts, by a square. On every rail on which their contacts differ the span is their tree distance plus two. Distance two between ordinary leaves is impossible, since the corresponding four-step return closes an octagon.

If there are at least three ordinary leaves they have equal pair distances d. Indeed their contact pairs use at least three corners of a two-by-two array, so both rail spans are tested by one pair differing on both rails. Every other pair tests at least one of the same spans. The leaves lie on separate arms at distance \(d/2\) from one median site, as is seen first with three leaves and then by the distances to those three for a possible fourth. Thus \(d\ge4\) is even. On the path between two leaves differing on one rail, no internal vertex can contact that rail. It would be strictly closer to one of the leaves with a different contact, though the return span stays the same. Consequently the first vertex inward from each ordinary leaf has no rail contact, using comparisons on both rails. These are at least three distinct vertices off the median. Each needs to be the spare or have a further branch outside the tree spanned by the ordinary leaves. Such a branch can end only in the spare. At most one of the vertices can thus be supplied, impossible.

With exactly two ordinary leaves, first suppose their contacts differ on both rails. No internal vertex of their joining path can have a rail contact. At most one internal vertex can be supplied as above, and distance two was excluded. Hence C is one edge joining the two ordinary leaves. If instead they share one contact, their distance d is even by bipartiteness and at least four by square exclusion. The first vertex inward from either end cannot meet the rail with different contacts. Nor can it hit the common contact, by bipartiteness, or another site of that rail, since distances to the two ends would have to agree. Again two such vertices cannot both be supplied.

With just one ordinary leaf, the other leaf is z and C is a path. No vertex at distance two from the ordinary leaf can have a rail contact. A repeated contact gives a square, and a new one a return with its four-edge span, an octagon. Hence C has only one edge, since every vertex of this path needs a rail contact, including the leaf z. Its endpoints meet two sites of one rail at span three, and the ordinary endpoint also meets the opposite rail. An isolated ordinary vertex cannot supply its degree. This completes the list.

## 2. Crossing changes and flips

For two vertex-disjoint rungs with interiors off the rails suppose their P tips increase while their Q tips decrease. One may change the pairing by crossing on both rungs, keeping the two prefixes and two suffixes. Thus the **sum of the two rail gaps equals the sum of the rung prices**. Two direct rungs cannot cross, since equality would give a square.

Consider an ordinary off-rail edge uv. Its two P contacts and two Q contacts each have span three and occur in the same order, since otherwise the two rungs through u and v have cost four against gaps of sum six. Name the tips \(P_0,Q_0\) at u and \(P_3,Q_3\) at v. Choose as P one of the rails whose two middle sites \(P_1,P_2\) are both ordinary. Replace \(P_0P_1P_2P_3\) by \(P_0uvP_3\). In this new linkage the off-rail component containing the old middles has two ordinary vertices, so the classification just proved makes it another ordinary edge. Consequently in the old linkage \(P_1,P_2\) have direct rungs to \(Q_b,Q_{b+3}\) for some b, using the same order test again.

If \(b<0\) the first direct rung and \(P_0uQ_0\) cross. Their gaps have sum \(1-b=3\), so \(b=-2\). This gives \(P_2Q_1\), closing the octagon
\[
                     P_2 P_1 P_0 u v Q_3 Q_2 Q_1 P_2 .
\]
If \(b>0\) the reflected argument gives the octagon from \(P_1Q_2\) at \(b=2\). At \(b=0\) there is a square through \(P_1,Q_0,u,P_0\). Thus no ordinary edge component exists for **any** linkage.

An edge from an ordinary vertex to z off the rails is also impossible. Flip the rail with two contacts on its three-step span through this edge. The old middles are ordinary, so again give an ordinary off-rail edge by the classification. We are left with only a possible isolated z off the rails.

## 3. The direct rungs

Call a rail site covered if it has a direct rung. At most one on each rail is uncovered, by the degree conditions. In fact if z is on a rail only z may be uncovered, and otherwise only the two contacts of z may be uncovered.

No consecutive positions on P are both covered. Otherwise choose rungs to \(Q_j,Q_k\), in increasing order by the crossing test. A tie gives a triangle, a gap one a square, and a gap two an odd cycle. Thus \(k-j\ge3\). All covered interior sites of this Q interval must hit one of the two selected P sites by the same crossing test. Counting the chosen endpoints as well, no consecutive pair in this interval can both hit the selected P pair, since that would give a triangle or square. At least two sites would be uncovered, impossible. This proves the assertion on each rail.

Since each rail has at least two sites, each now has an uncovered site. Thus z must be off the rails. Each rail has two or three sites. If a rail has three, its ends are covered and its middle is uncovered. If the opposite rail has two, the two covered ends must hit a common site, giving a square. If both rails have three, a direct rung joins two ends, so the two middles are in opposite bipartition classes. They cannot both hit z. Finally, with two sites on each rail there is a direct rung between the covered sites and a two-step rung through z between the other two, forming a pentagon. This proves the theorem.

The proof depends on the four ports being distinct. The [arithmetic controls](check_bipartite_pairing.py) and [receipt](check_bipartite_pairing.txt) check the local crossing prices, the small tree shapes and the final rung systems. They do not constitute formal graph verification.
