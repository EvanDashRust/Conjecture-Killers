# Upgrading the three-contact test from edges to small ports

31 December 2026 UTC. This extends [three-edge occupation](three_edge_occupation.md). We handle a six-cycle neutral crossing, and also let one of the three exterior sites have arbitrarily many edges into the resource when the other two have a single incidence each. The proof pays for conflicting power choices by **repetitions at the same tip**. It keeps distinct resources disjoint off the cycle.

## 1. Allowed three-site pieces

In the statement of [three-edge occupation §1](three_edge_occupation.md#1-the-claim), also allow any connected U with exactly three distinct sites of contact, whose numbers of incidences into U belong to either class below, in some order.
\[
                  d_1,d_2,d_3\le 2,\qquad\text{or}\qquad
                           d_1=d_2=1.                            \tag{1}
\]
All interior sites are full counting just U and the designated incidences. Other orders, labels, and damage are as in that statement. Then the same conclusion holds, excluding coverage of all but power-sparse sites of the long cycle.

Use the previous selection and order cutoff. One can take the initial resource cover inclusion-minimal, so each selected resource covers at least one previously uncovered site when added to all the others. In particular the number of selected resources remains at most m. The proofs below do not require an upper bound on incidence at a site summed over different resources. All local comparisons after the cutoff are strictly below N.

## 2. Classification of one turn

A turn between two contacts x,y avoids the third z, and uses U between x and y. Call a turn varying when there is a price difference one or two. If \(d_z\le2\), then the turn varies or it has a single price two or three. In the latter two cases \(d_x=d_y=1\).

Indeed in U with x and y joined by all their actual incidences, keep the through core, the union of simple x,y passages. Every contact incidence lies on one, since U is connected. Any omitted open component hangs at one joint by the block tree. It must have at least one incidence into z in the original resource, or the one-defect comparison, pruning a possible leaf joint, would fail. Consequently the core has at most two bivalent sites apart from x,y. Each needs a direct incidence to z or an omitted part consuming at least one of the two incidences there.


Any nonbridge block on the through chain now gives the indicated variation by [the two-spare theorem](fixed_two_spare_step.md) on its two chain contacts. All its other sites have their core degrees in that block. Otherwise the through core is a path with at most two internal vertices; it cannot be a single edge since all turns go via U. This proves the classification.

In the length-two case let a be the common neighbor. The part from a to z has full internal degrees and positive terminal degrees, so gives a power arm there. The two other turns both vary unless U is just a, in which case they both have price two. To check the nontrivial case, in U with z restored take the a,z chain. It has no hanging piece and any nonbridge term gives a unit change by [the spare theorem](spare_unit.md). A pure bridge chain would be a single direct edge by fullness. Prefixing either unit from x,y proves the assertion.

In the length-three case both internal sites need an incidence or approach to z, so \(d_z=2\). Then the other two turns both vary by the classification: a constant option would require \(d_z=1\) since z is now one of their two ends. In particular an attachment with all three contact counts at most two either has all turns varying, is the singleton, or has exactly one constant turn and both others varying. The turn of price three between contacts at path distance three is **not** charged as a local change.

### Two omitted leaves

More generally whenever \(d_x=d_y=1,\ d_z\ge2\), each of the two turns to z separately supplies a power. To see this for x,z, omit y and identify x with z. A common neighbor gives price two. Otherwise the merger has degree at least three, with only the former neighbor of y possibly losing an incidence away from the merger, and it retains degree at least two. A forced dyadic opens into the required turn, since use of the same original end would give a forbidden cycle. For \(d_z>2\) both turns to z vary as well, by the classification when the omitted leaf is x or y.


We do not assert either disjointness of these two power choices or an additional odd alternative at price two. Neither path is a unit, so both powers are even. At any three-site piece, merging all three terminals still gives a power between **some** two different genuine contacts. A duplicate is already a path of length two; without a duplicate the merger is full, and any forced cycle that uses just one original terminal would have been a real dyadic.

## 3. The table with labelled contacts

Use the true H, including high-incidence sites and the reserve arc, of [the three-edge proof §3](three_edge_occupation.md#3-separating-the-popular-labels-before-inspecting-the-bins). A site counts the different selected resources using it for this high-incidence cutoff, not the number of edges in a single one. Each resource has at most three distinct contact sites.

* With two contacts in H use the preceding three-way identification; power openings between two H sites are paid by projection as before.
* With just z in H, when \(d_x=d_y=1\) and \(d_z\ge2\), take the power arms from x and y to H. They can conflict **within this pair**, which is permitted by the image tests; there is no simultaneous demand on that resource. If instead \(d_z\le2\), use §2 to take a paid varying crossing, or the two-step crossing with an actual midpoint power arm. A three-step constant turn was already handled by the preceding rule. These cases cover (1). Paid means the two endpoint approaches are actual paths to z avoiding the opposite tip, with no claimed power at a specified end.
* For the temporary label test, when the opposite tip of a paid crossing is added to the temporary labels, merge all three as above. The power between two labels avoids the remaining tip: merging all terminals ensures that every opened path has no other terminal internally. The same projection count and exclusions thus apply even when the remaining tip has several incidences.

These cases use each individual restoration just as in [the station test there](three_edge_occupation.md#6-temporary-power-offers-and-true-station-caps). For the extra paired arms use their prescribed conflict record in simultaneous station thinning. Only one arm at any one site is needed.


## 4. A piece with no labelled contacts

For three different bins the removal in [the three-edge proof §4](three_edge_occupation.md#4-three-unlabelled-contacts) still works. At least **two** of the three bin pairs have a crossing menu with no odd common prime, because we have either two varying turns or the singleton. Use just these good incidences in deciding which projections are thin. If any good projection is thin, charge it as there. Otherwise two heavy pairs suffice for the count of triples: at their common bin the two other bins each come from the list of at most \(2MB^{.05}\) neighbors, allowing any of the three choices of common bin. At the repeated triple, the middle record offers difference one or two on a letter, or all its turns have price two. Therefore the middle-cap alternatives always give the required small gcd at a fixed changed pairing. No ordering of the other two preferred turn labels is assumed.

A varying turn with both tips in one bin is excluded on surviving resources by the local congruence test. Thus no unlabelled triple can lie in just one bin, by the same three-price calculation for the singleton. If x,y lie on one bin and z on another, then we have one of the following:

1. The three-edge cases with local pair of price two, treated by [the original local pair and proxies](three_edge_occupation.md#4-three-unlabelled-contacts). We use this case when \(d_x=d_y=d_z=1\).
2. We have \(d_x=d_y=1,\ d_z\ge2\). Indeed if the omitted site has at most two incidences, its nonvarying local turn requires two leaves. If it has more use (1).

In case 2 **ignore** the x,y turn after this first test. Use the two actual crossings \(x,z\) and \(y,z\), which we call linked. Each is varying and offers a power at least two. Keep both, including when x,y are adjacent. Each counts as an ordinary comparison anchor but needs special treatment in the image and aligned counts. We do not use a maximality or a minimum gap for a linked pair.


## 5. Checks on different uses

A linked pair shares its opposite site. No activation with distinct contacts can use both its records at once. A star can use two witnesses sharing a contact in the tests separately. At the common center or at two different activated stars the actual selected records have no such conflict. In particular every inter-bin projection, alternation, skip, two-swap and cell ordering test goes through as in [the three-edge proof §5](three_edge_occupation.md#5-which-comparisons-still-work-with-these-choices). The local test of [all spans §2](occupied_all_spans.md#2-two-additional-fixed-pairing-tests) is used thereafter only on true local records retained as such. In particular it never charges an ignored long x,y turn as if its local height were two. If a deletion affects one of the linked records, delete the whole resource. The extra factor is bounded because there are only two exterior records. No paired support is required in two different simultaneous activations.

In the temporary high-degree cutoff for movement, a link to an added label gives a power to it. If both wings are used as offers, these have distinct origins, since an origin initiates only one selected offer. Put them in one conflict pair. The only possible common internal sites of their paths are off the rows, and there is no claim on simultaneous use. The power offers in the same attachment may have the same price. For the stationary spacing argument this resource can occur only from one of its three tips, or in the hull of one of its crossings. Add these possible contacts in counting conflicts in [part I §5](occupied_repeated_setup.md#5-independent-placement-of-the-stations). This gives the same order bound \(O(KD A^{11/10})=o(A^2)\) using the symbols there, since there are at most two crossing choices of tips per resource. In any one detour or one cap from the movement triple only one of the two wings is present.

The orientation argument allows a linked record to be a comparison anchor. Its variation is real. In the coloring and order conclusions, throw out an entire resource whenever the listed cleanup would remove a link at any one endpoint. A pair of remaining links then has the same cell because the common site has only one list label. All other estimates to [all spans §5](occupied_all_spans.md#5-cutting-the-ordinary-chains-without-losing-the-cost-estimate) were linear in the total order or incidence count, including all charged prices up to constant multiplicity. These requirements still hold.


For the coordinate compression (5) there, in each sublist choose the same columns as before. In the presence of the paired conflicts, at most one image in four can be lost at each pair of distinct chosen sites. In fact the sum of the two images at a column of combined coordinate \(x+y\) is twice this coordinate plus the shift. Two different Y sites with weakly ordered X coordinates have different combined coordinates. Thus use \(3/2\) in place of 2 on the left of \(2\sum y\le\sum(x+y)+o(m)\), which still proves (5). The estimate for the cost omitted at the sublist ends is unchanged.

In [the local repetition test of all spans §6](occupied_all_spans.md#6-the-charge-for-local-holes-inside-one-inner-chain) and [its proxy qualification](three_edge_occupation.md#7-ownership-of-the-repeated-contacts-at-a-local-interval), include linked records among ordinary ones. The skipped local interval excludes every independent pair of external records on the common opposite bin containing an ordinary. Thus a single ordinary still forces all but its one source to use the same target. Units to one target alone can cover at most \((l+8)/2\) of the l sites counted there. Each selected linked record supplies a real power to that common site, with the paired qualification. The \(3/2\) image count instead of two still gives \(l=O(1+\sqrt w)\). The other local interval charges there, including the payment of the number u of sites with local incidence by the number e of repeated tips, remain valid:
\[
                             u\ll e/G+1+\sqrt w .               \tag{2}
\]
Here w is the order and bill of the larger clean chain, counting both linked maxima if applicable. This adjustment has no effect on the sum-of-weights bound. The unit rectangle comparison of [the three-edge proof §8](three_edge_occupation.md#8-the-ordinary-gap-rectangles) applies between successive ordinary anchors including the linked ones, with unarmed weak proxies handled as there.


## 6. Enough images for the final aligned test

Use the last list in [all spans §7](occupied_all_spans.md#7-realignment-and-conclusion) on the inner chain. Its order v counts the two rail orders. The weakly increasing columns cover all but \(h'=O(u+1)\) positions. The list retains all ordinary anchors, including the linked ones. Let \(e'\ge e\) count repetitions summed on the two rails. Distinct resources on the same pair of tips need not be coalesced. Their nominal images obey the same noncollision rule: equal powers on two such crossings would double to a forbidden cycle, since two distinct units are impossible. Within a linked pair the tip pairs are different.

Choose a power at each column and omit prices above \(K'=\lceil\sqrt w\rceil\), at cost \(O(\sqrt w)\). With an even shift power \(4K'<S\le8K'\), place the two images \(a+p,\ a-p+S\) at the sum a of the tip coordinates of a column of power p. The total capacity is at most \(v+O(\sqrt w)\). As observed above the paired conflicts can lose at most one image apiece. In fact their losses sum to at most
\[
                              2e'/3+h' .
\]

To see this, charge each conflicting pair to its **shared** site, so its two opposite tips differ. If a site has t columns on the original list, before price omission, at most \(\lfloor t/2\rfloor\) such conflicts are charged there. For \(t\ge3\) this is at most \(2(t-1)/3\). When \(t=2\) and the opposite tips are consecutive, both chosen powers are even, as noted in §2. Thus the two image pairs have opposite parity and no collision is possible. When \(t=2\) and the opposite sites are farther apart, every site in that open gap on the opposite row is uncovered. Indeed weak order forces any column there to have the same shared site. These gaps charged to different shared sites of one row are disjoint. Counting the two orientations charges h' in all. This proves the loss estimate.


It follows that
\[
                 v-h'+e'\le 2\#\text{columns}
                         \le v+O(\sqrt w)+2e'/3+h'.
\]
Absorb the term \(O(e'/G)\) using (2). Then \(e'+u=O(1+\sqrt w)\). Drop all columns at repeated tips. Every surviving linked record has lost its partner **outside the inner chain**, since both were ordinary anchors. Such a singleton occurs only at a boundary coordinate of this chain: in the full ordered anchor list of one cell the partner had the very same coordinate on the shared side, and our list was a consecutive sublist. At most four such surviving columns remain since no repeated tip survived. Drop those too. Thus every column left for the [quadratic test](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence) has exactly the required menu; a bare price two alone from a linked record has not been passed to that test. The final estimate \(v=O(1+w^{3/4})\), summation and unit contradiction are as in all spans §7. This proves the claim.

[Local checks](check_three_small_ports.py) and [receipt](check_three_small_ports.txt) test the case distinctions and paired loss. There is still no unrestricted bound. In particular when a third site has more than two inward incidences and just one of the other two sites has one, a missing wing power is no longer supplied by this comparison. The same obstruction occurs with two two-incidence ends and a high third.
