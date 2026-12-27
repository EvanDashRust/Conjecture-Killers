# A finite loss bound for the forest part of the second quotient

Use the [weighted second quotient](weighted_second_quotient.md), with all its hypotheses. In particular J is the simple second quotient in the nontrivial case. Write \(n=|J|\), \(a=|G|\), and \(p_e\) for the maximum physical price of real logical slot e. The full body is below the one-defect comparison N. The active-site restrictions used in the quotient are available in the actual minimum, not automatically in an auxiliary fold.

**Claim.** Suppose
\[
                             \sum_{e\in E(G)}p_e\le A a.            \tag{1}
\]
If Y contains the two marker groups and \(J-Y\) is a forest, then
\[
                              n\le C(A)|Y|.                         \tag{2}
\]
The constant can be chosen by finite counts. No upper bound on a single slot price, hub-component order or physical child order occurs in (2). For fixed true-slot constants the hypothesis follows by [the circuit test](nested_success.md#a-circuit-test-that-survives-a-fold) and averaging even edge sets, or at fixed child order by [the connector calculation](rigid_connector_budget.md#counting-joins-around-any-circuit). In each case G has linear edge count by P since the positive quotient and the F forest have linear edge count.

In particular if f is the least order of a feedback vertex set in J, then
\[
                                n\le C(A)(f+2).                    \tag{3}
\]
The number of sites covered by any maximal family of vertex-disjoint cycles can replace f. This concerns the **second quotient** of an unsaturated torso even with arbitrarily large contracted components. [Vivian 286](https://github.com/EvanDashRust/Conjecture-Killers/blob/a9e8ad0ea2b1dd081baea2ebb555951ff53b8881/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-286.md) obtained a feedback bound on the original torso under a fixed child bound. Here we use only total slot cost, the finite comparison and the weighted quotient rules. See [the order calculation](weighted_second_quotient.md#order-and-scope) for the change of normalization. In particular no marked-law certificate is needed in the proof of (2). No bound on individual cycle lengths is implied by (3).

We give the finite argument. Orders counted unless specified are logical sites of J. Put \(B=12A\), increasing it to at least one. By (1) of the weighted quotient calculation each group has at most three times its J degree in original anchors, also at the markers. Thus \(a\le12n\) by degeneracy of J and
\[
                               \sum_e p_e\le Bn.                    \tag{4}
\]

## Clipping a hub without losing its real root

Fix once for each \(y\in Y\) its actual central F anchor \(o_y\). Use only selected external singles arriving in this group. Retain the following from its interior.

* A single can end at the center, at an F leaf or at a low doubled leaf. In the last case retain both incident positive slots of that leaf into the central F-star. It has only the one external single. A terminal doubled leaf has no such external single.
* For each F leaf hit by the selected links or these added slots, retain its F slot to the center. If it has one arrival, place an available zero join at the leaf. If it has two, place one at the center. These placements are possible because the slot is nonpositive. There are at most two arrivals since the F leaf is cubic in G with one F incidence.

All retained noncentral sites of the group are now full. The center receives at least as many incidences as the number of selected external singles into this group. Each low doubled leaf actually supplies two contributions in place of its single. Changes of the end joins have preserved the precise through prices of these real slots, as well as the order. A simple path between retained logical anchors in this layout lifts on the same logical route with the same lengths. Its internal vertices within a slot stay private. The clipped parts for disjoint sets of arriving singles can only overlap off the center on F leaves and their slots. Each such leaf and slot is charged to at most two sets.

Here is a first use. A single from an exterior anchor u to such a hub gives an actual power-price arm to \(o_y\), including price one or two. Select that one arrival and clip. The exterior u is a leaf of this support. The center receives at least one incidence and every other site is full. If u and the center are adjacent use price one and if they share a neighbor use two. Otherwise merge them. The graph is simple, only the merger can be bivalent, and its order is smaller than N. Its dyadic opens to a simple u-to-center path, because the unmerged subgraph with the indicated layouts is dyadic-free. All prices lift on the old slots. This proof works with an exterior single of arbitrary length and with a low doubled leaf at the hub end.

## Pendant sets of the forest

Let S be a connected subset of the forest with at most one edge to the rest of the forest. Keep its whole physical groups, the slots on internal forest edges and all its singles to Y. Clip the hubs as above. Every forest vertex has degree at least three in J. Hence S has at least \(|S|+1\) singles to Y, and at least \(|S|+2\) when it is a component. At most one physical incidence is lost in the S groups by omitting the edge to the rest of the forest. It is a single at its actual anchor, since the slot has positive charge. All other nonhub-root sites are full.

Identify the different retained hub roots to one fresh vertex z. If there is a duplicate, the corresponding two actual roots have a price-two opening. If there is a dyadic, it gives a simple path of that price between two **different** actual hub roots with interior avoiding all hub roots. Indeed an internal dyadic or two incidences of the same root would contradict the original physical graph. The support before identification is an actual subgraph with permitted alternative join placements. No size inflation occurred. Thus with at least three hub singles there must be an opening, by N. This includes all cases \(|S|\ge2\) and isolated singleton components.

The only case left is a cubic singleton leaf v of the forest with one forest neighbor w. If its fold has no opening, z and the anchor b at v of the omitted single to w are both bivalent, otherwise that fold gives a one-defect contradiction. The fold is a connected dyadic-free two-terminal body at z,b. Add the actual positive slot of the omitted single, retaining its anchor u in the w group, and merge u with z to force a power. More directly, before the merger u is a leaf, z bivalent and all other sites full. A length-two passage to z suffices in the common-neighbor case, and a direct edge would suffice as well. In other cases the merger is simple and the comparison holds below N, because the additional slot and u are real unused parts and the fold had no larger order than the old support. No dyadic was created by simply appending the one slot, since it meets the fold only at b. Thus an actual power-price arm from u to a hub root exists. Unfold the last visit to z and use the original slot prices.

A successful leaf producing such an arm uses only one clipped hub root on the chosen path. Its path can use at most one F leaf in that hub. Indeed if two different hub roots had been retained in the leaf fold, each had exactly one incident edge at the fold, so a path to z finishes in just one hub branch. The two singles cannot go to the same J vertex since J is simple. A low doubled leaf within either hub would have contributed at least two incidences towards z by itself, which is impossible here. A direct spoke as in the preceding section likewise uses at most one F leaf on a simple path to its root, since only one external single was kept.

For each collection of disjoint supports on forest vertices charge to each the sum of slot maxima used by it, including its clipped hub branches. Even where two switch placements would not be simultaneous, each complete slot occurs at most twice. Thus the total cost is at most \(2Bn\). Among supports with cost at most K, the graph of possible overlaps off hub roots has degree at most K. Every used F leaf of a hub costs at least one via its slot to the center. It can meet just one other support, and the only other possible common sites are the hub roots. For distinct successful spoke arms from different positions the only possible overlaps off the hub roots form a **matching**. This uses the two-arrival capacity of the F leaf and the single selected leaf per arm, not a bound on hub degree.

## Charging openings

A collection of openings disjoint except at hub roots and costing at most a fixed K each has size at most
\[
                        2(1+\lfloor\log_2 K\rfloor)|Y|.            \tag{5}
\]
For each price P, equal to a power and at least two, two openings between the same roots close a physical \(2P\)-cycle. A simple dyadic in the projected graph of distinct pairs would lift with multiplier P. The simple graph on hub roots has order below N and is therefore 2-degenerate. This gives (5). The bound remains valid up to a fixed factor if the potential overlap graph has bounded degree, by taking independent classes. All windows below are selected disjointly at the forest sites including their incident leaf pieces. Only clipped hub parts may need this thinning.

Consequently, for every \(\epsilon>0\), a disjoint family of the connected forest sets above **with openings**, of arbitrary orders has size at most
\[
                              \epsilon n+C_1(B,\epsilon)|Y| .     \tag{6}
\]
Indeed discard sets with cost above \(2B/\epsilon\) and apply (5). The count makes no assumption that the prices coincide across witnesses of different orders.

## Ordering the remaining forest vertices

Root each nonsingleton tree of \(J-Y\) at a leaf. Use its subtree of all vertices with at least one child as the backbone. Each terminal vertex of this rooted backbone together with its original children makes a set with at least two sites and at most one exit to the rest of the forest. This includes a whole two-site tree. Select these disjoint sets and all isolated singleton components. Each gives an opening.

Remove from each backbone its root, terminal vertices and vertices with at least two backbone children. The remaining positions lie in disjoint chains. Each has a parent and a backbone child. Choose one further direction, either a direct single to a hub or a single to an original leaf whose other edges go to hubs. In the leaf case test that leaf's fold. If it fails add the singleton leaf to the selected family and remove its parent from the chain. This includes all selected leaves of J degree above three. These new selections are disjoint from the previous ones.

Write f for the final number of selected sets. All have openings so (6) applies. There are at most f original nontrivial trees, at most f backbone branch vertices, and at most \(4f\) removed backbone sites altogether. The total number of children at backbone branch vertices is at most twice the number of backbone terminals, by summing outdegree minus one in the rooted trees. Thus even including unary roots and subsequent single-site removals at most \(9f\) chains remain. Arbitrarily many original leaves can hang at one parent. Their total number is at most twice the number of backbone and Y sites together: retain just their at least three edges apiece to those sites and use 2-degeneracy of J. With P remaining chain positions this gives
\[
                             n\le3|Y|+13f+3P.                     \tag{7}
\]

## The three contacts at a chain position

At each position use the left and right incidence of its backbone path, including the directions towards the removed neighbors at chain ends. Use also its chosen third incidence. This latter direction from its own attachment anchor gives an actual power arm out to a hub root by the direct or successful-leaf argument.

If the left and right contacts are at distinct anchors, their within-group turn has a unit change by [the group turn proof](weighted_second_quotient.md#every-nontrivial-turn-inside-a-group). Fix also a path inside the group from each of these two contacts to the third, allowing zero at coincidence. These are alternatives, never required simultaneously. The third contact may itself be visited on a through route.

If the left and right contacts are the same anchor b, use zero for the through turn. We need an actual power arm **from b**, which might differ from the third contact. A low doubled leaf has just one external single, so b belongs to the F-star. Clip this position to connect the chosen third incidence back to b:

* If the third contact is a low doubled leaf, keep both its inward positive edges to the F-star. Otherwise start at the third contact in the F-star.
* Keep the minimal F subtree joining the indicated anchors to b, possibly trivial. At every retained F edge assign a free join to the child end, rooting at b. Each nonroot site has two incidences on its parent edge and at least one further incidence, from a child or the selected arrivals. The root receives at least one incidence, counting the third incidence if it is based at b.

Append the chosen single and the clipped hub or the successful leaf fold with its hub. Before identifying b with the far root this is dyadic-free, since the single connecting the two parts is a bridge between them, and the retained position itself is a subgraph in a permitted layout. Every site except b and the far root is full. A direct edge or common neighbor supplies price one or two. Otherwise merging these two sites leaves at most one bivalent and forces a power passage. The order fits, since all parts were real disjoint supports with at most a hub identification and the position uses no other vertex in the leaf or hub. Every lifted choice stays off the remainder of the chain. Thus this position has a power arm from b. Use b as the effective third contact with zero end corrections inside the position.

Every nonbare slot between consecutive positions likewise offers a unit change. Charge a position for all slots of its own group, its outgoing chain slot if present and the support of its third direction, including any selected leaf and clipped hub parts. Each slot is counted at most twice. The sum of charges is at most \(2Bn\). Write \(w_i\) for an individual charge and \(p_i\) here for the power of the chosen arm at position i, so \(p_i\le w_i\). In a pair of arms the only possible conflict away from hub roots is the matching already described. This remains true after the extra clipping at b since different positions occupy different groups.

## A finite window test at bounded mean

For each fixed \(C\ge1\) there is a finite integer \(L(C)\) such that a window of l consecutive positions in a chain with
\[
                        l\ge L(C),\qquad \sum w_i\le Cl
\]
always yields a power opening between different hub roots. It uses only the two endpoint arms and the intervening chain resources. A pair whose two arms share an internal hub part is never used. These excluded pairs form a matching. All other pairs close actual cycles if the roots agree, so at a power their roots must differ.

Let \(K=\lceil12C\rceil\), \(\delta=1/(100K)\). Count a switch at every position with different left and right anchors and at every nonbare slot between successive positions inside the window. Write b for this number.

**Few switches.** Suppose \(b\le\delta l\). Removing the positions with different left and right anchors and breaking at nonbare slots leaves at most \(b+1\) runs of true consecutive bare sites. In these runs serve the sites with \(p_i\le K\), at least \(l-b-l/12\) sites in total. Choose a power D with \(4K<D\le8K\). On a run of length j record for each served position, in local coordinates starting at zero,
\[
                               i+p_i,\qquad i-p_i+D .
\]
Equality in either list would give a pair closing at twice the larger power. A cross equality would give total D. Indeed the latter fixes the ordering because \(D>2K\). The same-list hit has distinct powers and thus total at least four. If there is no opening, collisions are possible only on the exceptional matching. Each such pair loses at most one distinct value: the same-list equations require separation at most K and cannot both hold, whereas the cross equation needs separation greater than \(2K\) and can hold in only one order. There is no collision within one position. The range has at most \(j+D\) integers. This is the [signed-position argument](long_folded_path.md#counting-the-physical-collisions), here allowing distant matching partners. Summing gives
\[
                    \tfrac32(l-b-l/12)\le l+D(b+1),
\]
impossible, for example for \(l>100D\).

**Many switches.** Otherwise select at least \(b/2\) different positions, with one assigned switch at the position or its outgoing slot. Write \(K'=\lceil4C/\delta\rceil\). Keep those of cost \(w_i\le K'\), leaving at least \(\delta l/4\) positions. Remove at most half to eliminate all matching conflicts.

Lay out a through route on the window using the lower consecutive choice at every switch. Let \(F_i\) be its physical coordinate at the left contact, and let \(d_i\) be its price from left to right inside the position. The successive F's are strictly increasing by positivity of the intervening slots and have span at most Cl. Denote the two fixed prices from the third contact to the left and right contacts by \(a_i^L,a_i^R\). The endpoint corrections are
\[
                      c_i^L=p_i+a_i^L,\qquad
                      c_i^R=p_i+a_i^R-d_i.
\]
They lie in \([-K',K']\) on retained positions. Thin to a most frequent pair of corrections, then keep every other position of that class as an endpoint. Between endpoint ranks u and v there are at least \(v-u\) strictly intervening assigned switches from the skipped positions. Their independent unit gains are available in the physical connection. Thus between the selected endpoints the two arms and the intervening route realize every price
\[
                 F_v-F_u+c^R+c^L+t,\qquad 0\le t\le v-u ,
\]
where F is now read at the endpoint ranks. An intermediate switch never needs the arm of its own site. Internal sites of the two actual arms miss the entire intervening route by the group and slot construction.

After translating the first F to zero, the endpoint density among integer coordinates is at least
\[
                  \rho_0=\frac{\delta}{16(C+1)(2K'+1)^2}.
\]
Apply the [finite integer selection lemma](discrete_scales.md#integer-selection-lemma) with increment one and correction bound \(2K'\). Its exceptional number of dyadic scales is bounded in terms of \(\rho_0\). The coordinate span is at least \(\delta l/[16(2K'+1)^2]-1\). Take \(L(C)\) large enough that the number of powers from \(\max(4,4K',32/\rho_0)\) through this lower span bound exceeds the stated exception count. A power is then realized. This proves the window test with no control on the largest window slot beyond its total charge.

## Finishing the finite estimate

Use \(C=100B\), \(L=L(C)\). Split the chains into full L-position windows and leftovers shorter than L. The leftovers cost at most \(9Lf\) positions. Full windows whose cost exceeds CL cover at most \(n/50\) positions. Every other full window gives an opening at price at most CL. Its two arms cause overlaps off the roots with at most two other chosen windows. By (5) there are at most \(6(1+\lfloor\log_2(CL)\rfloor)|Y|\) such windows. Therefore
\[
                   P\le9Lf+n/50+6L(1+\lfloor\log_2(CL)\rfloor)|Y|.
\]
Take \(\epsilon=1/[100(13+27L)]\) in (6). Substitution in (7) proves (2). For example set \(K_0=\lceil2B/\epsilon\rceil\), \(C_1=2(K_0+1)(1+\lfloor\log_2K_0\rfloor)\) in (6). One may take
\[
 C(A)=\frac{100}{93}
 \left(3+18L(1+\lfloor\log_2(CL)\rfloor)+(13+27L)C_1\right).
\]

This is a finite bound for the forest part. The constants can depend very badly on A. In particular choosing A from the actual largest price without bounding it first does not give a universal order bound. Positive density of independent cycles can still occur on the remaining quotient. No unrestricted bound on that cyclic region is proved.


## Local form for a forest behind a few contacts

The same proof controls any \(U\subseteq V(J)\) avoiding the two markers with \(J[U]\) a forest. Take \(Y=N_J(U)-U\). In a bill \(T(U)\) count the maximum price of each original slot once in the following union:

* all groups at U and all single edges incident to U;
* for the arrivals of those singles in Y, the slots in the clipped hub parts described above.

If \(T(U)\le B|U|\), the estimate applies with n replaced by \(|U|\) and precisely this Y. No extra edges of Y and no comparison using a virtual edge are needed. The backbone counts use all original neighbors of a forest vertex, and projection in (5) only uses the actual roots in Y. The two cost bounds use at most twice \(T(U)\). Thus a forest with few boundary sites must either be small or have large cost at its actual contacts, even if the rest of J is cyclic.

For disjoint such sets U, the bills together cost at most three times the whole sum in (1). A single between groups is used in at most two bills. An internal slot costs once at its own group and in at most two clips at other sets, by the unique external single of a low doubled leaf and the two-arrival bound for a central F leaf. Therefore for every \(\eta>0\) one has, summing over disjoint forest sets,
\[
       \sum_U |U|\le\eta n+C'(36A/\eta)\sum_U |N_J(U)-U| ,
\]
where \(C'(B)\) denotes the bound just proved with cost parameter B, increasing B to at least one. Indeed \(a\le12n\) gives \(3\sum p_e\le36An\). Discard the sets above the indicated local mean cost first.

## Supplying a real closure inside every large triangle cluster

Assume now the stronger common circuit bound \(\sum_{e\in C}p_e\le L_0|C|\) for every simple logical cycle of G. This holds at fixed true-slot constants by the cited circuit test. It also holds at fixed child bound h: an expanded logical cycle of length j with k ordinary pieces has at most \(k+j\) paid units and total physical maximum at most \(hk+j\). For \(k\ge h\), the h consecutive pairs seed an interval of width h which absorbs all other menus by their extremes. Its surplus is at least \(2k-j-3h^2\) by the [third margin](third_margin.md). This must be negative, bounding \(k/j\) by a function of h. For \(k<h\) a bound is immediate.

The [structural result](weighted_second_quotient.md#triangle-clusters-even-away-from-equality) makes every triangle cluster with at least three triangles a fan with singleton rim groups. Every single giving a spoke or a rim edge lies on a genuine logical cycle of length at most seven. Take two adjacent spokes, their rim edge and a path of at most four edges inside the hub between the two actual arrivals. At coincident arrivals the path is trivial. The three external edges are different and the cycle lifts without repeating a vertex.

Every hub slot needed for the direct power arms to the central root also lies on such a short cycle. For a spoke landing at a low doubled leaf, its two edges into the F-star and the F path between them give a cycle of at most four edges, covering the whole clipped part. For a spoke landing at an F leaf a, this argument also covers the edge to the center if a has an incident doubling. Otherwise at most two spoke arrivals are at a, and there are at least four spokes. Use an adjacent pair along the rim with exactly one arrival at a. Their hub transit through the center includes the edge from a. It has at most four edges as before.

Consequently the clipped spoke support at each rim position costs at most \(35L_0\) (at most five slots), and the next rim edge at most \(7L_0\). Apply the window test with \(C=42L_0\) to the rim. There is only one hub root, so a power opening is impossible. Thus every such cluster has fewer than \(L(42L_0)\) rim positions, **inside an arbitrary unsaturated quotient**. This closure uses the actual hub, with no return through the marker. In the globally edge-saturated case 293 gives a single strip and hence one such fan unless J has at most four sites. With only a total mean A in that global case, (2) also suffices by taking Y to be the two markers and the hub.

[Pass 294](https://github.com/EvanDashRust/Conjecture-Killers/blob/a9e8ad0ea2b1dd081baea2ebb555951ff53b8881/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-294.md) handles mixed prices in pure strips through consecutive genuine strip bodies. The present argument does not require a common physical turn at an expanded junction. It works for the contracted quotient under the actual-minimum slack rules. It does not derive those rules at an arbitrary auxiliary folded body, a different comparison setting.

## Checks

Run `python -B check_low_forest_cost.py` and compare [the receipt](check_low_forest_cost.txt). The [finite checks](check_low_forest_cost.py) cover the weighted terminal test on small fans, simultaneous and rerooted incidence counts on F stars, chain deletion on small rooted trees, the exceptional matching in the signed lists and the price corrections at a pair of endpoints. The even-row and interval controls accompany the [bound inside a hub](inside_hubs.md). The clipping examples are abstract incidence assignments. These controls do not establish the order comparison or an unrestricted upper bound.
