# Pass 362 — Exact phase closure of optional detours and a headroom contact bound

28 December 2026 UTC. **Exact finite comparison algorithm and a new written contact obstruction.** The previous pass used the signed cost of a compatible outside return and obtained bounds on large offered detour prices. Here the actual two endpoints of that return give a sharper target. We first give a complete finite decision algorithm for all independent optional replacements on a returned geodesic, with an exact price-witness reconstruction; then bound the clean tree contact count by the *actual headroom to the next power*, up to a polylogarithmic exceptional term. The supplied price menus must be real; the algorithm is not a search over all simple paths in an arbitrary graph. The unrestricted ceiling remains open.

## 1. Exact optional sums, not just a convenient tail

Let R be a real geodesic of d unit edges, and let each listed excursion e have a closed interval of contact indices [i_e,j_e], i_e<j_e, and an actual optional increment menu

    S_e = {0} union [p_e,q_e],      0<=p_e<=q_e, q_e>=2p_e-1.

Here increments are relative to the original span g_e=j_e-i_e. For example any independent near-doubling interval [l,2l+a], l>=g, a>=-1 gives p=l-g and q=2p+g+a>=2p+1. A bare unit change {0,1} also qualifies. The excursions have private open supports away from R; use one per physical resource (or independently certified disjoint branches of a resource). Thus any bank of spans with disjoint interiors, allowing a shared endpoint, can be substituted independently along R. This produces a physical simple path. If two distinct listed alternatives have overlapping physical support, it is not enough that their time intervals are disjoint; they cannot both be in the bank. Throughout the algorithm below the family is physically private.

For a fixed bank order its members by nondecreasing p_j and put Q_j=sum_{i<=j} q_i. Then the **entire optional sumset**, for the offered choices only, is exactly

    {0} union union_j [p_j,Q_j].                               (1)

To prove this, select the case in which member j is used and all later members are unused. The optional sumsets of earlier members have consecutive integer gaps at most max(1,p_j), by the staircase argument of [Pass 360](Pass-360.md#2-optional-replacements-yield-an-exact-large-interval). The mandatory interval [p_j,q_j] has width plus one at least max(1,p_j). Its translations by the earlier sumset overlap or touch, filling precisely [p_j,Q_j]. Taking the union over the largest used index proves (1), including p_j=0. This is the complete numerical spectrum of that bank, not a claim about all routes not listed in it.

It is useful also as a witness extraction routine. Given an integer z in this union, stop if z=0. Otherwise choose a prefix endpoint j for which p_j<=z<=Q_j. In the earlier prefix choose an attainable integer t in [max(0,z-q_j), z-p_j]. Such t exists by the same interval-cover proof; locate one directly by checking zero and the earlier prefix intervals in (1). Assign z-t to member j and recurse on the prefix at t. This returns actual admissible increment choices without enumerating a large integer range or all subsets. When provided with actual path witnesses for the prices, these choices give a physical path witness.

## 2. Optimize over every bank by weighted interval scheduling

Fix a listed excursion e as a largest-gap member. Consider only excursions f having p_f<=p_e. Define F_e(x) as the maximum sum of their q_f among mutually interior-disjoint spans ending at or before x, and B_e(x) as the corresponding suffix maximum for spans starting at or after x. These are ordinary weighted interval scheduling problems. Sort by ends for F, starts for B; retain backpointers. With actual contact coordinates compressed, the usual recurrence takes the larger of skipping an interval and its weight plus the best earlier compatible interval. Shared endpoints are permitted, so an earlier end at a later start is compatible. No zero-length span occurs.

Among all banks containing e and having largest gap p_e, the greatest possible sum of upper increments is exactly

    M_e = q_e+F_e(i_e)+B_e(j_e).                               (2)

The upper bound holds because every other interval is entirely to the left or right of e. Conversely the two optimizers and e form a bank with the required physical compatibility. For ties of the maximum gap, either tied excursion may serve as e.

By (1), the bank realizing (2) contains every increment in [p_e,M_e] with e selected. Conversely any optional nonzero sum from any bank has a largest-gap selected member e, so it lies in this interval. Therefore the **exact spectrum across every compatible bank of the private listed excursions** is

    S = {0} union union_e [p_e,M_e].                           (3)

This is a union of at most n intervals and zero for n listed excursions, independent of the absolute prices (they may be huge). Per distinct gap threshold p one can compute prefixes and suffixes once on that threshold's admissible family. Straight sorting and binary searches gives a polynomial number of integer operations, for example O(n^2 log n) with n distinct thresholds; there is no dynamic array proportional to maximum price. This is a finite exact comparison method even when the range of attainable sums is astronomically large. It is valid without a dyadic-free hypothesis.

## 3. Exact test against a compatible outside return

Use Mabel's [returned-exits witness](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/returned_exits.md): a real interval [alpha,beta] of simple outside x-y paths meeting the inside block only at the endpoints and compatible with every inside path. With R length d set

    m = alpha+d,       u = beta+d.

Then all cycle lengths offered by the listed optional substitutions and this return are exactly, for these choices,

    [m,u] union union_e [m+p_e,u+M_e].                         (4)

Check every one of these n+1 intervals for a power of two >=4 by integer arithmetic on its endpoints. This decision is exact over all the specified choices. If [m+p_e,u+M_e] contains power P, pick any integer z in [p_e,M_e] intersect [P-u,P-m]. Use the stored bank for e, extract the increments by Section 1, and use outside price P-d-z. This gives a list of compatible physical prices. To deliver an actual graph certificate, recover the paths realizing those particular prices from the source interval witnesses; do not output a weighted cycle as if it were already a concrete path list. A negative algorithm result excludes only this family of optional substitutions and this outside return.

In the avoiding setting, D is the power immediately preceding [m,u]; put

    h = 2D-u >=1,      k = 2D-m >=h.

The exact phase test for a further independent interval [p,q] is p<=k and q>=h: then [m+p,u+q] includes 2D, even if nowhere near doubling. This also applies after reserving any protected bank and replacing [m,u] by its physically realized cycle interval. If the base interval is [m,u] and one of the listed e has p_e<=k, avoidance requires

    M_e <= h-1.                                               (5)

For p_e>k, use the next relevant power, not an extension of the old band. More generally let D_e be the power immediately below m+p_e (if the lower endpoint itself is dyadic we are finished), and let h_e=2D_e-u-q_e be the headroom after e alone. Then the exact surviving bank budget is

    F_e(i_e)+B_e(j_e) <= h_e-1.                               (6)

Equations (5)-(6) distinguish shortfalls at each actual phase; the more generous signed cost used in Pass 361 is not substituted for an exact target. In particular for near-doubling excursions q>=2p+1 the whole middle range ceil((h-1)/2)<=p<=k is impossible for any single independent excursion.

A second useful elementary formulation is to grow a cheap seed. If optional increments already contain [b,B] and we add an independent {0} union [p,q] with p<=B-b+1, the union contains [b,B+q]. Its lower endpoint is preserved while the upper increases. This is valid only when the new support is private relative to the whole reserved bank. We credit the independent overnight observation of the exact h,k threshold and seed rule; Sections 1-2 above make them a complete interval-scheduling test rather than a heuristic greedy choice.

## 4. Exact headroom budgets for low and high excursions

Now return to private near-doubling records: span g>=2, true proper price interval [l,2l+a] with a>=-1, p=l-g and q=2p+g+a>=2p+1. Under compatible avoidance each such excursion is either

    low:  q<=h-1,
    high: p>=k+1.                                             (7)

The options cannot meet the middle phase test. The two classes are disjoint since p<=q and h<=k. Any bank of low excursions has largest gap <=h-1<=k, so (5) gives sum q<=h-1. This uses all optional choices and any independent low bank; there is no loss of twice the largest gap as in the prior signed-budget relaxation.

Let U be the union length of the low spans. The minimal-union-cover proof of Pass 360 gives an independent bank with total span at least U/2. Since q>=g-1>=g/2, the bank's total q is at least U/4. Hence

    U <= 4(h-1).                                              (8)

If all intervals are ordinary with a>=1, then q>=g+1. In a two-color minimal cover, the sum of q across both colors is at least the union length plus the number of its connected components (each component needs at least one cover interval). One color alone thus pays at least half the number of integer sites in the union. In particular ordinary low interval endpoints are at most 2(h-1) distinct sites. For a>=-1 the analogous endpoint count from (8) and spans>=2 is at most 6(h-1).

The **number of low records** is also small, including repeated contact sites. Each low span belongs to one connected interval component of the low union. Restrict R to that subsegment. It is itself a real geodesic and all pair tests on the contained family still apply, with the same prices and private supports. Apply [Pass 361](Pass-361.md#2-an-18db-span-tail-bound-and-a-bounded-intersection-depth) to each subsegment with threshold 2 and sum. We get at most 9U<=36(h-1) low records. More generally their number at span >=b (integer b>=2) is at most 18U/b.

For high intervals use the actual signed return budget of Pass 361. Here Lambda=2m-u-3=d+2alpha-beta-3; all independent banks obey Q-2max p<=Lambda. With T=k+1 and d>=2 define

    s_T = max(0,1+floor((Lambda-1)/(2T+1))),
    L_T = max(0,1+floor(log_2(2d/T)))+2,
    J_d = 1+floor(log_2(d/2)).

The formula for the logarithm count is zero for T>2d. By Pass 361 (9),

    number high records <= H_T := 4 s_T L_T J_d.              (9)

If Lambda<=C d and k>=delta*d for fixed C,delta>0, then s_T and L_T have fixed bounds while J_d=O(log d). In particular the total private interval family then has at most 36(h-1)+O_{C,delta}(log d) records, and the ordinary low endpoint cover is at most 2(h-1). Where the phase headroom h=o(d), almost no geodesic sites can be served by this kind of ordinary region, despite arbitrarily large actual maximum prices. This is a new conditional structural exclusion at an actual return band.

## 5. Clean terminal-tree contact mass at a specific phase

We can extend the preceding consequence to the actual disjoint representative records in Mabel's [arbitrary terminal tree bank](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/geodesic_tree_bank.md). Use its exact structural inputs: each eligible off-geodesic component has a real terminal-tree representation, neither additional internal deficiencies nor a central block on that contact tree. This is conditional on the smaller ordinary constituents' interval supply. Representatives selected there consist of two-leaf resources, extreme direct-leaf pairs at a branching B-site, and one of two neighboring pair choices in a disjoint triple of unary sites. Their open supports are private; the alternative pairs in the same triple are not used together. Nonbare records offer intervals a>=-1. Bare two- and four-edge counting records have spans at most one and three respectively; they admit actual unit changes on a subspan inside the counting span enlarged at each end by three positions. In the four-edge case this is Mabel's neighboring-pair choice giving prices two and three. All details about actual arms are as in the cited construction.

Let T_tree be the total contact occurrences of the represented clean terminal trees, including repeated real contact names in different components. Mabel's contact counting gives

    T_tree <= sum_{v in B} k_v + 5 |B| + 3 q_3 + 2 r_2,       (10)

where k_v is the direct leaf count at a B-site, q_3 counts triple records and r_2 counts two-leaf regions. A B-record of span g has k_v<=14(1+floor(log_2 g))^2 by the one-center bound. We apply (7)-(9) only to the nonbare interval records, then handle the bare ones separately.

For low B-interval records, the tail estimate on each component of the union U shows that records of span in [2^j,2^{j+1}) number at most 18U/2^j. Here j>=1. Sum their direct leaf weights:

    sum k_v over low B intervals
      <= 252 U sum_{j>=1}(j+1)^2 2^{-j}
      <= 3024 U <= 12096(h-1).

All additional weights of low interval records in (10) are at most five per record, hence at most 180(h-1) by Section 4. This bound includes the weights of low triples and low two-leaf records. High interval records number at most H_T by (9) and each carries weight at most 14 J'^2+5 with J'=1+floor(log_2 d). Thus their total weight is at most (14 J'^2+5) H_T.

For the bare records, the original closed counting spans have lengths <=3 and at most two records per exact endpoint pair (one bare two-edge type and one bare four-edge type). Duplicating a pair within the first type gives a real four-cycle and within the second gives a real eight-cycle, since their open supports are disjoint. Enlarge the counting interval at each end by three as required for the actual short unit change. If two enlarged intervals meet, their two original start positions differ by at most nine. Thus at most 19*3*2=114 bare records can meet any one chosen enlarged interval, counting itself; greedily retain a vertex-disjoint family with at least one out of each 114 records. Their optional increments are {0,1} on real selected subspans. A bank of b such changes supplies all integers from 0 through b. It would make a dyadic with the compatible outside return if b>=h. Hence there are at most 114(h-1) bare records, with total weight at most 7 per record in (10). The bare B site has two leaves at span one, so its weight is indeed at most seven.

Adding the three contributions gives the explicit **phase-contact bound**

    T_tree <= 13074 (h-1) + (14 J'^2+5) H_{k+1}.              (11)

We may use 13100 instead of 13074. At the returned exits of Mabel's theorem Lambda<=C d with C=1+500(2R+2) absolute. If k>=delta*d with fixed delta>0, (9) implies the high term is O_{C,delta}((log d)^3). In particular, if the actual phase headroom is sublinear h=o(d), while k is a positive fraction of d or more, the total *clean terminal-tree contact mass* is o(d). Conversely a positive linear contact mass forces phase headroom Omega(d) in that regime. This is substantially more localized than a signed-cost budget or the existence of a proportional interval. It does not prove that h is sublinear at some chosen returned pair, nor that the marked and central-block regions have the same menus. If k too is small, high intervals can jump the next power without being high on the scale of d and the count is not improved.

## 6. Controls and the next upper-ceiling target

The [control](Pass362Control.js) constructs 1,500 deterministic synthetic private interval instances with up to eight candidates each, some using the relaxed q>=2p-1. Compare the exact merged interval spectrum (3) with enumeration of every bank and every integer menu combination. It checks 41,938 attainable-increment records and reconstructs all 40,438 nonzero records. On 1,500 synthetic outside bands, the complete algorithm (4) exactly matches direct target inclusion; it reconstructs 1,118 numerical dyadic witnesses. It also checks 3,001 candidate headroom tests, including 548 wholly low banks and 2,878 next-phase checks. See [receipt](Pass362Control.json). The tests use abstract prices with independence stipulated; they are not actual dyadic-free graph realizations or a Lean proof. The arbitrary-price polynomial scheduling argument is mathematical, not a claim that the brute-force test enumerates huge weights.

Mabel's [returned exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/returned_exits.md) provide a genuine compatible return of bounded signed cost, not necessarily small exact headroom. Pass 361 gives price tightness; this pass gives a complete finite closing test on each supplied private family and a stronger contact-mass obstruction whenever that return is near the next dyadic. The next useful steps are to find physically realized returned-exit phases with small h and k large, or vary the choice of actual outside gate/return while keeping the inside bank protected. If that fails, the remaining marked and genuinely central regions need proper pair availability, not a numerical assumption of independent pair choices. The other open implication is still to force a wide gap or a closing comparison at an arbitrary finite first failure.

**Unrestricted vertex ceiling open.**
