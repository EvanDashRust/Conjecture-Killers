# Short cycles through any two prescribed vertices or edges

31 December 2026 UTC. Here the adjustment is on a minimum pair of real paths with both required sites held. A shortest **single** path between them pays only for the portions of the two tracks without a stationary contact. This turns the new diameter bound into a cycle bound simultaneously at two marks. All prices are physical.

## 1. Result

Let G be a finite simple dyadic-free graph on \(n\le 2N\) sites, with N the one-defect order minimum, and z sites of degree below three. Delete any h vertices to obtain F. Choose **any two distinct marks**, each a vertex or an edge in F, lying together on some simple cycle. Let q be one plus the distance in F between their endpoint sets (a vertex represents itself). There is a simple cycle in F containing both of length
\[
                     O\big( z+(n^2(1+h+q))^{1/3}\big).          \tag{1}
\]
The case of two marks already forcing a short path between them is included. The other arc of that cycle need not be a shortest path under the prescription.

In particular if G is 2-connected with \(z=O(n^{1-\epsilon})\), and \(h=O(n^{1-\epsilon})\), there is a fixed \(\tau>0\) for which the shortest such cycle has length \(O(n^{1-\tau})\), uniformly on all remaining cycle-compatible pairs. Use [diameter under deletion](excursion_cover.md#1-statement). This also holds at the unrestricted minimum and the one-defect minimum by the corresponding [three-path result](polynomial_three_paths.md). At a cutvertex minimum only pairs which really lie on one cycle are considered. One may delete the same order of additional edges first and count their ends in z, using [the excursion estimate](excursion_cover.md) for q in that version. We give no claim of simultaneous prescription on three or more marks.

## 2. A coordinate for the two paths

Subdivide each marked edge once just for the flow calculation. Its new vertex is the corresponding mark. Work in the component containing the two resulting sites s,t. Put \(b\in\{0,1,2\}\) for the number of subdivisions. A physical simple cycle using the two marks in F corresponds exactly to a simple cycle through s,t with b additional edges. No assertion of dyadic exclusion in the subdivided graph is needed.

If s,t are adjacent then one real edge in F covers the two prescriptions. This edge belongs to a cycle. Deleting it adds at most two old low sites, and every residual length between its ends closes on it, so the [signed deletion estimate](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut) proves (1). The same applies to a marked endpoint of a marked edge. Otherwise take a pair of internally disjoint simple s,t paths of minimum total m in the subdivided graph, calling these the rails. Take also a shortest single s,t path Q in that graph. Its length is at most \(q+1\), by using nearest endpoints and the corresponding half-edges when needed. An original shortest path between closest endpoint sets does not use either prescribed edge.

Use [the minimum-flow coordinate](polynomial_three_paths.md#2-orienting-actual-windows) with two lanes. At s,t leave vertices unsplit, all other sites with input and output joined by a capacity-one arc of zero cost. All physical directed edges have cost one and capacity three. The two paths realize a minimum integral flow since the ends are not adjacent. Shortest residual potentials from a common zero-cost origin give a closed integer interval at each rail site, singleton at s,t, and an integer height at each other site. On a rail successive site intervals have gap one. The intervals on every edge have distance at most one. Contract unused unit levels as in that proof, and call the common height difference M. We use three resulting properties.

* Each unit of \([0,M]\) advances either one rail or both by a real edge. In particular \(M\le m\le2M\). A positive-length interval of one rail site consists of consecutive units on which **only the other rail** advances. All such positive-length intervals have disjoint interiors, including across the two different rails.
* An off-rail site has one height, and adjacent sites have intervals at distance at most one. Indeed an unused split arc makes its output value no larger than its input, so the input is valid for both directed edge inequalities.
* All but at most \(|E(Q)|\) of the unit levels belong to the positive-length intervals of rail vertices **visited by Q**. Traverse the intervals of Q in order, joining adjacent intervals by gap segments of length at most one. They cover \([0,M]\) and have integer endpoints. There is no requirement that Q follow the rails or increase monotonically.

Call these last positive-length intervals selected. They number at most \(q+2\). At most \(2(q+1)\) rail edges advance on units outside them.

## 3. Private moving segments

Put \(k=q+2\) and \(R=\lceil\sqrt{n/k}\rceil+2\). Drop selected intervals of length at most \(4R\). In each remaining interval \([a,b']\), whose stationary site we call y, choose one integer level
\[
           l\in[a+2,a+R+1],\qquad r\in[b'-R-1,b'-2]
\]
on each side with the fewest sites of that level. Here count only the moving rail and off-rail sites and view the moving rail's intervals strictly inside as singletons. The sum of the sizes of the chosen boundary levels is \(O(n/R)\), by disjointness of the candidate ranges and averaging. The trimmed portions and dropped intervals together cost \(O(kR)\) rail edges.

Keep the moving portion from l to r and all off-rail sites at heights in \([l,r]\), taking just the connected component containing the moving portion, with its induced edges. These graphs \(B_i\) are genuine physical graphs off both marks. The interval is strictly inside the stationary interval with at least two units to spare. Every available site at an interior retained height is either an off-rail singleton or on the moving rail there, except for y. Thus each \(B_i\) has distance
\[
                                d_i=r-l
\]
between its two designated sites, and interior sites cannot lose any edge except to y or to an originally deleted vertex. In fact an edge from a strict interior height has to reach an interval meeting \([l,r]\). The only other nonsingleton interval it can reach there is y. Different \(B_i\)'s are disjoint and miss every selected stationary site. Each meets the two rails exactly on the indicated moving portion. No subdividing site can occur there. The two old endpoints of a subdivided edge are at heights within one unit of that mark, or have intervals coming that close. The kept moving and off-rail sites all have singleton heights at distance at least two from either mark, so cannot be affected.

In a single subgraph of G take the disjoint \(B_i\)'s, restoring all their real incidences to the selected stationary sites and the h original deleted vertices as a common label set. The labels are disjoint from those components. Add no other sites or edges. The charge of low sites in the selected components *before* deleting the labels is at most \(z+O(n/R)\) by the boundary count. Interactions among labels need not be present in this subgraph. They are deleted before the actual terminal measurements.

## 4. Closing on the original marks

Write \(E_i\) for the maximum interval excess between the designated ends in \(B_i\). Use [the aggregated signed estimate](aggregated_signed_distances.md) with the common label set and one terminal problem per component. This gives
\[
                 \sum E_i\ge c\sum d_i
                         -O\left(z+n/R+((1+h+k)n^2)^{1/3}\right).
\]
No component is asked to use any part of the label set on the final cycle. Let \(F_0=m-\sum d_i\). We saw that \(F_0=O(kR)\). All the interior passages are independent on the two rails. Every simultaneous choice still gives two internally disjoint paths through the same interfaces, hence a single cycle **on restoring the original edges at the subdivided sites**. The signed excess of their summed intervals after adding the fixed cost \(F_0-b\) must be negative. Therefore
\[
          c\sum d_i\le O\left(kR+z+n/R+((1+h+k)n^2)^{1/3}\right).
\]
Since \(kR+n/R=O(\sqrt{nk}+k)\) and \(k\le n+3\), this proves (1) for the minimum cycle length \(m-b\).

Only two specified positions are held. Two individually short cycles at the separate marks would be insufficient. This is a written proof using the cited signed result, supported by [tests](check_two_prescriptions.txt) of the residual heights, stationary coverage, actual neighborhoods and cycle lifts.
