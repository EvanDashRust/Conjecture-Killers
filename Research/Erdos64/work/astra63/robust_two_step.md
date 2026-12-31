# Length two between robust sites also forces a dyadic

31 December 2026 UTC. A finite modular extension of [the three-port buffer](three_port_buffer.md). A real topological link of length two with just one bivalent internal site suffices. No order comparison or chord-price hypothesis is used. In particular the extra four-step correction works even if **none** of the available switches changes a length by two.

## 1. Hypotheses

Use \(n\to\infty,\ t=n^{1/1000},\ Q=\lceil t^{13}\rceil\) and the first power P at least \(10^6Q^2\). Consider a simple physical graph G of order n and vertex expansion at least \(1/t\) on sets of size at most \(n/2\). Call a site of an induced subgraph J robust in J if after any at most two **other** sites of J are removed it lies in the component of size greater than \(|J|/2\).

Suppose every induced J of expansion at least \(1/(2t)\) omitting at most \(t^{83}\) original vertices has one of the following:

* an edge with two distinct robust ends;
* a path of two edges with two distinct robust ends whose middle site has degree two in J.

For all sufficiently large n there is a simple cycle in G of length **exactly P**. In fact the same argument allows any prescribed multiple of four in \([10^6 Q^2,2\cdot10^6 Q^2]\). Equivalently, in a dyadic-free graph with this expansion we may always choose such a J with **neither** kind of link. The trivalence of the ends themselves is not required in the input; what matters is robustness.

## 2. Preparing a fixed number of chains

Let k be a fixed integer such that every sixteen-coloring of the pairs of k indices has a monochromatic set of eight. For an elementary choice use \(k=16^{116}\). Iteratively choose 113 vertices, keeping after each all remaining neighbors of a most frequent color among the current set. There are always enough by the recursion \(N'\ge(N-1)/16\). At least eight chosen vertices used the same color and they give the desired set.

Construct \(kP\) supports, five protected buffers per support as in [three-port buffer §§1–4](three_port_buffer.md#1-hypotheses-and-conclusion). The parameter changes are only fixed factors: \(5kP\le t^{29}\) and \(kPQ<t^{42}\) eventually. Thus the [buffer selection](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports), prunings, joint paths to the three interior buffers, and four connections with two exterior buffers are unchanged. In particular the pruned graph at each step is induced, omits at most \(t^{83}\) sites in all, and retains expansion at least \(1/(2t)\). Use either supplied link with \(p=1\) or \(p=2\), reserving its internal site in the latter case. The pole condition for the latter holds because that site has no J neighbor besides the poles. This gives at every support a common pair of ends, each adjacent to one outside root in a private buffer. Its six actual paths of lengths at most Q, paired in the cited order, have three signed differences \(d_1,d_2,d_3\) summing to \(2p\).

Partition the supports into k lists of P apiece. In the first \(300Q\) supports of each take a most frequent p. There are at least \(150Q\) occurrences. Group them into disjoint triples supplying the same step \(2p\) by [three-port buffer §5](three_port_buffer.md#5-matching-at-linear-cost). Indeed whenever more than \(4(2Q+1)\) remain, the first and second differences of some record both have multiplicity at least three. One can choose the first difference of another and the second of a third, keeping the third difference of this record. This uses one choice at each of three **different** supports. There are at least \(40Q\) such triples. Pair the triples if \(p=1\). Thus at each list at least \(20Q\) independent changes of **four** are available, regardless of the p chosen for another list.

Make one chain per list in the order of the list as in [the short joining proof](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement). Begin with the \(300Q\) supports at the lower aggregate choices, and use fixed other prices. Join the exit of each used support to the entrance of the next using the two outside attachments and a root path of length at most Q, avoiding every support, all other buffers and all earlier joins. Neither first nor last outer attachment of the resulting chain is used yet. The starting length is at most \(300Q(2Q+2)\), below \(P/8-8Q\). Append until first reaching \(P/8-8Q\); each step adds at most \(2Q+2\le3Q\), and fewer than P supports suffice. Write \(L_i\) for the held length. We have
\[
                             P/8-8Q\le L_i<P/8-5Q.
\]
All k chains and their used joins are mutually disjoint. Unused support interiors and the first and last outside buffer of each chain are still protected.

## 3. Reserve a connector for every possible directed transition

For \(i\ne j\) choose a path from the terminal attachment root at the end of chain i to the initial attachment root at the beginning of chain j. Apply the same buffer rule, forbidding all supports, all other buffers and all used joins, and forbidding earlier transition paths outside the two buffers of this request. Add the two indicated attachment edges, giving a connector of length \(c_{ij}\le Q+2\) between the chain ends. It is harmless if two **candidate** connectors sharing a source buffer or destination buffer would meet inside that buffer. For any one cyclic order on distinct chosen chains the required connectors have **pairwise disjoint buffer pairs**, including at consecutive steps since initial and final buffers differ. Thus all their interiors are disjoint, with no visit to any chain or support. The same order exclusions used in the input construction still hold: even charging all \(kPQ\) earlier support sites, \(kP(Q+1)\) sites of joins and \(k^2(Q+1)\) of transition candidates, the forbidden budget off the two requested buffers is below \(t^{43}\) eventually.

Color each unordered pair \(i<j\) by
\[
                  (L_i+c_{ij}\bmod4,\ L_j+c_{ji}\bmod4).
\]
On a homogeneous set of eight, renumbered increasingly, use the cyclic order
\[
                            1,5,2,6,3,7,4,8.
\]
Exactly four transitions increase and four decrease, including the return to 1. Thus the baseline length is divisible by four. It is below P and at least \(P-64Q\) by the eight chain lengths and the connector bound. The four-step choices in just **one** of the eight chains can fill its entire gap to P. This is a single simple cycle in the original graph, using only one realization in each selected support.

For each larger fixed power-of-two increment a the same argument uses \(a^2\) colors, \(2a\) chains in alternating order, altered fixed numerical budgets and a target divisible by a. In particular any fixed finite palette of power-of-two through prices on the indicated robust links can be treated by taking a common power-of-two multiple of all the increments \(2p\). We use only the displayed two-price case here.

## 4. The palette through sixteen

Here are explicit parameters for [the marked density application](marked_girth_density.md). Replace the two allowable links by lengths in \(\{1,2,4,8,16\}\), permitting **any** one of the links in the sense of §2 as long as the packed interior has at most \(4t\) sites with no other exterior neighbor. Assume a link exists at every applicable pruned J as in §1. Use the first dyadic P at least \(10^9Q^2\), and a fixed number k of chains large enough to find a homogeneous set of 64 for \(32^2\) colors by the successive-choice argument. Make \(5kP\) supports at five buffers each, a fixed-factor change allowed by all the orders in §2. At least \(kP\) use one and the same p from this palette; use only these, leaving all the supports protected in the later joins.

Set \(d=2p\), so d divides P. The initial \(300Q\) supports of each chain now all have that p, giving at least \(90Q\) disjoint changes of d by triple selection. Extend each chain to first reach \(P/(2d)-8Q\), still strictly below \(P/(2d)-5Q\). Color by the two directed residues modulo d and take a homogeneous set of \(2d\) chains. Use the cycle \(1,d+1,2,d+2,\ldots,d,2d\), with d forward and d backward transitions. Its baseline is divisible by d, with gap to P between zero and \(16dQ\). Thus the changes on one chain again suffice. These actual crossings each use just one protected link, and the complete connection choice uses different first and last buffers at every chain.
