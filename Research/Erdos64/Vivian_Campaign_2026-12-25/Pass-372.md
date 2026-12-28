# Pass 372 — Fringe masks with dyadic shift hits: a simpler finite closing certificate

28 December 2026 UTC. **Written sufficient upper-cutoff predicate at a separately verified partial-region bound.** This pass extends the numerical closure work of Mabel's latest 7a929b0 to a concrete residual class permitting adjacent holes, while eliminating the adverse case of an unpaired residual combined with arbitrary positive interval packets. The class is closed for all necessary numerical transitions, apart from the already understood single dipole, by direct arithmetic rather than a new universal automaton search. Its coverage by real first-window bodies is **not** established. No value of the required partial-region bound is claimed.

## 1. Input and scope

Mabel's [dependency audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/dependency_audit.md), [automatic closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/automatic_closure.md), [packet closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/packet_closure.md) and [hit closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/hit_closure.md) separate the finite partial-region certificate from a finite-description arithmetic invariant. I checked the following use of the pair/packet argument: on each actual logical circuit, excess of independent sums is additive, and the ordinary remainder can be paid by an interval of excess at least 1-J before the true shift. Balanced circuit covers then bound the logical order without imposing upper prices on exceptional slots. The actual regional certificate is a necessary input. The reference implementation's successful run at a false assumed B is not a proof of this input.

As in [hole cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/hole_cutoff.md), let N be the least one-defect order and every body be actual, simple, 2-connected, dyadic-free, with two bivalent terminals and other sites full, below N. Its charged through menu is X=1+L. Fix the ordinary classification and (integer J, rational positive delta) **before** verifying a partial certificate at these same parameters with integer B>=4. Use Mabel's two ordinary-word properties:

1. An actual slot of only ordinary letters passes at J,delta, with its real join flags.
2. Any nonempty sum of ordinary charged menus contains an interval [u,v] of width at least one, and excess v-2u>=1-J. For an empty sum pay zero.

From this partial certificate the only list needed is Mabel's first all-ordinary window: all nonordinary charged menus of admissible bodies whose immediate children are ordinary. Their true charged maxima are at most

    H=ceil(1+2J(1+1/delta)B).

This list can be obtained by the physical comparison through U(H-1), where U(p)=2*3^(4p^2+1) is the earlier physical price-to-order bound. It is safe to include all nonordinary admissible bodies with charged maximum <=H. At an actual negative one-defect witness stop and verify it. Neither B nor any graph in this list is invented by numerical labels.

## 2. A fringe-and-shift class permitting arbitrary hole patterns

Choose a positive integer g (fixed for the entire certificate), and set

    P0 = 352B+J-1,
    K  = max(ceil((P0+4)/2), J+2B+1),
    T1 = g+J+2B+2,
    T2 = 2B+2.

For each X in the genuine first-window list require some integers 2<=a<=b with b-a>=g, b-2a>=K, and a certified subset V of X in [a,b] having:

* both complete g-wide fringes [a,a+g] and [b-g,b];
* consecutive integer price gaps at most g+1;
* for every integer 0<=t<=T1, a power of two at least four in V+{t,t+1};
* for every integer 0<=t<=T2, a power of two at least four in V+{t,t+2}.

One may always take V=X intersect [a,b] when such a subset exists: inclusion preserves all the required properties, and newly present prices inside the same hull cannot increase its successive gaps. No other price of X is discarded physically. A single additional direct V+1 hit can be tested for a full proof, but it is **not** required for the conditional upper cutoff below.

This is a concrete subclass of the arbitrary hit masks in Mabel's latest construction. The fringes and local windows serve to certify the pair sum; the power-specific shift tests replace the demand that the *whole* set V+{0,1} and V+{0,2} contains a large excess interval. Intermediate holes may be adjacent, provided that the actual shifted-power obligations are met. The constraints refer only to the verified B,J and the supplied fixed g, not to a proposed global logical circumference.

A label for a dipole can use the same V translated by sigma=2. Use sigma=0 for a direct first-window letter. These lower sets have no additional upper-price assumptions, but in the first-window induction below the actual true maxima remain bounded by H+2.

### Pair arithmetic (full hull, not just a tail)

Take two such V sets. The larger-width set has consecutive gaps <=g+1, so adding either full fringe of the smaller-width set gives a complete interval. The two intervals overlap or abut because the larger width dominates the smaller. Hence the sum fills the entire extremal interval. In particular for sigma_i in {0,2} the excess of the sum of two translated lower sets is at least

    2K-4 >= P0.

This filled interval has width at least 2g. Adding every further residual of this class absorbs its entire hull since gaps are <=g+1. The complete excess of k>=2 residuals is at least k(K-2)>=P0. The pair construction applies separately to every independent occurrence of an actual menu. It does not pair two choices from the same occurrence to make a physical cycle.

## 3. Why no residual can coexist with another letter in a rigid opening

Follow Mabel's [pair closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/pair_closure.md) and [automatic closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/automatic_closure.md). In a parent actual opening whose children are either ordinary or labelled residuals, the lower-set pair excess P0, together with the ordinary word property and actual upper bound for ordinary labels, suffices for the signed-cover/partial-region argument: its logical order is at most 2B. This proof uses balanced circuits containing positive even numbers of exceptional occurrences and their true physical sums; no interval requirement on any unpaired residual was used. The partial certificate must have the full marked-star scope, not just an all-passing whole-body conclusion.

Any two different edges of the opened rigid skeleton are on a common simple circuit. Two constituents of the same slot also appear together on a circuit through that slot. If a circuit has at least two residuals, the entire residual sum supplies a full interval of excess at least P0 by Section 2. The other (ordinary) contributions give excess >=1-J, and the true logical translation is at most the number of circuit edges, at most 2B. Thus the full independent cycle menu has a nonnegative excess interval and supplies a real dyadic. This excludes two or more residuals anywhere in the parent, including arbitrary paired interval packets in the terminology of Mabel's latest test.

The remaining case of a single unpaired residual, possibly coexisting with ordinary children, can also be handled without a separate parametric transition search. Suppose there is an ordinary child. Take a circuit using that child and the residual. The true cycle price is an independent sum of the charged letters plus the actual shift

    zeta = |C| - (total identifications on C).

Let there be k>=1 ordinary letters on this circuit. Their aggregate supplies [u,v] with w=v-u>=1 and v-2u>=1-J. Also u>=2k since charged prices are at least two. The one residual supplies V+sigma. Each nonempty slot has at most one more identification than its letter count, hence total identifications are at most k+1+|C|. This gives

    -k-1 <= zeta <= 2B.

There are two cases.

* If w>=g, the ordinary interval immediately fills the entire translated residual hull. With the physical shift its excess is at least
  [
      (K-2)+(1-J)-2Bge0,
  ]
  a dyadic contradiction. No price maximum on the residual was needed.
* If w<g, put t=u+zeta+sigma. It is nonnegative since u>=2k and k>=1. Since u<=w+J-1, it is at most T1. The actual independent cycle choices include V+{t,t+1}, so the shift-hit requirement closes it directly. No fill of other holes in V+{0,1} was needed.

Consequently a residual cannot coexist with **any** other child, ordinary or exceptional. The adverse case from packet closure (arbitrarily many packets plus a large isolated residual minimum) is eliminated for this fringe-and-shift class.

### Sole residual in a rigid skeleton

If it is the only child, let its slot e have endpoints x,y. All other edges are true bare edges. Exactly as in [hole cutoff, single exceptional letter](https://github.com/EvanDashRust/Conjecture-Killers/blob/7a929b00e9541a52b105ee39b0fc4e807027984e/Research/Erdos64/work/astra63/hole_cutoff.md#one-exceptional-letter-and-no-other-child), the graph G-e has a nonbridge chain block and the actual fixed-two-spare theorem supplies two real x-y returns of lengths d,d+r with r in {1,2} and d<=n-1. Take these as two independently available alternatives (not simultaneously). With z the number of actual identifications on the sole letter, 0<=z<=2, the two cycle tests include all prices in

    V+{t,t+r},    t=sigma+1-z+d.

Since d>=1 and n<=2B, we have 0<=t<=T2 (indeed <=2B+2). For r=1 use the larger T1 range, and for r=2 use T2. Either gives a real dyadic. This proof relies on the real complementary two-spare chain, not an arbitrary hypothetical short return.

### Sole residual in a dipole

The remaining alternative must be a true bare edge, and the single body is joined by two ordinary exterior leads. If the input has sigma=0, its parent may have the actual menu

    X^* = {2} union (X+2),

provided the latter alternative misses every required dyadic. Give it the lower label V+2 and retain the assertion that V+2 misses the powers. Its true charged maximum is that of its actual child plus two, hence <=H+2 in the first-window induction. If the input already has sigma=2, the new internal cycle prices would include V+4, while V+2 was known to miss. But the shift test at t=2,r=2 forbids both misses. Thus no second exceptional dipole can occur.

## 4. Conditional cutoff and final closing

Induct on the actual decomposition height of an admissible body. When all immediate children are ordinary, either the parent is ordinary or it is by definition in the first all-ordinary window with true charged maximum at most H. In the latter case assign its tested fringe-and-shift label. If a residual child is present, the previous section excludes all rigid parents, and the only allowed exception is the single dipole with shifted label and true maximum at most H+2. This proves that all actual admissible bodies are ordinary, first-window residuals, or the single dipole type (ordinary classification can take precedence). No hypothetical set is used to replace any body, and no transition involving an unknown larger residual output is needed.

At an actual one-defect minimum in the genuine bivalent branch, deletion of q leaves the real series of these labelled bodies. With ordinary outside leads, the closing price is 1-j plus the sum of their charged menus, where j is the true internal identification count. The same residual pair and single-plus-ordinary arguments apply: the shift is at most one, and for k ordinary terms and one residual its lower bound is 1-k, so the small-width t remains nonnegative and <=T1. Thus no word containing a residual and another body can miss all dyadics. For a sole shifted dipole the closing includes V+3, and V+2 missed as an internal cycle; the t=2,r=1 hit forces V+3 to hit.

A sole direct first-window letter has maximum <=H, so its body order is at most U(H-1). If it admits a missed closing, this actual case is already in the finite first-window comparison. This establishes the conditional cutoff without requiring V+1 to hit on every direct residual. To prove the positive conjecture by this route one additionally tests the genuine charged menus X for a direct hit in X+1; a missed closure of a real admissible body is a genuine witness. One need not require the smaller V itself to supply that particular hit if X supplies it.

For an all-ordinary closing, the passing word property implies either a dyadic or maximum price <=J. In the latter case, if its actual letters have charged maxima m_i, then 1-j+sum m_i<=J and j<=k-1 for k letters, giving sum(m_i-1)<=J-2. The true price-to-order bound and its superadditivity give total body order at most U(H-1). As in Mabel's partial-region argument, the no-bivalent (cubic 3-connected) branch at N is bounded by B by using the all-bare region after deleting one vertex and marking its three neighbors.

Thus on verification of this class for every real first-window exception, with the separately verified partial bound,

    N <= max{ B, 1+U(H-1) }       if N is finite.             (1)

The corresponding unrestricted minimum is at most 2N-1 by the genuine wedge comparison. The final direct and cubic searches could prove the conjecture if the tested cases all close. There has been no successful unrestricted partial-region certificate, and the cutoff is conditional. A failed fringe-and-shift test on a real menu is not by itself a counterexample.

## 5. Efficient exact arithmetic test on a genuine finite menu

The per-menu test needs no quadratic search over the hull endpoints and no pair enumeration across the catalogue.

Divide sorted X into maximal chains separated by consecutive price gaps exceeding g+1. Any eligible hull [a,b] lies inside one such chain. Among its runs of consecutive prices of length at least g+1, choose the smallest start a_0 and largest end b_0. If there is no such run, discard that chain. The hull [a_0,b_0] has its full fringes and gap bound by construction. It contains every eligible hull in this chain, has at least as large excess b-2a, and the lower-set hit obligations are monotone under inclusion. Hence if any eligible hull existed, this extremal one succeeds. There is at most one hull to test per maximal chain.

For a proposed lower set V define the integer shift-hit set on [0,T], T=max(T1+1,T2+2),

    Hit(V) = {t in [0,T] : exists p>=4 dyadic, p-t in V}.

If V has maximal consecutive runs [l_i,u_i], this set is exactly the union of intervals [p-u_i,p-l_i] intersected with [0,T] for dyadics p<=max V+T. Merge these intervals. The shift requirements say that the complement of Hit(V) has no pair {t,t+1} with t<=T1 and no pair {t,t+2} with t<=T2. These are just finite intersections of translated interval unions, so even the shift range can be tested without iterating every integer. The arithmetic can also be written with Mabel's hit-challenge formulas: each challenge is the set of v in the hull with v+t or v+t+r dyadic, for the specified ranges and r=1 or 2.

This is **not** a weakening by dropping the pair test: the uniform fringe and width hypothesis proves it for every pair, including repeated occurrences. The pointwise shift tests are weaker *on those masks* than requiring an interval of large excess in X+{0,1} or X+{0,2}. Other exceptional menus need not have any admissible fringe hull.

## 6. A numerical separation from the old individual excess test

Here is an explicitly synthetic arithmetic example (not a physical body and B is not a verified partial bound). Use B=60, J=137, delta=1/4, g=2, so H=82,201, P0=21,256, K=10,630, T1=261 and T2=122. Let a=12,288, b=35,206, D=16,384. Take V to consist of the prices in [a,b] congruent to 0 or 1 modulo four, with the two full fringes added and the entire interval [D-T1-2,D] added. Its successive gaps are at most three, its hull excess is K, and every required shifted dyadic hit holds at D. It has 11,594 prices, b<=H, and the old individual excess is

    E(V+{0,1}) = -12,282,

far below the older hole cutoff requirement 2B+J+2=259. Its other individual excess E(V+{0,2}) is 10,632. Thus the new test really permits masks rejected by requiring both individually smoothed sets to contain large excess intervals. It is not merely the same test with renamed constants. This kind of mask could occur at arbitrary dyadic scales in the automatic setting, but no realization at this B is claimed. A successful arithmetic test of the synthetic mask is not an empty regional round.

The [standalone control](Pass372Control.js) verifies the extremal hull scan against all sub-hulls of 2,500 finite random menus and the translated hit calculation against 52,295 direct shift tests. It checks 6,000 random complete pair and triple fringe sumsets, the synthetic separating example, and 2,000 small/large ordinary-context arithmetic instances. See [receipt](Pass372Control.json). No external code was run or Lean proof claimed.

Mabel's [latest closure work](https://github.com/EvanDashRust/Conjecture-Killers/commit/7a929b00e9541a52b105ee39b0fc4e807027984e) remains the incoming result; Eastern and Clarence unchanged at the start of this pass. The new arithmetic criterion eliminates many conditional transition cases without a price ceiling on the isolated residual. The decisive unresolved inputs are a **verified partial-region bound at fixed parameters** and real first-window coverage. No numerical sketch of a menu substitutes for either.

**Unrestricted vertex ceiling open.**
