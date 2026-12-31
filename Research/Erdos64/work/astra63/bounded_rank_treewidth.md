# Treewidth close to longest path forces expansion by bounded paths

31 December 2026 UTC. Finite unweighted graph consequence of [two linked clusters](two_linked_clusters.md) and [the exterior matching test](linked_matching_traversal.md). There is no order, density, degree, girth, or graph-minimum assumption. In particular this supplies an independent way of reading the [opening treewidth bound](sublinear_opening_treewidth.md).

## 1. A quantitative statement

For a finite graph G write p for the maximum number of vertices of a simple path and t for its treewidth. For all sufficiently large t, there is a set T of
\[
                       \Omega\bigl(t(t/p)^{14}\bigr)
\]
vertices and a family of proper T paths of length at most \(O((p/t)^{15})\) with the following property. Every \(A\subseteq T\) of size at most \(|T|/2\) admits at least \(|A|/2\) mutually vertex-disjoint family members from A to \(T-A\), including disjointness of their ends. All constants are absolute. These powers are for convenience.

Conversely if such a rate holds on T, without even a length bound, then the treewidth is \(\Omega(|T|)-1\). Indeed a centroid bag in a tree decomposition balances the T mass, and a small enough such bag would leave two unions of components each carrying at least \(|T|/4\) sites. The rank test at that split, assigning the bag sites to one side, requires the bag to meet at least \(|T|/8\) disjoint paths.

Thus along a sequence with \(p\to\infty\), the treewidth is at least a fixed fraction of p precisely when a set of linear order has such a rate with a fixed logical length bound, up to passage to the indicated subsequence. The graph's entire order can be arbitrarily large relative to p.

## 2. Removing the degeneracy assumption and tracking the constants

Subdivide every edge of G once, obtaining a 2-degenerate graph H, with largest path order at most \(2p+1\) by projecting a simple path after removing any incomplete end steps. Its treewidth is at least t by contraction. The [two-cluster proof](two_linked_clusters.md) applies with n=t and lower width multiplier one. For variable \(p/t\) the following are the quantitative details.

The initial site list has size \(g_0\) between \(t/5\) and t and fixed separation bound c, e.g. \(c=20\). The initial internally linked boundary before shrinking has order at most \(C_1p\) by the DFS test. With the fixed choice of \(\rho\) in that proof, all balanced shrinkages while the boundary is above \(\rho g_0\) have factor at most \(0.9\), starting with separation bound 100. The new bound at each step is at most twice the previous one plus two. The number of steps is at most
\[
              1+\log_{10/9}(C_2 p/t).
\]
Hence the final list \(\Gamma\) in the chosen cluster Y has order \(\Theta(t)\) and bound \(h_*\le C_3(p/t)^7\), using \(\log_{10/9}2<7\). All size requirements for the initial low-degree deletion concern only \(\rho g_0\) tending to infinity relative to the fixed degeneracy two.

The remaining graph X still has a list \(T_X\) of \(\Omega(t)\) sites of fixed bound, independent of \(h_*\). There are \(\Omega(t/h_*)\) disjoint paths from \(\Gamma\) to \(T_X\). In fact for an attempted cut of order \(w< c_1|\Gamma|/h_*\), with sufficiently small absolute \(c_1>0\), the T sites of the original list on the \(\Gamma\) side number at most \(cw\) by (1) of that proof. Adding these sites gives a cut of order at most \((c+1)w<|\Gamma|/(10h_*)\) leaving more than half the \(\Gamma\) sites on the forbidden side of §3 there. Each bound therefore holds uniformly even at variable \(h_*\). Truncate at first Y hits, retaining a matching across X,Y, and thin simultaneously to \(\Omega(t/h_*^2)\) edges using §4. If \(t/h_*^2\) is smaller than any fixed threshold needed in this last rounding, a two-site set in G joined by a single edge already gives §1 by a change of the absolute constants.

Each matching edge in H has exactly one endpoint that is an original vertex of G. Keep at least half the edges for which these original endpoints are all on the same side. Exchanging the side names if needed, let \(T_0\subseteq X\) be precisely these original sites, and \(m=|T_0|\). Thus \(m\ge c_2t(t/p)^{14}\). The matched tips in Y and those in X are node-well-linked in their respective graphs.

## 3. Shortening, with arbitrary path intersections

For a split \(A,T_0-A\) of smaller size s, use the corresponding Y tips to get s mutually vertex-disjoint paths in \(H[Y]\). Extend their two ends along the matching edges into \(T_0\). Each of these is a proper \(T_0\) path, missing \(H[X]\) off its two tips. For **any subset** of b of these paths, [exterior matching §1](linked_matching_traversal.md#1-statement) gives a single simple path using at least half the b entire traversals since their tips are still node-well-linked in \(H[X]\). In particular at most \(2(2p+1)/D\) of the s paths can have length greater than D. Take
\[
                          D=\lceil 100(2p+1)/m\rceil .
\]
The assertion holds separately on every split. All these short paths start and end at old vertices. Suppressing the inserted bivalents recovers simple paths of G with no intermediate visits to \(T_0\), preserving the disjointness of each list. Put all these paths in one family. Every split now has crossing rank at least \(s-m/50\) at a length cutoff \(O(p/m)\).

Retain the rate one half exactly by a final pruning. While a terminal subset U up to half the current size has crossing rank below \(|U|/2\), remove U and the family members with ends there. If the total number removed so far is x up to half of m, a disjoint packing originally crossing that union has size at most \(x/2\). Each member is paid at the removal of its one endpoint on the removed side. The original lower bound gives \(x\le m/25\). Any next step U alone has \(|U|-m/50\le |U|/2+x\), hence size at most \(3m/25\), so the cumulative total never passes half. The remaining linear set T has the required rate and length. In particular no path-interior conflict assumptions across different terminal splits are necessary.

## 4. Use in the qualified opening

If an opening at scale M has treewidth comparable to M, its maximum simple path order is also comparable to M by DFS and the logical path bound. Sections 1–3 supply a family contradicting [the bounded-path theorem](short_terminal_rank.md). This gives the sublinear treewidth conclusion even without invoking degeneracy of that opening. Subdivision in §2 is an abstract construction only. No inserted edge is used in a dyadic test and the selected terminal family uses just the original graph.

[Local checks](check_treewidth_extensions.py) and [receipt](check_treewidth_extensions.txt) include the pendant projection and the additive loss step. These are limited finite controls.
