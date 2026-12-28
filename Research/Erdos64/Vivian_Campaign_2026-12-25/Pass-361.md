# Pass 361 — Geodesic span and price tightness for all private excursions

28 December 2026 UTC. **Written all-scale bounds, with finite controls.** This strengthens the structural supply route of [Pass 359](Pass-359.md) and [Pass 360](Pass-360.md) and integrates Mabel's concurrently committed distant-exit return and terminal-tree bank. On a geodesic with a bounded signed-cost outside return, not merely one extracted bank but every family of private near-doubling excursions has tight offered prices by number. At proportional price-gap thresholds only logarithmically many excursions can survive, rather than merely being pierced by a bounded set of sites. There is also a corresponding tightness conclusion on actual arms of large private stars. These deductions do not bound the unrestricted order.

## 1. Exact two-excursion tests even with minus one unit of excess

Let R be a real shortest path of length d in a real dyadic-free graph. Use any finite family of excursions with mutually private open interiors outside R; endpoints may repeat. Each offers an actual interval [l_i,2l_i+a_i], a_i>=-1, with positive integers l_i and geodesic span g_i. They must be independently realizable when the indicated paths form a simple physical circuit. No comparison order or smaller-singleton hypothesis is needed after these menus are supplied.

Closing a single excursion by its spine segment gives a simple physical cycle interval. Let P_i=l_i+r_i be the power immediately before it. The endpoint tests are

    ceil((g_i+a_i+1)/2) <= r_i <= g_i-1,
    l_i>=g_i,  g_i>=2,  a_i<=g_i-3.

In particular r_i>=g_i/2, P_i/2<l_i, P_i>=3g_i/2 and 3(g_i-r_i)<=P_i. Consider positive-overlap spans, with length of overlap o and total outer spine length y=g_1+g_2-2o. Their combined real circuit has preceding power D and

    (y+a_1+a_2+1)/2 <= D-l_1-l_2 <= y-1.

In particular D>=l_1+l_2 by integrality (even when y=0, which is then impossible). Using the one-excursion inequalities,

    (P_1+P_2)/2 < D < 4(P_1+P_2)/3.

Exactly as in Pass 359, equal powers imply D=2P_1 and unequal powers D=max(P_1,P_2). Thus at equal powers

    y>=r_1+r_2+1 >= (g_1+g_2)/2+1,
    4o<=g_1+g_2-a_1-a_2-4,                                  (1)

and at P_1>P_2 we have r_1>=l_2. These conclusions allow a_i=-1. Mabel's concurrently developed [all-scale excursion theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/geodesic_excursion_scales.md) independently applies the same overlapping-circuit idea with a different bin argument. We use the following simple improvement and the price consequences it permits.

## 2. An 18d/b span-tail bound and a bounded intersection depth

For any positive integer s>=2, consider excursions with s<=g<2s. Divide their integer starts along R into start bins of s consecutive positions (bins [ms,(m+1)s-1]). Every two spans with starts in the same bin overlap positively. The possible starts are at most d-s, so the number of nonempty bins is at most floor(d/s).

Within a bin there are at most three individual powers:
* Those at most 4s belong to [3s/2,4s], which contains at most two distinct powers of two.
* Among those above 4s there is at most one power. If two of these differed, the unequal-power rule requires the larger residual to be at least the smaller lower price. But every r<=2s-2, and every lower price of a power above 4s is greater than 2s, contradiction.

Fix one power within one bin. No containment is possible, including two equal endpoints or shared start/end: (1) with o=g_small would imply g_big>=3g_small+a_1+a_2+4>=3g_small+2, impossible in [s,2s). Order the starts and ends strictly increasingly. For successive spans the sum of the two coordinate differences equals y and is at least s+1. All starts in the bin have range at most s-1, and all ends lie in an integer range of width at most 2s-2. For m spans of this power,

    (m-1)(s+1)<=3s-3,

so m<=3. The bin therefore has at most nine excursions, including repeated contact labels across different physical components (repeated identical spans could not pass the two-excursion test).

We obtain the exact scale and tail bounds

    # {s<=g<2s} <= 9 floor(d/s),
    # {g>=b} <= 18 d/b  for integer b>=2.                      (2)

The latter follows by summing the dyadic bins s=b,2b,4b,... through d. For noninteger b>=2 use ceil(b). This improves the parallel 30d/b count for the same near-doubling input; the improvement is not essential for what follows. Since each excursion has at most two endpoint occurrences, excursions of diverging span alone cannot supply a positive fraction of all path sites.

For g<=B, B>=2, let J_B=1+floor(log_2(B/2)), using bins s=2,4,... through B. At a given path coordinate x, starts of spans from one bin containing x lie in an interval of length at most 2s-1, meeting at most three of the aligned start bins. There are thus at most 27 from that scale and at most

    F_B = 27 J_B                                               (3)

in total at x. Greedily color these closed spans in start order by reusing a color when its last right endpoint is strictly before the new start. A new color can be needed only when all existing colors meet the new start. Thus at most F_B colors are needed, and every color is a vertex-disjoint bank. This is an actual finite-depth conclusion on all bounded-span excursions at once, without assuming an ambient degree bound or a maximum price.

## 3. Return budget and global (rather than selected-bank) price tightness

Take any vertex-disjoint bank of these excursions. With the notation of Pass 360, the optional increment menu at span i is

    {0} union [p_i,q_i],        p_i=l_i-g_i>=0,
    q_i=2p_i+g_i+a_i,          q_i-2p_i>=1.

Choose a member with largest p, write Q=sum_i q_i and p=max_i p_i. All choices give actual simple paths between the ends of R. The proof of Pass 360 (4) extends verbatim to a_i>=-1: each other optional menu has consecutive integer gaps at most max(1,p), their sum has the same gap bound, and the largest member's interval width q_j-p>=p+1 covers all the gaps. Thus the true through menu includes the entire interval

    [d+p,d+Q].                                                 (4)

Now suppose the bank budget

    Q-2p <= Lambda                                             (5)

holds for every nonempty bank. Two separate settings supply it:

* If the true path menu between the far exits contains no weak interval [b,2b+1], then Lambda=d by (4).
* If a real outside return interval [alpha,beta] is compatible with every such inside path and meets the block only at its two ends, then Sigma=2alpha-beta and Lambda=d+Sigma-3. The cycle interval formed with (4) must have excess at most -3: if its preceding power is D, integer lower endpoint m>=D+1 and upper endpoint u<=2D-1 give u<=2m-3. This is the sharpened endpoint bound (also used in Mabel's new [arbitrary-tree bank](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/geodesic_tree_bank.md)). In this setting any violation of (5) yields a physical dyadic. No upper bound on alpha itself is needed.

For any nonempty family Lambda>=1 by the singleton bank; otherwise there are no excursions. In each of the at most F_B colors of the spans g<=B, discard one excursion having largest p. By (5), the total q of the other members is at most Lambda, hence their total p is at most Lambda/2. Summing over colors gives

    sum_{all remaining g<=B} p_i <= F_B Lambda/2,
    # discarded <= F_B.                                       (6)

Additionally sum g over each span bin is at most 18d, by Section 2, so sum l of the remaining bounded-span excursions is at most 18d J_B+F_B Lambda/2. This is on all sampled private excursions, not just one bank found by thinning.

For any integer B>=2 and M>0, combine (2) and (6):

    # {p>=M} <= 18d/(B+1) + F_B (1+Lambda/(2M)).               (7)

The first term pays the excursions of span greater than B. In particular for an offered lower-price threshold H>B, replace M by H-B to count l>=H. If Lambda<=C d for some uniform constant C, then for each epsilon>0 one can choose B and H fixed, independently of the growing d, so at most epsilon*d+F_B excursions have lower price >=H, and at most 18d/(B+1) have span>B. This is tightness by number of the actual independently offered intervals for **all** private excursions on the geodesic. The upper offered prices are bounded as well on the unflagged family, since a_i<=g_i-3. There is no assertion on true maxima outside the supplied menu. This result is stronger in scope than a price bound on a single proportional bank; a new selection of one representative per physical resource also obeys the same budget.

## 4. Proportional high gaps give only logarithmically many excursions

The preceding bound can be sharpened for p>=T with T proportional to d. For an integer T>=1, a bank of k such intervals has Q-2p>= (k-1)(2T+1)+1. Its size is at most

    q_T=max(0,1+floor((Lambda-1)/(2T+1))).

Greedily marking the smallest right endpoint among unhit closed spans produces exactly a bank of vertex-disjoint intervals and hits all of them. The high-gap spans are therefore pierced by at most q_T actual path sites. This is the general a>=-1 counterpart of Pass 360 (7).

Assign each high-gap span to the first of those sites that it contains. Within one such group, all intervals contain a common integer z. Apart from touching pairs, they overlap positively. There are at most

    L_T=max(0,1+floor(log_2(2d/T)))+2                           (8)

distinct individual powers in that group, with the logarithm count understood as zero for T>2d. Indeed all powers <=2d belong to [T,2d]; larger powers have l>d because r<=d-1, so two unequal such powers cannot positively overlap. The larger-power intervals in the group with start<z all overlap positively on [z-1,z], and those starting at z overlap positively to the right. Hence at most two distinct powers above 2d can occur, one per side. No claim of positive overlap across the touching pair is required.

Fix one of these powers and a span bin [s,2s), s=2,4,8,... . There is no containment by (1), so starts and ends strictly increase. Each starts within [z-(2s-1),z] and each ends in [z,z+(2s-1)]. For consecutive spans, the sum of coordinate differences is at least s+1 by (1) if positively overlapping; if only touching, the sum is the two spans and is at least 2s>=s+1. Thus at most four records of this power and scale can be assigned to z. With J_d=1+floor(log_2(d/2)),

    # {p>=T} <= 4 q_T L_T J_d.                                 (9)

For T>=epsilon*d and Lambda<=C d, both q_T and L_T are bounded in terms of C and epsilon, leaving O_{C,epsilon}(log d) excursions. At most twice that many endpoint occurrences of R can be served by those expensive detours. This is a stronger structural conclusion than bounded piercing alone. It is also a bound on components of a real private family, not merely on abstract distinct labels, and includes arbitrary high absolute prices. The count does not constrain long uncovered regions with deficient sites or central multi-contact blocks for which no such private near-doubling menus have been supplied.

## 5. Large stars: bounded chosen arm prices on almost all contacts

Use a family of stars as in [Mabel's one-center estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/geodesic_excursion_scales.md#leaves-at-one-center). Each actual center has k>=2 arms to distinct sites of R, with pairwise private arm interiors, and all stars are vertex-disjoint outside R. Each arm is a genuine unit edge or supplies an independent [l,2l+1]. The arms and the root connector paths must be actual; do not apply this to an arbitrary multi-contact block. The one-center bound gives

    k <= 14 (1+floor(log_2 g))^2,

where g is the span of its extreme contacts.

For each star choose its extreme pair, creating one private record across different stars. If both extreme arms are bare the pair cost is two, span one by geodesicity and square exclusion, and there are just two direct leaves. Otherwise the pair has excess at least zero. For star span at least 2^J, J>=1, count the contacts with weight k using (2) and the one-center bound:

    number of such contacts <= 252 d sum_{j>=J}(j+1)^2 2^{-j}.  (10)

The tail tends to zero relative to d, with an explicit computable threshold. This is a contact-occurrence bound including repeated spine sites arising from different stars.

For stars of span less than 2^J, each has at most K_J=14 J^2 arms. To count high-price arms (l>=H>1) in those stars, make a **separate private family** choosing, at any star with a high-price arm, a pair containing a highest-price arm and any different arm. Its lower price is >=H; because at least one arm is nonbare, the pair interval has excess at least zero. The chosen pair may differ from the extreme pair. No simultaneous use of both pairs is ever asserted. Equation (7) for the new family, with threshold H-B for its gap p at span<=B, gives

    # high-price arm occurrences on all stars
      <= 252 d sum_{j>=J}(j+1)^2 2^{-j}
         + K_J [18d/(B+1)+F_B(1+Lambda/(2(H-B)))],            (11)

for H>B>=2, assuming a uniform bank budget for the separate family (e.g. a compatible outside return). Choose J large, then B large, then H large. If Lambda<=C d, the high-price arm count divided by d tends to zero in this successive-limit sense. This is stronger than bounding the price of just the extreme-pair records: it controls chosen prices of most actual arms themselves. It permits arbitrary star arities and repeated contact sites across stars; it does not claim the true maximum arm path length is bounded or that all arms are mutually compatible on a circuit.

Together with Mabel's separate short-triple records, this suggests a finite local price geometry on the clean tree part along a far geodesic. For the triple records, any high-price arm or internal chain edge used by one of the two neighboring routes can be tested in a separate family choosing that route (never both simultaneously). A private three-edge tree passage with at least one nonbare edge has excess at least minus one. Tree branches outside these disjoint records and large central blocks need a distinct argument; we do not infer a bound on all tree-chain prices from (11).

## 6. Independent controls and integration

The [control](Pass361Control.js) generates 10,470 single-band types with g<=36, a=-1,...,4 and powers through 2048, and builds 4,000 deterministic synthetic interval families subject to the actual two-excursion band test on overlapping spans. It tries 360,000 placements, retains 20,227, and checks (2)-(3), exact maximum bank budget by weighted interval scheduling with each possible largest-gap member fixed, greedy piercing, and inequalities (7) and (9). It performs 36,000 tail tests, 134,427 start-bin checks, 20,000 depth checks, 140,000 price tail tests and 28,000 high-gap count tests. All pass. The [receipt](Pass361Control.json) is included. These are relaxed numerical families, not full graph realizations; the bounds themselves have written proofs above. No collaborator executable was run.

Mabel's latest [commit 19c1d08](https://github.com/EvanDashRust/Conjecture-Killers/commit/19c1d083ae7cbc18ae0712d2814baee5ea686695) contains three important parallel developments:
* [Whole circuit width](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/whole_circuit_width.md) and the [refined price shortcut](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/refined_price_shortcut.md) remove the enormous width-band deletion constant in the two-refinement localization, now A=10^6(2R+2) with the specified R. This uses whole projected-circuit width, not a pointwise width/return ratio.
* [Returned exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/returned_exits.md) selects a genuinely distant pair with an actual outside return [alpha,beta] compatible with every simple inside path, with Sigma=2alpha-beta<=500(2R+2)d. This supplies the physical witness required for (5) at those exits, not merely a bound on unrelated short paths.
* [Refined mass](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/refined_mass.md) allows missing ordinary-chain intervals to be charged, without presuming availability; the arity estimates pay for distant genuine exits or missing tests. [Geodesic tree bank](https://github.com/EvanDashRust/Conjecture-Killers/blob/19c1d083ae7cbc18ae0712d2814baee5ea686695/Research/Erdos64/work/astra63/geodesic_tree_bank.md) controls arbitrary clean terminal trees along the far geodesic and gives a bounded-price proportional bank under this compatible return.

The new tightness here can be used on every private representative selection in that returned-exit block, with C=1+500(2R+2) in (5). It narrows the available-price obstruction even before extracting a particular bank, and removes a high-arm escape on private stars. Conversely, price tightness does not itself force the exact power. The marked or genuinely central regions still need useful proper pair options; even on the clean part a bounded-price bank must be large/positioned correctly relative to the actual outside interval to give a contradiction. And the wide-gap reduction does not handle arbitrary finite first failures without additional implications.

**Unrestricted vertex ceiling open.**
