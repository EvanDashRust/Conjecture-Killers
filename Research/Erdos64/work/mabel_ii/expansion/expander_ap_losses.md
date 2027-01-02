# A polynomial deletion in the narrow rigid opening

2 January 2027 UTC. In [the rigid alternative](radial_ap_rigid.md), the loss budget for rank one and every fixed higher rank can include an arbitrary **power-smaller** set of logical sites. The saving in the price may depend on the power margin in the deletion budget. The proof keeps a separate support for the final true-label price test.

## 1. Result and earlier inputs

Use the ordinary rigid occurrence of [the two outputs](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs), on its full hypotheses including the rising-sequence denial, the strict comparisons and the angular and service inputs there. In particular the 2-connected physical test X, possibly an individual strict-order block, contains F with its only exterior at the two poles x,b. A formal marker \(e=xb\) gives the completion. Write T for the simple 3-connected skeleton and use true minimum link prices, with e at cost one. Write D for the current cap scale, \(D\ge n^a\) at a fixed \(a>0\), allowing the fixed slack and subpower losses in that extraction.

Assume the first output there does not occur on any subsequence. Thus by that proof:

* the weighted diameter of T is \(n^{o(1)}\). The marker also has a real alternative in F of subpower cost, and every minimum price is subpower.
* Every individual T site lies on a real x,b transit in F of price at most \(D^{1-\xi}\), for some fixed \(\xi>0\). Indeed protect that site together with the marker ends as in [the visibility test](radial_ap_rigid.md#2-first-force-the-diameter), retaining the actual marker and a fourth site. In the affordable block a cycle through that site and the marker gives the required transit.
* In T with e suppressed any feasible linkage between two disjoint pairs of different sites, with the pairing unspecified, has total price at most \(D^{1-\xi}\) after decreasing \(\xi\). We use this [rank-two bound](radial_ap_rigid.md#3-fixed-rank-after-subpower-many-deletions) initially without any vertex losses.

For every fixed \(\eta>0\) and fixed positive rank r, there is a fixed \(\delta>0\) such that in T with **any** set of at most \(D^{1-\eta}\) sites deleted, every feasible demand at rank r has minimum total price at most
\[
                               D^{1-\delta}.                   \tag{1}
\]
The demands may be two nonadjacent sites, asking for internally disjoint paths, or two disjoint lists asking for disjoint paths with unspecified pairing, including the ends in disjointness. The list sizes are unrestricted. One can also suppress a prescribed subpower number of specified links, allowing \(\delta\) to depend on this bound. The same underlying graph is used throughout, even if the losses meet the two poles.

## 2. The only extra price support needed

We first record a variant of [the supported descent with two sets](radial_ap_label.md#5-supported-descent-with-blocked-and-actual-labels-separated). Use the same B, the whole blocked set, and \(Y\subseteq B\), its subpower-size subset serving as actual labels. Keep the hypotheses of that lemma except that the support S with the formal marker need not contain an arbitrary set \(B_*\subseteq B\) of additional **skeleton sites**. It still contains the two poles and the reference route, is 2-connected with the marker, costs \(o(D)\), and has the required cover by paths for its sites off B. Suppose every such additional site has the individual affordable x,b transit in §1.

The entire signed and geometric argument up to the final terminal extension uses the original B, without treating any of its sites as a free site. The short arms to \(B-Y\), the limited packing of them and the tests with genuine Y still apply. In particular the actual pieces obtained at the end have their open entrances at single joints off B and their other true contacts **only** in Y. The covering by paths is used for the final disjoint extension, not to establish these contacts. The earlier ordinary pole transits fixing colors are the original ones.

When Y is known, add to S one such real transit for each member of \(Y\cap B_*\). The total extra cost is at most \(|Y|D^{1-\xi}=o(D)\). Each transit with the marker adds a cycle sharing that edge, so the enlarged support is 2-connected with the marker. The transits are **not** put in B. Each has at most \(1+|Y|\) portions off Y, each meeting openly at most two of the final pieces. Indeed each of those pieces attaches at a single joint off Y. A simple path entering and leaving it at that joint would repeat the joint. Thus removing every piece hit openly by the additions costs at most \(2|Y|(1+|Y|)\), negligible. The original support off B still incurs its old covering cost.

Now the access to a final joint off B can be shortened from its last hit on the enlarged support. Its new start is different from the chosen actual label in Y. This gives the original proper ear with a fixed exterior chosen by the two pole approaches, exactly as in [the last comparison](radial_ap_label.md#inheriting-the-price-test-without-a-new-entrance). If the colored pole belongs to the exterior its incidence is fixed there. If it ends the ear, read its own label or its actual last incidence in the appropriate color. Every needed endpoint is now on the enlarged support. No other site in \(B_*\) has to be on a transit at all.

## 3. A long surviving distance

Suppose (1) fails first at rank one. Thus on a subsequence there is a geodesic of length \(D^{1-o(1)}\) or larger in the indicated deletion of T. Add both ends of the subpower list of suppressed links and the two poles to the set of deleted sites \(B_*\) and split the geodesic at those additional sites. Discard the visits themselves and incident edges. This loses at most a subpower multiple of the subpower maximum of the minimum link prices. Even after splitting into a subpower number of portions, one portion still has length at least \(D^{1-o(1)}\).

Take
\[
         0<\epsilon<\min(\eta,\xi)/10,\qquad
           h=\lfloor D^{1-\epsilon}\rfloor,\qquad
           L=\lfloor D^{1-2\epsilon}\rfloor .
\]
Take a segment of this portion between T sites of length in \([h,2h]\), by the bound on individual link prices. Lift it at physical minima. Its lift is geodesic in \(X-B_*\): indeed any shorter route between its ends cannot escape F without hitting a deleted pole. A passage between successive T visits can be projected at no higher cost, and cannot use a suppressed link since both its ends were deleted. Geodesicity holds also between all internal positions of the lift. Keep in mind that a physical shortening can use sites on an open link expansion incident with a deleted vertex only as a hanging part, which gives no shorter route.

In the **original** F connect the same two ends by a simple path J of subpower length formed from minimum link realizations, replacing any use of the marker by a subpower physical alternative and erasing loops. We may choose the alternative inside F as a shortest actual x,b route. Between successive T visits on it choose minima. Thus J can be taken as a lift of an actual simple logical path.

Between consecutive hits of the logical J on the logical segment there is an interval I of physical length at least \(h n^{-o(1)}\). Its two end sites are different T sites. That interval uses more than one logical edge. Close I by the J portion between its ends. The result is a genuine simple cycle C. Indeed an interior intersection would require a common logical visit or an edge of I with both ends on J. The latter is impossible by the choice and length of I. No assertion about the rest of the original segment being disjoint from J is needed.

Take two disjoint approaches from x,b in F to distinct T sites of C, stopped at first contact. They exist and cost at most \(D^{1-\xi}\) in total. To see this, \(T-e\) is 2-connected since deleting one vertex from T leaves a 2-connected graph from which one edge can still be removed. Thus two such sites can be specified after an unpriced linkage. Apply the unrestricted test of §1 to those two sites and x,b, for rank two without fixed pairing. At a common endpoint take its trivial approach and use a rank-one connection avoiding it for the other, feasible by the same 2-connectivity and affordable by [the earlier loss bound](radial_ap_rigid.md#3-fixed-rank-after-subpower-many-deletions). After stopping at first hits the lifts cannot meet a cycle edge internally before the terminal hits. For the rank-one use or reduction of constants decrease \(\xi\) once and then choose \(\epsilon\).

With the marker, this support is 2-connected. Write \(U_1,U_2\) for the approaches. Block
\[
             B=B_*\cup V(U_1)\cup V(U_2)\cup V(J\cap C)_{\rm arc},
\]
where the last term means just the closing arc of J on C, including its two ends. Every site of B and I has original X distance \(n^{o(1)}\) from the same connected subpower set, for example the singleton x. This uses the subpower T diameter with the real alternative to e restored.

## 4. Fix the actual flanks

Choose inside I an interval P of length \(\gtrsim |I|\) at distance \(\gtrsim |I|\) along I from its ends and from the possible two approach tips. It lies in one of the two complementary arcs of C between these tips. It misses B, and its old geodesicity survives off B. The short movements off B from P to sites of I still pay their corresponding I displacements, since \(B_*\) alone suffices for this assertion.

Use [the two terminal moves](radial_ap_pivot.md#3-changing-the-landing-positions-on-the-cycle) at budget L. For each old approach in turn look for a path through L from a current P site to a site of the old approach before its tip, otherwise off B and C. If possible, choose the earliest such landing from that pole. Keep the pole flank up to the landing, then follow the new path back to P immediately. Declare the landing exceptional. Trim P to one side of the new contact with at least \(10L\) end margins, keeping a fixed proportion, before processing the second approach. No change is made if there is no eligible landing.

The changed approaches are disjoint since their off-B added sites are within L of separated positions of I off \(B_*\), and their retained B flanks were disjoint. Each still hits C just at its new or unchanged tip. Open C along the side between these new tips retaining the remaining interval P. This gives one physical x,b reference of length \(o(D)\). On its P interval the guard of [the supported lemma](radial_ap_label.md#1-an-interval-with-few-relevant-labels) holds. Indeed an approach of length through L from a middle-third position of P cannot reach an exterior I site off B, by displacement. It cannot reach another new flank off B by spacing. For first hits of B on the reference, the closing J arc, the old tips, the poles and the changed landings form a subpower exceptional list. Any other attainable hit on an old retained approach would contradict its earliest-landing choice.

In the latter check one can always start afresh at the last I hit. It is inside the interval eligible when the corresponding choice was made, by geodesicity and the end margins. This removes even possible intervening visits to P. Any B site of \(B_*\) lying on an old approach is handled by this same rule. There is no first hit of \(B_*\) on the interior of I.

Include both added paths in the support, retaining the old cycle, original approaches and marker. This adds ears at successive support visits. Off B all remaining sites are covered by a bounded number of path portions, using I split at the possible two old tips and the two new approaches, and one such portion contains P. The total cost is \(O(h+D^{1-\xi}+L)=o(D)\). We have
\[
            |B|=O(D^{1-\eta}+D^{1-\xi}+n^{o(1)})
                     \ll L\,n^{-c},\qquad L\ll |P| n^{-c}
\]
at some fixed \(c>0\) by the choice of \(\epsilon\). All replacements on the middle designated interval retain the reference incidence at either pole by blocking x,b. The prices through the required fixed fraction of D are in the original test at the indicated fixed flanks and colors.

Thus [the supported descent](radial_ap_label.md#5-supported-descent-with-blocked-and-actual-labels-separated), with §2 of this note for its final extension, applies. For each fixed small \(\epsilon\) it yields either a true turn at price at least \(D^{1-2\epsilon-o(1)}\), or as many private pieces to that maximum with the same increasing-sequence denial at the individual labels. Apply the [turn price statement](radial_turn_gcd.md) in the first case. The restoration at a folded pole and the bounded omissions at chain ends are the ones of [the original rigid reduction](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs). Taking successively smaller fixed \(\epsilon\) and a slow diagonal gives the excluded first output. This proves (1) at rank one.

## 5. Fixed higher ranks

Use induction on r for every fixed positive margin. In a given demand of rank r the preceding optimum at rank \(r-1\) is bounded by \(D^{1-\delta'}\) for some fixed \(\delta'>0\). The [marginal duration comparison](shared_rank_three.md#2-a-path-equal-to-its-own-distance) applied in the surviving weighted T gives a path from an optimum r-family of original length at least its total divided by r, geodesic after the additional deletion of positive-delay sites off this path. Their number is bounded by the preceding optimum plus r, since only old sites can have positive delays. For lists add an artificial source and sink with unit incidences, keeping the actual terminal gates. Remove the two artificial edges from the geodesic. A true shortening between its remaining ends would still shorten the original augmented-end path in this deletion metric. This justifies the same conclusion up to an immaterial additive two, independently of the list sizes.

The total new deletion count fits \(D^{1-\eta'}\) for any fixed \(0<\eta'<\min(\eta,\delta')\), at large order. Apply the rank-one result with this margin, retaining the original suppressed links. This gives (1) with a possibly smaller positive saving after paying the bounded rank factor.

In particular a short marked-ear packing through any \(D^{1-\eta}\) in [the rigid test](puncture_rigid.md#4-every-short-marked-return) costs only \(D^{1-\eta+o(1)}\) sites to remove. In the surviving graph any further marked ear can be replaced by one through \(D^{1-\delta}\) for some fixed \(\delta>0\), by the rank-two first-hit argument there. This last estimate alone need not be smaller than the chosen packing cutoff. The induction has no uniform saving at increasing rank.

[Finite checks](expander_ap_losses_check.py) and [receipt](expander_ap_losses_check.txt) test weighted marginal deletions on the graph atlas, enlargement of a terminal support, and two-flank changes. They do not test the asymptotic price and order hypotheses.
