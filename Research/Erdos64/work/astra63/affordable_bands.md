# No linear bank of short rungs on two tracks with a sparse ordinary prefix

31 December 2026 UTC. The estimate works on **nonmaximal** tracks, counts linkage prices only below a cutoff, and allows arbitrarily many rungs in one component. The two missing ingredients are local replacement of a long bypass by a short one and a charge for many rungs touched by the same bypass. The global bound used in their proofs is for arbitrary simple logical paths, with their true slot maxima.

## 1. Conditions and statement

Take a rigid opening of an ordinary derivation below the one-defect minimum N. In its completed simple 3-connected graph R let e be the incoming marker and g a second marked edge, disjoint from e. Work on \(G=R-\{e,g\}\) with the actual whole slots. A linkage is two vertex-disjoint paths from the e ends to the g ends, in either pairing. Prices are **sums** of actual physical lengths, with neither marked edge charged.

Let \(H\to\infty\). Assume the following.

* Every simple logical path of G has sum of slot maxima \(O(H)\). Every simple logical path of \(o(H)\) steps costs \(o(H)\) at true minima.
* The minimum logical distance to any specified nonempty set is \(o(H)\) from any one vertex of G. Here G is connected by 3-edge-connectivity. This property actually follows from the maximum assumption by [sparse logical detour](sparse_logical_detour.md#statement), since only the four ends can lose stars.
* There is a reference linkage P,Q at a realized total price at most \(H/8\). Of all the linkage prices in \([1,H]\) only \(o(H)\) different integers occur.

For fixed D every vertex-disjoint list of rungs between P and Q with physical options of cost at most D has size \(o(H)\). A rung is a simple logical path whose only rail sites are its two tips, one per rail. Direct edges count. There is no upper bound on the maximum price of a rung and no restriction that the rungs use different off-rail components.

The conclusion includes **every order**, by §5 below. It also covers a strictly increasing list of rungs of arbitrary prices. Orient both rails from e to g. For such a list a simple zigzag path can use every rung in order, alternating rails. Thus their summed maxima are \(O(H)\), and a list of linear size would have a linear sublist with uniformly bounded prices.

In the application to [the sparse flank](sparse_ordinary_flank.md), choose g as the slot of the inserted run at the earliest offset of a consecutive pair inside it. The containing Y has maximum through cost \(O(H_0)\), where \(H_0\) is the cutoff in that note. Every simple logical path has total maximum \(O(H_0)\) by [the cycle cover](sparse_rigid_sealing.md#2-a-large-raw-in-a-short-expensive-passage). Short minima follow from [the qualified comparison](shadow_prices.md#6-short-physical-minima). Take \(H=H_0/2\). Removing the passage of g in the new Y traversal leaves P,Q of total at most \(H_0/128+o(H_0)\). Every linkage gives an actual terminal passage with either g choice and the common exterior into X, so the parity shortage in X implies the required ordinary shortage with multiplicity at most two. If e,g meet, one track is trivial and a matching has size at most one anyway.

## 2. Resource intervals and short representatives

Assume a strictly increasing list of \(n=\Theta(H)\) bounded rungs, thinning first so \(nD\le H/16\). Fix the bounded options and the actual unit realizations of the two rails. Give each rail site the rank of the last rung tip at or preceding it, or zero before the first tip. Here and below the ranking is on logical sites. A resource is a nonrail edge between rail sites or a component off the two rails with its incident edges. It has an interval \([a,b]\) from the least to the greatest rank of a contact. A proper passage in a resource joins two different rail sites with open interior off the rails and uses no rail edge. A resource with \(a<b\) supplies such a passage between the extreme ranks.

We will use the following two facts about proper passages.

1. For disjoint closed intervals of ranks with proper passages joining their extreme ranks on the two rails, passage interiors private, their physical costs sum to \(O(H)\). Indeed, separate same-rail choices on each rail and crossings. The first two lists give simultaneous replacements on the respective single rails. The crossings have a common order in their two tip lists, so one zigzag can use each in full. All three are arbitrary simple logical paths.
2. If **one** resource has rank span \(\Omega(H)\), some proper passage within it has span \(\Omega(H)\) at cost at most \(H/16\). Use an extreme passage at minima. Each slot has minimum \(o(H)\) by hypothesis. Split the passage into boundedly many successive pieces of cost at most \(H/32\) using its \(O(H)\) total cost. At each division site take a shortest logical path to the two rails, stopping on first hit. These approaches cost \(o(H)\) at minima, and all their internal edges lie in the same resource. Use trivial approaches at the ends of the whole passage. The sequence of resulting contact ranks has total displacement \(\Omega(H)\). Some consecutive pair thus has rank difference \(\Omega(H)\). Join the contacts by the two approaches and that one piece, erasing loops. All visits except the two ends are off the rails. The result is the required passage.

In the second fact the two approaches are not assumed disjoint. Only one passage is produced from that resource, and after loop erasure every used slot is taken at most once.

## 3. Interference of a bypass with selected rungs

Consider any list of proper passages L from §2 with disjoint closed **passage** rank intervals, one per resource, such that their entire **resource** intervals are also disjoint. Singletons of the list are allowed. Write s for each passage's absolute rank difference and suppose \(s\ge 20\). Only fixed simple paths inside the selected resources are being used. For each passage count the strictly intermediate rungs meeting it internally.

For passages meeting at least half of their strictly intermediate rungs, the sum of their s is \(o(H)\). Otherwise the total number of such hits is \(\Omega(H)\). From the P tip of each hit rung follow its fixed physical option to its first logical hit on its L. These initial arms of length at most D miss L before the hit, and different arms have different hits. A first physical hit inside a slot before the first logical hit is impossible, since traversing that slot would share the earlier pole. All arms reaching one L come from its own resource. Thus the systems for different L are disjoint off the rails.

Order each list of hits along L and group them in consecutive triples, dropping at most two per L. This gives \(\Omega(H)\) triples because there were at least nine hits on every such L. The sum of the physical lengths between the first and last hits of the triples is \(O(H)\) by §2. Thus a linear number of triples have these lengths bounded by one fixed constant. In each, the three arms and the portion of L between their hits give a tree with the three P tips pendant. The distances between its leaves cannot all equal the respective P spans. Indeed the two distances via the middle P tip sum to strictly more than the distance between the outside P tips. Keep one changed pair per triple.

The resulting proper P-ears have bounded cost and are disjoint, including their tips. They miss Q. Thin to a fixed small positive fraction so all prices in their entire union with P, plus the original Q cost, are below H. Thus [bounded changes on an arbitrary path](short_path_changes.md#1-bounded-changes-at-distinct-positions) give \(\Omega(H)\) different affordable linkage totals. This proves the claim. The argument does not require that the new ears giving these prices retain the chosen L as a through path.

## 4. Bypassing many ranks and using the local test

For the other passages of §3 at least half of the strictly intermediate rungs are disjoint from the chosen passage. Suppose each passage costs at most \(H/16\). We show that the sum of the spans s in this second class is also \(o(H)\).

Group the passages into boundedly many batches, each of summed cost at most \(H/4\), by §2 and the bound on individuals. In a batch, use the [rank bypasses](monotone_track_bands.md#2-long-rank-intervals-in-an-increasing-list), recalled here because a passage can lie in the resource of many of the rungs it bypasses.

* If both contacts lie on P, install the passage as a P bypass. On Q use selected pairs of the available intermediate rungs with their P intervals, and similarly with P,Q exchanged.
* If the passage joins P at the smaller rank to Q at the larger rank, go from P to Q on it. From Q to P use the last available intermediate rung and continue along P. Use pairs of earlier available rungs to detour on Q through the freed P intervals. Exchange P,Q for the other orientation.

In either case partition the remaining available rungs into consecutive triples. For a pair i,j with fixed prices \(p_i,p_j\) the change on Q is
\[
                 h_{ij}=p_i+p_j+\operatorname{dist}_P(i,j)
                                    -\operatorname{dist}_Q(i,j),
\]
using physical distances along the held rails. In a triple \(h_{ik}=h_{ij}+h_{jk}-2p_j\), so one of the three changes is nonzero. Select it or leave the rail unchanged. There are \(\Omega(s)\) independent choices of this kind since \(s\ge20\).

They concatenate in rank order even if the downstream rail assignments get exchanged. No other selected passage can meet any used rung, because a rung in its resource would also have its rank in that other resource interval. Each installed passage misses every rung actually used in its own rank interval. The rail portions are used at most once. The total price of every such choice is at most \(H/8+H/16+H/4\), charging the original rails, **all** the rungs and the passages respectively. Distinct integer sums give at least one more price than the number of independent nonzero changes. This proves the stated \(o(H)\) bound on summed s.

By the second fact of §2 and §§3–4 applied to **one** passage, no resource has span \(\Omega(H)\). Select disjoint resource intervals of spans at least 20 greedily in decreasing span. Keep one extreme passage per selected interval. By the first fact of §2 only boundedly many such passages can cost above \(H/16\), and each of these has rank span \(o(H)\). All other spans have sum \(o(H)\) by the two preceding tests. The union of **all** resource intervals of span at least 20 consequently covers \(o(H)\) ranks, by the threefold enlargements of the disjoint selection.

Partition the interior ranks into successive groups of 400. Only \(o(H)\) groups meet that union. On every remaining complete group use its two entire rail intervals and the full resources with every contact there. The [local exact-height contradiction](monotone_track_bands.md#3-a-local-interval-cannot-be-rigid) gives at least two different totals for local disjoint through linkages. This part of that argument uses 3-connectivity of R, no bare squares or octagons, a nonconstant menu at every nonbare slot and the absence of long resource intervals touching the group. In a supposed exact group every local linkage already has equal price, giving the needed local optimality. Global maximum tracks are unnecessary.

Use the local maxima simultaneously. They sum to \(O(H)\) by the two resulting simple paths and the arbitrary-path assumption. Discard the bounded number exceeding \(H/16\) and group the rest into boundedly many batches of summed maxima at most \(H/4\). The changes in any batch are simultaneous with fixed rails elsewhere, again giving only \(o(H)\) independent nonzero changes. This contradicts the linear number of groups and finishes the increasing-list case.

## 5. Passing to an arbitrary order

Suppose instead there are \(\Omega(H)\) bounded rungs in a matching in any order. Pass to a common physical price, losing only a fixed factor. Thin again to \(nD\le H/16\). Every disjoint linkage in the union of the two rails and these particular rungs has total below H.

Use [inversion deletion](ordinary_repeated_vines.md#2-deleting-inversions). In the displacement algorithm a pivot block of displacement d consumes at most \(4d+1\) records. Its d partners are strictly inverted against it. With the pivot used for one path, the other uses the [two-rail count](power_rail_count.md#1-statement-and-the-only-pair-test) on those d partners, supplying at least \(\rho d\) different totals with \(\rho>0\) absolute. The pair condition holds for **any common price**, since the P tips differ. The ordered blocks concatenate, so blocks supplying more than one total consume \(o(H)\) records altogether by the affordable count. Each other block has bounded displacement. One pivot per such block gives an increasing list, hence by §4 there are only \(o(H)\) such blocks. The remaining ordered list has size \(o(H)\) as well. This is a contradiction.

For the sparse-flank application there is an immediate further consequence. In every matching between these P,Q there are only \(o(H)\) rungs containing any nonbare slot, by [two-rail tails](two_rail_tails.md#1-statement) and the fixed-D result, taking D large and then passing to the limit. This is independent of degree. Hence a linear crossing matching, if it exists, has almost entirely bare rungs, with lengths diverging in density. Rungs to a repeated target were excluded from the matching statement.

[Finite checks](check_affordable_bands.py) and [receipt](check_affordable_bands.txt) test local crossing choices and the case of intersecting shortest approaches. The order comparison and earlier graph lemmas are written inputs.
