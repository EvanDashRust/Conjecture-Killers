# A prescribed dyadic path can fail the two mate switches

Start with the Heawood graph on 0 through 13. For 0 ≤ i < 7, join i to 7+((i+j) mod 7) for j in {0,1,3}. In that order replace (0,7), (1,8), (2,9) by three-edge paths with new internal pairs (14,15), (16,17), (18,19). This defines B. The physical graph P adds mates (15,17) and (14,18). The exposed terminals are x=19 and y=16.

The graph B is nonplanar by subdivision (the Heawood graph has girth six and is cubic, so Euler excludes planarity). Its two partite classes each contain three degree-two ports. The physical P is square-free, and P+xy is cubic and 3-connected. Every cyclic subgraph J of B has total deficiency at least six. Indeed it has order ≥6 and it suffices to check induced sets S of order ≥6 since deleting further edges increases deficiency. All 2^20 induced subsets are checked by the recurrence e(S) = e(S−v)+|N(v)∩(S−v)|. In particular this example has all the four-port linkages proved in MateSwitches.md and the original bipartition maximizes the crossing edge count in P (B is bridgeless and there are only two mates).

The following simple x–y path W has length 16.

    19 18 14 15 7 4 12 2 10 0 8 5 13 3 11 1 16

It cannot be a corner of the four-state family with disjoint physical odd mate cycles C,D. Exhaust all simple cycles of P+xy based at their least-indexed vertex, retaining one direction. Every possible odd physical cycle contains exactly one mate by bipartite crossing parity. There are 35 disjoint pairs C,D, with (15,17) in C. Let F=W+xy. The five occurring truth values for membership of F△C, F△D and F△C△D in the simple cycle list have counts as follows.

| First | Second | Both | Count |
|---|---|---|---:|
| no | yes | no | 10 |
| yes | yes | no | 9 |
| no | yes | yes | 8 |
| no | no | yes | 5 |
| yes | no | no | 3 |

In particular nine pairs permit each individual change from this exact W but break when the two changes are made together. At length 16, 99 out of 107 paths can be corners. All six paths at length eight can be corners. P has actual internal octagons, so this example leaves open existence of some dyadic anchor at a specified exponent in a globally least counterexample.

For comparison, double-subdivide instead the three edges (0,7), (0,8), (0,10), and take x=17, y=18, with mates (15,19) and (14,16). This nonplanar square-free instance has 52 disjoint mate-cycle pairs. Its one path of length four and four paths of length eight all fail to be corners. Forty-eight of its 56 paths of length 16 succeed. The six-deficiency property fails in this second example. The surviving Heawood vertices other than 0 induce a cyclic graph of total deficiency three.

Run `python work/shore_push/anchor_test.py` for both certificates. It uses no graph generator. All mask memberships require a single simple cycle through xy, including for a toggle with both cycles.

## A criterion for a prescribed path

For a simple cycle F and vertex-disjoint C,D in a cubic graph, suppose F meets C in one nontrivial connected arc and F△D is a single simple cycle. Intersection here includes all common vertices. Then F△C simply replaces that arc with the complementary C arc. Because D misses C entirely, F△D has exactly the same arc intersection with C, and replacing it again gives a single cycle. Thus one single-arc switch and one independently feasible switch suffice. The nine pairs with two independent singleton successes above necessarily have disconnected intersections with both cycles.

There is a direct physical special case. Orient W from x to y, with its used mate m on its suffix. If both ends of its unused mate occur earlier along W, let I be the interval between them. Suppose after deleting the whole prefix through the end of I, the two ends of m are connected in the remaining crossing graph. The unused mate and I form D; W meets D in exactly I. Splitting the surviving W suffix at m gives two vertex-disjoint crossing paths. A shortest crossing connection between these two vertex sets has no interior site on W and avoids the deleted prefix. Its union with the W interval between its contacts is a cycle C through m meeting W in one arc, disjoint from D. Both switches now act on disjoint intervals. Reversal gives the same criterion when the unused mate ends lie later. This condition refers only to the given W and to connectivity after deletion.
