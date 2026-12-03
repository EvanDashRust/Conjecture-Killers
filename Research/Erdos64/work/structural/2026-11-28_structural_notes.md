# Erdős–Gyárfás structural work, 2026-11-28

## A rooted cubic reduction for exhaustive enumeration

Let a rooted graph mean a finite connected simple graph whose root has degree two and whose other vertices all have degree three. Its order is odd. Suppose that such a graph G, of order at most 49, has no cycle of power-of-two length. Denote the root by r and its neighbors by a and b.

If ab is absent, suppress r, that is, remove r and add ab. The result is a smaller simple cubic graph. At order at most 48, the computation of Ducoffe and Dumitru guarantees a cycle of power-of-two length q. Every such cycle uses ab, since otherwise it persists in G. Restoring r makes a (q+1)-cycle passing through r. Choose the shortest available cycle of this form. Its size is one of 5, 9, 17, and 33.

If ab is present, let x and y be the third neighbors of a and b respectively. These are distinct, since x=y would yield a 4-cycle. Replace the triangle rab by one new vertex w, adjacent to x and y. This is a smaller connected simple rooted graph, with root w. Assume inductively that all smaller rooted orders contain a power-of-two cycle. Such a cycle, of length q, in the new graph must use w. Its portion other than x-w-y is a simple x-to-y path of length q-2. Restoring the triangle gives a cycle of length q+2 through r and the chord ab. Take the least such q. The possible marked cycle sizes are 6, 10, 18, and 34. A simpler option is to seed only the triangle and dispense with induction.

For either case label a marked cycle consecutively starting at r. Each cycle vertex other than r has one residual neighbor, except for both ends of the preinstalled chord in the triangle case. Every connected completion admits the following enumeration. Process vertices in their discovery order. For the current vertex consider all increasing lists of available previously discovered neighbors, then create consecutively labeled vertices for any incidence still missing. At the end every vertex has its prescribed degree. A partial graph can be discarded as soon as it contains a forbidden cycle. While testing a new edge a-b, the only new cycles come from simple a-to-b paths in the current graph. A power-of-two cycle of length q is formed exactly when such a path has length q-1. Root-specific forbidden smaller marks use the same test with the additional requirement that the path contains the root.

For the search in 2026-11-28_root_seed.c, previously discovered, available candidates whose current sets of neighbors coincide are interchangeable. Swapping two such candidates fixes the current vertex and already processed vertices, leaves the known graph unchanged, and carries any completion to a completion. Among as-yet-unchosen candidates with equal neighbor sets one need only branch on the first. The unseeded independent baseline in 2026-11-28_root_bfs.c omits this pruning and tests endpoints by separate path searches.

Ducoffe and Dumitru, theorem and reproducibility material: https://arxiv.org/abs/2609.28594 and https://github.com/bogdan27182/eg-paper . Their cubic bound is an input to the cycle-anchored method, rather than an output of it.

### Even anchor lengths without an external theorem

Let F be any finite target family of cycle lengths containing 4. Assume G is a smallest rooted graph having no F-cycle. If ab is present, compress the root triangle as above. Some q in F gives a rooted (q+2)-cycle.

If ab is absent, select one of the two neighbors u of a other than r and call the remaining neighbor v. Neither is b. The edge ub is absent since otherwise r-a-u-b-r would be a 4-cycle. Delete r and a and add ub. Vertices u and b have degree three again, v has degree two, and all others have degree three. If this new graph is disconnected, a component not containing ub must contain v: otherwise it contains none of u,b,v and was already disconnected in G. That component is a smaller rooted graph contained in G, a contradiction to minimality. Hence the new graph is connected and has an F-cycle by minimality. This cycle uses ub, as all its other edges come from G. Replace ub by u-a-r-b, giving a rooted cycle of length q+2. This reasoning works separately for each choice of u and also after exchanging a and b.

Consequently to exclude rooted graphs avoiding F={4,8,16}, it suffices to enumerate completions of a 6-, 10-, or 18-cycle through r, forbidding any smaller marked length already covered. No information about cubic graphs is needed. The same proof with F={4,8} uses 6 and 10 only. Outputs for this mode are 2026-11-28_root_even_<n>.jsonl. Only the 6/10/18 entries are needed for the three-target assertion. The separate 34 entry covers an excess case, if one is interested only in the full dyadic target. The unrestricted base check through order 17 uses 2026-11-28_root_base.txt.

### Sharp two-target and cut results

The first rooted order without a 4- or 8-cycle is 23, with exactly four isomorphism classes. Their canonical edge lists and 16-cycle counts appear in 2026-11-28_root_min48_classes.txt. At all smaller orders both anchor runs return no graph; at 23 only the 10-cycle branch returns graphs. Rescanning the four classes by a separate DFS finds respectively 111, 157, 173, and 193 simple 16-cycles. Each block is bridgeless because a bridge leaves a smaller connected rooted graph on the side without the original root. Any cubic graph with a bridge avoiding 4 and 8 splits across it into two of these rooted graphs or larger ones. The minimum bridged order is therefore 46, with exactly ten isomorphism classes, determined by the unordered pair of rooted blocks. 

The unseeded reference checker and the anchored checker were compared on complete isomorphism sets at orders up to 11, with positive as well as negative tests. In a separate validation 778 comparisons of endpoint masks on random partially cubic graphs all agreed between a Python simple-path DFS, the C simple-path search, and the C meet-in-the-middle path search. See 2026-11-28_root_controls.py and 2026-11-28_root_path_controls.py.

## An additive refinement to minimal-counterexample density

Following Ducoffe and Dumitru, let L be the cubic vertices, H the vertices of degree at least four, and M the graph on H with an edge between a pair for each cubic vertex with those two high neighbors. M is simple, dyadic-free, and 2-degenerate. With n=|G|, h=|H|, the standard count gives |L|≥4h−|E(M)|. Removing a cubic vertex v from a minimal counterexample likewise leaves a dyadic-free 2-degenerate graph.

For a 2-degenerate graph define its deficit to be 2|V|−|E|. In reverse degeneracy order, introducing a new vertex changes the deficit by 0, 1 or 2. The script 2026-11-28_prefix.py starts at the empty graph and enumerates all shapes of deficit at most D that have no dyadic cycle. It attaches each new vertex to any zero, one or two existing vertices. If it attaches to a pair, an existing simple path joining that pair has to avoid every length of the form 2^k−2. Isomorphic shapes are deduplicated by relabeling vertices via BLISS. Only equality of identified edge sets is used, so noncanonical choices of genuine relabelings could slow the search but could not exclude any graph.

The generation with D=7 exhausts at order 14. The D=8 layer exhausts at order 16 (there are 168 graphs of order 15 and deficit eight). Therefore any dyadic-free 2-degenerate graph of order at least 16 has deficit at least nine. The resulting bounds are |E(G)|≤2n−8 for n≥17, and |L|≥2h+9 when h≥16. If h<16, the unconditional lower bound n≥41 from the same paper, together with the intermediate thresholds recorded in the generated JSON files, gives case-specific refinements.

These results do not settle Erdős problem 64.
