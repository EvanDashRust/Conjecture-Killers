# Pass 497 — Exponential depth burden for exact cores, or a weighted bank of uncontrolled restorations

29 December 2026 UTC. The background research audit of Pass 496 identified the all-controlled exponential-order consequence of its quadratic local spare-price bound. This pass checks that argument, makes the depth/probability transfer explicit, and extends it to **arbitrary mixed controlled and uncontrolled restorations**. In the mixed case we get a linear number of genuinely high-price uncontrolled sides, with a further exponential discount against sides buried behind long parallel ancestors. This result is about the original physical exact core, not its decorated order. It is not an unrestricted vertex ceiling.

## 1. Actual geometry and prices

Keep the exact finite core F and full private restoration hypotheses of [Pass 496](Pass-496.md). All simple terminal routes in the original F have the same positive physical length d. Every internal bivalent has a selected exception-free full restorer to the common apex v. No uniform order, ratio, or size cap is imposed on the selected groups. The inherited exact-line comparison gives the actual binary flattened series/parallel parse: each parallel alternative has a real first and last unit edge, and contains at least two distinct original internal bivalents. All physical edges of F occur once as real leaves of this parse. No artificial cap is used in a route or cycle.

Fix 0<delta<=1 and C>=1 and let p_w=max A_w and E_w=max(u-2l) over full integer intervals in the actual restorer menu A_w. A selected group is controlled when

    E_w >= delta p_w - C.

Every other selected group is called uncontrolled. As in Pass 496, genuine ordinary slots of a common bounded maximum/minimum ratio, and the direct unit side, are controlled for suitable fixed constants by Pass 453. We can also use any full menu verified to meet this affine condition directly. Arbitrary hanging geometry not shown to meet it is not assumed controlled.

Let n=|V(F)| and Q count the actual parallel occurrences of its physical parse. Their **parallel depth** is their number of strict parallel ancestors; it ignores series nodes. A physical bivalent lies in the interior of one unique nested chain of containing parallel parts (possibly empty), and each containing part has a unique alternative containing it. A parallel pole has two incidences in that part, so if it is internal to the exact F and has a series connection outside the part, it is not an original bivalent. This also follows by the original flattened exact decomposition: an original bivalent outside the poles is a junction of bare series edges.

All path lengths below count real physical edges. Every actual terminal route has d-1 internal positions. As in Pass 496, assign one genuine power arm per position: at an original bivalent choose a power from its own group; elsewhere choose one traversed parallel part for which the position is an endpoint, and take the genuine arm from its unused alternative avoiding its opposite pole. Only arms at the two endpoints of the same unused alternative may conflict. They form a matching; every other pair closes through v by the actual route segment. These comparisons are licensed by the same smaller-than-N hypotheses as Pass 496, irrespective of side order.

## 2. A fixed high-price count on EVERY route

Write s=d-1. For s>=32 take K to be the largest power of two at most s/32, and set

    L=floor(sqrt(K/2)).

Then s/64<K<=s/32. By the [matched-pair expensive-count consequence](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion), on every route at least

    s/4 - 2K + 1 >= 3d/16                                    (1)

of these selected arms have true cost greater than K. This uses the tail inequality at threshold 2K, with r<=s/2 matched conflicts. It is a universal route assertion, not just high expectation for a convenient choice of route.

The direct controlled arms cannot pay a linear fraction of (1). If p_w>K and the group is controlled then E_w>=delta K-C>=delta K/2 once C<=delta K/2. Two such original marks at physical positions i<j on the actual route satisfy, by the pair-cycle test of Pass 495,

    j-i >= E_i+E_j+3 >= delta K+3.

Thus there are at most

    A_0=1+d/(delta K+3)                                      (2)

high controlled direct arms, a constant depending only on delta for large d. This works even when only one such mark occurs, and even with completely arbitrary other groups on that path.

Call a parallel occurrence **short** if its span k<=L, and **long** otherwise. We now assume d is sufficiently large in terms of delta,C for

    C<=delta K/2,     2L+2C<=delta K/4.                       (3)

These are eventually true at any fixed positive delta and finite C.

## 3. Mixed-restorer local charge: a short expensive spare must expose a high-price uncontrolled group

This is the extension beyond the all-controlled argument. Take an arm of cost greater than K coming from the unused alternative of a traversed short parallel part. It consists of a physical prefix inside that alternative and a final path in one original restorer at an interior bivalent w. The actual pole-rooted path bound of Pass 496 §4 gives prefix length <=k^2<=K/2. It follows that the final side has p_w>K/2.

* If w is uncontrolled, charge this original side.
* If w is controlled, E_w>=delta K/2-C. Choose another genuine internal bivalent j in the SAME unused alternative; its existence is ensured by the exact-line branch theorem. Both w and j are on terminal routes in that alternative, so there is a physical simple w-j path inside the alternative of length t<=2k<=2L, by using the same pole and shortening the resulting walk. If j were controlled its E_j>=-C. The Pass 495 pair test would require t>=delta K/2-2C+3, contrary to (3). Hence j is uncontrolled. Using the mixed fixed-price test with an actual path of price c in its selected side gives

      p_j >= c >= E_w-t+3 >= delta K/2-C-2L+3 >= delta K/4.

  Charge this actual group at j. Its path need not be part of the initially selected arm, but it belongs to an original bivalent of its unused branch and its whole private side is really present. No extra arm is simultaneously used to close a cycle here; the mixed test refers to its own physical w-j path.

A direct high uncontrolled arm charges its own group with p>K. Consequently every high arm except a controlled direct arm or a spare arm using a long parallel occurrence pays one genuine uncontrolled group of price at least delta K/4. Crucially distinct traversed parts' unused alternatives have disjoint interiors, including under nesting. They miss the selected terminal route. Thus a charged group can pay at most two of the arm positions, from the two endpoints of its one unused alternative; direct charged groups never share those interiors. There is no illicit reuse across different selected occurrences.

For each route R, let b(R) count the distinct such charged uncontrolled groups. Let q_long(R) count traversed long parallel occurrences. Equations (1)–(3) give the deterministic route inequality

    2 b(R) + 2 q_long(R) + A_0 >= 3d/16.                    (4)

This is the stronger mixed tradeoff; no assumption about the ratios or maximum prices of uncontrolled menus was needed. In the all-controlled case it directly requires linearly many actual long parallel occurrences on every route.

## 4. Independent fair choices, depth and actual physical ancestry

Sample a true terminal route by an independent fair choice at each binary parallel occurrence and by traversing all series terms. Equivalently choose the fair coins for the whole finite parse in advance, ignoring coins in unused alternatives. For a named physical parallel occurrence of depth h, all its h ancestor alternatives must be chosen; they suffice. Its probability of being traversed is exactly 2^(-h). This does not assert that the route is uniform over all distinct terminal paths.

Along any route, the intervals of parallel parts at the same depth are edge-disjoint in the physical route. Incomparable parts are either in serial regions or in alternative branches, of which only one is used. Nested parts have increasing parallel depth. A long traversed part occupies >=L+1 edges, so at each depth there are at most d/(L+1) long traversed parts. Let J(R) be one plus the largest visited depth, or zero when no parallel part is visited. Then

    q_long(R) <= d J(R)/(L+1).

By the union bound on the Q named occurrences, for integer j>=1,

    Pr(J>=j) <= min(1,Q 2^(-(j-1))).

For Q>=1, put M_Q=ceil(log_2 Q)+2. The integer tail sum gives E[J]<=M_Q: pay one for each of j=1,...,ceil(log_2 Q)+1 and sum the remaining geometric tail, at most one. If Q=0 put M_Q=0. Consequently

    E[q_long(R)] <= d M_Q/(L+1).                             (5)

We can also upper bound the probability that a named uncontrolled group can be charged by (4). For each actual original restoring joint w let h_L(w) count its containing long parallel occurrences (those of span >L). They form an initial ancestor chain, because strict parallel descendants have strictly smaller physical span. If w is directly on the route, all these choices have selected its own alternatives. If w is charged in an unused alternative of a short traversed parallel part, all of its containing long parts are strict ancestors of that short part. All their alternatives toward w must have been chosen in order to reach the short part. In both cases the necessary event is the coincidence of h_L(w) independent fair choices, of probability 2^(-h_L(w)). The event is defined by original physical membership, not by a computed distance or an abstract menu label.

Let

    B={w uncontrolled: p_w>=delta K/4},
    W=sum_(w in B) 2^(-h_L(w)).

Every charged group is in this bank, and the preceding gate gives E[b(R)]<=W, even if the arm selection depends on the complete route (the necessary ancestor event is independent of that selection). Combining (4) and (5) proves the principal **weighted bad-bank theorem**

    2 W + 2 d M_Q/(L+1) + A_0 >= 3d/16.                    (6)

The same expectation bound with E[b(R)] in place of W is valid. All three terms are real physical quantities. In particular the discount 2^(-h_L(w)) reflects how often a deeply buried poor side can help pay a short unused-branch charge.

## 5. Consequences

### Fully controlled exact cores

When B is empty, W=0. For large enough d the bounded A_0 is at most d/32. Equation (6) implies

    M_Q >= 5(L+1)/64.

In particular Q cannot be zero; hence Q>=2^(5(L+1)/64-3) (relax the strict rounding). There are at most |E(F)|-1 non-leaf nodes in a finite parse with real edge leaves and every internal arity at least two, so in particular Q<=|E(F)|. Even the simple-graph bound |E(F)|<n^2/2 is enough to give

    n >= 2^(c sqrt(d))

for an absolute c>0 and sufficiently large d, the threshold depending on delta,C. Indeed K>(d-1)/64 and L+1>sqrt(K/2). No side vertices were counted. The earlier quadratic core-order constraint has therefore become exponential in the square root of actual exact length. Any fixed polynomial upper comparison n<=A d^B now eliminates this fully controlled exact branch at large d, not just a subquadratic comparison. We have not proved that such a polynomial upper comparison holds in general.

There is also a deterministic reading: when every group is controlled, every terminal route visits linearly many long parts; since one depth has at most d/(L+1) long parts, every route visits a part at depth Omega(sqrt(d)). Sampling fair routes and taking the union bound forces exponentially many actual deep occurrences. This is the original background-audit insight. The weighted proof above shows precisely why it remains valid with a mixed bank and how such a bank must be paid.

### Mixed cores with small physical order compared with the exponential burden

Suppose M_Q<=(L+1)/64 and A_0<=d/32. Then (6) gives

    W >= d/16,                 E[b(R)] >= d/16.              (7)

In particular these conclusions hold for all sufficiently large d in ANY fixed polynomial-size subclass n<=A d^B, because Q<=n^2/2 and hence M_Q=O(log d). They also hold in a sufficiently small exponential-size subclass. At least one actual route thus charges >=d/16 mutually distinct original uncontrolled sides, all with

    p_w >= delta K/4 >= delta d/512.

They are physically private groups at actual route bivalents or within unused short alternatives; their distinct true maxima total at least delta d^2/8192. The selected restorer sides are real connected groups, so their disjoint interiors alone carry the corresponding maximum-path vertex cost up to one lost site each. This is stronger than a bound on summed menu entropy or purported logical costs. Moreover (7) demands the weighted count d/16; if every high-price uncontrolled mark lies behind at least h long parallel ancestors, its bank must contain at least (d/16) 2^h distinct such sides.

The remaining escape is a deeply branching exact piece of sufficiently high original-core order, or a substantial weighted bank of uncontrolled high-price private sides in the actual mixed comparison. For ordinary-slot groups a sufficiently large such side is necessarily outside the fixed bounded-ratio regime, if the constants delta,C were chosen for that regime. The theorem still allows arbitrary non-slot geometry and does not force a uniform cutoff on ratios. Nor may we apply exact-route depth accounting to a nonexact congruent core, where the physical spans vary with route choice.

## Controls and status

[Controls](Pass-497-controls.js) enumerate actual rooted exact series/parallel fixtures and their fair-route probability laws, checking the probability of visiting each named occurrence, edge-disjoint intervals at equal depth, the precise long-ancestor eligibility gate for each original bivalent, and the expected depth bound. Additional arithmetic checks verify the thresholds, high count and bad-companion price charge. [Receipt](Pass-497-controls.txt). The fixtures establish finite geometric/probabilistic bookkeeping, not existence of dyadic-free witnesses. The graph-level exact decomposition, matched-pair count and Pass 495/496 inputs remain written dependencies rather than an end-to-end Lean proof. No unrestricted absolute vertex ceiling or final solution is claimed.
