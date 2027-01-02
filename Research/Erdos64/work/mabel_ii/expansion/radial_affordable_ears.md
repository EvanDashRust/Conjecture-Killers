# Short marked returns on a cheap terminal route and the cost of repairing two sites

2 January 2027 UTC. We use the [affordable rigid opening](radial_affordable_rigid.md) only in §5. The first step is a finite statement on a 3-connected graph. It controls a packing on a marked route without assuming that arbitrary paths can be covered by **short** cycles in the whole graph. A failure produces two specific deleted sites in a smaller 2-connected subgraph. The [puncture accounting](radial_moving_hubs.md) can charge many such alternatives simultaneously.

## 1. Statement on the unweighted skeleton

Let T be simple and 3-connected with distinguished edge e between u,v. Mark some other edges. Assume every simple u,v path in \(T-e\) through cost U has fewer than k marked edges, for integers \(k\ge2,\ U\ge1\). Let P be such a route with \(m\le U/20\) edges. A marked ear is a simple path in \(T-e\) with different P tips, otherwise off P, containing a marked edge, with a chord required to be outside P. Start with any packing of N **vertex-disjoint** marked ears of prices at most t, including disjointness of tips. Use positive integers \(t,l\), and put
\[
               Z=2l+20kt+10,\qquad
               \Lambda=\lfloor U/(100 Z^3)\rfloor,\qquad
                              \Lambda\ge10 Z .
\]
There are pairwise vertex-disjoint 2-connected subgraphs \(H_i\subseteq T-e\), each with at most Z edges, and pairs \(Y_i=\{a_i,b_i\}\subset V(H_i)\), such that
\[
      \boxed{\displaystyle
          N\ll \big(k^3(m/l+k)+Z\,\#\{H_i\}\big)\ln(2m).}                \tag{1}
\]
For each i, two vertices of \(H_i-Y_i\) have distance **greater than \(\Lambda\) in the whole \(T-Y_i\)**. For either one of the deleted pair, there are two of its actual \(H_i\) neighbors still present at distance greater than \(\Lambda-2Z\) there. This does not mean that distance is already large when just one of those sites is deleted.

## 2. A short 2-connected part with many marked ears

Bisect any consecutive cell of P at a cut between two vertices. Take two subintervals of at most l sites, one in either half. Suppose at least \((12k+1)^2\) of the packed ears go between those two subintervals. Order by left tip. By the monotone subsequence bound some \(12k+1\) have strictly increasing or strictly decreasing right tips.

Join the left tips in their order by their P segment and the right tips analogously by their own P segment. Include the \(12k+1\) complete ears. This is a 2-connected actual subgraph H of at most Z edges. Indeed the first and last ears make a cycle with the two rail segments in either orientation, and each further ear joins two distinct points. It contains a simple path using all these ears. Cross them in succession, joining consecutive right tips after each odd crossing and consecutive left tips after each even crossing. The joining portions on each rail are disjoint by monotonicity. The open ears are private and miss both rails. Fix one marked edge from each ear on this path.

Suppose all pairs of sites still in H after deleting any two of its vertices were joined in T off those two vertices at cost at most \(\Lambda\). For each such deletion connect the surviving H vertices to one of them by chosen paths of that cost. Add all these paths to H in a single subgraph J of T. This costs at most
\[
                         |E(J)|\le Z+Z^3\Lambda\le U/20 .
\]
The H sites are now inseparable by at most two losses in J. Only the case of two actual H vertices removed needs the new paths. Otherwise the old H itself still connects all its surviving sites. The new paths need not avoid one another.

Reduce J to a 3-connected graph retaining H as in [the torso argument](expander_cut_torso.md#3-an-actual-price-cap-inside-one-block). For clarity, at a cutvertex first discard the components away from H. At a separating pair in a remaining 2-connected graph, retain the side containing the surviving H sites, including both vertices of the separating pair. Suppress an omitted component to a single edge between those vertices when needed, using a real bypass through that component. Subsequent inseparability follows by projection, and no H edge has been replaced. There remain at least four vertices throughout. On undoing the steps every simple cycle lifts to one simple cycle in J, with its selected H edges intact.

## 3. Paying for the marked path or producing the deletion

Use the [ten-cycle path cover](expander_cut_torso.md#3-an-actual-price-cap-inside-one-block) in this 3-connected graph. Each selected path edge is covered at least four times. One cycle therefore uses at least \(4(12k+1)/10\) of the fixed marked edges. Its lift C has length at most \(|E(J)|\le U/20\).

* If C contains e, opening it gives the prohibited terminal path.
* With at least two C visits on P use the first and last in P order and the better of the two C arcs between them. The fixed P flanks are disjoint from the open arc. At least half the indicated marks survive.
* With just one C visit on P, use it as one contact. Choose a marked ear whose designated edge was retained and neither of whose P ends is that contact. Approach C along this ear up to first hit. With no C visit on P do this from two different such ears. The two approaches are disjoint, with distinct contacts at both ends, since the packed ears including tips are disjoint. Neither approach uses P internally. Join the two P tips by the approaches and the more heavily marked C arc, preserving the two P flanks. The result is again one simple terminal path.

All these terminal paths cost at most \(m+2t+|E(J)|<U\), yet use at least k marked edges. Thus in §2 some pair of deletions from H has the stated failure. Take two surviving H sites that witness it. They belong to different components of H after those deletions since \(\Lambda\ge10Z\). Each of those components has a neighbor of both deleted sites, by 2-connectivity of H. This proves the promised neighbor-to-neighbor bound.

## 4. Counting the packing

Recursively bisect the ordered P sites by rank into consecutive halves. Assign each packed ear to the cell at which its tips are first separated. At any one depth fewer than k cells receive ears. Otherwise take one per cell in k of them and make the disjoint substitutions on P. This would give a single terminal path of cost at most \(m+kt\le U\) with at least k marks.

In each used cell subdivide each half into consecutive bins of l sites allowing one last smaller bin. Order both halves in the original P direction. The number of occupied bin pairs is \(O(k)\) times the number of bins. Indeed there cannot be a sequence of \(2k+1\) pairs strictly increasing in both coordinates. Taking one packed ear in each, traverse them in increasing order, starting at the first left tip, alternating the right- and left-rail intervals, and exiting at the final right tip. The original exterior before and after these tips is disjoint from the traversal. Its total price is at most \(m+(2k+1)t\le U\), impossible. Group the occupied pairs by longest strictly increasing chain ending there. Each group has at most the summed bin counts, since in increasing first coordinate the second-coordinate ranges are weakly decreasing, or equivalently the differences of bin indices are all distinct. This proves the bound.

All pairs receiving fewer than \((12k+1)^2\) records therefore cost \(O(k^3(m/l+k))\) per depth. Among the other bin pairs at that depth take a maximal matching using each bin at most once. The selected pairs meet every remaining such pair in a bin. Each matched bin accounts for at most l original records by disjointness of tips. For each selected pair take the subgraph of §2 and its deletion certificate from §3. They are disjoint **within this depth**, since the bins are disjoint, and the packed ears are private off P. Take just the depth with the most selected pairs, paying a factor \(O(\ln(2m))\). This proves (1) with that one disjoint family.

## 5. Actual returns on the exposed skeleton

Apply this in [an affordable rigid occurrence](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge). Mark each nonbare link other than the terminal marker. Use \(U=\lfloor D/(4R)\rfloor\) in the notation there. The exhibited route has \(m\in[Q/200,Q]\), so \(m=o(U)\) at a fixed \(\epsilon>0\). Take \(t=n^{o(1)}\) and \(l=\lceil D^\rho\rceil\) with \(0<\rho<1/5\). Then
\[
             Z=D^{\rho+o(1)},\qquad
             \Lambda=D^{1-3\rho-o(1)}\ge10Z .
\]
For each of the selected \(H_i\) lift every link at its true minimum. This gives connected, pairwise disjoint physical subgraphs \(A_i\subseteq X\) with at most ZR edges. Their sites include \(a_i,b_i\). No marker is part of an \(H_i\).

For either deletion site, take the two actual H edges from it to the different components of \(H_i-Y_i\) in §3. Take their physical lifts and retain the first ordinary neighbor on each. Here this means the actual adjacent site in X and can be the other end of a bare edge. These two neighbors are connected in \(X-Y_i\). The remaining portions of the two lifts connect to surviving logical ends. These ends are connected in \(T-Y_i\) by 3-connectivity, and every surviving link can be expanded avoiding \(Y_i\), using the real exterior bypass of the occurrence if the marker is needed. But their X distance **after the deletion** exceeds
\[
                              \Lambda-2Z-2R.                    \tag{2}
\]
Indeed joining to a putative shorter path would give a walk between the logical ends in the physical deletion. After erasing loops, successive distinct T visits project entirely onto ordinary links or the marker, never increasing length or visiting a deleted site. This contradicts §3. The projection needs no upper bound on the exterior bypass cost.

Thus the price in (2) concerns a genuine moving deletion of at most two vertices. See [the simultaneous charge](radial_moving_hubs.md) for the resulting volume bounds, including many distinct private occurrences of the same obstruction.

## Finite controls

Run [the reproducible checks](radial_affordable_check.py) with Python and NetworkX. The [receipt](radial_affordable_check.txt) covers signed step sums, aligned margins, marked bin orders, zigzag simplicity, projection rank, two-site repair and moving deletion balls. These controls test the indicated finite steps and do not establish the asymptotic assertions.
