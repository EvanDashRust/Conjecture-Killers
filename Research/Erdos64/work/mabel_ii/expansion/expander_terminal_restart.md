# A local failure bill instead of the last ambient volume term

2 January 2027 UTC. The last estimate in [the ear restart](restart_power.md#2-physical-branching-with-a-scale-chosen-for-the-generation) counts all remaining sites against n. Here every terminal node supplies actual **failed geodesic windows** with disjoint collars. They can be priced at a smaller common scale u. The proof uses no rank bound on that scale. The scale drop in §4 matters if the estimate is iterated.

## 1. The local test

Let B be a simple base path with at most h successively added ears as in [the covering-path proof](cheap_tree_count.md#1-a-fixed-amount-of-paid-material). Use the two ends of the original path as terminals. Take one covering terminal path P traversing the entire latest ear, or just the original when there is no ear. Let I be an interval of t consecutive **internal sites** of that last ear, or of the original path in the latter case. Write \(B^-\) for the part before the last ear, using the empty graph when none was added. The site sets of I and \(B^-\) are disjoint.

Take integer \(u\ge2\). In the ambient graph X assume at most K distinct prices among all simple paths between the terminals using edges of B plus at most \(10^{23}Ku\) further edges in the closed \(200u\)-neighborhood of I, at \(K\ge2\). An upper bound K on **differences** among the same paths is sufficient. No such supplementary edge is allowed farther from I. The exponents in the constants are only for the fixed-price input of §2.

When \(K^4u^2=o_h(t)\) and u is sufficiently large, one can select \(\gtrsim t/u\) u-step sections on I which

1. are geodesic in X and have pairwise disjoint closed \(3u\)-neighborhoods, all missing \(B^-\);
2. have **no** longer simple substitute of price at most \(3u\) whose open vertices lie strictly in both u-balls of X.

In particular they fail the protected interval test at u for any fixed strict slope used in the restart. There is no requirement that the last ear be originally geodesic or much longer than its qualification threshold.

## 2. Short departures from the active interval

Call a site x of I exposed if it starts a simple path of price \(1\le p\le40u\) to a different site y of B, with no internal vertex of B and no B edge, such that either

* y is outside P, or
* y is on P and the price differs from the P span between x and y.

The number of exposed sites is \(O_h(u K^4)\).

Choose one witness per exposed x and keep a maximal sublist with disjoint open parts and distinct extra edges. If an omitted witness meets a retained one in the open part, its first neighbor belongs to the \(80u\)-ball of the retained first neighbor off B. A tree in this ball with the assigned I tips as leaves has leaf-to-leaf costs at most \(160u+2\) and meets P just at its chosen leaves. Each ball accounts for \(O(K^3)\) different sites by [the two extreme leaves](cheap_tree_count.md#2-local-leaves). That proof uses a single turn or at most K turns, hence stays in the permitted edge budget and neighborhood. Repetitions of a direct edge account for at most two sites. It suffices to prove a bound \(O_h(uK)\) for the selected sublist.

Fix p. Among the records with y on P separate the two orientations according to whether x is first along P. Within each orientation apply [the ordinary short change estimate](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions), reversing P if necessary to make all designated x left ends. At a single price there can be at most \(10^{18}K\) records. Otherwise take just \(10^{18}K+1\) of them. Every price tested on that subgraph uses at most that many extra paths, costing at most \(40u(10^{18}K+1)<10^{23}Ku\) extra steps. Thus the count there really is bounded by K.

For an off-P y, divide B into elementary segments by cutting at the original ends and every ear endpoint, cutting each added ear at all later such endpoints as well. There are \(O(h+1)\) segments. Each has only degree-two interiors, so if it has an off-P interior site, all its interior sites miss P. Group such sites by their segment, and treat each off-P node also as its own singleton group. For one segment take a path in B from one end to its first P hit z which avoids the segment interior. At least one end permits this, by taking a route from the interior to P and considering its last exit. For a singleton use any path to its first P hit. In each case this gives a rail from z through all the designated y in the group, off P except at z. The hit z lies outside I since any B neighbor of an internal site of the latest ear is already on P.

The two rails are I and this last rail. Orient P so z is after I. Use their ends at the beginning of I and at z as the two poles of [the two-rail estimate](../../astra63/power_rail_count.md#1-statement-and-the-only-pair-test). At the common price p its only pair test holds since the x tips are distinct. Every resulting two-rail path extends with the P prefix before I and the suffix from z. Thus at most \(10^{14}K\) such records are possible, again by testing just that many plus one if necessary. An extension can use a long part of B, but only the selected extra steps are charged to the price premise. Summing over groups and then over p proves the assertion.

## 3. Terminal sections

Omit all I positions within \(50u\) of either end of I or of an exposed site in I. This omits \(O_h(u^2K^4)=o(t)\) sites. From any remaining site, an X path of length at most \(20u\) can meet B only in I and must pay all its P-coordinate displacements. Indeed up to a first violation every B edge at a visited I site takes one step on P. Every other portion between consecutive visits, with simple path taken throughout, is one of the departures tested in §2 unless it too pays its displacement exactly. Before a first violation its starting point is still at distance more than \(20u\) along I from the excluded tips and the ends. Thus no such violation occurs.

Take the fixed grid of consecutive u-edge windows on I, keeping those whose **left end** was not omitted. To count them correctly omit also any grid start in the forbidden neighborhoods enlarged to \(51u\), or equivalently count one additional grid point per forbidden interval. At most \(O_h(u K^4)=o(t/u)\) starts are lost. The checked displacement from the left end gives X-geodesicity, disjointness of the closed \(3u\)-neighborhoods when taking every eighth window, and avoidance of \(B^-\) on them. The same displacement check works from every site of a retained window through price \(10u\), since these sites are still far enough from the excluded tips and ends.

If K of the thinned windows offered a longer substitution as in §1, the original path and the successive first 1 through K changes would give \(K+1\) prices. Indeed each substitute misses the exterior of its own P segment, since a hit would give a P site strictly within u of both window ends. An intersection of different substitutes is excluded by the separated windows. Each changed edge lies within u of I. Thus the extra price and distance tests of §1 hold, a contradiction. Discard those fewer than K windows. Since \(K=o(t/u)\) the remaining list proves §1.

## 4. Replacing the volume bound in the restart

Use [the physical calculation](restart_power.md#2-physical-branching-with-a-scale-chosen-for-the-generation) under its bounded-price assumptions. Keep its initial geometric scale r and any fixed \(1/2<\theta<1\). For every fixed \(q>0\) there are fixed buffers and fixed price constants, with
\[
        \boxed{\displaystyle
         b_0 r\ll_{\theta,q} 1+z+\tau_r+
                              r^{-q} F_u,\qquad
             u=\lfloor r^{(1-\theta)/16}\rfloor .}             \tag{1}
\]
Here \(F_u\) is [the disjoint failed-section bill](expander_long_ear_bill.md#1-the-finite-statement) at u, in the same X. No dependence on the order n occurs in the terminal term except through this smaller-scale failure quantity. A localized version requires every counted u-section and its closed \(3u\)-neighborhood to lie in the permitted initial root neighborhoods.

For clarity use the following fixed choices in [the budget calculation](restart_budget.md#1-geodesic-bands):
\[
 a=1-\theta,\qquad
 \gamma=33a/32,\qquad\beta=a/2,\qquad
                       \omega_*=a/16 .
\]
They give the required \(\gamma+\theta-1=a/32<\omega_*<\min(\beta,\gamma-\beta)\). Choose its forest exponent \(b=11/12\), then a sufficiently large fixed depth h with
\[
        \nu=\beta-\omega_*/b>0,\qquad \beta+(h-1)\nu>q .
\]
Take the smaller depth slack in that proof so
\(\gamma+\theta-1+(h+3)\epsilon\le\omega_*\).
The powers there are \(S=\lfloor r^\gamma\rfloor,\ t=\lfloor r^\beta\rfloor,\ K=\lfloor r^{\omega_*}\rfloor\). In particular \(K^4 u^2=O(r^{3a/8})=o(t)\) and \(10^{23}Ku=o(S)\).

At the final retained nodes make **one more** pricing query of the second kind in [the earlier-band rule](restart_budget.md#2-which-earlier-band-pays), without branching again. Its local base B is the indicated earlier band plus subsequent ears. On a fallback use the full base. Use a terminal path P through the entire last ear or the selected band itself when there is no subsequent ear. The current interval I has \(t-1\) internal sites as required. The whole path family of §1 satisfies that local price budget: the extra allowance just checked is \(o(S)\), its locations are within \(200u=o(t)\) of I, and at a stop both are inside the stated \(U,5U\) allowances by the earlier access along the intervening ears. The earlier clearance prevents any meeting with the omitted old base. At a fallback the \(O(hr)\) total price and root neighborhood still hold. Thus the bound on differences from that rule gives at most K ordinary prices, by subtracting one fixed member.

Apply §§1–3. The selected collars miss every **strictly earlier** base, including when the local path is just one long band: at a stop the part of the old base omitted from B is excluded by clearance at the earlier regular site. At distinct nodes of the same root these collars are disjoint, since an intersection would connect the two I intervals in at most \(6u\) steps off their last common base, against [the active spacing](restart_spacing.md#3-the-largest-intervening-displacement). At different roots the collars belong to the separate initial neighborhoods. Thus
\[
                               b_h t\ll F_u .
\]
Insert this in place of \(b_h\le n/(t-1)\) in the original end-of-branch summation. The multiplier on \(1+z+\tau_r\) is unchanged. The last term is bounded by
\(O_{\theta,q}(F_u \ln^h(2r)r^{-\beta-(h-1)\nu})\),
which gives (1).

The replacement is one estimate at a fixed finite depth. Since \(u<r\), a maximal list of failures **at scale r alone** does not automatically control its right hand side. The initial missing-row term and the costs of the separate unit and spread tests also remain to be handled in a scale-free argument.

[Finite checks](expander_restart_controls.py) verify 128 clean sections in synthetic nongeodesic rails on graphs with both exact ears and short chords. [Receipt](expander_restart_controls.txt). These test the finite geometry separately from any asymptotic estimate.
