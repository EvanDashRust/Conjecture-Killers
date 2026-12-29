# Pass 481 — Two-stage switch activation, post-ticket repair, and one-sided nests

29 December 2026 UTC. This sharpens the gain activation of [Pass 480](Pass-480.md), and applies the exact SP structure of [Pass 479](Pass-479.md) to the zero-flank case left out of its switch bank. Mabel's current source head remains [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63). No raw V/W interval assumption is used. There are three independent improvements, not a completed transfer of the entire one-apex theorem.

## 1. A stronger generic activation threshold

Take distinct increasing optional positive integer gains g_1,...,g_k at most H, on disjoint physical switching sections as in Pass 480. Define

    n = ceil(1000 H^(2/3)),     G = ceil(48 H/n).

If n<=k, their actual ordinary gain sum contains an arithmetic progression of step d_*<=G with total endpoint loss at most (2n+2G)H. The exponent 2/3 improves the 6/7 of Pass 480. The proof uses *all* residue runs and two successive expansions instead of selecting just the longest single run. The step is still not asserted to equal one or two.

If gain gaps are at most W (integer W>=1), an alternative is

    G=W,
    n=ceil(1000 max(W², sqrt(W H), W H^(1/3))).

Use it if n<=k. In the usual meaningful range W<=H^(1/3), this is O(sqrt(W H)), improving the W-dependence of the bounded-gap version as well.

### Initial grid

Divide the first n gains into three consecutive chunks of sizes as equal as possible; each has size at least n/4 (n is already large under the hypothesis). In the first chunk choose consecutive disjoint pairs. There are at least n/12 pairs and their summed gap is at most H. At most H/G <= n/48 pairs have gap above G. In the bounded-gap case all gaps are <=G. Choose a common positive gap d<=G with r>=n/(24G) disjoint pairs. Taking exactly one gain from each gives an actual progression of step d with width

    W_0 = r d >= n d/(24G).

Unused first-chunk entries are set to zero for this construction.

### Expand with all the next chunk, not just one residue class

Suppose the current grid has width W_i>=W_0 and step d. In a fresh chunk of m>=n/4 gains, split by residue modulo d, then split each residue list at consecutive gaps above W_i. Let ell_j be the nonempty run sizes, J their number. With no gap bound, J<=d+dH/W_i. In the bounded-gap case the range of the entire initial n gains is at most nG, so J<=d+d nG/W_i.

Within each run choose exactly floor(ell_j/2) entries, moving the index tuple from the earliest to latest by unit increases of one index. All these sums have a fixed residue modulo d; each step raises the sum by a multiple of d at most W_i. Translate the already activated grid by each actual sum, obtaining a progression of width increased by at least d floor(ell_j²/4). Then add the next entire run in exactly the same way. This is ordinary addition on disjoint sets of gains; the already used grid is a sumset, not a reused physical switch. Its width never decreases. Across all runs the total increase is at least

    d sum_j floor(ell_j²/4)
      >= d (m²/J - J)/4
      >= d m²/(8J)       if J <= m/2.                (1)

Here Cauchy--Schwarz gives sum ell_j²>=m²/J. The initial bound on J is at most 25 G H/n <=1225 H²/n² in the general version, because G<=49H/n; since n>=1000 H^(2/3) this is <=m/2. In the bounded-gap version the bound is 25G² and n>=1000G². The condition remains true at the second expansion when the current width increases.

For the two successive new chunks we get, from (1),

    W_(i+1) >= (n²/(256H)) min(W_i,H)                (2)
    (general version)

or

    W_(i+1) >= (n/(256G)) min(W_i,nG)                (3)
    (bounded-gap version).

These are conservative replacement lower bounds on the new width (we in fact retain the old width and add). For example d/J>=1/(1+H/W_i), m>=n/4 gives (2).

### After just two expansions width is sufficient

In the general version if either previous width reaches H, the last width is at least n²/256. This exceeds 2dH since d<=49H/n and n³>=1000³ H². Otherwise combine (2) twice with W_0>=d n²/(1176H) to get

    W_2 >= d n^6/(1176*256² H³) >= 2dH.

If an intermediate step reaches H instead, use the saturated bound just given. In the bounded-gap version saturation at nG again gives n²/256>=2dH because n>=1000 sqrt(GH); otherwise (3) twice gives W_2>=d n³/(24*256² G³)>=2dH because n>=1000 G H^(1/3). These deliberately large constants also cover short integer chunks. Every grid endpoint was obtained using the first n independent gains once at most. Let [A,B]_d denote this actual grid.

### Greedy residue completion costs at most d-1 switches, not d²

Start with S={0} modulo d on the unused gains. Whenever an unused gain has residue a with S+a not equal to S, select it and replace S by S union (S+a). The chosen gain can be either taken or not; thus every residue of the enlarged set comes from a true subset of the selected gains. In at most d-1 such selections there is no unused residue that enlarges S. Now S is invariant under translation by every remaining residue. Since 0 belongs to S and translations on a finite group are invertible, S contains the subgroup generated by those remaining residues. Let d_* be its least positive generator, i.e.

    d_* = gcd(d, all remaining gain residues)

with d_*=d for an empty remainder. This procedure is deterministic for any rule for choosing expanding gains. It does not assume frequent residues or that the residue set S itself is a subgroup.

For every residue in that subgroup take one true representative sum c_j of selected gains. Each c_j is between zero and (d-1)H. Adding them to the existing grid supplies

    [A+dH, B]_(d_*).

Indeed for any target integer in that new grid choose its residue representative and subtract it to obtain an element of [A,B]_d. The width left is >=dH>=H. Every unused gain is divisible by d_*, so optionally adding it extends the grid through the whole range, gaplessly in that progression. The lower endpoint is <=nH+dH, and the upper-end deficit against all gains is <=nH+(d-1)H. This proves the claimed endpoint loss (2n+2G)H.

For all but at most n+G reserved entries, the ordinary optional gain range has been absorbed exactly. For a bank of k comparable gains at least eta H with k/n tending to infinity, the grid width is Omega(kH) and both losses are o(kH). The step may nevertheless be genuinely even or a larger divisor (e.g. all gains multiples of four); neither this nor Pass 480 forces a missing odd adjustment from an even bank.

## 2. Joint donor with post-ticket repair instead of a fixed-price reserve

Pass 480 removes a set of reserve raw bodies from the synthetic ring, pays a fixed baseline of their small unit pairs, and uses them to fill a modulus. There is an alternative that keeps **every raw body in the one joint donor comparison**. It needs only a reserve *sum* near the price actually selected by the comparison. Its absolute baseline can be arbitrarily large.

Use the two fixed private serial arms with total true price S as in Pass 480 §3, u ordinary unit costs and k raw bodies, w=(u-k)_+. Take a joint donor parameter Q>=max(1,w) and verify the strict fresh-ring order license. The comparison selects a genuine complete joint arm price

    S=P-r,    Q<=r<=C_d Q,

with P a power and C_d the fixed donor constant. Fix the selected choices except on an independently adjustable reserve: the selected reserve price z is between its true extrema a,b. Suppose its ordinary sum has a proved consecutive interval [a',b'] within [a,b], with a'-a<=E and b-b'<=E. This need not be the interval of one raw body; any independent pool is valid. In particular the explicit activation lemma on a list of raw terms of maxima <=T gives E=O(T log(2T)) irrespective of their *combined* baseline. Use no raw V/W predicate to infer such an interval unless separately justified.

Let the true middle passage menu have a subset of prices X with extrema lo,hi and consecutive gaps <=G_1, and assume b'-a'>=G_1 (one less can suffice; use G_1 for simplicity). There is an exact repair of size at most E+G_1 provided the selected r lies in

    [lo+E+G_1, hi-E-G_1].                             (4)

Indeed clamp z to the nearest z_* in [a',b'], so |z-z_*|<=E. Put m_*=r+z-z_*. This lies between lo and hi, with room for neighboring X values at distance at most G_1. Let m_-<=m_*<=m_+ be consecutive such prices (if equal choose that one). The respective candidate reserve values are z_*+(m_*-m_-) and z_*-(m_+-m_*). They cannot both miss the interval: the two displacement sizes sum to m_+-m_-<=G_1<=b'-a'. Thus select a true middle passage price m and reserve choice z' in its interval, with

    m+z'-z=r,    |z'-z|<=E+G_1.

Adjust the arms only on that independent reserve. Their new actual joint price is P-r+z'-z. Adding the actual middle passage gives exactly P, a simple dyadic when the labels agree, or a physical power opening otherwise. No hypothetical interval on the whole end-arm spectrum was invoked. The reserved bodies still occur exactly once physically and were included in the fresh comparison at their then-selected prices.

Suffices in advance that

    Q>=lo+E+G_1,    C_d Q<=hi-E-G_1

in addition to the donor order and w license. In particular for the activated grid of §1 take G_1=d_* and reserve consecutive width at least d_*; even a *large* combined reserve need not be omitted from the donor ticket or paid as a fixed cost. If each reserve raw term has small **maximum** T and total width substantially greater than O(T log T)+d_*, the ordinary endpoint-loss theorem supplies this repair reserve. Because the packet method translates menus before working with their widths, a width cap can similarly replace a maximum cap if a uniform signed density bound on the normalized widths is checked separately. Fixed cost is not itself a modular resource.

This improves the reserve interface in the previous pass, but does NOT assert that a huge raw body has a consecutive pair near every actual price (the old terminal-spectrum countermodels rule out that inference from pair-existence alone). Nor can one repair with a high price jump merely because the other arm is long. There is still a genuine small E/local variation requirement. A sparse dominant raw arm with no independently usable reserve remains unresolved.

## 3. Grouping zero-flank nested levels

In the exact rooted SP core of Pass 479 consider a chain of actual nested parallel occurrences Q_0,...,Q_t, chosen on one child branch at each ancestor. Between successive pole pairs the two outer flanks are ordinary genuine paths with nonnegative lengths a_i,b_i and a_i+b_i>0. The parent exact price s_{i+1}=s_i+a_i+b_i. Interfaces may identify the same pole on a side; never introduce a free new vertex.

Partition the successive steps greedily into minimal consecutive groups in which the cumulative lengths on both sides are positive. Leave the final incomplete single-sided run as a remainder. Each completed group merges the corresponding actual flank paths along the selected chain. Its two net lengths are positive, and the two resulting pole pairs are disjoint. At these grouped levels choose a true bypass from an alternative of the parallel occurrence other than the one containing the chosen descendant. All such selected bypasses have mutually private interiors and exact prices s_i of their occurrences. Flanks are disjoint from those bypass interiors; if a nontrivial flank has several choices, fix one true representative rather than count all alternatives simultaneously. Thus the physical support rule of Pass 479 §4 is satisfied after grouping: pairs of completed groups give independent even switches, to which §1 applies when sufficiently numerous.

Each completed group either includes one step with a_i,b_i both positive or waits until the first change from left-only to right-only (or vice versa). If there are few groups compared to the original depth, the original chain has a long same-sided positive run (at most two one-sided runs plus one terminal completing step per grouped interval is a conservative accounting). This makes the complementary zero-flank case explicit rather than treating it as a bank of independent two-sided switches.

## 4. One-sided nests supply true individual power offers without raw intervals

Work inside one successful exact two-foot folded comparison below N as in Pass 478–479. Its interior stars are full with the single folded apex v restored; the distinct top feet are the only possible original exceptions. Consider a one-sided run of nested parallel occurrences: left pole x remains the SAME actual site, right poles y_1,...,y_t are distinct in order outward, and s_i is the exact price of Q_i. The intervening physical right flank paths have positive prices s_(i+1)-s_i. For each i take a complete parallel alternative B_i not containing the chosen deeper subtree, hence a genuinely private subnetwork from x to y_i of exact price s_i. Because it is an alternative of a parallel node, s_i>=3 and s_i is not a power of two (two equal alternatives otherwise form a dyadic). Every internal vertex of B_i has its full F-incidences within B_i, since a SP child meets the exterior only at the two poles. The two original top feet are not internal in these alternatives.

Retain all direct or hanging full degree-restoring supports from the internal bivalents of B_i to v, as in the ordinary arm geometry. These supports are private across the B_i. Each B_i of length>=3 has an internal bivalent: otherwise its exact SP decomposition with no internal bivalent is a unit link by Pass 479 §3. Thus its restored comparison meets v. Do not include extra outside incidences at x or y_i.

Merge x and v into one new label for this small comparison, keeping y_i. If the merge creates duplicate edges, they give a real length-two x-to-v path. If it creates a dyadic, the corresponding circuit opens to a genuine x-to-v path (the original successful folded comparison had none). Any such path may visit its own y_i but not another chosen bypass or its other internal sites, as all used supports are local to B_i. Paths from different failed comparisons have disjoint open interiors, by distinct right tips and the private supports. Since there is one fixed pair x,v, at most one private opening per power exponent is possible: two equal-price paths would give a physical dyadic (and doubled unit edges are excluded by simplicity). With ambient logarithm L, only O(L) of these individual comparisons fail. This assertion can be tested within the original *successful folded graph* with its one genuine comparison apex; it does not presume that all unfolded outside labels coincide.

For each successful comparison all sites except the merged apex and y_i have full physical degree. Consequently the ordinary two-ended chain argument, followed by exact cyclic reassembly from Pass 474 §5, supplies a genuine power path from y_i to the merged label. Unfold its end. It cannot end at x: without using v or internally crossing a label, a simple y_i-to-x path remains in B_i (a hanging side has no other exit except v), hence has exactly the price s_i, which is not a power. Therefore its end is v, giving an **actual power access at y_i avoiding x and all other right-rail sites internally**. The selected paths for distinct successful comparisons are private off v. When v in turn unfolds to several actual exterior labels, retaining its chosen incidence produces the corresponding valid power openings.

This supplies true power access at all but O(L) positions of any long same-sided nested run, with no raw interval. A single arm price can still be huge. It does not say that every point of a long physical flank is itself an offered site.

### Direct consequences

If the actual right rail is densely occupied by successful tips with selected power prices <=T, use the single-support version of Pass 478 §3. For one entire right path, the number of such offers is at most (1/2+epsilon) times its number of physical positions plus O_epsilon(T(1+h log(2T))), taking h=1 for the successful apex fold (or all actual external labels for an unfolded application where its support tests apply). In particular a growing single-sided run of nearly all unit flanks cannot have cheap powers at almost every tip when T log(2T)=o(t) and L=o(t). A mean flank cost below 2 has the same consequence with the appropriate density margin. This transfers the small-price obstruction to the previously excluded zero-flank geometry. It does not eliminate large powers.

There is also an exact middle-path spectrum even if no two-sided switching occurs. Take two successful endpoints y_i,y_j, i<j, and choose unused bypasses B_a,B_b with a<i<j<b. From y_i follow the right rail left to y_a, take its bypass to x, then take B_b from x to y_b, and the right rail backward to y_j. This is one genuine simple route: the two used rail intervals are disjoint, bypasses are private, the common hub x is visited only once, and neither endpoint's own bypass support is used. Its exact price is

    (s_i-s_a)+s_a+s_b+(s_b-s_j)
       = s_i - s_j + 2 s_b.                           (5)

As b varies over the later available levels, this gives a real menu, not simultaneous reuse of the hub. If all those flanks have price one, (5) is a full progression of step two; for arbitrary bounded flank prices <=W it has consecutive gaps <=2W (provided no tail levels of the chosen bypasses have been omitted; choose B_b whether or not its power-offer fold succeeded, since exact bypasses themselves still exist). This is a middle menu between the fixed-end power arms and avoids their supports. Its lower endpoint is roughly s_i+s_j, not zero. If a long one-sided run provides a sufficiently large later price range hi/lo, and the endpoint-arm reserve has a proved consecutive interval of width >= the gap bound, use the joint donor and post-ticket repair of §2 with the exact range and strict order license **provided the endpoint menus used in that comparison truly avoid x**. The successful x/v fold guarantees a particular power ending at v, not that all prices of its full chain end there: a donor-selected price could otherwise end at the hub x, which the middle route in (5) visits. One must independently supply v-ended chain menus, or check that the selected and repaired choices both end at v and miss x (and any other labels on the middle route). A lone fixed power offer is not such a menu. In particular a large enough multiplicative price increase can pay the donor factor; a run at essentially constant large scale does not automatically do so. This is a conditional physical closure alternative to the two-sided bank and specifies exactly what still needs to be supplied.

## Status and controls

The activation threshold improves from H^(6/7) to H^(2/3) with a smaller residue budget, and a forced joint donor ticket can be repaired *after* comparison by a near-full actual reserve, instead of paying its whole absolute cost up front. Zero-flank nests split into two-sided grouped banks or long one-sided runs. The latter yield actual individual power offers and a physical swept middle menu. The remaining large-price/residue and insufficient-scale cases are not resolved. No arbitrary-order bound on the dirty apex demand, unrestricted logical circumference, vertex ceiling or new Lean proof is asserted. The [controls](Pass-481-controls.js) test grid expansion, greedy residue completion, exact post-ticket repair and the grouping/sweep arithmetic. [Receipt](Pass-481-controls.txt). All comparisons still require the stated private supports and smaller-order license.
