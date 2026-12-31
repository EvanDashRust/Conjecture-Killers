# Two separated return scales on an actual near-power path

31 December 2026 UTC. A physical counterpart of [the ratio window test](ratio_windows.md), without a maximizing path or a hypothesis on graded terminal prices. Its inputs are [large-gcd service](large_gcd_service.md), the failed-fold calculation of [ratio window structure §1a](ratio_window_structure.md#1a-failed-interior-folds), [interpolation](uneven_sumsets.md), and a pair of nearby long routes. The estimate permits an arbitrarily small fixed **power** loss in the return scale. At the two scales we use the same original path, including the same order of its sites.

## 1. Setting and result

Let n tend to infinity with \(n\le 2N\), where N is the one-defect minimum, allowing infinity. Take a simple dyadic-free graph F of order at most n, with \(O(n^{9/10})\) original sites of degree below three. Suppose there is an exterior reserve offering all prices in \([l,l+G]\), with \(G=10^5\), closing every simple path between two specified distinct terminals of F into a simple dyadic-free cycle. For example, use actual paths sharing no edge or open site with F in an ambient dyadic-free graph. Let
\[
           g_*=\lceil n^{1-1/100000}\rceil,\qquad
           T=\lceil n^{10^{-6}}\rceil.
\]
Suppose two paths \(P=P^+\) and \(P^-\) between those terminals satisfy, for some power Q,
\[
 \begin{split}
 m=|E(P)|&=n^{1-o(1)},\\
 |E(P^+)|+l&=Q+r_+,\qquad |E(P^-)|+l=Q-r_-,\\
 T\le r_\pm&\le T+g_*,\qquad
          |E(P^+)\mathbin{\triangle}E(P^-)|=O(Tg_*).
 \end{split}                                                     \tag{1}
\]
Suppose any set of at most \(n^{9/10}\) sites has been excluded for the return test. A proper return to P has different tips on P, misses P internally, uses no edge of P and avoids the excluded sites including at its tips. Write k(d) for the maximum number of **vertex-disjoint** such returns of span at least d, span being the distance between their tips along P.

Fix \(0<c\le1/100,\ 0<a<10^{-8}\), and put
\[
          D=\lceil n^a\rceil,\qquad L=\lceil D^{c/20}\rceil .
\]
Then for all sufficiently large n
\[
                      k(D)>mD^{-c}\quad\text{or}\quad k(L)>mL^{-c}.
                                                                  \tag{2}
\]
In particular a matching as in (2) remains of the same order after imposing also the price bound \(d^{2c}\) at its winning scale d. Indeed at most \(O(n/d^{2c})=o(md^{-c})\) disjoint returns can violate this bound.

**Placement.** In the case of a sequence of 2-connected graphs of circumference \(n^{1-o(1)}\), order \(n\le N\) and at most \(O(n^{9/10})\) low sites, [the exterior reserve](exterior_reserve.md) at this fixed G supplies F and an actual reserve of bounded order with \(l=O(1)\), adding \(O(1)\) low sites. The maximum terminal price in F is at least half the circumference. The full terminal excess in F is \(O(1)\) by closing with l. Use [physical mesh](physical_mesh.md) to descend from a maximum to a minimum price \(O(g_*)\), with each strict decrease dropping fewer than \(g_*\) old edges. That test can use the bound n for the order even if F is smaller, by disjointly restoring the unused components of the exterior, or simply using the estimates in the proof with n as upper bound. Take Q the largest power at most a quarter of the circumference. Take the **last** path still at least \(Q+T-l\) and **first** path at most \(Q-T-l\). Each step has magnitude at most \(g_*\). There are at most \(2T+2\) steps between these two paths by strict decrease, counting at most two end steps with an endpoint outside the test interval. Each step changes fewer than \(2g_*\) edges in symmetric difference. This proves (1).

## 2. Windows and a lower bound on the difference gcd

Deny (2). Hit all proper returns of span at least \(2D\) by a set of \(O((k(D)+1)\log n)\) sites, allowing cuts at tips, using [the modulo-six bin tests](ratio_windows.md#2-retaining-a-marked-rail-and-obtaining-nested-windows). Explicitly, in the graph with the edges of P and excluded sites removed, forbid P as an interior by orienting away from the source sites and toward the destination sites only. At each scale \(d=2^jD\) compare the union of d-site bins of index i modulo six to those of another residue whose circular distance is at least two. Every such path has span at least D. Directed vertex Menger gives the stated cuts. A separation in \([2d,4d)\) has bin-index difference \(2,3,4\), so all the required paths are hit. Include also all excluded sites and all original low sites, and both path ends, in a label set H. Thus
\[
                         h=|H|=O(mD^{-c}\log n).
\]

Keep the H sites of P **on P**, with just their P incidences. Treat all other incidences of H as exterior. Divide P into windows of \(J=\lceil D^3\rceil\) consecutive sites, dropping a short last window. In each keep its P segment, all eligible chords internal to it, and all connected components of \(F-(P\cup H)\) having at least one P contact outside H and all their P contacts outside H in this same window. Each such component's latter contact set has diameter less than \(2D\) along P, and the same bound holds on eligible chords. All retained pieces of different windows are disjoint, when exterior labels and their nonrail incidences are omitted. Discard windows of order above \(D^4\), costing \(O(nJ/D^4)=o(m)\) P positions. Henceforth the first and last \(2D\) positions per window and the P copies of H are marked. Every unmarked site has its original full star after restoring real incidences to H.

In a retained window let A be the integer lengths of all passages between the two ends, with no exterior incidence restored. Its difference gcd is that of all differences, taken as infinite if constant. All but \(o(m/J)\) windows have this gcd greater than G.

Indeed, if \(\Omega(m/J)\) have positive diameter and gcd at most G, retain a constant fraction of one gcd and with the same direction of some nonzero change from the P length. For a decrease work on \(P^+\). For an increase work on \(P^-\), omitting every selected support containing a vertex incident with a changed edge between the two paths. Since the supports are disjoint this costs only \(O(Tg_*)=o(m/J)\) lost windows. On every remaining support the segment is present, in either direction, with no other sites of the new path inside its support. In both cases the full lists of independent changes, signed toward the target power, contain zero and have sum of maxima \(\Omega(m/J)\). Each width is at most \(D^4\). Translate by the minima, divide by the common gcd and apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test). The loss from either end in the original units is \(O(D^8)=o(T)\), since the sum of widths divided by the summed excess cardinality is at most \(D^4\). The sum therefore contains every multiple of the gcd in \([r_\pm-G,r_\pm+G]\), since \(T+g_*=o(m/J)\). For \(P^+\) choose one in \([r_+,r_++G]\), and for \(P^-\) one in \([r_--G,r_-]\). Changing the reserve within its interval gives Q, impossible.

Only the surviving high-gcd or constant windows will now be used. In each take \(g>G\) equal to that gcd, or \(G+1\) if constant. The number of marked sites so far, plus the number of windows, is \(O(mD^{-c}\log n)\).


## 3. Restorations and inherited marks

In each retained window pass to the union B of all paths between its ends. This is a single edge or becomes 2-connected by adding the end edge. Each component removed has only one joint in B by the block chain. A mark off B marks its joint instead. Every undamaged internal bivalent of B has either a direct exterior edge to H or a component hanging at it, with all its edges to H. Such a component must have at least one exterior incidence. Otherwise it has a single joint, whose side would contradict the one-defect comparison after pruning that joint if a leaf. Its order is below N, since the full window size is at most \(D^4\). Select one such restoration at each indicated site, keeping just that direct edge or all incidences of the hanging component to the joint and to H.

Root the series, parallel and rigid decomposition of B at the two window ends. As in [the failed-fold argument](ratio_window_structure.md#1a-failed-interior-folds), add
\[
                           O((1+h)\log^3 n)
\]
marks over the whole family so that for **each expansion having no mark strictly between its poles** its internal bivalent restorations fold successfully to one common new apex. This means the union with those restorations under this identification is simple and dyadic-free. A path edge of B is never itself identified with an exterior edge. In particular a bare pole in H keeps its separate name in this test. All tests are at order at most \(D^4+1<N\) eventually. Here are the relevant details.

First discard failed individual restorations by marking their bases. A failure opens to a true path of power length between different H sites, including price two from a duplicate, with supports private off H. There are \(O(h\log n)\) by [fixed-power projection](direct_split.md#two-elementary-counts), which applies to subsets of labels of order below N. Indeed equal-power paths in a private family give a simple projected graph since parallel ones would double to a dyadic. Every projected cycle lifts with lengths multiplied by that power. Thus the graph is 2-degenerate by comparison and has fewer than twice as many edges as vertices. Power prices one and two are allowed throughout.

Take inclusion-minimal failures of the common tests at expansions with unmarked interiors. The open interiors of these expansions are disjoint and their poles lie in none of those interiors. A failure uses at least two incidences from the restorations to H. Take a maximal matching of their pole pairs avoiding H and adjoin its endpoints to H to form Z. This matching has size \(O(h\log n)\) by projecting the actual openings as above. Other failures have at least one pole in Z. For an expansion with just one such pole, merge it too with the exterior labels. Keep the second pole x, pruning x if a leaf. The merger before pruning has degree at least three unless a duplicate already gives a power opening. Other sites are full except possibly x. The one-defect comparison therefore gives an opening between real labels in Z, because every other dyadic or return to a single real label was already impossible. Taking one support per distinct x gives \(O(|Z|\log n)\) such x by projection. Adjoin them as well. On every minimal failure all labels and both poles can now be folded together, dropping a direct pole edge if present. The open sites are full. The new apex has at least two incidences, by the failed restorations. A duplicate or the one-defect comparison gives a final opening. All these openings are private off the enlarged set, so the total number of minimal failures is \(O((1+h)\log^3 n)\). Mark an interior site of each. The intermediate labels added for counting failures do not alter B or the original H.

Thus, counting also one unit per window, let z be the total mark budget. For large n,
\[
                              z\le mD^{-c/2}.                  \tag{3}
\]
An expansion with no interior mark is called clean. At a clean expansion we may use the pole, exactness and power-arm rules of [large-gcd service](large_gcd_service.md#through-expansions-and-their-pole-incidences). Indeed each such decorated expansion has exactly the required private arms, positive at both ends, and an original one-incidence arm is permitted there. Each interior position with degree two in an expansion has the same degree in B. A power arm to the folded apex unrolls to a real arm to one of the labels in H. Its only final incidence to H is the actual incidence just traversed. No simultaneous use of two restorations ending at the *same* real label follows from a temporary fold.

## 4. A longer route preserving the dirty decisions of the original one

There is no assumption that P maximizes the local passage in B. We change the route, preserving specifically the **dirty** decisions made along P. A node of the reduced decomposition is dirty when it has a marked site strictly between its poles, clean otherwise. Its children are the link expansions of the opened skeleton in the rigid case, the alternatives in the parallel case, or the terms in the series case. A mark first introduced here is at an internal skeleton vertex or a series joint. The total of such local marks is at most z. Dirty nodes in each window form a rooted subtree if nonempty, with at most as many leaves as interior marks. Thus nodes with at least two dirty children have number and summed dirty child count \(O(z)\) in total.

Make decisions from below, using genuine chosen prices on the links. All clean occurrences use maximum paths. At any dirty series occurrence take all terms. At a dirty occurrence traversed by original P do the following.

* At a parallel node choose the original child.
* At a rigid node maximize the through price subject only to using each **dirty** child edge originally traversed. No order or orientation restriction on that visit is imposed.

At a dirty occurrence not traversed by original P, choose any single child at a parallel node, preferring a clean one. At a rigid node maximize subject to avoiding its dirty link if there is just one, with no restriction otherwise. Avoidance is possible by 3-edge-connectivity of the capped skeleton. Through choices before restriction always give real terminal paths, so all lengths considered in a node agree modulo the window's g by substitution. These rules define real choices including in branches ultimately discarded.

The resulting path in a window has at least \(J-1\) edges by induction at original occurrences, comparing with the original skeleton path using the presently assigned weights. Every dirty node originally traversed is still traversed, and both its poles are retained. The number of visited dirty nodes not originally traversed is \(O(z)\). In fact their disjoint top occurrences each contain a mark and the full dirty subtree branches only \(O(z)\) times, counting outgoing edges at branching nodes. Along any run of unary dirty nodes off original P, the dirty child is avoided at the first nonseries step and consecutive series nodes are excluded. This proves the count.

Replace the retained P segments by these paths and keep the remaining portions of P, forming a single simple path \(P'\). Outside the retained segments there are \(o(m)\) old positions, including any boundary cost. Put \(t=|E(P')|\), so \(m\le t\le n\). We next show that after losing at most \(O(t/G)+o(m)\) positions, with controlled leading constant, each position has a real power offer. The offers at certain dirty parallel nodes will be handled separately. In the geometric arguments below an occurrence is counted only when the new path actually visits it.


## 5. Charging the rigid positions without assuming maximality

This is the selected-tree proof of [large-gcd service](large_gcd_service.md#the-selected-tree), with exceptions made explicit. Retain in a forest every visited rigid node (dirty or clean) and every visited **clean variable** parallel decision. Variable means more than one available length, including alternatives not taken. Join each retained node to its nearest retained ancestor and add an auxiliary root per window. Write
\[
                                     X=t/G .
\]
The number of nonauxiliary leaves is at most \(X+z\). Indeed clean rigid nodes are variable by the interior-link identity, and every clean variable node has chosen length at least g, being maximized. Dirty leaves have disjoint marked interiors. Hence nonauxiliary branching nodes number at most \(X+O(z)\), with child counts summing to at most \(2X+O(z)\). There are at most \(2X+O(z)\) runs of nonauxiliary unary nodes.

Lengths strictly decrease at a unary step to its retained child. For a rigid node at least two skeleton links are traversed. A clean parallel decision has just two alternatives with one incidence at each pole in each alternative, by the clean pole test. An alternative with a nonseries descendant must have the latter strictly inside its through length, since a nonseries expansion at both its poles would have at least two incidences at each. Lengths removed at unary steps sum to at most t, by disjointness. An unproductive clean parallel node, meaning its unused alternative has maximum one or two, is variable by simplicity and square exclusion. Its length is one or two modulo g. Thus every three unproductive nodes on a unary run spend at least \(g-1\) between first and last. Counting pairs of successive gaps and charging two additional positions per run shows that the unproductive unary count is at most \(2t/(G-1)+4X+O(z)\). The total number of unproductive clean parallel nodes is at most \(9X+O(z)\).

At a rigid node use the ordered bands of the capped skeleton. Every link internal to a band has chosen weight at least \(g/2\), including dirty links, by the [interior-link identity](two_differences.md), which uses congruence rather than optimality. Set aside the following rigid nodes, \(O(z)\) in total:

* dirty nodes off the original path, nodes with local marks, and nodes with at least two dirty children;
* unary nodes with one mandatory dirty link e, where the unique retained child is reached via another link.

For the last clause, the e expansion has a mark and no selected node below it. These e expansions have disjoint open interiors, since they are traversed, cannot contain any other such rigid node, and disjoint branches meet only at poles.

At each remaining unary rigid node let f contain the unique retained child, and write \(u,u'\) for the lengths at the node and child. Here maximality is either unrestricted or conditioned only on f. If \(u-u'<g/2\), every band-internal edge other than f would give a longer passage. Indeed such an edge is jointly traversable with f on a through path by [the three-edge test there](large_gcd_service.md#a-rigid-unary-step), retaining the f price \(w_f\ge u'\) and adding at least \(g/2\). Thus the capped skeleton is \(K_4\) with f its sole band-internal link. Each other real edge is jointly traversable with f and costs less than \(g/2\). At one terminal let the two arm weights be a,b. Comparing entrances at each end of f gives
\[
                             a-b\equiv w_f\equiv b-a\pmod g .
\]
These congruences use all real routes, whether maximizing or not. Since \(|a-b|<g/2\), we must have \(g\mid w_f\). These f weights strictly decrease along a unary run, between its first node length and the last child length. Thus there are at most \(3X+O(z)\) such small advances, charging \(t/G\) and one per run. All other nonexceptional unary rigid steps number at most \(2X\) by the advance size. Including branching nodes and leaves, the total rigid count is at most \(7X+O(z)\).

For the number of traversed links at a rigid node let j count selected band-internal links, s heavy selected seam links (weight at least \(g/2\)), b the number of bands and k the number of dirty child links. Each seam has two links and exactly one is used. For consecutive bands with no traversed internal edge in either, rerouting over the other seam and connecting its ends inside both bands would cost at least g. This is the [two-band change](large_gcd_service.md#how-many-links-can-one-rigid-passage-use). The new path respects all requirements unless it drops a mandatory seam, or uses an avoided edge in that seam or its adjacent bands. Each such restriction spoils at most two tests. Hence
\[
                  b-1\le2j+s+2k,\qquad
               \#\{\text{traversed links}\}\le3(j+s)+2+2k .
\]
The sum of k at visited rigid nodes is at most \(7X+O(z)\), since the sum for \(k\ge2\) is \(O(z)\). The sum of \(j+s\) is at most \(9X+O(z)\). Indeed each counted link containing a selected descendant uses a child of that rigid node in the forest. Unary rigid nodes contribute at most \(5X+O(z)\), and branching at most \(2X+O(z)\), such children. Other counted links occupy disjoint edge intervals of length at least \(g/2\) on \(P'\), contributing at most \(2X\). Thus there are at most \(55X+O(z)\) selected rigid links. Both their ends and the two poles of every unproductive clean parallel decision together cost at most \(128X+O(z)\) positions.

Every remaining unmarked internal position is now either an original bivalent in B, a pole of a productive clean parallel decision, or a pole of a dirty parallel decision. To see this, if there is an incidence outside the through path in B, trace that edge to where its subexpansion first leaves the traversed skeleton. It can leave only at a rigid or parallel decision through a pole at this same position. At a bivalent use a power in its own restoration, from an edge, a common neighbor, or identifying its two ends. At a productive clean parallel node each pole has a power via the unchosen alternative, avoiding the opposite pole, by [the pole offer](large_gcd_service.md#assigning-the-arms). Use just one offer where several are available. These arms are private off their terminal labels except for a possible matching of pairs using the same unused alternative, with different origins in a pair.


## 6. The second scale handles the dirty parallel decisions

Omit both poles of the \(O(z)\) visited dirty parallel nodes off original P. At each remaining dirty parallel node the same alternative is traversed as on original P. If a mark occurs in an unused alternative, charge both poles to that mark. The open interiors of unused alternatives at visited nodes are disjoint, so this costs \(O(z)\). We now have a clean unused alternative and at least one mark internal to the chosen alternative.

If the distance between the two poles along original P is below L, the total number of distinct such poles is \(O(Lz)=o(m)\). For each mark inside a chosen alternative consider these short occurrences containing it. Their pole intervals on original P are nested, since two disjoint branches have no common interior. All their poles are in the largest such interval. This counts the actual sites retained on \(P'\), regardless of the lengths or orders on \(P'\).

It remains to treat nodes with original pole distance at least L. Neither pole can be an H site of P because such a site has only the two rail edges, both traversed by original P, except that at a window endpoint it has just its incident rail edge inside. A parallel decision at a pole there would need another incidence. The chosen unused alternatives are disjoint off their pole pairs and have no open site on original P. Each therefore gives a proper return for k(L), including avoidance of the originally excluded set. Take a maximal matching of their pole pairs and let Y be the set of its endpoints. Then
\[
                         |Y|\le2k(L)\le2mL^{-c}.                 \tag{4}
\]
Each Y site remains on \(P'\). At every remaining long pair one of its poles is in Y. Ignore all base positions in Y.

For every position x still in need of a power select one of these unused alternatives with other pole y in Y. If its maximum length is one or two, simply use this power route to y. Otherwise its interior contains at least two bivalents of B: in a path by its length, in a nonpath by the [two-spare test](fixed_two_spare_step.md) with congruence modulo g. Keep the alternative, restoring all these interior bivalents, and merge y with all H incidences in it. Before pruning, the merged site has degree at least three unless a duplicate gives an opening. All sites except possibly x are full. Prune x if a leaf, then the one-defect comparison gives an opening between two actual distinct sites of \(H\cup Y\). An old cycle, or a return to a single real site, could not be dyadic. Each comparison has nonempty interior and order below N. The openings from the selected alternatives are private off \(H\cup Y\), as every chosen base x is distinct and outside the label set, the open alternatives are private, and their restorations only meet at exterior labels. Hence the number of these x is \(O((h+|Y|)\log n)=o(m)\) by projection.

Consequently at least
\[
                           t-128t/G-o(m)                        \tag{5}
\]
positions of \(P'\) offer real power arms to the labels \(H\cup Y\). Apart from the starts and the final labels, they miss \(P'\) and the label set. The privacy rule with possible matched conflicts remains valid. In particular one never needs to use a Y pole and its opposite H restoration simultaneously.

## 7. Using the actual labels

Put \(K=\lceil L^{c/4}\rceil\) and choose a power \(4K<U\le8K\). Arm prices sum to \(O(n)\) by their private interiors with at most two uses and one unit charge per arm. Discard prices above K at cost \(O(n/K)=o(m)\). Ignore origins within \(10K\) along \(P'\) of any label on this path, costing \(O(K(h+|Y|))=o(m)\). At position i with arm price \(p_i\le K\) place two distinct images
\[
                                i+p_i,\qquad i-p_i+U .
\]
A collision between different permitted groups gives a true power path between the two terminal labels, using the \(P'\) segment between these origins, which are at distance at most U. With equal signs the price is twice the larger arm price, at least four. With opposite signs the earlier image has to be its shifted negative one, and the price is U. The interior of this path misses all labels. Equal terminal labels are impossible by the physical cycle test.

Take a maximal disjoint family of the closed collision spans. The paths from these may involve different occurrences of a paired conflict, so thin them by a factor three for the projection. Indeed the conflict graph on the disjoint spans has maximum degree two, one possible conflict from each end. Thus the number of selected spans before thinning is \(O((h+|Y|)\log(2K))\) by power projection. Remove all origins within U of the unthinned spans. This costs \(O(K(h+|Y|)\log(2K))=o(m)\), and kills all such collisions. Inside a permitted pair at most one of its four images is lost because a complete coincidence of both image sets gives equal sums \(2i+U=2j+U\), contrary to different origins. Thus the number of occupied integers in \([0,t+U]\) is at least
\[
                          (3/2)(t-128t/G-o(m)).
\]
Since \(t\ge m,\ U=o(m)\), this is impossible. This proves (2).

The conclusion concerns returns to the **specified bracketing path**, with a comparison using a different path only to extract high-gcd windows. Neither this proof nor [the finite controls](check_physical_return_rank.py) establishes an upper bound on the possible number of returns in unrestricted geometry.
