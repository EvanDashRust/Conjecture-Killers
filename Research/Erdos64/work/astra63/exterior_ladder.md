# A dense direct ladder cannot also feed a disjoint path

This is a written exclusion of long-range resources in the [nested direct-rung problem](vacated_windows.md). No ordering of the exterior endpoints relative to the rungs is assumed. The supports and entry sites specified below are essential. In particular the theorem does not count several walks through the same exterior component as private paths.

Use positive integral bare or weak-interval slots, with genuine independent choices on every simple logical circuit. A bare edge costs one. A weak interval is \([l,2l+1]\) with \(l\ge1\). A chosen low always means the indicated positive cost, including one for a bare edge. Signed cost is twice the lower endpoint minus the upper endpoint. All the required simple physical cycles avoid \(4,8,\ldots\).

## The separated configuration

Let \(L\to\infty\) and \(N\ge 2^{(\log_2 L)^3}\). Fix an integer \(a\ge2\). Take the following actual configuration.

* Two vertex-disjoint simple rails A and B with direct rungs \(a_i b_i\), the distinct contacts \(a_i\) on A and \(b_i\) on B being in corresponding linear order. No cap at either end is required.
* A family of at most \(L^a\) pairwise disjoint target paths disjoint from both rails. On deleting at most \(L^a\) specified steps in all the rails and target paths, their remaining chosen low total is at most \(NL^a\). Isolated sites in the target family are permitted.
* A matching of at least \(N/L^a\) spokes from distinct a-tips to distinct target sites. Each spoke is an actual private connection with open support outside the rails, rungs and target paths. Different spokes have disjoint supports. At each spoke there is an independent interval of positive lengths of signed cost at most \(L^a\). In particular a genuine logical path of at most \(L^a\) steps suffices.

Then no such configuration exists for all sufficiently large L. The same holds with the roles of the two rails reversed. Neither an upper bound on the spoke prices nor a common value of the rung prices is needed.

Here is one application. In a least failed weak singleton opening at scale M set \(L=\lceil\log_2(2M)\rceil\). Suppose a simple logical cycle carries a nested bank of direct rungs with one high end on each. If at least \(M/L^c\) such ends, for any fixed c, send one further direct edge each to a common exterior part of the cycle outside **both** rails, this is impossible along a growing sequence. Indeed the [route trim](route_trim.md) on the cycle gives the price premise with \(N=M\). The distinct target requirement costs at most a factor three for direct spokes from high sites, since high sites are independent and their neighbors have degree at most three in the opening. A target family of a fixed number of disjoint simple paths outside the bank also works, by [path price control](path_price_cut.md). For general spokes one must verify the actual matching of contacts and private supports.

## Small turns between prescribed pairs of contacts

Put
\[
        R=L^{10a},\qquad p=R^{100},\qquad q=R^{99},
\]
rounding L up to an integer if needed. Retain the intact pieces of the two rails, splitting the rung order at every indicated exceptional rail step. Group the matching records in this order into disjoint successive blocks of p within each piece, leaving at most \(p(1+L^a)\) unused records. A block's rail parts run from its first record to its last on the two rails. Keep blocks whose two rail parts cost at most pR together. At most \(NL^a/(pR)\) blocks are lost this way. The number s of remaining blocks satisfies \(s=\Omega(N/(pL^a))\). Take just the indicated p records and their corresponding rungs in each, ignoring any additional rungs.

In one remaining block all but \(o(p)\) of its rungs have chosen low at most \(4R^4\). To check this, give each index the cumulative sum of the two rail lows. Use consecutive windows of length \(R^4\) in these coordinates. Each contains \(O(R^2)\) expensive rungs. This is the [four-position calculation](signed_arm_access.md#four-positions-in-a-window) with \(t=R^2\), since any pair of rungs and their two rail subarcs form an actual simple cycle. More explicitly, two bins of \(R^2\) positions each, at least five bin indices apart and each containing two such rungs, give the four forbidden powers by that calculation. Otherwise a window costs at most \(5R^2+R^2\) tips. The number of windows is \(O(1+pR/R^4)\). The resulting bound is \(O(p/R+R^2)\). Also at most \(p/R\) gaps between successive records have combined rail low above \(R^2\).

Use the contacts with ordinal in \([p/8,p/4]\) as the left choices and those in \([3p/4,7p/8]\) as the right choices, rounding inward. For any one left and one right choice there is an actual single-rail passage between their a-tips with a progression of step two and width
\[
                          W\ge c p/\log R                       \tag{1}
\]
for some absolute c. Every chosen price can be bounded above by \(C p R^4\).

Indeed the middle half has at least a constant times p disjoint successive triples of cheap rungs with both internal gaps cheap. Thin by a factor two if needed so their closed rail spans are disjoint. On one triple \(i<j<k\) traverse A directly or use either pair of rungs with the intervening B subarc. With signed changes g from the straight option and the chosen low \(r_j\) of the middle rung, we have
\[
                         g_{ij}+g_{jk}-g_{ik}=2 r_j .
\]
For a bare middle rung this gives two differences summing to two. Otherwise one detour has a unit step, usable twice as an identity. Every price in each triple is \(O(R^4)\). In disjoint groups of \(O(\log R)\) triples select two totals differing by two by the [two-role compression](dense_vacated_band.md#a-finite-witness-extractor). For clarity if \(d_i\) is the first difference on a row, binary subset sums on k such rows collide when \(2^k>k\max|d_i|+1\). At the first collision, two earlier subsets differ by the new \(d_i\). Their corresponding choices plus the new second difference give two genuine totals differing by two. The remaining positions are fixed. These consecutive groups concatenate independently along A, using disjoint parts of B, which proves (1). Any fixed choice has cost at most the original rail bill plus \(O(pR^4)\).

## Bins on the target paths

Split at the specified exceptional target steps. Within each remaining piece make disjoint bins of chosen low diameter at most q, skipping steps that would overflow. The number t of bins is
\[
                       O(L^a+NL^a/q).
\]
A bin contains at most \(q+1\) actual target contacts. For a turn between two contacts in a bin, always use its actual intervening subpath at its weak lows. Its cost is at most q and its parity is the sum modulo two of the two contact coordinates measured from the start of the bin.

Call a block repeated if in at least one of the two choice intervals a bin occurs at two indices differing by at least four. We first rule out at least \(s/2\) repeated blocks, then the other case.

## Repeated target bins give actual two-track modules

Keep one such pair in each repeated block. Greedily take blocks with pairwise distinct designated bins. At least \(s/(2(q+1))\) survive by the contact bound. For each block, the two spokes and the intervening target turn give a real bypass from A to itself. These bypasses are disjoint from both rails internally and from one another.

Use one cheap rung in the first eighth of the block and one in the last eighth, strictly away from the two bypass tips. Such rungs exist by the count above, using strict inequalities at the eighth boundaries. Between the two chosen rungs let one track follow A using the bypass. The other track can follow B or detour via two of any three rungs strictly between the bypass tips using the vacated A segment. Exactly the preceding signed identity, now with A and B reversed, gives two differences summing to two. This time **both** tracks are genuine at once. Their incoming and outgoing sites are the corresponding two rung contacts.

Between successive chosen blocks follow both original rails. Work on a single intact piece with many such blocks, losing at most \(1+L^a\) in the count. For closing sections one can use the first chosen cheap rung in each block and the final cheap rung in the last. Thus each gap between consecutive sections contains one module, along with fixed rails. The number n of such modules is at least \(N/L^{O_a(1)}\). Each consecutive subchain closes by the two indicated end rungs as one simple cycle at all choices. Neither a target path outside the two end contacts of its chosen turn nor an unused rung has been imposed on the cycle.

Here are the price details at this smaller scale. Let \(H=4R^4\), an upper bound on all the chosen closing prices. Use in each module the layout of greatest total chosen low among the four witnesses, with its full available sum interval. In computing this low, use the lower end of a spoke interval, and use the chosen lows on all slots. A unit change can exceed the corresponding low by one. The total of the positive parts of the signed costs of these selected module intervals is bounded by some \(U\le NL^{O_a(1)}\) with \(U\ge H\). Indeed the two rail lengths and all fixed rail connectors cost at most their chosen low totals. The target turns use different bins of the intact target paths, and at most two spokes per module cost at most \(2L^a\) in signed cost.

For **any** consecutive sum of module lows of size at least \(100U\) there is a dyadic within \(3U\). Close by the two reserved rungs. The actual low of the cycle exceeds its preceding power by less than \((U+2H)/2\), and the two closing lows together are at most \(2H\). This gives the claimed estimate. There cannot be three consecutive groups of module lows each at least \(100U\). For two adjacent groups the two individual powers must sum exactly to the power for the union. The error is at most \(9U\), smaller than the least power dividing the difference. Hence the individual powers are equal. Applying this to both neighboring pairs gives three equal powers, incompatible with the test on all three, whose error is at most \(12U\). Greedily end groups at the first crossing of \(100U\). Omitting the last module of each complete group therefore leaves at most \(300U\) total. At most two modules were omitted.

Retain a longest consecutive remaining stretch. It still has \(N/L^{O_a(1)}\) modules and the sum of their maximum witness prices is at most \(NL^{O_a(1)}\). Group consecutive modules by [the two-role rule](dense_vacated_band.md#exact-location-and-finite-check) into \(O(\log(NL))\)-size groups, each offering a true pair of totals differing by two. The resulting consecutive chain still has at least \(N/(L^{O_a(1)}\log N)\) groups. Its cheap closing lows are at most H. Apply the finite criterion of [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md). To check the scale carefully, the least dyadic coordinate bound \(N_0\) is at most \(NL^{O_a(1)}\) and at least the number of groups. The retained density \(\rho\) after parity selection is at least \(1/(L^{O_a(1)}\log N)\). The proof's refinement factor and stopping threshold are polynomial in \(H,\log N_0,1/\rho\). Thus the number of refinements is at least order
\[
                       \frac{\log N}{\log L+\log\log N}.
\]
This dominates \(\log(2/\rho)=O_a(\log L+\log\log N)\) by the lower bound on N. The criterion \((9/16)^J<\rho/2\) follows. The resulting dyadic is physical by the simultaneous two-track construction, impossible.

## Many distinct target choices give a dense simple projection

Suppose instead that at least \(s/2\) blocks are not repeated. Each of their two choice intervals offers at least \(p/40\) different bins, since every one occurs at most four times there. Sample each target bin independently with probability \(\theta=R^{-20}\). With some choice at most \(4\theta t\) bins are sampled and at least \(s/4\) of the blocks have at least \(\theta p/80\) sampled choices on **each** side. Indeed the expected bin count is \(\theta t\), and a binomial variance bound makes the expected failed fraction of the nonrepeated blocks \(o(1)\). Use Markov's inequality on both counts.

For each of these blocks the unordered pairs joining one sampled bin on each side, excluding equal pairs, number at least \(c(\theta p)^2\). Each pair is offered by at most \(q+1\) blocks by the contact count at even one of its bins. Since \((\theta p)^2=R^{160}\) and \(q=R^{99}\), Hall's theorem chooses distinct pairs for all these blocks. Take one actual left and one actual right record realizing the selected pair in each block.

This gives a **simple** graph J on the sampled bins, with at least \(s/4\) edges. Since \(N\) grows faster than every fixed power of L,
\[
                       |E(J)|/|V(J)|=\Omega(R^{18}).
\]
Each edge uses a different source block, the actual two selected spokes, and a free choice of one through passage in that block. On any simple cycle of J, connect the two contacts in each visited target bin by the fixed target turn. These are disjoint actual turns, since each bin is visited once and different bins are disjoint. The source blocks and all their choices have separate supports disjoint from the turns. Thus the lift is simple at **every** setting of the through choices. No two routes through one bin need independence.

### Expensive spoke pairs

Put \(U=10pR^4\). If the sum of the two spoke lows for an edge exceeds \(10U\), take the straight A passage and the full spoke intervals. This gives an interval \([l,2l-c]\) with \(c\le pR+2L^a\le U\). For all such edges record the smaller interval
\[
                              [l+q,2l-c].
\]
Every choice on a cycle using only these edges lifts at the indicated total. Orient that cycle and subtract the actual turn cost at the head of each edge from its indicated price before taking the edge passage. That cost lies in \([0,q]\), so the passage stays available.

These recorded intervals have lower endpoints exceeding ten times U and signed costs at most \(U+2q\). The [seven-interval comparison](disjoint_rails_loss.md#seven-intervals) excludes a balanced four-clique subdivision in this subgraph. Indeed on a branch of \(\tau\) edges the lower endpoints sum to more than \(10U\tau\), and signed cost is at most \((U+2q)\tau\). Every circuit in that comparison lifts by the preceding subtraction. This is the distinct-pair step of [signed projection](signed_connector_packing.md#interval-connectors), which does not need a power contained in any individual edge menu. By [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/abs/2204.12012), these edges number \(O(|V(J)|)\).

### The remaining edges

All other edges give step-two progressions as in (1) with the selected spokes held at their lows. Fix a common even width w between \(c'p/\log R\) and \(2c'p/\log R\) for a sufficiently small absolute \(c'>0\), shortening the available progressions if necessary. Let \(x_e\) be their starting prices, at most \(C pR^4\). We have \(q\le w/8\) eventually. Group edges by
\[
                 \left\lfloor 8x_e/w\right\rfloor,\qquad
            x_e+\pi_u(e)+\pi_v(e)\pmod2 ,
\]
where \(\pi_u(e),\pi_v(e)\) are the two actual target contact coordinates. There are \(O(R^4\log R)\) groups. In a densest group the edge count per vertex is \(\Omega(R^{14}/\log R)\).

Write \([z,z+w/8)\) for the shared price bin, with z a nonnegative real. A cycle of even length j in this group has an even baseline including its turns by the contact-coordinate parity and the common bit. Its baseline lies between \(jz\) and \(j(z+w/4)\). The independent available steps yield **every even integer** in
\[
                          [j(z+w/4),j(z+w)] .                   \tag{2}
\]
This uses the true realized turn prices, not an assumption that all bin turns have the same parity.

By the same balanced-subdivision theorem there is a balanced subdivision of a clique on at least order \(R^7/\sqrt{\log R}\) vertices in that group. Write \(\tau\) for its branch length. Choose an even k with \(k\ge4+8(z+w)/w\) and \(2k\) at most the clique order. This is possible since \(z/w=O(R^4\log R)\). For every even \(i\in[k,2k]\) the subdivision has a simple cycle of \(j=\tau i\) edges. The intervals (2) overlap because \(i(3w/4)\ge2(z+w/4)\). Their union reaches beyond twice its first lower endpoint and starts above four. Consequently one of the lifted progressions contains a dyadic. This contradiction finishes the separated configuration.

## Long longitudinal distances inside the original ladder

There is a useful localization of the result. Return to an actual nested direct ladder on a cycle at ambient scale M and \(L=\lceil\log_2(2M)\rceil\), as in the application. Consider a matching of additional private spokes at distinct a-tips, now ending on **either rail** at distinct sites. The supports are disjoint except for their indicated contacts with the ladder. Each gives a signed interval of cost at most \(L^a\) as above. Use the longitudinal coordinates of [vacated windows](vacated_windows.md), including intermediate coordinates on each rail gap. Then for every fixed b the number spanning at least \(2^{(\log_2 L)^3}\) longitudinal positions is \(o(M/L^b)\).

To prove this, suppose at least \(M/L^b\) such spokes exist on a subsequence. Take a scale D at least \(2^{(\log_2 L)^3}\) with at least \(c M/L^{b+1}\) spans in \([D,2D)\) by dyadic pigeonhole starting at that numerical lower threshold. Partition the rung indices into intervals of \(\lfloor D/4\rfloor\) consecutive indices. For each interval the assigned source ladder lies entirely between its first and last indices, and every target lies outside it on a rail portion within \(2D\) of one end. Use these outer portions of **both** rails as the target paths, trimming them to exclude all source rail sites. These form at most four paths. Different source intervals are tested separately, so overlapping target portions between tests cause no collision.

Cut the \(O(L^2)\) exceptional edges of [price trimming](route_trim.md) on the original cycle. The sum of remaining rail prices over all the tests, on both local and target parts, is \(O(M)\) by bounded overlap. Thus the number of tests with remaining bill above \(D L^{b+4}\) is \(O(M/(D L^{b+4}))\). Each has only \(O(D)\) matching records, so all such tests together lose \(o(M/L^{b+1})\) records. Among the \(O(M/D)\) other tests one has at least \(c'D/L^{b+1}\) records. The separated configuration applies there with \(N=D\), enlarging the fixed exponent a if necessary. This proves the claim. Contacts on the original caps are handled by the initial exterior application.

These arguments also apply to direct extra edges from distinct high a-tips, after retaining a matching. Each receiving neighbor has degree at most three, so the thinning costs only a constant factor. They give a bound on distant **private** access. A single component with very many contacts can furnish many walks with overlapping open supports. Nor is the remaining longitudinal distance bound polylogarithmic in M. The argument does not yet supply all the windows of the [vacated-degree theorem](vacated_degree.md) or an absolute circumference bound.

## Checks

Run `python -B check_exterior_ladder.py`. The [control](check_exterior_ladder.py) and [receipt](check_exterior_ladder.txt) check disjoint physical track choices, the arithmetic projection with incidence parities, the three-group price comparison and overlapping even ranges. The support trials and arithmetic menus are separate fixtures. The computation does not cover an arbitrary opening, prove the balanced-subdivision input or give a formal certificate.
