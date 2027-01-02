# A collapsed crossing interval without a bound on the largest price

2 January 2027 UTC. This reuses the regular-level idea of [the earlier extremal gap proof](../../astra63/gap_collapse.md#3-a-regular-level-has-only-two-visits) in a smaller limiting interval. There is no optimization by the ratio to a largest price. The whole metric used here belongs to the original graph. We do not cut out the interval as a separate full-star graph.

## 1. What survives inside one relative gap

Take X with an ordinary prescribed terminal pair or a specified cycle edge. Use the assumptions of [the metric estimate](metric_damage.md#4-application-to-damage) for either
\[
              T=z+n^c\quad(c>0\text{ fixed}),\qquad
              T=z+\exp(C\ln^{3/4}(3n)).
\]
Use sufficiently large fixed C in the quantitative case. Take a sequence of adjacent attainable prices \(a<b\), both decreased by one in the cycle case, with \(g=b-a,\ T=o(g),\ b/g\to L<\infty\). Let P be the resulting b-edge path. A limit contact is a limiting pair of tips on P of actual jumps of length \(o(g)\), in g units. Work after the [common subsequence choice](jump_prices.md#2-a-normalized-set-of-short-jumps). Each contact has span at least one.

There is a closed interval \([u,v]\subseteq[0,L]\) of length at least three with all the following properties.
1. No contact goes from the open interval to outside the closed interval. The contacts with both tips inside the closed interval cover it by their tips.
2. **Every** such contact other than possibly \((u,v)\) is strictly crossed by one of these same contacts. Both (1) and (2) of this list refer to strict crossings, not contacts sharing a tip.
3. The actual ambient X diameter of all P positions there, rounding ends, is \(o(g)\). This includes the case of prescribed-edge prices, where the edge is forbidden in replacements but retained for the metric.
4. On every isolated pair of interior rails in [§4 below](#4-a-short-crossing-on-an-isolated-pair), there is an actual short longitudinal route of length \(o(g)\), and two distinct original layouts exposing just one rail each.

These claims only concern the bounded normalized length L. In particular if the sequence is ordinary, it can have terminal maxima much larger than g.

## 2. The selection

First, the contact set is nonempty. In the cycle case this follows from the clean-arc argument below. In the ordinary case if there were no contacts then for some fixed small \(\xi>0\) there would be no jumps of price at most \(\xi g\) eventually, by compactness. Every X route of this cost between P visits would pay the coordinate displacement, splitting at the visits. In particular every sufficiently short subarc is geodesic.

Here is a metric check for that case. Let Q be a shortest path between the original ends, of length at most a. Subdivide P into a fixed number \(k\ge3\) of nearly equal subarcs of length below \(\xi g/10\), still a fixed positive fraction of g. Each interior division point is within \(O(T)\) of Q. Indeed take the two adjacent subarcs together as a geodesic, and the path supplied by the two P flanks and Q, erasing loops. The division point is farther than \(O(T)\) from both flanks by the displacement check. Thus bisection gives the assertion. Use the original two ends as the extreme images on Q. The distance of successive images along Q equals the corresponding P length up to \(O(T)\). The same holds for images two steps apart. So the successive displacements on Q have a common sign, or a two-step distance would be too small by a positive fraction of g. This gives \(a\ge b-O(kT)\), impossible.

Take a component of the union of the closed contact intervals, or the whole line in the cycle case. Components are closed intervals, finitely many since each has length at least one. **All positions of the chosen interval are covered by tips.** Indeed, a missing tip in the interior would lie strictly between the tips of some contact, or have the prescribed closing edge available in the cycle case. Endpoints follow by closedness. Choose a short subinterval in the missed open set with fixed positive normalized margins. On a slightly larger such interval no jump through some fixed small cost \(\xi g\) can have a tip, by compactness. Choose \(\xi\) also smaller than one tenth of the margins.

A \(\lfloor \xi g/4\rfloor\)-step arc there is geodesic in X, by the first-shortening check. Its middle point is at distance \(\Omega(g)\) from the remainder of P, since on any route of price below \(\xi g\) starting there, each P visit pays the coordinate displacement before the first shortening, which would have a tip in the clean interval. In the cycle case use of the forbidden edge requires reaching a P endpoint first. In the ordinary case the realizing short jump about the clean arc also has distance \(\Omega(g)\) from that middle point. Otherwise continue to an end of that jump for \(o(g)\) additional cost. Hence the alternate path formed by the two remaining flanks of the surrounding arc and its closing jump or edge contradicts the bisection bound. This proof uses no price amplification beyond the hypotheses of the metric estimate.

If a contact within the chosen interval is crossed by none, choose a shortest such contact \((u,v)\), using compactness since strict crossing persists nearby. Otherwise take \([u,v]\) to be the chosen interval. No contact links an interior point to outside this interval, by construction. Interior points must be covered by contacts wholly in it, and the endpoints follow by closedness. Thus \(v-u\ge3\) by [the cover lemma](jump_projection.md).

Any contact strictly shorter inside the chosen interval must have a crossing by minimality or by the absence of uncrossed contacts. Its crossing has one tip strictly inside and must also be confined to \([u,v]\), proving the first two assertions.

## 3. A single height function

Use as root the P site at u and take the distance to it divided by g on the chosen subarc. After a subsequence these functions converge uniformly to a 1-Lipschitz function f on \([u,v]\), by linear interpolation and compactness. The first end has value zero. Suppose the maximum is positive.

If \(f(v)>0\) choose \(t\in(0,f(v))\), otherwise take \(t\in(0,\max f)\). Require these properties.

* The list \(f^{-1}(t)\) is finite, with every visit a strict crossing. This holds almost everywhere by [the finite-variation argument](../../astra63/gap_tree.md#3-regular-levels). For clarity, on refining dyadic partitions the counts of sign changes increase except on a countable set of values. Their integrals are bounded by total variation. After omitting local extremum values, themselves countable by rational intervals, any finite list of visits needs at least as many sign changes on sufficiently fine partitions.
* For the restricted compact contact relation, intersect it with each closed rational-coordinate rectangle and project onto each coordinate. Remove from consideration the values of f at one-sided isolated points in each projection. There are only countably many by the open complementary intervals. At our chosen t no incident contact on this level is one-sided isolated in either of its two coordinates, even on restriction to a sufficiently small rational box about it.

Every contact joins points of equal f. Each visit on this level has **at most one** partner in the restricted relation. Suppose a visit x has two, y and z. All three are distinct and interior. In arbitrarily short disjoint windows about them take two contacts approaching x from the left to one target, and two approaching from the right to the other. On each side the two starts and two targets can be taken distinct in the limiting coordinates. Indeed if only finitely many targets were available there, some fixed target would occur for a sequence of starts approaching x, giving infinitely many visits at level t by continuity.

Assign the two targets in cyclic order from x to the left and right lists in that order. This means the earlier target when both are on one side, and the target to the right when x is between them, for the left list. The two families interleave in four groups. In each family the matching must be reversed by the displacement rule. All physical approximants have disjoint open parts since all four starts are close but distinct in the limit. Thus [the four-jump path](jump_parity.md#5-two-crossing-movable-pairs) gives a forbidden saving. This proves uniqueness.

If \(f(v)>0\), the level has an odd number of visits. They cannot be paired, since each has exactly one partner and contacts are symmetric. Hence \(f(v)=0\).

For two visits with X distance \(o(g)\), there is a path between them in the graph of contacts on the finitely many visits at t. Indeed take a shortest physical route. Every P visit in the chosen interval lies asymptotically near the finite level set, since all its heights converge uniformly to t. The route cannot visit P outside the interval. Up to first such hit its preceding P visit would still be near a level-t site, a positive fraction of g from the two ends of the interval. The new portion would give a crossing of the interval, impossible by §2. This also precludes reaching the possibly forbidden closing edge. Thus a move between different small neighborhoods of these finitely many visits gives a limiting contact between them by compactness.

This works also if the distance estimate holds only along a further subsequence. Formally, if the two visits were in different contact components, take a transition between those components along a subsequence with fixed limiting ends, a contradiction. By uniqueness of partners, any equivalence class of visits at mutual distance \(o(g)\) therefore has at most two elements.

Take a component \((x,y)\) of \(\{f>t\}\). Its endpoint sites have X distance \(o(g)\). In fact their heights are \(tg+o(g)\), and the P arc joins them throughout at heights at least \(tg-o(g)\). Move both to this lower level along shortest ascents. Their projections lie in the same high-level part of the ambient graph there. Its diameter is \(O(T)=o(g)\) by [the metric estimate](metric_damage.md#4-application-to-damage). The same reasoning works with any physical connection staying at heights at least \(tg-o(g)\). Thus x and y are a contact pair.

By §2 this pair has a strict crossing from some point inside the excursion to another point outside its closure. Both crossing tips have the **same** height, strictly above t. The outside tip belongs to another open excursion above t. Use the approximating short jump, which stays above t in the scaled metric apart from vanishing errors by its length. It joins these high portions. Hence x,y and at least one further visit at t all have mutual physical distances \(o(g)\), impossible. This proves the collapse in §1. No estimate of the absolute maximum price or rank of passages to other P sites has been used.

## 4. A short crossing on an isolated pair

In the [finite decomposition into stars and monotone strips](../../astra63/finite_strips.md#statement) use the relation **restricted** to \([u,v]\). The decomposition uses only contact ordering and the four-jump test. Every physical test for savings inside \([u,v]\) keeps the two flanks of the original path and uses rungs off the **whole** P. In particular a normalized extremal endpoint is not a new graph terminal.

Take two closed rails A,B of positive lengths below \(1/10\), strictly interior to \([u,v]\), from one paired rectangle, with A first and B oriented backward. Suppose every contact meeting either goes to the other rail in the monotone relation, no interior point has a boundary partner, and both corresponding pairs of ends are approached by contacts from inside with both displacements positive. These are the isolated trims of [the pairing argument](../../astra63/strip_partition.md#isolated-trims-in-a-remaining-piece). The same isolation holds in X with respect to **all** P contacts, since no interior point can partner outside \([u,v]\).

A contact between the interiors is strictly crossed, and both tips of the crossing lie outside the **closed** rails by monotonicity and isolation. Its actual ear E of cost \(o(g)\) has one tip in the middle gap of the two rails and one on an outer flank. It therefore produces a simple terminal path retaining one rail and missing the other. Using E and its skipped portion of P gives a true simple cycle with the opposite pattern. This is the geometric part of [the two original templates](../../astra63/finite_strips.md#the-two-real-templates-on-an-isolated-paired-region). We do not assume a bound of order g on the prices of their other variations.

There is a simple route costing \(o(g)\) between the two paired ends, with visits to P confined to those rails. For each A site follow a shortest X path to the middle tip of E and stop at the last rail hit before the first P hit outside the rails. Such paths have length \(o(g)\) uniformly by §3. The stopping coordinates are uniformly close to a rail boundary in scaled positions, since otherwise the following portion yields an interior contact to a rail boundary or outside. Assign a side according to the corresponding pair of ends. Use trivial approaches at A's endpoints to enforce both sides. Connect the approaches from two adjacent A sites assigned different sides with their intervening edge and simplify. This proves the route assertion. A subpath restricted to the central part of the ordered crossing also avoids E in its open rungs by isolation.

## 5. A restriction on *any* such instance

The order calculation in [the ladder proof](jump_ladder.md#2-ordering-with-a-total-error) now gives a list of actual rungs increasing weakly on both rails, of summed prices \(o(g)\), whose consecutive displacements satisfy
\[
                      \sum_i\min(\Delta x_i,\Delta y_i)=o(g).
\]
Neither a lower path at price a nor a prohibition of gains is needed for that calculation. Include the two paired corners as additional reference points. The first and last displacements to these corners cost \(o(g)\) by the initial and final same-rail parts of the crossing, then by the no-boundary-partner condition. In detail, from a start tending to a rail end all successive same-rail moves pay their displacements. The first rung therefore starts at that limiting end. Its other tip cannot limit to an interior site, or to the far corner by monotonicity and the two interior approximations. The same argument works at the last rung. The projection onto the ordered list changes individual coordinates by \(o(g)\). All retained rungs have private open parts.
