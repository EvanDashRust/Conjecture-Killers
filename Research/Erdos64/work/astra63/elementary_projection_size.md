# Explicit estimates for the exceptional-label projection

31 December 2026 UTC. These are elementary auxiliary counting bounds for the [effective deletion estimate](effective_deletion_bound.md). The qualitative linear theorem of Liu and Montgomery is stronger. The point here is to give direct numerical constants independent of its threshold. No minimum-order assumption is needed.

## A breadth-first bound

A simple graph on n sites avoiding every dyadic cycle has at most
\[
                        128n\lceil\log_2(2n)\rceil              \tag{1}
\]
edges for \(n\ge1\). Write \(h=\lceil\log_2(2n)\rceil\). Otherwise keep a bipartite spanning subgraph with at least half the edges and peel low-degree sites, leaving minimum degree at least \(64h\). Take distance layers from one root in this subgraph. At some \(i<h\), the next layer has at most twice the size of the current one; take the first such i. There are no same-layer edges. The edge counts across the preceding and following layer pairs together are at least \(64h\) times the current size. The vertex counts of the two pairs together are at most five times this size, treating the empty preceding layer separately at zero. Some adjacent pair thus has a nonempty subgraph of minimum degree at least \(12h\) by peeling.

Take a longest path \(v_0,\ldots,v_l\) in this last subgraph. The endpoints have every neighbor on the path. In the original breadth-first tree take the lowest common ancestor of the path vertices on the **lower** layer, calling their common height above that ancestor d. There are at least two such vertices, split by the first tree edge from that ancestor. Thus \(1\le d\le h\). Give each of them the color of that first edge. A path of length \(2q\) inside the layer pair between two different colors closes with the tree to length \(2q+2d\). The closing tree path is strictly below the layers except at its ends. Choose \(2q\) to be the next dyadic strictly above \(2d\), minus \(2d\), so \(1\le q\le d\). Consequently every such pair at distance \(2q\) along a simple path in these layers must have the same color.

Let \(\epsilon\) be zero or one so that the colored positions on the longest path are \(2t+\epsilon\). Their colors depend only on \(t\bmod q\); write f for this function. If \(q=1\) we already have a contradiction. Choose two neighbors \(v_{2r_1+1},v_{2r_2+1}\) of \(v_0\) with the first more than \(4q+2\) steps out, both at least \(2q+2\) from the end, and the second more than \(4q+2\) steps after the first. They exist among the \(12h\) neighbors at distinct odd positions, by removing the two end ranges and then the range immediately after the first possible choice.

For either r and each \(0\le t<q\), start at \(2t+\epsilon\), go back to zero, take the chord to \(2r+1\), then go backward to total length \(2q\). The last position is \(2(r+1-q+t)+\epsilon\). The two traversed path pieces are disjoint by the spacing. Thus f has period \(r+1\) for both r, hence also \(r_2-r_1\).

For the two-chord path start **after** the first neighbor at position \(2r_1+1+2t+1-\epsilon\), go back to that neighbor, take the two edges via zero to the second neighbor, and go back along the path for \(2q-2t-3+\epsilon\) edges. This is nonnegative for \(0\le t\le q-2\) and the spacing again ensures simplicity. The start index on the colored progression is \(r_1+t+1-\epsilon\), the last is \(r_2-q+t+2-\epsilon\). Thus f is unchanged by shift \(r_2-r_1+1\) at all but at most one residue. It is unchanged everywhere: the possible last equality follows around the cycle of this shift permutation. The two periods now imply period one, contrary to the split into at least two colors. This proves (1).

## An unbalanced bound

In a simple dyadic-free bipartite graph between K of size k and X of arbitrary size, put \(h=\lceil\log_2(2k)\rceil\) for \(k\ge1\). Then
\[
                  |E|\le |X|+4096k h^2.                         \tag{2}
\]
For each dyadic \(D\le k\) starting with two, consider X sites with degree in \([D,2D)\). Sample K at independent probability \(1/D\). Split D neighbors of each such site into equal halves. The chance that both halves are hit is at least \((1-e^{-1/2})^2>1/8\). Choose one pair of retained neighbors at every hit. These pairs give a simple dyadic-free graph on the sample, since repetition would give a square and any dyadic cycle would lift to twice its length through distinct X sites. Apply (1), with h as the logarithm bound, and average. The number in the indicated degree class is at most \(1024kh/D\). Each costs less than \(2D\) edges. Summing these classes and allowing one edge at every X site gives (2). For empty K the edge count is zero.

The same proofs apply when **edges** of these graphs already represent disjoint-interior physical paths of one common power price; first infer simplicity and dyadic avoidance on the projected graph.
