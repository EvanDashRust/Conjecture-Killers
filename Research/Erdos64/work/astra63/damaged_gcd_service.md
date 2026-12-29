# Congruence and power offers with missing bivalent arms

This is a physical version of the [marked distance method](paired_gcd.md#rigid-nodes-with-exceptional-links) and a damaged form of [large-gcd service](large_gcd_service.md). It is enough here to have *some* through route with the indicated offers. The maximizing hypothesis on a prescribed route is not carried through damaged links.

## Setting

Take a finite simple bare network B with poles s,t, either a single edge or 2-connected on adding the edge \(st\). Give every internal bivalent but d exceptions a full private decoration to one common apex z. It has positive incidence at both ends, is full at internal sites, and may be a single edge. Open interiors miss B and one another. The resulting graph is simple, dyadic-free and strictly below the [one-defect order minimum](terminal_comparison.md). An offer on a through route is a simple path of power length, allowing one and two, from a site of the route to z meeting the route only at its start. In the offers below the last portion is in one decoration. All possible simultaneous cycles asserted here are genuine.

The following statements use absolute constants and \(G_0=2000\).

1. If through lengths agree modulo \(g\ge G_0\), there is a through route of some length p with offers at all but
\[
                          110p/g+O(d+1)                          \tag{1}
\]
of its internal positions. Distinct offers are private off z except for a matching of conflicts, each pair in one unused parallel alternative. Exact lengths qualify with any such modulus.
2. If through lengths vary with difference gcd \(1\le g<G_0\) and there is at least one decorated bivalent, then either the terminal distance is \(O(d+1)\) or on some route there is an offer of power price c with \(2^{\nu_2(g)}\mid 2c\).

In a successful identification of actual exterior labels to z, a final edge determines its actual label on unfolding. The statements make no assumption on the size or on any signed price of a decoration.

## Selecting through routes

Use the [rooted reduced decomposition](clean_strands.md#decomposition-and-clean-pieces). All congruences are inherited by substitution. Call an occurrence dirty if it contains an exceptional bivalent strictly between its poles. A clean occurrence has no such site. Its decorated version keeps the true prescribed decorations of all its internal bivalents. A route of a clean occurrence can be extended to a whole terminal path, without using any of its internal edges elsewhere. In particular every off-route offer there which avoids its other pole when starting at a pole is usable in the whole network.

At a visited dirty occurrence let j be the number of exceptions first appearing there, at internal skeleton vertices or series joints. Let k be the number of dirty children. Make the following choices, giving each dirty child a chosen representative route recursively before choosing the parent route.

* At a series take all children in order. Group maximal consecutive strings of clean children into single clean networks, breaking also at every exceptional joint. There are at most \(1+j+k\) such networks. Each is a single edge or is 2-connected on adding its own pole edge, by the series decomposition. Its internal bivalents have all their decorations.
* At a parallel occurrence take a clean child whenever one is available, otherwise take any one child.
* At a rigid occurrence assign weights from the chosen representative routes of its dirty children and from maxima of its clean children. Maximize the weight of a passage in the opened skeleton, with the additional requirement of avoiding the dirty link if \(k=1\). Such avoidance is possible since removing two edges, that link and the marker, keeps the capped skeleton connected.

Use maximizing routes in all clean networks just specified, including each grouped clean string. Only occurrences reached by the actual selections are called visited. Decisions in discarded children set a weight for comparisons but require no disjointness in actual use.

In the **full tree** of dirty nodes, \(\sum j=d\), and every leaf has \(j\ge1\). Thus the branching nodes number at most d, and their child counts sum to at most \(2d\). Among the visited nodes a run with \(j=0,k=1\) has length at most two, since at its first nonseries node the dirty child is avoided, and there are no consecutive series nodes. Consequently the sum of \(1+j+k\) over visited dirty occurrences is \(O(d)\). At \(d=0\) just use the clean root.

## Large modulus

At a rigid occurrence use the [ordered bands](clean_strands.md#decomposition-and-clean-pieces). Every link internal to a band has weight at least \(g/2\) by the [interior-link identity](two_differences.md), including a dirty link. There are two seam links between successive bands, with distinct ends in each band. On the chosen simple passage each seam is crossed exactly once by parity. Let t count traversed internal links of bands, s the selected seam links of weight at least \(g/2\), and r the bands.

There are at most t bands with an internal link on the passage. For two consecutive bands without such a link, the passage visits just one vertex in each. Change to the other seam link between them by joining the two seam ends on either side using a simple internal path in the band. Both are nonempty because the contacts are distinct. The resulting passage is simple and takes at least \(g/2\) on each side. Thus maximality forces the original selected seam to cost at least g. The only exception is if this replacement would use a link excluded by the \(k=1\) rule. A single such link can interfere with at most two of the tested seams. All other child weights, even of dirty children, are realized at their own contacts independently.

It follows that \(r-1\le2t+s+2\), and the selected passage uses
\[
                       t+r+1\le3(t+s)+4
\]
links. The sum of \(t+s\) over visited dirty rigid nodes is at most \(2p/g+O(d)\). Each counted dirty link costs one of the k incidences already bounded. The counted clean links consume disjoint portions of the final passage of total length at most p, paying \(g/2\) each.

Thus the final passage comprises at most \(6p/g+O(d+1)\) clean pieces, counting the grouped series strings and the single clean choices at parallel nodes as well. These pieces are disjoint except possibly for common poles. Apply [the large-gcd service bound](large_gcd_service.md) to the maximizing passage within each one. The internal losses total at most \(100p/g\). Losing every junction costs at most the number of pieces. Their chosen offers miss both poles of the corresponding piece and have the stated privacy across all the pieces. This gives (1).

## Bounded modulus

Write \(q=2^{\nu_2(g)}\). When \(q\le2\), take a route through any decorated bivalent. Its decoration offers a power by the direct edge, common neighbor or endpoint identification. Assume \(q\ge4\) and no compatible power on any route. All offers then have price at most \(q/4\). In particular for \(q=4\) all decorated bivalents have a direct edge to z. No two have a path of length two or six in B. The [clean-strand theorem with exceptions](clean_strands.md) gives the required distance bound.

For \(8\le q<G_0\), every clean piece has constant length less than \(q^2/2\) and a passage with internal private offers of excess at least minus one, where excess means twice the number of offers minus the passage length. At even length at least four the excess is at least two. These are [the armed-slot conclusions](armed_slots.md), applied at \(q/4\), with the [one-incidence qualification and modulus-eight check](nonbare_path.md#what-a-varying-slot-must-offer). All the used spare offers are off some through route in the clean piece, hence in B. The even-length statement follows from strict positive excess and parity.

Any path of consecutive clean internal links in a single band has fewer than q links. Each length is a positive multiple of \(q/2\), so the concatenated excess on q such links would be at least \(2q\), exceeding the [internal path placement bound](armed_slots.md#two-placement-bounds) of \(q-3\). We use the particular clean passages carrying the offers, all of which have the exact link lengths. The offers use disjoint supports away from z and no skeleton vertices except internal positions of the expanded paths.

Two consecutive bands must contain an internal dirty link in one band or have a dirty link on their common seam. Otherwise join their seam contacts by clean internal paths as above. At least two internal links are used, for total length at least q and excess at least four. The two seam links cost at most two in excess loss. This gives a cycle of length at least q with positive excess, against the [cycle placement bound](armed_slots.md#two-placement-bounds). The comparison uses only the internal paths and the two actual seam links, without any traversal of a contracted shore.

Consequently the number r of bands is at most \(2k+1\), since a dirty link can account for at most two of these consecutive pairs. The through route has at most one internal path per band, split by at most k dirty edges in all. There are \(O_q(k+1)\) selected clean links at such a rigid node. This argument applies also to the passage avoiding a single dirty child. Series and parallel choices have already been accounted for. Thus there are \(O_q(d+1)\) clean pieces on the final route. Their lengths are bounded in terms of q alone. The terminal distance is \(O(d+1)\), since q is absolutely bounded.

Both statements use comparisons inside genuine clean subnetworks. Treating an exceptional site as if it had a decoration would not justify the estimates. The bounds are written deductions subject to the referenced inputs.
