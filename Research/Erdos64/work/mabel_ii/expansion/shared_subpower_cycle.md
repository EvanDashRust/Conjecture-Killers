# Subpower degree forces subpower circumference in the one-defect minimum

2 January 2027 UTC. This deduction uses the [minimum two-path clock](shared_two_track_clock.md), the [full-price width test](shared_body_width.md) and the [square-root gap](expander_metric_degree.md). The first excludes a large rigid atom. The second is used inside a true proper body on a longest cycle. It cannot be replaced there by an interval claim at an unknown physical order or by a width assertion about a union of different terminal colors.

## 1. A body and its true opposite side

Use original size parameter n and strict one-defect comparison cutoff N. Let a finite simple dyadic-free graph G of order at most \(\min(n,N)\) have at most a bounded number of sites below degree three and maximum degree \(n^{o(1)}\). Suppose an ordinary body A of strict order below N occurs as a subgraph of G, with ports x,y, bivalent there, and all its open stars full and retained. The only contacts between A and its edge exterior are x,y. The exterior graph uses the edges of G outside A, with no open site of A. Assume an exterior x,y passage exists. Let m and M be respectively the maximum terminal price in A and in this exterior.

Use the physical hypotheses of [the width test](shared_body_width.md#1-statement), and also [the short generator scale](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) if G is 2-connected. For this section we need only that both terminal minima are at most \(s=n^{o(1)}\). This follows for 2-connected G under the stated rank hypothesis. The parity of incidences at x belonging to A is nonzero on a genuine cycle made from the two sides. Some short generator thus crosses, giving a proper transit in each side. Use also the [metric and gap hypotheses](expander_metric_degree.md#1-result) on physical 2-connected blocks with boundedly many lows.

The following situation is impossible for any fixed \(a>0\) along an unbounded sequence:
\[
                         m\ge n^a,\qquad M/m\ge n^a.             \tag{1}
\]
Indeed in A there is a true interval \([l,u]\) of width at least \(\sqrt m\, n^\delta\) for a fixed \(\delta>0\) by [the full-price result](shared_body_width.md#1-statement). No choice beyond that interval will be required.

Discard exterior components away from x,y and take the block chain of their component between x and y. It has at most s blocks by the minimum bound. Every block on this chain has a bounded number of low sites. In fact only x,y and the old low sites can have lost the full-star property in the exterior. Each further site low within a block must have some attachment off the block. Each attachment at a different joint contains an exterior low, since otherwise restoring the joint and pruning it if a leaf gives a one-defect contradiction of strict order. The strictness holds since the tested exterior omits open sites of A. Thus only boundedly many such joints occur, even if several components can meet one joint.

Minimize all chain members except one of maximum at least \(M/s\). This remaining member is a genuine 2-connected block, with its entry and exit as prescribed endpoints. Its maximum is much larger than m. Let r be the least total price on the exterior, so \(r\le s\). The prices after minimizing the other blocks begin at r, and successive gaps up to an upper total price t are at most
\[
                              \sqrt t\, n^{o(1)} .
\]
Use [the degree form of the price test](expander_metric_degree.md#1-result) at the upper path of the remaining block. Its bisection cost is subpower at the actual low count by [metric damage](metric_damage.md#4-application-to-damage). When its minimum is within the allowed gap the same comparison is immediate from that minimum. Costs of the other blocks give the same translation throughout this particular test.

Take the least dyadic \(\Pi>u+r\), so \(\Pi\le 2(u+r)\). Use the first such exterior total t with \(t\ge\Pi-u\), possible by (1). Since \(\Pi-u\le u+2r\le m+2s\) and the gap into any higher polynomial price is a vanishing fraction of that price, \(t\le3m\) eventually. Hence
\[
                  0\le t-(\Pi-u)\le\sqrt{3m}\,n^{o(1)}<u-l.
\]
Use price \(\Pi-t\) in A, with this exterior. The two sides have disjoint interiors and no common edge. Their union is one actual simple dyadic cycle, a contradiction. In particular this test compares widths and gaps at the same actual **price**, even if neither order is comparable with m.

## 2. No polynomial terminal maximum in an ordinary body

Use a sequence of ordinary bodies G, of order at most n and strictly below N, with subpower maximum degree and subpower distance between their ports. Use the inputs of §1 and of [the two-path clock](shared_two_track_clock.md#7-applying-this-to-genuine-ordinary-bodies), including the actual distance bound after at most two losses. We claim
\[
     \boxed{\quad \operatorname{circ}(G)=n^{o(1)},\qquad
                \max\{\text{ordinary terminal prices in }G\}
                                                   =n^{o(1)} .\quad}    \tag{2}
\]
By the clock, every rigid skeleton in the decomposition has logical circumference \(n^{o(1)}\), uniformly. Its diameter bound alone is not being used to bound the circumference. The additional physical cycle-diameter comparison is the last part of that application.

Every nonbare slot of every occurrence has subpower minimum price by generation in G, as in [the short link check](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence). Consequently it has only subpower many child bodies in series since each passage has positive price. The same holds for an individual nonunit parallel branch. The number of unit joins on a series string is at most one more than the number of child bodies. Thus on any one logical circuit or terminal route of a single occurrence the number of crossed children and the total cost outside them are subpower. All these estimates use one ambient n independently of depth.

Suppose a longest physical cycle C in G has price \(p\ge n^\alpha\) at some fixed \(\alpha>0\). In the [physical derivation](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) descend while all of C is in a single child. At the last occurrence C crosses slots on a simple marker-free circuit, allowing the two opposite alternatives at a parallel node. Indeed one-slot confinement in a series chain would put the entire cycle in one child, since no simple cycle can cross a block cutvertex twice. At a rigid node, successive visits to distinct skeleton vertices correspond to through passages of their links. An excursion confined to one skeleton contact could not leave again without repeating it. Thus the stated costs apply to this first circuit.

Each crossed child is traversed at its true maximum, since any longer transit could replace the one on C with all other portions fixed. In particular one crossed child has maximum at least \(p n^{-o(1)}\). Within that child follow its actual maximizing path on C. Again every crossed child is maximizing individually on this **same** cycle, and the subpower bills apply. Continue by a largest crossed child while above \(\sqrt p\). A leaf costs only subpower, so the first selected child A at or below this threshold has
\[
                              p^{1/2-o(1)}\le m_A\le\sqrt p .
\]
Only the immediately preceding step is used for the lower bound. We have not multiplied small losses down an unknown number of levels.

This A is a genuine proper body of strict order. The rest of C gives an actual opposite passage of price \(p-m_A\). There are no other contacts on the open sites of A. Apply (1) with any sufficiently small fixed \(a<\alpha/3\) to obtain a contradiction. Thus the physical circumference is subpower. Any long terminal path and the assumed short one would give a long cycle by splitting the former at all sites of the latter and closing a longest gap, as in [the marker comparison](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence). This proves (2).

There is also a shorter route from the logical circumference conclusion to (2) **if** [the polylogarithmic full-price comparison](../../astra63/nearly_linear_prices.md#parameters-and-conclusion) is used with all its separate inputs. The choice of an intermediate crossed body above avoids reliance on that price comparison or its detour margins.

## 3. Boundary order at the initial two-terminal block

The same conclusion applies to a single initial ordinary body of order **equal** to N when its two ports are nonadjacent, and all other hypotheses of §2 hold. We record the order checks because the [full-price width result](shared_body_width.md) was stated only below N.

The initial decomposition uses the [physical cut construction](../../astra63/rigid_connector_budget.md#direct-construction-in-the-rigid-case). The local pole and off-chain comparisons apply to proper pieces, missing another skeleton vertex, a different parallel interior, or the exterior of a smaller occurrence. If the initial node is parallel, both alternatives have nonempty interiors because the ports are nonadjacent. Hence either alternative together with both poles is strictly smaller. At a rigid node each slot and its two poles miss the other two or more skeleton sites. All such connected open components, and all actual child bodies, are therefore strictly below N. The root itself has exactly the two given bivalents. Its prescribed short port distance was an input. The rank projection and actual distance estimates apply through order \(2N\) at this low count. Every bare wave uses [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) through order N, and the linear edge upper bound there likewise includes equality. The physical cycle-diameter input includes this order as well. Thus the clock applies to every rigid skeleton just as in §2. The body A selected from a large actual cycle is a **child**, so §1 uses the width theorem only at strict order. The exterior used there omits actual open sites. This justifies the endpoint case.

## 4. At the least one-defect order

Let X have minimum order N among dyadic-free simple graphs of minimum degree at least two with at most one bivalent. Use all the physical inputs above. If necessary assume edge minimality among these graphs at that order **when there is no bivalent**. Then in any sequence with \(\Delta(X)=N^{o(1)}\) we obtain
\[
                             \boxed{\operatorname{circ}(X)=N^{o(1)}.} \tag{3}
\]
Take \(n=N\) throughout. The claim is a uniform implication under the stated input comparisons. It is not a bound on N.

X is connected by minimality, and is 2-connected by taking a component away from the possible bivalent at any cut site, restoring the site and pruning it if a leaf. If a bivalent z exists, remove z and let x,y be its two neighbors. Both become bivalent, since otherwise the remaining connected graph would contradict the strict comparison. The distance between x and y in \(H=X-z\) is subpower by [the one-site distance estimate](radial_distance_damage.md#1-result) at the bounded degree of z. If X has no bivalent, edge minimality forces both ends of every edge to have degree three. Delete one edge xy to form H. The new x,y are bivalent and nonadjacent. They have a subpower connecting path by a short cycle through xy from the generator rank and 2-connectivity.

In both cases H is a chain of blocks between x and y. A side block away from them contradicts the one-joint test at strict order. The number of chain members is subpower by the x,y distance. Each nonbridge block has exactly two bivalent chain sites and full other degrees. At a proper block this follows since a larger degree at either chain site would violate strict comparison. If the block is the whole H the two bivalents are already given. Its own port distance is subpower since an x,y geodesic traverses it. Thus (2) applies in every nonbridge block, using §3 only for the possible whole H of order N in the edge case. The size estimates are uniform by taking any offending block on a subsequence. Their summed maximum terminal prices, including bridges, are subpower. A cycle in X either stays in a block of H or opens to an x,y path there by removal of the specified vertex or edge. This proves (3).

A polynomial circumference at this minimum thus requires polynomial degree. Neither case gives an unrestricted order ceiling. In particular a subpower circumference still permits a growing order, and the one-defect order has not been identified with the ordinary minimum.

[Controls](shared_subpower_cycle_check.py) and [receipt](shared_subpower_cycle_check.txt) test the exterior arithmetic, true traversal of cut sides and the intermediate size selection.
