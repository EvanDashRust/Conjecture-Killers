# Shrinking the exceptional list through successive anchor projections

1 January 2027 UTC. This treats the main obstacle to using [the growing-cycle argument](expander_growing_cycle.md). There can be exceptional old heavy links whose interiors do not admit the needed arming test. Deleting their poles and repruning once can create new heavy links with no sufficiently good old route. Here the loss count decreases by a positive power at **every** such step. All the projections use the old prices, and the eventual lift uses only original links.

## 1. Objects at a projection

Let \(1\le t\), \(t\to\infty\), \(t^{2+\gamma}\lesssim u\le t^{4}\), \(k=u/t\), for fixed \(\gamma>0\). Use the prices, gap and notation
\[
    A=t^x,\quad B=t^y,\quad 0<x<y\le1/2,\quad
    \rho=y-x,\quad \Gamma=B/A,\quad L=\lceil\log_2(2u)\rceil .
\]
Take a current physical graph P of order \(u-o(u)\) and expansion at least \(1/(c t)\) for a fixed c. Its simple 3-connected skeleton T is the [two-round skeleton](expander_finite.md#2-geometry-and-the-integer) at this rate. Give each edge e a positive integer price \(d_e\) **at most** the actual physical minimum at that link. Throughout use the three hypotheses of [the growing cycle §1](expander_growing_cycle.md#1-weighted-graph-and-target), verifying their inheritance in §5. A heavy edge costs \(>B/2\), a light edge \(<A/2\). A subset of the heavy edges are exceptional.

Delete an old anchor list D of size \(o(k)\) containing both poles of every exceptional edge. Perform fresh quarter-rate pruning in P off D to physical graph \(P'\) with skeleton \(T'\). The new expansion is at least \(1/(4ct)\), order \(u-o(u)\), and the retained sites seeing implicit losses constitute a set Z of size \(O(|D|)\), by [the pruning bound](expander_finite.md#3-a-budget-depending-on-the-modulus). New anchors are old anchors.

For each edge f of \(T'\), use the old graph \(H_f\) of [the projection step](expander_two_prices.md#3-a-second-skeleton-retaining-the-old-paths). It consists of the old anchors in its physical region, including the new poles, and the old edges admitting a transit inside this region. Here the open region includes its private hanging groups, excluding groups at the new poles. The projected graph has a path between the two new poles. Distinct regions share at most common poles and their old edge sets are disjoint. Every edge of \(H_f\) has its two old ends off D, so every heavy edge in it is nonexceptional.

Every simple path in \(H_f\) costs \(O(t)\). Lift with one surviving transit at each old edge. Their open parts are private and the whole path is in a new physical region of order \(O(t)\). Each old price is at most the length of its surviving transit. Paths in different new links can be chosen independently, matching the two poles of each new link. Together they form a subdivision of \(T'\) in T.

Choose a shortest route \(R_f\) in \(H_f\) at the current prices \(d_e\), and give f its price \(d'_f\). This is at most its new physical minimum, by projecting any genuine through route. In particular the old choices may refer to cheaper earlier transits that are unavailable in \(P'\); their price identities will be used in the earlier graph. A light f has the unmodified lift \(R_f\), made entirely of old light edges.

Call a heavy f successful if \(H_f\) contains a simple path between its two poles with total old light price w and total old heavy price b satisfying
\[
                             w\le b/L .                          \tag{1}
\]
The path then has \(b+w\ge d'_f\). Let F be the set of unsuccessful heavy f. We prove
\[
                       |F|\le C |D| L^8/\Gamma .                 \tag{2}
\]
No maximum-degree bound or loss cost per incidence at a vertex of D is assumed. In particular when D is empty there is no exceptional new link. Only one chosen successful path per f is needed in any lift.

## 2. The actual boundary

Except at \(O(|D|)\) internal old anchors in all \(H_f\), every old T edge incident with such an anchor is in its \(H_f\) or has its other end in D. This is the [old boundary calculation](expander_two_prices.md#4-reaching-a-costly-spot-from-a-light-stretch). To see it, take a missing incident link whose other end is not in D. If it admits a transit in \(P'\), the transit must stay in the indicated region on departing from its interior. Indeed it could only leave at one of the two new poles and these are old anchors, not internal to a single old link transit. Otherwise follow an old transit to its first lost site. It cannot be a site of D since D consists of anchors and excludes both ends. Its predecessor belongs to Z. Charge the starting anchor itself when it is the predecessor, or both possible poles of the old open part containing this predecessor. Those open parts are private. Write Z' for the resulting \(O(|D|)\) internal anchors.

We will allow all vertices in \(D\cup Z'\) as stops. A stop at a site of D can remove arbitrarily many old edges in many distinct new links. To count such effects in (2), the tests must be made **on all the involved new regions at once**. Treating every incidence of D as a separate mark would not give (2).

## 3. Short returns between different new regions

In each \(f\in F\) start with the active path \(R_f\). As in [the growing cycle §3](expander_growing_cycle.md#3-a-common-short-closure-for-any-two-sites), keep the union \(J_f\) of that path and all inserted ears, never removing old sites. The active path between its poles changes by replacing disjoint light intervals, each by an ear containing an old heavy edge. A piece here is the original path or an inserted ear, and every insertion has both contacts on a single piece. We never use a new region outside \(H_f\) for a substitution.

There is a short closure containing any specified interval on one piece as an arc, and a short common cycle through any two distinct internal sites of these supports, even in different \(J_f\). Both can be taken at cost \(O(tL)\) in the old graph T. Here are the disjointness details.

* For one original \(R_f\) use a simple cycle of \(T'\) through f at cost \(O(tL)\), lifting each edge at its selected \(R\). Such a cycle exists by suppressing f and using the physical diameter bound. For an inserted ear use its actual parent interval to close it. In both cases each edge of the closure inside \(H_f\) is in the reserved support there.
* For two different regions f,g take one simple \(T'\) cycle through both. It can be chosen at cost \(O(tL)\) in actual minimum prices. Suppress the two whole links in \(P'\), preserving connectivity and expansion \(\gtrsim1/t\) by [suppression](expander_finite.md#2-geometry-and-the-integer) with the changed constant. From the two ends of f to the two ends of g apply [short rank](../short_rank.md#1-the-rank-bound), using a trivial path at a shared end. Feasibility follows by a simple cycle through both edges in a 2-connected graph, or by disjoint paths between the two pairs. If there is a common end, the other two ends can be joined off it. A shortest such rank-two family and the two edges give the required cycle after projection. In the same region just use the first cycle above.
* Lift at the original \(R\) choices and add the ancestral ears for the two sites in question. This union is 2-connected by ear addition, so a cycle through both sites exists inside it. Its price is \(O(tL)\) by the bound on each single path inside either of those two \(H_f\), or by the bounded number of generations used below. In all other new regions it uses only base choices. In particular it avoids D. Within the designated regions it contains only support edges. Any further passage through D with open parts in these designated regions off their supports is disjoint from this closure internally.

Thus any proper connecting ear through off-support sites within the same designated region, or using one site of D and off-support portions in the two designated regions, admits the doubled ear identity of [the growing cycle §3](expander_growing_cycle.md#3-a-common-short-closure-for-any-two-sites). The analogous doubled interval identity holds within a window on one piece. A new pole can be used as a contact of a specified such region. For an interval ending there use the same closure of its piece. For two indicated sites, one or both of them poles, take the common cycle through their indicated edges f,g as above, with the designated sites already present when they are poles. A shared new pole will form just one singleton window over the full collection.

## 4. Charging the failures collectively

Work on all \(f\in F\). Write w,b for the total active light and heavy prices, M for the number of old heavy edges on the active paths. Because each active path still costs at least \(d'_f>B/2\) and fails (1),
\[
             b<Lw,\qquad M\le2Lw/B,\qquad
                    w> |F| B/(2(L+1)).                          \tag{3}
\]
Make windows on the pieces of the \(J_f\) as in [the growing cycle §4](expander_growing_cycle.md#4-few-nonlocal-contacts) at \(W=B/(100L)\), \(U=A L^4\). Include the new poles and all support sites of Z' as singleton windows. Each shared pole is recorded only once. All present and former contacts, heavy ends and joint sites are cut. Each ear insertion uses a light interval of price below \(A/2\) and adds a heavy edge, so the total light price in the supports is at most \(w+AM/2\). The number v of windows satisfies
\[
             v=O(|F|+M+w/W+|D|)=O(wL/B+|D|).                     \tag{4}
\]

Use the following groups for the window count. In each region take the components of \(H_f-V(J_f)\) with all their contacts on \(J_f\). Treat also each chord of \(J_f\) in \(H_f\) as a private group. For each component with a T edge to D choose one such attached site of D. Merge components with the same choice through this site, including their chosen edges and all direct T edges to this site from **internal** support sites across F. Do this also for such direct edges to sites of D receiving no component. No other edge at D is needed. Distinct groups are disjoint off the supports. A pair of different contacts of the same group can be joined by a proper ear of cost \(O(t)\), using the indicated one or two regions, possibly one site of D, and no other sites of the supports. When a contact is a pole use the region of its incidence. These are exactly the ears with the closure of §3.

Mark all contacts of groups with contacts in two or more windows. By the given-group version of [the window calculation](expander_growing_cycle.md#4-few-nonlocal-contacts) the marked sites are covered within their own windows by \(O(v)\) intervals of radius U. All contacts in just one window of any one group have span below \(A/2\) there, by the doubled interval test. Also mark the contacts of any single-window group containing a site of D or of Z'. There are \(O(|D|)\) such groups by disjointness, even when the same vertex of D was adjacent to many distinct components.

Suppose \(|F|>|D| L^8/\Gamma\), including \(|F|>0\) when D is empty. Then (3)–(4) give
\[
                        (v+|D|)U=o(w).                          \tag{5}
\]
Indeed the first term costs \(O(L^5/\Gamma)\) relatively and the second \(O(1/L^3)\). Select \(\Omega(w/U)\) active window sites away from the marks and ends at spacing \(10U\) as in [the private ear proof](expander_growing_cycle.md#5-reaching-a-private-new-ear). Omitted edges and all the singleton cuts cost \(o(w)\).

Each selected site x reaches a heavy edge locally. Use the light path to a heavy endpoint in the **full old** T of price \(O(A L)\) from [the proximity assertion](expander_growing_cycle.md#2-every-site-is-close-to-a-heavy-end). As long as its contacts stay in the same window, its latest support contact a has displacement \(O(AL)=o(U)\) from x by the interval substitution proof there, using the closure in §3. The path cannot next enter another window or a site of D or Z'. Indeed from a, a common edge can only leave at a cut. Otherwise the departing off-support component, chord or direct edge to D would give a marked contact at a, by the group construction. A component leading to a Z' site in the support has a contact at that singleton window. Departing from the region by another means is excluded by §2. The same test applies to the reached heavy edge itself if it would leave the region. This proves the assertion including the case of a heavy endpoint reached at x.

The heavy edge cannot already be a support edge, by its singleton end windows. If it is a chord, use it. Otherwise it lies in or is incident with an off-support component just reached. If the heavy endpoint reached by the light path is a support site, take the component entered by the heavy edge instead. Its contacts all lie in this window, with span below \(A/2\), and the component has no sites of Z' or old edges to D. Its only exits in T are to \(J_f\). In \(T-e\) the ends of the heavy edge e admit two disjoint approaches to distinct sites of \(J_f\) by 2-connectivity. Stop at the first hits, using a trivial approach where applicable. All internal sites are in this very component. Adjoining e gives an actual ear through e. These ears are disjoint since selected sites see distinct components or chords, with disjoint contact intervals, by spacing and by the marks for every nonlocal group. Replace all corresponding intervals simultaneously in their respective \(J_f\) active paths. The new ears stay in their own \(H_f\).

Each round therefore gains at least \(c_1 B w/U\) heavy price at a loss of light price at most \(A/2\) per new ear. Thus the total active price grows by a factor at least \(c_2\Gamma/L^5\) under (3), for fixed positive constants. All active paths together always cost \(O(t|F|)\), by §1, and initially cost at least \(B|F|/2\). After more than \(4/\rho\) rounds this is impossible. We conclude (2). Only a fixed number of generations was used, and all selected paths stay simple inside the separate old regions.

## 5. Iteration and inherited arithmetic

Begin in one working graph \(P_0\) of the expansion trial, with skeleton \(T_0\) priced at actual minimum transits. Suppose the signed gap in [the growing cycle](expander_growing_cycle.md#1-weighted-graph-and-target) holds on \(T_0\) and the initial exceptional heavy edges number \(o(k)\). At step i delete just the poles of the exceptional heavy edges at \(T_i\), prune and project as above, declaring as exceptional at \(T_{i+1}\) just the unsuccessful heavy edges. Write \(m_i\) for the number of exceptions. Then
\[
              m_{i+1}\le C_i m_i L^8/\Gamma,\qquad m_0=o(k).
\]
Each \(C_i\) is fixed at fixed i. All the counts remain \(o(k)\), so the individual fresh prunings are permitted, with \(P_i\) of expansion at least \(1/(4^{i+1}t)\) when \(P_0\) starts at \(1/(4t)\). These prunings are separate arithmetic comparisons, not operations in the physical trial. Since \(k\le t^3\), at a fixed step \(s>8/\rho\) the integer count is zero for sufficiently large t. Stop earlier if the count vanishes.

Here are the checks for the hypotheses, including those used at intermediate layers.

* All edge prices are positive integers and are no larger than the current physical minima. All cycles in the priced \(T_i\) lift with exactly these prices by the simultaneous subdivisions using the \(R\) routes back to \(T_0\). They remain simple and contain at least three old anchors. Thus the signed gap is inherited with the same cutoff. The separation into light and heavy edges follows at each level from the short theta test. Suppress the link of one edge, use 2-connectivity of the abstract skeleton minus this edge and [short rank](../short_rank.md#1-the-rank-bound) for two internally disjoint returns at the physical poles, with the poles omitted as two ordinary losses and terminals their neighbors. The other returns cost \(O_i(tL)\) after projection, so twice the given edge price is an eligible three-cycle identity. No primal new link is assumed to inherit all lost old prices.
* Similarly in the suppressed graph two disjoint approaches from the edge ends to any set of at least two anchors cost \(O_i(tL)\). Existence follows by 2-connectivity after deletion of one skeleton edge. The suppressed physical graph still has expansion \(\gtrsim_i 1/t\), so short rank applies without any deleted terminal sites in this case. The current physical diameter bound gives weighted diameter \(O_i(tL)\), and the maximum edge price is \(O_i(t)\).
* The current skeleton has a simple cycle of length \(\Omega_i(k)\) in edges by [the depth-first and long-cycle argument](gap_support.md#4-a-coarse-path-with-many-heavy-steps) applied at the current expansion rate. In particular it has price above \(tL^2\). This verifies the remaining item in the growing-cycle argument.

At the last layer choose the cycle of [the growing-cycle conclusion](expander_growing_cycle.md#6-termination), of heavy price \(\gtrsim tL^2\) and light bill at most heavy price divided by L. Lift **now** using (1) for every heavy edge, and \(R_f\) for every light edge, one layer at a time. The old paths form a subdivision just as at the choice of minimum routes. Their heavy edges avoid the preceding exceptional set. Total price cannot decrease, since \(d'_f\) was minimum in its entire \(H_f\). Light old edges on a projected heavy path cost at most its heavy bill divided by L. The unchanged light replacements contribute the previous light bill. Consequently the old light fraction is at most the new light fraction plus \(1/L\) at each lift. Since s is fixed, the final \(T_0\) cycle has total heavy price \(\gtrsim tL^2\), light price negligible in comparison and **no initial exceptional heavy edge**. No simultaneous realization of the earlier price tests is required. The two choices per heavy link, minimum for pricing and successful for this lift, serve different purposes.
