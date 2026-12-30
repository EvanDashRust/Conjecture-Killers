# Truncating the physical rail counts at an arbitrary short-price cutoff

30 December 2026 UTC. This is a prefix version of [power rails](power_rail_count.md), [repeated power tripods](repeated_power_tripods.md), [mixed tripods](mixed_power_tripods.md) and [weighted rails](dense_weighted_rails.md). There is no assumption that the reference path maximizes the price. The scale loss is polynomial in the ratio of the true maximum to the allowed additive budget. We never bound a path using many rungs by its largest individual rung.

## 1. Setting

Let G be a finite simple dyadic-free graph, with distinct connected terminals s,t. Let p be the true maximum s,t path length. Use a simple s,t path P of length r, a positive integer \(\Delta\le p\), and put
\[
             Z=1+p/\Delta,\qquad
             k_\Delta=\#\{\text{simple }s,t\text{ lengths}\le r+\Delta\}.
\]
All counts are of actual scalar prices, including r. In an application one can take \(\Delta\ll p\); the estimates are of primary use at any fixed positive ratio, however small. No assumption on order is needed here.

### A cut

Delete one edge of P, giving disjoint X and Y portions. At this cut any one of these families has size \(O(Z^C k_\Delta)\) for an absolute C:

1. Private rungs between X and Y, of power prices or of one common positive price, at most \(\Delta/8\). The X tips are distinct and Y tips arbitrary. More generally require [the pair condition](power_rail_count.md#1-statement-and-the-only-pair-test) on the chosen prices.
2. Private tripods, each with three different feet on P straddling the cut, with one assigned foot distinct across tripods. The other two feet of a tripod are joined in it at a power price. Any two feet of one tripod are joined there at price at most \(\Delta/8\). Only the assigned feet must be distinct between records.
3. Private rung menus satisfying [the dense weighted assumptions](dense_weighted_rails.md#1-data), with maximum at most \(\Delta/8\) each. Count total weight instead of size. Here the constant may depend on the fixed density and coordinate constants, not on Z. The additional unit hypothesis of §5 of that proof is not needed at a cut.

Every open support avoids P, is disjoint from all other open supports and shares no edge with another record or P. In case 3 the several options of one rung may overlap. The single-route constructions always choose at most one. Each required prescribed end in the final assembly is the appropriate end inherited from P.

### The path

The same bounds hold, with an absolute change in C, across the **whole path**, under the following additional assumptions:

* In case 1 use a distinct assigned end for every ear, orienting by assigned role. For one common price require it different from each span. For unequal powers require on each ear an available menu with some unit step and diameter at least a fixed fraction of its maximum. Its full retained menu, including the power price, has maximum at most \(\Delta/8\).
* In case 3 require a unit step in each menu as in the cited path version.

In particular if \(p/\Delta\) stays bounded and \(k_\Delta=o(p)\), any of these two path families has total count or weight \(o(p)\). This conclusion is not a bound on arbitrary exterior components, whose possible menus may have no such realization under the cutoff.

## 2. Preparing many disjoint boxes at the cut

Choose \(s_0=\lceil 100Z\rceil+20\). We give the details that permit all losses in selecting groups to be polynomial. In each application dismiss a bounded number of orientations first. For tripods we may assume that the same roles are on the two sides and that the order within the doubled side is fixed. Write n for the total surviving count or weight.

A coordinate of multiplicity at least \(n/B\), with \(B=10^5 s_0^4\), already pays the bound. This assertion includes any coordinate having a fixed positive fraction after a further restriction, with its own n. In case 1 use a single rung. At a Y tie all resulting prices are distinct by the pair condition. In case 3 use [the weighted interval count](dense_weighted_rails.md#1-data) at a Y tie, or just the one dense menu for a heavy X record. In case 2 if the power passage crosses the cut and either powered coordinate has a tie, use the single power crossing. A tie at an assigned foot not itself powered costs just one. When both powered ends are on one side and one is shared, the [common-tip argument](repeated_power_tripods.md#5-two-rails-with-a-powered-pair-on-the-repeated-side) uses at most two tripods per route. Namely use a fixed pivot from the assigned side and one moving powered passage to or from the common site, choosing the appropriate extreme of the other ends. Repeated powered pairs have different prices. All rail portions of these tests are disjoint within P and the one or two extra passages cost at most \(\Delta/4\), proving the assertion.

Otherwise partition each rail into consecutive bins by its frequency, counting multiplicity or weights. If both feet on a doubled rail are used, count both. Close a bin at first reaching \(n/B\), allowing a short last bin. There are at most \(2B+1\) bins per rail of load at most \(2n/B\). The alternatives below can be used with integer ceilings throughout.

* For tripods with at least half the records having their two same-side feet in different bins, fix those two bins on a subfamily of size at least \(n/(2(2B+1)^2)\). There are now **three separate rail portions**, namely those two bins and the opposite rail. Call the outermost intervals of these three A,C in P order and the middle one B′. Repeat the heavy-coordinate test with the restricted size. Partition the three portions afresh with that size. The roles are now one per axis.
* For the other tripods keep at least half the records with their two same-side feet in one bin. In the rung cases use all records. We have two axes with at most \(2B+1\) bins each.

In either final system, with n denoting the relevant total before this last binning, discard bin tuples carrying less than \(n/(4(2B+1)^3)\). At least \(n/4\) remains. A tuple excludes at most \(6n/B\) on imposing disjoint bins. Thus greedy selection gives at least \(B/24\) tuples with disjoint ranges. Ordering by the first axis and taking an increasing or decreasing subsequence in each of the other one or two coordinates gives \(s_0\) groups. Each has size or weight at least the original total divided by a fixed polynomial in Z. Their ranges are disjoint on every rail, in the same order once each axis is oriented suitably.

In the two-axis case call the rails A,C in P order. In all cases read A in P order and orient the other axes in group order, so that the prescribed C end may be first or last. Only A,C will be connected between groups, except for switches confined to one group or to one consecutive triple of groups, as described below. B′ in the three-axis case lies wholly between the outer rails on P.

## 3. When C is used in P order

In each odd-indexed group take the family of simple paths from the first site of A to the last of C in its working ranges. Its unrestricted cardinality is at least a fixed fraction of its count or weight by the cited rail theorem, the two repeated tripod orientations, the three-rail theorem or the dense-menu theorem, respectively. These subproblems can prescribe those ends. In the three-rail case the designated axes need not include the one with distinct feet.

Take a maximum such passage in each odd group. Continue from C to A between successive selected groups by one crossing in the intervening even group. With fixed outside portions on P this yields **one** simple terminal path. Indeed its A and C ranges advance strictly, and any B′ portions in the different groups are separate. No switch requires following B′ outside the chosen group. Thus the sum of the odd-group maxima is at most p. Some selected group has maximum at most \(\Delta\). Attach **just that group** to the prescribed ends with the original outer rail portions. These cost at most r. Its entire unrestricted count is therefore present below \(r+\Delta\), which proves the cut bound in this orientation.

## 4. When the C end is first

Here a path between the two first sites of a group need not have maximum bounded by that group's two-track maximum. We use just one short crossing **after** the variable two-track portions. Put the last group aside as a closer.

For two axes, in every earlier group let V be the totals of two disjoint paths from both first sites to both last sites, in either pairing. These use just the two working ranges and their rungs or tripods. For each group of size or weight w,
\[
                               w=O(k_\Delta+|V|).                \tag{1}
\]
We detail the uses of the unrestricted results.

* For a single price per rung in case 1, use [the ordered blocks for a two-track contribution](power_rail_count.md#an-inductive-contribution-in-a). In the order of the two first ends on the rails, the single-rung values \(x_i+y_i+p_i\) give at most \(k_\Delta\) distinct values, since each crossing extends by only P edges. They are all distinct in a weakly increasing list with the assigned tips strict. Consequently at most \(k_\Delta\) pivots, at most that many records tying the pivot's opposite coordinate, and at most that many zero exchanges occur. The cited order lemma gives at least \((w-k_\Delta)/4-2k_\Delta\) partners after these losses. In each remaining block the pivot as one track and the unrestricted crossing family on the partners as the other give at least \(\rho\) times the number of those partners as the local ordinary cardinality. At least two local totals exist by a nonzero exchange. Summing excess cardinalities proves (1). This application needs the full, already established rail theorem on a smaller rectangle. It makes **no** shortness claim about that smaller crossing alone.
* For the weighted menus, [weighted inversion removal](dense_weighted_rails.md#2-weighted-inversion-blocks) leaves a nondecreasing list on removing weight \(O(|V|-1)\). The single-rung families on that list, all short, have cardinality at least a constant times its remaining weight by [the coordinate interval estimate](dense_weighted_rails.md#1-data). The centers are \(x_i+y_i\), with separations at least those on the distinct axis.
* For tripods whose two powered feet lie on the same axis use [the ordinary two-track result](ordinary_track_blocks.md#2-the-two-feet-on-the-same-rail-form-the-powered-pair). For those with a powered crossing use [the mixed two-track result](ordinary_track_blocks.md#3-the-powered-pair-crosses-the-two-tracks). The charge T there counts powered pairs in nondecreasing order on both axes. All their single-rung choices are distinct and short since equality would close twice the larger power. Thus \(T\le k_\Delta\). No bound for linkage through a 3-connected completion is required.

For three axes use consecutive triples of groups, omitting the final closer. In a triple use the middle group in [the three-rail linkage theorem](ordinary_track_blocks.md#1-two-tracks-on-three-disjoint-rails). To make these totals physical between both initial and final sites of **A,C**, proceed as follows.

* If the distinct axis is A, use A as common rail and C as input, B′ as output. Continue A straight. In the third group change B′ to C by a single crossing. The case with C distinct exchanges A,C.
* If B′ is distinct, change A to B′ in the first group, keeping C. Apply the theorem with common B′, input C and output A. Change B′ back to C in the last group, continuing A straight.

The optional initial and final crossings use only the two indicated arms of their own tripod. The unused third foot is never visited by that crossing. Ranges along B′ advance in their chosen order and are confined to this triple. Thus these linkage totals give at least a fixed positive fraction of the middle group's size in one pair of running tracks. No return along the gap between two portions of the old same-side rail is used.

For either number of axes there are at least \(\lfloor(s_0-1)/3\rfloor\) disjoint ordered rectangles. Concatenate maximum linkages along A,C, swapping continuations as required. Add a single A-to-C crossing in the last group and the fixed rail portions to the prescribed ends on P. This gives one simple terminal path for either accumulated permutation. The sum of the costs of the maximum linkages is at most p. Thus one rectangle has maximum at most \(\Delta/2\). Keep it alone, using the closing crossing and fixed rail portions. The latter portions cost at most r, and the closing crossing costs at most \(\Delta/8\). All its two-track totals therefore count toward \(k_\Delta\). This proves the cut assertion by (1) or its three-axis counterpart, with polynomial loss in Z.

## 5. From cuts to the entire reference path

In the stated whole-path cases let W denote the total count or weight. For a single heavy record its own price menu is short, so it costs \(O(k_\Delta)\) in weight, using density in the weighted case. Thus we can assume every weight at most \(W/(10u)\), with \(u=\lceil16Z\rceil\), or the claim already follows.

Cut P greedily after first accumulating \(W/u\) of assigned weight in each successive part, keeping a possible final shorter part. Use vertex-disjoint pieces of P. There are at most \(u+1\) and every part has weight at most \(2W/u\). At each cut a record crossing costs the preceding estimate after splitting into two orientations if needed. Discard those records. If their total weight exceeds \(W/4\), we are done.

On each part use its contained records and consider the true maximum passage between its extreme sites, in the model using one whole rung option between consecutive rail visits. The new passages concatenate, so the sum of their maxima is at most p. Hence parts with maximum above \(\Delta\) number at most \(p/\Delta\) and have weight at most \(W/8\) in total. All prices in any other part occur in the truncated terminal menu up to translation by its original exterior cost. The unrestricted bound there gives weight \(O(k_\Delta)\) on each such part. For the common-price case this is [the non-longest test](short_path_changes.md#1-bounded-changes-at-distinct-positions). For variable powers use [the diameter and unit variant](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path), and for dense prices with site weights use [weighted passage counting](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path). These proofs all use only the model of actual whole rungs and rail edges permitted here. Summing proves the claimed polynomial bound.

## 6. Two consequences

Take \(r\le U/2,\ U\le p\), and put \(\Delta=U/2\), ignoring integer roundoff or reducing to \(\lfloor U/2\rfloor\). One can for example use a shortest terminal path on a growing sequence with \(U\) a fixed positive fraction of p. If only \(o(p)\) distinct prices are at most U, every such reference path has the following uniform properties.

* There are \(o(p)\) chord ends and only \(o(p)\) incident sites belonging to a full **two-contact** component of maximum at most \(U/20\), under the [one-defect order comparison](terminal_comparison.md). Indeed a full two-contact component gives a genuine nontrivial arm with power, unit step and fixed relative diameter. Keep one record per distinct first tip and then reflect. The uniform bound also applies if one first keeps only small representatives at sites with options in larger components.
* At any cut, only \(o(p)\) different full components with distinct assigned feet can use a powered pair and that assigned foot straddling the cut, provided the two or three indicated contact prices all cost at most \(U/20\). The three-contact case uses the actual tripod formed by reaching the open powered path from the assigned foot, with no other P visits.

The statements remain quantitative if \(p/U\) grows and the polynomial loss is paid. They do not control all contacts of a high-incidence component through one prescribed low assignment. The proof did not assume that a cap in a two-rail graph is short just because all its two-track linkages are short.
