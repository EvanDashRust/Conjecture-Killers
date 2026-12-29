# Sparse access to the other rail from sites with large minimum cost

29 December 2026 UTC. The terminals of the original gap are arbitrary. We keep the directions of **both** one-rail templates, and use a genuine chosen family minimizing total cost. This proof needs the marked-path transversal in [the earlier cut argument](long_access_cut.md), the [signed connected theorem](general_signed_distance.md) and the physical rank and price inputs linked below.

## Setup

Work in the two-rail geometry of [finite strips](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region). The ambient graph is 2-connected, simple, dyadic-free and of order at most N, with maximum terminal price \(p\to\infty\). A,B are disjoint closed intervals of the terminal path P immediately above a gap g, of combined length below g, with opposite orders relative to P. We use only the inversion test, the length bounds and the separate physical templates. Let F be a connected subgraph containing A with its edges, meeting P only in A. Specify edges from F to B. Require all of F off A and all specified edges to miss the fixed exterior of both templates, except at the indicated B ends. All but \(o(p)\) sites of F have degree at least three counting also the specified edges.

For \(x\in A\) let \(d(x)\) be the distance to B in this system, infinity if unreachable. The path in F up to the last edge may have further visits to A. Use any list of actual proper A,B rungs as guides, with at most two at each B tip. They may be outside F. Set
\[
       W(x)=\min_{\text{guide }R}\{|x-x_R|+|R|\},
\]
where \(x_R\) is its A coordinate. We consider a nonempty list.

**Result.** For fixed \(\eta>0\) and any \(S\to\infty\), put
\[
                 T=\{x\in A:d(x)\ge S+\eta W(x)\}.
\]
Then the rank from T to B is \(o(p)\). Rank allows **arbitrarily repeated B endpoints**. It counts paths from distinct T positions disjoint in F, with specified last edges. Paths may use A several times. Equivalently, there is a cut of size \(o(p)\) in F separating T from sites with a specified incidence to B. This is ordinary vertex Menger with terminal cuts and paths of length zero.

## 1. Working with final rungs

If the rank is linear along a subsequence, take a linear family of fixed cardinality minimizing total length. No first site or last site is prescribed separately. Discard none of these paths as obstacles to improvements. For counting we may retain a linear subfamily on which the number of visits to A is bounded by a fixed constant, since the original paths are disjoint in F. Write \(s_i\) for the original A start of one of these paths, \(m_i\) for its length, \(x_i\) for its last A contact and \(y_i\) for its B end.

The final portion from \(x_i\) is a proper rung. Its price \(\ell_i\) can be required to satisfy
\[
                      \ell_i\ge c m_i,\qquad m_i\ge S            \tag{1}
\]
on a linear subfamily, with \(c>0\) fixed. This is [the last substantial step](long_same_rail.md#4-selecting-the-last-substantial-step-of-a-path), with the sizes there equal to \(m_i\). We have a guide within \(m_i/\eta\) of \(s_i\), of at most this price. All displacement to \(x_i\) is at most \(m_i\), because every portion between A visits costs at least its A separation. Thus \(W(x_i)\le(1+1/\eta)m_i\). There is no selection requiring disjointness of the guides.

Use dyadic scales \(t\le m_i<2t\) on the retained paths. Thus \(t>S/2\) and \(t\le p/c\). Fix
\[
               0<\alpha<\min(c/8,ac/100)
\]
where a is the absolute constant of the signed theorem. At each such path mark a site at depth \(\lfloor\alpha t\rfloor\) from \(x_i\) on the final rung. All marks are off P for large S. We show that the marks at this scale can be isolated with few cuts, uniformly over all scales.

## 2. The marked cut with all old paths as obstacles

In F the maximum number of vertex-disjoint paths between distinct sites of A through these marks is \(O(p t^{-1/10})\). We give the pairing details because an old path need not have begun at its last A site.

First trim each packed path to one mark and its enclosing A-ear, so it has no internal A hit. Regard the original minimizing paths, with their final B sites removed, as disjoint obstacles indexed by their owners. Follow the packed path in both directions from its chosen mark up to A or the first hit of **any different obstacle**. Use that segment J. Only its ends can lie in different obstacles. The owner's own obstacle is allowed in J. Start at the owner's \(x_i\) along the final rung to the first hit of J, then use J through the mark to one of its ends. This is a simple path. If J contains \(x_i\) then the first hit was there and it is an end of J. The other end is used. At all times the resulting path has no internal A site.

The prefix of this new path through the mark costs at least \(\lfloor\alpha t\rfloor\). Otherwise replace the old prefix from \(x_i\) to the mark by it, retaining the old start, initial portion to \(x_i\) and final portion after the mark. It does not hit any other obstacle in reaching the mark, and erasing loops would give a strictly shorter valid path. This compares even to paths omitted from the counting subfamily.

Keep a constant fraction of the records by coloring the obstacles red and blue, requiring each selected owner red and a different obstacle at its selected end blue, if present. Independent fair colors give a factor of at least \(1/4\). There is no requirement at a free A end or one on the same owner's earlier portion. Up to the first blue hits the new paths are disjoint, since J's came from disjoint paths, the red prefixes are on distinct obstacles and no J can meet another selected red obstacle. Keep hits on A as complete. For hits inside blue obstacles, split each blue obstacle at **every** A site. Within the open intervals of each such split pair consecutive hits along the obstacle, using the intervening portion. If there are at least two hits this retains at least two thirds, dropping an odd leftover. If just one, extend to an A end of that piece. A last piece at the deleted B end still has its initial A site. Extension to A can conflict with a completed hit there or an extension on the other side. Keep a constant fraction by choosing just one at a contested A site, since there are at most three contenders. All red starts are outside these blue pieces. Each paired record uses at most two original owners.

This yields disjoint genuine A-ears of price \(q\ge\lfloor\alpha t\rfloor\). For each keep one of its red owners. Follow the old final rung from \(y_i\) toward the mark up to its first hit of the ear. The hit is internal since the mark was internal. The third path so obtained has length at most \(2t\) and avoids all other ears and third paths except for repeated B tips, by the obstacle colors and the trimming rule. Each designated \(x_i\) is still one of the A ends of its ear. Its guide has price and displacement \(O(t)=O(q)\). Thus [the interior exit estimate](internal_exit_count.md) proves the packing bound.

Apply [the marked-path transversal theorem](long_access_cut.md) to obtain a cut of size \(O(p t^{-1/10})\) meeting every such A path. Let \(Q_t\) be the union of this cut and all the cuts at **larger** scales. The geometric sum is still
\[
                        |Q_t|=O(p t^{-1/10}).                  \tag{2}
\]
Discard any of the counting records whose original paths hit the union of *all* the cuts. This costs \(o(p)\) paths altogether by disjointness. The paths they occupied remain obstacles for purposes of minimizing the original family.

## 3. Hanging pieces and simultaneous privacy across scales

In \(F-Q_t\) keep the A core, meaning the sites of \(A-Q_t\) and all paths between different such sites. No surviving scale-t mark belongs to it. Each off-core component sees at most one core site by [the single-joint property](long_access_cut.md). On a surviving scale-t final rung, take the last joint r in that core before the mark. The prefix from \(x_i\) to r has length \(h_i<\alpha t\). The open remainder, up to B, lies in one connected component \(V_i\) hanging at r. If it returned to the core it would revisit r. The joint is on the original path of i. The component has no sites of A and its only possible exterior neighbors in the system are
\[
                         r,\qquad Q_t,\qquad B .
\]
It has a specified incidence to \(y_i\).

At a single scale these components are disjoint, since their joints are different. Discard any at that scale meeting some **other original obstacle**, including the part of that obstacle on A. A different obstacle avoiding \(Q_t\) cannot reach the component, since it starts on A and avoids the joint. Those hitting \(Q_t\) enter a component only through a cut site, since none meets the joint. At most \(2|Q_t|\) components are thus discarded, counting the two path incidences at each cut site. This cost sums to \(o(p)\). The owner's own initial part cannot enter \(V_i\) either, since it starts on A and would need its later joint or a cut vertex. Consequently every simple r-to-B passage through \(V_i\) using a specified final edge costs at least \(\ell_i-h_i\), by replacement in the original minimizing family. We may change the B target for this test.

The retained open components at **different scales** are also disjoint. Indeed for \(t_i\le t_j\) we have \(Q_{t_j}\subseteq Q_{t_i}\). The route from \(x_i\) to any point of \(V_i\) via its prefix and its component avoids \(Q_{t_j}\) and the joint of j, since that joint is on j's original obstacle. Hence it cannot enter \(V_j\). Prefixes are disjoint from other components by the same obstacle discard. This is why it is possible later to pay for alternatives of greatly differing lengths on the same layout. Discard the components containing an originally deficient site of F, counting degrees with B. This costs only \(o(p)\) in total.

## 4. Exterior labels

At this scale make a bipartite incidence relation between the remaining components and the B sites they see. In a matching use the old prefix and in the component any passage to its prescribed matched neighbor. These are private proper rungs with distinct tips on each rail. Each costs at least \(\ell_i\ge ct\). Hence [the matching bound](guided_activations.md#a-matching-at-one-price-scale) gives matching size \(O(p/\sqrt t)\). Use a maximal matching. Discard its components at this same cost and retain its B sites as labels. Every remaining component sees only those B labels. Together with \(Q_t\), let the label set be \(Z_t\), so \(|Z_t|=O(p t^{-1/10})\). These further discards are summable over the scales.

In each remaining \(V_i\) keep every incidence, restoring its joint r, and fold the \(Z_t\) ends to a single vertex z. Use no incident edges at r other than those to \(V_i\). A duplicate produces a path of price two between distinct labels. Any new simple dyadic opens at two distinct labels, since using just one old label gives a physical dyadic. All these failures give genuine paths with private interiors off \(Z_t\). Such a path may use the joint r.

The total number of failures is \(o(p)\) **over all scales**, as follows. Use [the high-opening proof](high_arm_failures.md). Its connected open set is \(V_i\) with the part of the prefix and joint off A, and the assigned low rung ends at \(y_i\). A failure may use \(x_i\) internally only when that is the joint. Every used label in \(Z_t\) has a true incidence in the tested support. The prefix without \(x_i\) cannot destroy connectivity of the open set.

Here are the uniform bounds needed in this application.

* The hypothesis uses a single real guide at \(O(t)\) price and displacement. The following alternative rank bound uses the same data. In its ranking argument the assignment to any y has \(O(t)\) preimages by selecting starts separated by a sufficiently large constant times t and using the [four-repeat test](guided_activations.md#selecting-costly-alternatives-with-moving-scales). For locating an arbitrary price R in **rank coordinates**, suppose two listed starts \(x_i,x_j\) reaching the same y at prices at most R have \(j-i>C'(R+t)\). Assume the indices are sorted by their \(x_i\). In the middle select three ranks at separations larger than \(10C t\), where C bounds the guide prices and displacements in units of t. Keep all three farther than \(2R+10Ct\) from both extreme ranks. Distinct integer positions give these separations on A as well. The three different guides must all end at y by inversion against the two bounding rungs, impossible. Thus one may take as a fixed rank center any start of smallest available price to that y. Other labels are located as in the original proof. This gives (3) there. For (4) there, **including the other A sites** in its Section 3, the proof uses the stronger [unconditional matching estimate](guided_activations.md#a-matching-at-one-price-scale), which has no bracketing requirement.
* In the group count there set \(\epsilon=t^{-1/25}\). The projection costs \(O(|Z_t|\log(2t))\) at prices below \(t^{40}\). At and above that threshold, the dense bill is \(O(|Z_t|/\epsilon)\), and the sparse selection bill is \(O(\epsilon p)\) since \(t+1\le\epsilon D\) on those scales D. The other losses are bounded by
\[
       O\left(\sum_{D\ge t^{40},\ D\text{ dyadic}}
                    ptD^{-1/8}+\epsilon^{-1}pt^2D^{-1/4}\right)
\]
and \(O(|Z_t|)\). Thus the whole price bill is \(O(p t^{-1/25})\) even with the original weaker matching exponent. This sums to \(o(p)\) since \(t>S/2\) is dyadic. This step does not multiply the total sparse-label count by the logarithm of p.

## 5. The successful pieces

In any successful fold z has degree at most two. Otherwise r would be the only possible deficiency. If a leaf, prune it, allowing its neighbor to become bivalent. Since all vertices of \(V_i\) originally have full stars in the fold, this contradicts the strict one-defect comparison. The fold omits other A sites, so its order fits.

Keep just the specified final edge of the original path at z. With that edge restored to its true \(y_i\), this gives a real connected graph from r to \(y_i\) with at most three low sites, namely those two and possibly the neighbor at the one deleted incidence. Its minimum is \(\ell_i-h_i\ge(c-\alpha)t\), and its maximum \(M_i\) is reachable with the old prefix. All these prefixes and pieces are private off B by Section 3.

For any fixed large K, if \(M_i\ge Kt\), use [the moving-scale selection](guided_activations.md#selecting-costly-alternatives-with-moving-scales). The short choice is the old final rung, the alternative uses the old prefix to r and the new maximum. The old guide at distance \(O(t)\) works, and each record accounts for its distinct \(x_i\). The bound for this whole part is \(O(p/K)\), independent of K apart from the displayed denominator.

With \(M_i<Kt\), apply [the signed theorem](general_signed_distance.md) with tolerance \(ac/(8K)\) to the actual graph from r. Its interval, after adding the prefix, still has upper endpoint minus twice lower at least \(ac t/2\) for sufficiently large t, by the choice of \(\alpha\) and the three-site count. Use [the bounded ratio count](guided_activations.md#intervals-at-bounded-ratio) at this scale with the old short tips. Two of these independent intervals too close in both rail coordinates close with the two rail segments to a dyadic cycle. Thus this part costs \(O(p/t)\) per scale and \(o(p)\) altogether.

Take K arbitrarily large after the original linear subfamily and constants have been fixed. The remaining count \(O(p/K)+o(p)\) contradicts that subfamily. This proves the rank estimate.

The proof uses only actual alternative rungs in the length tests. An arbitrary weighted label at the last vertex, or a collection with disjointness proved separately at each price scale only, would not justify the moving-scale installation.
