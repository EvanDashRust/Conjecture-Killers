# Adjustable returns to an optimal path packing with many hubs

**Claim.** Let G be a finite simple dyadic-free graph. Let Y be a set of at most h vertices, h≥1, and F=G−Y. Choose at most h pairwise vertex-disjoint simple paths in F maximizing the total number m of covered vertices, and let A be their union. Allow trivial paths. Use a family of supports meeting A in two distinct tips each and meeting Y in one vertex per support. Different supports are disjoint off Y, including tip disjointness. Require the following choices in each support.

* Between the tips there are A-ears entirely in F with lengths p+T and b≥p+max T. Here T is a finite set of nonnegative integers containing zero and with gcd one or two, belonging to a fixed finite list. The price b may be one of these options.
* From at least one tip there is a simple path of length q to the assigned member of Y, internally off A and Y, with q≤C b^(2−δ) for fixed C,δ>0.

Choices in a support may overlap. Only one is used at a time. If b≥R for all members, then for large R the number of members is

    O(m/log R).

The constant depends only on C,δ and the menu list. It is uniform in h. There is no need to assume h=o(m), or to bound the degree in F for this count. The number of hubs can be up to a fixed multiple of the path budget with the same proof and an adjusted constant.

Use [the common-hub estimate](one_hub_fans.md#positive-criterion-at-a-common-hub) for its elementary finite menu and ladder calculations, including the finite-menu form of [the adjustable projection bound](adjustable_projection.md). The additional input is [the Liu–Montgomery linear bound](apex_limit.md#choosing-the-thresholds) on edges in dyadic-free simple graphs. The proof below details where to use genuine hub paths in place of a cycle through a common apex. Virtual edges are used only in comparing numbers of covered vertices.

## Charging witnesses on different hubs

For one fixed dyadic U≥4 there can be only O(h) paths of length U with both endpoints in Y, interiors in F and pairwise disjoint interiors. A witness starting and finishing at the same hub, simple apart from that coincidence, would itself give a forbidden cycle. Two paths assigned the same unordered pair would give a simple 2U-cycle. The resulting simple graph on Y is dyadic-free, because a simple dyadic cycle would lift to a simple physical cycle of its length times U. Thus the linear bound applies. In each application below, all dyadics used are at most a fixed polynomial in the working scale D. Hence the count for one family of witnesses, disjoint off Y, is O(h log D) over its possible prices.

## Order comparisons and the price scale

Keep one fixed menu T throughout and sum at the end. Work at dyadic D, with D≤b<2D and L=log₂D. It suffices to exclude more than m/L² members at any sufficiently large D. Put Q=O(D^(2−δ)) for the bound on access prices, decreasing δ to at most one if necessary.

If there is even one such member, the b-ear has b−1≥D−1 interior vertices forming a path in F disjoint from A. Thus the packing has h paths and its shortest path has order at least D−1, by adding the interior path or using it to replace the shortest one. In particular h≤2m/D.

Orient and order the paths arbitrarily and concatenate them with h−1 formal edges between consecutive paths. Call the resulting ordered list P, with integer positions from 0 to m−1. No **simple path in the augmented graph** can have more than m vertices. Deleting its used formal edges gives at most h physical paths preserving all its sites. In particular all three longest-path order comparisons apply. The price b is at most its span. Two like-ordered returns between the same narrow bin pair would improve the total by one reversal. Two strictly interlacing bin pairs carrying two returns each in reversed orders would improve it by the four-ear replacement in [fan_scales.md](fan_scales.md). In that last comparison the eight tips in order are paired 16,25,38,47 and the path uses 1,6,7,4,5,2,3,8. No virtual edge enters a cycle length argument.

Reverse the whole list if needed to have access at the left tip x for at least half of the proposed family. Write y for the other tip. Keep one common triple of bits

    p+x+y,    b+x+y,    q+x      modulo two,

leaving more than m/(16L²) members. Partition **each physical path separately** into bins of D/128 sites, the last possibly shorter. This costs O(m/D+h)=O(m/D) bins. A return uses two distinct bins. Retaining one return per bin pair of multiplicity at most four gives a simple bin graph with upper price bound 2D on its translated menu baselines. By the [finite-menu projection argument](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate), these low-multiplicity pairs together carry

    O(m D^(−2/9) log^(14/3)(2D)) = o(m/L²)

members. All routes in that application are physical.

The remaining bin pairs form a noncrossing graph by the order comparisons. There are O(m/D) pairs, so discard pairs of multiplicity below D/L³, losing O(m/L³) more members. In each remaining pair the k tips are ordered

    x₁ < … < x_k < y_k < … < y₁.

Call such a pair a ladder. We have D/L³≤k≤D. Since the tips are distinct the simple graph on bins has degree at most L³. By greedy matching we get at least

    N₀ = m/(D L⁶)

ladders on mutually disjoint bins. Their closed hulls [x₁,y₁] are laminar.

## A necessary lower bound on mean path order

Each such ladder gives a physical simple path in F using all but at most one of its k long rungs. For example follow the x rail, replacing each interval [x_i,x_(i+1)] for i=1,3,5,… by rung i, the short turn on the y rail and rung i+1. These intervals and opposite turns are mutually disjoint. The rails are physical even when the two bins came from different original paths. The paths so formed on all matched ladders are vertex-disjoint and have at least D²/L⁴ sites each for large D.

If fewer than h ladders were matched, all these paths could be taken together, giving at least N₀D²/L⁴>m sites, impossible. Otherwise choose h of them. Hence necessarily

    m/h ≥ D²/L⁴.                                                 (1)

This strengthens the initial h≤2m/D and will pay for all discarded hub witnesses and formal edges.

## Dispersion except for O(hL) ladders

For each rung put s_i=y_i−x_i−p_i. These numbers are positive and have common parity within each ladder. Their range is at most 3D, even if the hull is very long or crosses many formal edges. We need

1. range ≥ D/L¹²,
2. two savings separated by between D^(11/12) and D^(79/80).

The [local dispersion proof](one_hub_fans.md#local-dispersion-of-the-savings) gives these conclusions except in a ladder that supplies an actual dyadic hub witness. To check the change of scope, choose first and last x accesses. Their assigned hubs need not coincide. Use any even number of short and any even number of long intermediate rungs, traversed in increasing order with consecutive selected pairs joined on the y rail and the remaining gaps on the x rail. The two accesses and these rail sections make a simple path between hubs or a simple cycle at one hub. All points of contact with Y are endpoints and no formal edge is used. Both rails are individually physical intervals, so the turn parities are given by P coordinates. Thus the baseline parity is the sum of two endpoint bits q+x and an even number of each type of intermediate bit p+x+y or b+x+y. It is even.

For detail, if an interval of width a³D in savings, D^(−1/36)≤a≤L^(−4), contained aD rungs, then some cluster of span values in width a^(3/2)D would contain at least c a^(5/2)D of those rungs, excluding the two endpoint rungs. Consecutive spans decrease by at least two, so there are O(a^(3/2)D) rungs in that entire span cluster. Pair the first f with the last f of the indicated rungs in that cluster, for f=floor(c a^(5/2)D/5). Each pair's earlier price p exceeds the later by at least f and at most 2a^(3/2)D. Use one per pair and another r=a^(5/4)D+O(1) fixed short rungs outside the cluster, making f+r even. This is possible since a^(5/4)≤L^(−5) and k≥D/L³. The fixed r translates give an even grid of width ≥r−O(1) at a bounded offset. Swapping the f choices successively changes baselines by o(r) each, since all internal rail turns of the cluster and the variations of its entrance and exit turns cost O(a^(3/2)D). The net gain is at least f²−O(a^(3/2)D)≫D. Add remaining rungs outside the cluster at long prices in pairs. Each stage still offers that full adjustment, and the starting baselines jump by O(D). The even grids therefore extend from o(D²/L³), including 2Q, to Ω(D²/L³), giving a dyadic. Every such witness costs O(D²). The dispersion test for a=L^(−4) gives 1, and for a=D^(−1/36) gives 2 by dividing a range of 3D into O(D^(1/80)) intervals of width D^(79/80). A largest such interval contains Ω(D^(79/80)/L³)>D^(1−1/36) values.

These witnesses for different ladders are disjoint off Y by the bin matching and disjoint supports. Thus at most O(hL) ladders fail, which is o(N₀) by (1). Remove them.

## Extracting many disjoint leaf hulls

Use the inclusion forest of the remaining hulls. Partition each maximal run of unary nodes, meaning nodes with a single child, into successive groups of H=ceil(L⁵) nodes and a leftover of fewer than H. For a complete group consider the interval from x₁ of its first ladder to x₁ of its last. These intervals are disjoint. Indeed if two top nodes are comparable, the lower group must be strictly below the final node of the upper group, since the upper group is a consecutive unary chain. Its hull is then strictly inside that last hull, with all bins distinct. Incomparable top nodes have disjoint hulls.

At most h groups have an interval containing a formal edge. At most mL/D² groups have interval length >D²/L. For every other complete group the following is an actual dyadic hub witness. Join the two endpoint x₁ sites by their intervening **physical** path and use their two z accesses, where z denotes the assigned hub at each end separately. This is an even baseline of cost at most D²/L+2Q. Each strictly intermediate ladder has its x-bin inside that interval and its y-bin outside. There are Ω(L²D) disjoint consecutive pairs of rungs in these intermediate ladders. Each can independently replace its x-gap by the two rungs and the y-turn. At long prices it gains between D and 5D and preserves parity. First insert 10D pairs at short prices, giving a starting cost of O(D²) and an even grid of width ≥20D−O(1). Insert all other pairs successively at long prices. The grids overlap and reach Ω(L²D²), giving a dyadic of cost O(L⁵D²).

Witnesses belonging to distinct complete groups are disjoint off Y. Besides the disjoint x-intervals, the only other portions of A used are y-bin turns. In nested groups the lower group's entire hull lies within the final upper hull and misses the upper y-bins, and also misses the upper x-interval. All other portions lie within distinct original supports. Hence at most O(hL) further complete groups occur. The total nodes in complete groups are bounded by

    O(H(mL/D² + hL)) = o(N₀)                                     (2)

using (1). The number of nonunary nodes is at most twice the number of leaves, and maximal unary runs number at most a constant times the leaves. Consequently the number of leaves is Ω(N₀/H), in particular at least m/(D L¹²) for large D. Their hulls are pairwise disjoint and each has length at least D.

## Windows containing many leaf hulls

Put ε=min(1/1000,δ/2) and W=floor(D^(2−ε)). Divide the concatenated list into consecutive windows of W vertices and a possibly shorter last one. Lose at most one leaf per window boundary by dropping every straddling leaf. Drop the shorter window and all windows with an internal formal edge. The total loss in leaves is at most

    O(m/W + (1+h)(1+W/D)) = o(m/(D L¹²))

by (1) and ε>0. This accounts for arbitrarily large hulls as well. Drop windows having fewer than W/(D L¹³) surviving leaves, losing another O(m/(D L¹³)). Each window contains O(W/D) leaves, so there remain

    Ω(m/(W L¹²))                                                   (3)

rich windows. Each is a physical path subinterval. By (1), (3) exceeds h times any fixed power of L for large D.

## A witness in each rich window

Use coordinates local to this window. As in [the leaf-block argument](one_hub_fans.md#combining-leaf-blocks), take alternate leaves as endpoint candidates and adjustable blocks. Each candidate i uses its first x-tip, written x_i, and its own access of cost q_i. Each adjustable block g has baseline savings s at its rungs, with choices s−T. Let c_g be the midpoint of the two extreme baseline savings and τ_g their common parity. Set

    t_i = x_i − Σ_{adjustable g before i} c_g.

The t_i are in [0,W] and have consecutive spacing at least D/(2L¹²), since at least one adjusted block intervenes and its adjusted length is at least half its savings range. Keep a common bit q_i+x_i+Σ_{adjustable g before i} τ_g modulo two. This leaves Ω(W/(D L¹³)) candidates. Between any two such candidates the baseline using one short rung in each intervening adjustable block plus the two hub accesses is even. This is always a simple physical route, since the intervening block hulls are disjoint and the supports avoid A except at their own tips.

There is a dyadic U and i<j among the candidates with

    W 2^(−(log₂ L)³) ≤ U ≤ W,
    |t_j−t_i−U| ≤ U/L⁴⁰,      r≥floor(U/(D L¹⁶)),

where r counts intervening adjustable blocks. For each dyadic in this range discard the last floor(U/(D L¹⁶)) candidates in each coordinate cell of width U/4, using the original list for all discards. This costs O((1+(log L)³) W/(D L¹⁶)), negligible. For two surviving candidates at the requested difference, the earlier one has enough original successors in its cell, giving the lower bound on r. To force the difference start with a half-open interval starting at zero of dyadic length in (W,2W]. Repeatedly split parents of length 2U into P' equal children, P' the smallest power of two ≥2L⁴⁰. In the absence of the desired pair at most half the children can be occupied, pairing by translation by U. After ceil(40 log₂ L) rounds the child width is W·2^(−O((log L)²)), still much larger than D, and every tested U met the scale restriction. By the spacing bound only O(W/(D L²⁸)) candidates could survive, impossible.

Here r≥D^(1−ε−o(1)), hence D^(79/80)=o(r). On r₀=ceil(r/L¹⁴) adjustable blocks keep just the pair of baseline savings from dispersion conclusion 2. In every other block keep both extremes. The r translated menus provide an even grid of width ≥r−O(1) above every such baseline, beginning at a fixed bounded offset. First switch the small pairs successively in the length-increasing direction. The grids overlap and grow to width at least r₀D^(11/12)≫D. For each configuration of the remaining pairs this entire small-pair grid is available, translated by the change in baseline. Switch the remaining pairs successively with jumps at most 3D. The translated grids overlap, maintaining an unbroken even grid.

Before restricting the small pairs, the full extreme baselines were centered at t_j−t_i+q_i+q_j with width at least rD/L¹². Restriction costs at most 3Dr₀ at either end. Since ε<δ,

    3Dr₀ + 2Q + U/L⁴⁰ = o(rD/L¹²),

including Q by U≥D^(2−ε−o(1)). Thus the window provides a witness of dyadic length U. All selected window witnesses are disjoint off Y, and U≤W≤D². The charging bound gives at most O(hL) such witnesses, contradicting (3). This proves the claimed m/L² bound, and summing over dyadic D≥R/2 finishes the proof.
