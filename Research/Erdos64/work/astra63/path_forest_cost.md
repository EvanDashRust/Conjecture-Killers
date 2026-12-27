# Controlling a whole packing by its unweighted counterpart

**Finite tree argument.** Let G be a finite simple graph with nonnegative edge costs \(p_e\). Assume
\[
                       \sum_{e\in C}p_e\le L |C|
\]
for every simple cycle C. Write \(M_h\) for the maximum number of sites covered by at most h disjoint simple paths in G, allowing trivial paths. For **any** such family, the total cost of its edges that are not bridges in G satisfies
\[
                \sum_{e\text{ selected, nonbridge}}p_e
                              \le 100 L M_h .                    \tag{1}
\]
In particular a maximum-price packing, counting one site per path plus its edges at actual slot maxima, has weight comparable to \(M_h\) when each price is at least one, L is fixed and there are no bridges. An arbitrary bridge cannot be charged by the cycle hypothesis.

## Connecting the chosen paths

Work first within one connected component containing b chosen paths. Write M for the maximum coverage using b paths in this component. A family of at most \(ab\) paths covers at most aM sites by partition into groups, for any positive integer a. Join the chosen paths into a tree T by at most \(b-1\) additional paths, each with ends in distinct current parts and interior off the entire current union. Such a path is obtained by walking between parts in the connected graph and trimming. The added interiors are disjoint, so T has at most \(3M\) edges, counting each added path by its interior size plus one. Its leaves are among the at most 2b original path ends. The case of a single site is vacuous.

Divide T into its maximal chains with internal vertices of tree degree two. The number g of chains is at most \(4b\), by summing degrees in the suppressed tree. We shall keep enough edges outside T that every nonbridge tree edge stays on a cycle, at cost \(O(M)\) **in edge count**.

## Covering chains

Treat a component of \(G-V(T)\) with all of its incidences to T as one piece, and each chord between tree sites as another piece. The contacts of a piece are its tree sites. For any chain I project each contact onto its nearest point of I in the tree. The interval between the extreme projections covers exactly the edges of I separated by some two contacts of the piece. Every nonbridge edge of T occurs in some such interval. Indeed a bypass in G of the cut made by deleting the tree edge must have a subpath outside the tree edges between opposite sides.

On each chain select a longest positive interval touching its first end, and one touching its other end, whenever such intervals occur. This includes intervals covering the whole chain, even when both contacts are elsewhere. For each selection request just the two contacts witnessing the extreme projections. There are at most \(2g\) requests. For chosen chord pieces keep the chord. In each other selected piece keep the required incidence edges and a minimal tree inside its open component connecting their inward ends. These paths can overlap. They suffice because we need each tree edge on a circuit individually.

There are at most \(4g\) incidence or chord edges. The internal trees have at most \(4g\) leaves in total, ignoring isolated vertices for edge counting. Suppress degree-two chains as before. There are at most \(8g\) such chains, and their open interiors are disjoint paths. Hence they cost at most \(32M+8g\) edges. This last estimate is for the union inside the pieces and avoids charging the same long path once per request.

For all remaining required edges on a chain, only intervals with both ends strictly internal need be used. Every contact of such a piece is on that same chain, since the internal sites have tree degree two. A positive interval of this type therefore belongs to only one chain. Choose an inclusion-minimal family covering the remaining required edges there. None of its intervals contains another, and no three have a common site. Indeed in order by left ends their right ends increase, and the two outside intervals meeting at even one site would cover all the middle interval's edges. Alternating in this order gives two classes of disjoint closed spans.

For each interval take one simple passage between its extreme contacts within the piece. In one color simultaneously replace the spans by their passages on each chain. The resulting paths are disjoint after removing their two end sites per chain. This follows from the disjoint chain interiors and the fact that each piece is used only once in this step. Hence the added passages for both colors cost at most \(2(4M+g)\) edges.

The total edge count kept, including T, is at most
\[
                3M+4g+32M+8g+2(4M+g)\le 99M .
\]
Every selected nonbridge is on a simple cycle in this union by the interval coverage. Take a uniform even edge subset of the union and decompose into edge-disjoint cycles. Each nonbridge has inclusion probability one half by toggling a cycle and each bridge has probability zero. Summing the assumed bound and averaging proves (1) in this component. The sum over components of their respective M's is at most \(M_h\), since their maximizing path systems are disjoint with at most h paths altogether.

## Why just maximizing price can lose the logical sites

Take the path on \(x_0,\ldots,x_t\), \(t\ge3\), with each edge priced \(10s\), \(s\ge2\). For each \(0\le i\le t-2\) add a private s-edge path from \(x_i\) to \(x_{i+2}\) with all its edges priced one. This is simple and 2-connected since the path with the distance-two chords is 2-connected and subdivisions preserve it.

On a cycle each expensive edge crosses its own index cut. A second crossing requires a fully used added path, which can pay for at most two cuts. Thus with j expensive edges and k complete added paths, \(j\le2k\). Every cycle has mean price at most 21. On an open simple path \(j+k\le t\) by counting the visits to original sites. At most two additional paths can be used partially at the ends. Its price is at most
\[
                            10st-9sk+2(s-1).
\]
The original path costs \(10st\). Thus any maximizer uses no complete added path and has at most \(t+1+2(s-1)\) sites. Yet visiting the even-indexed sites in order and the odd ones in reverse, with a single unit-index jump between the lists, covers at least \((t-1)s\) sites. Let both parameters grow. This refutes a uniform coverage fraction for a price maximizer under the mean circuit bound alone. The control lacks the 3-connectivity, degree and interval hypotheses of the application.

## Positive excess over a path forest

Another useful finite statement concerns Q, a union of at most h disjoint base paths, and paths joining distinct base sites, with private interiors off Q and edges private off Q. Endpoint sites may repeat. Except for at most \(h-1\) of the added paths,
\[
          \sum_R\left(\sum_{e\in R}p_e/L-|E(R)|\right)_+
                              \le |E(Q)|                        \tag{2}
\]
for positive L. Take just the positive paths in the union with Q. Upon contracting the base paths they give a multigraph on at most h nodes. Ignore the bridges of that multigraph. Every remaining path is on a circuit in the uncontracted union. Even-set averaging there proves (2), with the ignored paths omitted, because all nonbridge edges outside Q are paid only once. This includes joining sites on the same base path.

More generally let private approaches join Q to disjoint connected regions, meeting them just at their ends and meeting Q just at their starts. Inside each region use a tree joining the arrivals. If each region has at least two arrivals and no others are included, the number of approaches not on circuits is at most \(2h\). Contract each base path and each region tree. Contract the nonbridge components of the resulting bipartite multigraph. A node of the forest with no base path is a single region and still has degree at least two. To obtain the stated bound, use the fact that every edge of the original bipartite multigraph has a base end. A more precise proof follows. Each bridge reaches a base vertex at its base end. A region incident to a nonbridge belongs to a component already containing a base vertex. The remaining regions are isolated before the bridges are restored, each with degree at least two in the forest. With at most h other nodes the forest has at most \(h-1\) such isolated regions of degree at least two, and at most \(2h-2\) edges. Thus every approach except the indicated exceptions lies on a cycle and the same even-set sum can be used, with the total order of the region trees included in the bill.

Run `python -B check_path_forest_cost.py` to reproduce [the finite checks](check_path_forest_cost.py) and compare [the receipt](check_path_forest_cost.txt). The checks concern the tree covering and bridge statements. The packing application is separate.
