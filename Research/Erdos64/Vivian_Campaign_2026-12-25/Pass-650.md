# Pass 650 — geodesic escape networks and the sharp bare-ear obstruction

31 December 2026 UTC. **Erdős #64 remains open.** Mabel's new [width-distance power theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/width_distance_power.md) gives a genuine advance toward an unrestricted ceiling: under its sparse-damage, narrow-width and subpower log-price assumptions, the longest logical path satisfies L>=d^(3/2-o(1)), with d the shortest logical terminal distance. At an ordinary rigid opening this gives d=O_epsilon(w+M^(2/3+epsilon)), where M is the maximum open logical circumference, not a bound on M itself. The proof uses [shortest-route escapes](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/shortest_route_escapes.md) and a two-label restoration followed by independent menu reservation. Here we sharpen its degree-tail consequence, identify the exact purely combinatorial obstruction to improving the first cut, and combine the escape family with the absolute short-cycle quota theorem of Pass 649.

## 1. Degree-tail interpolation, with no maximum-degree assumption

Use the logical hypotheses of shortest-route escapes §5: a connected actual logical subgraph G of a simple 3-connected skeleton, with private physical slots retained, expansion dyadic-free of order strictly below N, damage z=o(d), terminal logical distance d->infinity and true terminal width w=O(d). Let L be its longest logical simple path length. Write

    F(x) = 2^(C sqrt(log_2(2x) log_2(2+log_2(2x)))),

where C is the absolute constant of [the almost-linear rung theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/almost_linear_rungs.md), enlarged to be monotone and valid for x>=2. F(x)=x^o(1).

By shortest-route escapes §4–5 there exist two separated subintervals of the same geodesic P, at distance at least rho*d for some fixed rho>0, with at least c*d edge-disjoint P-ears between them. Those are actual logical edges, not folded labels. In their induced ear network, Menger gives a minimum vertex cut S (endpoints permitted) of size r equal to the largest vertex-disjoint ear packing between those intervals. If r>=2 the rung theorem applies to the two disjoint rails, each rung logical length at least rho*d by geodesicity. Their contacts are all distinct. Thus

    L >= rho*d*r/F(r),        r<=d+1,
    |S| <= 1 + (L/(rho*d))*F(d+1).

Every original edge-disjoint ear hits S; charge one distinct incident edge of that ear at a hit vertex. Consequently the degree sum in the ACTUAL retained logical graph satisfies

    sum_(v in S) deg_G(v) >= c*d.                           (1)

In particular for the cumulative top-degree function sigma_G(k), the sum of the k largest current logical degrees,

    sigma_G(ceil(1+ L*F(d+1)/(rho*d))) >= c*d.               (2)

Cap the argument at |G| if necessary. All constants are independent of maximum degree. The published proof used slack in stating a cut d^(1-epsilon/2); retaining the actual subpower factor is useful for an intermediate degree distribution.

For any fixed 0<=alpha<1, if the sum of degrees at sites with degree greater than d^(alpha+o(1)) is o(d), (2) gives

    L >= d^(2-alpha-o(1)).                                 (3)

More precisely for any positive sequence D, the cut contributes at most D|S| from sites of degree at most D. If all degree>D sites together cost o(d), then d <= O(D(1+L F(d+1)/d)); when D=o(d), absorb the initial D to obtain L>=Omega(d^2/(D F(d+1))). Likewise if L<=d^(2-alpha-epsilon), the part of the cut having degree at most d^alpha costs o(d); the vertices above that cutoff *inside the cut* must carry Omega(d) incidences. At alpha=0 use D bounded or growing subpolynomially rather than assuming literally all degrees at most one. This localizes, as well as quantifies, the high-degree obstruction.

Combine (3) with Mabel's unconditional-in-degree 3/2 exponent under her additional log-price hypothesis. The exponent is at least max(3/2,2-alpha) in that degree-tail regime. In particular if d dominates w and the bound L=O(M+w+1) from her derivation applies, the width-controlled logical distance has exponent at most 1/max(3/2,2-alpha) (arbitrarily small positive slack), improving 2/3 when alpha<1/2. This is a conditional interpolation, not a global degree bound or an unrestricted circumference ceiling.

## 2. Exactly where the general long-ear cut loses a square

We give a structural accounting valid even without metric constraints on the endpoints of the individual ears. Let r mutually vertex-disjoint logical P-ears each have length at least h>0. Denote by I_i the closed interval of their two contacts on P, a path with d edges. Let a be the largest number of these intervals that are pairwise disjoint, and D the largest number containing one point. Then

    a <= L/h,
    D <= 1 + (L/h)*F(d+1),
    r <= a D,
    sum_i |I_i| <= D d.                                    (4)

For the first inequality substitute all a ears simultaneously into P. For the second use the ears whose intervals contain one point. At most one has that point as an endpoint. All remaining ears connect the two rails on either side, and the almost-linear rung theorem applies, giving a simple path (not necessarily with original s,t ends) through at least (D-1)/F(d+1) of them. The third inequality follows by the usual earliest-right-end interval stabbing: take the earliest right end, delete all intervals containing it, repeat. The chosen intervals are disjoint, so at most a stabbing points are needed; no point hits more than D. The fourth inequality counts each unit gap of P, which is covered by at most D intervals. These assertions hold even if each ear has a huge excursion between nearby endpoints.

There is a more informative alternative to the mere quadratic bound r<=O((L/h)^2 F(d+1)). Put

    B = ceil(4 D d/r) >= 1.

Partition the integer P sites into consecutive blocks of at most B sites, with a uniformly shifted origin modulo B. An interval of span s separates its contacts with probability min(1,s/B). Since the sum of spans is at most Dd, some offset retains at least 3r/4 ears wholly inside blocks. There are q_B<=floor(d/B)+2 such blocks. Discard blocks with fewer than r/(4q_B) retained ears. This loses at most r/4, leaving at least r/2 ears and at least r/(2 ceil(B/2)) blocks, by distinct endpoints. This is an actual partition of the P contact sites and of the selected private ears; it does not assert that all other host edges are inside the same partitions.

For r=Omega(d), h>=rho*d and L<=d^(3/2+epsilon), B<=d^(1/2+epsilon+o(1)). There are at least d^(1/2-epsilon-o(1)) disjoint occupied blocks, each with Omega(B) private returning ears when B=o(d). At the tight power scale, the pure routing obstruction consists of many separate short stretches each carrying many long returns. A stronger bound based on the host must exploit the missing stars or their overlap between these stretches, rather than pretend the best arbitrary paths in all stretches concatenate.

## 3. Explicit sharpness of this combinatorial loss, even with dyadic avoidance

For integer k>=2, take P on 2k^2 sites divided into k consecutive blocks of 2k sites, with bridge edges between neighboring blocks. In each block number sites 0,...,2k-1. Add k mutually private returning ears between i and 2k-1-i for i=0,...,k-1, each of length ell=2k^2. They are nested, and their contacts are all distinct. Their open vertices have degree two. Subdivide every original edge by three (equivalently give each backbone edge physical length 3 and each ear length 3ell with degree-two interiors). The central rung and central backbone edge are separate actual paths, yielding a simple graph after subdivision.

The physical backbone is geodesic of length d*=3(2k^2-1): any route using a whole ear has length at least 3ell>d*. Every simple cycle has length divisible by three, since it uses whole subdivided chains; hence no dyadic cycle occurs. The girth actually grows, at least 3(ell+1) and attained by the central rung plus its backbone segment. There are r=k^2 disjoint returning ears, each length h*=3ell.

A path across any complete block from its outer left to its outer right site can use at most one ear. View the block as a ladder whose layers are paired tips, numbered from the outside inward. To reach any deeper layer and return to its original outside endpoints, the path must cross each earlier two-edge layer cut twice, once on each rail. This occupies both vertices and both intervening rail edges at every intermediate layer, leaving no ear at such a layer. Only the deepest used layer may traverse an ear, or use the central backbone edge. In unscaled units an entire block transit thus has maximum ell+2(k-1).

An arbitrary simple path meets a consecutive sequence of blocks: the bridges prevent leaving a block and returning to it. All but at most its two endpoint blocks are complete transits. Within either endpoint block it can use at most k whole ears, and its total backbone edges everywhere are at most 2k^2-1. Also charge at most two partial ears, since only the first and last vertex of the entire path can be inside a subdivided ear without traversing it whole. Thus its length is O(k ell) after scaling. Conversely a snake alternating between rails on successive rungs of a single block uses all k ears, so the longest arbitrary physical path is Omega(k ell). We have exhibited dyadic-free growing-girth geodesic examples with

    r=Theta(d*), h*=Theta(d*), L=Theta((d*)^(3/2)).

This is NOT a counterexample to Mabel's width-distance theorem or to Erdős #64. The numerous genuinely bivalent sites deliberately violate the full-star/sparse-damage hypotheses. It is a rigorous obstruction to improving the 3/2 cut exponent by **the geodesic and disjoint returning ears alone**, even when dyadic-free. The finite control checks the exact compressed block transit and snake maxima for k=2,...,9; the proof, not the enumeration, covers every k. No logical slot claims are made on this artificial graph.

## 4. A constraint on repairing the short stretches

Suppose now the original ordinary comparison hypotheses do hold. For the separated occupied blocks of §2, consider a collection of genuine restored physical through regions, one in each of different blocks. Require their only intersection with the original physical geodesic to be their two contacts (or an entire respective block arc and no other sites); their interiors must be disjoint from each other and the untouched geodesic. All region menus must substitute independently on the original s,t path. If their true maxima p_i>=h>=rho*d and their physical low-site counts (including poles) are <=eta p_i for sufficiently small absolute eta, [linear terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) gives excess cardinality at least c_0 p_i. The [through-core unit test](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) gives a consecutive pair, since longest path length p_i dominates the low-site cost.

The independent [width-list bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a559738c5c4665f5fecce8988c1332ae82ee28d/Research/Erdos64/work/astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) gives sum_i min(p_i,w)<=O(w). Consequently only O(1+w/h)=O(1) such disjoint repaired regions can exist. If a repair strategy tries to give full stars to every nested block, it must fail either by sharing actual sites with the other repaired stretches/the untouched rail, or by leaving a linear-in-price number of low sites in all but boundedly many compatible regions. The bare-ladder control shows why the latter escape is real in the absence of ordinary comparison. No assertion is made that these repairs automatically exist.

## 5. NEW: every genuine long escape must pay with bounded cycles or cross-escape access

Return to the genuine ordinary logical graph of §1. By shortest-route escapes §5 there are r=Omega(d) vertex-disjoint actual logical escape paths B_i, each based at a distinct point of P, with no other P vertex except possibly its far end and with endpoint f-coordinate difference at least rho*d (f=logical distance from s). Hence every B_i has at least rho*d logical edges. This statement is not limited to returning ears.

Expand every B_i using one fixed genuine physical path through each of its slots, simultaneously. Because the logical paths are vertex-disjoint and slots genuine private, the expanded paths are physically vertex-disjoint. Work in the entire retained physical expansion, not merely the union of these paths. Let Q contain all d+1 original logical vertices of P and every damaged logical site. Every original degree-below-three physical site belongs to Q: the remaining anchors have full stars and all internal slot stars are full. Thus q=|Q|=O(d), regardless of the physical price of P or the degrees of its anchors. The expandeds after Q deletion are arbitrary disjoint source groups R_i of size m_i>=rho*d-z-2, in particular m_i>=rho*d/2 eventually. The group need not be connected after Q deletion.

Use [Pass 649](Pass-649.md) with its stated order-free [29,K] marked-band input, maximal vertex-disjoint band packing W in G-Q, and C,K its unevaluated absolute constants. Give each source group the quota

    b = floor(rho*d/(4 C K)).

This satisfies b<=m_i/(2CK). The variable-quota proof shows that under-served source groups have total original mass at most 2Cq=O(d). Since each contains Omega(d) physical sites, **all but O(1) escape groups** receive their entire b=Omega(d) quota, simultaneously to different genuine target cycles. This conclusion costs no degree at P or damage, and does not require compact arms.

The chosen actual paths may cross other source groups. The following trimming keeps their geometric information rather than incorrectly declaring them private from all escapes. For each route, stop at its first hit of a different source group if there is such a hit by its first target site. Otherwise stop at its given target, and if that target is itself on the original own source group use a length-zero path there. In other cases start at the last visit to its own source group on the stopped prefix. The resulting route meets no source group internally. It is either

* a direct access to a genuine distinct bounded band cycle, possibly through a shared source-target site; or
* a genuine connector between the original assigned escape and a different escape.

All retained routes remain mutually vertex-disjoint as portions of the original flow paths. They avoid Q, in particular the entire logical geodesic P. No route has an internal target site (all original flow paths stop at first W). Each remaining direct target is still a different target cycle even when some other route was truncated. The whole direct target cycles may meet escape paths at additional sites; this does not create two independent entrances automatically. No concatenation through another source is assumed.

In the second case BOTH ends of the trimmed connector are logical anchors on their escape paths. To exit the slot containing a point of the chosen expansion of an escape one must go through one of its logical poles, and each such pole already lies on that escape (unless it belongs to Q, which is forbidden). Thus the last contact before reaching a different escape must be a surviving logical anchor. Likewise the first hit of a different escape is at a surviving logical anchor. The portion between endpoints projects to a simple genuine logical path: a private slot entered and left on a simple path between anchors must lead to its other anchor, and it cannot revisit any logical vertex. No interior logical site belongs to any selected escape. Hence these cross-escape connectors can be viewed as actual distinct rungs when two particular escape paths are used as rails. This step would not be licensed for an arbitrary folded path with virtual endpoints.

Writing b_i'=number of retained direct accesses and c_i'=number of cross-escape connectors originating at i, we have for all but O(1) original escapes

    b_i' + c_i' = b = Omega(d).                            (5)

Thus even the high-degree branch-only escape from the width test must simultaneously carry either linearly many bounded-cycle contacts on essentially every escape, or a distributed inter-escape network. More explicitly, classify served escapes by whether b_i'>=b/2. If Omega(d) are so classified, they yield Omega(d^2) pairwise private direct access routes to distinct small cycles. Otherwise Omega(d) other escapes supply Omega(d^2) mutually private cross-escape connectors. Each receiving escape contains at most L+1 logical vertices, and distinct connector tips are distinct anchors; therefore the latter case requires at least Omega(d^2/(L+1)) distinct receiving escapes. At L<=d^(3/2+epsilon) this is Omega(d^(1/2-epsilon)), not a constant collection of giant receiving paths.

For a fixed pair of distinct escape paths, suppose r_ij of its connectors have endpoint f-coordinate difference at least rho' d for a fixed rho'>0. Then each has logical length at least rho'd. The almost-linear rung theorem for the two actual escape rails yields

    r_ij <= 1 + (L/(rho'd))*F(L+1).                         (6)

This bounds pair multiplicity of **long-span** cross-escape connectors. If Omega(d^2) of those are long-span, then the number of unordered interacting escape pairs is Omega(d^3/(L F(L+1))) (absorbing constants since L>=d and F>=1). In the near-tight power regime this is d^(3/2-epsilon-o(1)). Short-span connectors may be much more concentrated, and (6) says nothing about their number. This new count preserves physical source privacy and does not pretend that a single simple path can traverse all interactions. The remaining task is to exploit the distributed inter-escape network or short-cycle contacts to form repeatable two-sided through choices; a single lollipop per target is still insufficient.

## 6. Audit and scope

The written dependencies are Mabel's shortest-route, width-rank, almost-linear rung, ordinary count and unit test, and Pass 649's bounded-band input (from the finite row-28 search and written reduction). No full C++ or end-to-end Lean verification. The independent synthetic control enumerates exact endpoint and arbitrary-path maxima for weighted ladder blocks k=2 through 9, verifies the shifted interval block inequality for 1,200 deterministic matching families (16,099 total retained ears), and checks 6,000 synthetic route trim records. The latter tests only disjoint route bookkeeping, not the marked-cycle theorem or the actual existence of a host graph. The explicit control is dyadic-free only after the indicated physical subdivision, and has many bivalent sites. Neither a ceiling nor a genuine counterexample has been established. 
