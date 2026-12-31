# Bounded lists capture almost all nonbare slots to occupied receivers

31 December 2026 UTC. This extends [off-path tightness](offpath_tightness.md) using a rank comparison, new terminal paths, and a localized use of [ordinary totals with repeated targets](ordinary_repeated_vines.md). No upper cutoff on the nonbare slot prices is imposed.

## 1. Statement and the independent-menu test

Use the [width rank setting](width_rank_budget.md), strictly below the one-defect minimum N. The maximum opened logical circumference M tends to infinity and the longest consecutive interval in the initial ordinary menu has width \(w=o(M)\). Take any simple logical **terminal** path L in a rigid opening with simple 3-connected completion R and omitted marker e. Write \(n=|V(L)|=\Theta(M)\). In a set Z of \(h=o(n)\) actual sites **on L** accept one nonbare slot each from distinct stations \(x\in V(L)-Z\), with other end \(y\in Z\). These slots are not L edges.

If every label's load is \(o(n)\) uniformly, the number of these stations is \(o(n)\). Thus for each fixed \(\epsilon>0\) boundedly many occupied receivers carry all but \(\epsilon n\) stations. This last implication follows as in [off-path tightness §6](offpath_tightness.md#6-tightness-and-the-power-test). Where the arms have actual power prices uniformly \(o(n)\), or after the allowed deletions in the [lowest macroscopic opening](arm_access_consequences.md#1-uniformly-small-nonbare-bills), the combined list of occupied and unoccupied nonbare receivers consequently has at most \(n/2+o(n)\) stations. Apply the [all-label power test](receiver_power_scales.md#3-application-to-width-failure) with a single common \(o(n)\) budget on the boundedly many remaining labels as in the cited off-path argument.

We use the following immediate consequence of [width rank §§2,5](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). For arbitrarily large fixed k one cannot have k local integer price menus independently summing up to translation on genuine logical terminal paths, with all of these properties:

* the local options are actual path systems, using whole slots at their own costs; in every joint realization each used local edge is counted only once on that terminal path,
* each menu has a unit change and excess cardinality at least \(c n/k\), with fixed \(c>0\) independent of k,
* k is chosen before sending n to infinity.

Indeed omit any menu permitting some option with a slot above w in maximum. Their number is bounded absolutely by taking such options simultaneously. Keep them at fixed choices. The remaining menus have summed maxima \(O(n)\): use joint maximizers, count bare steps by the bound on logical length and the other steps by the clipped estimate. This does **not** price the fixed exterior, which may itself be arbitrarily expensive. Omit the \(\lceil\sqrt{k}\rceil\) largest remaining maxima as well, again fixing them. The rest have maximum \(O(n/\sqrt{k})\), difference gcd one and summed excess cardinality at least \(cn/2\) for sufficiently large k. The [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) on translating to minimum zero yields an interval of width at least \(cn/5\) for sufficiently large fixed k, contrary to the hypothesis. Every terminal choice in the opening lifts into the initial menu by the same outside translation.

## 2. Two rails and approximate agreement of ranks

Suppose there is a linear list under the load assumption. By [localization](sparse_label_budget.md#3-localization-in-the-source-path), nonbare arms to occupied sites at uniformly \(o(n)\) logical distance from their respective starts give only \(o(n)\) records. Hence a linear sublist has logical spans at least \(\epsilon n\) for some fixed \(\epsilon>0\). Otherwise choose a slowly vanishing span fraction by diagonalization. Partition L into a bounded number of pieces shorter than \(\epsilon n/4\). Keep a linear sublist with starts in one piece and ends in another. Orient L with the starts earlier. Choose a single L edge g between the pieces, disjoint from e, with all these stations on the first flank X and all these labels on the second flank Y. Orient both X and Y **from e toward g**.


A resource in \(R-\{e,g\}\) is a direct nonrail edge between two rail sites, or one component off the rails with all its contact edges. A proper connection in it joins different rail sites and has open interior off both rails. Every indicated station slot is its own direct resource. A two-path through choice between the e pair and the g pair, in either pairing, gives a terminal path upon restoring g.

For m retained stations use ranks
\[
       r_X(u)=\#\{x:x\le u\},\qquad r_Y(v)=\#\{x:y_x\le v\}.
\]
Here \(m=\Omega(n)\), both ranks run from zero or the initial load up to m, the X jumps are at most one, and the Y jumps are uniformly \(o(n)\). Coordinates in this paragraph are logical orders.

Uniformly,
\[
                          r_X(x)-r_Y(y_x)\le o(n).
\]
Otherwise use a violating slot alone to make a terminal route from the X source to the Y source via the two prefixes and the slot, omitting g. A linear number of **earlier** stations have labels strictly later than \(y_x\). They still lie on this new path, their actual labels are now off it, and their direct slots are unused. The new number of logical sites is \(\Theta(M)\), by the surviving stations and the logical length bound. Their original loads are still sublinear. This contradicts off-path tightness.

The sum of the Y ranks over records exceeds the sum of their X ranks by precisely \(\sum_y \binom{m_y}{2}=o(n^2)\) with \(m_y\) the label load. Thus \(\sum_x |r_X(x)-r_Y(y_x)|=o(n^2)\). Discard \(o(n)\) records so the differences are uniformly \(o(n)\) in absolute value, and recompute the ranks on the retained list. Keep the same notation. We have
\[
                         |r_X(x)-r_Y(y_x)|=o(m) .                \tag{1}
\]
Each open interval of ranks of fixed positive fractional length contains its length in records up to \(o(m)\) error even requiring **both** ranks to lie there. Throughout, ranks are counted from this list, not recalculated after further tests.

## 3. Every resource has sublinear rank span

We claim that the difference of the largest and smallest contact ranks of **each** resource is \(o(m)\), uniformly. Suppose a proper connection between contacts of a resource has ranks separated by at least \(\eta m\), where \(\eta>0\) is fixed. If both contacts are on Y, replace that Y section by the connection, keeping X and g. The affected strictly interior Y labels are now off the resulting terminal path; their X stations are still on it. There are linearly many by (1). This contradicts off-path tightness exactly as in §2. A connection from a higher rank on X to a lower rank on Y has the same effect using the two **prefixes** and that connection, omitting g.

In the two remaining cases, all Y positions at intermediate ranks are retained and the corresponding X portion is unused.

* For an X-to-X connection, replace that section of X, keeping g and Y.
* For a lower X rank to a higher Y rank, take the X prefix, the connection and the Y prefix, omitting g.

Fix that terminal path, with the indicated off-rail portion at any one actual price. Omitting a direct station if the given connection itself is such a slot has negligible cost. Divide the middle half of the gap into k equal rank intervals for any fixed large k. These define disjoint subrectangles on X,Y, ordering both sets of intervals alike. In each, choose a station with both ranks in its initial quarter and take all records with both ranks in its final half. There are \(\Omega(\eta m/k)\) of the latter per rectangle with an absolute coefficient, by (1).


Use a detour through each subrectangle between its two Y ends. From its initial Y end go forward to the chosen guard station's label and cross to its X station. Continue by any simple crossing through the later records from their first X site to their final Y site, using the fixed rail flanks to attach before and after. These choices are disjoint because the entire indicated X portion is free. If the terminal path reads Y backwards, simply reverse each detour. At the later records fix an actual power option per rung by [the pole comparison](hereditary_fans.md#2-two-consequences-of-a-repeated-hub). Their open supports are private and (1) of [the two-rail count](power_rail_count.md#1-statement-and-the-only-pair-test) holds by dyadic exclusion, including repeated Y sites. Thus there are \(\Omega(\eta m/k)\) different prices, with no cutoff. The guard itself offers a unit change. These k menus contradict §1. No cost of the fixed long connection enters the charge. This proves the uniform resource claim.

## 4. A local through menu is large

Take one closed rectangle consisting of the two rail portions in a common rank interval of length \(m/k\), k fixed, taking the consecutive vertex sets given by a half-open partition and including the final endpoints in the last piece. This gives nonempty segments for large m. Keep the rail segments there and **whole resources** all of whose contacts belong to these segments. Use as local ports the first and last sites of both segments. Write f for the number of different totals minus one of two disjoint paths across this rectangle, from the two first sites to the two last in either pairing. Use all genuine prices; the unchanged segments are available.

Keep just the records with both ranks in the central third of the interval. Their number t and the number \(h'\) of distinct targets satisfy
\[
                        t\ge m/(4k),\qquad h'\le h=o(m/k).
\]
Every resource strictly inverting one such record, or straddling one of its stations or labels on the same rail, is in the rectangle: its contact ranks bracket that rank up to the \(o(m)\) rank error and all of them are within \(o(m)\) of one another. More generally consider deletion of one X and one Y site with ranks in the central third. In \(R\) deleting these sites cannot separate the strict prefixes of the full rails from their strict suffixes. A path avoiding the deleted sites has two consecutive rail visits on opposite sides of this cut. Neither mark crosses it. The connecting resource has one rank at most the larger deleted rank and another at least the smaller. Since its rank span is \(o(m)\), **all** of its contacts are in the rectangle. The same holds for sites between central sites on either rail. This is the only use of ambient connectivity required below.

We claim, with an absolute C independent of k,
\[
                            t\le C(1+f+h')+2\max_y m_y.                         \tag{2}
\]
We detail the localization of [ordinary repeated vines](ordinary_repeated_vines.md). No connectivity of the whole rectangle after arbitrary boundary deletions is assumed.


1. Use [inversion deletion](ordinary_repeated_vines.md#2-deleting-inversions) on the t records with fixed actual powers, on fixed physical realizations of the segments. The pivot blocks occupy ordered ranges on both axes, and each positive displacement d costs at most \(4d+1\) records. A block with at least two totals pays for its displacement by [power rails](power_rail_count.md); alternating blocks compose within the rectangle. Singleton-total blocks have bounded displacement. Their number is \(O(h')\), since their positive Y ranges are ordered with at most boundary ties. Thus the deleted count is \(O(f+h'+1)\). At any stage the unused other records are still edges of the graph available as resources.
2. On the resulting nondecreasing list remove strict inversions by other resources and Y bypasses as in [repeated vines §§2–3](repeated_vines.md#2-removing-the-inverted-records). Their two extreme contacts, their interior tested records and the guard choices all lie in the rectangle. The direct station support cannot meet any other resource off the rails. The cited ordinary charges give \(O(f+h'+1)\) deletions, using \(h'\) directly as the group count. In particular the group count does not require a prior monotone bound. At a repeated target, both signed values position plus or minus the chosen power are injective, by closing at twice the larger power. This supplies both actual counts in the cited comparisons.
3. Take the union of open X bypass intervals of the **local resources**, with both extreme X contacts used for each. Every surviving station x is covered. Indeed the cut at \(x,y_x\) considered above needs a connection between the two sides. No inversion and no Y bypass are possible, leaving only an X bypass. All the surviving stations of each target group belong to one connected open interval J of this union. Otherwise the same cut at an uncovered X site between two of those stations and at their common target would force an X bypass there. A cross connection covering the cut would strictly invert one of the two records. The \(O(h')\) needed intervals J have disjoint interiors and ordered disjoint group lists. A component of this union need not be a whole component of the analogous **global** union.
4. Apply [the chain and overlap tests](ordinary_repeated_vines.md#4-the-ordered-bypasses) inside these local J's. All chain bypasses are local by construction. The number of ears used is \(O(f+h'+1)\), since for two consecutive ears the signed combination of two single savings and one reversal saving is twice the positive overlap, so one gives a nonzero ordinary change. Disjoint such tests add within the rectangle. Thus chain endpoint stations can be discarded at this cost. Overlaps with multiple target groups are paid at the same cost by the cited tests. These arguments concern only nonzero changes; the chosen through linkage need not be maximizing.
5. Apply [the moving-contact comparison and its simultaneous suffixes](ordinary_repeated_vines.md#5-a-moving-contact-with-a-freely-chosen-suffix) to all these intervals. The actual two-path choices fit inside J on X and between the designated group targets on Y when J has at least two groups. The additive losses per group or per chain end cost \(O(f+h'+1)\), keeping the h' term. In the remaining single-group case, if the interval has no neighboring needed J on one side, discard its **one group**, at most twice altogether, costing \(o(m/k)\) by the assumed load bound. Equivalently one may use \(2\max_y m_y\) explicitly as the additional loss. For all other such intervals both boundaries lie between central stations. Thus the guard found using the cut at a boundary and the group's target is a local resource by the cut check above. The [single-target guard](repeated_vines.md#6-a-single-surviving-group-in-j) and the ordinary suffix comparison now apply without further modification. Its Y range contains no intervening target of another needed J; the same alternating selection separates any shared end sites. The resource and endpoint checks at an overlap, including the possible guard along a chain ear, take place solely on local resources.

This proves (2), whose last term is negligible compared to t for fixed k. In particular \(f\ge c_0 m/k\) for all sufficiently large n at each fixed k, with \(c_0>0\) independent of k.


## 5. Ensuring a unit in the local menu

The ordinary count alone does not imply that any nonbare station is used in a linkage. Here is a separate check in the same rectangle. Keep only central groups with at least two stations there, losing at most \(h'\) records. There are arbitrarily many such groups since loads are uniformly \(o(m/k)\).

Suppose no local linkage uses one of these station slots. No local resource can strictly invert one. Indeed using the two crossings and the appropriate portions of the rails exchanges exits and uses that station. No Y bypass can straddle such a y, since an X interval could then be replaced by a turn through y using two of its stations. In particular the groups are in nondecreasing order. The connectivity argument of §4, step 3, gives the same covering intervals J on X and puts each group's stations in one J.

Two different such groups in a common J already give a linkage. Choose a station x from the earlier and a station \(x'>x\) from the later one. Choose a shortest chain of open X bypass intervals joining these two **interior** positions. Use only the extreme pair per resource. By shortestness it can be read from left to right with both endpoints increasing, consecutive intervals strictly overlapping and nonconsecutive ones interior-disjoint; omitting any contained interval or any redundant middle interval would shorten it. The first interval covers x and the last covers \(x'\), and neither of these two positions is covered by any further interval of this chain. The same interval may cover both if the chain has one member.

Between the extreme ends of the chain use the two paths taking respectively the odd and even bypasses with straight X pieces between them. Their interiors are disjoint since every position between these two ends is strictly covered by some bypass. Both chosen stations lie on one or the other of the paths, since exactly one interval of the chain strictly covers each. Their order along any common path is the X order. If they are on the same path, use its section between the stations and the two station slots as a detour between the two Y targets, using the other path for the X passage. If on different paths, approach the later station along its path from the left X end and cross to the later Y target. From the earlier Y target cross to the earlier station and continue along its path to the right X end. The resulting local linkage uses a station in either case.

It remains that each needed J has just one group. Take an interior J with neighboring groups on both sides. Its left boundary a and target y have central ranks. A connection across the cut at a,y exists locally. It cannot bypass a on X or y on Y. A connection from a site before a on X to a site after y on Y inverts the group. Thus some resource connects \(u>a\) on X to \(v<y\) on Y. Use its **last** X contact u, still at or before every station of this group by no inversion. Hence u is strictly in J. Take a group station \(x>u\), possible by the two retained stations. The shortest bypass chain joining u and x in J does not use the guard resource: its first right endpoint is strictly past u, as are all subsequent right endpoints. The guard resource has no such X contact.

Apply exactly the preceding two-path comparison with the guard from u to v and the station from x to y. Both vertices are strictly covered once in the chain. The guard and the station are private from the chain and each other off the rails. This gives the required contradiction. In particular no pricing hypothesis is made about the guard. At least one nonbare station occurs in a local linkage, and varying its genuine slot menu gives a unit change.

## 6. Conclusion

Use the k consecutive rank rectangles together. The rail segments have disjoint vertex sets, and each local resource has its entire contact set in its own rectangle, so open supports do not interfere. Linkages concatenate across the intervening rail steps regardless of which two exits were exchanged. Closing once by g gives actual terminal paths in the opening, with all local choices independent. Sections 4 and 5 give the k menus of §1, which is impossible. This rules out the proposed linear diffuse list.

The argument treats nonbare station **slots**. It does not give a unit change just from a bare rung, nor does it claim that an occupied hub was free before making the indicated physical replacements.



[The finite order and chain checks](check_occupied_tightness.py) and [their receipt](check_occupied_tightness.txt) cover the rank identity through seven positions on four labels, and bypass chains on ten positions including guard endpoints that are also chain endpoints. The asymptotic and cited graph arguments are written only.
