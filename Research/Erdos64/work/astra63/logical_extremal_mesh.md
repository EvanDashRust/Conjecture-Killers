# Extremal logical distances with real prices

This [saturation argument](logical_saturation.md) uses logical connectivity, without imposing three-connectivity on slot interiors. It is a written implication under the [extremal mesh](extremal_mesh.md), [threefold argument](geodesic_threefold.md), [degree-loss margin](damaged_margin.md) and the splitting input below. It does not infer growth from one finite witness.

## Class and two length conventions

Use any connected logical subgraph G of a finite simple 3-connected H. Each G edge has one full private real slot, bare or as in [the physical model](general_pole_geometry.md#physical-bodies-and-decomposition). The expansion is simple, dyadic-free and of order at most N. Fix \(J_0\ge1,\delta_0>0\). Every slot of maximum price above \(J_0\) supplies an interval of excess at least \(\delta_0\) times that maximum. Put \(L=J_0(1+1/\delta_0)\). In any dyadic-free fold retaining such slots, sums of maxima around simple logical circuits are at most L times their number of edges by [the mean circuit test](nested_success.md#a-circuit-test-that-survives-a-fold).

For two distinct logical terminals let d be their **logical** distance, b their greatest **physical** price. Require the number of G sites losing any H incidence to be at most \(C d^{1-\epsilon}\), with C and \(\epsilon>0\) fixed. Enlarge C to at least ten and decrease \(\epsilon\) to at most \(1/2\). Actual bivalents and leaves occur only at these damaged logical sites. Thus the total deficit is \(O(d^{1-\epsilon})\).

Let \(\lambda\) be the limiting infimum of \(b/d\) as \(d\to\infty\) in this class with these constants. The infimum of the empty set is infinity. If finite, \(\lambda>2\) by [the margin with damage](damaged_margin.md), since the actual shortest price is at least d. In such a sequence \(N=\infty\), so strict-order inputs are legal. For every member of the class with growing logical distance h, the physical maximum is at least \((\lambda-o(1))h\), uniformly above a lower cutoff tending to infinity.

## Input from the logical split

Use [logical splitting and localization](logical_geodesic_split.md) on any sequence \(b=(\lambda+o(1))d\), and work on its subsequence. Here is the precise input needed.

* On a logical geodesic P, disjoint sections of total length \(d-o(d)\) have geometrically spaced nominal scales D tending uniformly to infinity. A section has length at most D and at least \(D^{.97}\) different private starts. At each scale there are \(O(dD^{-.08})\) different labels. The support and overlap rules are those of [the moving split](geodesic_weak.md#splitting-with-a-moving-threshold).
* A record has a private link from its start a to a joint x, of logical length \(t=O(D^{1.005})\), and a connected large U with just three exterior sites x,y,z. There is one logical exit to each of y,z, from distinct v,w. Each exit slot uses one physical edge at its label. There are one or two logical contacts with x. Keep the logical graph on U alone if one, using its neighbor u as entrance. With two, include x itself and these edges, and set \(u=x\). Write W for this graph and also for its expansion when taking prices. Keep the exit slots separate. A fold merging y and z to a fresh r, keeping both complete slots, is simple and dyadic-free. This remains so after omitting the leading slot and x in the one-contact case.
* W is logically 2-connected, with logical circumference \(c\gtrsim D^{1.02}\). Every simple logical path in W has length \(O_k(D^{2.04})\), using the previous parent bound with fixed split ratio k. Its only possible losses relative to H are at u,v,w. Its expansion is 2-connected by the [slot test](binary_transits.md#passing-to-a-child), with at most these three sites below degree three. In particular **every pair** among them has a real unit change, and for physical maximum B tending to infinity and minimum A,
  \[
                      B-2A\ge \rho B                                    \tag{1}
  \]
  for some fixed \(\rho>0\) by the margin with one further bivalent. The same facts about records hold in the pooled split used later.

For a label h write j for its inward endpoint, \(B_{uj}\) for the physical maximum in W and \(p_h\) for the maximum of the **exit slot alone**. Use the lower bound
\[
                       q_h=B_{uj}+p_h.                                 \tag{2}
\]
Ignore the link and a possible x,u slot in this bound, even if very expensive. In a real traversal use them at their full prices. The exit is kept in (2) since both such slots are required on the eventual physical return.

We have
\[
             B_{uj}\ge c/2,\qquad p_h\le L(c+2),\qquad
             q_h=O_k(D^{2.04}).                                         \tag{3}
\]
Link the prescribed sites disjointly to a longest logical cycle for the first bound. For the second close the exit slots by a v,w arc on a common logical cycle in W, using the successful fold. For the third use [the forest price bound](path_forest_cost.md) with one path inside W. Every logical edge there is a nonbridge and every logical cycle satisfies the mean price test. The sum of maxima on a logical path in W is at most \(100L\) times the longest logical path order in W.

Write \(f(h)=\operatorname{dist}_G(s,h)\) in **logical** edges from the initial terminal s, so \(f(a)=a\) in geodesic coordinates. For \(R_h=|a-f(h)|\) the logical distance from u to j within W is at least \(R_h-t-2\). Thus
\[
                   B_{uj}\ge(\lambda-o(1))R_h.                         \tag{4}
\]
When \(R_h<c/(4\lambda)\) use (3). Otherwise \(t=o(R_h)\) and W itself is in the fixed class.

## The interval accounting

Call a straddler \(y<a<z\) on P free if both \(q_h<(\lambda+\sigma)R_h\), for fixed \(0<\sigma<1/(100(\lambda+1))\). The conclusions needed from [the threefold assignment](geodesic_threefold.md#the-necessary-straddling-record) and [the free orientations](extremal_mesh.md#free-orientations-and-the-accounting-identity) hold with these prices. Here are the checks for the mixed lengths.

1. Orient a free record either way. Its smaller span is at least \(1/(2(\lambda+1))\) times the larger. Indeed each is at least \(c/(2(\lambda+1))\). A logical cycle through u and the far contact has both arcs of length at least the larger span minus \(t+2\). Thus the near arm has price at least the larger span minus \(t+2\) by (3). Each free span is larger than \(D^{1.01}\).
2. For other records with both labels on P, assign an arm whose q is at least \((\lambda+\sigma)\) times the span whenever one exists. The remaining ones have both labels on one side. Orient the line locally as \(a<z<y\), and set \(R=y-a\). The near span is at least \(R/(4\lambda)\) by the same common-cycle test, or else a rich arm was available. Use the far arm. The proper y,z passage avoiding x in this assignment costs at least \((y-a)+(z-a)-O(t+1)\) already in **logical** edges. From a neighbor of x in U take a two-fan to y,z avoiding x. A one-site obstruction would trap U sites behind it and x. The two disjoint branches are bounded below by logical distance from a after subtracting the link and one edge each.
3. With \(\eta=1/(1000(1+\lambda)^2)\), use the same short-span discard, two innermost ordinary partners and minimum interval subcovers as in the cited proof. The ratio for the short-span discard is \(D^{1.02}/D^{1.01}\) by (3). On a selected chain the reversed overlaps use at least their logical lengths. At small adjacent overlaps an ordinary interval can still use the two-arm replacement, or its partner and the proper y,z passage. The price lower bounds in units of R remain \(1/4+\lambda/(1+\eta)-o(1)\) and \(1+\lambda/(1+\eta)-o(1)\), respectively. Removing a reversed segment costs only the **logical amount previously credited**. No large physical cost is subtracted against a lower bound that never credited it. Free arms remain intact, as the partner pool consists of ordinary records only. For large adjacent overlaps the original overlap charge is also in logical units.
4. For uncovered sections with an off-P label h take radius \(\max(c/(4\lambda),R_h)\). Its assigned q is at least \(\lambda-o(1)\) times this radius. All radii are polynomial in D by (3),(4). Grouping by h, D, geometric radius and spatial bin still gives only the previous logarithmic factor. The paired hub cost is a lower bound on a **single physical** return. Its two prefixes and arms are private apart from the specified label. Select disjoint spans without repeated hubs. The loss of components of the subcover is in logical units. The unused P gaps cost at least their logical lengths.

Write V for the union of assigned intervals, O for total consecutive overlap, A for total selected nonfree span, T for the sum of selected hub radii. The same estimates now give, for some fixed \(\xi>0\),
\[
       d-|V|\le(2+4\eta)T+o(d),\qquad
       b\ge\lambda d+\xi(A+O)+T-o(d).
\]
Here one can take \(\xi\le1/3\) to pay for O and A on dropped components. Thus
\[
                       A+O+T+d-|V|=o(d).                               \tag{5}
\]
These estimates allow arbitrary free orientations. The versions retaining the particular free prices instead of substituting (4) are needed in [saturation](logical_saturation.md).

## Return at the extremal pair

There must be free records, and one can send \(\sigma\) to zero sufficiently slowly. Choose such a record and set \(r_y=a-y,r_z=z-a,H'=r_y+r_z\). Write \(\ell_{ij}\) for logical distances in W and \(B_{ij}\) for physical maxima there. Equations (2),(4) and the definition of free force
\[
 \ell_{uv}=r_y+o(H'),\quad \ell_{uw}=r_z+o(H'),\quad
 B_{uv}+B_{uw}=(\lambda+o(1))H',\qquad p_y+p_z=o(H').                   \tag{6}
\]
For the distance upper bounds apply the extremal lower ratio to the growing distances in W. Now \(H'-2\le\ell_{vw}\le\ell_{vu}+\ell_{uw}\) by geodesicity and the triangle inequality. Also \(B_{vw}\le B_{uv}+B_{uw}\) by approaching any v,w path in W from u to its first hit and using the two directions separately. Thus **the v,w pair itself realizes the limiting ratio**, and has a real additional return through r in the successful fold of physical price at most \(p_y+p_z=o(\ell_{vw})\). It is internally disjoint from W. This return can be fixed at any actual realization. It need not have length two.

## Passage mesh at every extremizer

Sections containing free starts of span at least a fixed \(\epsilon' d\) have total length \(o(d)\), as in [large free starts](extremal_mesh.md#no-positive-mass-of-large-free-starts). A section of scale \(D\ge d^{.99}\) cannot be active. An on-P arm alone costs more than b, or two starts share an off-P label by the label bill, with the same contradiction. Hence every section has length \(o(d)\). If the asserted total were linear, choose two starts in that mass separated by a fixed positive fraction of d and closer than half the smaller of their spans. Orient them toward each other. Keep these two intervals, drop their sections, and orient or omit the other free intervals exactly as in the cited proof. Coverage of the intervening union is automatic. If both intervals are selected in the subcover their overlap violates (5). If one is omitted a positive length of its own exclusive portion must be paid by nonfree spans, also impossible by (5).

Use the resulting simultaneous free passages, first excluding large free starts with \(\epsilon'\downarrow0\) slowly and then taking \(\sigma\downarrow0\) sufficiently slowly. As in [the construction](extremal_mesh.md#passing-to-small-simultaneous-passages), their logical spans \(r_i\) have sum \(d-o(d)\), maximum \(o(d)\), and minimum tending to infinity. The connectors through overlaps and gaps are actual P sections. Every choice of the physical W passages between the assigned contacts is simultaneous. Slots with different logical edges have private interiors and are used once. Each W has logical terminal distance \((1+o(1))r_i\) and physical maximum \(B_i=(\lambda+o(1))r_i\).

Finally fix **all** connectors at actual maxima, including the initial leads that were ignored. Their total real price is at most
\[
                                b-\sum_i B_i=o(d).                      \tag{7}
\]
This uses the existence of the one simultaneous traversal. There is no claim that a W minimum is close to \(r_i\). The strict physical margin (1) will take its place.
