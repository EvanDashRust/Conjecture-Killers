# Choosing three of the ports of a high-width apex shore

Let H be a finite simple 2-connected graph of treewidth W≥3, with a set P of p≥3 distinct bivalent ports. Vertices outside P may have any degree. Take a largest-width simple 3-connected torso B in the decomposition along two-site separators. Group the ports by the attachment pairs of the components outside B in which they occur, with counts p_e. For each triple T from at least two different groups, the total E(T) of physical longest simple path minus twice distance over the three pairs satisfies

    W ≤ 200(E(T)+1)²+100.

This uses only the [physical cycle and theta estimates](triple_detour_treewidth.md). In particular, if adding a vertex adjacent to P makes a 3-connected graph, at least two groups occur and at least one such triple exists. This covers H=G−v for a simple 3-connected G whenever the neighbors of v are bivalent in H, including arbitrary valency at v.

## The torso and its physical attachments

For completeness one can choose B by repeatedly splitting at any pair {a,b} which disconnects the current 2-connected graph. Form the two sides with a virtual edge ab; each capped side is 2-connected and a minor since the other side supplies an a–b route. Taking the union of two tree decompositions of the capped sides at bags containing a,b gives a decomposition of the original graph with the larger width. Thus one side preserves W. Repeatedly retain such a side. The process terminates at a 3-connected torso B since triangles and smaller graphs have width less than three. This is the usual two-site decomposition. [Tutte decomposition](https://arxiv.org/abs/2508.06212)

Keep the exterior of each discarded side attached to its edge ab. If an edge ab already exists, its previous exterior and the newly discarded side are grouped together. At every step the interiors grouped under distinct current edges are disjoint and have no edges to the remaining original vertices except through their own two ends. This is preserved when previously discarded interiors behind edges of a newly removed side are included with that side. Each original edge becomes either a real edge of B or lies in one of these groups. In particular every connected component C of H−V(B) attaches to exactly two vertices a,b of B forming an edge of the torso; it cannot have only one contact by 2-connectivity. Its closed region C∪{a,b} intersects a different attachment-pair region in at most one site. The virtual edges of B admit internally vertex-disjoint physical paths by picking one route inside their respective groups. Consequently no bivalent port is a vertex of B.

After deletion of any two physical sites U,V, all remaining vertices of B are in one component of H−{U,V}. It suffices to see this in the chosen subdivision of B: its core remains connected after deleting two edges, one vertex and one edge, or two vertices by 3-connectivity of B. Call this component the main component. If a surviving port t is separated from the main component then both deleted sites must belong to t's closed region. In fact, if at most one is there, t reaches a surviving torso contact internally after that possible single deletion: follow a path in H minus that one site until its first contact with B. This prefix is confined to the closed region at t.

In particular two ports from different attachment pairs cannot both be separated from the main component by a pair of sites distinct from them. If the augmented graph with apex on P is 3-connected, all ports cannot have the same attachment pair a,b: deleting these two sites would leave the surviving torso separated from the apex.

## Bounding the width of B

For a triple T spread over two or more attachment pairs, a common port cycle is already sufficient for the [full width bound](triple_detour_treewidth.md), with no extra hypothesis. Otherwise take its rooted theta, whose poles U,V have degree at least three and hence are distinct from all its bivalent ports. At least one of the two ports chosen in different closed regions belongs to the main component. Every off-theta component attached only to U,V is a whole component of H−{U,V}; since it contains no selected port, it cannot be the main component. In particular it contains no remaining torso vertex.

Delete all these pole-only interiors and add the single edge UV if any were deleted. The modified graph still contains B as a minor. Indeed the disjoint physical routes for virtual torso edges can only enter an emptied component at one pole and leave at the other. At most one model edge route does so unless U,V themselves are branch vertices, in which case any such route would represent the unique B edge joining precisely them, again at most one. If one of the poles is a branch vertex and the other is internal to a model route, the latter likewise has only one route using it. Thus the added edge suffices. All other model paths persist.

The theta proof bounds the width of the modified graph without needing any size or width bound on the deleted components. It works with the original physical comparisons in H on same-arm and mixed pieces, and adds U,V to all bags at the end, so the virtual UV edge is harmless. This yields the displayed bound on tw(B)=W.

For W>100 let F(W)=max(0,sqrt((W−100)/200)−1), and use F(W)=0 for smaller W. Every triple from two or more groups has E(T)≥F(W). Every other triple has E(T)≥0 by the universal three-site comparison. Thus the mean of b−2d over all unordered port pairs is at least

    (1−sum_e binom(p_e,3)/binom(p,3)) F(W)/3.

In particular if a fixed positive fraction of all ports lies outside the largest group and W tends to infinity, this all-pair mean tends to infinity. If the apex cap is 3-connected, at least 3/p of triples are spread over groups, since the largest possible sum of same-group triple counts with two nonempty groups is attained at sizes p−1 and one. The resulting mean is at least F(W)/p. This bound and the maximum triple conclusion concern genuine extrema. They do not give an intermediate physical path length or a dyadic circuit.
