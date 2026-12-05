# Long private components on one geodesic

Let H be a globally least-order generalized narrow block as in [LeastDetourBlock.md](LeastDetourBlock.md). Let P be an s–t geodesic with vertices labeled 0 through d in physical order. Consider exterior components C with exactly two distinct feet i,j on P, and assume their two feet are disjoint across the family under consideration. No other edges from C to the rest of H may be lost: using components of H−V(P) enforces this requirement. Put g=j−i with i<j, S the simple i–j path lengths in the graph M on C plus its feet that uses only edges internal to C and between C and its feet, and D the smallest power of two at least max(4,d). Fix the integer window

    G₀=max(3,floor(D/2)+1) ≤ g ≤ G=min(d,2D−d−3).

If G<G₀ the conclusion has empty scope. Otherwise each such component satisfies

    D ∈ S,       and       {D−1,D−2} intersects S.

Moreover the intervals of its feet form a nested family and any two successive widths differ by at least three. There are at most 1+floor((G−G₀)/3) of them. In particular no more than d/3+2 physical sites are their feet. The count is independent of maximum degree.

**The physical length window.** Every member l of S is at least g by geodesicity. Replacing just [i,j] in P gives a simple s–t path of length d−g+l. By narrowness its length is ≤2d, so l≤d+g. The displayed range therefore places all lengths in S, S+1 and S+2 strictly between D/2 and 2D. Their only possible dyadic is D.

**Unshifted comparison.** Fuse i,j in M. The feet have neither an edge in M nor a common neighbor (g≥3). All interior degrees ≥3 survive and the merged vertex has at least two neighbors. Add a fresh triangle at that vertex. Without a dyadic in the fused graph this is a smaller generalized narrow graph with the two new vertices as ports: every simple path between them is contained in their triangle and their distance and maximum are 1 and 2. Its order is |C|+3. Thus there is a dyadic in the fusion, and splitting its merged site gives a simple physical path in S of that length (any cycle surviving whole in M was already forbidden).

**Shifted comparison.** Strip each foot of degree one in M, transferring its port designation to its unique neighbor; write t₀ for the number of removed leaf edges. The new ports have degree at least two and the other vertices have degree at least three. The transferred ports are distinct, as g≥3 rules out two leaves with a shared neighbor. The new spectrum is S−t₀.  
* For t₀=0 add the joining edge at the two nonadjacent ports. All degrees are now ≥3. A triangle glued at either port would give a smaller narrow graph in the absence of a dyadic, so S+1 contains a dyadic. The order with this triangle is |C|+4.
* For t₀=1 add a joining path of two edges and glue a fresh triangle at its midpoint. The cap forces a dyadic in (S−1)+2=S+1, with total order |C|+4.
* For t₀=2 take a fresh triangle, join one of its corners to each of the two ports using different corners, and glue a second fresh triangle at the unused corner. Every nonlocal simple cycle uses one core passage and three or four cap edges. This forces a dyadic in (S−2)+{3,4}=S+{1,2}. The total order is |C|+5.

The constructed graphs are simple. The only new cycles away from the core and its return routes are triangles. All the comparisons have order strictly below |H| because P contributes d+1 vertices outside C and a nonempty window requires d≥5 (d≤4 gives G<G₀). Equivalently one can assume |C|+5<|H| directly for such cap arguments. The smaller-order contradiction uses minimality among generalized narrow blocks with any designated ports and any terminal distance.

**Why the count follows.** Any two intervals in this window overlap because their widths exceed D/2≥d/2. A strict crossing i<j<k<l would give a simple terminal path taking the length-D arm from i to k, moving backward along P to j, taking the other length-D arm to l, and following P on to t. Its length is 2D+i+(k−j)+(d−l)>2d. The arms belong to different components, and the three used pieces of P are disjoint. Thus the intervals nest. Their successive widths already differ by at least two. If the difference were two, the two left feet would be consecutive and so would the two right feet. Those two ordinary edges and the two arms form a single simple cycle. If either arm has option D−2 use it together with D on the other; otherwise use D−1 on both. The cycle length is 2D. This forbids the two-unit width difference and gives the count.

**A previous-scale variant.** The cap proof works with any power R≥4 in place of D whenever g≥3, R/2<g and d+g+2<2R, subject to the same strict size comparisons. Suppose all feet under consideration lie in a subinterval [u,v] of P with u+d−v≥2(d−R). For a nonnested pair with distinct feet a<b<c<e, the two R-length arms can be traversed with a terminal path of length 2R+a+(c−b)+(d−e). For disjoint arms the middle P segment is traversed forward; for crossing arms the same segment is traversed backward. This exceeds 2d by the subinterval condition. Thus these intervals also nest and their widths again differ by at least three. Taking R as the previous power of two is useful when d is just above that power and the next-power window contains few widths.

**Across all widths.** Any nested family of p such disjoint-foot components, now allowing widths anywhere from 1 to d, leaves at least d/9−6 of the d+1 sites unused. The bound is trivial for d≤54. Otherwise let R be the greatest dyadic ≤d and e=d−R. Consider the two integer bands

    R/2<g≤2R−d−3,              R<g≤min(d,4R−d−3).

In either band no two widths from the nested family can differ by two. Indeed in that case the adjacent connectors and the two options at the corresponding scale give a simple dyadic cycle. This step needs no location guard since nesting is given. The first band has at least max(0,R/2−e−3) sites and the second at least e−1. They are disjoint and their total size is at least max(R/2,e)−4≥d/3−4.

Give each distinct nested width g two integer slots g−1,g in {0,…,d}. These slot pairs are disjoint since the widths decrease by at least two. Precisely d+1−2p slots are unassigned, equal in number to the unoccupied physical sites. In a band of B consecutive integers, its widths chosen by this nested family are spaced by at least three. They account for at most 2 ceil(B/3) slots, plus at most one slot from a width just above the band. Thus the band contributes at least B/3−7/3 unassigned slots. Summing the two bands proves the claim.

For a disjoint-foot matching of genuine components leaving U unmatched spine sites, form the graph on these components connecting two if they are not nested. Any vertex cover of size q leaves a nested collection, so U+2q≥d/9−6. The endpoints of a maximal matching in this auxiliary graph form a vertex cover. Hence there are at least (d/9−6−U)/4 independent pairs of components, where each pair of intervals is disjoint or crossing and permits traversing its two arms in a single simple terminal path. This counts separate two-component alternatives; compatibility of paths across different pairs has not been established.

This is a same-rail restriction on genuine complete two-foot components. It does not assume two disjoint geodesics. At the excluded top edge of the window the shifted cap may return 2D rather than D. For d≤D−2 the upper cutoff does not remove a width; for d=D−1 it omits g=d; for d=D it omits g=d−2,d−1,d. Shared feet and components hitting three or more distinct sites still require separate arguments.
