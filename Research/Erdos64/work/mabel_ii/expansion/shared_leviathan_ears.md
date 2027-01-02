# Few disjoint connections across a minimum leaf tree in a pair-moderate owner

2 January 2027 UTC. In [the true-label tree setting](shared_leviathan_tree.md), the maximum and minimum proper prices between **each pair** of different labels satisfy \(p(x,y)\le R d(x,y)\). There is no upper bound on the ratio of the largest maximum to the smallest minimum. This proof is finite, with no degree, order, girth or dyadic assumption.

## 1. Result

Use a connected open graph Z with k external labels, \(k\ge2\), and no label-to-label edges. Take a minimum-edge tree T within this graph having the true labels as leaves and no other leaves, one actual final incidence at each label. Write w for its edge count. Split T into segments at every site of degree other than two. Their number is at most \(2k-3\). Write \(\ell_f\) for the edge length of a segment f.

For every fixed \(0<\epsilon<1/10\) there are interior sites of the segments, called retained, with the following properties.

* The number of T sites not retained is at most \(\epsilon w+O(k)\).
* Consider paths with different ends on T, otherwise missing T and using no tree edge. Include single chords. Require one end to be retained on a segment f and the other end to be outside the interior of f. **Every vertex-disjoint list of such paths**, counting their ends in disjointness, has
\[
                               \boxed{O_{R,\epsilon}(k)}         \tag{1}
\]
  members.
* A single set of \(O_{R,\epsilon}(k)\) actual sites meets **every** such path. Either endpoint may be included in the set.

We use paths in the given graph only. The last statement permits many of them to run through the same high-degree vertex. It does not charge neighbors lost under deletion of that vertex. The remaining difficult case includes many interior sites incident to a common deleted set.

## 2. Charging approaches to terminal leaves

Collapse the segments just for these tree calculations, retaining their lengths. Root the resulting tree at a leaf. Give each nonroot vertex v a number \(H_v\), zero at a leaf and otherwise the mean of \(\ell_{vu}+H_u\) over its children u. Since internal vertices have at least two children, summing gives
\[
                             \sum_{v\ne\mathrm{root}}H_v\le w .
\]
For each directed segment \(v\to u\) write \(a_{vu}\) for the minimum distance to a leaf by going first from v along this segment. For downward directions the sum is at most \(2w\), since \(a_{vu}\le \ell_{vu}+H_u\). For each upward direction from u to its parent v, the required cost after the first edge is zero at the root. Otherwise it is at most the mean of \(a_{vu'}\) over siblings \(u'\ne u\). Summing those means at one v gives the whole downward sum there. Thus the upward sum is at most \(3w\).

For each internal vertex v let \(C_v\) be the third smallest outgoing \(a_{vu}\), and put \(C_v=0\) at leaves. The sum of \(\deg(v) C_v\) is at most \(15w\). At degree q at least three there are \(q-2\ge q/3\) entries at least the third smallest. In particular at an endpoint of f one can reach a terminal **without following f or entering one further specified segment g**, at cost at most \(C_v\). If g is not in the component reached from this endpoint after deleting f there is no further restriction. Otherwise omit just the initial direction toward g.

Fix \(A=100/\epsilon\), \(\kappa=\epsilon/10\). For f with upper end u and lower end v declare it good when
\[
                             C_u+C_v+H_v\le A\ell_f .
\]
The total length of the other segments is at most \(16w/A\). On good segments retain positions at distance at least \(\kappa\ell_f\) from both ends. The two margins lose at most \(2\kappa w+O(k)\) sites, proving the size estimate.

Drop from the proposed disjoint list every path meeting T at a segment junction or terminal, costing \(O(k)\) paths. Orient each remaining path from a retained position on a good segment f to an interior site of a different segment g. Write p for the path's price. Necessarily
\[
                                   p\ge\kappa\ell_f .           \tag{2}
\]
Indeed adding it permits deleting the full part of f from its tip to the end of f lying in the direction of g, including the open sites of that deleted part. That end is a branching vertex. It still has degree at least two, the tip still has its new incidence and the original label leaves are preserved. This gives a tree of the required type, proving the comparison by minimality.

## 3. Multiplicity on two fixed segments

For a fixed ordered pair f,g, all the proposed paths from f to g number \(O_{R,\epsilon}(1)\). Take terminal leaves continuing f beyond either end, at combined cost at most \(C_u+C_v\), avoiding g as in §2. These two approaches use disjoint tree portions. The true leaf-to-leaf path in T has price at most \((1+A)\ell_f\) and its only labels are those two distinct ends.

If there are b proposed paths, ordering their tips on f gives a strictly increasing or decreasing sublist on g of size at least \(\sqrt b\). Use the largest even initial list of that sublist. Travel from the first chosen leaf to f, then alternate the selected paths in order, joining successive g tips along g after the odd crossings and successive f tips along f after the even crossings. Finish on f to the other chosen leaf. This is a simple proper path. Indeed the intervening intervals on each segment are disjoint, the crossing interiors are private and the two outer accesses avoid g. Its price is at least \((\sqrt b-1)\kappa\ell_f\), allowing the case of no crossing by the trivial inequality at \(b=1\). The actual maximum at those two leaves is at most \(R(1+A)\ell_f\). This proves the bound.

## 4. Simultaneous access at many different segments

Use independent colors red, green, blue on the tree segments with probabilities \(1/10,1/10,4/5\). We will keep some red segments as possible starting rails and some green ones as ending rails. The route from a kept red segment to its **own** terminal leaf will be downwards through blue edges only after leaving the lower end. The next random choice keeps this cost bounded without a restriction on the number of intervening branch vertices.

Independently declare each nonroot leaf active with probability \(1/2\). Work upwards. At each nonroot internal vertex v with j children, a child u qualifies if its incident downward edge is blue and u is active. If there is a qualifying child, declare v active with probability
\[
                                 \frac{1/2}{1-(3/5)^j}
\]
using a fresh coin. Otherwise v is inactive. This is a valid probability since \(j\ge2\). At an active site choose one qualifying child uniformly. Following these choices leads to a terminal.

Each v is active with probability \(1/2\) by induction and independence of the disjoint child subtrees. Conditional on being active, the expected length to its chosen terminal is precisely \(H_v\). In fact the children qualify independently with the same probability \(2/5\), so the choice is uniform over their indices. Conditional on selecting a child, its remaining route has its original law conditioned on that child being active, since the selection uses only the qualifier indicators and fresh randomness.

Keep a good red f ending at v when v is active with chosen route of length at most \(1000 A\ell_f\). For **each** oriented path from f to g in §2, the probability that f is kept and g is green is at least \(1/1000\). First condition on f red, g green. At v a leaf, the activation probability is unchanged. At an internal v, at least one child-branch and its connecting edge are entirely unaffected by these two colors, since the distinct g belongs to at most one such branch. Thus v is active with probability at least \((2/5)(1/2)=1/5\). Unconditionally the probability of activation with an overly long route is at most
\[
                        H_v/(2000 A\ell_f)\le 1/2000 ,
\]
by the conditional expectation. The resulting lower bound is at least \((1/10)^2/5-1/2000>1/1000\).

These accesses and the respective red rail interiors are disjoint across the kept red rails, taking on each just its interior and the lower end. Indeed if a second red rail lies in a descendant branch, a blue route cannot enter its lower subtree or its interior, since this would require traversing that red edge. The upper end of the descendant is never required for a passage along the red rail to its own terminal. Separate branches present no intersection. The accesses avoid all green interiors for the same reason. A crossing joining two tips on a green rail will never require its endpoints. In particular the private leaves assigned to different kept red rails are all different.

## 5. A bounded circumference projection

Keep an outcome retaining at least a \(1/1000\) fraction of the oriented paths from kept red f to green g. Form their bipartite projection on red and green segments. Suppress parallel edges for now, choosing a real representative for each. Their multiplicities are bounded by §3.

In any simple cycle of this projection, at each visited green g let \(w_g\) be the sum of the costs of its two incident chosen paths and the intervening g portion. It joins two different retained red rails f and h. Travel from the true leaf of f to the true leaf of h via just these paths and the green portion. This is a simple proper route with price at most
\[
                w_g+(1+1000A)(\ell_f+\ell_h)
                     \le \left(1+\frac{1+1000A}{\kappa}\right)w_g .
\]
The inequality follows from (2) on the two actual paths. A **second** simple proper route between the same leaves follows the other part of this projected cycle. At each intervening rail use just the portion between its two tips. At the final red rails use their chosen leaf approaches with the required rail portions. All paths are simple by §4, since the cycle has no repeated rail, and the original off-tree interiors are private. No terminal is visited internally.

This second price is at least \(\sum_{g'\ne g}w_{g'}\) on the cycle. Apply (1) of [the pair comparison](shared_leviathan_tree.md#1-a-tree-through-the-whole-list-of-private-excursions) at the two indicated leaves. Choosing g of smallest weight shows that the number of green segments on the cycle is at most
\[
                                1+R\left(1+\frac{1+1000A}{\kappa}\right).
\]
Thus the simple projection has bounded circumference and hence bounded degeneracy by a longest path in any subgraph. It has \(O_{R,\epsilon}(k)\) edges. Restoring bounded multiplicities and accounting for the random loss proves (1). The projection itself has never been tested for dyadic cycles.

## 6. A linear cut usable at all the retained starts

We give the rounding, since an extra logarithm in the arity could be costly. Set aside the \(O(k)\) junctions and leaf endpoints for inclusion in the cut. Let \(\mathcal E\) be all paths of the indicated type with both ends in segment interiors. An admissible fractional packing assigns each such path a nonnegative weight, with total at most one at every actual vertex, including the tips.

Independently divide all segments into two colors with equal probabilities. Give each packed path a direction from an eligible start f toward a different segment g. It has probability \(1/4\) to run from the first color to the second. Fix a coloring. Keep as starts all retained interior sites on segments of the first color, and as ends all interior sites on segments of the second. Remove all other T sites and all tree edges for this query. Any connection between these two sets can be trimmed between consecutive hits of opposite types, giving a path counted by (1). Thus a vertex cut of \(O_{R,\epsilon}(k)\) suffices at this coloring by Menger with endpoint deletion. All packed paths going in the specified direction and colors are still present in the query graph. The cut bounds their total weight. Taking expectations bounds the entire fractional packing by \(O_{R,\epsilon}(k)\).

By finite linear programming duality choose nonnegative vertex weights \(a_v\) summing to \(O_{R,\epsilon}(k)\) and costing at least one on every path in \(\mathcal E\). For each good segment f, write \(d_f(v)\) for the shortest weighted path cost from a retained interior site of f to an off-tree site v, visiting T only at the start and counting both ends. Use infinity if no path exists. For different f and g,
\[
                             d_f(v)+d_g(v)\ge1 .
\]
Indeed concatenate the two paths at v and erase loops. Their only T sites are the two different segment tips, so the result is one of the tested paths and its cost cannot increase.

Delete every site with \(a_v\ge1/8\). Choose a common threshold t uniformly on \([1/8,1/4]\). Also delete each off-tree v with
\[
                d_f(v)-a_v\le t\le d_f(v)
\]
for some f with finite distance. For \(a_v<1/8\) at most one f can apply even over all choices of t, since it would require \(d_f(v)<3/8\). Thus the expected total cost in **sites** of both operations is at most \(8\sum a_v\).

Every path of \(\mathcal E\) is hit. If both endpoints survive, an extra edge between them alone cannot suffice since its cost would be below \(1/4\). Starting at a retained tip of f, its own weight is below t. The last off-tree site w before the ending tip y on a different segment has \(d_f(w)+a_y\ge1\), by adjoining that last edge to a minimizing approach. Therefore \(d_f(w)>t\). At the first off-tree site on the given path where \(d_f(v)\ge t\), extending the preceding approach by one edge gives \(d_f(v)-a_v\le t\). This is a deleted site. Taking a realization at most its expected order and restoring the junctions and leaves to the cut proves the linear assertion.

This reduction does not count actual incidences lost on removing the cut, and does not show \(w=O(k)\). A long tree departure returning to the **same** segment is also outside the test. The statement distinguishes these two remaining issues from paths with disjoint supports between different segments.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.
