# A separator for an optimal cycle packing at fixed length scale

31 December 2026 UTC. This sharpens [the connector argument](polynomial_cycle_packing.md#4-small-to-large-connectors) by removing the logarithm of the ambient order. It is finite graph theory and uses no one-defect, degree or excluded-length hypothesis. The charge used to choose the packing is much smaller than an individual eligible cycle length.

## 1. Statement

In an arbitrary finite simple graph on n sites, take M a sufficiently large integer, set
\[
                    c=M^{7/8},\qquad w=\lfloor c/10^4\rfloor,
\]
and maximize \(\sum_C (|C|-c)\) over vertex-disjoint cycles of length at least M. Call the cycles with lengths in \([M,M^{9/8})\) small and the others large. Write R for the union of the small cycles. There is a set S of
\[
                              O(n/M^{1/3})                     \tag{1}
\]
sites such that every component of \(G-S\) meets at most one of the small cycles. The large cycles are not removed as a group. The separator may hit any of the cycles, and is allowed to contain arbitrary sites elsewhere in the graph.

First use [the earlier bin calculation](polynomial_cycle_packing.md#3-small-to-small-connectors). There are \(k\le n/M\) small cycles. In cyclic order on each cycle use successive w-site bins with only a possible final shorter one. The maximum number K of bins on a small cycle is \(O(M^{1/4})\). A collection of vertex-disjoint connectors between different small cycles, avoiding every optimizing cycle internally, has size
\[
                              O(k K^2)=O(n/M^{1/2}).
\]
Indeed one selected bin per small cycle still forces a forest, since \(rw<(r-1)c\) for every integer \(r\ge2\).

It remains to count disjoint small-to-large connectors, distinct on the large cycles as well as the small ones. We give the additional argument, including why a simple circuit using the same large cycle many times can still be useful.

## 2. An ordered graph of large bins

As in [the first surgery](polynomial_cycle_packing.md#4-small-to-large-connectors), select one random bin per small cycle and one of five colors of the large bins, with bins one or two steps apart on a large cycle given different colors. For a fixed outcome keep the connectors at selected bins on both sides. Between one small cycle and any single large bin there is at most one such connector. Two would insert the two long complementary arcs into one cycle and save c at a cost of at most \(2w\).

At each small cycle with at least two remaining connectors we may choose one pair thereof or leave this cycle unused. Build a graph F on the b selected large bins with one edge per chosen pair, joining its two large bins by the two connectors and the long complementary arc of the small cycle. Use the linear order of real incident sites along each large bin to order its incident edges in F. Each order is taken in one consistent orientation around its own large cycle. Distinct incident edges correspond to different sites. The pairs chosen at distinct small cycles are independent.

For **every** such choice F has at most \(20 b\) edges. To see this, consider a simple circuit of r edges in F, allowing parallel pairs. At every large bin it uses, remove the short closed gap between the two connector tips, keeping the tips for the new joins. As before the remaining large segments have length at least w thanks to the coloring. Call u the number of large cycles touched, and f the number of new simple cycles after the surgery. Every new cycle uses a small complementary arc and a large segment, so each has length at least M. There were \(r+u\) old cycles and \(f\le r\). Hence by optimality
\[
                           c(r+u-f)\le 2rw.                    \tag{2}
\]
The possible increase in length from the connectors is harmless. In particular F has girth at least \(c/(2w)\ge5000\), so F is simple.

Orient this circuit either way. At an incident bin write plus if the incoming connector tip precedes the outgoing one in its order, minus otherwise. Call an edge mismatched if these two signs differ at its ends. Equivalently its two tips in the two large gaps are either both earlier tips or both later tips. This last rule does not require orienting the circuit.

An edge contributing the only small arc of one new cycle cannot be mismatched. Indeed the remaining segment of that cycle follows a large host from a later cut tip to an earlier cut tip or conversely. Thus an edge with two earlier or two later tips is in a new cycle using at least two small arcs. A new cycle with j small arcs for \(j\ge2\) uses at most \(j\le2(j-1)\) mismatched edges. Summing over the f new cycles gives
\[
                     \#\text{mismatches}\le 2(r-f)
                                      \le 4rw/c.               \tag{3}
\]

## 3. Random pairings and simple circuits

Suppose F has more than \(20b\) edges. Delete a subset of a spanning forest to make the remaining graph J even. For example, in each tree inspect the leaves towards the root, deleting the parent edge just when needed to make the current degree even. The degrees of the roots then agree by parity. Thus \(e=|E(J)|>19b\), writing e for the edge count.

Independently at each nonisolated bin pair the remaining incident edges uniformly at random. At an edge's incidence call it earlier or later relative to its mate. The probability of either status is at least \(1/4\) on the middle positions of the incident order, meaning at least \((d-1)/4\) of the other d−1 edges on either side at a vertex of degree d. There are at least \(d/2-2\) such positions. Consequently at least \((e-2b)/2\) edges have one such incidence. Statuses at the ends of any edge are independent, so its probability of mismatch is at least \(1/4\) if one incidence is of this kind. Some pairing therefore has at least \((e-2b)/8>e/10\) mismatches.

The pairing decomposes J into closed trails. When a trail revisits a vertex internally, split there into two closed trails. This is just a change of two pairs at that vertex, affecting the mismatch status of at most four edges. The final simple circuits are edge-disjoint and number at most \(e/5000\) by girth. Thus fewer than \(4e/5000\) mismatches can be lost. But by (3) the final circuits altogether can have at most \(4we/c\le4e/10^4\) mismatches, a contradiction. This proves the bound for every graph F of §2.

## 4. Retaining all scales of incidence

Continue at this fixed bin selection. For each integer \(2\le j\le w\) consider the small cycles with at least j selected connectors. Sample each of the b selected large bins independently with probability \(1/j\). Every considered small cycle has at least two sampled neighbors with probability bounded below absolutely, since its neighbors are distinct. For example, split j neighbors into two groups of sizes at least \(j/3\) and use the probability that each group is hit.

Whenever possible choose one pair at such a small cycle with both ends sampled. The resulting graph is a graph F as in §2 on the sampled bins, so its number of edges is at most twenty times the number of sampled bins. Thus there are \(O(b/j)\) such small cycles. No small cycle can have more than w selected connectors, by distinctness of tips in its selected bin. Summing the tail bound shows there are \(O(k+b\log(2w))\) kept connectors. Before thinning by the bins, each connector had probability at least \(1/(5K)\) of surviving. Since \(b=O(n/w)\), the original rank is
\[
                    O(K(k+(n/w)\log(2w)))=O(n/M^{1/2}).
\]

Finally use the vertex nonzero-path theorem of [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf) with the small-cycle names as distinct potential values on R, as in [Vivian 444 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/017a8eec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-444.md). A nonzero path has tips on different small cycles. If needed trim to consecutive visits to two different small cycles, then truncate at the first large cycle it hits. Thus a vertex-disjoint family has size \(O(n/M^{1/2})\) by the two connector tests. The theorem gives a hitting set of order \(O(n/M^{1/2})\), sufficient for (1). Every component after deletion can meet only one small cycle, since a path between distinct ones contains a nonzero path. This last invocation replaces a logarithm of the number of small cycles in the earlier proof.

[Finite controls](check_global_cycle_cut.py) with [receipt](check_global_cycle_cut.txt) check the incidence signs for the simultaneous surgery, the splitting losses, and the sampling inequalities. The last theorem invocation uses Theorem 1.1 of the linked paper, which gives a transversal of size at most twice the packing number.
