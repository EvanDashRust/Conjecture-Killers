# A reserve entirely off the marker cycle

31 December 2026 UTC. In a diameter denial one can avoid the exceptional orientation for a lone pair of arms in [the three-rail argument](three_rail_diameter.md), at arbitrary degree. The same reserve works for an ordered list of [mixed comparisons](three_arm_boxes.md), without a bound on the number of sites in the supports.

## 1. Data

In a genuine ordinary opening \(G=R-e\) strictly below N, let C be a simple cycle of R through the marker e. Use three paths from different starts on C to a common vertex v off C, meeting only at v and with no further C visits. Call them arms and read them in that direction. Write w for the physical width at the marker, L for a bound on the largest simple logical path length in G, and B for a bound on the slot maxima. Assume, for fixed \(\epsilon>0\),
\[
           n\to\infty,\qquad d_G(v,C)\gtrsim n,\qquad
           w=O(n),\quad L\le n^{2-\epsilon},\quad
           \log(2+B)=n^{o(1)}.
\]
Here and below distances are in logical steps.

In \(G-V(C)\) take the core on the remaining sites of the three arms, including v. It contains the arms after the starts are removed and all paths between different such sites. This core contains a slot of maximum tending to infinity.

Indeed each omitted adjacent part attaches at a single joint u by the usual through-core test with a fresh vertex joined to all the specified sites. Its other exterior contacts are on C. Its joint can reach C and hence a marker end outside that part, by the core and an arm. Thus \(d_G(u,C)=o(n)\) uniformly. To see this use [the one ordinary contact proof](geodesic_activation.md#2-one-ordinary-contact-with-arbitrarily-many-other-exits) with F the cycle sites. That proof gives a point at distance at least \(d_G(u,C)/3-2\) from its return and both ends on a geodesic off the return. If \(d_G(u,C)\gtrsim n\) then [thinness](fan_thinness.md#1-statement) rules it out already with the current numerical hypotheses.

The remaining possible losses of stars in the core are at distance one from C. If all slots in the core had uniformly bounded maxima, [marked slot loss](marked_slot_loss.md) on successive balls about v with the next layer marked would imply exponential growth up to a fixed positive fraction of n. The sizes are initially at least linear on one arm, so they absorb the constant term in that bound. This contradicts \(\log |G|=o(n)\) from [log volume](unrestricted_log_volume.md). This proves the assertion, with no restriction on degrees or on the number of neighbors of C.

## 2. Bringing the reserve to the arms

Use any list of disjoint boxes. In each take a connected open portion off the arms and C with its own real incidences to ordinary arm contacts, retaining only the through core on those contacts. Require every open site to lie on a proper passage between two distinct contacts, with no other arm visit. Open supports of different boxes must be disjoint, but they need not be full components off the arms. Their contact sets are distinct and disjoint. A single private crossing by itself is allowed.

Adjoin the box supports to the arms as a framework. Use the slot of §1 on a core path between two arm sites. The slot supplies [a diverging consecutive run](cheap_consecutive_prices.md). If on an arm keep it there. If in a box, take a proper arm-to-arm passage through it in that box. Otherwise split the path at its framework visits to get a segment through the slot between different framework sites, with open interior missing the framework. Extend any end inside a box to a rail contact there. The two resulting arm sites can be kept distinct and the extensions disjoint. When just one extension is needed, it has two possible contacts. In two different boxes the contacts are disjoint. If two extensions are needed in one box, there are disjoint links from those different sites to different contacts by Menger, since neither site can be cut from all contacts by a single other vertex, using its defining passage. Trim at first hits.

This yields a reserve on an arm or an ear between arms, allowing v, **with no C visit**. At most two box interiors were needed and they may be discarded. No unspecified reachability from a marked slot is being used.

## 3. No linear short-rung list on even one pair

If the fan has minimum logical sum and \(w=o(n)\), any matching of crossings of fixed bounded logical length between two arms, missing the entire fan and C internally, has size \(o(n)\). Indeed if the matching had linear size, [the short crossing calculation](three_rail_diameter.md#2-short-crossings-on-two-different-pairs-cannot-both-have-large-rank) gives a linear list of bare crossings of one price in the same order. Keep each as its own box for §2. Discard any affected triples and those whose hulls contain a reserve contact, only boundedly many. Now [the actual lifts](three_rail_diameter.md#actual-lifts-with-that-reserve) have **no** exceptional case. The resulting linear family of signed triples yields a progression of width \(\Omega(n)\) and bounded step, filled by this reserve. All calculations there use only the inequalities of §1 and \(w=o(n)\) with scale n.

## 4. Installing a long list of mixed choices

Take ordered boxes in §2 which all see the same set of two or three participating arms, with pairwise disjoint closed contact hulls in the same order on those arms. Require every ordered pair of different participating arms to admit a switch through the box, and allow straight passages. In a working box an option can be a single route between the lower corner on one participating arm and the upper corner on a participating arm, possibly the same. It stays in those hulls and the box, avoiding all unused arms. If the same arm is used at both ends, no other arm is needed. Thus one other arm can be traversed straight, avoiding the route.

A positive fraction of any long list can be used with the reserve of §2, in triples with one working box between two guards. Each working option can then be given its own **fixed translation per ordered pair of arms**, independently at the different triples, accounting for all other occupied portions and guard costs. Here is the layout proof.

Discard boxes used by the reserve and any box with a hull containing a reserve end, a bounded cost. On each relevant arm classify hulls as earlier or later than the corresponding reserve contacts. Keep one common classification at constant loss. Every path between distinct C starts is closed on C by the arc through e and opened by omitting e. We arrange either one moving path with all other participating hulls free, or two moving paths when three arms participate.

* If the slot is on an arm, take that arm with another one. For two participating arms use just one of the pair with the outside arm, choosing the participating one to include the slot when required.
* For an ear on one arm, including a visit to v, shortcut that arm. If the shortcut skips the selected hulls, keep one other participating arm straight as the moving path. All participating hulls other than that one are free. Otherwise use the same choice as for a slot.
* For an ear joining two open arms which both participate, if the hulls lie on opposite sides of the two ends take both prefixes. Just one of the two selected hull sequences is visited. When both are earlier or both later use one prefix, the other suffix and the third arm reversed. One of the first two hull sequences is traversed, together with the third if it participates.
* For a joining ear with one end on the outside arm, take both prefixes when the participating end is after its selected hulls. Otherwise take the prefix of that participating arm, the outside suffix and the other participating arm reversed. There is precisely one moving path on the selected hulls.

Read each moving path in the direction from C to v. In the one-path case, choose the preceding guard to switch from the prescribed moving arm to the entrance of the desired option if necessary. Use the following guard to switch back from its exit arm. These are independent operations, with the other participating hulls unoccupied.

With two moving paths use [the two-occupancy rule](three_arm_boxes.md#3-ordered-boxes-and-independent-guards). The other moving arm at the option can be any unused arm there, fixed by the ordered pair. The preceding guard changes the old occupied pair to the required pair by one switch or none. The following guard restores the pair. The two paths may have exchanged names. This case occurs only with two forward paths from C eventually meeting at v, so exchanging names has no effect on the closing arc or the reserve. All of these operations retain the genuine reserve and its interval. There is one triple per working choice and no permission to revisit a contact.

For boxes used only on one arm, with no switches provided, apply the same argument to the ordered hulls. A separate pivot from that arm to another, in each of sufficiently many gaps, suffices for a reserve on **one** of the resulting groups by [the one-arm rule](fan_reserve.md#3-routes), provided the pivot interiors and the groups are mutually private. The construction in §2 allows discarding up to two boxes or pivot supports, so take at least seven groups with sufficiently many different pivots.

The [edge-level control](check_fan_core_reserve.py) and [receipt](check_fan_core_reserve.txt) check 1,638 choices of endpoints, participation and working mode, including exchanged roles between the two moving paths. They do not certify the existence of a reserve or any asymptotic estimate.
