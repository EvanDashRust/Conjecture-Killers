# Counting marks between separated unpaid sites

Use the bare core, two-part Q and odd part O of [unpaid positions](odd_positions.md). This note concerns exact links, including pure paths, inside one finite variable block B. The link has no live site in its open interior. Each passage is usable on a real live turn by substituting between the link poles. More generally each **subinterval** used below needs this property. It suffices that its interior is private, has no live site and every edge belongs to a passage of the subinterval. In a 2-connected B every edge is on a path between two fixed live corners, so a nonempty interior passage can be substituted with both exterior tails fixed.

At each internal bivalent of the link, leave a cut if its group has a remaining unpaid contact. All other bivalents have genuine paid D,V,W decorations. We use the common fold on any specified finite collection of the paid decorations with actual bare carriers. Other groups need not be folded. The internal vertices of every proper parallel part are paid by [the proper-parallel argument](odd_positions.md#a-paid-proper-parallel-interior). The cuts are therefore serial sites. Write the link as consecutive exact intervals between cuts, including its two poles as outside boundaries. All these intervals have fully paid internal bivalents. Their through lengths add to the exact length L of the link. We normally have **all interval lengths at least three**. We will also quantify the case of lengths one or two just at the two exterior boundaries.

When \(Q\ge16\), a marking on an interval of length l uses a through route and m internal sites with finite private off-route power arms through its paid decorations. Each arm has cost at most \(Q/4\) by [finite-price recurrence](live_cap_transfer.md#the-finite-arm-recurrence-with-other-ws-present). We call \(e=2m-l\) the excess. We select explicit lower bounds for e below. Markings on consecutive intervals are independent, and the excesses add. On a real cycle of length \(b\ge Q\) obtained from such intervals the total excess cannot be positive. This is the [two-image count](armed_slots.md#two-placement-bounds) at shift Q. In case of equality one cannot move just one mark by a positive distance below \(b/2\) keeping all other marks fixed. Indeed the two vacated residues have sum \(2i+Q\bmod b\) for its original coordinate i, forcing twice its new coordinate to agree modulo b. The new price need not agree with the old one.

## A W facing a paid interval

An exact paid nonpath contains no W by [exact two sites](exact_two_sites.md). On a paid pure path no adjacent W's are possible by the offsets. No three consecutive internal paid bivalents can have W as an end by [last-base suppression](constant_w2.md#suppressing-the-last-base). Thus a W-bearing interval of length at least three is pure of length three with W next to a paid non-W, or length four with W in the middle.

Here is the important additional restriction. Suppose the last two internal sites of an interval, in order towards a cut c, are a W at a and a paid bivalent at b. Then the **following** paid interval after c cannot have length at least three. Use the reverse statement as well. No decoration at c is used.

Indeed take the first two following steps after c. If the next two sites d,e are both internal bare bivalents, this is exactly the [five-site test](exact_two_sites.md#the-short-comparison) on \(a,b,c,d,e\). Otherwise a first complete parallel part starts at distance 0, 1 or 2 from c, with pole t there. Here and below the decomposition of the interval is a flattened series, with its real edges kept as individual steps.

Restore that parallel part with just its internal paid decorations to its own copy of the folded apex. This is an ordinary comparison piece from t to that apex, allowing one extra bivalent at the far pole. The near pole has degree at least two, the apex has degree at least four since each of at least two alternatives has at least two interior bivalents, and all other internal sites are full. Every simple t-to-apex passage is a genuine paid arm, ending through one of its own private decorations. We need not prescribe its final actual label.

* At distance 0 or 1 take a one-site [terminal tree](terminal_trees.md) centered at b. Use b's own paid decoration, a's W shifted by the one bare step from b, and this last comparison piece with one or two steps from b to t.
* At distance 2 take the two sites b,d with the two-edge link through c. At b use its own decoration and a's shifted W. At d use its own decoration and the comparison piece shifted by the one edge d,t.

In both cases the additional lead payments are free under the tree budget and the one allowed defect covers the far pole of the comparison piece. Every pair of arms gives a physical paid-fold pair with its real connecting path. No pair can have price two, since at most one of a pair based at the same site can cost one. The comparison therefore contradicts the paid fold. The one-defect allowance here is that of the finite [terminal-tree theorem](terminal_trees.md#input), including its allowance for one extra bivalent in one piece. It does not assume joint payment of c.

In particular, if there are at least two intervals and all lengths are at least three, any W-bearing interval is at one of the two outside boundaries. It has length three, with W next to its **inner** cut. Indeed a length-four W would face the next interval on either side where one exists. If just the first or last intervals may be shorter, an interior length-three W can also face one of these short intervals. A length-four W can then occur only when neither of its sides has a neighboring interval of length at least three.

## Small two-part

For \(Q\le2\) all paid bivalents must use W. For \(Q=4,8\) they use only D or W. This follows from the power arm bounds for D and V. As in [live cap](live_cap.md#excluding-the-links-and-cycles), a fully paid exact nonpath cannot occur in these cases. With all W excluded there, two D sites at the first steps of two pure alternatives would be at distance two. The same obstruction at the ends of three consecutive paid sites shows that every interval has length at most three. When \(Q\le2\) the bound is two instead by W adjacency.

With spacing at least three including both ends, if \(Q\le2\) there can therefore be no unpaid cut, and only a link of length at most two. For \(Q=4,8\), if a cut occurs, every interval has length three. At the first step of the link the site must be D, because W at that step would face the next interval across the first cut. The analogous last step is D. Every strictly internal interval has two D's. Two consecutive strictly internal intervals are impossible since their neighboring D's would be at distance two across their shared cut. There are at most three intervals, so
\[
                    L\in\{1,2,3,6,9\}.
\]
If only the interior intervals have spacing at least three, there can still be at most three consecutive intervals of length three by the same argument on that run. There is at most one shorter interval at either end. Then \(L\le13\), with no restriction at an exterior boundary.

## Large two-part

Assume \(Q\ge16\). For a pure paid path without W mark all internal sites to obtain \(e=l-2\). For W-bearing pure paths of lengths two, three and four, marking all the other internal sites gives \(-2,-1,0\), respectively. A bare edge has excess \(-1\).

For a paid exact nonpath use the one-incidence power marking induction of [live cap](live_cap.md#excluding-the-links-and-cycles). It has no W. Every nontrivial parallel constituent has length below Q/2 because two alternatives would otherwise give a cycle of length at least Q with positive excess. Each alternative has positive excess by the exact series induction since its length is at least three. This argument includes all inner alternatives, which are eligible for substitution. The spares are the power arms from one designated end through an unused alternative avoiding its far pole. No price bound on W outside the interval enters.

For a W-free paid interval of length at least three we can select \(e\ge1\), with
\[
                         l\le e(Q/2+1).                         \tag{1}
\]
For clarity, a pure interval satisfies this directly, as does a whole parallel constituent by the strict upper bound for its length. In a flattened series with r parallel children and b bare edges, r positive, the induction gives
\[
        e\ge\max(3r-b,\ b+r-2)
\]
when b is positive. Each parallel child contributes at least one, each bare edge costs one, one spare per parallel child is placed toward a fixed bare edge, and each bare-bare junction is additionally marked. With no bare edges and \(r\ge2\), use one spare at each consecutive junction to get \(e\ge3r-2\). Thus in all these series
\[
         r\le\lfloor(e+1)/2\rfloor,\qquad
         l\le r(Q/2-1)+b\le e+2+\lfloor(e+1)/2\rfloor(Q/2-2).
                                                                    \tag{2}
\]
This proves (1). In particular \(e\le2\) implies \(l\le Q/2+2\). At \(e=1,\ l=Q/2+1\), equality in the count requires exactly one parallel child of length \(Q/2-1\) and two bare edges. The bare edges cannot be consecutive, since that additional junction would increase the mark count. Thus one bare edge occurs on each side and the spare of that parallel child can mark either neighboring junction, moving a single mark by \(Q/2-1\). All other marked arms stay fixed, private and disjoint from the unused alternative.

### Links with all gaps at least three

If there are no cuts and L is at most four, excess is at least \(-2\). With no cuts and L larger, (1) applies. Otherwise at most two W-bearing intervals occur, each of length three and excess \(-1\). Writing E for total excess, we have
\[
             E\ge-2,\qquad
             L\le (E+2)(Q/2+1)+6.                              \tag{3}
\]
The latter inequality holds also without cuts, including the short cases. Consequently

* \(L>3Q\) gives \(E\ge3\), because \(2Q+10<3Q\).
* \(L\ge3Q/2\) gives \(E\ge0\), with equality possible only for \(Q=16,\ L=24\). Indeed \(E\le0\) gives \(L\le Q+8\). Equality requires two W-bearing boundary intervals and two W-free intervals of length nine and excess one. A single interval of excess two cannot have length eighteen, by (2). The spare move just proved is available in an interval of length nine.

Thus a cycle of such links of lengths at least \(3Q/2\) cannot occur. Its total excess is nonnegative. In the only possible saturated case a spare can move by seven, smaller than half the cycle length, contrary to the two-image equality condition.

### Two possible short boundary intervals

Suppose only the gaps between cuts are at least three. At either boundary there may be a short interval, of length one or two and excess at least \(-2\). Beside each such short interval, at most one length-three interval can lose a unit to W facing that side. With no short interval at a boundary a length-three W at that edge itself can lose a unit. A length-four W has zero excess, and if present it has no adjacent interval of length at least three on either side.

Here are the bounds including the last possibility. If a length-four W occurs, at most the two short boundary intervals can accompany it, so \(L\le8\). Otherwise the short intervals and all W-bearing intervals together have total length at most ten and total excess at least \(-6\). This follows from the per-side worst case of one two-step short interval and one three-step W interval. All remaining intervals have positive excess and obey (1). Thus at \(L>8\),
\[
                    L\le(E+6)(Q/2+1)+10 .                     \tag{4}
\]
All estimates are lower bounds on real private power markings. Unpaid cut sites contribute no marks. When using a move or a marking beside other intervals, the marked arms within each interval end through that interval's own private interior decorations. They avoid both exterior endpoints except for traversals already on the chosen route, as required by the one-incidence spare construction.
