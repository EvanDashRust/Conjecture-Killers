# Disjoint returns on a maximizing pair of tracks

A [maximizing route with bounded mean cost after one exemption](maximizing_routes.md#what-failure-of-2-provides) may be very short compared with the total order of its environment. The following count is intrinsic to the route. It does not use an upper bound on how many vertices are hidden inside a return.

## A prefix test for an individual return

In a dyadic-free graph take a longest path between two fixed distinct ends, or two disjoint tracks of maximum total length matching one specified pair of start sites to a specified pair of finish sites in either pairing. For the latter convention allow a shared start/finish site by forcing the trivial track there. Write M for any upper bound on the total number of sites. Exclude the endpoints as tips. Consider a family of supports, pairwise vertex-disjoint including all tips, each meeting these paths just in two distinct tips. Within a support let A be any nonempty menu of prices of simple passages between its own tips with interiors off both paths. Require \(\min A\ge2\).

A **record** is an integer r with
\[
         2|A\cap[1,r]|-r>2|A\cap[1,u]|-u
                     \quad(0\le u<r,\ u\text{ integral}).
\]
In particular r is a price. The number of supports offering some record in \([L,M]\), for \(L\ge4\), is
\[
               O\left(M L^{-2/9}\log^{14/3}(2L)\right).            \tag{1}
\]
This includes records arbitrarily far below the actual maximum. For menus of maximum at most M, a menu with a whole interval \([a,b]\) and \(b-2a\ge L\) offers such a record by the first running maximum up to b. So does a menu with \(2|A|-\max A\ge L\).

### Order comparisons

For two nontrivial tracks put the first in forward order and the second in reverse, joined by one formal edge at the finishes. Every lengthening comparison below preserves the two global starts and keeps the formal edge exactly once. Opening it gives a better pair of tracks. If one track is trivial, exclude its site from the other path's comparisons. At most one record can involve that site. The statement already excludes endpoints. For a single path use its own linear order.

Choose one qualifying record per support and classify it by dyadic \(D\le r<2D\). The truncated menu has a consecutive pair of prices. Indeed it fills strictly more than half of \([1,r]\). With price one absent this is impossible for an independent set of consecutive integer positions. It also fills strictly more than half in every suffix ending at r by the record property.

Cut each path separately into \(D/128\)-site bins, with a possibly shorter last bin. Take \(D\ge128\), absorbing smaller initial scales in the constant by disjointness. There are \(O(M/D)\) bins because \(D\le M\). No selected pair has both tips in one bin, by replacing its short subpath by a price r. On two given bins the tip orders must reverse. Otherwise in formal path order the tips of two supports occur as \(a,b,c,d\) with ears \(ac,bd\). Follow the prefix to a, the first ear, the reversed segment back from c to b, the second ear and the suffix from d. This keeps all but two within-bin gaps. They cannot include the formal edge. The gain is positive.

Call a bin pair heavy when at least four supports join it. The heavy simple graph has no interlacing pair of edges in the bin order. Otherwise take two supports from each pair. Opposite orders give the pairing \(16,25,38,47\) of the eight tips in order. The [four-ear path](fan_scales.md#separating-close-tips) follows \(1,6,7,4,5,2,3,8\) between the old prefix and suffix. The only omitted portions are the gaps \(12,34,56,78\), all within bins. Again the formal edge is retained and the gain is positive. Thus there are \(O(M/D)\) heavy bin pairs by outerplanarity.

### Costs and physical cycles

For a light bin pair keep just one support. This loses at most a factor three. The simple graph of the retained pairs has physical bin intervals and private consecutive-price options, all bounded by \(2D\). The [adjustable projection bound](adjustable_projection.md) gives \(O(M D^{-2/9}\log^{14/3}(2D))\) light supports. Its cycle tests only use physical bin arcs. No marked or formal edge is used for closing.

For one heavy pair put its two bins in the opposite orientations in which the successive tips agree. Set the position of a support equal to the sum of its two within-bin tip coordinates. These positions are distinct and span fewer than D integers. For two supports the difference of positions is exactly the sum of distances along the two bins. Those two actual paths and the two passages form a simple cycle. Thus [the one-scale count](rail_tail.md#how-many-at-one-scale) applies in **physical** price units with \(K=1\), using the chosen records as maxima. Positive sums are at least four. There are \(O(\log(2D))\) supports per heavy pair, regardless of the real orders hidden behind either bin. Summing both bounds over the dyadic scales proves (1).

It would be wrong to apply the claimed order bound to every unbounded inter-track price in an arbitrary graph without a price cap. A long transversal need not by itself increase a two-track optimum. Our application supplies the cap by compatibility in a rigid skeleton.

## Actual slots facing the chosen route

Use a simple rigid skeleton from [the physical pole decomposition](general_pole_geometry.md). Consider a maximizing route between the two ports. Keep either

* its full physical path, or
* its two tracks in the expanded remainder with the incoming marker e and one chosen nonbare slot g omitted. Here the route traverses g, and the choice of a continuing child is fixed inside g.

The tracks in the second case are maximum in total length between the designated endpoint pairs in either pairing. Otherwise reinsert g, in the orientation needed, to lengthen the route. Use \(M=m\) for the first case, with m the charged maximum, and \(M=\Delta+2\) in the second case, with \(\Delta\) the entire maximum advance including the two flanks. Both choices bound the number of sites under consideration. They are of order the skeleton route length at [a failure of the small-cost condition](maximizing_routes.md#what-failure-of-2-provides), using the second case at the exempted child when there is one.

Consider nontrivial slots not traversed, having both ends on these physical paths and no end among the excluded endpoints. Their menus are actual uncharged prices. In the two-track case set aside the at most one slot incompatible with e,g, by the [three-edge criterion](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Every other such slot has maximum at most M. It can occur on a route, or on a through pair, and all the outward and inward segment lengths are nonnegative. If the slot includes a direct edge one may discard price one before using the count. This costs at most two in prefix surplus. The other prices meet the two-tip condition even when the slot uses an identification at a skeleton endpoint.

Fix A and \(\tau\) of [the route theorem](maximizing_routes.md). Call a body controlled if **all nodes of its entire decomposition** admit the maximizing choice satisfying (2) there. Suppose all children in each of the slots being tested are controlled. As the maximum of such a slot grows, its available menus have diverging record maxima. Indeed for all sufficiently large child maxima the individual charged sets contain full intervals with excess a fixed positive fraction of their maximum. For the remaining children the bounded-price calculation gives excess at least their number minus a constant, allowing a fixed-price choice for boundedly many small terms. The slot shift is at most one. Thus the total excess in the actual interval diverges. In particular discarding price one is harmless, by trimming that endpoint if needed.

It follows that given any \(\delta>0\) we may choose a fixed threshold W, depending on A and the standing inputs, so that all such slots of price above W have an endpoint transversal of at most
\[
                              \delta M+O(1)                        \tag{2}
\]
sites. Take a maximal matching on their skeleton ends and keep both ends. Distinct slots of the matching have disjoint physical interiors, so (1) applies, taking L large enough before choosing W. The \(O(1)\) allows the omitted endpoints and incompatible slot. Reuse of a vertex of arbitrarily high degree does not multiply its charge. Even if a skeleton vertex is also a child port it is the **same physical vertex** in this transversal.

There is a second deterministic count for these slots, independent of (1). Among slots actually traversed, the total of all price maxima outside the exempted child is at most the path or advance budget, with the specified joining charges. In particular only \(O(M/W)\) whole traversed slots **other than g** can have price above W. No assertion is made that the entire untraversed graph is covered by (2).

### A terminal obstruction inside a return

In an arbitrary sequence, if a positive fraction of M disjoint off-route slots have maximum tending uniformly to infinity, then, after retaining a positive fraction, their prefix surpluses are bounded above by a fixed constant at **every** prefix. To see this choose L sufficiently large to discard the errors in (1), including the at most one incompatible slot. A retained menu after removal of price one has no record above L and has maximum at most M, so its running surplus cannot exceed L. Restoring price one costs at most two. This excludes wide intervals of arbitrarily large positive excess anywhere in those menus. It is stronger than a low count at just the true maximum.

For each fixed A the retained slots must contain a child failing control, once the slot maximum is sufficiently large. In fact the minimum possible largest order of such a failing child tends to infinity. Otherwise all failing children have bounded orders along a subsequence, so they too can be included in the bounded calculation together with the small controlled pieces. This still gives a diverging record. Thus each such slot carries its own descendant violating the maximizing-route condition. The violating node can be deep and the argument gives no fixed lower ratio between its cost and that of the original route.

At a **lowest** violation for a fixed A, all proper child bodies satisfy control, and (2) always applies. This is a statement at a particular fixed A. It gives no estimate uniform as A increases. In particular large portions with three or more exterior contacts, components lost behind one joint after cutting and the low-price returns still need to be handled.
