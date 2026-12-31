# Transfer of nested depth to the unrestricted minimum

31 December 2026 UTC. We keep the one-defect order **N** separate from the unrestricted minimum order **n**. The latter may exceed N. The argument uses two small-side orientations and an extension of a physical estimate to twice the comparison range. None of the coupled price estimates on a large unqualified graph is assumed.

## 1. A local distance charge beyond the comparison

Let Y be a connected dyadic-free simple graph of order \(w\le2N\) with z sites of degree below three. For two distinct sites let d be their distance, A the full simple path menu, u the maximum width of a consecutive interval in A, and \(E(A)=\max_{[a,b]\subseteq A}(b-2a)\). For absolute \(c,C>0\)
\[
 E(A)\ge c d-C\left(z+\sqrt{w\log(2+u/d)}\right).               \tag{1}
\]
Here the permitted order is **twice** N. If N is infinite all finite orders qualify.

Use the [signed escape proof §§2–3](signed_escape_without_width.md#2-costing-independent-geodesic-sections). Here are the order checks. Suppose \(E(A)\le\delta d\) and \(z+R\le\delta d\) with \(R=1+\lceil\log_2(1+u/d)\rceil\) for its sufficiently small absolute constant \(\delta\). The only comparisons in the disjoint-section obstruction are on the individual retained sections, namely damaged margin, ordinary terminal counting and unit variation. In the band construction the sections are vertex-disjoint. Before invoking the obstruction discard **every** one with at least N vertices, at most two sections. They remain fixed on the geodesic for purposes of replacement. Their combined lost length is at most \(2d/(B R)\) with B the large fixed constant there.

Choose B once large enough that the extra loss is below half the uncovered allowance and decrease \(\delta\) as necessary for the other half. The boundary and section charges remain bounded by the estimates before the discard. The simultaneous interpolation, fixed other parts of the shortest path, and width rank use only arithmetic on the retained smaller sections. Thus §3 there still gives \(\Omega(d)\) vertex-disjoint paths of length \(\Omega(d/R)\) and \(w\gg d^2/R\). When instead \(z+R>\delta d\), use \(R\ll\sqrt{wR}\) since \(u\le w\). Together with \(E\ge-d\) this proves (1), without invoking the later edge packing in the escape result.

## 2. The unrestricted order and small starting sides

Let G have minimum degree three or more, no dyadic cycle, and least unrestricted order n if such a graph exists. Then
\[
                              N\le n\le 2N-1.
\]
Indeed a one-defect witness of order N either already works or identifying the two bivalents in separate copies gives the upper bound. G is connected.

First suppose G is 2-connected. Consider a strictly nested list of nonempty connected sets with two distinct exterior vertices each. The [two-vertex result](vertex_nesting.md) applies to every sublist whose largest U satisfies \(|U|+2<N\) and \(|U|\le n-3\). For clarity the only large-order invocation potentially affected in that proof is (3) of [the cap test](all_nested_depth.md#2-a-physical-estimate-with-few-exposed-sites) on the initial exterior, which now follows from (1) above with at most four low sites. All raw networks used for decomposition, the polynomial bound on canonical moves and each one-defect comparison inside the chain are strictly below N by the condition on the first closed support. The counting inequalities use n for the starting volume and do not require \(n=N\).

### Reversing the large sets

Discard at most one occurrence of each order \(N-2,N-1,n-2\). Sets of size at most \(N-3\) remaining have the small-side bound. For the remaining sets U of size at least N write
\[
              B_U=\partial_G U,\qquad V_U=V(G)-(U\cup B_U).
\]
These exteriors have size at least one and at most \(N-3\). They need not be connected. Each component of \(V_U\) has **both** sites of \(B_U\) as its outside neighbors, by 2-connectivity.

For \(U'\subsetneq U\) among these sets we have \(V_U\subseteq V_{U'}\) since closed neighborhoods are nested. Also \(B_U\ne B_{U'}\), since each of U and \(U'\) is an entire component after deleting its own boundary. A site in \(B_U-B_{U'}\) therefore belongs to \(V_{U'}\). It has a neighbor in every component of \(V_U\). Fix one site in the first nonempty \(V_U\) (starting with largest U). Its components in the successive exteriors thus **grow strictly**, with exactly two exterior contacts each. This reversed chain is in the small-side range, proving the same polynomial depth estimate on the large-set part.

## 3. If G has a cutvertex

Let v be one. Each component after removing v, with v and its edges restored, has order at least N. If the degree at v on that side is one then prune v to get the same lower bound even without v. Since \(n\le2N-1\), there are just two sides, of order N each, with \(n=2N-1\). Neither side is full since \(n>N\), so each has exactly one bivalent, v. Each is 2-connected by [the minimum-order argument](terminal_comparison.md#exact-reduction). In particular there is no other cutvertex.

Those U missing v lie in just one block by connectivity and nesting. Their boundary is the same there. Use [two-vertex nesting](vertex_nesting.md) in that block, since they miss v. For U containing v the intersection with each block is connected. If there is only one exterior vertex in that block, it must be the entire omission in the block by 2-connectivity there. Thus when one outside vertex belongs to each block, \(|U|=n-2\), at most one occurrence. Otherwise U includes a whole block. Group by which block is included. On the other block use the increasing exterior components of §2 on the intersections, which have two outside vertices there. The exterior is nonempty except at size \(n-2\) of U. It avoids v, so once again [two-vertex nesting](vertex_nesting.md) applies.

## 4. Consequences

For some absolute \(\delta>0\), in **every unrestricted order-minimum** the following sizes are \(O(n^{1-\delta})\).

* The number of sets in any strictly nested list of nonempty connected sets with two distinct exterior neighbors each.
* The number of original two-edge-cut shores on any strict chain. Indeed G is bridgeless. Each such shore has two outside vertices, unless both cut edges go to a single vertex. That site would have to be a cutvertex since the complement cannot be a singleton by minimum degree. The exceptional shores then lie on a single side of v and are whole components of \(G-v\), so there are at most two.

In fact by (1) every turn at a vertex of degree three in G with G minus that vertex connected lies on a cycle of length \(O(\sqrt{n\log(2+n)})\). Delete the vertex, leaving at most three low sites, and close the remaining path menu with the two specified edges as in [the cycle calculation](all_nested_depth.md#4-summing-without-repeated-payment). In the cutvertex case v has degree four. With least size second, each edge has a cubic endpoint, so this also bounds the size of each series class by \(O(\sqrt{n\log(2+n)})\).

This controls nesting even when the actual unrestricted and one-defect minima differ. There is no constraint in this result on the number of side branches at many unrelated cuts, nor a bound on the order of a single large 3-connected region. The [finite checks](check_true_nested.txt) concern the orientation and cutvertex arguments. The price and asymptotic inputs are written dependencies.
