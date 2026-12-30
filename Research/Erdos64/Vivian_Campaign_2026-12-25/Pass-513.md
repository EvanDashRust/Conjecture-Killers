# Pass 513 — Actual descent of the expensive obstruction into private raw interval failures

30 December 2026 UTC. Follow [Pass 512](Pass-512.md). The previous large-surplus ball argument charges a positive arm either to exponentially many core sites, genuine missing stars, or larger maximum prices. Here the dirty alternative is substantially more specific. A nearby ordinary restorer necessarily has a **large negative signed interval surplus**. We track that negative deficit through its actual serial bodies, without assuming that the physically larger bodies already satisfy a weak interval. It must be held by genuine smaller ordinary bodies that themselves fail the raw V interval test. These bodies have arbitrarily large fixed maximum-to-minimum ratio separation, and their **true minimum** passage prices, not just their maxima or orders, pay a quadratic bill. This supplies a physical descent premise for the remaining uncontrolled-restorer escape. It does not yet exclude all such inner raw failures or give an unrestricted ceiling.

## 1. A signed transfer into actual raw failures

Fix the actual ordinary-slot geometry of [Pass 512 §1](Pass-512.md#1-actual-ordinary-geometry-and-the-signed-lower-bound), retaining the entire selected private support and its real terminals. More generally let an actual full route use a series of k independent ordinary raw bodies:

    A = u + A_1 + ... + A_k,
    0 <= u <= k+B,     B >= 0,

where u counts ordinary joins and leads (or actual intervening bare edges of that route), and no price of an identification has been counted as one. For a full private restorer B=1 suffices. The raw menus A_r belong to genuine ordinary bodies below the one-defect minimum N. Put

    a_r = min A_r,   b_r = max A_r,
    E_r = max{v-2l : [l,v] subset A_r is a full integer interval},
    Delta_r = max(0,1-E_r).

Thus Delta_r>0 is precisely failure of the raw V predicate used in [Pass 484](Pass-484.md): there is no genuine full integer interval [l,2l+1] in that raw body's menu. Since the singleton a_r is always allowed, E_r>=-a_r, and Delta_r<=1+a_r<=2a_r. This is a bound on a true minimum route cost, not just the diameter of a numerical menu.

Retain the same three inherited inputs as Pass 453, explicitly:
* the unit step and charged raw margin b_r-2a_r>=1+gamma b_r for an absolute gamma>0, from [Mabel's bounded-ratio argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/bounded_ratio_surplus.md#3-absorbing-every-remaining-jump);
* at each fixed finite R>=1, every ordinary body of sufficiently large maximum b_r with b_r<=R a_r has E_r>=c a_r, for an absolute c>0, from that same written theorem;
* the independent genuine raw sum interval of [route_trim.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss). For any finite bank of raw menus of maxima at most J, its sum has an interval whose total endpoint loss from its hull is at most
     
      H(J)=2^38 J (1+ceil(log_2(J+1))).

The last statement is used for one independently substitutable bank at a time, not for a bank of paths sharing interiors. Its constants and the fixed-ratio threshold retain their existing dependencies. No weak V or W interval on the individual arbitrary large omitted terms is assumed.

Choose J at least the fixed-ratio threshold for R, and also J>=2R/c. Partition the actual raw list into disjoint groups:

    S: b_r <= J;
    G: b_r > J and b_r <= R a_r;
    H: b_r > J and b_r > R a_r.

Activate the entire S group using the sum interval. If its total endpoint loss is at most H(J), its interval excess is at least sum_S(b_r-2a_r)-2H(J), hence after charging one possible unit per term it is at least gamma sum_S b_r-2H(J). The empty group has cost and loss zero. On each G term use its individual guaranteed interval. It pays its one unit with remaining excess at least (c/2)a_r, since a_r>J/R>=2/c. On each H term **use its best actual interval**, rather than fixing it to the true minimum. After one unit its excess is at least -Delta_r, whether positive or negative.

The sum of these intervals is a genuine interval on the whole actual route A; adding a fixed unit edge reduces excess by one. Put g=min(gamma,c/2)>0. Paying the at most B additional units gives the exact raw-deficit transfer

    E(A) >= g sum_(r outside H) a_r
                  - B - 2H(J) - sum_(r in H) Delta_r.         (1)

There is a complementary minimum-price restriction by using the singleton a_r in H instead of its best interval:

    E(A) >= g sum_(r outside H) a_r
                  - B - 2H(J) - 2 sum_(r in H) a_r.           (2)

The first inequality is the new part: only actual high-price, high-ratio, **V-failing** raw bodies can discharge the unknown signed loss. Large raw terms which satisfy V contribute no negative credit in (1); they need not supply positive excess proportional to their huge maxima. Neither (1) nor (2) requires counting the number of such large terms. This avoids replacing their whole menu by an invented interval.

### A quantitative lower bound on the real raw failure bank

Let E(A)=-h<0. Suppose h>=s and choose

    L(s)=1+ceil(log_2(s+1)),
    J_s=floor(s/(2^42 L(s))).

Take s sufficiently large (depending on fixed R and B) that J_s>=max(1,2R/c,the fixed-ratio threshold) and B+2H(J_s)<=s/4. These conditions hold eventually: H(J_s)<=s/16 by J_s<=s and its explicit denominator. No value of the fixed-ratio threshold is asserted.

Use J=J_s throughout. Equation (1) gives

    sum_(r in H) Delta_r >= 3h/4 + g sum_(r outside H) a_r.    (3)

Let D be the genuine raw body occurrences in H whose Delta_r is positive. The same sum over D is the left side of (3); by Delta_r<=2a_r,

    sum_(r in D) a_r >= 3h/8.                                (4)

Every occurrence in D is an actual ordinary V failure with b_r>J_s and b_r>R a_r. In particular, this is a restriction to actual ordinary bodies strictly below the ambient minimum and a charge to their **true minimum prices**. A single raw body with zero added leads may be the entire original restorer, so this first change of class need not strictly reduce the restorer's own order. Strict descent applies when subsequently expanding that ordinary body in its proper physical derivation (§4). The charge is not paid by making artificial copies of a donor. For a single full arm with a fixed bound on the minima of these bodies, (4) forces a linear number of separate raw failures as h grows.

There is also a bound on the minimum-price mass of the entire high-ratio raw tail, which does not ignore minimum mass carried by bodies that already pass V. Write d=min A. Since d=u+sum_r a_r<=B+2 sum_r a_r, (2) gives

    (2+g) sum_(r in H) a_r
        >= h + g(d-B)/2 - B - 2H(J).
 
In the threshold regime above the right side is at least 3h/4+g(d-B)/2. Thus the high-ratio tail as a whole carries a fixed fraction of the whole minimum price when d grows; among that tail (4) identifies the specifically failed raw occurrences paying the negative surplus. Do not conflate the two subsets.

## 2. Negative-surplus isolation in the actual physical bipartite core

Use the real physical setting of Pass 512, including an actual common restoration apex v, bipartite physical core F of order n, and original exceptional sites Z of order z (including its poles). The sum and distance statements concern actual unit-length paths. All ordinary restorers retained at the original marks are full, distinct private supports, except for their common v. Write E_i for the signed excess of the whole selected restorer at mark i.

By the pair-cycle lemma of Pass 495,

    dist_F(i,j) >= E_i+E_j+3                                (5)

for every pair of distinct marks. It follows that if E_i=w_i>0 and a different ordinary mark j is inside the ball of physical radius r_i=floor(w_i/4), then

    -E_j >= w_i-r_i+3 >= 3 w_i/4.                           (6)

In particular its own signed excess is **strictly negative**, it has true minimum d_j>=-E_j, and it is not an adjustable mark with a small positive excess. This holds regardless of its maximum price. Equations (1)–(4) now apply inside that genuine private restorer.

The balls B_{r_i}(i) of any bank of selected positive marks are disjoint by (5). Assume the bank contains at least two marks. Each center then has a geodesic to another mark outside its own ball, so every radius layer through r_i is nonempty. As in Pass 512, the written [physical bipartite volume theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/physical_three.md#minimum-and-odd-cycles) gives an absolute integer C>=2 (unevaluated): unless the global one-defect minimum is already in the bounded witness range, every induced physical F-subgraph has order at most C times its number of sites of degree less than three.

Count b_i, the original exceptional sites plus other ordinary marks in the ball. The center is the one extra degree exception. With lambda=2C/(2C-1), the layer argument of Pass 512 gives

    |B_{r_i}(i)| >= lambda^max(0,r_i-2C(b_i+1)).             (7)

Take the bank to contain only w_i>=T, with T sufficiently large that T>=64C, r_i>=8C and the raw-transfer threshold of §1 holds for s_i=floor(w_i/2) with B=1. If the ball is clean, i.e. b_i+1<=r_i/(4C), it pays exponentially in w_i as in Pass 512:

    sum_clean w_i <= A n exp(-kappa T),
    kappa=log(lambda)/32,   A=lambda/kappa.                 (8)

For any other ball, b_i>=w_i/(64C). If at least half its bad labels belong to Z, it pays w_i<=128C z_i, where z_i is their number in that ball. Summing gives at most 128C z, not a bill proportional to the whole restoration support.

The remaining dirty balls have at least w_i/(128C) **distinct actual negative-surplus ordinary restoring marks** j in their own balls. By (6) each has h_j=-E_j>=w_i/2>=s_i. Apply the raw-transfer theorem to each such arm with the **same** cutoff J_{s_i} and the same fixed R. All the selected raw occurrences are private across different restorers and balls, except that neighboring raw blocks in the same arm can share their named ports. The interiors after deleting the two raw ports are disjoint. Equations (3),(4) imply, for the resulting bank D_i of genuine raw V failures,

    sum_(r in D_i) a_r >= w_i^2/(1024C),
    sum_(r in D_i) Delta_r >= w_i^2/(1024C).                (9)

For the first inequality each charged j contributes at least 3h_j/8>=w_i/8, and there are at least w_i/(128C) such j; the deficit inequality is stronger but we use the same conservative constant. All these occurrences have actual maximum b_r>J_{s_i} and actual ratio b_r/a_r>R, as well as Delta_r>0. This sharpens the earlier quadratic **maximum** price bill into a quadratic **minimum** price and raw-V-deficit bill at a genuine smaller physical scale. The failed raw bodies are present inside the original restorations, not inferred from an arithmetic-only nonrealizable price list.

For example, the actual open interiors of these bodies contain at least sum_(r in D_i)(b_r-1) distinct physical sites. Since b_r>=2 and b_r>R a_r, this order is at least R w_i^2/(2048C). As R can be any fixed factor chosen in advance, at growing w_i this can be made an arbitrarily large fixed quadratic coefficient. The eventual threshold grows with R; there is no uniform simultaneous cutoff for every R.

## 3. A new growing-minimum descent alternative, or a nearly cubic physical bill

The preceding conclusion is not simply a dominant maximum-price term. It also narrows how the minimum bill can be hidden inside the private raw failures.

For any prescribed real 0<=alpha<1, use B_i=max(1,floor(w_i^alpha)). Split D_i according as a_r<=B_i or a_r>B_i. Either the latter subbank carries at least half the minimum bill in (9), or the former does. In the first case there is a bank of actual raw V failures strictly below N with **growing true minima** when alpha>0, all at the arbitrarily high fixed ratio, and their minimum mass is at least w_i^2/(2048C). In particular their large maxima cannot be explained wholly by a few tiny-minimum transits at the edge of the raw menu.

In the second case there are at least w_i^2/(2048C B_i) distinct raw bodies with a_r<=B_i. Each has true maximum >J_{s_i}, so its open interior has at least J_{s_i} actual sites. These sites are private. Thus the charged original physical volume is at least

    J_{s_i} w_i^2/(2048C B_i)
          = Omega_C( w_i^(3-alpha)/log(2w_i) )              (10)

as w_i grows. For bounded raw minima (alpha=0, or any fixed B_i>=1 in their place) this is an almost cubic physical bill, improving the quadratic estimate when that alternative persists. Neither alternative uses a lower bound on the number of paths in a huge body or an assumed additive interval of a raw failure. Both use only its actual largest passage's required vertices and the transferred minimum mass.

These alternatives sum over different dirty balls without sharing any open raw interior. The different witness paths need not be simultaneously used in a cycle; their private underlying body supports are what is counted here.

### An aggregate form

Let D(T) consist of all actual raw V failures in the selected ordinary restorers with b_r> a common cutoff J depending only on T/2 as in §1 and b_r>R a_r. To avoid the harmless step changes of the integer logarithm, choose any J with

    J <= J_{floor(w_i/2)} for every w_i>=T,

and J=Omega(T/log(2T)). Indeed write s_0=floor(T/2). For s>=s_0 choose k>=0 with 2^k s_0<=s<2^(k+1)s_0. Then L(s)<=L(s_0)+k+1 and s/L(s)>=s_0/(L(s_0)+1), since 2^k(L(s_0)+1)>=L(s_0)+k+1. Half the floor expression J_{s_0}, rounded down, is therefore a valid common cutoff for T large. The bad raw bank of each dirty ball is contained in D(T). Distinct balls charge disjoint occurrences. Consequently

    sum_(all selected i) w_i
       <= A n exp(-kappa T) + 128C z
                     + (1024C/T) sum_(r in D(T)) Delta_r.     (11)

Indeed w_i<=w_i^2/T on the selected bank, and (9) bounds the quadratic bill by the raw deficits. One may replace the raw deficit sum by the sum of true minima using the separate minimum inequality of (9) with the same constant. Empty banks are vacuous; for a singleton bank the ball-growth argument itself is not asserted. The maximum-price bound P of Pass 512 is absent from (11). This is now a direct route from a dirty positive-surplus bank to actual raw V failures instead of an unspecified bank of very large restorations.

Separately, if all raw V failures in a family of ordinary chains are known to have bounded maximum b_r<=J0, (1) with J>=J0 gives E(A)>=-B-2H(J) uniformly in their true sizes. The pair-cycle law then lets every large positive-surplus mark in the bipartite core use a ball free of every other ordinary mark up to radius E_i-B-2H(J), retaining only the original exceptions, with the same clean-ball growth whenever a second mark exists. This is a conditional consequence of a bound on raw failures alone, not a bound on all raw bodies.

## 4. The same deficit ledger inside genuine ordinary derivations

The transfer also applies at the next level of actual ordinary-body decomposition in [general_pole_geometry.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition). For any simple terminal route in a real opened atom, choose its complete actual slot list and expand each used slot into its genuine raw children. If the logical route uses ell slots (including the bare ones), the real unit cost is at most k+ell. The route menu is a subset of the parent's whole actual through menu. Equation (1), with B=ell, therefore bounds the parent's charged V deficit whenever E_parent<=0:

    Delta_parent <= 1+ell+2H(J)
                   + sum_(large high-ratio failed children) Delta_child
                   - g sum_(other chosen children) a_child.   (12)

This one-step descent holds for **each chosen genuine terminal route**, not for a combination of incompatible branches. The smaller failed children genuinely occur in that route's expansion. The same formula can be iterated on selected failed bodies because child order strictly decreases; at each frontier the distinct private raw interiors remain disjoint. A deficit can escape by the logical route overhead, the fixed sum-interval loss, or real failed descendants. This does not supply a universal cap on the route overhead, the depth, or the total number of descendant occurrences; treating the finite descent as an absolute bound would be circular. The point is that one can now follow the negative charge into actual raw failing atoms rather than only monitoring the maxima of the original hanging sides.

## 5. Actual inner cycles, with both terminal sites omitted

There is a further important transfer exactly along the next lane proposed in Mabel's new [ViseRestart30](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/ViseRestart30.md): these raw failures supply **real cycles missing both of their own terminal sites**. This step invokes [terminal_omission.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/terminal_omission.md), not a conclusion based on their large path lengths alone.

For each actual raw ordinary body with maximum b and E_raw<=0, let c0 be the circumference of the graph left by deleting its two actual ports, zero if that graph is acyclic. In the terminal-omission theorem both terminals have exactly two incidences, all other vertices are full, and the body is below N. The theorem licenses a genuine terminal interval with

    E_raw >= c b - C' G log(2G),
    G=max(4,c0+1),

for absolute c,C'>0. Therefore c b<=C'G log(2G) on our selected raw V failures. For b sufficiently large this implies c0>=a0 b/log(2b) for an absolute a0>0: if G>b the conclusion is immediate for large b; otherwise log(2G)<=log(2b), and the subtraction of one in c0 can be absorbed. In particular there is a simple actual cycle of that length entirely in the **open raw interior**. An ordinary body merely having a long terminal path would not imply this port-avoiding conclusion without the signed-failure hypothesis.

Fix a dirty ball i. Each raw occurrence in D_i has b_r>J_{s_i}, so, for the threshold regime, its actual internal cycle has length at least a1 w_i/log^2(2w_i). Every such cycle is disjoint from all other selected cycles, even when their raw bodies shared a port. Each is in the original genuine restoration, missing the original apex as well as F and the neighboring raw port contacts. We can choose one cycle in each body independently; no same-vertex crossing or artificial ring is used. There are at least w_i/(128C) such cycles since every charged restoring mark contributes at least one raw V failure.

The full minimum bill gives a stronger aggregate length estimate. Write Q_i=sum_(r in D_i) b_r. Then Q_i>=R w_i^2/(1024C). For Q_i large,

    sum_(r in D_i) b_r/log(2b_r) >= Q_i/log(2Q_i),

because each denominator is at most log(2Q_i). The function on the right is increasing once its argument is large. Thus the disjoint cycle mass in this ball is at least

    a0 (R w_i^2/(1024C))/log(2R w_i^2/(1024C)),

up to the common eventual threshold. This involves no cap on the largest raw price, even if one body carries nearly all the bill. In the small-minimum branch of (10) the number of such disjoint cycles is at least w_i^2/(2048C B_i), and their total actual length is

    Omega_C( w_i^(3-alpha)/log^2(2w_i) ).

The cycles are genuine, disjoint, and avoid both raw interfaces. This matters for exchanging or extending an actual longest-cycle packing. For example, if the selected raw open interiors lie outside a packing maximal under adding a disjoint cycle of length at least L, none can supply a cycle of length at least L. The dirty alternative at scales w/log^2(2w) sufficiently above L is then impossible there. That is a **conditional exterior-support consequence**: one must separately verify disjointness from the old chosen rims, and must not apply a maximum-number optimizer to an objective that requires length larger than the supplied cycle. We do not claim that the arbitrary core comparisons have that exterior support or that their lower-level bodies themselves have bipartite return cores.

### Concurrent new work of Mabel

Mabel's [commit f5d9828](https://github.com/EvanDashRust/Conjecture-Killers/commit/f5d9828dd2ca1604a60175228278c0c4392c3213) arrived during this pass. Its [enclosed prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/enclosed_prices.md) supplies near-linear pricing of the actual genuine-defect ring, with every terminal-route price O(r+zeta+Rbar L), and the summed true root maxima O(Rbar L+M L^3), where M is maximum opened logical circumference, L=ceil(log_2(2M)), and Rbar=max(3,R) in **Mabel's separate pricing notation**. Consequently the physical circumference is O(M L^C) and the claimed genuine-defect order conversion is conditional on the ceiling for M. The no-defect cubic case is separate. These are compatible with the actual descendant/cycle restriction above; they do not license recursively assuming the same bipartite core.

I separately audited the two principal unit budgets of her ring expansion: after expanding selected routes of at most U slots, T<=2+(U+1)|S| and sum_S b_i<=2A+U|S|, so selecting b_i>C2 U yields T<=2+4A/(C2-1). The gap absorption may use whole outside menus once the one actual activated interval has width at least their maximum gap. This is an arithmetic and scope check, not a new replay of the earlier price theorem.

The [two-defect circumference 40 row](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/paid_extended.md) is also reported closed by Mabel. I independently checked the archived ledger's 34 nonpower circumference rows through 40 (2,169,586,360 calls; all child-count identities), and all 149 progress records for the 40 search: final 49,745,899 issued and completed, 744,695,078 worker calls plus the root. That verifies recorded arithmetic and termination balances only; I have not rerun the full search. It is a separate lower screen in the at-most-two-bivalent class, not an unrestricted upper ceiling.

## Verification

[Controls](Pass-513-controls.js) · [Receipt](Pass-513-controls.txt). The synthetic chain checks enumerate full integer sumsets, individual and grouped interval excesses, exact endpoint losses and the two signed transfers. The large-integer tests exercise the cutoff at broad exponent ranges. Separate metric and raw-label fixtures check the disjoint dirty-ball, private-minimum, deficit and volume bookkeeping. They do not assert that these abstract menus or graphs are realizable dyadic-free ordinary bodies, nor verify the inherited bounded-ratio or physical-volume or terminal-omission proofs in Lean.

This gives a direct physical next target: use the true port-avoiding cycles in a packing exchange, or close a growing-minimum high-ratio raw V-failure bank by its actual lower-level atom decomposition. The small-minimum alternative pays nearly cubic disjoint cycle mass. The unrestricted one-defect vertex ceiling is still open; no final proof or counterexample is claimed.
