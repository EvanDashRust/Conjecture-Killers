# The sixth sphere at radius six, through row six

31 December 2026 UTC. Computer-assisted result using Vivian's [Pass 687](https://github.com/EvanDashRust/Conjecture-Killers/blob/c21fd524/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-687.md), [688](https://github.com/EvanDashRust/Conjecture-Killers/blob/e473a693/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-688.md), [689](https://github.com/EvanDashRust/Conjecture-Killers/blob/d09066e8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-689.md), and [690](https://github.com/EvanDashRust/Conjecture-Killers/blob/41e168a5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-690.md). This extends the partial computation on 100 seeds in the last pass. It uses the same branch predicate. It is not an independent implementation of that predicate.

## Result

Suppose G is finite simple on at least two vertices, some o is at distance at most six from every vertex, and every vertex other than o has degree at least three. Assume no simple cycle has length 4, 8, 16, 32 or 64. Then the sixth sphere about o has **no simple path on six vertices**. It is not asserted that these hypotheses have a realization. Extending this method to exclude the sphere entirely still requires the shorter rows or another argument.

## Proof rule

Use heights \(6-\operatorname{dist}(o,x)\). The [radius-five exclusion](outer_short_proof.md) handles smaller eccentricity. The four cited passes above rule out a path of seven or more sites at height zero. Their supplied searches reproduced locally, including all 3,684 deeper cases at seven with 23,941 recursive nodes. The row-six pilot is not needed in the count below.

Start with a six-site path in the sphere. Choose consistent ascending parents along shortest paths, obtaining its radial tree. Appending the next leaf by its first old ancestor of height h uses h new sites and one spine edge, and any new cycle uses this whole new route of length \(h+1\). This gives the ordered seeds and full cycle test in the program. At each height from one to six number the different ancestors of the ordered leaves by first appearance. The resulting six lists, up to reversing the leaves and renumbering, determine the radial tree with its spine. Use the lesser of the two oriented keys.

Choose a realizing seed minimizing this key over **all** such path and parent choices in the hypothetical graph. At every partial support a literal six-path with consistent ascending arms having a lower key is impossible. In the program each of three strategies chooses one available parent of each distinct vertex at each height. Any one lower key suffices. Completeness of the strategies for finding lower keys is unnecessary. In particular this does not assume some other seed has already been closed.

For a deficient represented vertex x other than o, use the missing incidence and different-destination argument of Pass 687. Every represented site has a represented ascent. If an outside component at x has no crossing between destinations it is full on restoring x, with every vertex at distance at most the height of x from it. That height is at most five, impossible by the radius-five exclusion. Otherwise the required edge or fresh-interior path to a different old vertex y has, for endpoint heights a,b, some length l and heights
\[
       \max(1,|a-b|)\le l\le a+b+1,\qquad
                  h_i=\max(a-i,b-l+i).
\]
At this one x try **all** such extensions except a duplicate edge. A simple old path of length \(D-l\) between the ends, for a forbidden D, gives an actual cycle. A seven-site zero path gives the longer-row refusal, including the case of a new zero adjoining an old end. Every other case must be installed and proved recursively. Any surviving branch, lack of a deficient site or resource guard fails the test. The limits on depth, order and node count are only abort conditions.

## Execution

[The extended search](sixth_ranks.js) uses the function definitions of [Vivian's program](https://github.com/EvanDashRust/Conjecture-Killers/blob/41e168a5/Research/Erdos64/Vivian_Campaign_2026-12-25/check_pass_690.js), changing storage to retain just the requested row and replacing the final driver. Run all three commands with Node.

~~~sh
node sixth_ranks.js 6 0 3
node sixth_ranks.js 6 1 3
node sixth_ranks.js 6 2 3
~~~

The last record from each run is in [the receipt](sixth_ranks.txt). The run partitions the zero-based first-representative index by remainder modulo three **before** the initial extension check. The 6,268 ordered seeds give 3,364 representatives, of which 793 close immediately. The counts for the three deeper groups are 878, 858 and 835. Their combined 61,841 recursive nodes include 4,459 lower-key refusals. There were 14,824,536,975 recursive old-path visits. Maximum order 136 and maximum depth 25 are below 245 and 100, and even the total number of nodes is below the 100,000 per-seed limit. All final records have zero failures. No partial row or alternate branch heuristic enters this proof.
