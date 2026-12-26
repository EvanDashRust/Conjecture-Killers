# Many compatible turns on one simple cycle

Here is a deterministic statement on local orders. It will be used with an independent physical route at each visited site. The walk used in the count **is not** the object lifted.

Give each vertex of a finite simple graph a linear order on its incident edges, independently. On a cycle, at an end of an edge e write 1 if e is the **later** of the two cycle edges there, and 0 otherwise. For each edge prescribe either equality or inequality of its two end bits, arbitrarily and independently of all orders. Call e good on this cycle if its prescription is met.

**Lemma.** For any integer \(K\ge 128\), minimum degree at least \(32K\) guarantees a simple cycle of length at least \(K+1\) with at least \(1/64\) of its edges good. In particular, for fixed K an average degree bound suffices, by peeling. The same proof works in a loopless multigraph if the number of incidences at any vertex going to any set of at most K neighbors is at most a fraction \(1/32\) of its degree, assuming positive degrees.

## Counting the bad walks

Consider directed walks of length l edges, weighted by the product of reciprocal degrees at their \(l-1\) internal steps. Start with unit weight on each directed first edge. Only consider walks never taking the same edge immediately back. At each internal vertex compare the entering edge with the exiting edge, writing + if the latter is later and − otherwise. On a strictly internal edge, its two end bits are determined by the two successive signs. The bits agree just when the signs change. Count good edges at these \(l-2\) positions.

Fix a proposed good/bad pattern on those positions. Given the entering edge, the preceding sign and its required good/bad decision, there is exactly one allowable sign for the next turn. Work on directed edge states, each with an extra sign. Permuting the two signs separately for each directed edge prepares the required sign at the next turn. At the vertex of degree d the corresponding transition on that sign is a strict upper or lower triangle of ones divided by d, using the same incidence order on rows and columns. Its Euclidean operator norm is at most its Frobenius norm
\[
             \sqrt{d(d-1)/2}/d\le 2^{-1/2}.
\]
The vertex and sign blocks are disjoint on both input and output. The sign permutation preserves norm, including when the prescription varies with the edge. At the first turn allow either sign by starting with ones on both sign channels, without the permutation. Sum both channels at the end. Thus by Cauchy–Schwarz the total weight of walks for that pattern is at most
\[
                         4|E|\,2^{-(l-1)/2}.
\]
For large l the number of patterns with at most \(l/20\) good positions is at most \(2^{l/3}\), by the binomial bound with binary entropy \(H(1/20)<1/3\). The total weight of all such walks is \(O(|E|2^{-l/6})\).

## Loop removal with bounded loss

Maintain a stack which is the simple path resulting from erasing loops so far. At every step forbid the last K vertices of the stack, or all if shorter. All extensions to other sites are allowed. If an extension hits a remaining stack site, erase the closed suffix, retaining the hit site. The resulting simple cycle has at least \(K+1\) edges. In this description the last K sites include the current site. The erased suffix contains at least K edges before adding the closing edge.

There is a detail concerning the just-erased edge. Its reverse need not be blocked by the new stack. Also forbid that reverse, including after an erasure. The union of forbidden **neighbors** still has size at most K since the current site is not a neighbor. Thus the permitted walks have total weight at least \(2|E|(31/32)^{l-1}\), starting at any directed first edge.

In a path cut out a contiguous simple closed section, leaving a shorter path and recording a cycle. Good counts for strictly internal edges outside the section are unchanged except possibly for the one just before and the one just after it. Inside the section every edge not touching the cut retains its comparisons. Hence the original count is at most the two new counts plus four, counting all positions on the cycle. Apply this inequality at the first erasure, including the as-yet unprocessed suffix in the walk, then iterate. On these intermediate walks allow a repeated edge at a turn and define its sign arbitrarily by a fixed rule. The only potentially altered comparisons are still the ones at the cut. Recorded cycles and the final stack have no such tie.

There are at most \(l/(K+1)\) erasures and at most \(|V|\) residual stack edges. If every recorded cycle had fewer than a fraction \(1/64\) good, each permitted walk would have at most
\[
                   l/64+4l/(K+1)+|V|<l/20
\]
good positions for sufficiently large l, since \(K\ge128\). This contradicts the two weight estimates as \(31/32>2^{-1/6}\). This proves the lemma.

The simple graph or bounded concentration caveat matters. Two vertices with arbitrarily many parallel edges in reversed orders have no equality-good edge on any digon. The argument also does not imply a second cycle through a prescribed set of mandatory edges. It provides a positive fraction of usable turns on a **simple** logical cycle, allowing all the other turns to take their fallback routes.
