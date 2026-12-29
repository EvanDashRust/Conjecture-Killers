# Aggregate exclusion for long minimum-reference cycles

29 December 2026 UTC. Written argument in the actual two-rail compression. This concerns many removal steps at once. A minimum chosen in one remaining component is compared only with closed trails available at that step.

## Graph, order and statement

Use the two common-end Hamiltonian paths of [total gap diameter](TotalGapDiameter.md). They have \(n\) shared sites, degree four except for the common end sites of degree two, positive gap prices at least \(100b\), and total gap bill at most \(nW\), with \(W\ge100b\) tending to infinity. Use the independent per-passage references at most \(21b\), all gap bits zero. In addition, each site is an actual flexible window from [flexible sites](FlexibleSites.md), with the pivot pattern retained in both rail orientations. We need the whole physical union of the rails, chosen gaps and the allowed window paths and rungs to be dyadic-free, including the additional physical paths described in the projection below.

Write \(\lambda=\log_2 W\) and choose
\[
        X=2^{\lceil\lambda^{14}\rceil},\quad
        Y=2^{\lceil\lambda^{30}\rceil},\quad
        D=2^{\lceil\lambda^{32}\rceil}.
\]
On an even graph with these edges, remove successive nonempty closed trails, always deleting **edges**. At its selection each such trail minimizes reference among all closed trails in its current connected component with reference at least a specified power of two. Require its reference to be at least \(D/2\). The powers can vary between the steps, and the minimizers need not be unique. For example if a remaining component has gap bill at least \(D\), use the greatest power of two at most its gap bill. An Euler tour is a candidate. One can stop at any time.

For every fixed \(a>0\), the total number of passages of all the removed trails is
\[
                                o(n/W^a).                           \tag{1}
\]
In particular one can remove a set of edges this small leaving only components individually of gap bill below \(D\). No upper bound on a single gap is assumed.

The exponents have slack. In this proof \(14>2\cdot6.2\), \(30>2\cdot14\), and \(32>30\). They can be changed subject to the same strict inequalities with those in the preceding estimates adjusted consistently.

## A physical power link at a double occurrence

For an arbitrary pairing of the four ports in a window, we can use two disjoint physical paths of that pairing, of combined cost at most \(10b\), with a genuine **power link** between interior sites of the two paths, of price at most \(2b\), otherwise disjoint. Here a bare unit is included as a power.

For two straight rails use those rails and one internal rung. For either pairing between rails orient the second rail so the requested paths are the two end caps. Use an increasing triple and the pivot that precedes the triple on the first rail and follows it on the second. The first triple rung closes the left cap and the last closes the right cap. The pivot joins the left cap on the first rail to the right cap on the second. The reverse placement interchanges the two roles. All these rungs may be chosen away from boundary ports. Keep cheap basic prices on the cap rungs and use an actual power on the pivot, available below twice its cheap low or at the low itself. The same price rule works for the straight case. The independent interiors of these direct slots are crucial.

In particular consider any edge-disjoint family of ordered trails, with each visit prescribing its two incident ports, including port choices inherited at cuts. A bin is a sublist of consecutive visits with its intervening gap edges. Use disjoint sublists. At each site with two visits apply the preceding realization, and at a single visit take an individual path of the prescribed pair. All resulting bins are vertex-disjoint physical paths, even when a site occurs in different lists, or twice within one list. They have at most \(3U\) physical sites apiece if the reference within a bin is at most \(U\gg b\). This follows since each gap costs at least \(100b\), each visit at most \(10b\) in this test, and the end visits add at most \(20b\). We can keep the power link at any specified site shared by two different bins. Those links form a matching with private open supports off all bins, because a site supplies at most one link. The price choices in this projection do not change the references used for comparisons of the original tours.

Here is the consequence used below. Suppose the number of bins of reference at most \(U\), for \(U=X\) or \(Y\), is \(O(nW/U)\), and the number of specified links per bin pair is at most
\[
                            U\,2^{-c\sqrt{\log_2 U}}
\]
for an absolute \(c>0\). The [power-link saving](SignedTripodSaving.md#statement) with \(B=\lceil3U\rceil\) and the ceiling of this pair bound as multiplicity gives at most
\[
                        O(nW\,2^{-c'\sqrt{\log_2 U}})              \tag{2}
\]
links for some \(c'>0\). Its hypothesis \(\log_2(2B)\le (B/h)^{.0001}\) is met eventually. This is a count of actual physical connections, not an assumption that a contracted site can be used twice as a single physical junction.

## Minimum-reference portions

At all stages the sum of the references of the removed trails and of one final Euler tour per remaining component with edges is at most \(2nW\), since gaps are used once and the per-passage charge is at most \(21b\). Call a removed trail small when its passage count is below \(\sqrt D\). The small removed trails have at most \(4nW/\sqrt D\) passages together, by the price threshold. Call the other removed trails large, and let \(m\) count their passages with multiplicity.

If a large trail \(C\) has \(l\) passages, its reference is **more** than \(l/4\) above the power used for its minimum. Otherwise the [per-passage interval](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site) realizes that power. Hence any change to a single nonempty closed trail at this stage that decreases reference by at most \(l/4\) is impossible. A proposed smaller trail need not retain every site, subject to this reference margin.

Cut the large trails into ordered portions of reference at most \(Y\). As needed use the same subdivision at \(X\). These cuts divide the visits, omitting intervening gaps that overflow the budget. Prioritize keeping a whole visit. This gives \(O(nW/U)\) portions at either threshold \(U\): close a portion when its bill plus the next gap and visit would exceed \(U\), counting each such rejected gap once and any visit at most twice, and pay an initial cut per trail. The number of large trails is at most \(4nW/D\).

No site occurs twice in a single portion. Otherwise delete the intervening closed segment between the two visits and join the remaining incidences at the common site. The saved gaps have positive price at least \(100b\), the replacement turn costs at most \(21b\), and the loss is at most \(Y+O(b)<l/4\). The remaining closed trail is nonempty since the original reference is much larger.

For any two contacts in one portion, its segment obeys the shortest-path comparison against any trail outside \(C\) available at this step. Indeed, replace that segment by a proposed shorter connection. New incidences at the ends cost at most \(42b\) and the total possible decrease is below \(l/4\). When the connection visits other sites of \(C\), its edges must be disjoint from \(C\). The original and new traversals at any retained common site use complementary ports, with independent reference charges, so no internal turn corrections are needed. The replacement is one closed trail. Thus the coordinate and closing estimates of [geodesic contacts](GeodesicContacts.md#geodesics-in-the-compressed-graph) hold with error \(100b\), directly by the same two-end calculation. An edge-disjoint later trail meeting \(C\) is in its current connected component at this step. No use of a previously removed edge is permitted in this comparison.

## Which occurrences can be numerous

For \(U=X,Y\), an earlier portion and a later edge-disjoint trail portion of reference at most \(U\) have at most
\[
                          U\,2^{-c\sqrt{\log_2 U}}                 \tag{3}
\]
common sites, reducing the absolute constant \(c\) as needed. The later portion need not itself be a minimizer. Apply [the metric estimate](GeodesicContacts.md#a-metric-estimate) to its ordered contacts \(y\) with coordinates \(x\) on the earlier portion, using a dyadic containing interval of size between \(2U\) and \(4U\), and \(A=C_0 b^5\) sufficiently large. The two-trail closure contains the intervening visits, hence the required even prices. Omit the bounded number of endpoints if necessary. Here \(\log b=o(\log U)\), giving (3) from that estimate.

Two distinct portions of a **single** large \(C\) also satisfy (3) for shared sites. If two sites occur in the same order, the cyclic order on \(C\) is \(x,y,x,y\). Delete the two intervening \(x\)-to-\(y\) segments inside the portions and join the two retained arcs by changing the turns at \(x,y\). This gives one closed trail, with reversed traversal of one retained arc if necessary. At least two positive gaps are saved and the two new turns cannot cancel the saving. The decrease is at most \(2U+O(b)<l/4\). So the order is reversed. In this case the two segments between any pair of shared sites close a genuine trail with reference equal to the sum of the two segment costs up to \(O(b)\). Order the contacts along the first portion and in reverse along the second. Take \(y\) equal to the sum of their increasing coordinates and \(x=0\) in the metric estimate. This proves (3) also in this case. This step has not compared a portion of \(C\) against a path reusing edges of \(C\).

It follows from (2) at \(Y\) that the sites of two large-trail visits are negligible. In the following proof write
\[
                          \mathcal E=n\,2^{-\lambda^{6.5}} .
\]
All counts described as negligible are \(O(\mathcal E)\). A site shared with a small removed trail costs one of its passages, also negligible.

Choose one Euler tour on each terminal component with edges, meaning a component remaining after all the removals. Those of price greater than \(X\) have together only negligibly many contacts with large trails. Indeed cut those terminal tours and the large trails at \(U=X\). The initial cuts for these terminal tours are affordable by the price lower bound. Every shared site between the two families satisfies (3) on its bin pair by the earlier-trail comparison. Apply (2) and use \(\sqrt{\log_2 X}\ge\lambda^7\).

## Short terminal tours meeting different portions

Return to the \(Y\)-portions of the large trails. We claim that terminal tours of price at most \(X\) which meet at least two distinct such portions also have negligibly many contacts in total. For each such tour select two of the portions it touches, calling the earlier \(A\) and the other \(B\). If they belong to the same original trail choose either designation. Fix contacts \(a\) in \(A\), \(b'\) in \(B\) of this tour. Each contact has precisely one occurrence on a removed trail and one on a terminal tour. Color whole \(Y\)-portions independently red or blue, keeping a quarter of the specified tours or more with \(A\) red and \(B\) blue.

Retain the red portions unchanged. Insert each kept terminal tour into its blue portion at \(b'\), replacing the two traversals there by the two joining turns. The result in each blue portion is a single ordered trail. One visit at a boundary carries its prescribed incidences as before. Insertions are edge-disjoint and all their anchor sites are distinct. The sum of blue bills remains \(O(nW)\) since each additional tour is used once and each insertion changes two turns. Split the augmented blue trails again to reference at most \(Y\), paying \(O(nW/Y)\) bins in total including the red portions. At the specified site \(a\) there is a power link from the red bin to the augmented blue bin. Use only **one** such link per kept terminal tour.

For a pair of these bins coming from different original large trails, (3) follows as before. The augmented blue subtrail uses only the later large trail and terminal edges, all available in the earlier comparison, and is edge-disjoint from the earlier trail.

Consider instead a fixed pair of bins from different portions of the **same** original large trail. The selected contacts on the red side are \(a_i\). The blue-side occurrences lie on the inserted tours with distinct anchors \(b'_i\) in the original blue portion. They inherit their anchor order, even at a subdivision. Each provides an actual travel option from \(a_i\) to \(b'_i\) of reference at most \(X\) along its own terminal tour. Different options use different terminal tours and none uses an edge of the removed trail.

Keep a subfamily at rank separation at least \(\lceil100X\rceil\) in the original red and blue lists. This costs a factor \(O(X)\) by distinctness. If two retained pairs are co-ordered on the original cycle, use their terminal connections to replace the two short intervals in the two portions. As in the \(x,y,x,y\) test this is one closed trail. The saved bill exceeds the two new costs and the four endpoint turns. Its decrease is at most \(2Y+O(b)<l/4\). Internal visits at other contacts of the old cycle are allowed because the extra paths are edge-disjoint and the ports are flexible.

Thus the retained pairs have opposite order. The two intervening arcs on the original portions and the two terminal connections now give closed trails with error \(O(X)\) from the two-arc coordinate difference, and at least the intervening number of visits. Use the reversed-list metric estimate above with \(A=C_0(X+b^5)\). It bounds the retained count as in (3) at \(Y\). The initial thinning factor \(O(X)\) is absorbed by decreasing \(c\), since \(\log_2 X=o(\sqrt{\log_2 Y})\).

We can therefore apply (2) at \(Y\) to the chosen power links. Multiplying the result by four and by \(O(X)\) contacts per terminal tour still gives \(O(\mathcal E)\). This proves the claim.

Also set aside every terminal tour of price at most \(X\) meeting a small removed trail or either of the original common end sites. The total number of its contacts on large trails, summed over all these tours, is \(O(X(2+nW/\sqrt D))=O(\mathcal E)\) whenever any large trail is present, as then \(2n\ge\sqrt D\). In particular the argument counts physical visits in these exceptional tours, not the number of disjoint transfers one could realize at a hub.

## Applying the contact and three-strand estimates in aggregate

Suppose (1) fails. Absorbing fixed factors in \(a\) take \(m\ge n/W^a\). Regard the \(Y\)-portions of the large trails as an ordered family of paths with **separate** rank axes. Their total number of sites counted with multiplicity is \(m\). The number of axes is \(O(nW/Y)\). Mark as exceptional their end sites, common end sites of the original graph, repeated large-trail sites, sites meeting small removed trails and all contacts of the exceptional terminal tours in the preceding arguments. There are \(O(\mathcal E)\) exceptional occurrences. A site of \(H\) accounts for at most two visits. Every other occurrence belongs to a single terminal Euler tour of price at most \(X\) whose contacts with the removed trails are all on this same axis. Each such retained terminal component meets no deleted edges except at its own contacts with that axis. It contains no original common end site. Use only those retained components which have contacts.

Here are the transfer details for [the total-bill proof](TotalGapDiameter.md). They allow many reference axes and prevent a comparison across different minima.

* On each axis and each retained component the two-end comparison, reference error and scaled true interval are the same as there. The axis diameter in reference is at most \(Y\), and any change using the terminal tour was available at the earlier step. The minimum above a power gave the coordinate bound locally, without requiring the entire removed trail to be geodesic. Every final insertion or subchain test is an actual closed trail, with no minimum comparison required.
* The total of axis bills is at most \(2nW\), and the sum of retained terminal prices is at most \(2nW\). Use rank blocks independently on each axis, with the same \(\lambda,K,V,J,r_j,R_j,g_j\) as there and initial origin at the first contact position of the axis. The regularity count sums over all axes by the total bill. Estimate (1) of [that proof](TotalGapDiameter.md#regular-blocks-and-long-components) sums as well, since each retained terminal tour belongs to just one axis. The first and last contacts on one ordered tour can be omitted in that estimate as before.
* Forbid a whole block if it contains any exceptional occurrence. Final incomplete blocks and these new exclusions altogether cost \(O((J+1)R_J(\mathcal E+nW/Y))=o(m)\), since \(\log_2 R_J=O(\lambda^{6.2})\). The growth assumption on order holds because \(2n\ge\sqrt D\). Nested central margins are aligned separately on each axis. Choose one representative in its own axis for each retained tour. The total charge at the first level is at least \(m/2\) by the same argument. The coarsening potential, charge distributions and medium insertion argument use total masses, uniform over axes, and produce one admissible block on one real axis.
* In that block, if two cuts are uncovered, include all terminal components meeting the intervening sites and those sites themselves. Every such component has all its contacts inside the cuts. There are no other incident removed edges at its internal sites. Each intervening site has just the two incidences of this axis and its two residual incidences. Thus the set has just two outgoing edges of the **original** \(H\) and avoids the two common end sites. This violates the four-edge test. The block avoids both ends of the portion, so both outgoing edges exist.
* The rest of [the three-strand proof](TotalGapDiameter.md#retaining-enough-visits-in-three-strands) takes place entirely inside this one axis and its own retained terminal components. The other axes play no role. All tours being inserted use their genuine original edges. This gives a forbidden dyadic.

This proves (1). If removals are continued whenever a component has gap bill at least \(D\), all remaining components have gap bill below \(D\). Their number need not be negligible at that same scale. The conclusion alone supplies neither a bound on their combined order nor an unconditional elementary upper bound on the original circumference.

[Finite replay](check_aggregate_cycles.py) checks the power-link geometry and the local crossing substitutions. [Receipt](check_aggregate_cycles.txt). This is a written reduction with finite controls, not a formal verification.
