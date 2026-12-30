# Every gap is sublinear on the logical circumference scale

30 December 2026 UTC. This is a written consequence of [clipping](clipped_routes.md), [sublinear logical distance](clipped_logical_distance.md), [short-path prices](shadow_prices.md) and the [physical gap theorem](vanishing_gaps.md). It uses a weighted form of [access to a union of short routes](short_route_coverage.md). There is no need to bound the largest price by a constant times M in advance.

## 1. A finite comparison

Take a finite connected simple graph H with distinct sites s,t. Give each edge e a nonempty finite set of positive integer prices, with least and greatest elements \(d_e,p_e\). Allow all choices independently on a single simple s,t path. Use the following quantities.

* L is the diameter in the metric with edge lengths \(d_e\), and \(d_*=\max_e d_e\).
* B is the greatest sum of \(d_e\) on a simple s,t path. Let F be the union of all such paths.
* J bounds the largest consecutive gap on an individual edge, with zero for a singleton. Initial distances from zero are omitted from J.

Suppose a,b are consecutive prices of the full path menu and
\[
                   g=b-a>\max(J,2L+d_*).
\]
Then
\[
               b\le B,\qquad p_e\le a\quad(e\in E(F)).          \tag{1}
\]
In particular, if on every path deleting at most h edges leaves a sum of maxima at most U, the maximum P of the path menu satisfies
\[
                                 P\le U+h(B-g).                 \tag{2}
\]
No order or dyadic hypothesis is used in this comparison.

Each path has its prices wholly on the low side or wholly on the high side. Starting at the simultaneous minima one can raise the choices one edge at a time in jumps at most J. Hence b itself is the minimum bill of some path, proving the first assertion of (1). Take W to be the union of all the low paths. It contains both terminals.

For distinct x,y in W there are vertex-disjoint approaches inside W from s,t to x,y in some pairing, of combined minimum bill at most a. A common low path suffices if there is one. Otherwise take one low path through x and one through y. On the first send half a unit from each end toward x, on the second do the same toward y. Vertex loads are at most one, counting the half streams arriving at their destinations, because neither chosen destination occurs on the other path. Total cost is at most a. Integral minimum-cost flow in the directed network with one unit gate per vertex and both orientations at the edge costs gives the approaches. Trivial approaches are allowed.

A missing edge between W sites would therefore give, on inserting it between these approaches, a path with minimum bill at most \(a+d_*<b\). This must be a low path, impossible. Now suppose a component outside W sees two distinct W sites. Take a shortest W-ear through this component, in the minimum weights, of length r with distinct ends. There is an interior vertex at along-ear distance at most \(d_*/2\) from its midpoint, unless \(r\le 2L+d_*\) already. From it reach W at first hit by a path of cost at most L. Append the part of the ear to an end different from the hit and erase loops. This remains a W-ear through the component, as its ends are distinct and internal points were outside W. Therefore
\[
                     r\le L+(r+d_*)/2,\qquad r\le 2L+d_* .
\]
In the small case only the second inequality is needed. These accesses inside W with the ear between them give another low path with a new edge, impossible. Every edge on a simple s,t path thus occurs on some low path. Since **all** the prices of that low path are at most a, (1) follows. Applying it to the exceptional edges proves (2).

## 2. The physical scale change

Use actual [ordinary derivations](general_pole_geometry.md#physical-bodies-and-decomposition) strictly below the one-defect minimum order N, with their common maximum marker-free logical circumference M, increased to three. Use the [qualification](clipped_routes.md#1-scope) at the opening under study. This includes all proper occurrences, enclosed roots and roots with \(E\le C_0K\) for a fixed constant. Each raw child of **any** root is proper.

In a qualified rigid opening take any connected logical subgraph H with \(z=o(M)\) sites missing any star incidence of the original 3-connected completion. The marker remains unavailable. Take arbitrary distinct s,t of H. Expand its slots fully. As M grows we claim the following implication, uniformly for fixed \(\eta>0\).

> A consecutive physical s,t gap \(g\ge\eta M\) requires a gap of size at least g **on a single slot of H**.

Indeed use the slot menus as edge prices. In the notation of §1,
\[
                     L+d_*=o(M),\qquad B=O(M).
\]
The [logical distance bound](clipped_logical_distance.md) gives \(o(M)\) logical steps between any two sites of H. By [short-path pricing](shadow_prices.md) every such path has minimum bill \(o(M)\), including each individual slot. For B, use [clipping](clipped_routes.md#1-scope) with \(U=O(M), h=O(1)\), and bound each exception at its minimum.

If the implication fails along a sequence, (2) gives \(P=O(M)\) on that sequence. The full expansion of H is connected and below N, and has at most z sites of degree below three. Interior slot sites are full by the physical construction, and every full logical star keeps at least three incidences. Its simple s,t paths are exactly the logical paths with their true independent prices. Apply [the connected physical gap theorem](vanishing_gaps.md) to get
\[
                      g\le\epsilon P+K_\epsilon(z+1).
\]
Choosing \(\epsilon\) sufficiently small contradicts \(g\ge\eta M\). This proves the implication.

## 3. Descent and scope

All of the following gaps are \(o(M)\), uniformly as \(M\to\infty\).

1. Consecutive gaps of **every whole slot**, even in an unqualified root.
2. Consecutive gaps, including the distance from zero, of the terminal menu of every qualified raw body.
3. Consecutive gaps, including the distance from zero, between any two logical vertices of a fully expanded H as in §2. This includes turns in the two nonsingleton shores of an incompatible split in a qualified occurrence.

For an independent serial sum with any fixed translation, each internal gap is at most the largest internal gap of a summand. Start at all minima and raise one price at a time. For a dipole with qualified parent the two branch minima are \(o(M)\) by [the branch calculation](shadow_prices.md#6-short-physical-minima). Thus a gap \(g\ge\eta M\) of the union has a branch whose prices straddle it, since the branch reaching b has minimum below b. It has an internal gap at least g.

If assertion 2 fails for internal gaps, fix \(\eta>0\) and take a deepest qualified raw occurrence with gap \(g\ge\eta M\) in each violating derivation. At a rigid opening use §2 on the whole opening, with at most two lost stars. At a dipole use the branch calculation. Either way one whole slot has an internal gap at least g. Its serial sum gives a proper raw child with such a gap, contradicting depth. The scale has remained the **same M** throughout. Raw minima are \(o(M)\) by [short-path pricing](shadow_prices.md). The serial observation now gives assertion 1. Assertion 3 follows from §2 and the estimate for L.

The distance from zero in assertion 1 can be included in a qualified opening. Nothing here proves it for a serial slot at an arbitrary unenclosed root. The argument gives internal gaps for sums of whole terms, including all actual prices on a fixed logical path or circuit. It gives no gap from zero for a long prescribed route.

## 4. A circuit consequence

On any genuine logical circuit, keep one part with an independently realizable interval \([l,u]\) of width at least \(\eta M\), for fixed \(\eta>0\). Let \(A_i\) be the remaining independent whole slot or raw menus and let v count the remaining extra units. No term is counted twice. At large M,
\[
          \sum_i (p_i-2d_i)< v+2l-u .                          \tag{3}
\]
Indeed the interval absorbs all remaining terms to their full hulls, since all their gaps are smaller than its width. A simple physical cycle is realized at every price in the resulting interval. Its upper endpoint must be below twice its lower endpoint. The same calculation works with other independent menus from §3.

In particular a slot with \(p_e/M\to\infty\) cannot coexist on a single circuit with a linear number of other nonbare slots. More generally one cannot have a linear number of independent changes by one, anywhere in a **single** genuine exterior of this slot, with total lower cost \(O(M)\). For the nonbare assertion, remove the bounded number of exceptions in [clipping](clipped_routes.md), including the selected large slot. At all remaining nonbare slots take one unit change each by [ordinary unit changes](cardinality_prices.md#2-uniform-data-including-at-a-turn), and leave the other exceptions at minima. These minima together with the bare edges cost at most \(K=O(M)\). This produces the prohibited interval, since \(d_e\le K\). A bank only known to realize even steps does not by itself supply that interval.

At an individual edge of a qualified rigid opening even \(E(A_e)=o(M)\) in absolute value. Delete the edge, which preserves connection by 2-connectivity. The remaining subgraph has at most four lost stars, so it supplies a genuine return at cost \(o(M)\) by the metric bound. Use this return for the upper bound, and the singleton minimum for the lower bound.

These are scale bounds. Width \(o(M)\) can still matter at a much smaller dyadic target. This does not give an absolute ceiling on M or a result at the first finite obstruction. [The checks](check_circumference_mesh.py) with [receipt](check_circumference_mesh.txt) test low-route coverage, its price consequences and interval absorption. Of 19,275 small connected menu systems, 676 gaps above J have full low-route coverage and 4,934 do not. The latter all meet the diameter bound. None exceed both thresholds in this sample, so the implication at those thresholds relies on the written proof. These controls do not verify the analytic dependencies.
