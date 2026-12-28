# A signed two-step from a rooted block in a track window

After [vacating a center](vacated_windows.md) a branch may have many incidences to the center. A single nonbridge block suffices whenever its exits admit certain outside paths. There is no bound on degree in this argument.

## Signed comparisons

A layout gives two disjoint longitudinal paths between the fixed incoming and outgoing pairs of a module, either pairing allowed, with actual through prices. The unchanged layout uses the two rails. Assume the replacements below are allowed and either pairing combines with the exterior to give a simple cycle. A certificate with r roles means
\[
                  \sum_{j=1}^r (L_j-L'_j)=2
\]
in prices of layouts of that same module. Entries can repeat. A unit difference gives two roles by repetition. Only one alternative is ever selected per module. See the last section for independent modules.

Use a simple logical graph. Each real slot is a unit edge or has two consecutive available prices, selectable independently with a private interior. For the main application every nonunit slot contains an interval \([a,2a+1]\). Every simple cycle with chosen true prices lifts to a simple physical cycle. On any route usable by a layout each edge is a unit unless a unit difference is available.

## Six differences, with the end edges weighted

Let K be a simple 3-connected graph with distinguished edge xy. Give arbitrary real weights to the edges other than xy. In a band of K as in [the clean decomposition](clean_strands.md#decomposition-and-clean-pieces), every edge e internal to that band satisfies
\[
               2w_e=\sum_{j=1}^h (w(P_j)-w(P'_j)),\qquad h\le6,       \tag{1}
\]
where all paths run from x to y avoiding xy. Such an edge always exists, because each band induces a connected graph on at least two vertices. Internal edges have neither x nor y as an endpoint.

Here is the coefficient check strengthening [the modular estimate](modular_bands.md). Contract the two flanks of a band. Charge each incident link of either local terminal a fixed route in its own flank. Every local terminal path now has exactly its global weight and there is no proper three-edge cut containing the local marker. In [the maximizing-cycle proof](interior_weights.md), subtracting the arc differences with a common origin in the cycle case gives (1) with two terms. In the one-block case the opposite departures at visible sites i,j have differences
\[
                  t_i-w(P[i,j])-t_j,\qquad t_j-w(P[i,j])-t_i .
\]
Negate their sum. This gives twice the intervening weight with two terms, also for a segment consisting of one edge.

For the remaining edge at an invisible port put \(A=w_e,\ B=w(P[b,q])\) in the notation of the modular estimate. The visible segment has already given \(2B\). The x-to-port paths with final costs A and B have a common continuation to the last terminal. When a cycle contains x and both ports, subtract the two direct-versus-continued differences along that cycle to obtain \(2(A-B)\), up to sign. In the theta case of that proof take the two differences
\[
         d_p=P_i-Q_i-Q_j-P_j,\qquad d_q=Q_i-P_i-P_j-Q_j
\]
between arrivals with the same final port. The difference of the direct arrivals is \(d=P_i+A-Q_i-B\). Then \(2d-d_p+d_q=2(A-B)\), at a cost of four terms counting repetition. Adding the two terms for \(2B\) proves (1), including with negative artificial terminal costs.

In particular in a simple unweighted two-terminal piece with nonempty interior, 2-connected upon completion by the terminal edge, with every nonterminal of degree at least three, at most six terminal-path differences sum to two. Root the reduced SPQR tree at an extra terminal edge as in [clean strands](clean_strands.md). A deepest nonseries node has only unit edges after opening. Indeed any open series child consisting of bare edges would introduce a bivalent nonterminal. There must be a nonseries node since a path alone is impossible. A bare parallel bundle contradicts simplicity. Apply (1) in the resulting rigid node and extend each path by the same fixed choices to the top.

## Rooted block test

Let U be connected and let v be outside U with at least one neighbor in U. All of U and v are off the two rails. Work in \(H=G[U\cup\{v\}]\). Require that every vertex in U has its full star of degree at least three, counting the edges of H and the exits to the outside. For each edge from a vertex of U to a site outside H require a fixed continuation and a reference path with these properties.

* The continuation leads from that edge to a rail site p. The reference leads from v to a **different** site p' on the same rail. They avoid H internally, are disjoint from one another and meet neither rail before their ends.
* For any simple path in H from v to the tail of that exit, the resulting p',p excursion can replace the intervening part of that rail with the other rail unchanged. Only one exit is tested at a time.

Assume that every component of \(H-c\) missing v has an exit from U for every c, including \(c=v\). This follows for example if H comes from a component off a reserved region in a 2-connected logical graph with no lost incident edges and with the rails outside H.

**Claim.** If H contains a cycle, there is a certificate with at most six roles.

Choose a nonbridge block J in H. Its root c is v if v belongs to J, and otherwise the cutvertex through which the block tree leads back to v. Fix a path from v to c meeting J only at c. For each \(t\in J-c\) that can reach an exit directly or through a branch hanging off J at t, fix one such extension, including the prescribed external continuation and reference. There is at least one such t by the last assumption. Every bivalent of J other than c is among these sites. Indeed its third edge either leaves H or enters a hanging piece with an exit. Branches attached at different vertices of a block have disjoint interiors.

For each t, every simple c,t path in J completes to a permitted excursion. Its gain over the unchanged layout is
\[
                          w(P_{ct})+\beta_t ,                         \tag{2}
\]
where \(\beta_t\) includes the prefix, the external legs and any hanging path, less the removed rail cost. It need not be positive. Different choices of t can even use different rails. Differences of gains are **single differences of layout prices**, since both subtract the same full layout. Every edge of J lies on some such c,t path for any fixed t, by 2-connectivity (subdivide the edge and use a two-fan). Thus J is bare or a unit change is already available.

With just one t, the unweighted two-terminal consequence of (1) applies directly to J. Otherwise add a new vertex z, the edges tz of weights \(\beta_t\) and the marker cz. The cap is simple and 2-connected. Every c,z path avoiding the marker is exactly one gain (2). In the 3-connected case apply (1) to an internal edge, necessarily a bare edge of J. This proves the claim in that case.

If the cap has a separating pair, z is not in it since J is 2-connected. Choose a component D away from z after deleting the pair a,b. Then c is not in D by the marker. No t is in D. Every vertex of D has degree at least three in the subgraph on D and the two ports. This subgraph completed by ab is 2-connected, by compressing outside walks after any single deletion. Omit a direct ab edge from this side if present. The preceding two-terminal argument gives at most six differences on a,b paths there. They extend with fixed flanks to c,z paths avoiding the marker. Indeed take a circuit of the cap containing the marker and an edge incident to D, which exists by 2-connectivity. It passes from one port to the other through D since it also contains z. Replace just that passage. The fixed flanks therefore work even if one port equals c. This proves the claim in all cases.

## Two applications

Take the clean component W off the two tracks containing a vacated v. All external incidences lead to the rails. Assume the logical completion is 2-connected and the omitted marker has no end in W. If each rail met by W supplies at least two distinct contact sites, reserve paths inside W from v to two different sites on each such rail, stopping at the sites. At most four components of \(W-v\) are entered. Every remaining component U meets the testable-exit assumptions, using the reserve on the rail in question. Hence without a certificate each such U is a tree joined to v by just one edge. Under the additional shortest-track hypotheses of [paired trees](paired_vacated_trees.md), there are at most 32 such trees altogether. In particular \(W-v\) has at most **36** components. Large degree inside one of the exceptional components is not bounded by this argument.

More generally let T be a reserved tree in W with pendant rail sites. If U is a component off its interior in W, take any attachment \(v\in T\cap W\) of U. For an exit to \(y\in T-v\) it is sufficient to find disjoint paths in T from v and y to distinct sites of the same rail. For a direct rail exit use any different reserved site on its rail for v. Thus whenever those pair tests hold, U must be acyclic and at most one of its vertices meets v, or a certificate exists. No simultaneous disjointness between the witnesses of different tests is required.

## Paying for comparisons

Suppose independent modules on one simple cycle offer certificates with at most six roles and all layout prices are integers between 0 and H. Pad shorter lists with zero differences. For each of the first five roles, select among the still available modules a maximal dissociated family of their role values (no nonzero relation with coefficients in \(\{-1,0,1\}\)). Such a family of size j has \(2^j\) distinct subset sums in an interval of size at most \(jH+1\). Its size is at most \(2\lceil\log_2(2H+2)\rceil\), since \(j\le 2^{j/2}\) for \(j\ge4\). Reserve these modules and proceed to the next role. Every still available value of that role is a signed sum of reserved ones by maximality. If one module remains after all five reservations, realize its first five values on the five disjoint families and its last value on itself. Reverse the two layouts for negative signs. This gives **two true cycle prices exactly two apart** with all other choices fixed. The argument is the several-role version of [Vivian 402](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-402.md).

This gives the spacing. It does not locate the cycle prices relative to a power of two, control any unchanged exterior price, or guarantee enough modules in a given finite failure.
