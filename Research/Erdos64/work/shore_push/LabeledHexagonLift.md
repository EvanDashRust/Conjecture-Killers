# Exact physical lifts in a family of labelled hexagons

Use n>0 vertex-disjoint physical hexagons, each in the cyclic order XA,YB,XC,YA,XB,YC. Use external edges Xg→Yg of the same label, with at most one external edge per physical vertex. Other host edges may be ignored. Each label induces a partial permutation on the n hexagons, with d_g=n−e_g missing arcs. All lengths below count actual edges.

## One quotient cycle

Take an undirected simple cycle on distinct index vertices, with loops and parallel pairs handled below. At a turn consistent with the directed arcs, the two physical endpoints are three edges apart if their labels agree; if the labels differ, the two choices of perimeter arc have lengths one and five. At a reversal the two endpoints must have distinct labels, since the two incident arcs are both incoming or both outgoing and the ports are a matching. Their perimeter choices have lengths two and four. If c is the number of consistent changes of label and r the number of reversals, the attainable physical lengths are

    4ℓ + Σ (±2) over the c changes + Σ (±1) over the r reversals.

The decisions are independent because the index cycle visits each hexagon once. The actual arcs and external edges give a simple physical cycle. The number r is even. With two labels the number c+r of cyclic changes of label is even, hence so is c, and 4ℓ is attained. Even with all three labels, 4ℓ is attained if r≥2: an odd c leaves a discrepancy of two which two reversals can cancel. When r=0 the lengths run from 4ℓ−2c to 4ℓ+2c in steps of four. When r≥2 they run from 4ℓ−2c−r to 4ℓ+2c+r in steps of two.

A quotient loop of label g is a physical edge between opposite ports of the same hexagon, giving C4. Two distinct parallel links use distinct physical ports at both ends and satisfy the same two-label argument with ℓ=2, yielding C8. Thus a globally least counterexample cannot contain a minimum-degree-three subgraph of any simple two-color quotient: its order is at most n, and every dyadic in it lifts with factor four. This is an elementary leastness consequence. The bound below needs no leastness.

## A quantitative theorem with arbitrarily many missing incidences

Fix two labels A,B. Form states (v,A),(v,B) for each hexagon. A state travels along its named directed arc, if present, and changes its next label at the arrival site. These transitions form a partial permutation on 2n states with d=d_A+d_B missing arcs.

A directed alternating walk that repeats a hexagon contains a vertex-simple directed closed segment. Its cycle of ℓ arcs has c=ℓ for even ℓ and c=ℓ−1 for odd ℓ. Its physical interval contains a power of two. More generally, for a two-label cycle with no reversals, it suffices that 3c≥2ℓ−4: the endpoints L,H are positive multiples of four with H≥2L−8. If L is not itself a power of two then the power immediately below it is at most L−4. For r≥2 the corresponding sufficient condition for the even interval is 3(2c+r)≥4ℓ−4. For ℓ=1 use the loop directly.

Assume there is no physical dyadic. The alternating-transition graph has no directed circle, so it has exactly d path components, with isolated states counted. Each is simple even after forgetting the state label. Each hex lies on two *different* path components. Furthermore any two components meet in at most one hex. If they meet twice, take consecutive common sites along one of the paths and the corresponding interval along the other. Their interiors are disjoint and their arcs distinct. They give a simple quotient cycle with at least ℓ−2 consistent color changes. In either orientation it meets the interval test (when it has reversals, it has exactly two). Thus there is a simple graph J on d strand vertices, with one edge for each of the n hexes. This already gives n≤d(d−1)/2.

**Strand intervals three or more edges apart.** Select a subset of intersections such that any two selected sites on the same strand are at distance at least three along it. Their edges in J form a forest. For otherwise take a simple J-cycle and follow the strand interval between its successive selected intersections. The resulting quotient closed trail has disjoint edges, since each strand is used once. If it is simple, all intervals have length at least three. Otherwise take a shortest closed subsegment between repeated quotient vertices. Its repeated site must lie in the interior of two distinct strand intervals: each designated switch is on exactly its two incident strands and occurs only once. The simple subcycle now has k switches; its first and last intervals have length at least one, and each of the other k−2 intervals has length at least three. In both cases

    ℓ ≥ 3k−4.

At every nonswitch this cycle traverses a strand through a consistent change of label. Thus c≥ℓ−k. If there are no reversals then 3c≥3ℓ−3k≥2ℓ−4. If there are reversals, r≥2 and 3(2c+r)≥6ℓ−6k+6≥4ℓ−4. The interval test again produces a genuine dyadic. No assumption about a chordless intersection cycle was used; shortening the trail absorbs the two possibly truncated end intervals.

Make a conflict graph on the n intersections by joining any two at distance one or two along a shared strand. In every nonempty induced subgraph, choose the first remaining site on any strand represented there. It has at most two conflicts on that strand and four on its other strand. Thus the conflict graph is 6-degenerate and can be colored with seven colors. Each color class is a forest on the d strand vertices, proving

    n ≤ 7(d_A+d_B−1).

The bound holds for all three choices of a pair of colors, and every induced subgraph of J likewise has at most seven times its order minus seven edges. Combined with the elementary bound above this gives n≤min(d(d−1)/2,7(d−1)).

For intermediate d there is another bound. On an induced k-cycle of J the strand intervals already form a simple quotient cycle, so it must have ℓ<3k−4. Also ℓ−k is even: at every switch, a consistent traversal continues with the same label (the two states at the intersection are opposite), and a reversal changes it. Thus every triangle in J has ℓ=3 and its two contacts are consecutive on each strand. Adjacent J vertices have at most two common neighbors. If two nonadjacent J vertices had five common neighbors, take the first and last of these five contacts on the first strand. The corresponding two common-neighbor vertices cannot be adjacent, by the triangle conclusion. The induced four-cycle then has ℓ≥4+1+1+1, and ℓ is even, contradicting ℓ<8. Hence every two J vertices have at most four common neighbors. Counting length-two paths and applying Cauchy–Schwarz gives n≤d(1+√(16d−15))/4.

Let q count unused physical ports among the six ports of the n retained hexagons. Then q=2(d_A+d_B+d_C). Some pair has d≤floor(q/3), giving n≤7(floor(q/3)−1) under physical dyadic avoidance. If the lost contacts all attach to k omitted hexagons, at most six per omitted hexagon, this yields n≤14k−7. If they all attach to k outside subcubic vertices then q≤3k and n≤7(k−1). In particular a complete two-color subsystem with n>0 forces a dyadic unconditionally.
