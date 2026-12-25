# A row of two-edge passages at a common apex

Work with [folded slots](long_folded_path.md) with the local one-defect tests, allowing variable finite orders. Suppose j consecutive slots in a dyadic-free simultaneous fold have bare through graphs consisting of exactly two edges in series. Write W for the sum of their orders including roots and attachments but excluding z. Then
\[
                                j=O(W^{3/4}).
\]
The anchors need no degree test. The single internal sites, or midpoints, have physical distances \(2|i-i'|\) along the chain.

## Actual midpoint choices

Use a direct label edge where possible, giving type D of price one. Otherwise take one attached component U at the midpoint v. There must be one. It meets z since otherwise retaining U and v, pruning v if a leaf, violates the one-defect test. Keep the edges at U. All U sites have degree at least three. The two sites v,z have degree one or two, by the same test pruning the other if a leaf.

Remove each leaf among v,z, recording the number e of removed leads. If both were removed their inward ends are distinct, since otherwise keeping U and pruning that common neighbor if now a leaf violates the test. The remaining F has distinct terminals of degree at least two and all others of degree at least three. The terminal degrees are exactly two by the comparison. A through price P of F gives physical price \(P+e\) from v to z.

There is always a power price \(p\ge4\) in F. Identify the terminals, merging any duplicate edge and suppressing a possible loop. In the nonadjacent case there is at most one common neighbor by square exclusion. The merger has degree at least three and only the common neighbor can be bivalent. Adjacent bivalent terminals sharing a neighbor are impossible. Removing both would leave just that neighbor deficient, and pruning it if a leaf again gives the contradiction. With adjacent terminals without a common neighbor only the merger can be bivalent. The forced dyadic must open between the two preimages, since two incidences from the same one would already close a physical dyadic. This applies also when one incidence can use either preimage.

Hence the remaining options are as follows.

* Type H offers a power of at least four. Use the merger for \(e=0\), attach a new two-edge path with one fresh bivalent for \(e=2\), or add an edge for \(e=1\) with nonadjacent terminals.
* Type T, the remaining \(e=1\) case with adjacent terminals, offers price two and also \(p+1\) with p a power of at least four.

Every price used is at most the slot order. Spokes at different midpoints are disjoint except at z. Consecutive D's are impossible by square exclusion.

## Alternation and its cost

Let \(L=\lceil\sqrt W\rceil\). Discard from the count at most L slots of order larger than L. At the others take \(a_i=1\) at D, the large power at H and 2 at T. Take a power \(4L<C\le8L\). By the [shifted injection](long_folded_path.md#counting-the-physical-collisions) all entries
\[
                              2i+a_i,\qquad 2i-a_i+C
\]
from retained sites \(i=1,\ldots,j\) are distinct since there are no overlapping spokes. The interval of entries has length at most \(2j+8L\). Nondirect sites give only even entries, so there are at most \(j/2+O(L)\) nondirect sites, including the discarded ones. The full row therefore has at least \(j/2-O(L)\) D's. Since they are never adjacent, only \(O(L)\) row edges have two nondirect ends. Cut at those edges, obtaining \(O(L)\) alternating runs.

For a run of m sites and mass V redo the cutoff at \(L'=\lceil\sqrt V\rceil\). Suppose \(m>2L'+2\). A retained T is impossible. Its option \(p+1\le L'\) and the D at index distance \((p-2)/2\) give the simple cycle
\[
                              (p+1)+(p-2)+1=2p .
\]
That distance is odd and there is room on at least one side within the run. Thus \(m/2-O(L')\) or more retained sites must be H. They have the same index parity and their powers are multiples of four. In the injection redone locally with a power above \(4L'\) and at most \(8L'\), both entries from all such sites have a single common residue modulo four. Hence there are at most \(m/4+O(L')\) such sites. In all cases \(m=O(\sqrt V)\).

Summing by Cauchy–Schwarz gives \(j=O(\sqrt{LW})=O(W^{3/4})\). The extra T price matters. The single abstract assignment \(a_i=2^{v_2(i)}\) works for every row length. For unequal valuations the sum of the two prices and the distance has an odd factor bigger than one after extracting the smaller power. For equal valuations the distance is divisible by four times that power and again there is an odd factor bigger than one. The sum of the assigned prices through j is \(O(j\log(2j))\). This just obstructs a one-price proof. It does not satisfy the degree hypotheses of a physical construction.
