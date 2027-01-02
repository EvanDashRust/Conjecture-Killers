# The longest path, actual cubic neighbors and a common receiver

2 January 2027 UTC. Use [the subpower diameter with losses](shared_damaged_diameter.md), the [activated forest](expander_root_forest.md) and [the donor test on shared tails](expander_shared_trees.md), with the inputs of those proofs. The cubic-neighbor count below is in the graph **before** reducing degrees. The physical choices themselves use actual paths in that same graph.

## 1. Estimate on an arbitrary connected graph

Take a connected simple dyadic-free G of order \(n\le2N\), with strict comparison below N, and with \(z=n^{o(1)}\) sites of degree below three. Write
\[
        c_G(v)=|\{u\in N_G(v):\deg_G u=3\}|,\qquad
                \Lambda=1+\max_v c_G(v).
\]
Then
\[
                            \boxed{\operatorname{circ}G
                                        \le \Lambda n^{o(1)}.}      \tag{1}
\]
In fact for a simple cycle C of polynomial length m, one can use a single site v with \(c_G(v)\ge m n^{-o(1)}\). It receives that many actual private approaches from different sites of C, each admitting two consecutive prices through \(n^{o(1)}\). Their open parts miss C and all supports are disjoint off v. A one-contact visit to v is not a traversal of several of the approaches.

Apply [the degree reduction](shared_cubic_load.md#1-preserving-paths-while-reducing-degrees) preserving C. The resulting spanning subgraph H has
\[
                     \deg_H(v)\le c_G(v)+z+14
\]
and at most z low sites. Take the true block B of H containing C. Its low count is at most \(z+4\). Indeed each site newly low in B has an attachment off B at just that joint. At a different joint these attachments are separate. Each chosen attachment includes an H-low site away from the joint or has at least \(N-1\) open sites, by restoring that joint and pruning a leaf if needed. The latter case occurs at most four times since \(n\le2N\).

The block B has polynomial order in n, so the [damaged diameter theorem](shared_damaged_diameter.md#1-statement-and-inputs) applies in its own physical order with the same subpower convention. Thus this original C is compact **in B**. Use [the single-site forest argument](shared_full_receiver.md#3-one-site-with-many-genuinely-private-approaches) with subpower lows. To make explicit the low-count convention, its first test is [the short approach construction](expander_root_forest.md#1-result) at subpower low count. All the later tree pruning, density and cycle-tip estimates there use only dyadic exclusion, short bisection, the price edits and the indicated disjointness, which hold at those same inputs. The resulting receiver has at least \(m n^{-o(1)}\) incident edges in B, since each approach has an open site. Its H-degree implies the asserted value of \(c_G(v)\). This proves (1).

## 2. Long paths within one block

In G itself, the same low-count check and the diameter estimate hold on each nonbridge block, with subpower-order blocks covered by the trivial distance bound. Any simple path of length p whose two ends are in one common block stays in it. For any shortest path of length d in that block, take the consecutive visits in long-path order. There are at most d portions, and one has length at least \(p/d\). When \(p/d>1\) this portion and the corresponding segment of the short path give a genuine cycle since the open portion misses the short path. Consequently
\[
           \boxed{\ \max_{P\ {\rm in\ a\ single\ block}}|E(P)|
                          \ \le\ (1+\operatorname{circ}G)n^{o(1)}
                          \ \le\ \Lambda n^{o(1)}.\ }             \tag{2}
\]
The same argument applies to any path in G with endpoints originally at subpower distance, without a block condition. This does not bound an arbitrary long serial chain of blocks of a connected graph with no exterior.

When G is 2-connected this covers **every** simple path. It applies also inside **any** induced region R of G at polynomial order provided R is itself 2-connected with subpower actual low count. One can compute \(c_R(v)\) at degree three in R. If b sites in R lost any original incidence, then \(c_R(v)\le c_G(v)+b\) directly. At a cutvertex of an ordinary minimum, a simple path uses at most the two true minimum lobes, so (2) again bounds every path by the same global cubic-neighbor expression. Each lobe has precisely one bivalent at the cut site. Its other degrees are unchanged from the whole minimum.

One consequence in a 2-connected G is an actual expansion upper bound. A depth-first spanning tree has height at most the path bound plus one. A centroid of the tree and all its ancestors form a vertex set whose deletion leaves components on at most \(n/2\) sites each. Indeed endpoints of any edge are ancestor-comparable, and the surviving tree parts are the separate subtrees branching off that chain. If the bound on this deletion is \(o(n)\), some union of components has order between \(n/4\) and \(n/2\) by taking one such component or adding smaller ones. Otherwise use the trivial constant bound from a set of half the vertices. Thus with vertex expansion measured by exterior names,
\[
                                \alpha(G)\le \Lambda n^{-1+o(1)} .
\]
The same proof bounds the bag size of a tree decomposition by \(\Lambda n^{o(1)}\) using all ancestor chains as bags. The bound can be weak when cubic neighbors concentrate at a large hub, and does not force a diameter lower bound by the size of a large region.

[Controls](shared_compact_load_check.py) and [receipt](shared_compact_load_check.txt) test the actual loss charges, cycle persistence and tree-height conversion. No implication here produces an absolute order bound.
