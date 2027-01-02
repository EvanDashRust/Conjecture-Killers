# Three surviving paths across a short ladder slab suffice

2 January 2027 UTC. This is a finite replacement for [the last step of the several-rung proof](expander_ladder_ranges.md#7-a-simultaneous-single-side-replacement). There is no need to charge one rail site for every selected crossing. We can use **three** crossing paths to protect interior rung tips from a two-site separation. Two outer cap edges and two genuine rung portions then give the triple test.

## 1. A local graph lemma

Take two vertex-disjoint paths called the left and right sides, in the same forward order of indices \(0,\ldots,100\) of their tips \(x_i,y_i\). Between corresponding tips place pairwise vertex-disjoint paths \(R_i\) of edge weight at least r in total, each meeting the sides only at its own two tips. Use nonnegative weights throughout. Both side paths start at their index-zero tips and end at their last tips. A site on \(R_i\) has rank i, and a site strictly between successive tips on one side has rank the earlier index.

Let H be this graph with additional paths between its sites, having disjoint open parts off the entire original ladder. Each has end ranks differing by at most five. Assume H has three vertex-disjoint paths, each between a site of the original ladder of rank at most ten and one of rank at least ninety. No avoidance of other ladder sites is needed on these three paths.

Then there are two disjoint paths of summed weight at least \(r/4\) joining the two outside tips \(x_0,y_0\) to the two inside tips \(x_{100},y_{100}\) in either pairing. They lie in H. No bound on the size of any side gap or the number of contacts on a rung is needed.
## 2. Immediate replacements and pruning

First suppose an additional path joins the interiors of two different rungs. The two portions leading out to the left tips and the additional path give a replacement on the left side. The corresponding right portions give another one on the right. The two weights sum to at least \(2r\), so one replacement together with the opposite unchanged side proves the claim.

Otherwise a component off both sides sees the interior of at most one rung. Indeed moving between two different rung interiors there would require a first additional path joining them. For such a component containing a rung interior, keep a spanning tree containing the whole interior path. Retain the two rung incidences to its tips and one incidence to each **other** side site it sees. Trim unused branches off the tree. Keep all original rung paths. For a component meeting no rung we can leave all its edges. Keep all direct edges on side sites. This pruning preserves connectivity among surviving side sites after any two losses **on the sides**, since every original excursion through a component can still connect any two of its surviving contacts through that component.

In this tree each other side contact u of the component has a path to its first landing on the rung, say z. It is otherwise disjoint from all sides and rungs. If u lies on the left and the portion of the rung from its left tip to z has weight at least \(r/4\), use the contact route and that portion to replace the left interval from u to the tip. They have different ends since no extra contact was kept at the rung's own tips. This already suffices, as does its right-side counterpart. Thus in the remaining case all left landings have rung weight less than \(r/4\) from the left tip, and all right landings have rung weight less than \(r/4\) from the right. Between the last left landing and first right landing, using tips as permitted extremes, there remains a path of weight at least \(r/2\), all of whose internal sites have degree two. For a single-edge rung take that edge itself.
## 3. A protected set

Take the sites
\[
                  S=\{x_i,y_i:30\le i\le70\}.
\]
After any two site losses in this pruned graph the surviving S sites are connected.

If the losses avoid both sides there is an intact rung. If both are on just one side then every surviving tip has its own rung to the other side. With one side loss and one other loss, at most one rung is broken by the other loss. A surviving tip on that rung can reach a neighboring intact rung along the damaged side, since the tested indices are internal and only one site of the side is lost.

Otherwise there is a loss on each side. If their ranks differ by at least two, any rung strictly between them joins the two opposite portions. More explicitly each tip on the earlier side of a loss can join the tip at that end of its own side unless the loss was itself at the end, in which case there is no such earlier portion. All the surviving portions toward index zero connect to one another by the index-zero rung when both are nonempty. The same holds toward index 100. A rung strictly between the losses joins these groups.

If their ranks differ by at most one, either the losses are both outside the tested middle on the same end and S remains together, or both are strictly between ranks ten and ninety. In the latter case one of the original three disjoint crossing paths misses the losses. Its starting and finishing sites can be extended to the respective side groups by intact rungs at the low and high ends if needed. This gives a walk between actual side sites in the unpruned H avoiding the two losses. Such a connection survives pruning by §2. This proves the claim.
## 4. Opening a cycle through both caps

Add a formal cap between each pair of outside and inside tips respectively. Subdivide each cap once to avoid parallel edges. Consider four disjoint paths connecting sites of S:
* follow the left side from \(x_{30}\) through index zero, its cap and the right side to \(y_{30}\),
* use the other cap and both terminal portions between index 70 and index 100,
* take each of the whole rungs 45 and 55.

The endpoints of these paths are all different. They are all in one 2-connected block, since the two sides and caps make a cycle and the two rungs can be added as ears. Restrict to a block containing S and all four paths. The protection of §3 persists since no simple connection between two sites of that block uses a hanging part.

Pass to a simple 3-connected torso retaining S by the [protected-set reduction](radial_angle_compact.md#5-the-genuine-edges-at-protected-sites-form-a-linear-forest). At a separating pair discard a component missing S, inserting a bypass edge between the pair if needed. All surviving sites of S off the pair are together by §3. The graph remains 2-connected, and connectivity of surviving S sites after any two losses continues by projection. No new step increases the degree of a surviving site, since each pole loses at least one incidence before any replacement. Iterate to termination.

Each of the four paths projects to a path in the torso. At an interior loss it uses both poles of the discarded part, since its ends are protected. One can preserve the actual expansion of each of these four paths when selecting the bypasses: whenever a projected edge has parallel realizations, retain the one on the indicated path if used. Two different indicated paths cannot require the same edge because they have disjoint vertex sets and the projections retain only subsequences of these vertices. Reverse the suppressions with these choices. Interiors restoring different edges are disjoint and avoid the retained sites, so a simple torso cycle lifts to one simple cycle.

On the first two projections mark the one edge restoring the corresponding cap. On each other projection mark the one edge restoring its entire middle portion of weight at least \(r/2\). These edges exist because internal degree-two sites cannot remain in the 3-connected torso. All four edges are independent by the disjointness of the original paths. Use [the three-independent-edge criterion](../path_packing.md#the-prescribed-edge-fact) at both cap edges and either of the two heavy edges. At least one triple succeeds: otherwise the two three-edge cuts would have a nonempty symmetric difference of size two, impossible. Lift the resulting **single simple cycle**, which uses both formal caps and at least one heavy portion. On removing both caps it becomes two vertex-disjoint paths joining the two sides from outside to inside in one of the pairings, using genuine edges only. This proves §1.

## 5. Application to retained ladders

Use the ordered k-rung ladder and the disjoint prefixes of [the several-rung proof](expander_ladder_ranges.md#5-pair-incoming-contacts-on-one-destination-ladder), after the bound on the number of deeply departing source ladders. Suppose at least three prefixes start at rank at least \(3k/4\) and reach rank below \(k/4\) without departing this ladder. Let \(L/r=o(k)\). The [simultaneous large-jump comparison](expander_ladder_ranges.md#6-paying-long-rank-changes-together) only needs these prefixes. Thus the total union of rank intervals where any of their steps of displacement at least six crosses the central third has length \(O(L/r)=o(k)\), and the individual displacement is \(o(k)\).

Choose \(\Omega(k)\) pairwise disjoint 101-rank slabs in that third, with at least one spare rank between consecutive slabs. Omit those meeting a large-jump interval, including its ends. This costs \(o(k)\) slabs by the same interval-length sum, since the intervals have length at least six. At a retained slab renumber its indices from 0 through 100. Use as additional paths just the steps between consecutive original ladder sites of the prefixes having both ends in the slab. A step already an old edge needs no extra copy. Their new interiors avoid all old ladder sites and are mutually disjoint. All have rank differences at most five.

Each prefix traverses the slab between near and far ranks. In the direction of decreasing ranks use a first visit of rank at most 8 after a previous visit of rank at least 92, then the last such previous visit. The rank at these two hits lies in \(4,\ldots,8\) and \(92,\ldots,96\) respectively since no large jump crosses either threshold. The intermediate portion stays strictly in the retained slab, including at sites in open side gaps. Thus §1 applies with these three disjoint paths.

Install the two resulting paths in each retained slab. Join between consecutive slabs along both old sides, and connect the final two tracks through the original center. All new portions between visits avoid the entire initial path and do not overlap changes at another slab. This gives one real traversal of weight \(\gtrsim kr\gg L\), contrary to the parent score. Therefore the original count of rank steps against \(kt\gg L\) can be omitted once the number of disjoint prefixes is at least three.
The [displacement proof](expander_ladder_promotion.md) applies this test after selecting only a subfamily of the rungs. Its [finite controls](expander_ladder_promotion_check.py) include short three-channel examples.
