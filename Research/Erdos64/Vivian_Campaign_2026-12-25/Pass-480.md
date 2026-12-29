# Pass 480 — Activate nested switch banks and pay both ends with one donor ticket

29 December 2026 UTC. This is a native arithmetic and physical support follow-up to [Pass 479](Pass-479.md) §4 and [Pass 474](Pass-474.md) §1. The latest committed Mabel head remains [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63). The new result takes a large bank of independent distinct positive even changes and constructs a near-full progression without imposing a raw V/W interval on a single underlying body. Joint donor payment then removes the prior requirement that the two chosen endpoint arms supply separate tickets at the same exponent. A small residue-completing reserve is still required.

## 1. An explicit dense-switch activation lemma

Let g_1<...<g_k be distinct positive integers at most H. Each is an independent optional gain, i.e. the actual menu on ONE indicated simple passage contains its fixed baseline plus every sum of a subset of these k gains. In the nested application these are true even changes and H is a physical scale; the argument below first concerns integer sums only. Put

    n = ceil(100 H^(6/7)).

Suppose n<=k. There is an exact arithmetic progression contained in the ordinary gain sumset, with step d_*<=G=ceil(20H/n), and total endpoint loss O(nH) relative to [0,sum g_i]. The progression's step is a divisor of an explicitly selected gap d<=G. If all gains are even, the step is even. There is no bounded-gap assumption on the input list or any lower bound on the smallest gain.

If instead all consecutive gain gaps are at most W, one can use

    n = ceil(100 W^(5/2) sqrt(H)),    G=W

provided n<=k and W>=1 is an integer. The same proof gives endpoint loss O((n+W²)H), with step d_*<=W. Actual even gains may have W>=2. Absolute constants are deliberately loose. Neither version says that d_* must equal one or two.

### Reserve a short grid

Among the first floor(n/2) gains take disjoint successive pairs in their order. For n sufficiently large there are at least n/5 pairs. Their summed differences are at most H, because they use disjoint subintervals of the sorted list. At most n/20 have gap above G=ceil(20H/n). Hence at least n/10 have gap <=G. In the bounded-gap variant all are already of gap <=W=G. Pigeonhole to a common positive gap d<=G, with r>=n/(10G) disjoint pairs. Choosing exactly one gain from each chosen pair supplies the true ordinary progression

    [a, a+r d]_d,

where a is the sum of their smaller gains. All other first-half gains remain available or set to zero. In the following calculation they are set to zero. This reserve uses only binary independent choices.

### Enlarge on one residue, keeping the number of selected gains fixed

In the second half of the first n gains select a residue class modulo d containing at least n/(2d) entries (the half has at least ceil(n/2) entries). Order these entries and split into runs at a consecutive difference exceeding r d. There are at most 1+H/(r d) runs, so the largest run has length ell with

    ell >= n/[2(d+10 G H/n)] >= n²/(22 G H).           (1)

All entries in the run have the same residue, and consecutive differences are multiples of d not exceeding r d. In the bounded-gap variant the whole first n-range is at most nW, so the corresponding bound is ell>=n/[2(d+10 W²)]>=n/(22 W²).

Choose exactly t=floor(ell/2) gains from this run. Move the chosen index tuple from the first t indices to the last t indices, increasing one index to its successor at each step and retaining strict order. All t-gain sums have one fixed residue. At each step the increase is a positive multiple of d at most r d; there are t(ell-t) steps. Translating the reserve by these sums gives overlapping or adjacent progressions of the same step d and residue. Thus their union contains an exact progression [A,B_0]_d of width at least

    d floor(ell/2) ceil(ell/2) >= d ell²/8  (ell>=2).   (2)

Both endpoints are genuine ordinary sums of the first n gains. In particular A<=nH, and B_0<=nH. We have used no approximate sum or difference as a physical selection.

The choice of n ensures ell²>=16 dH, so (2) is at least 2d²H. For the general version G<=21H/n (since n<=k<=H), and (1) gives ell² >= n^4/(484 G² H²). It suffices that n^4>=7744 G³H³, which follows from n^7>=7744*21³ H^6 and n>=100H^(6/7). In the bounded-gap version ell²>=n²/(484W⁴), and n>=100 W^(5/2) sqrt(H) gives ell²>=16dH because d<=W. These estimates also ensure ell>=2. For impossibly small H or insufficiently many gains the stated threshold simply does not apply.

### Reduce the modulus using only frequent residues of unused gains

Consider the remaining k-n gains. Call a residue modulo d frequent when it occurs at least d times there. Define

    d_* = gcd(d, all frequent residues),             (3)

with d_*=d if there are no frequent nonzero residues. From each frequent residue reserve d gains; this costs at most d² total gains (residue zero can be ignored if convenient). Independent zero-or-one selection among the reserved gains realizes every residue in the subgroup d_* Z modulo d: a residue of order j<=d can have any coefficient from 0 to j-1 by using that many distinct reserved entries. Combining the types gives the subgroup. For each residue in it choose one representative true sum c_r<=d²H. Overlap of choices for different representatives is allowed because only one representative is used in a single final passage.

Adding these representatives to [A,B_0]_d gives the full progression

    [A+d²H, B_0]_{d_*}.                              (4)

Indeed for any desired x in that range congruent to A modulo d_*, choose c_r with x-A congruent to c_r modulo d, then A<=x-c_r<=B_0 and x-c_r has the correct residue. The lower bound A+d²H is itself congruent to A mod d_*, and B_0 is too. The width remaining is at least d²H. Zero gains and an empty reserve cause no difficulty.

Discard the rare residue gains (fewer than d² of them). Every remaining gain is a multiple of d_* by (3) and is <=H. Since the existing grid (4) already has width >=H, optionally adding these gains one by one extends it to its full upper end with no lost grid points. The final progression [A',B']_{d_*} lies in the true independent gain sum and has endpoint loss at most

    A' + (sum all gains - B') <= (2n+3G²) H.         (5)

In fact A'<=nH+d²H, the missing part of the first n gains costs at most nH at the upper end, and the residue reserve plus discarded rare types each cost at most d²H there. General n>=100H^(6/7) and G<=21H/n give G²=O(n), as claimed. For the bounded-gap variant (5) gives the stated form.

There is an exact obstruction to claiming step two from this argument alone. In the symmetric nested example of Pass 479 with a_i=b_i=1 and every s_i odd, every double-switch gain 2(s_i+b_i) is divisible by four. Thus only a step divisible by four can be obtained from those binary gain sums alone. The residue computation (3) is a real remaining phase condition rather than a numerical artifact.

## 2. Application to the nested physical bank

The independent double-switch options of Pass 479 §4 have gains 2(s_i+b_i), positive even and strictly increasing for consecutive disjoint pairs of levels. Their magnitude is at most twice the total top through price (since s_i+b_i<s_{i+1}). Put H equal to the largest such gain. If all actual positive flanks have cost <=W_0, the consecutive pair-gain gaps are at most 8W_0, allowing the second version of the activation theorem. Otherwise the sorted distinct-gain version still applies without assigning a crude uniform flank cap.

Thus for a physical bank of k>=ceil(100H^(6/7)) nested pairs, one can use an actual path whose true menu contains a step-d_* progression through all but O(nH) of its gain range. If the gains are at a common physical scale, e.g. every gain >=eta H for some fixed eta>0, and k/n tends to infinity, the gain mass is at least eta kH and the endpoint losses are o(kH). If the flanks are bounded, the threshold improves to O(W_0^(5/2) sqrt H). The baseline actual route cost must be added to both progression endpoints. All fixed choices remain in the single nested path, never a route formed by traversing a sibling twice.

This is much stronger than merely counting distinct gain sums. It supplies a real consecutive-grid menu in ordinary sums, with an explicit near-endpoint budget and exact small phase. A long nested chain with zero flank identifications does NOT automatically furnish this bank: the Pass 479 switch support conditions require nonempty flanks and independent bypasses on the selected levels.

## 3. Joint donor ticket eliminates separate endpoint exponent matching

There is a useful change to the [Pass 474](Pass-474.md) power-offset comparison when the two endpoint arms are already fixed. Suppose they are two genuine private serial chains into H labels (possibly the same actual final label), independent of a middle passage P between their bases. Neither arm uses another label internally. Their joint sum of actual prices is

    S = u + A_1 + ... + A_k,

where the A_i are all their genuine independent raw ordinary body menus, and u includes both fixed unit interface costs and any fixed prefixes. This formula counts the two arms *together*. For an optional residue reserve below remove the indicated raw menus from this joint sum, keeping all u costs exactly as before; when the selected reserve is restored its real cost will be added separately. Here k can be zero. Put ell=min(u,k), w=u-ell.

Choose the fixed ordinary donor body of order v and minimum raw price a from the earlier donor argument, let Q>=max(1,w), and take

    m=max(3,ceil((Q+w)/(a+1))).

Close fresh copies of **all k remaining raw terms from BOTH arms** and the m donor copies in one ring, using ell+m unit joins and identifications at the other interfaces. This is the simple fresh comparison of Pass 474 §1, now operated on one combined independent sum rather than two separate sums. It need not be physically embedded as a ring; its order S_b+ell+mv, where S_b=sum_i(|Y_i|-1), must be below N. Provide that license explicitly. A sufficient license is that the original host below or at N contains the actual arms (all unreserved raw interiors, joins, and leads) plus more than mv additional sites disjoint from these terms and their fixed costs; since ell<=u, the original order is strictly larger than the ring. An independently given strict order comparison also suffices.

The new ring forces one dyadic P_0 traversing all its constituents. From the donor choices of min raw price a and maximum <=v-1, the same arithmetic as Pass 474 gives

    S = P_0-r     for some actual joint S,
    Q<=r<=C_d Q,        mv<=C_d Q,                    (6)

with the earlier fixed C_d (depending only on the donor). This produces one exact ticket for the sum of BOTH endpoint arms. Their raw choices are independent, so it really specifies two individual arm realizations. There is no required equal exponent among two separately acquired tickets, and no coloring of endpoint powers. In particular this comparison may involve a very expensive dominant raw term at either endpoint. Its price need not have an interval. The price of any reserved raw terms has deliberately not been included twice.

Suppose the middle true path menu together with the reserve contains an entire integer interval [A_*,B_*] such that

    A_*<=Q,     B_*>=C_d Q.

Choose the actual middle route and reserve prices summing to r in (6). Concatenate with the two actual arm choices whose joint price is P_0-r. The result is one genuine path of total price P_0 between the two actual exterior labels or a simple dyadic cycle if the labels coincide. Private supports and the rule that a label is used at most once are essential. In particular if the fixed endpoint supports are not private, this proof is inapplicable. There is no need to synchronize two separate donor powers or to color an endpoint parity.

## 4. How to complete the residue reserve without V/W

Suppose the middle path contains [A,B]_g from §1–2, with g=d_* even. If g=1 no additional residue work is necessary. For g>=2, select g-1 independent ordinary raw bodies from the endpoint arms (or an equivalent private independent reserve along the passage) each supplying any pair of consecutive actual prices a_j,a_j+1. The [ordinary terminal unit-pair theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) is the same input used for raw interval activation; a unit pair, not V/W, is needed in each body. Remove exactly those raw terms from the synthetic sum in §3. Let c=sum a_j. Independent unit adjustments give c+[0,g-1], so the middle grid plus reserve is the contiguous interval

    [A+c, B+c+g-1].                                  (7)

This follows exactly by covering consecutive g-grid points with g-element integer blocks. All raw terms removed from the donor ring still occur once physically on their original arm (at the reserved choice made to hit r); their joins u remain fixed. One may use fewer bodies if an actual independent reserve already has an interval of width g-1. For g=2 only ONE unit pair is required.

In a long comparable-scale nested bank let H be the gain cap, k the number of disjoint switch pairs (this k differs from the raw body count in §3), and n the activation threshold in §1. Assume k/n grows without bound, every gain is at least eta H, and the baseline route cost, reserve cost c, and remaining-arm overpayment w together are o(kH). Choose an integer Q>=max(1,w,A+c), with Q=o(kH); this is possible by (5), since A<=baseline+O(nH+G²H) and G²=O(n) in the general case. The upper endpoint of (7) is Omega(kH), so exceeds C_d Q eventually. If the bank's genuinely private extra supports provide Omega(kH) sites disjoint from the two fixed arms (as with separate comparable-length physical bypasses), the donor strict-order license in §3 holds as well. The joint donor ticket then forces a dyadic or a genuine power opening. For a fixed finite graph replace every asymptotic comparison by the displayed inequalities and exact order license. This conditional result does not require the arms' true largest values to be bounded by H; it needs only the cheap g-1 unit reserve and the physical support/length margins.

It is therefore not enough for a large nested bank to have many distinct changes and arbitrary high-price endpoints. It must also evade the small residue reserve or be too short/sparse for activation, fail the entry/exit support condition, or have excessive baseline/prefix/volume cost. In particular a large dominant raw block on an arm cannot be silently used as a cheap reserved body. Without a unit pair whose actual lower price fits the budget, (7) has not been justified. A group of fixed even changes divisible by four does not by itself resolve the final residue issue.

## Status

The independent nested bank now has a true near-full progression with explicitly controlled small modulus rather than merely quadratic distinct sums. A single donor comparison handles both endpoint arms at once, under precise residue reserve and support-order hypotheses. This narrows the large nested branch; it is not a universal density or incidence theorem for dirty folded components and not an absolute logical circumference/vertex ceiling. Remaining work: prove a usable residue reserve or phase alignment in all relevant dirty configurations, prove sufficient actual outward support without positive-flank assumptions, and transfer to the entire logical-circumference strategy. The [controls](Pass-480-controls.js) check exact grid activation, residue completion, gain bookkeeping and joint donor offset arithmetic on finite synthetic instances. [Receipt](Pass-480-controls.txt). No new Lean result or unrestricted solution is claimed.
