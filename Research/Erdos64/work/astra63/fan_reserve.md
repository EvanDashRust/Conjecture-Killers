# A single reserve for edits confined to one fan arm

31 December 2026 UTC. The observation here is topological. A connection to a second arm between two groups of edits resolves the exceptional orientation for **one-arm** substitutions. No exchange of two independent sets of terminal prices is assumed.

## 1. Claim

Use a simple logical cycle C through the marker e and a three-fan to v outside C, as in [the fan test](three_rail_diameter.md). Denote the arms X,Y,Z in the direction from their distinct starts \(x_0,y_0,z_0\) on C to v. Let A be their union with C. Assume the actual ordinary slots below N with a simple dyadic-free expansion, omitting the marker. Suppose the total arm length t tends to infinity and \(|C|=o(t)\).

Take five ordered disjoint closed subintervals of the interior of X. On each allow a family of substitutions between its two ends. Every path used in that family must lie in that interval of X and designated **whole components off A**, including incident edges, meeting A only in the interval. The components designated for different intervals must be different. Additional incidences out of these components do not have to be used in the substitutions.

For each gap between intervals suppose there are two possible links between a strict X site in the gap and an internal Y site, with open interior off A. Use no component designated for the edits. At either gap the two options must use different open components, or one may be a direct edge. In particular disjoint private resources at many ordered X stations with a genuine X-to-Y crossing supply these links.

Then **one** of the five sets of substitutions lifts to a true terminal path, with a disjoint reserve giving a run of consecutive prices of length tending to infinity. All substituted paths on that interval can be used with every price in the same run, up to one fixed translation. The selection of interval and reserve can depend on the graph.

With only four groups of substitutions and one possible link per gap the conclusion still holds when all their open components including the link components have uniformly bounded slot maxima. In particular this covers wholly bare components.

## 2. Choosing a resource

Retain all vertices in A and all components off A having a contact at an open arm site. Mark C and v. Keep all incidences of unmarked sites and omit all edges between marks, in particular e. By the original 3-connectivity the three-neighbor condition holds for unmarked sets. Hence [marked slot loss](marked_slot_loss.md) at any fixed maximum price cutoff forces a slot of diverging maximum, since the order is at least \(t-O(1)\). Take its [consecutive run](cheap_consecutive_prices.md).

If on an arm, the slot itself suffices as the reserve. Otherwise use it on a path R between distinct A sites with at least one site internal to an arm, meeting A nowhere else. A direct edge qualifies. For a component off A with such an incidence, add a formal vertex adjacent to all its contacts. This is 2-connected by 3-connectivity of the original graph and connectivity of the open part. Open a cycle through the added site and the chosen slot, using the segment between consecutive contacts through that slot. From a specified open-arm contact not already an end reach a first interior hit and continue toward the slot. Thus no formal edge is used.

The reserve R can meet the open support of at most one group. Disregard that group if needed, and the groups containing either end of R, leaving at least two groups. Choose two of those groups, then an intermediate link missing the open support of R, possible by the two choices in a gap between them. For the bounded four-group variant the reserve misses all the designated components for large t. Write m for the link's X end and n for its Y end. Thus m is strictly between the early and late groups. A real reserve slot lying on an arm uses no component. The same arrangement works if the chosen slot itself is a direct extra edge.

## 3. Routes

Every listed route has two distinct ends on C, no other C site and no repeated site. Use the C arc containing e and then omit e. Intervals traversed backwards support every original substitution in reverse.

1. For a reserve slot on an arm use X with a spare arm, including the slot. No chosen group meets either end of the slot.
2. If R joins two sites on one arm, including its own C start or v, shortcut that arm by R. Use it with X if it is Y or Z. For X endpoints \(a<b\), this works with a spare arm whenever one group lies outside \([a,b]\). In the remaining case both groups are strictly inside it. Go from \(x_0\) to a, along R to b, **backwards on X from b to m**, then via the link to n and along Y to \(y_0\). The X parts are disjoint and the late group is kept.
3. When R joins two different open arms, if they are Y,Z use a prefix on one, R, the suffix of the other to v, and X in reverse. If they are X and one spare, use both prefixes if the X endpoint lies at or after m, retaining the early group. Otherwise use the spare prefix, R, the X suffix and the other spare in reverse, retaining the late group.
4. If R joins X to \(c\in C-\{x_0\}\), retain the early group by the X prefix to R whenever that end is at or after m. Otherwise use R from c and the X suffix to v, returning by a spare whose C start differs from c.
5. If R joins Y or Z to a C site different from \(x_0\), use R from that site, the relevant suffix and X reversed. To handle R from \(x_0\) to Y, use R from \(x_0\), the Y part to n (possibly trivial), the link to m, the X suffix and Z reversed. For R from \(x_0\) to Z use R from \(x_0\), the Z suffix to v, X backwards to m, the link to n and the Y prefix to \(y_0\). Both routes retain the late group.

This proves the claim. A list of previously ordered separated substitution boxes carrying total weight \(\Omega(N')\) and individual weights \(o(N')\) gives the five groups by taking successive positive fractions of the weight and leaving positive fractions in the gaps, provided the indicated private pivot opportunities are available there. The number \(N'\) need not be comparable with t. There is no claim that a simultaneous choice on Y is preserved.

The [finite control](check_fan_reserve.py) and [receipt](check_fan_reserve.txt) check simplicity, C ends and retention of a complete group in 7,020 abstract ear-and-pivot layouts. They do not test the existence of the reserve or any comparison theorem.
