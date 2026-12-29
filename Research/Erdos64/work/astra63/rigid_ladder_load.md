# A quadratic bound for a chord matching in a rigid opening

29 December 2026 UTC. A finite result. This strengthens the unrestricted-price large-scale conclusion of [the heavy matching argument](heavy_slot_quotient.md) on a rigid opening. In particular the new bound does **not** depend on the physical circumference, a maximum degree, a comparison between activation and true prices or any assumption about W on smaller bodies.

## Graph statement

Let \(R\) be a finite simple 3-connected graph with a marked edge st. Write \(G=R-st\). On an actual simple cycle C of G take a matching T of chords, actual single edges in G. Suppose each simple cycle of G contains at most A of these edges. Also suppose that each simple s,t path of G **of the following form** contains at most A:

* two disjoint approaches from s,t to C up to their first hits, possibly trivial, followed between their hits by a simple route on C and edges of T.

If a positive edge metric is given and the length of every simple cycle in G is at most K in this metric, it suffices to assume the latter test with the **two approaches of length at most K each**. The intervening C edges used once then have aggregate cost at most K. There is no hypothesis on the price of the marker st and it is never used in a tested path or cycle.

Then, with an absolute constant,
\[
                                 |T|=O(A^2).                     \tag{1}
\]
The role of the s,t paths is important, since one absent edge can be needed to cross many successive two-vertex cuts. A qualification of this conclusion when there is no terminal test is proved below.

Assume T nonempty, so \(A\ge1\), and round up A. Use the [finite partition](finite_ladder_partition.md), losing \(O(A^2)\) already, to get \(O(A)\) ladders with **all** rail intervals disjoint. Each consists of two C intervals, X and Y, with ordered matching rungs between them. Give both rails the rank coordinates 1 through r of the rungs in this order, interpolated strictly between those sites. The ends are rung tips. A site lying on a rung is at an integer coordinate.

## Separation inside one ladder

Set \(B=A+10\). Discard ladders of fewer than \(100B\) rungs. Each remaining ladder is nested on C. Indeed if an outside portion of C joins a first to a last end, use that portion and a path along the rails which changes rails at every internal rung up to one parity omission. This is simple and gives more than A designated rungs on a single cycle.

We use the two outside portions of C, one joining the first ends, one the last. For \(a<b\) between 1 and r, the sites at or before a on the two rails together with their first-end outside portion form the left arc at a. The right arc at b is defined from the other end. The following observations concern true C-ears, including chords but never the edges of C themselves.

* No ear joins a left arc at a to a right arc at b if \(b-a\ge B\). Otherwise use the corresponding two outside subarcs and the central rail portions to change rails at all intervening rungs up to a parity omission. This gives a simple cycle through more than A rungs. One may take the two central ends at integer positions between a and b. Trivial outside subarcs are permitted.
* An ear touching either rail at coordinate \(x\in[B+1,r-B]\) therefore has its other end on one of these two rails and at distance less than B in coordinate. A connected component of \(G-V(C)\) touching such a site has **all** its contacts there, since any two distinct contacts give a proper C-ear. A direct chord obeys the same rule.

Take windows consisting of the two closed rail portions from rank \(t-10B\) to \(t+10B\) about an integer t, entirely in this central range. In each include all chords joining sites of these portions and the components off C touching them, keeping the component incidences only to these portions. Choose centers spaced by \(30B\) or more, making a maximal equally spaced list in each ladder. These local graphs are disjoint, by the second observation and disjointness of all the rail intervals. A through layout in a window means two vertex-disjoint paths between its first and last port pairs, in either pairing.

**Local assertion.** Either a through layout uses the center rung or there are sites u,v, one on each rail, both of coordinates in \([t-5,t+5]\), whose deletion separates the first and last pairs in the window. Separation always refers here to the surviving members of the two groups.

Here are the details, including the use of the three-edge criterion in a compressed graph. Protect every rung tip of the window. As long as some connected nonempty set disjoint from these protected sites has at most two different outside neighbors, delete it and, if there were two neighbors, add the edge joining them if absent. This preserves the paths between surviving sites after deleting any prescribed subset of other surviving vertices. Indeed every excursion into the removed set with distinct ends can be compressed to this edge, which can also be expanded along one fixed actual path. A simultaneous linkage in the smaller graph expands to a linkage since the edge occurs at most once. Keep all designated direct rungs unchanged, including whenever a parallel would have arisen. The two original rail paths still give disjoint tracks by compression, with all protected sites in the original order. More explicitly, if one track enters the removed set it must use both neighbors since its ends survive. The other track avoids them. The shortcut between two sites on the same track cannot be a designated rung. After all reductions every unprotected nonempty set has at least three different outside neighbors. Keep original coordinates at surviving track sites.

Take a state to be a pair of track sites whose removal separates the first from the last pairs. Include both extreme pairs. The two coordinates at a state differ by at most one. Otherwise a rung strictly between them connects a strict prefix of one track to a strict suffix of the other. Use a maximal coordinatewise increasing chain of states between the ends. If there is a state with coordinates in the interval of the local assertion it survives as a separating pair in the original window by the compression rule. Assume there is none. Then two successive states enclose the three ranks \(t-1,t,t+1\) strictly between them on both tracks, by their coordinate difference bound. Denote these two states by L and U.

The region between them consists of the two closed track portions and all components off the tracks whose contacts lie in those portions, including all direct edges on these sites. To see that
all strict interior sites retain their compressed neighbors, an off-track component cannot have contacts strictly across any state, by the defining separation. It has at least three contacts by the final unprotected-set condition since all protected sites lie on the two tracks. Likewise for a direct edge the contacts cannot lie strictly across a state. Each strict internal track site thus retains every incident edge, and each included off-track component retains all its contacts.

Add two marks between the members of the respective pairs L,U, using any existing edge at that pair as the mark. The resulting simple graph F is 3-connected. To prove this delete at most two vertices.

* Each surviving component must contain a surviving marked end. Otherwise it consists of strict internal vertices with their full compressed stars, and therefore must include a protected tip. To cut that tip off from both ends of its track requires both deletions on its own track. But its opposite tip lies in the closed portions and is still connected to the marked ends of the other track. Indeed a rung from a strict interior site cannot extend beyond either state.
* The two marks join each surviving end group. If there is a separation, both groups survive and one deletion lies on each track. They would give an intermediate state: any passage from the original first pair to the original last pair must meet L and U, and the part from a last hit of L to a next hit of U must run in the retained region. Excursions to the exterior would use L or U again. The intermediate pair is different from L and U since each group has a survivor. This contradicts the maximal chain.

The two marks and the center rung are three independent edges in F. Deleting all three leaves a connected graph, since the two tracks are still joined by a flanking rung and every other site lies in a component attached to these tracks. By [the three-edge criterion used for strips](indispensable_strip.md#nontrivial-pieces) there is a cycle through all three edges. Removing the marks gives the required through layout between L and U. Extend on the old tracks in the window, then restore all compressions. This proves the local assertion. No 3-connectivity statement was needed at any other compression stage.

## Returning the separators to the opening

A local separator u,v as above also separates the two C arcs remaining after their deletion in G. Otherwise
split a surviving connecting path at its visits to C. A proper C-ear would have opposite-side contacts. Those contacts must both lie in the window. For example a contact before the window, including one on the first-end outside portion of C, and a contact strictly to the right of the separator violate the left-to-right arc exclusion at \(a=t-10B,\ b=t-5\). The reflected argument applies at the other end. With both contacts in the window the ear was included there and connects the surviving first and last groups via the tracks, impossible.

Call such a window separating. All other windows have through layouts using a rung, and one global cycle can collect at least one rung from each of those. In a fresh window use either that through layout or the two caps at the outermost rungs. These are different pairings. Whatever the pairing of their four ends in the current exterior, at least one keeps a single simple cycle, and both use a rung. The disjoint windows and off-C support condition preserve all previous choices. Hence at most A windows are nonseparating.

At a separating pair u,v the two marker endpoints must survive and lie on opposite sides. Indeed \(R-\{u,v\}\) is connected but \(G-\{u,v\}\) has the two C arcs separated. Adding only st must reconnect it. All separating windows of one ladder give consistent sides for s,t, allowing a single exchange of their names. For example the component containing the left arc at an earlier separator is disjoint from any later pair, since that pair lies in the right arc. Thus the marker endpoint in that component stays connected to the left arc at every later separator.

If a ladder has two separating windows, use the first and last. Take shortest paths from s,t to C up to their first hits, each of length at most K in the metric case. Indeed \(R-st\) is 2-connected, since R minus any vertex is 2-connected, and so any two sites in the opening lie on a common cycle. The two approaches are disjoint. Up to their final hits they lie on opposite sides of each separating pair, and their hits lie respectively on the first left arc including its two cut sites and the last right arc including its two cut sites. These two closed arcs are disjoint.

Connect the two hits by C portions and a weave through rungs from after the first window center plus six to before the last center minus six. Use the left and right C arcs up to these ranks, each ending on one chosen rail. Switch rails at all intermediate rungs up to one parity omission. This is a genuine s,t path of the required form and uses at least \(30B-16>A\) rungs, impossible.

Thus at most one separating window survives on each ladder in the presence of the terminal test. There were \(O(A)\) ladders and at most A other windows. The spacing rule and the end margins leave at most \(O(B)\) rungs per window plus \(O(B)\) per ladder. This proves (1).

**Without the terminal test**, the same comparison confines most of any larger matching to long stretches between two actual s,t-separating pairs. More precisely, trim every ladder to between the first and last separating windows, deleting everything when fewer than two occur. Even trimming to six ranks after the first center and six before the last costs \(O(A^2)\) rungs in total. Each trimmed ladder independently offers the described s,t path. The ledger below strengthens this to a single simultaneous path.

## Several separated stretches on one terminal path

Use the pairs of all separating windows, including those on different ladders. In the opening each separates the two arcs obtained by cutting C at its sites. The pair sites of different windows are disjoint. No two pairs can interlace. Indeed a pair on either ladder is joined by the ladder track sites and a rung in its own window, entirely missing the other pair, whereas interlacing would require the two sites to be on opposite sides of that pair.

Orient each pair by the side containing s. The open C arcs on these sides are nested. To check this take two noninterlacing pairs. Their two arcs lying wholly outside one another cannot both be the s sides. The path from s to the first such arc missing its pair cannot visit the second pair which lies on the opposite side. It would therefore connect s to the t side at the second pair, a contradiction. The same applies if both are t sides. Thus the pairs are linearly ordered from s to t. After putting the first and last pairs at the ends, the two intervening C portions meet the pairs in this same order.

Between first and last pairs on a single trimmed ladder there can be no pair of another ladder in this order. Both intervening C portions are on that ladder's own rails. Thus choose one C portion from the first pair of the entire list to the last. On it, in disjoint ranges, replace the previous straight passage on each trimmed ladder by its full weave, choosing the end rail to be that same C portion on both sides. Neither the extra rung endpoints nor the portions of the opposite rail visited by a weave meet any other replacement or unchanged portion. Use the two shortest approaches and the end C arcs as in the single-ladder test. The terminal path now uses all but \(O(A^2)\) of T simultaneously, counting at most three missed rungs per trim. This conclusion does not require any terminal bound. It is a statement that either the total count is already \(O(A^2)\), or the indicated route exists.

## Unrestricted true prices

Take the [ordinary derivation and global parameter K of the minimum-price bound](section_prices.md). K is at least three and bounds every simple logical circuit's sum of **actual slot minima** across all openings. Use an arbitrary rigid opening G in it and an actual logical circuit C in G. On C take any matching T of chord slots of maximum at least J, for \(J\ge1\). Then
\[
              |T|= O\!\left((K/J+\log^2(2K))^2\right)           \tag{2}
\]
if the body at this opening is proper in the derivation, or if this is the root and it fails to offer \([l,2l+3]\). No test on smaller menus than the actual physical comparison is required. A sufficiently large J in (2) gives a sublinear bound even at the scale of K, namely \(J/\sqrt K\to\infty\). The two endpoints of each edge of a maximal such matching cover all these chords.

Here is the pricing. By [the polynomial bound](polynomial_minimum_prices.md) all proper slots have true maximum at most a fixed power of \(2K\). Equip the opening with actual minima as edge lengths. For any logical circuit the sum of minima is at most K. A marker path as in the graph statement, counting just the D class as T for now, has **outside its D-class uses** at most \(3K\) in minima, by the two shortest-approach test and the C lengths. In particular no other chord class is inserted when making this comparison.

Use one dyadic shell \(D\le p_e<2D\), \(D\ge J/2\), and **only the corresponding matching** in the graph statement. On a logical circuit, or on any terminal route of its displayed form with approaches of length at most K, let k be the number of those edges traversed. For \(D\) bounded the estimate \(k=O(K)\) on circuits follows by positivity, and for the complete matching (2) is already evident then by \(|C|\le K\). For larger D each counted slot has [margin](first_body_pressure.md#a-simultaneous-small-term-allowance)
\[
                          p_e-2d_e\ge\gamma p_e-(1+\gamma)
                                               \ge \gamma D/2,
\]
where \(d_e\) is its true minimum. On the independent sum of the k slots the [explicit interval loss](route_trim.md#an-explicit-interval-loss) gives an ordinary interval with upper endpoint minus twice lower at least
\[
                           k\gamma D/2 - O(D\log(2D)).
\]
Use the remaining slot minima. This costs at most \(3K\) more in the displayed excess. On a circuit its final value must be negative by physical dyadic exclusion. On a terminal route in a proper opening it is at most K because an actual external return of price at most K is available, disjoint from every passage: for the particular ordinary occurrence keep a logical circuit through its parent slot and use all other minima including its two flanks. In a root failing the indicated interval test the value is at most two.

Thus a common bound \(A=O(K/D+\log(2D))\) applies in (1). Summation over the \(O(\log(2K))\) possible shells gives (2), in fact
\[
                         |T|=O(K^2/J^2+\log^3(2K)).
\]
The argument includes every price scale even when successive visits on C approach very disparate prices.

There is also a conclusion on an arbitrary root without a failure test. Use \(A=O(K/J+\log^2(2K))\) as a common **circuit** bound on the whole matching by summing the individual k bounds on each fixed circuit. The simultaneous path above uses all but \(O(A^2)\) of the matching, with nonmatching cost at most \(3K\) at minima. It can also traverse any chosen subfamily of its trimmed ladder rungs up to one parity omission per ladder, and no other matched rungs in the weave. Each approach to C meets the cycle only at its end, so no chord is used on it. In particular one can test the terminal menu at any one shell without paying the minima of omitted rungs from other classes.

All the statements are written bounds. A large matching of very costly true slots is excluded relative to K under the stated comparisons. An unbounded number of edges at the sites covering that matching, and the relation between K and the maximum logical circumference M, are separate issues.

The [controls](check_rigid_ladder_load.py) and [receipt](check_rigid_ladder_load.txt) test the two-connector comparison, ordered separator placement and local layouts. With only three ranks, two adjacent boundary marks need not leave a flanking rung inside. The control deliberately finds an exception in that regime. The proof requires strictly interior flanking rungs and uses a much wider margin. The checks do not certify the general written argument.
