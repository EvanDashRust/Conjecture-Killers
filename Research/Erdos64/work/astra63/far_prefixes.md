# The first private prefix of every far return

30 December 2026 UTC. An application of the [stopping ratio](ratio_windows.md#6-a-stronger-scale-comparison), [three separated rails](three_rail_caps.md), [long signed tripods](long_bare_stations.md#2-a-long-signed-tripod) and [short initial changes](private_prefix_changes.md). Unlike the earlier long-price condition this uses **span only**. All counts are asymptotic.

## 1. One common choice of scales

In the stopping setup put
\[
 d=2^{(\log_2 m)^a},\qquad V_j=2^{(\log_2 d)^{10^{-j}}}
\]
for a fixed \(0<a<1\). Round integer scales as necessary. Every \(V_j\) dominates every fixed power of \(V_{j+1}\) and of \(\log m\). Suppose a matching of proper bare returns avoiding the common preliminary cut has span at least d. A tip x at either end may be specified for each member. Take the common initial cut of power-saving size in m, including protected sites and any allowed initial damage. We can also include \(O(m/V_{25})\) further deleted sites initially, with the matching avoiding all of them. All such tests are in the original stopping domain. We can disregard direct unit chords at a cost at most \(m/V_6\) by [ordered turns](ordered_donor_turns.md).

Apply the [first inner test](first_bare_rung.md#1-the-geometry-and-rank-test) at the first interior vertex w after x of every remaining member. Its simultaneous triple count is **less than \(m/V_{26}\)** for large m. Indeed otherwise a family of \(\Omega(m/V_{26})\) disjoint unit-leg tripods extends the given stubs. Those with maximum pair length at least \(V_{25}\) are \(o(m/V_{26})\) by [the signed long bound](long_bare_stations.md#2-a-long-signed-tripod) with T there equal to \(V_{25}\) and \(\gamma=1\). That argument requires just the maximizing comparisons for these tripods and the protected steps, with \(\log m=V_{25}^{o(1)}\).

Thin the short ones by \(O(V_{25})\) to miss every other retained original path. This one-sided conflict count uses the number of **sites on the short tripod**, irrespective of the original path length. Follow the original path from its far tip backwards to the first tripod hit. If its tip is already one of the other two feet just keep the tripod. Otherwise extend the touched arm toward the old far tip, replacing its discarded tail. A hit at w allows either replacement. This keeps the unit stub and the old far tip on a genuine bare tripod, with privacy between records. Those with a new pair length at least \(V_{24}\) again cost \(o(m/(V_{26}V_{25}))\) by the same long bound. The others contradict [the all-span unit tripod estimate](three_rail_caps.md#4-all-short-unit-tripods-with-a-far-pair) with cutoff \(V_{23}\). This proves the rank assertion.

## 2. No adjustable initial part

Enlarge the cut to H by the first inner test, losing \(O(m/V_{26})\) records and paying \(O(m/V_{26})\) labels in total. For each remaining record there is a separator x,v with v strictly after w on the old path. Its private region U, the component of w after removing H,x,v, sees no further rail site. It has the joint privacy of [the two-site proof](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces). The open x,v part is in U, the old suffix after v misses U, and all through paths between x,v through U are bare, by extension to a proper return. We include **all** the slots to H for the individual fold on this region.

An unsuccessful individual fold costs \(O(m\log m/V_{26})\) in total. Let \(b_0=V_{27}\), \(F_0=V_{35}=2^{(\log_2 b_0)^{10^{-8}}}\). Consider the records where **any** two x,v through paths differ by one or two. Extend both by the old suffix. A record with a resulting price above \(F_0\) can be charged by [the adjustable tail](adjustable_bare_tail.md) using its two options, at cost \(O(nF_0^{-\xi}\log^{10}(2n))\) in all.

If both prices are at most \(F_0\), use [the short version](private_prefix_changes.md) at \(b_0\) in place of d. Its new damage allowance holds since \(V_{26}\gg b_0^2\). It costs fewer than \(m/F_0\) further records. Thus one loses only \(o(m/V_{36})\) overall. In the case of v at the old far tip no activation is lost through an assumed empty open part, since U contains w. A direct shortcut bypassing U is not needed.

For every surviving record the successful fold now gives the following alternatives, by [the prefix comparison](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label).

* A real power arm from x to H on that region, with the possible extra visit to its own far tip as specified there.
* A two-edge forced prefix \(x,w,v\), with a nonbare slot from w directly to one H label. Its full prices are available from w. Adding the first step to x is not certified to preserve any power.

If there are at most two physical incidences to the folded apex, its through core is a path of at most three steps. This includes the possibility v itself is the far tip.

## 3. Selecting both ends

The exponents above are deliberately separated so that the entire calculation can be repeated from the other end. More explicitly shift every subscript **except** 6 and 23 by four in the second application. The previous cut is within the new initial extra budget \(O(m/V_{29})\) since \(V_{26}\gg V_{29}\). The cutoff \(V_{23}\) for the unit-tripod theorem still dominates all new short-leg bounds. Thus for a second cut of order \(O(m/V_{30})\) the total loss of records in both applications is \(o(m/V_{40})\). Discard first regions meeting the new cut. As in [the label transfer](cross_power_receivers.md#7-impact-on-the-narrow-stopping-case), surviving regions of opposite ends of **different** original paths are private. On the same path their overlap is allowed.

The [sharpened ratio test](ratio_windows.md#6-a-stronger-scale-comparison) can be applied with \(\zeta=10^{-42}\) before these arguments. At one d of its finite list it gives a bare matching of size \(>m/V_{42}\). Every estimate above holds simultaneously on that finite list for large m. Thus both-end conclusions are nonvacuous under the narrow-width hypothesis. They impose no lower bound on the lengths of the matching members beyond the separately excluded direct case, and they do not yet eliminate the occupied-label and small-price possibilities.
