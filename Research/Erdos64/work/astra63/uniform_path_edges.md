# A uniform local test on paths, independent of their number

30 December 2026 UTC. A strengthening of [the path extraction](spread_path_edges.md). Its threshold has no dependence on the total order. It uses a second stage in which unused path segments can represent many different links, with strict control on repetitions within the same tested circuit.

## 1. Result

Take a family of disjoint paths on n vertices in a finite simple graph, each of order at most \(2b\), with at most \(1.1n/b\) paths. Single vertices are allowed. Take an edge matching outside the paths and on these vertices, missing at most \(10^{-3}n\) of them. Write m for the maximum number of matching edges between any two given paths, including the number internal to a single path. Assume \(n\ge1,\ b\ge2\) integral and set \(s=\lceil\log_2 b\rceil\).

Then
\[
             m\le \frac{b}{10^{50}s^2}
                  \quad\Longrightarrow\quad
                    \text{a simple dyadic cycle exists}.                 \tag{1}
\]

In particular \(b=2^{200}\) suffices with m one. For a cubic graph with a spanning 2-factor all of whose members have order at least \(2^{200}\), any partition of those cycles into path intervals of orders between b and \(2b\) gives this test using the remaining perfect matching. In the absence of a dyadic some two of the intervals or one individual interval must have more matching edges than allowed in (1).

This also gives a finite sufficient girth threshold \(2^{202}\) for bridgeless cubic graphs. Indeed [the cubic matching argument](subcubic_pentagon_core.md#1-saturating-all-degree-three-sites-in-k) supplies a perfect matching, with a spanning 2-factor as its complement. At girth above \(4b\) there cannot be a matching edge internal to a path interval or two between the same two intervals. Even at girth \(4b\) one can take all intervals of order strictly below \(2b\), by giving any remainder to a final block of b vertices. This forbids both configurations by closing along the interval or intervals. The method does not require the girth hypothesis if the matching multiplicities are already small.

The same threshold suffices for **all** finite nonempty simple cubic graphs. In a connected component with bridges, take a leaf of the tree obtained by contracting the components after removing all bridges. Its bridgeless part has one bivalent vertex and all other sites cubic. It is nontrivial since an isolated site of the bridge deletion would have three bridge incidences. Suppress its sole bivalent, giving a simple bridgeless cubic graph since the original girth forbids a triangle and every edge still belongs to a cycle. Take a perfect matching and its complementary 2-factor there. Discard the artificial edge. If it belonged to the matching, this loses just two matched sites. Otherwise the factor becomes cycles and one path. Every remaining cycle has order at least \(4b\) and the possible path at least \(4b-1\), by undoing the suppression. Thus we have paths of the requisite orders by cutting, the same bound \(m=1\) by girth, and any two losses fit the unmatched budget since the chosen component alone had a cycle of order at least \(4b\).

## 2. Labeled links at the large scales

We give a variant of [the path extension at a single scale](unbounded_polygon_scales.md#3-paths-at-one-scale). Denote the active scale by \(t=2^j,\ j\ge100\), and use \(L_j=10^{15}(j+1), N_j=1000L_j,\ H_j=1000N_j\). Active sites are disjoint cycles of orders between t and \(2t-1\). Passive sites are disjoint paths of order at most \(t/32\) off the active cycles. All tested links are between distinct sites, at least one end active, with distinct contact vertices at either site, one link per contact.

A link can be a direct edge with a private label. Alternatively, a label identifies a further physical path off all sites, and the link consists of a unit seam to that path, the passage between the contacts there, and a unit seam back to a site. Different label paths are disjoint. Each such path has order at most \(t/64-1\), so a link through it has length at most \(t/64\). The unit seams are distinct matching edges. Links using one label may have overlapping interiors. We allow at most M links of a label, and at most M links between two sites, with
\[
                     M\ge1,\qquad (4H_j+20)M\le0.015\,t/64 .             \tag{2}
\]
The same proof applies when all links are direct, taking their labels distinct.

As before, partition each active polygon into blocks with \(t/64\le D\le t/32\) vertices each. The following conditions on a nonempty subfamily are impossible without a physical dyadic.

* Every active block with an incidence has more than \(3D/8\) incidences.
* Every passive site with an incidence has more than \((4H_j+20)M\) incidences.

Grow a path with distinct sites and distinct link labels. On active transitions use the [online rule](unbounded_polygon_scales.md#1-sparse-choices-on-a-short-block) on the departure lists in the arrival block. We first verify the pressure bound that ensures these lists are available. It is essential here to count used labels as well as sites.

Given the current path P and a site Y, define its pressure to be

1. the number of distinct labels used in P which occur on some link incident to Y, plus
2. the largest number of links from Y to sites of P having mutually different target sites and mutually different labels unused in P.

For a terminal Y this counts incident labels already used, including its arrival label. The links counted by the second term have a matching interpretation between targets and labels. All links of unused labels from Y to old sites are covered by the targets and labels of any maximum such matching. Each chosen target or label therefore accounts for at most M links.

### Blocked neighbors

Call a fresh site blocked if its pressure is at least \(H_j\). At the terminal of P, among links with unused labels to blocked sites, there cannot be five going to distinct sites with distinct labels.

To prove this, suppose there are five, and call them terminal links. Each of the five fresh sites supplies at least \(H_j/2\) witnesses from one of the two pressure terms. In the first case choose one contact to each of that many already used labels. A private direct label cannot occur at a fresh site, so these are contacts to actual paths of labels seen in P. Approach the physical base path of P by this seam and the label path, stopping at the first hit of the portion traversed by P. In the second case use the matching in the pressure definition. Approach by the indicated link and stop at the first hit inside its old target site, as in [the original return proof](unbounded_polygon_scales.md#4-bounding-the-number-of-unusable-new-neighbors). In either case the approach starts at a contact on the fresh site, and its first hit on P is its tip.

Retain \(\lfloor H_j/16\rfloor\) witnesses for each of the five sites with all their labels distinct and avoiding the five terminal labels. This is possible successively since each original list has distinct labels and at most \(5+4H_j/16\) have to be avoided. On P index the objects in order, alternating a site and a used link. In the first case the tips in one list lie on distinct **link** objects. In the second they lie on distinct **site** objects. Drop the first and last two objects to avoid both ends, at cost at most four per list.

Measure each tip by its position p in edges along the short physical path. Use a fixed tree of each fresh site to extend its approaches to the terminal link and along it to the path terminal. Let e count the total approach length from the tip to the path terminal by this route. Keep one class of positions by the two parities p,e in each list, leaving at least \(15N_j\) indices. In a fixed rooted tree of the path terminal let u count depth of the contact from that fresh site. Three lists have equal \(p+e+u\) parity. Take the first index of the list starting earliest, and the last index of the list ending latest among the other two. In the remaining list take its one-third and two-thirds ranks. The four indices are in order, with at least \(4N_j+8\) objects of separation between successive indices. Since site and link objects alternate and no two consecutive sites are passive, each gap contains at least \(N_j\) internal active turns.

Use the outer two extended approaches joined through the terminal tree, and the inner two approaches joined directly by the tree of their common fresh site. These give the even outer and inner returns of the original argument. Replacing the intervening segment of the outer return by the inner detour gives the third price, equal to the sum of those even prices minus twice the distance along P between the inner tips. That distance is even, so at least one of the three prices is divisible by four.

For clarity about the physical geometry, any approach to a used label path joins P **within the very same path**. On turning there use just one subpath of that label path. There is no second visit to the label, since the outside approach stops at first hit and the retained portion of P uses just one side of the tip. Every other approach through an unused label and every terminal link uses its own label. The four chosen objects are distinct and widely spaced. The three fresh sites used are distinct, and the path terminal is outside the retained sections of P. Thus each of the three returns is simple and has at most twenty extra sites besides its one or two sections of internal turns. Partial old links joined to fresh approaches inside one label path still cost at most \(t/64\), by that path's order. With r internal active turns the upper bound on the short price is
\[
              (2r+2)t/32+40t+(2r+22)t/64\le rt/8+100t .
\]
The [quarter-unit filling calculation](unbounded_polygon_scales.md#2-a-consequence-for-prices-divisible-by-four) and the long-section argument there apply unchanged, giving a dyadic. This proves the blocked-neighbor claim.

### Continuing and deleting

Maintain pressure at most \(H_j\) at the terminal. Initially a single link suffices. The forbidden used labels and links to old sites remove at most \(2H_j M\) incidences at that terminal by the two terms above. The blocked-neighbor claim gives at most eight further covering labels or targets by maximality of a matching, so at most \(8M\) further links are lost. The two stated degree conditions and (2) now give a permissible fresh extension, with at least \(0.36D\) distinct options in the active case. Its terminal pressure increases over its previous value by at most one. There is just one more used label, and there is no loop from the new site to itself. Thus the invariant holds.

This contradicts finiteness. Consequently, by deleting a failing block or window at a time, **all** links of the test can be charged either to at most \(3D/8\) per active block or to at most \((4H_j+20)M\) per passive site. This is a bound on the total number of specified links before any choices of pairwise independent representatives. Its proof constructs only returns that actually have the necessary disjointness.

## 3. Extraction on the original paths

Assume (1)'s numerical hypothesis and no dyadic. Since \(m\ge1\), we have \(b\ge10^{50}s^2\), in particular \(s\ge166\). Use the procedure of [the path test](spread_path_edges.md#2-producing-the-polygons) with two changes. A candidate now uses \(h\ge16\) matching edges and has at most **six** short visits, meaning visits using fewer than \(b/8\) edges of one of the original paths. Each visit is between successive matching edges on a simple physical circuit. Several visits to one original path are allowed if disjoint.

Again choose a candidate with least h, remove just its vertices and continue. Write S for the total order of the selected polygons. Each such polygon has order between \(hb/16\) and \(2hb\). The number of remaining original path segments is at most \(1.1 n/b+16S/b\). As in the path test, the remaining matching edges number at most
\[
              (b/4+1+17m)(1.1 n/b+16S/b)\le0.26(1.1 n+16S).
\]
Indeed remove within-piece edges at cost at most m per piece. A subsystem with all remaining degrees greater than \(b/4+1+16m\) permits a path with long turns, avoiding the sixteen preceding pieces and closing a candidate if an earlier piece is reached. This gives the count by peeling. Since an initial \(0.4995n\) edges were available and each removed site costs at most one matching edge,
\[
                                S>n/25 .                            \tag{3}
\]

Take a polygon C selected with h visits. A block for this calculation has at most \(\lfloor h/16\rfloor\) consecutive visits with no strictly internal short visits. It may be taken on C or on any later polygon. As a second block one can also use a final surviving path segment, counted as one visit. A partition of C needs at most 44 blocks, since \(\lfloor h/16\rfloor\ge h/32\), and separating a short visit costs at most two further cuts.

Between any two disjoint blocks of this kind, the first in C, there are at most \(256m\) matching edges. For two such edges with index separations d,e on the two blocks, the simple circuit using them and the two intervening subpaths has \(d+e+2<h\) matching edges and at most four short visits. It was available when selecting C. Thus \(d+e+2<16\). All endpoints on each side lie in at most sixteen visit positions, proving the bound. Within a single block of C a matching edge with index separation at least fifteen would by itself give a shorter candidate with the intervening arc. It follows that the total number of matching edges with both ends in C is at most
\[
                   (31h+256\binom{44}2)m\le 2\cdot10^4 hm.
\]
This counts the cycle's own matching edges too. Also a fixed final path segment receives at most \(44\cdot256m<12000m\) edges from any one C.

## 4. Pairing leftover ends

Use all direct matching edges between different selected polygons. For each final surviving segment separately, list the matching edges going from it to selected polygons, naming their destination polygons. Pair off two with different names as long as possible. The number left over is at most \(12000m\) at this segment by §3, since at most one name remains.

Each pair gives one link going from polygon to polygon through that segment. Its label is the segment, and it has length at most \(2b+1\). Such connections are initially **only a list**, since those with the same label need not be disjoint. Use private labels for the direct links. Write E for the total link count. By (3), the number of final segments is at most \(18n/b\), and
\[
              2E\ \ge\ S-0.001n-640000 m S/b-12000m\cdot18n/b.
\]
The terms pay for uncovered vertices, both ends of edges within individual polygons and the remaining single names. Hence
\[
                                     E>0.47 S.                        \tag{4}
\]

Here is the reason for the increased short-visit allowance. Between two blocks of §3 on different selected polygons, the first in C, consider the list of links just made, both direct and via segments. Fix one such link if any. Its label occurs at most b times since a segment has at most \(2b\) vertices. For **any other label** the two links are disjoint. With their contacting arms in the two blocks they give a simple physical cycle that was available when selecting C. Its matching count is at most \(d+e+4<h\), with d,e the index separations from the fixed link, and at least \(d+e+2\). At most six visits are short: four end visits and the two possible segments. Thus \(d+e+2<16\). Besides the fixed label, all endpoints in C therefore lie within fifteen visit indices on either side of the fixed one. Since each visit has at most \(2b\) vertices and each contact is used once, there are at most \(64b\) links between the two blocks altogether.

## 5. Applying two different scales of the test

Assign each link to the smaller dyadic scale \(t=2^j\) of its selected end polygons. Active sites at that scale have orders from t through \(2t-1\), and every larger selected polygon is split into the minimum number of passive windows of order at most \(t/32\). We have \(t\ge b/2\) by (2) of the earlier path test, since here \(h\ge16\).

We use the following partition count in both regimes. Between two active sites, or between an active site and a window on a larger polygon, examine the polygon selected earlier in §3, with h visits. Up to \(2200\) blocks per side suffice with length bound \(\lfloor h/16\rfloor\). Indeed the h values are nondecreasing in selection order, and when the earlier polygon is the larger one, or both are active, their ratio is at most 64 from the order bounds in §3. Partition and separate short visits as before. When the later polygon is larger and only a window is being used there, the window touches at most \(t/(4b)+8\le h/2+8\le h\) consecutive visits. Except for two end visits and at most six short ones, each costs at least \(b/8\) of its order. Enlarge to whole visits when making the partition. This accounts also for a window passing the cyclic starting point.

### Scales with \(j\le 2s\)

Here ignore the internal pairing through a final segment. For each assigned link using such a segment use just its actual first matching edge from an active end, choosing either end if both are active. The final segments are therefore additional passive sites, split further into the minimum number of windows of order at most \(t/32\) when necessary. Every link is still counted once. Different links use distinct actual edges. In this test the matching edges between selected polygons and the first edges to windows are ordinary direct links, all labels private.

There are at most \(300n/b\) passive sites at this scale since \(t\ge b/2\) and there are at most \(18n/b\) final segments. By §3 and the partition count the needed multiplicity bound is \(M=10^{10}m\), using \(256\cdot2200^2<10^{10}\). The threshold in (2) is met since
\[
                (4H_j+20)M\le 2\cdot10^{32}s m
                                      \le 2\cdot10^{-18} b/s .
\]
Thus all passive charges at these scales together are at most \(1800\cdot10^{-18}n\), using at most \(3s\) scales.

### Scales with \(j>2s\)

Here keep the actual pairs through the final segments, which are now **labels only**, not passive sites. Their order is at most \(2b\le t/64-1\). The partition count and §4 give the multiplicity bound \(M=10^{10}b\), using \(64\cdot2200^2<10^{10}\). This also covers the count per label. For these scales
\[
              (4H_j+20)M\le 10^{32}(j+1)b,\qquad
               \sum_{j>2s}10^{32}(j+1)b/2^j
                         \le 10^{32}(2s+3)/2^s<10^{-12}.
\]
Thus (2) holds here as well. There are at most \(33n/t\) passive windows on larger polygons. All large-scale passive charges total at most \(33\cdot10^{-12}n\).

In each regime §2 charges all links. The active charge totals at most \(3S/8\), since each polygon is active at one scale. With (3) the two passive bounds now give \(E<0.47S\), contradicting (4). This proves (1).

The order bound per original path, the number of original paths and the matching hypotheses are all used. No estimate on the total number of vertices is hidden in (1). The assertion is a written proof, with the finite controls for the scale argument in [the original checker](check_polygon_scales.py).

The [additional checker](check_uniform_path_edges.py) and [receipt](check_uniform_path_edges.txt) test the shortcuts on physical intervals, nested returns at used label paths, and arithmetic for this theorem and [the loss corollary](explicit_subcubic_loss.md).
