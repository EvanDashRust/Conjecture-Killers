# Two large slots at a common vertex and the neighbors of a sparse set on one path

31 December 2026 UTC. This is a consequence of [proper prices from one entrance](proper_terminal_count.md), [macroscopic slot access](giant_slot_access.md), [one-deletion counting](one_deletion_fan.md) and [the small menu outside two large slots](two_large_slots.md). It locates the required growth outside an arbitrary-degree rail. Large total logical volume alone no longer supplies the needed charge.

## 1. Statement

Use the lowest opening and the two large slots of [the two-slot test](two_large_slots.md#1-setup-and-conclusions), at the threshold \(D-o(M)\) there. By [the formal track count](formal_track_edge.md#5-consequence-at-the-threshold-of-two-large-slots) they must have a common vertex y. Write a,b for the other ends.

Remove y and its incident slots. Use the prices of all a,b paths on this deletion, allowing the original marker **formally** at cost one. Let k be their number of different lengths. Take a longest such path P, preferring an equally long marker-free one when available, with \(m=|E(P)|\) counting a used marker as one step. Write L for the logical path it traverses. Suppose
\[
                       m=\Theta(M),\qquad k=o(m).
\]
There is a set \(S\subset V(L)\), \(|S|=O(k)\), such that in the logical skeleton
\[
          \Big|N_R(S\cup\{y\})\setminus(V(L)\cup\{y\})\Big|
                                   \ge c\,m^2/k .              \tag{1}
\]
This counts **different off-path sites** without multiplicity. The condition on k follows automatically when m is comparable with M. The lower bound on m holds in particular if some long logical cycle misses y; the case of sublinear m is distinguished below.

In fact there are \(\Omega(m)\) distinct logical components W off L and y, with distinct assigned L contacts, and each has at least \(c'm/k\) different sites adjacent to \(S\cup\{y\}\). Given any fixed number r one may even discard, for each W separately, the contributions of any r members of S of one's choice, keeping all contact to y. Constants in that version may depend on r. The proof does not rule out this concentration at y itself.

## 2. The measured path

Every counted a,b path closes through the two specified slots. Thus by [two large slots §§1–2](two_large_slots.md#2-combining-the-two-tests), including the formal shift when the marker occurs, \(k=o(M)\) and \(m=O(M)\).

In \(R-y\), which is 2-connected, two disjoint approaches from a,b to any cycle give an a,b path using at least half its edges. The approaches and cycle can use the marker in this count. Thus if \(m=o(M)\), every long cycle of R uses y. The complementary path after removing y from the original long logical cycle still has length \(\Omega(M)\), so [the vine estimate](vine_triples.md#a-vine-and-the-path-intervals-it-omits) gives \(m=\Omega(\sqrt M)\). This alone would not give linear m.

Assume now \(m=\Theta(M)\). The proof adapts [the one-deletion dichotomy](one_deletion_fan.md). By simplicity the two large positions are distinct, and y is not an endpoint of the marker for large M by its unbounded degree in [two large slots §5](two_large_slots.md#5-a-common-endpoint). In counting on P we may regard the marker as a formal unit step. All off-path components and testing arms below are **real**, with the marker removed. No absence of dyadics through the marker is used.

A record is a real chord slot of L or a component W of the logical graph off \(L\cup\{y\}\), omitting the marker, together with its real slots to L. Components containing a marker end can be discarded throughout at bounded count. For all other components at least two distinct L contacts are required by 3-connectivity. Each edge of such a record lies on some proper passage between two L contacts. Indeed deleting an interior site cannot cut off a component missing all L contacts since its only remaining exterior contact would be y. Deleting a contact preserves access to another; one may collapse all L contacts to a single site for connectivity, or use two first hits after the vertex-Menger test on the endpoints of a specified interior edge. For a contact edge remove its own outside endpoint and use another contact. For an interior edge two disjoint approaches to distinct L contacts from its two ends exist since deleting any one site leaves at least one of the two ends able to reach a remaining contact. The edge itself cannot occur in such a pair.

A record's every proper passage has price at most its P span, by longestness in the pricing test. Call the record exact if all these prices equal their individual spans. Otherwise it is active. For any b records the number of distinct feet on L is at most \(4b+O(k)\) by [the tree bound](tree_normalization.md#an-ordinary-terminal-count), using a spanning tree in each component with assigned sites appended as leaves. A chord already has only two feet. The tree charge uses no cycle exclusion at the dummy edge. Choose disjoint groups of five feet greedily, each group from one record, allowing more than one group from the same record. Their union S has \(O(k)\) sites by that same estimate, and every record has at most four distinct feet outside S.

## 3. Many active feet

There are \(\Omega(m)\) active feet. Otherwise pass to a subsequence with \(o(m)\) such sites. The sum of maxima on original nonbare slots of L is \(O(k)\), since they add independently on P, their excess cardinalities are linear in their maxima, and any formal cost is fixed in this test. Mark the sites of their traversals, the endpoints of P, the active feet, the discarded components' feet, and both marker ends if present on L. There are \(o(m)\) marked sites.

Every exact record uses only bare slots by the independent unit change on a nonbare slot. If P uses e, no exact record spans that marker. Otherwise replacing its P interval across the marker by a proper passage of that same price gives an equally long path without e, contrary to the preference in the choice of P. Hence if e is used, take the longer true portion after splitting at e. Otherwise take P itself. In this new physical path of length at least \(m/2-1\) include all the exact records touching it, adding marks at the new endpoints.

Exactly as in [the exact-case proof](one_deletion_fan.md#5-finish-the-alternatives), this is a through graph in which every passage between the two ends has the full path length. Breaking any passage at path visits gives the lower bound by the coordinate triangle inequality. Any larger length would contradict the original maximizing test after attaching the fixed complementary portion if needed. Every internal bivalent except at marks has a true slot to y. Those slots contain the original full interiors of the ordinary derivation and are private off y. [Linear omission in narrow service](linear_omission.md#3-across-an-opening-and-inside-a-narrow-through-graph) therefore gives a linear number of those slots having private internal cycles of length \(\Omega(m)\). Each such slot has maximum \(\Omega(m)\) by disjoint approaches to the cycle in the relevant nonbridge block. But their distinct bases are on a single real logical path, impossible by [the macroscopic slot exclusion](width_prefix_half.md#7-application-to-individual-slot-arms-at-repeated-labels). This proves the claimed active-foot count.

## 4. The incidence charge

From active records retain \(\Omega(m)\) different ones with distinct assigned starting sites x. Indeed assign every active foot, then keep one per used record by the tree estimate. Write \(b_W\) for the greatest number of genuine bare steps on any proper passage, and \(a_W\) for the greatest sum of nonbare maxima on a proper passage; these choices can differ. Fix a threshold \(T\ge1\).

The [active-record estimates](one_deletion_fan.md#3-which-records-can-change-a-passage) lose only \(O(Tk)\) records in requiring
\[
                         b_W>T,\qquad a_W<b_W.                \tag{2}
\]
Here are the details at the formal cut. If \(a_W>0,\ a_W\ge b_W\), first-hit from x to a witnessing route gives a passage retaining at least half that nonbare charge. Its menu is dense on its own scale, all prices at most \(2a_W\), with a unit step. Use [dense weighted rails §5](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) with weight one. This costs \(O(k)\). On the rest with \(b_W\le T\), each price is at most \(2T\). At a hull span greater than \(4T\), a passage from x to the farther extreme is a strict change. The [bounded-price count](short_path_changes.md#1-bounded-changes-at-distinct-positions) costs \(O(Tk)\) using each orientation of the assigned feet. At shorter spans choose disjoint closed hulls greedily; each has a nonzero saving by activity, and the independent choices on the path give \(O(k)\) disjoint hulls, each paying \(O(T)\) possible assigned positions. All uses of the formal step are as part of fixed rail coordinates in these counting arguments. Every replacement avoiding it is also counted.

Fix a sufficiently small constant \(\eta>0\) and take \(T=\lfloor\eta m/k\rfloor\). This tends to infinity and leaves \(\Omega(m)\) records. They are components, since a chord slot could not pass (2).

In each remaining W retain as exterior contacts all its feet outside S, its assigned x, both ends of a passage witnessing \(b_W\), and any r further feet of one's choice in S. The choices of those r may be made to minimize the remaining neighbor count. There are at most \(7+r\) retained contacts. Use as interior the whole physical expansion of W with all its retained incident slots except their outside contacts. It is connected, because a slot with one end removed remains attached to its other end by the through-chain property. All internal sites are full except possibly at **logical W sites** adjacent to y or to an omitted member of S. No charge is made per vertex inside a removed slot or per incidence at a retained site.

If fewer than \(\eta_r b_W\) such W sites occur, with \(\eta_r\) small enough, [proper terminal counting](proper_terminal_count.md#1-statement) yields \(\Omega_r(b_W)\) true prices from x to a single specified retained contact, with no other contact in the passage. Here the overall maximum in that test is at least \(b_W\) and at most \(2 b_W\), by (2). This gives a dense menu in each of these records between actual P contacts. The [one-deletion dense count](one_deletion_fan.md#2-two-counting-tools) costs \(O_r(k)\) such records. To recall why no unit change is required, a cut is paid by the weighted rail count, any common difference divisor is bounded in terms of that density, and a dense menu has a choice saving a constant fraction of its P span by longestness. The disjoint span and median-residue argument applies with that bounded divisor even on a fixed formal path. Thus the surviving linear family each has at least \(\eta_r b_W\) neighbors of the asserted type inside W. Distinct W are disjoint. Summing proves (1), including the per-record choice of r ignored members.

No unmarked incidence bound on a single deleted vertex was assumed. The conclusion for linear m leaves both the high-incidence case it describes and the possibility of a smaller measured path at the prescribed pair.

## 5. Relation to the two possible folds

At the surviving logical W the physical interior on restoring all the slots at its boundary, **without** their exterior endpoints, is connected. In particular this correspondence does not count several pieces of one unused slot as different logical W. After dropping the \(o(M)\) components meeting a marker end or assigned at an endpoint of a used nonbare slot, the assignments can be used in [the residual common-endpoint test](residual_hub_returns.md#2-distinguishing-the-two-folds). To check that the quantitative count survives, a component with a safe first fold and no proper power either costs \(O(k)\) by [that note §3](residual_hub_returns.md#3-the-last-case-of-the-first-fold), or has just the three-bare-edge passage, incompatible with (2). For the proper power class the count on [the powered hulls](residual_hub_returns.md#5-where-the-proper-powers-can-be) loses \(o(M)\). Thus one of the two residual outcomes can be required on a linear subfamily of the components counted in (1). This does not turn a power path visiting y into a proper return in the deletion.

## 6. Separating the price into y from the other boundary

There is a further dichotomy in the linear-m case. Fix r and let \(S_W\) be S with up to r selected entries omitted separately in each W. On a linear subfamily either

* there are \(\Omega_r(b_W)\) distinct W sites touching \(S_W\), **without counting y**, or
* at the original distinct assigned x there is a true x-to-y menu through W, with \(\Omega_r(p)\) entries and maximum \(p\gtrsim_r b_W\). In the second outcome these are ordinary prices at the same actual pair for that W. No claim of a consecutive pair or a particular power **at x** is needed.

Indeed run the last test of §4 keeping y as an additional contact whenever it occurs, retaining all of its incidences. Interior degree losses now cost only sites of W adjacent to \(S_W\). Let v denote the overall maximum of any proper price in the test; this is at least \(b_W\), but need no longer be bounded by \(2b_W\). If the number of lost sites is below a sufficiently small constant times \(b_W\), [proper counting](proper_terminal_count.md) gives at least \(c_r v\) distinct proper prices from x at one fixed destination. If this destination is a P site the very same dense-ear argument charges the component, and all such charges together cost \(O_r(k)\). Otherwise the destination is y, giving the second result since \(p\le v\). Different W in this outcome supply private arms off y. Each has all its true options, without visits inside any other P site or any other listed component.

In particular, if every set of \(O(k)\) P sites has only \(o(m^2/k)\) different neighbors outside the path and y, the dense y menus at distinct starts are compulsory. This assumption does not bound the degree of y.

## 7. These large pieces have short intrinsic logical radius

On the family just selected, after dropping \(o(M)\) more components, two further estimates hold simultaneously:

1. From the assigned x to **every** logical site of W there is a path with \(o(M)\) logical edges, with all sites after x inside W. It costs \(o(M)\) at true minima. In particular the diameter of W *with x restored* is \(o(M)\); this last assertion does not require paths connecting two W sites to avoid x.
2. The summed nonbare maximum on **every** simple proper arm through W is \(o(M)\), including arms ending at y. In the dense-menu outcome of §6 the real x-to-y minimum is \(o(M)\). Thus an arm attaining price \(\Omega(M)\) there must use \(\Omega(M)\) bare logical steps, even in the very same component with the short approach.

For the first assertion, choose in each W a farthest site from x in the connected graph on W with just x and all its W incidences restored. Take shortest approaches there. These approaches are disjoint. In the real logical opening with y deleted they are individually shortest subject to meeting the entire logical rail only at the specified x, since that is the only allowed way to enter W under this protection. Apply [simultaneous short access](simultaneous_short_access.md). If e was used in P, the base here consists of the **two** real disjoint logical paths obtained by cutting it at e. The cited result works for any bounded number of disjoint base paths: group the long-ear packing by the pair of bases, allowing a single base, and use the two packing facts of [the stem cut](deep_stem_cut.md#1-two-packing-facts). In that cut its final sinks outside dropped stems can likewise be grouped by their base path, and a dropped stem minus its root is disjoint from all bases. The rest of the argument concerns the union of the base sites only. The initial deletion here is the one actual site y. The vertex sources and endpoint pricing satisfy the hypotheses because the containing opening has excess at most w and local circumference comparable to M.

For the second assertion apply [the access consequence for whole components](arm_access_consequences.md#1-uniformly-small-nonbare-bills), splitting the start list between the two real portions if necessary. In particular the interior neighbor of a chosen last y slot is reachable at cost \(o(M)\) and the slot has cost \(o(M)\). This gives the short y minimum without replacing the designated endpoint by a new label.
