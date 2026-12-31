# Pass 668 — A linear terminal-gap bound for unchanged series classes

31 December 2026 UTC. **A complementary restriction on the unchanged-cut-class front, not an unrestricted vertex ceiling.** Pass 667 eliminated the large-gap alternative for the *through advance* of an actual nested shell. It did not bound a long sequence of changes within one series class. Here we use the actual cyclic quotient of a series class, a new linear-cost interval seed from small differences, and the true ordinary terminal margins. Concurrent Mabel head ce614f08, nested_cost.md, takes Pass 667's arbitrary-degree small-step/ladder classification and obtains a stronger stretched-exponential cost lower bound for *changes* of class. That result is reviewed in §7. Latest Mabel head 87d07584 also gives a width- and degree-free signed-interval lower bound with an explicit stretched-exponential price error: E(A)>=gamma d−C p/2^(2 beta sqrt(log_2 p)) for a true ordinary body. This is a separate newly written result, not independently audited; the small-minimum branch remains. Clarence and Eastern unchanged at initial check (83e99751,55ced8de). The task is still open.

We distinguish the gaps in the **full terminal menus of the physical components of a class**, studied here, from the minimum positive difference in a two-track shell advance E, settled in Pass 667. The latter cannot be substituted for the former.

## 1. The complete quotient of a genuine series class is a cycle

Use the true minimum one-defect H, with N vertices, as in Mabel's terminal_comparison.md. It is connected, simple, bridgeless and 2-connected, with all degrees >=3 except possibly a single bivalent root q. If all degrees are full choose any designated root. For physical edges define the series equivalence class as in Pass 664: e and f are equal or deleting both disconnects H, equivalently every simple cycle using one uses the other.

Take a whole nontrivial class Q of k>=2 edges. Delete all edges in Q and contract each connected component to one vertex (this quotient is only used to locate the shores). A quotient edge cannot be a loop, for if its ends lie in one component, a simple path inside closes a cycle using just that class edge, contradictory for k>=2. The quotient is connected and bridgeless: a bridge there would also be a bridge of H. Any simple quotient cycle lifts to an actual simple cycle of H by selecting within each visited component a path between its two relevant inward tips (a trivial path is permitted when they coincide). Distinct components have disjoint vertices; even a quotient 2-cycle with two parallel edges lifts, since the physical H is simple and the two component passages cannot both be trivial. The lifted cycle uses exactly those Q edges of the quotient cycle, so series equivalence forces it to use **all** Q edges. Therefore the entire connected quotient is a cycle of k edges on k components, allowing the two-edge quotient cycle when k=2. Every original component has exactly two exterior incidences, both Q edges.

Each component is induced, and with at least two vertices its two exterior inward tips are distinct, since otherwise their common vertex cuts off the remaining interior from the rest of H. A singleton component has the two exterior edges only; it must be the unique bivalent q. If a component misses the designated root, it is a proper true two-defect body with two bivalent ports and all other sites full by the smaller one-defect comparison. This does not require cubicity. If q is present and an edge of Q meets it, both its incident edges are in that class (every cycle containing either uses both), hence its component is the singleton q. Otherwise q is internal to its component and both boundary tips have degree at least two within it.

For an ordinary component i let L_i be its complete simple port-path length menu and set X_i=1+L_i, charging one real intercomponent edge to each component around the ring. For the component containing the designated root define X_0 similarly, with X_0={1} if the root is a singleton (zero-length internal passage). It follows physically that

    S = X_0 + X_1 + ... + X_m,      m=k−1,

is the exact menu of actual simple cycles of H using Q (where '+' denotes independent integer sumsets). Every root component route and every ordinary component route can be chosen independently. The connector edges form one actual cyclic order and each component is visited just once. Conversely any cycle that uses Q uses the class once and meets each component in a simple passage, since each component has only two external edges. Thus S contains no power of two of size >=4. No cycles of the quotient itself are tested at nominal unit length.

Any real two-edge shore avoiding the designated root whose boundary pair belongs to Q is a union of consecutive components of this physical ring, missing the root component. Indeed deleting two Q edges leaves two consecutive connected component lists. Consequently a strictly nested run of shores in a fixed series class loses (or gains) at least one entire component at every step. Its number of inclusions is at most k−1. This is a direct reduction of the unchanged-class depth to the size of one genuine ring, not the number of arbitrary virtual edges at a logical atom.

## 2. Charged ordinary margins and the one exceptional root component

For an ordinary X_i write a_i=min X_i,b_i=max X_i. The true terminal comparison gives both parities, and some pair of consecutive *chosen options* at difference one or two (the options need not be adjacent in the ordered menu). The third margin gives b_i−2a_i>=2, using the physical two-bivalent component order<N. Mabel's multiplicative ordinary margin gives an absolute epsilon>0 such that the uncharged maximum b is at least (2+epsilon) times the uncharged minimum a. These are existing written/computer-assisted dependencies (third_margin.md, ordinary_margin.md and terminal_comparison.md); no new unconditional assertion of them is made.

The charging by one preserves a **uniform proportional signed surplus**. Put eta=epsilon/(2+epsilon), delta=eta/2. For charged X,

    max X−2 min X >= eta max X−(1+eta),
    max X−2 min X >=2.

If eta max X>=2(1+eta), the first inequality gives delta max X. Otherwise the second gives delta max X too, since 1+eta<=2. Thus

    b_i−2a_i >= delta b_i,    with 0<delta<1/2.                  (1)

The additively stronger third margin for all small menus is important to the charging; the constant delta is unevaluated.

### The root component only costs one signed edge

Write a_0,b_0 for the extrema of X_0. We claim

    b_0−2a_0 >= −1.                                               (2)

For a singleton this is equality. If H has no defect, the root component is ordinary and the stronger (1) applies. Otherwise in a nontrivial root component q lies internally, not at a boundary tip as established in §1. The two distinct boundary tips have at least two incident edges inside. Every block is on its terminal-to-terminal block chain: a branch off this chain would attach at a cut vertex, with no outside edge other than through the chain, contradicting 2-connectivity of the entire H. Hence port extrema add across nonbridge blocks and bridges, with shared cut vertices charged zero.

Let j be the number of nonbridge blocks, j>=1 because a pure path has leaf ends whereas the actual two boundary tips have degree at least two. If q is an internal site of a nonbridge block, that one block satisfies Mabel's one-spare detour estimate b>=2a (spare_detour.md, order<N); every other block satisfies third margin b>=2a+3 (chain ends of degree at least two and all other original degrees full). At most j−1 bridges join the blocks: terminal blocks are nonbridges, and any two consecutive bridges would put an internal degree-two site at their joint, necessarily q, which in this case is inside the indicated nonbridge block instead. Thus the uncharged total b−2a>=3(j−1)−(j−1)>=0.

If q is not internal to a nonbridge block, every nonbridge block is ordinary (allow chain ends of degree>=2, as in full-threshold comparison); each contributes at least three. At most one place can have consecutive bridges, as their degree-two joint must be q; hence at most j bridges. The same uncharged surplus is at least 3j−j>=0. Charging one connector subtracts exactly one from this signed surplus, giving (2). This is a check of the exceptional component of a whole real ring, not an assumption that its three-defect menu has the ordinary multiplicative margin.

## 3. A consecutive interval of width G needs only G+1 small-gap menus

For a finite nonempty integer set X define g(X) as its largest gap between successive sorted elements, and g(X)=0 for a singleton. Suppose G>=1 is an integer and we have q=G+1 independent ordinary menus whose gaps are all <=G. Translate lengths as required, but measure the final lower endpoint in the original charged units.

Reserve one menu. For each of the other G menus choose a pair differing by one or two, by the true terminal comparison. If one pair has difference one, take it first. The two-point interval of width one, added to any selected pair of difference one or two, remains a full interval and its width increases by that difference (because translates at a shift at most two overlap or meet adjacently). Continuing over the G pairs gives a consecutive interval of width at least G. Fix any one price in the reserved menu.

If all G pairs have difference two, their sums give every even increment from 0 through 2G relative to their sum of chosen minima. The reserved menu has both parities and there is an adjacent odd gap d_odd<=G in its ordered list (otherwise every adjacent difference would be even). Add just that pair. The resulting two interleaved progressions contain every integer in the whole interval [d_odd,2G] above the common baseline. Its width is at least G. This works even if the original ranges are huge: it uses the largest consecutive gap, not the maximum price or physical size.

Thus q menus provide a full interval [l,u] with width at least G and u<=the sum of their maxima. Its signed surplus u−2l is at least minus that sum (since u>=l). If another menu X has largest gap <=u−l+1, adding the whole menu preserves a full interval

    [l+min X, u+max X],

because each adjacent pair of translated intervals overlaps or meets. The signed surplus changes by precisely max X−2 min X. Width is nondecreasing. Singleton additions obey the same rule, with gap zero.

This is a lossless use of actual independent physical choices, not treating density of a single set as a consecutive interval. It sharpens the quadratic in maximum/number-of-types cost of older seed rules for a ring, by exploiting existing genuine unit/two-step and parity comparisons. Crucially its seed count is governed by **actual largest consecutive gap**, not by the greatest price.

## 4. Linear class bound in terms of the worst actual terminal gap

Let

    G_* = max g(X_i) over i=0,...,m,
    B = sum_{i=1}^m b_i.

Here G_*>=1, since the class has at least one ordinary nonconstant menu. Put q=G_*+1. Suppose

    m >= 2(1+delta) q / delta.                                    (3)

Choose the q ordinary menus of smallest maxima b_i, with total maximum cost B_seed<=q B/m. Form the seed interval by §3. Append every other ordinary menu, whose maximum adjacent gap is <=G_* and thus always covered by the interval width. By (1), the resulting interval has signed surplus at least

    −B_seed + delta(B−B_seed)
       = delta B−(1+delta)B_seed
       >= delta B/2.

Append the root menu by the same overlap rule, regardless of parity or exactness of that menu; (2) loses at most one. The final interval [l,u] lies in the actual full ring cycle menu S and satisfies u−2l>=delta B/2−1>=0 under (3), since each ordinary charged maximum is at least two. Also l>=4, as m in (3) is already large. Any integer interval [l,u] with u>=2l and l>=4 contains a dyadic power (take the first power of two at least l). Contradiction.

Consequently every genuine nontrivial series class satisfies

    |Q| = m+1 <= ceil(2(1+delta)(G_*+1)/delta).                   (4)

The bound is linear in the greatest actual gap among the terminal length sets of its physical components. Its constant depends on the written/computer-assisted ordinary margin; we do not claim a evaluated absolute class-size cutoff. This applies even if one component has the sole original defect and arbitrary higher degrees are present. In particular the total number of successive unchanged-class inclusions is at most O(G_*+1), irrespective of component sizes or their largest absolute path prices. This is new control of the class *not changing*, which neither Pass 667 nor Mabel's recent changed-class estimates bounded. The case G_* small but maximum physical price very large is where (4) is stronger than a max-price bound. It does not claim that a uniform unconditional G_* bound has been established.

## 5. Stronger selective absorption: high-gap components must pay the entire small-gap bank

The following more flexible consequence avoids taking the maximum gap over every component. For an integer cutoff G>=1 let ℓ count the ordinary components with g(X_i)<=G, and B_good be the sum of their maxima. Assume ℓ satisfies (3) with G in place of G_*.

Choose the G+1 cheapest good menus for the seed, and append all other good menus. Now greedily append *any* remaining ordinary or root menu whose gap is at most the current interval width plus one. That may include many components with gaps greater than the starting cutoff. Stop when none qualifies. Let B_abs be the sum of maxima of all ordinary menus absorbed (including the initial good bank), and [l,u] the surviving interval. Its signed margin is at least

    u−2l >= delta B_abs−(1+delta)B_seed−1
           >= delta B_abs/2−1,                                  (5)

where the possible exceptional component loses at most one. Moreover every absorbed ordinary menu outside the seed contributes width b_i−a_i>=b_i/2, while B_seed<=delta B_good/[2(1+delta)]<=B_abs/2. Hence

    u−l >= B_abs/4.                                               (6)

Let R_min be the sum of minima of all remaining menus, including the root if unabsorbed. There must be a remaining menu; otherwise (5) and the large bank would force a dyadic. Fix each unabsorbed price at its minimum. By the true full ring identity this gives every integer in [l+R_min,u+R_min]. Since that interval has no dyadic and its lower endpoint is at least four, its upper endpoint must be strictly less than twice its lower endpoint. Consequently

    R_min > u−2l >= delta B_abs/2−1.                              (7)

By termination every remaining component's largest gap is strictly greater than u−l+1>=B_abs/4+1. Equations (6)–(7) yield two restrictions simultaneously:

* A class with at least a linear number of G-small-gap **ordinary** components cannot have its largest gap merely a little above G. It has a remaining component with gap exceeding a constant fraction of the **entire absorbed maximum travel** (which is at least B_good).
* Such huge-gap leftovers must collectively carry comparable actual minimum passage cost, not just a large physical order inaccessible to the terminal routes.

This holds for any threshold, not only a maximum over all components. If an application provides g(X_i)<=epsilon_0 b_i for a large-price family, any unabsorbed member of that family has b_i>B_abs/(4 epsilon_0). Thus an almost full-mesh family cannot sustain many inexpensive pieces without an actual well-separated large price scale. This is a genuine selective-absorption obstruction for the unchanged-class ring. It also handles a singleton root (absorbed immediately) or a root menu with a particularly large internal gap. No global small relative-gap premise is assumed in (4)–(7).

## 6. Consequence for actual nested cuts, conditional on physical menu gaps

Retain an arbitrary nested chain of actual two-edge shores avoiding the designated root. Partition into maximal consecutive runs of the same series class. Inside any one such run, by §1 it takes at most O(G_*+1) strict inclusions, where G_* refers to that class's ring components. Between classes use the Pass 667 step/ladder dichotomy. Thus if J bounds all the actual ring component terminal gaps encountered along a chain, its total number of strict inclusions is at most O((J+1)(h+1)), where h is the number of changes of class (even repeated distinct classes pose no problem).

Mabel's newly improved bound for h is reviewed below. Combining it with (4) means that even unchanged-class nesting would be sparse relative to actual travel under a sufficiently strong additional global terminal-gap estimate. For example if J is a fixed constant then the entire nested chain has the same stretched-exponent sparsity up to constant factors. This is **conditional**, not a proof of a uniform terminal gap, and does not itself force a bounded number of vertices. It identifies precisely where a future physical mesh estimate must act: consecutive gaps of genuine component terminal menus including the exceptional root-containing component, not merely logical gap or a small positive difference of a through advance.

## 7. Mabel's strengthened changed-class cost and a physical-path corollary

At ce614f08 Mabel used the arbitrary-degree cut alignment and d<=2 step from Pass 667 to improve the changed-class nesting penalty. On h actual changes, let L be the sum of reference through totals, B the sum of chosen cross prices in active shells, and V the sum of indicated unit or power rung prices in inactive ordinary columns, with C=L+B+V. Her written nested_cost.md proves

    h << C 2^(−c sqrt(log_2(2+C)))     for any fixed c < sqrt(2 log_2 3)/2,

and C<=2W by physical support. The key scalar rank argument uses same-parity real cap prices at retained positions P_i, with independent intermediate d=1/2 increments. Positions shifted by rank i/2 admit near-dyadic exclusion windows proportional to the intervening rank. Adaptive subdivision with q coarse bins and R_j children, discarding last 32t survivors per coarse bin, forces at most ceil(q/3) bins at each child index (difference one or two coarse bins gives a dyadic near the tested center). The occupied length shrinks by beta=ceil(q/3)/q. In the displayed constants of that argument the discarded count is at most m/(32J) per level, original rank separation at least 32t gives a window v/8, and stopping child size b+1 yields the product test. The reciprocal comparison then gives r_a<=C 2^(−(sqrt(2 log_2 3)−o(1))sqrt(log_2 C)) for active count r_a; the aligned inactive bound gives the halved coefficient for h. The audited steps are consistent with the real cap cycle and even-step arithmetic from Pass 665. This is Mabel's result, not an independent reproof here; no new end-to-end verification is claimed.

A useful direct physical interpretation of C: let ell be the longest simple path length anywhere in H. The reference two-track choices across all h shells followed by any inner terminal passage join into one actual outer-terminal path, with length >=L. There is also *one single simple zigzag path* from an outer port to an inner port traversing every chosen active cross and every ordinary rung in the inactive stretches. In each active shell follow the current rail prefix, cross once at its chosen private transverse path, and follow the opposite suffix. In an ordinary ladder cross at every column and use the next real unit rail edge, exchanging sides each time. Shells have disjoint interiors, the chosen cross interiors miss both tracks, and at each interface this walk occupies one actual port and proceeds into the next shell, never reentering the previous one. Hence it is simple and has length at least B+V. It follows that

    C <= 2 ell.

Thus the changed-depth bound also holds with ell instead of total volume W, for example when huge off-track mass contributes no extra actual travel. This is a bound on changes in terms of maximal physical path cost, not on that maximal cost itself. Together with (4) it gives a complete conditional separation of the two kinds of cut-depth charge: changed classes pay stretched-exponential travel and unchanged classes pay actual terminal gap. The remaining global question is how to bound the large physical terminal gaps and travel independently of N.

## 8. Independent finite controls

The hosted self-authored JS control generates 80 explicit bridgeless graph fixtures, including 27 with a designated bivalent vertex and 29 with a high-degree vertex (using real port identifications). They are not assumed dyadic-free. It finds 235 nontrivial series classes with 636 quotient components, verifies 235 exact full cycle-menu equalities by enumerating physical paths through a representative class edge, checks 713 rooted shores and 1,319 strict nested same-class pairs. It observes 27 singleton-root and 49 nontrivial root-containing defect components. These validate the series-class quotient and root-portion organization independently of the written margin assumptions.

The arithmetic control verifies 574 seed intervals by direct sumsets, including the all-difference-two case with the odd-gap reserve; 20 full synthetic ring interval and power tests with an illustrative fixed delta=0.2 and root signed loss one; 100 adaptive absorption simulations (50 with a surviving large-gap outlier); and 70,000 conversions of the uncharged multiplicative plus additive margin to the charged proportional margin. The synthetic menus are not claimed realizable as a dyadic-free true minimum. The tests check exact arithmetic and structural interface identities only; the proof uses the previously stated written/computer-assisted terminal and spare detour comparisons. No repo scripts executed and no Lean proof claimed.
