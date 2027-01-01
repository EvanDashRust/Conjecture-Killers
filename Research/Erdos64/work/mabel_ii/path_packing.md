# Triple cycles for a packing of paths

1 January 2027 UTC. Finite graph theorem. The constants here are convenient integers. All cycles and paths are vertex-simple. Different cycles in one packing may share vertices.

## 1. Result

Let G be finite, simple and 3-vertex-connected. Designate an arbitrary set F of edges. Let \(\nu\) be the maximum number of F edges covered by **edge-disjoint** cycles each containing at least three F edges. For every family of p pairwise vertex-disjoint paths, writing m for the number of F edges on the paths, we have
\[
                   m\le 10000p+40004\nu .                         \tag{1}
\]
One may compute \(\nu\) with just the on-path designations, retaining the rest of the graph as ordinary edges. There is no length, degree, girth or spacing condition. In particular any proposed toll \(x\ge0\) with \(x(C)\ge |C\cap F|\) on every triple cycle must have total at least \((m-10000p)/40004\). This controls many paths at **one** cost even if joining each to a return independently would use the same outside edges many times.

The stronger matching conclusion at arbitrary degree and the scope of marked openings are in [the reduction](transversal.md) and [the layer calculation](layers.md). The theorem here uses full connectivity. A price on a restored marker, if used, has to come from a separate terminal estimate.

### The prescribed edge fact

[Yu and Zickfeld, Lemma 2.1, p. 4](https://yu.math.gatech.edu/Papers/hajos6.pdf#page=4) state and prove the three-independent-edge criterion attributed there to Lovász, Exercise 6.67. In a 3-connected graph the obstruction is precisely deletion disconnecting the graph. Necessity follows also from edge connectivity and even intersection with a cut. With two edges meeting at v and the third missing v, delete v. The 2-connected remainder has a path between the two other ends through the third edge. This follows by adding an edge between those ends and prescribing two edges on a cycle, with the trivial one-edge path allowed. Restore v. Thus the only additional obstruction is a common vertex.

In fact **among four distinct edges not all incident with one vertex, at least three of the four triples lie on cycles**, separately. Two different obstructing cuts sharing two edges have a nonempty two-edge cut as symmetric difference. Two obstructing stars would have the same center by simplicity. A nonstar cut triple must be independent by the preceding path argument, so cannot share two edges with a star triple. These counts also give a test inside a 3-connected torso as long as every used virtual edge is legitimately expanded.

We use the following elementary form. If a vertex set U of size at least four stays mutually connected on its surviving vertices after any two or fewer vertex deletions, four actual edges on U without one common end give a triple cycle. Indeed, at a separation of order at most two keep the side containing U, add a missing edge on the separator if two sites have a path with interior in the discarded side, and discard that side's open vertices. No vertices of U are lost. Mutual connectivity persists by projecting paths after any two deletions. Any simple cycle in the smaller graph lifts by substituting the one added edge if used, with all prescribed real edges retained. Iterate until 3-connected. This argument needs no simultaneous lift of different cycles using the same virtual edge.

## 2. A sparse set of detours

First take r disjoint paths \(P_i\), each bearing exactly \(K=10000\) designated edges. Number the sites of each by the count of designated edges passed from its start, called the coordinate. Multiple sites can have one coordinate. Say i is far if some connected component of \(G-V(P_i)\) has contacts on \(P_i\) whose coordinates differ by at least \(D=123\), or if a chord does. Choose one such pair per far path.

We will preserve a detour for every chosen pair in a single subgraph that includes the paths and has at most \(8r\) incidences from them to other edges, counted at path sites. A detour has the chosen ends with its interior avoiding **its own** path. It can use the other paths.

Construct a simple graph B on indices of the paths. Two indices are adjacent if there is a joining edge or a connecting path with interior outside the whole list. It is connected. After removing i, its components on remaining indices are exactly those supplied by \(G-V(P_i)\), by reading successive path visits and using connectivity of the paths. Choose a spanning tree T of B. For each i add enough B edges to reconnect each component of \(B-i\) in \(T-i\), at most \(\max(0,d_T(i)-1)\) added edges. Their union with T has at most \(2r\) edges. For each keep one actual joining path, spending at most \(4r\) incidences.

For the chosen pair on each far path retain the chord, or a path through the specified component if it contains no other listed path. Otherwise go from each of the two contacts through its indicated edge to that component and on to the first hit of a different listed path. Keep the two pieces, with at most four new incidences in total. Their two other paths can be joined avoiding i using the sparse graph and the retained paths. The resulting walk off \(P_i\) between its two contacts contains the required simple detour by erasing repetitions. Keep only the union just described. Intersections of the different witnesses do not cost more incidences. No walk is used as a cycle.

At most \(8r/41\) indices have more than 40 incidences. At every remaining far index the subpath between its chosen contacts is cut by the retained contacts into at most 41 segments. One segment contains at least three designated edges. It lies on an actual cycle via the detour, and its internal sites have degree two in the union. In a uniform binary even edge subset of that union its first edge occurs with probability one half by toggling this cycle. When this happens the entire segment lies on **one** cycle of any decomposition into edge-disjoint simple cycles, by those degree-two sites. Keep only cycles with at least three designations. If there are a such indices, expectation gives \(\nu\ge3a/2\). Neither the number of routes supplied by the spanning tree nor their congestion is used for this charge.

## 3. When all detours are local

For i not far let \(Y_i\) consist of \(P_i\), its chords and all components of \(G-V(P_i)\) containing no other listed path, with their edges back to \(P_i\). These private graphs are vertex-disjoint. A vertex off the list in a retained component for i can reach \(P_i\) without any other path, so lies in a discarded component for every other index.

The number of discarded components for i equals the component count of \(B-i\) and is at most \(d_T(i)\) for \(r\ge2\). For \(r=1\) it is zero. Thus at most \(2r/9\) indices discard more than eight components. On a remaining nonfar path each discarded component contacts a coordinate interval of at most D integers. Avoid at most eight such intervals. Some consecutive set of at least
\[
                \left\lceil(10001-8D)/9\right\rceil > 990
\]
coordinates remains. In it take the endpoints U of four successive designated edges in the middle, leaving space on **each** side for three pairwise disjoint consecutive buffers each of \(D+1\) coordinates. Such a buffer is the whole subpath of sites with those coordinates. Its ends are separated by at least D.

The surviving sites of U stay mutually connected in \(Y_i\) after any set S of at most two vertex deletions. Choose a buffer on the left and one on the right missing S. Each is connected in \(Y_i-S\). In \(G-S\) take a simple path between two surviving sites of U and record its visits to \(P_i\). Successive visits change coordinate by less than D, including across a chord or a single off-path component. Every portion through a discarded component has both contacts strictly to the left of the left buffer or strictly to the right of the right buffer. It cannot connect the two sides since its span is less than D. Hence every excursion of the recorded path from between the buffers to beyond them and back has to pass the **same** buffer on departure and return, unless it visits the region between the buffers again first. Equivalently, replace the portion between the first and last visits to the left buffer by its subpath, when visited, then do this on the right. This gives a walk using only \(Y_i-S\), since neither outer part can now be entered and left. Simplifying gives the required connection.

The four edges have no common end and have at least five endpoints together. Section 1 applied in \(Y_i\) supplies one genuine triple cycle for each of these b indices. Thus \(\nu\ge3b\). We have \(a+b\ge(1-8/41-2/9)r>r/2\). Taking the better family already gives \(\nu\ge r/4\). We do not combine the two families.

On an arbitrary list of p paths, take successive vertex-disjoint subpaths ending when the K-th designation has been reached and restart at the next vertex. Lose at most one further designation per completed group and fewer than K per final portion. Thus \(m\le (K+1)r+Kp\), proving (1).

## 4. A useful extension to disjoint ears

Write \(C_0=40004\). Let p disjoint paths be fixed in the full graph. Suppose j mutually **vertex-disjoint including ends** paths with distinct endpoints on that list each use an F edge. Their interiors are off the list. Then
\[
                              j=O(p+\nu).                       \tag{2}
\]
Here and below the constants are absolute. We give the extraction to avoid a dependence on the number of pairs of paths.

Let \(K=10000\) and take \(h=2K\). Choose a fixed integer \(M_0>(2h)^4+4\). If at least \(M_0\) such paths join two disjoint subpaths, ordering them on the two rails gives an increasing or decreasing subsequence of h by the elementary monotone subsequence bound. Traverse the h paths in this order, moving along alternating rails between successive endpoints. This is one simple path, with at least h designations. With \(M_0\) paths having both ends on one subpath, consider their intervals between ends. Either h of the intervals are pairwise disjoint, when one can replace the corresponding portions of the rail, or fewer than h sites stab all intervals, by greedy selection of earliest right endpoints. Some one point stabs at least \(M_0/h\) intervals. Drop the one possible endpoint hit and apply the two-rail argument on either side of that point. The obtained path always stays on the indicated subpaths and the chosen ears.

Cut the p paths into disjoint bins each incident to at most \(L=100M_0\) ends by using L successive ends per full bin. There are \(b\le p+2j/L\) bins. For each **distinct** pair of different bins joined by one of our paths choose one such path. A simple cycle in this projection lifts by using one internal path per visited bin. Edge-disjoint cycles in the projection might reuse the same bin portions, so we perform the averaging after lifting.

On the union of **all** selected paths and the disjoint bin subpaths, every selected path belonging to a nonbridge edge of the simple projection is cyclic by one such lift. A selected path has all its internal degrees two. Any simple cycle containing it projects after contracting bins to a closed trail in the simple graph of bins, with no selected edge repeated. The trail has at least three edges, and so the original simple cycle has at least three F edges. Use a uniform even subset in the **actual union**. Every nonbridge path is included with probability one half and belongs to one simple cycle of any decomposition. Thus there are at most \(2\nu+b\) distinct nonloop pairs, including bridges.

Take a maximal bin-disjoint collection of pairs (loops allowed) with at least \(M_0\) members each. If there are t pairs, §4's constructions give t mutually disjoint simple paths with at least \(2Kt\) marks in total. By (1), \(t\le C_0\nu/K\). At most \(2Lt\) ears touch their bins. All other pairs, including loops, contribute at most \(M_0(2\nu+2b)\). Consequently
\[
                   j\le 2LC_0\nu/K+M_0(2\nu+2p+4j/L).
\]
Absorb \(4M_0j/L\). This proves (2) including when some of the base paths are single vertices.

The proof of (2) also shows why a simple quotient circuit and edge-disjointness of its lifts are different requirements. The only averaging used for a packing was inside a graph of actual edges.
