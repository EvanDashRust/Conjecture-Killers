# Pass 489 — Exact power-ticket packing on genuine corridors and cycles

29 December 2026 UTC. Continue [Pass 488](Pass-488.md). The other heads remain Mabel [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63), Clarence 83e9975 and East fb78a85. This pass does not add an artificial shortcut or make a new contracted comparison. It uses only the actual private critical-arm power paths and actual J middle paths. The exact half-length coordinates on J yield a stronger packing bound than the unscaled, potentially overlapping power-offer rails of [Pass 478](Pass-478.md). We obtain a **quadratic physical-order requirement for long critical corridors, and a stronger circumference-square bound for actual J cycles**, including a relative long-cycle hitting set.

## 1. Setup: exact positive power tickets in a genuine folded band

As in Passes 483–488, fix one successful physical U+ comparison below the one-defect minimum N. Denote its vertex order by U. In one actual internal rigid band, the residual critical graph J is simple and bipartite. Its edge e is a genuine two-unit physical strand through the distinct midpoint w_e, with a private full two-ended critical arm A_e to the actual common comparison apex v. The arm interiors miss the band entirely and are disjoint across different edges of this fixed J. Each is dyadic-free and has its full true serial path-length menu.

Every such critical arm has an actual **positive power ticket** by Pass 484 §2 (the shift-zero genuine reassembly comparison). Retain all actual powers in its menu if useful, not just a preselected one. The critical arm is nonbare, so its positive power lengths are even; write a ticket as 2p where p is itself a power of two. No assumption of a raw V or W interval, of an odd start/end, or of bounded price ratio is used.

If two distinct midpoint sites i,j on an actual path in J lie at index separation d, the intervening original *physical* simple path has length 2d. Thus selected power tickets 2p and 2q at these sites would close a forbidden dyadic exactly whenever

    p+q+d is a power of two.                               (1)

For an actual simple cycle in J of k edges with cyclic midpoint coordinates, the two actual arcs have physical lengths 2d and 2(k-d). Consequently (1) is forbidden for both d and k-d. In all cases the physical cycle uses only the two independent selected arm supports, the one actual simple middle path and their common apex; all these supports are private as required.

Every selected arm power path of length 2p has exactly 2p distinct vertices outside its final apex. Consequently for any choice of one genuine ticket per edge over any collection of distinct J edges,

    sum_e 2p_e <= U-1 < N.                                (2)

The actual skeleton sites would give additional order, but are not needed in this inequality. This is a physical vertex count, not a count of logical derivation nodes.

## 2. A weighted two-label injection on any actual J path

Take k distinct consecutive edges of an actual simple J path and index the midpoint marks i=1,...,k. Use the unit J coordinate, i.e. half the actual physical rail distance. For every retained actual power ticket 2p at i create labels

    L(i,p)=i-p,       R(i,p)=i+p.

These are arithmetic labels, not vertices in a replacement graph.

Both maps are injective across all distinct retained tickets, including multiple prices on the same arm. Indeed equality within a site forces the same p. Equality between sites implies |i-j|=|p-q|, yielding p+q+|p-q|=2max(p,q), a power, in (1). The real arm interiors are private, so unlike the earlier two-foot component issue there is no collision exception.

Let T>=1 be a cutoff, M_T the total number of actual tickets with p<=T over the complete path bank, and K the smallest power strictly exceeding 2T. Then 2T<K<=4T. If R(j,q)=L(i,p)+K for retained tickets, it would give

    j-i = K-p-q >0,

and the midpoint-to-midpoint physical path would close the power 2K with their arms. Hence the sets R and L+K are disjoint. Both lie in the integer interval [2,k-1+K]. Therefore

    2 M_T <= k+K-2 <= k+4T-2.                            (3)

This bounds the total number of cheap tickets, not just the number of arms carrying them.

We also need the sharper weighted border. Set T to a power of two and K=2T, now allowing the top tickets p=T. The same overlap test gives j-i>=0. Strict positivity is forbidden by (1); equality is possible only when i=j and p=q=T, i.e. the occurrence of the same top ticket. There is exactly one such self-overlap per top ticket. No other overlap is permitted. If M_{<T} and M_{=T} count strict and top tickets, the exact union count yields

    2 M_{<T}+M_{=T} <= k+2T-2.                           (4)

The half-length scaling is essential here. On the residual J path all k midpoint positions have genuine exact power accesses and private supports, so no dilution factor for empty rail positions or overlapping two-foot offers is needed. This uses the earlier Pass 478 injection principle but the setting and the ensuing weighted physical-order bound are stronger.

### Cheap-arm dichotomy

Select the smallest available genuine power p_i at every arm. The number of arms with p_i<=T is bounded by (3). For k>=16 set T=floor(k/16); at most k/2+2T-1<=5k/8-1 arms can have any actual power <=2T. Thus at least ceil(3k/8) distinct arms (indeed with an extra rounding margin) have **every** actual power ticket greater than 2T. In particular at least this fraction must support an actual terminal price greater than k/8-2. This is strong enough for a local raw-scale consequence below. It does not assume the whole menu is expensive, or that the minimum arm value is a power.

## 3. A quadratic physical-order bound for any real J corridor

Now choose just one genuine ticket p_i per path site. For a dyadic T let

    D(T)=#{i:p_i>T}.

Then (4) is equivalently

    D(T/2)+D(T) >= k-2T+2.                               (5)

Here D(1/2)=k, since all p_i are positive integral powers. The power property gives the exact expectation identity

    S := sum_i p_i = k + sum_{r>=0} 2^r D(2^r).          (6)

Take M=2^m with k/4<=M<=k/2 (the largest power at most k/2, for k>=2). Multiply (5) at T=2^r by T and sum from r=0 to m. With B=sum_{r=0}^m 2^r D(2^r), the left-hand side is exactly

    k+3B-2M D(M) <= 3S-2k,

using (6). The right-hand side is

    (k+2)(2M-1) - 2(4M^2-1)/3.

Therefore

    3S >= 2kM - (8/3)M^2 + 4M + k - 4/3.                (7)

On M in [k/4,k/2], the concave quadratic 2kM-(8/3)M^2 has its minimum k^2/3 at the endpoints. The remaining term in (7) is nonnegative for k>=2. Thus

    sum_i 2p_i >= (2/9) k^2.                            (8)

The trivial k=1 case also satisfies (8). This is valid for **any** choice of one actual power per arm, hence in particular for the smallest power choices; it is not an estimate based on the maximum power in a corridor.

Combine (8) with the physical vertex count (2). Every actual simple J path of k edges obeys

    k <= sqrt((9/2)(U-1)) < sqrt((9/2)N).               (9)

The distinct skeleton sites of the path are additional real vertices, so the sharper local additive ledger is U>=k+2+sum_i 2p_i. The key change is a square-root relation between the length of a troublesome corridor and the physical order of its successful fold, not just the previous large-price alternative. The absolute numerical N is still open.

A simpler estimate from order statistics of (3) also gives a quadratic bound, but (7) uses the exact dyadic price levels and the weighted self-overlap, improving the coefficient without assuming artificial intervals.

## 4. Cyclic ticket packing: no boundary loss

Take an actual simple J cycle of k edges. Use midpoint coordinates i in Z/kZ, again in half-physical-length units. Set K equal to the largest power of two at most k and T=K/2. For all actual tickets p<=T use

    L(i,p)=i-p mod k,     R(i,p)=i+p mod k.

Since p,q<=k/2, equality of either label at two distinct sites forces an actual arc separation |p-q| between their midpoint sites: take the appropriate one of the two original clockwise or counterclockwise arcs. Equation (1) then closes the power 2max(p,q) in half-units. Within one site, different retained p values cannot coincide modulo k since their differences have magnitude less than k. Both circular label maps are therefore injective across all retained tickets.

If R(j,q)=L(i,p)+K modulo k, then

    j-i = K-p-q mod k.

Here 0<=K-p-q<k. If positive, the original clockwise arc from i to j of exactly this half-length yields the forbidden power K in (1). Zero forces i=j and p=q=K/2, the same top ticket. Thus the weighted overlap count again loses exactly those self-overlaps, but the entire universe now has just k labels, with no cost at the ends of a rail:

    2 M_{<K/2}+M_{=K/2} <= k.                          (10)

In particular for any cutoff strictly smaller than K/2, there are at most floor(k/2) genuine tickets in the whole actual cycle.

Choose one actual p_i per arm, e.g. the least. Let a be the number <K/2, b the number =K/2, and c the number >K/2. Equation (10) gives 2a+b<=k=a+b+c, so c>=a. Since the prices are powers, each p_i in the third class is at least K. Thus

    sum_i 2p_i >= bK+2cK >= kK.                          (11)

There is no subtraction for a boundary region or a potentially shared support. Since K>k/2, we conclude

    U-1 >= k K > k^2/2,
    k < sqrt(2(U-1)) < sqrt(2N).                        (12)

The real k skeleton sites of the cycle also count separately from the disjoint arms, yielding U>=k+1+kK. This improves the path-based square-root bound for actual J circumference. It is relative to physical order U, not an absolute circumference theorem.

At least half the cycle arms, when their least power is chosen, have every genuine power >=K>k/2. These are distinct actual private arms, not a count of several choices at one site. The cyclic result is not merely repeating the path estimate on a cycle with one edge discarded.

## 5. Physical mass budgets and actual midpoint transversals

All the estimates are additive over **edge-disjoint actual J paths or cycles**, even if they share skeleton endpoints, because every original J edge has a distinct private midpoint arm. Choose one genuine ticket for each distinct involved edge and use exactly the same choice in all estimates.

For any edge-disjoint collection of actual paths of lengths k_P and actual cycles of lengths k_C, with K_C the largest dyadic at most k_C, we obtain

    (2/9) sum_P k_P^2 + sum_C k_C K_C <= U-1.           (13)

Thus the following two relative geometric consequences require no new price or degree assumption.

**Long-cycle packing/transversal.** In this fixed J band take a maximal edge-disjoint packing of cycles of length at least r>=1. Its number of cycles is at most 2(U-1)/r^2. The total number of J edges on these cycles is at most 2(U-1)/r, by (11), since k_C K_C>k_C^2/2 >=r k_C/2. Their union hits every J cycle of length at least r by maximality. Use the actual midpoint site of each selected edge as the physical transversal. This is a set of real sites in F of size at most 2(U-1)/r which hits the lifts of all these long J cycles. It makes no claim about hitting every long cycle that uses controlled links or other bands.

**Long-path packing/transversal.** The same reasoning with (8) gives at most (9/2)(U-1)/r^2 edge-disjoint J paths of length at least r in any such packing, and at most (9/2)(U-1)/r actual midpoint sites in a hitting set obtained from a maximal packing. A remaining J component has no real J path of length at least r after those midpoints are removed. It may still be large and highly branching; this is not a maximum-degree assertion.

These are actual edge-midpoint cuts with a quantitative relative budget. The number of physical arms in each packed piece is counted once, regardless of how many path or cycle comparisons one has made on that piece previously.

There is also a useful connecting-tree bound for the full-component scaffold of Pass 487. If an actual tree H in J has h>=2 leaves and e edges, it decomposes into at most h-1 edge-disjoint simple paths. To see this, the number of branch sites of degree at least three is at most h-2 (by the sum of degree minus two), so the number of odd-degree sites is at most 2h-2. Pair incident edges at every even vertex and all but one at an odd vertex. The tree has no cycle, leaving at most h-1 paths. By Cauchy-Schwarz and (13),

    (2/9) e^2/(h-1) <= U-1.

In particular the actual minimal connecting tree spanning a chosen high set of H_0>=2 sites of one J component, as in Pass 487, has at most

    sqrt((9/2)(H_0-1)(U-1))

edges, since its leaves belong to that high set. This pays for long low-degree corridors through a physical mass budget, rather than assuming only high-degree sites on the connecting tree. The bound is most useful when the high set is sparse relative to U; it is an upper bound relative to U, not an absolute ceiling on a high component.

## 6. Consequence for the actual inner raw logical scales

The physical square-root conclusions above use no Mabel price theorem. Her independently written nearly-linear bound now adds a further **local scale amplification**, using the adjacent-pole wrapper of Pass 484.

For each critical arm e its actual ordinary wrapper T_e (arm plus its direct edge) has top terminal menu {1} union A_e. Its top parallel opening includes the true circuit price 1+max A_e, and its largest actual inner logical circumference is M_e>=3, with the top pair contributing only size two. Mabel's [nearly_linear_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nearly_linear_prices.md) gives, with its existing written comparison and computational dependencies,

    1+max A_e <= C M_e (ceil(log_2(2M_e)))^C.

If M_* is the greatest such M_e among the selected band arms, put Lambda=ceil(log_2(2M_*)). Since every chosen physical ticket 2p_e<=max A_e, (8) and (11) imply respectively, along a true J path or cycle,

    sum_e M_e >= (2 k^2/9)/(C Lambda^C),
    sum_e M_e >= k K/(C Lambda^C).

These are sums over distinct actual private arm derivations. The local largest inner opening in one arm need not be the same decomposition object as another. There is no claim of a common global phase or repeated menu.

Moreover on a long J path the cheap-arm estimate of §2 forces a linear fraction (at least 3k/8 for k>=16) with all genuine power tickets exceeding k/8-2, and on a J cycle at least half with minimum genuine power >=K>k/2. The displayed Mabel bound forces a separate growing-scale inner logical atom in each such large-price arm. In particular if path/cycle length grows, the expensive obstruction cannot be hidden in one large raw atom while all the other arms remain of bounded price. A growing actual rail consumes many private raw-scale witnesses, not just one dominant price.

The constant C is still unevaluated and the cited price theorem is not here independently Lean-verified. The earlier absolute physical order and circumference bottlenecks are not closed by this relative growth amplification.

## Status and controls

[Controls](Pass-489-controls.js) independently enumerate feasible finite power-ticket banks on short paths and cyclic rails, including multiple genuine-price labels per index and randomized larger feasible families. They verify the label injections, exact self-overlap at the top ticket, weighted inequalities, and finite arithmetic of the path and cycle mass bounds. The actual pair no-power conditions are used explicitly; these numerical rails are not claimed as realizable raw graphs. [Receipt](Pass-489-controls.txt).

The new attack replaces a comparison-only gap by an actual physical mass budget: a real J corridor costs quadratically many physical arm vertices in its own length, and the cycle case has no boundary loss. In addition we can remove all long J cycles with a controlled relative number of actual midpoint sites, and force many distinct growing inner raw atoms on any long actual critical rail. The missing step to an absolute ceiling is still to control the remaining large branching and mixed-band geometry or turn that relative mass amplification into a size-independent descent. No unrestricted resolution or new Lean claim is made.
