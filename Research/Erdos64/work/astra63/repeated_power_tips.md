# Bounded powers of bounded tip multiplicity still leave a linear uncovered set

29 December 2026 UTC. This extends [the matching result](power_matching_gap.md) to repeated tips of bounded multiplicity. The new point is that the complete three-rung inversions can be compressed to three effective prices at one coordinate, without losing any count in the two-image test.

## Statement

Use the same near-reserve cycles C of length m comparable with the circumference, and assume \(m\to\infty\). Use proper ears of lengths powers of two at most K. The open interiors are pairwise disjoint, each ear meets C just at its tips, and no edge is used twice. Each cycle site occurs as a tip at most H times. K,H are fixed arbitrary integers. Then at least \(\delta_{K,H}m\) sites of C occur as no tip, for some fixed \(\delta_{K,H}>0\) eventually.

We argue by contradiction with all but \(o(m)\) sites covered. In fact we will allow tight empirical powers instead of fixed K through the two-image calculation. Assume that the fraction of ears longer than K can be made arbitrarily small at a fixed sufficiently large K, uniformly on the sequence. Since the tip multiplicity is bounded and we have almost complete coverage, this is equivalent to making their number an arbitrarily small fraction of m. We show that all but \(o(m)\) sites must then be tips of just one ear. After discarding repeated-site incidences, the [tight matching conclusion](tight_power_matching.md) applies. For fixed K this is already impossible.

## The local relation

The [tightness of adjacent images](power_matching_gap.md#1-adjacent-images-are-tight) holds **for every choice of the two incident ears** except at \(o(m)\) pairs, for any growing displacement threshold. Here are the changes in that proof.

* On a hypothetical linear exceptional subfamily first restrict to bounded prices as in [the tight version](tight_power_matching.md#tightness-and-the-finite-patterns). This also preserves the bound on small spans. For the bin-pair estimate split the bounded-price ears into at most \(2H\) matchings by greedy coloring. Apply the estimate in each color independently, obtaining for all but an arbitrarily small fraction of contacts an earlier and a later auxiliary contact of **that color**, in the same bin pair at the required spacing.
* The two consecutive sites being tested can use different colors. Their two opposite bins are far apart whenever their chosen target separation diverges. Their adjacent source windows are disjoint, as are the opposite windows. Thus the two switches for this test use disjoint tips even across colors. In thinning to disjoint systems a bin is used in at most \(O_H(B)\) tests for bin length B by the tip bound. The rest of the two-connector count is unchanged.

In particular **all** partner coordinates at one typical site are mutually tight, by using an arbitrary choice at the next site. Use a uniform root and take the second origin at one indicated partner, given any fixed tie-breaking on the finite cycles. Its law has probability at most \(H/(m-o(m))\) at each site, so all the same tightness and coverage properties apply there. In the limit this gives two complete integer lines X and Y with a locally finite relation between them having finite power prices. Every site has at least one and at most H contacts. Indeed at every fixed offset on the first line the images are tight around the second origin, and conversely, by following adjacent sites a bounded number of times and using both choices at occupied sites. Every retained contact and all its incidences pass in finite coordinates by diagonal limits. There can be no two equal prices joining exactly the same two sites, since the two paths would give a dyadic, or duplicate a direct edge.

The law is stationary under shifting the first origin with its indicated second origin. All fixed finite patterns recur almost surely, and no nonconstant straight through replacement or physical dyadic is allowed, by [the limit proof](power_matching_gap.md#2-the-limiting-permutation). These assertions allow all incidences of the repeated tips in the pattern. Open interiors are private, and we assert a substitution only when the needed paths do not conflict at tips.

## Inversion triples with possible extra incidences

Call a rung \((i,y,a)\) when its X site is i, its Y site is y and its price is a. Just as in [the orientation test](power_matching_gap.md#3-choosing-a-direction), orient Y so that every strict inversion \((i,y,a),(j,z,b)\), \(i<j,\ y>z\), satisfies
\[
                             j-i+y-z=a+b.                      \tag{1}
\]
Indeed each strict pair consists of two disjoint rungs. The two separated copies use disjoint sites as before. Occurrences arbitrarily far apart in X also escape each fixed finite part of Y by bounded multiplicity. Powers on an inversion are different, and there is no strictly decreasing triple. A recurrence of a fixed finite pattern far enough to the right necessarily lands farther to the right also on Y. Otherwise the corresponding first rungs would be inverted at equal powers. We use the orientation defined by whether a nonzero decreasing change exists, so its choice is invariant under moving the first origin.

For the inversion just displayed, an index k strictly between i,j cannot see any Y site strictly between z and y by the decreasing triple test. It cannot see y either. If its price there were e, using (1) against \((j,z,b)\) gives \(a-e=k-i\). Closing the two rungs to y along X gives twice a, a forbidden dyadic. Likewise k cannot see z. The same argument shows that two intermediate sites cannot see the **same** Y position above y, by using their inversions with \((j,z,b)\), or the same position below z, by the reflected test.

If two intermediate sites see positions above y, choose those two rungs. Their Y positions increase by the decreasing triple test. The [interior swap calculation](power_matching_gap.md#4-inversions-are-isolated-triples) gives a strictly positive change in a crossed through layout at i,j. Indeed the old X segment between the two sites is vacated, so it and the two extra rungs replace the short segment on Y at a gain of twice the first extra power. A far recurrence of the original swap restores the straight pairing. The same holds below z. There are therefore at most two intermediate sites. Exchange the rails for the analogous assertion between z and y.

At any adjacent X descent the Y separation must be two, since (1) uses distinct powers and the other span is at most three. Consider a contact of the one intermediate Y site. In the reflected argument it cannot use either of the two descent sites, and the inverted adjacent pair on Y forces it at one of the two neighboring X positions. Thus the descent belongs to a 231 or 312 triple at consecutive positions in both orders, of prices \(2,2,1\) or \(1,2,2\) as before.

Here is the separation check in the presence of shared tips. Translate a 231 triple to
\[
                         (0,1,2),\ (1,2,2),\ (2,0,1).
\]
Every other contact must lie in \(x\le0,y\le0\) or \(x\ge2,y\ge2\). Indeed a site strictly to the left cannot hit above 1 by the decreasing triple test through \((0,1),(2,0)\), and cannot hit 1 by the same-tip test with the common inverted partner \((2,0)\). A site strictly to the right cannot hit below 0 by the decreasing triple test, or 0 by a shared inversion with \((0,1)\). To hit 1 it must invert \((1,2)\) at Y gap one, hence be \((3,1,1)\) by the adjacent rule. But that makes a square with \((2,0,1)\).

At X site 0 another contact above 0 shares an inversion with \((2,0)\) and the same X site as \((0,1)\), impossible by the same-tip test. At X site 1 another contact above 0 is excluded identically, while a contact at 0 makes an adjacent inversion on both axes with \((0,1)\) and to hit below 0 the only candidate is \((1,-1,1)\) by the adjacency rule at \((0,1)\). It makes a square with \((2,0,1)\). At X site 2 a contact below 1 is excluded by the shared inversion with \((0,1)\), and a contact at 1 contradicts the adjacency rule with \((1,2)\). For any apparent duplicate of a triple rung, its inversion with a fixed other rung forces exactly the old power, already excluded for duplicates. Exchange the rails for 312.

Different triples therefore use disjoint rung sets. For detail, any triple has connected inversion graph on its three rungs. An external contact is inverted with none of the triple, so if another triple meets it in a rung, all three must agree. Each other triple lies wholly southwest or wholly northeast in the closed-corner convention above, since its inversions connect it. Finally every inversion has to belong to such a triple. Between its two endpoints choose any contact at each intervening X coordinate. The resulting list contains an adjacent strict descent. At that descent's triple the two original inverted endpoints cannot both lie on the same exterior side, and cannot be inverted across the two sides or between the exterior and the triple. Thus both are triple rungs.

The contacts consequently group into packets in a single order, each packet an ordinary singleton or one entire triple. Both coordinate projections of a packet precede those of all later packets, allowing touching ends. Ties between singletons at identical coordinates can be resolved arbitrarily.

## Three images of each sign per triple

For a singleton \((x,y,a)\) put \(F=x+y\), and use cost a there. For a triple starting at coordinates \(x,y\), put \(F=x+y+2\) and put **all three costs** \(1,3,5\) there. These are effective costs. The [end paths of the triple](power_matching_gap.md#5-the-cost-of-a-triple) have lengths 3,5,7 and connect either its two initial or its two final rail sites. Thus at every earlier and later pair of packets and any selected costs \(a,b\), the value
\[
                                F_j-F_i+a+b                     \tag{2}
\]
is a genuine cycle length. Use the final cap at i and the initial cap at j with the intervening rail segments. The subtracted two units at each triple pay exactly for measuring from the middle of its two rails. Touching packets use zero-length rail segments; their caps still meet only at those endpoints. Two different singleton rungs with the same tips give a simple cycle as well.

Keep costs at most \(K\ge5\), and let S be a power strictly larger than \(4K\). For every retained cost a place the images
\[
                              F_i+a,\qquad F_i-a+S .
\]
They are all distinct. For same-sign images an equality at two different packet coordinates gives (2) equal to twice the larger cost. When that cost is a power this is forbidden, and it cannot be one in a strict difference. When it is 3 or 5, use **the other cost** at that same triple instead. The total becomes 8. Equal coordinates arise only within one triple or among coincident singleton tips, and the costs there are distinct. A collision of opposite signs necessarily uses different packets at strictly different coordinates and gives S directly in (2).

For all X sites in \([0,n-1]\) count their incident rungs with multiplicity, total m, and let l be the size of the integer hull of the Y sites they meet. At least \(l-6\) of those Y positions see a rung of this list. Indeed an incident X site before the list would put the Y site within three of the lowest Y coordinate by the inversion bound; an incident X site after it puts the Y site within three of the highest. All Y sites are covered on the infinite line. Thus \(m\ge l-6\).

The partial triples at the two X boundaries cost at most a bounded number of rungs. The other packets fit in a range of coordinates F of length at most \(n+l\). For u rungs of the list with original cost above K, the image count gives
\[
                       2(m-u)\le n+l+O(K),
            \qquad     m-n\le 2u+O(K).
\]
Take expectations and divide by n. By stationarity on X, the expected excess degree at the origin is at most twice its expected number of incident powers above K as \(n\to\infty\). Let K increase, using the finite degrees bounded by H. The expected excess is zero. This proves absence of repeated tips at a uniform site of the original cycle in the limit.

Since H is fixed, discarding every rung at a repeated tip leaves a matching still covering all but \(o(m)\) sites in the original cycle notation. If prices were uniformly bounded this contradicts [the matching exclusion](power_matching_gap.md), giving the asserted uniform loss. Under tightness alone it gives the necessary ruler patterns and mean divergence of [the tight version](tight_power_matching.md).

The argument does not cover an unbounded receiver degree on the listed contacts. Such contacts may concentrate at an outside high site in a pointed limit, where the two-rail relation need not describe them.
