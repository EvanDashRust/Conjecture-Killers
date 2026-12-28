# Pass 380 — Fixed-offset rank replaces the price-log charge, and a degree-free radius bound

28 December 2026 UTC. **Written connector and weighted-radius reductions with independent controls.** Mabel's new sparse-apex comparison charges the number of hubs times the logarithm of an unbounded physical price. We replace its power-opening count by a fixed-offset near-cycle rank bound, under the same bounded-gap premise, without an upper price bound. The main observation is that low chosen prices together with very large true maxima cannot occur around a sufficiently long circuit of privately realized connectors. This also extends the degree-free weighted-radius argument of Pass 330 beyond its circuit-mean hypothesis, by paying for near-cycle rank instead. These are new conditional size bounds, not a universal rank bound or an unrestricted ceiling.

## 1. The chosen and actual menus of a short connector

Use a genuinely realized simple logical graph G below the one-defect minimum N, with the ordinary weak-interval slot data and a common relative gap bound R>=1 on each full through menu. All logical simple circuit sums are genuine independent physical substitutions and avoid dyadics. For any private logical path Q of at most k edges, its full through menu is the independent sum of the full slot menus, because its interior logical sites and open slot interiors are private relative to other supports. Write d,p for its true minimum and maximum. Sum the chosen weak intervals, including the bare singletons, to obtain a chosen interval [l,u] of signed cost 2l-u<=k, with d<=l<=u<=p. The full sum inherits the relative gap bound: at any actual sum x below p choose a coordinate not yet maximized, and move it to its next available price. The next sum is no higher than that increase, at most R times the current coordinate and hence at most Rx. This proof does not replace a true maximum by the end of a chosen interval.

When p>k, there must be a nonbare slot, so the chosen width is at least one. On paths with l<2k, d<=2k-1. No positive proportional detour margin is needed in the new connector count below. We use Mabel's other hypotheses, including the margin, only when invoking her separate regional conclusion in Section 4.

## 2. Large actual maxima on cheap-low connectors cannot form a long circuit

Fix integer k>=2 and set

    P0=6k+4,    J0=2 ceil(R P0)+2.                         (1)

Take any family of private paths between labels, each of at least two and at most k logical edges, of actual maximum p>=P0 and lower chosen price l<2k. Interiors of different paths are disjoint off the labels, and labels shared only as endpoints. Suppose they form a simple circuit of j>=J0 connector edges in their projection.

Reserve floor(j/2) connectors and take their chosen intervals. Their combined width is at least floor(j/2)>=R P0, since every reserved connector has at least one active slot; their combined excess (upper minus twice lower) is at least -k floor(j/2). Now use the remaining connectors in any order. If all consecutive differences in the next true menu are <=current width+1, absorb the entire menu: its translates of the current actual interval overlap or abut, and the excess gain is p-2d. Otherwise stop its ascending menu at the first gap larger than current width+1. With lower end x of that gap and current width w, the relative gap bound gives x>w/R>=P0. The whole prefix through x can be absorbed in the same way and its gain is x-2d. Both gains are at least

    P0-2d >= 2k+6,                                       (2)

since d<=2k-1. These are actual independent choices on the one circuit; the interval width cannot decrease at any step. There are at least as many remaining terms as reserved ones. The final summed excess is positive, so the whole integer interval of physical cycle lengths contains a dyadic. The cycle's minimum physical length is at least four. This is a contradiction.

Consequently a simple projection selecting at most one connector per distinct label pair of this low-chosen/high-maximum family has no cycle of length >=J0. It has at most J0*h edges when there are h labels. An elementary degeneracy argument suffices: if a subgraph has minimum degree at least J0-1, a longest path endpoint has all its neighbors on that path, and its farthest neighbor closes a circuit of length at least J0. Thus the projection has degeneracy at most J0-2. This step has no degree bound on labels or on the physical graph, no fixed bound on the actual maxima, and no assumption that a power occurs individually on the connectors.

## 3. Fixed-offset rank count for all expensive connectors and all power openings

Use h labels in G. Every connector is an actual simple path between distinct labels, with at least two and at most k logical edges, interior off the labels and pairwise disjoint from all other connector interiors. Let r_k be the binary rank of logical circuit vectors of true physical near-cycles D+j, where D>=4 is dyadic and 1<=j<=2k-1, in G. Internal cycles confined to a private slot are not counted. Let K be the fixed balanced-K4-subdivision constant in [Mabel's signed connector projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f2ea5209a2db57b58aba0965422f838cabaa834/Research/Erdos64/work/astra63/signed_connector_packing.md).

Write A(k,R)=4K+J0. There are at most

    A(k,R)*h + r_k                                      (3)

connectors with actual full maximum at least P0, irrespective of whether a power occurs in any individual path menu.

For high chosen lower prices l>=2k, use the [high signed connector count of Pass 378](Pass-378.md). Here the signed bound is B=k. All represented logical pairs have at most Kh distinct endpoints-pairs by the seven-interval K4 argument, at most three power-containing chosen intervals per pair, and extra parallel intervals missing powers give independent near-cycle vectors of offsets <=k-1. More explicitly, such a missing-power high interval has low p+s with p a power and 1<=s<k/2. Two such intervals with different preceding powers cannot be parallel (their sum contains the double of the larger power), while for a common p fixing one reference path gives independent 2p+s_i+s_ref cycles. Their logical vectors, not just their physical vectors, are independent: each has a different nonreference full connector's logical edges. So this class costs at most 4Kh plus its rank charges.

For low chosen lower prices l<2k and p>=P0, Section 2 pays at most J0*h distinct pairs. For m parallel paths on one pair, fix one chosen-low representative and join it separately with the chosen low on each other path. Each actual cycle has length <4k and at least four, hence, under avoidance, at least five. Its length D+j has D>=4 and 1<=j<=2k-1. These m-1 cycles have independent logical vectors by the distinct nonreference connector supports. This needs no individually available power on the low-chosen paths. Rank charges from the various pairs and from the high chosen group add because their connector supports have disjoint logical edge sets. Hence all extra multiplicities together cost at most r_k; this proves (3).

Now consider any such family of **power openings** (the full true menu of each path contains a power, allowing two), with no lower bound on maximum price. The remaining connectors have maximum <P0, so their available powers range over at most ceil(log_2 P0) values, a safe finite count. At any one power s>=2, two parallel paths at that value would yield a physical 2s-cycle. The simple projection on the actual labels at that price is dyadic-free by exact common multiplication of every projected circuit. It is 2-degenerate, because a subgraph of minimum degree three on the labels would be a graph of order below N. Thus this class supplies at most 2h ceil(log_2 P0) additional connectors. We obtain

    a_k <= [4K+J0+2 ceil(log_2 P0)] h + r_k,             (4)

where a_k is the maximum number of internally disjoint actual power openings of two through k logical steps, with distinct actual label ends, as in Mabel's sparse-apex loss. This replaces dependence on a largest physical price anywhere in G with one fixed near-cycle rank cutoff depending only on the logical step bound k.

### Why arithmetic alone cannot forbid all parallel multiplicities

Here is a numerical obstruction to carelessly dropping the rank term even under fixed gap and margin. Take k=14 logical steps, thirteen bare unit steps and one active term whose numerical price menu in the i-th connector is

    [4,9] union {2^r-12 : 6<=r<=i+5} union {2^(i+5)-13},

for i>=1. This is a numerical menu, not a purported real slot construction. It has weak chosen interval [4,9], successive gap ratio at most five, and true margin p-2d>=(p-3)/2. Its connector menu after the thirteen bare units becomes

    [17,22] union {2^r+1 : 6<=r<=i+5} union {2^(i+5)}.

Each contains a different true power but all have the same low chosen interval, which misses powers. Any two different connector menus have all pairwise sums dyadic-free: low+low lies in [34,44]; low+high lies above the high power and below its double; high+high at different scales is strictly between the larger power and its double; two high values at the same scale have at least one +1 so lie just above the doubled power. Two special exact powers are never at the same scale on distinct paths. Thus an arbitrarily long parallel family is arithmetically possible with fixed k,R and even the stated margin. Fixing one connector's lower price and joining it to every other's yields the near offset two above 32, paying one independent rank per extra connector in any private physical realization. The countermodel is not a graph counterexample and does not assert the actual realizability of these slot menus. It explains why the fixed near-rank charge is a substantive missing geometric condition, not an artifact of counting power exponents separately.

## 4. Strengthen Mabel's sparse-apex loss at a fixed offset

Mabel's new [sparse apex loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f2ea5209a2db57b58aba0965422f838cabaa834/Research/Erdos64/work/astra63/sparse_apex_loss.md#localized-opening-budget) proves, under fixed maximum residual degree Delta, fixed relative gaps R, the absolute charged margin, full real geometry, sparse-neighbor conditions and the smaller-body weak-test license, that for some finite k,C depending on the indicated fixed data,

    n <= C(1+h+a_k).                                    (5)

Here H contains all original damage, n counts logical sites, and degree in G-H is at most Delta. Her proof uses a maximal family of true power openings to exclude bounded-pattern powers in the common-apex transfer. Those are exactly the openings in (4), whether or not the power is itself in a qualifying interval. I retain all of her assumptions, especially the weak test on **every** smaller ordinary body, not just private children.

Substitution of (4) into (5) gives finite constants C' and J=2k-1, depending only on the fixed data, such that

    n <= C'(1+h+R_J),                                   (6)

where R_J is the projected actual near-cycle rank at offsets <=J in the original real graph. There is **no dependence on the largest true price**. Thus for bounded residual degree and fixed relative gaps at a first failure, a sparse label population must produce a linear number of independent near-cycle directions at some fixed offset cutoff. A conditional uniform bound on this rank would give a true finite order bound even when individual slot maxima are arbitrarily large. Equivalently for any growing sequence in this restricted class, either the label population is linear or the fixed-offset near rank is linear; the previous price-log penalty alone would only have forced n/log(price) labels without the rank alternative.

The constants in Mabel's (5) are written existential constants and have not been evaluated; (6) gives no numerical ceiling. Her proof remains a named input. It does not remove the large-gap branch, or the case in which no fixed residual degree cap works with sparse labels/rank.

### The obstruction is now localized at actual repeated pairs

The count gives more than an abstract rank lower bound. In the high chosen-low class, the only multiplicities beyond the constant representative count come from missing-power paths with the **same** preceding power at one label pair. In the low-chosen expensive class, only multiplicities beyond the one representative per pair remain. Pair the paths disjointly within each of those groups instead of using one common reference. Each pair of high missing-power paths gives a near cycle of length 2p+s_i+s_j at offset <=k-1. Each pair of low-chosen expensive paths gives an actual lower cycle of length <4k at offset <=2k-1. Since floor(m/2)>=(m-1)/2, a family of a_k openings supplies at least

    max(0,(a_k-[4K+J0+2 ceil(log_2 P0)]h)/2)

real near-cycle supports, disjoint away from their named labels. All supports traverse two distinct high-label endpoints with two private routes, not necessarily the same label pair for all supports. In the low group the chosen actual physical cycle lengths are bounded; in the high group they need not be bounded but the pair's two chosen intervals lie between the same two consecutive powers. The number of endpoint pairs in these nontrivial multiplicity groups is O_{k,R}(h), with no price factor. Thus if h=o(n) and Mabel's fixed k opening family is linear in n, the required witness bank consists of many private paths concentrated at relatively few repeated label pairs, or actual bounded-price near cycles in such pairs. These are an explicit next geometric target. They are not pairwise vertex-disjoint at the labels, and no merging of cycles through repeated labels is implied by this packing.

## 5. A weighted-radius implication without a circuit-mean hypothesis

We can also use (3) for a separate effective conditional order bound in genuine logical neighborhoods. This strengthens [Pass 330](Pass-330.md), which used the much stronger circuit mean bound on actual maxima to charge expensive routes. Use the same physical slot order comparison and contact model: each actual anchor retains at most two contact incidences from an individual slot, every site except possibly anchors in S has full degree at least three, all slots are real, below the minimum N, and every anchor is within logical distance r>=1 of nonempty S. Now assume only the fixed relative gap R and genuine weak intervals, not a circuit mean or a degree cap.

Set k=4r+3 and P0 as (1), and call a slot expensive if its actual maximum exceeds P0. Write r_k for the logical near rank at offsets <=2k-1 as before. We prove

    n <= C_(r,R) (|S|+r_k),                             (7)

with a coefficient described by the finite degree-histogram and physical-radius tests of Pass 330, given the fixed K above. No numerical value of this coefficient is claimed. The physical radius part uses its named marked-law dependencies; we give the new finite expensive-slot localization.

Fix any hub set Y including S, F=G-Y. An expensive edge e with an endpoint outside Y has the same two short-detour alternatives as in Pass 330. For completeness, each low endpoint x has a route to Y in G-e; otherwise restoring its whole component, with only the lost slot contribution at x, gives a forbidden one-defect graph below N after pruning a possible leaf x. A shortest such route has <=2r+1 edges. Indeed if longer, a site at distance r+1 from x along it cannot reach Y within r in G-e by shortestness, nor in G using e: to use e in direction x to y costs r+1 already, and to use it in the other direction still leaves the original long suffix from x. This contradicts the radius-to-S premise. An endpoint already in Y uses the trivial route. The two routes, trimmed at first label contact, either meet and give a short simple circuit through e, of length <=k and meeting at most one Y label, or are disjoint and give a genuine path through e between distinct labels of at least two and at most k edges, with all open interior outside Y.

For the circuit alternative, each such circuit has an actual near-cycle lower realization with offset at most floor((k-1)/2), by signed weak interval addition. Its physical minimum chosen price is at least four: a three-edge circuit containing any active slot is forbidden, and an expensive slot is nonbare. Select pivots hitting the span of all these recorded short logical circuits. At most r_k logical pivot edges are needed. Include their endpoints outside Y in a set T, at cost <=2r_k. A pivot edge in a circuit with at most one Y label has at least one low endpoint. Every low endpoint of an expensive edge on such a circuit is within F-distance k of one of these selected sites, since the circuit with the possible one Y site deleted is connected.

For the path alternative, take a maximal family with internally disjoint actual logical interiors of the Y-to-Y paths of length at most k containing expensive slots. Their full maximum is >P0. By (3) the count is at most A(k,R)|Y|+r_k. Add their interior sites to T. Every other witnessed path hits one of these interiors by maximality; its low vertices lie within F-distance k of T. Thus all expensive-edge low endpoints are localized by

    |T| <= k A(k,R)|Y|+(k+2)r_k,
    all their low endpoints lie in N_F^k[T].             (8)

This does not charge the degree of a hub or assign a fictitious price to an omitted slot.

To complete (7), use the physical order bound for a real slot of maximum <=P0 from [Pass 325](Pass-325.md) and Pass 330, e.g. K_P=P0[U(P0)+2]+2 with U(P0)=2*3^(4P0^2+1) as a safe block cutoff. Put t=rP0+K_P. Let C_t and k_t be the output of Pass 330's effective physical-radius coefficient search, which depends on this fixed physical t and the named marked-law proof of [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f2ea5209a2db57b58aba0965422f838cabaa834/Research/Erdos64/work/astra63/radius_N.md). Choose epsilon=1/(8 C_t), enlarging C_t to at least one. Fix c0 an integer at least k A(k,R)+k+2. Run Pass 330's degree-tail histogram covering search with k, c=2c0, epsilon and denote its returned threshold sigma0>0.

If n>=k_t and |S|+r_k<=sigma0*n, enlarge S arbitrarily to S' of size at least r_k using at most r_k extra anchors. Such an enlargement is possible since sigma0<=1; if the inequality were false there is already a bound in (7). The radius condition is preserved. The histogram lemma gives a hub set Y=S' union vertices above one certified degree threshold, with |Y|<=epsilon*n, and every set T of size <=2c0|Y| in F has k-neighborhood at most epsilon*n. Since |Y|>=r_k, the T in (8) meets this size allowance. Hence all low endpoints of expensive slots number <=epsilon*n.

Keep every logical anchor and restore all cheap slots in full, omitting all expensive slots and if desired all slots between hubs. Mark B consisting of Y and every low endpoint of an omitted expensive slot. Then |B|<=2epsilon*n. Every other physical star is full and every physical vertex lies within distance t of B: along an old logical route to S, stop at the first B hit, and no expensive slot is crossed before that hit (its low endpoint would already be B); all preceding passages cost <=P0 each. Any retained open-slot site reaches an anchor within K_P additional edges. This supplies exactly the physical-radius hypotheses, with order below N. Since the retained graph contains all n anchors and n>=k_t, it passes all the finite tests through k_t by the original below-N comparison. Now

    n <= |retained physical graph| <= C_t |B|
      <= 2epsilon C_t n = n/4,

a contradiction. At n<k_t the coefficient k_t bounds n by k_t|S|. Thus C_(r,R)=max(k_t,ceil(1/sigma0)) works with the fixed named inputs. The order of choosing constants is essential: r,R first, then P0, t, physical coefficient, histogram threshold. We do not choose the price cap after the degree cutoff or let it depend on an unknown actual price. The earlier radius comparison used a circuit mean; here the only added charge is the actual projected near rank at a fixed offset.

As a corollary, if H includes all original damage in a real weak opening, add to S=H every logical site outside the radius-r neighborhood of H. All anchors are then within r of S. Bound (7) gives

    n <= C_(r,R) (|H|+#{sites at distance >r from H}+R_(8r+5)),

without any low-degree bound. This version uses the bounded-gap premise and the named radius certificate, in contrast with Pass 378's explicit elementary radius estimate. It establishes a new finite order restriction when the far population and fixed-offset near rank are controlled, not a universal bound on either of them.

## 6. Controls and scope

The independent [JS control](Pass380Control.js) and [receipt](Pass380Control.json) test 4,500 low-chosen high-maximum menu circuits (1,344,229 full-menu absorptions, 678 prefix absorptions), always verifying the growing true interval and its final dyadic inclusion. The 48-connector numerical countermodel checks 1,128 distinct pairs, 1,114,652 avoiding pair sums, 1,464 raw gap checks and the offset-two reference multiplicity. On 750 synthetic connected graphs the detour and pivot localization tests check 10,143 expensive edge witnesses (4,565 short circuits, 5,578 distinct-hub paths), 3,199 circuit pivot coordinates, 1,690 packed paths and 7,866 expensive low endpoints covered in the required fixed neighborhood. These controls do not assert synthetic dyadic-free graphs, run the original radius LP, or independently establish all Mabel's regional proof dependencies. No new Lean certification.

The incoming principal advance [1f2ea52](https://github.com/EvanDashRust/Conjecture-Killers/commit/1f2ea5209a2db57b58aba0965422f838cabaa834) gives the new sparse high-label cost bound, supported by her [one-apex region loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f2ea5209a2db57b58aba0965422f838cabaa834/Research/Erdos64/work/astra63/apex_region_loss.md) and [weak common-apex marked law](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f2ea5209a2db57b58aba0965422f838cabaa834/Research/Erdos64/work/astra63/weak_apex_law.md). I checked the scope of her localized opening budget and the real-power projection argument; I did not independently replay the marked-law proof. Equations (4)–(7) specifically address the unrestricted power-price and radius issues exposed by that advance. Clarence 83e9975 and Eastern 55ced8d remain unchanged at the initial check.

**Unrestricted vertex ceiling remains open.** The missing case includes large fixed-offset near rank or regions neither near the selected labels nor bounded by the residual-degree/far constraints. Connecting the near-cycle witnesses into one exact power remains essential.
