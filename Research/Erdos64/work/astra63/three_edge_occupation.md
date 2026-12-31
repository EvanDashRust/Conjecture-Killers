# A long reserved cycle requires many contacts beyond three-edge attachments

31 December 2026 UTC. We extend [occupation on a reserved cycle](occupied_reserved_cycle.md) to genuine exterior components with three contact edges. A signed unit on one arm of a local tripod alone would not justify this extension. We use the incidence at **every** terminal, and mark the two other labels at a different threshold for the local image test. The analysis includes components of unrestricted physical size.

## 1. The claim

Take the ambient G, allowed damage, residual F, actual long cycle C of length \(m=n^{1-o(1)}\), and reserve of [the reserved-cycle theorem §1](occupied_reserved_cycle.md#1-claim). The reserve order is \(O(n^{1-\mu})\) at fixed \(\mu>0\), and its price interval has width tending to infinity. Allow the following to serve a site of C.

* A chord ending there.
* A connected subgraph U disjoint from C, with every vertex of U of degree at least three counting internal edges and all designated edges from U into C. All these edges are in F. Require at most two distinct sites of contact on C, or at most **three edges** to C in total. A site served is an actual contact. Use disjoint open U across the family, permitting repeated contacts of different members.

Then for every fixed \(\xi>0\) this cannot serve all but \(n^{1-\xi}\) sites of C for large n. In particular, in the undamaged case at a cycle with this reserve, more than this many sites must miss all chords and all full attached components of the two indicated kinds. Here an attached component means a component of \(G-V(C)\), with all its actual incidences. We do not need maximality of U.

This is a written statement about a cycle furnished with a specific short reserve. It is not a near-linearity theorem for arbitrary graphs lacking that reserve.

## 2. Price and geometric facts on one attachment

Discard all pieces of order at least \(B/10\), where B is the bin scale specified below, losing \(O(n/B)\) sites. Each remaining test in one piece with its at most three designated contacts is strictly below N. A component behind one vertex would give a one-defect contradiction, pruning the exterior vertex if a leaf. A two-contact component gives an ordinary column as in [the strip test](monotone_occupied_strips.md#1-data-and-estimate).


For a three-edge attachment with three distinct contact sites, denote the inward neighbors by \(a,b,c\in U\). Each turn below joins two contacts through U, avoiding the third site.

1. If the three neighbors are distinct, they all have degree at least two in U and all other sites at least three. The [unit change with a spare](spare_unit.md) gives difference one at every fixed pair, after adding the terminal edges.
2. If \(a=b\ne c\), the first two contacts have a turn of length two. There is a unit change on each of the two turns to the third contact. In fact in U the sites other than a,c are full, c has degree at least two and a at least one. If a has degree at least two use the unit test. Otherwise prune a. Its neighbor cannot be c, since the graph remaining would have just c potentially low, impossible by the one-defect test after a further pruning if necessary. The singleton case after the first pruning would violate the original degree at c. Apply the unit change between the former neighbor and c, and restore the first edge. Moreover there is an actual power path from a to the third contact: keep U and just that last edge to its exterior contact, obtaining a complete two-pole piece with terminals of positive degree.
3. If all neighbors coincide, U is the singleton, since any nonempty remainder would lie behind one site. Every pair has price two. The middle vertex has a direct arm to the third contact.

In every case **some** turn has power price. Merge the three contacts to one apex on just this attachment. A duplicate gives price two. Otherwise all vertices are full, so a forced dyadic must open between two of the actual labels. This does not give a power on a specified pair.

## 3. Separating the popular labels before inspecting the bins

Use \(0<\beta<\min(\zeta/100,\xi/10,10^{-8})\) with \(\zeta\) from [reserved localization](occupied_reserved_cycle.md#2-localizing-adaptive-price-lists). Put \(B=\lceil n^\beta\rceil\), \(M=\lceil B^{10^{-8}}\rceil\). Select one resource (chord or attachment) per site to be served on C. Keep each selected resource just once with all its designated contacts, at most m resources. Apply the size deletion above. Discard also any open U meeting the reserve, losing at most three sites per such piece and hence \(O(n^{1-\mu})\) positions. The initial real labels H include the whole reserve arc on C.


Add to H every remaining C site used by more than M selected resources. This costs \(O(n/M)\). The rest of the cycle outside the reserve is the path in bins, all labels being counted as holes at their occurrences, with no use of a label as a crossing tip. Deal with each resource as follows.

* A two-contact resource with one label gives an arm of power price from the other site to this label. This includes a chord with one labelled tip. If no contact is a label, keep its original unit or ordinary column.
* A three-contact resource with two labels offers a power between some two contacts. Take an arm if available from the remaining site. Otherwise the labels themselves have a power opening. The latter failures cost \(O(|H|\log n)\) by projection since the open resources are disjoint, and we charge the lost sites. Ignore all resources with only labelled contacts.
* A three-contact resource with one label leaves two other sites x,y. If x,y have the same inward neighbor, keep this two-step column with the power arm to the label from §2. Otherwise keep a **paid** crossing with unit variation by §2, and separately an actual approach to the label from either of x,y. Its price need not be a power. In each test only one such approach or the crossing may be taken inside this resource. The approaches use no other site of C until the label.
* A three-contact resource with no label remains for the next step.

All these choices have the required privacy between different resources. Discard resources touching a partial bin or a site chosen to open the complementary path, charging \(O(BM)\) losses by the multiplicity bound. All prices used per crossing are at most B. The total of all chosen approach and maximum crossing prices is \(O(n)\), since each resource has order counted separately and is used for only a bounded number of choices in this sum. If several ordinary arms to H are available at one site we may take one. We do not require minimality of the retained system.

## 4. Three unlabelled contacts

Suppose the three contacts are in three different bins. We show these resources cost only a power-sparse number of lost sites. Use all three possible bin pairs of a resource as its three projections. Each projection menu has difference one or offers price two. It therefore meets the small-prime hypothesis of [menu projection](menu_projection.md#1-a-projection-for-private-link-menus).


First take the resources having a bin pair of multiplicity below \(B^{.95}\) among these projections. Designate one such projection per resource. Thin to a matching of its tips losing a factor \(O(M)\), for this estimate only. By the projection bound they cost \(O(n M B^{-.00005})\) resources before thinning. Every remaining triple uses only bin pairs with large original multiplicity. The number of possible triples is \(O((1+n/B)M^2 B^{.10})\), since the total projection count at one bin is at most \(2MB\). Thus triples of multiplicity below \(B^{1/2}\) cost \(O(nM^2 B^{-.4})\).

Each remaining triple offers eleven columns in common order in the three bins after orienting them separately. Indeed thin the records there to disjoint tips by a greedy loss \(O(M)\), sort by the first bin and use the monotone subsequence theorem twice. Use [the cap operations on three intervals](three_lane_reserve.md#2-cap-operations), without requiring any sign of savings. Each pairing choice has real paths because each triple is asked to supply just one of its three possible turns. For the current tour take the co-oriented pair f, with two outer f caps and the two guards giving each middle letter L the option of its three middle caps or no cap there, as in §3 of that proof. The same changed outer pairing holds throughout. A variable pair at the middle record gives unit variation by varying just that turn. If none is variable, all three are of price two, and the cap identity
\[
                         S^L_{57}-S^L_{56}-S^L_{67}=4
\]
for the three differences from the omitted middle cap proves nonconstancy with difference gcd at most four. All diameters are \(O(B)\).

Take a maximal family disjoint by bins. Its size is \(O(n^{1-\lambda/4})\) by [reserved localization](occupied_reserved_cycle.md#2-localizing-adaptive-price-lists). At most \(O(MB n^{1-\lambda/4})\) remaining resources touch the corresponding bins. This proves the asserted deletion for all triples on three different bins.


Test all single substitutions on pairs of contacts in one bin as in [the local congruence calculation](occupied_all_spans.md#2-two-additional-fixed-pairing-tests), including all turns on such a pair in a three-contact resource. Within a single bin also test reversals from strictly interlacing pairs of **different** resources. For choosing maximal disjoint tests on single bins a three-contact resource cannot have two local pairs belonging to different bins. An unused contact, even if on the open segment being replaced, is not visited by a turn. Include all these local price lists in that calculation. Delete any bin with difference gcd between 1 and G and resources meeting it, at cost \(O(MB n^{1-\lambda/4})\) positions. We have a congruence modulus \(g>G\) at each remaining bin. A triple all in one bin is now impossible: there can be no variable turn, and three ordered contacts with all three prices two would give \(g\mid2\) by the three gaps.

A surviving three-contact resource on two bins thus has two contacts \(x,x'\) in one bin with a common neighbor a, and a third contact y in a different bin. Its local pair \(x,x'\) of price two will remain a local record. Treat both \(x,y\) and \(x',y\) as external records, called **proxies**. Each offers two steps or a menu with a unit change. No power supply is assumed on a proxy. These three records can use just one turn of the resource in a given test. There are only \(O(m/G)=o(m)\) such resources, by the [local interval count](occupied_all_spans.md#3-counting-local-endpoints). Distinct local pairs of price two on the same tips would already make a square. More generally different actual resources of the same local price one or two on the same pair are impossible, so the counting bound applies without requiring a minimal edge cover. These losses cannot simply be charged to the original polynomially sparse damage.


## 5. Which comparisons still work with these choices?

Apply the [second local test](occupied_all_spans.md#2-two-additional-fixed-pairing-tests) and [parts I–III of the external analysis](occupied_repeated_setup.md), on the complementary path of C. All activation bounds use [the reserved version](occupied_reserved_cycle.md). The local proxies make new records, with a factor at most two in per-site multiplicity. All bounds in M allow this constant. For deletions of records, discard the **whole resource** with all its contacts, charging at most three positions per deletion. For bin deletions charge \(O(MB)\) per bin. These operations may leave other list labels unused but do not add new ones. All the deletion estimates thus still give \(O(nB^{-10^{-9}})\) holes and true labels. We specify the exact uses of prices and simultaneous availability.

1. In the skipped local test, a local interval is used with a pair of external records from strictly interior positions, to distinct positions in one other bin. Its own two proxies at its boundary cannot be used, and among the two records one cannot take two proxies of the same resource since they share a tip. Each remaining price is one or two, or has a variation with gcd dividing two. Thus [conclusion (3)](occupied_all_spans.md#2-two-additional-fixed-pairing-tests) holds: at most four independent external pairs to any one bin, and no other pair disjoint in tips from an ordinary there.
2. The alternation tests and menu projections require distinct tips in every selected sublist. Use paid records as varying crossings, and use the indicated actual menu or price two at a proxy. They satisfy [the three-record savings calculation](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis). In each test a pair of proxies for the same resource cannot be used because they share y. Thinning to distinct tips for projections remains valid. When testing two ordered subintervals of one target bin, the support includes only the paths of the chosen records, never an incident edge to the unused third contact.


3. Use precisely the ordinary records of full two-contact resources as the ordinary anchors. In the star comparisons use eligible pairs from **every** ordinary anchor to each other type at distinct tips, including proxies and paid records. Keep the short unit-unit comparisons. The common direction conclusion holds at every anchor. A selected star witness need not be independent of its opposite witness, because exactly one is used. It is independent of the center and of the other star's selected pair, since all four tips on each axis are distinct in a two-swap activation. Neither ordinary price nor the signed low-cost test requires any variation at a proxy. Distinct proxy copies on a single resource remain in the same cell because both are kept or discarded together, and their y site has a unique list label after the site cleanup. In particular **both** contacts of the opposite pair are available for comparison. The unit sublist used independently by [part II](occupied_units.md) consists of true chords only.
4. The occupation proof of [part I §4](occupied_repeated_setup.md#4-two-prices-of-the-occupancy-threshold) requires some modification. We spell it out next. After that step, full three-contact resources with a true label are always treated as armed for purposes of marking positions, while the unlabelled two-bin resources still participate through their proxies in comparisons. Neither kind is counted as an ordinary anchored record in the final alignment estimate.

## 6. Temporary power offers and true station caps

In the proof of [all spans §4](occupied_all_spans.md#4-only-the-external-records-are-used-in-the-two-occupancy-tests), use only genuine external columns **other than proxies** in the low-multiplicity movement list, including the paid ones. For movement each paid one has a unit change. The \(o(m)\) individual positions on proxies and local records can all be ignored in the underfilled-block image test. Use the same popularity threshold \(K=\lceil A^{.01}\rceil\), and the same temporary set of labels, namely H together with the popular positions. The only additional power needed at this point is at a nonpopular x with a paid column to a popular site. Its third contact was already in H.


Use the three-terminal identification of §2. It gives a power from x to a temporary label, or a power between the other two labels. The latter failures have interiors disjoint off the temporary labels: they lie in different attachments and do not visit x. The fixed-power projection costs
\[
                         O((|H|+m/K)\log n)=o(m)
\]
since K grows faster than every fixed power of \(\log n\). Use only one offer at each x, and note that only one endpoint of a paid record is being asked for an offer when the other is popular. Thus the image proof including the omission near temporary labels is valid.

The resulting low-multiplicity list gives many disjoint-tip movement choices in all but \(o(m/A)\) tested intervals as before. Use the station tests with the following active origins:

* each site with a power arm to H;
* either tip of a genuine armed two-step column, but **not** an unlabelled local pair at the two feet of a proxy;
* either tip of any remaining paid record, using the available real approach to H, with no power-price requirement.

In fact for the three-column movement with middle ordinary or paid, varying that price gives gcd one or two. With middle a unit the identity also gives gcd dividing two. At such gcd any real approach in the displayed list suffices, by using the **straight** X path for the cap approaches to its initial site, so the residue is twice the arm cost modulo the gcd. When the middle column is a genuine armed two-step the separate midpoint calculation gives the residue also for step four.

A paid approach is never used with the through choice from the same record. In the candidate station's own block use it only in an end-cap test, when the station is not being traversed. In the [simultaneous selection](occupied_repeated_setup.md#5-independent-placement-of-the-stations) an individual named paid support can occur only a bounded number of times as an extra cap support, since it needs one of its two tips in the X block. It is also used only on a movement column with a tip in the block. Include all these conflicts when selecting the independent stations. This preserves the \(o(A^2)\) bound there. The same check applies on taking a Y arm in a different station application. All designated costs count at most a bounded number of times in the initial order budget.


Thus the two assertions of all spans §4 hold with the active-origin list above, and with the five independent records taken from the external movement list. The latter assertion still forces the total union of the long local intervals to have length \(o(m)\). Its proof uses the skipped local test of §5, which was unaffected even for the local pairs with unarmed proxies.

## 7. Ownership of the repeated contacts at a local interval

Keep the ordinary chains, cuts, and larger and inner clean spans of [all spans §5](occupied_all_spans.md#5-cutting-the-ordinary-chains-without-losing-the-cost-estimate), marking the active origins just specified. The compression comparison there can omit all proxy tips as \(o(m)\) individual errors, since repeated sublist ends cost only one extra site per end. Inside a larger clean span a position is therefore either incident with a local record or has an actual unit or ordinary record or is a singleton y of proxies. Here singleton refers to the side of the two-bin occurrence holding the one contact. A y of this last type has **two** proxy records in the cell, to distinct actual tips on the other axis forming a local pair of price two.

Consider a local interval of length l in a larger clean span as used in [the local repetition charge](occupied_all_spans.md#6-the-charge-for-local-holes-inside-one-inner-chain). Its strict interior has at most \(O(l/g)\) sites of local incidence by that proof. Suppose first that none of its remaining positions has a true ordinary record and there is no other such ordinary incidence in that interior. Take the maximal matching of at most four external pairs to the common other bin, counting proxy pairs as external. Apart from the four possible matched source sites, any singleton y of proxies must have **both** its partners among the four other matched sites. There are at most six distinct such pairs, since two different resources on the same local pair of price two would form a square. Thus there are only boundedly many of these singleton positions. The remaining units go to at most four sites away from the four matched sources as before. This is impossible by the price-eight projection.


There is accordingly an interior ordinary record. Every external record at another source of this interval must reach that same target by the skipped local test. No singleton y of proxies can do this at both its partners. Hence the repeated-ordinary count and the boundary leakage estimate of all spans §6 are unchanged. They use **true** powers only at unit and ordinary records. The unarmed local pairs are charged by (4) there, just like any price-two local record. The local interval coloring required reversals only at different resources, automatic since a two-bin three-contact resource supplies only one local interval.

## 8. The ordinary gap rectangles

Finally take the rectangle between two successive ordinary anchors in the inner chain. Denote by b the sum of its two closed interval orders and by a the number of sites strictly interior to the intervals with a local incidence. In addition to the old exceptions, a singleton y of proxies in a strict interior may have no unit. Such a site forces the whole corresponding local pair on the opposite axis to lie in that closed gap. Indeed compare both of its external records with the two anchors, allowing ties at the opposite contacts. The number of distinct local pairs so contained is \(O(b/G)\) by the laminar count of [all spans §3](occupied_all_spans.md#3-counting-local-endpoints), on the two axes separately. Each pair comes from at most one such resource. Thus except for \(O(a+b/G+1)\) sites the rectangle is covered by true unit records. If \(b/(1+a)\) is unbounded, these exceptions have vanishing proportion because \(G\to\infty\), contradicting [part II](occupied_units.md) on the two intervals. Consequently \(b=O(1+a)\). For \(a=0\) no interior singleton of proxies can now occur, since it would require an opposite gap of length at least G.

This is precisely the ordinary-gap input of [all spans §7](occupied_all_spans.md#7-realignment-and-conclusion). The uniform inversion rule, alignment, repeated-tip absorption, and cost argument use actual units and ordinary records only. They show that only \(o(m)\) ordinary sites remain. Active sites, local and proxy contacts, and holes together have \(o(m)\) positions. The global unit lemma now gives the required contradiction.


[Finite controls](check_three_edge_occupation.py) and [receipt](check_three_edge_occupation.txt) concern only the local label, incidence and arithmetic checks. They do not certify the order comparisons. With three contact sites but more than three actual contact edges, the first step on the inward neighbors and the temporary identified degree test would need separate arguments. The result here does not use that stronger assertion.
