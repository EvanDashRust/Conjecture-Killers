# A robust double-cover obstruction in the same graphs

Use the actual finite examples of [the multiple-scale support obstruction](scale_support_barrier.md). Here \(G\) is 3-connected and cubic, has order \(n\), has arbitrarily large **prescribed** girth, and has circumference \(c\le C P_*^\gamma\), with \(n\) between \(19P_*/8\) and \(5P_*/2\), \(\gamma=\log_9 8<1\). The bottom part \(Q\) has fixed order \(b\), depending on the girth request. The examples do contain a dyadic cycle of smaller order. We show that [double-cover witnesses](double_cover.md) can coexist with the large affine families where no simple physical cycle is possible at the tested scale.

## Claim

Take the bipartite double cover with vertices \(v_0,v_1\) over each physical vertex \(v\), and edges \(u_0v_1,u_1v_0\) over each physical edge \(uv\). Remove at most \(j\) objects, each one an arbitrary lifted incidence, one vertex copy, or even both copies of an arbitrary vertex. For every even \(\ell\) in
\[
                   300b^2\le\ell\le
                   6\,\frac{n/(9b)-j}{1+2j}                         \tag{1}
\]
there is a simple cycle of length \(\ell\) in the surviving cover. Its projection repeats names. In particular it is not a simple cycle in \(G\), and for \(\ell>c\) there is no simple cycle of that length anywhere in \(G\).

For any fixed \(\gamma<\eta<\theta<1\), choose any power of two \(P\in[P_*^\eta,P_*^\theta]\). For all sufficiently large examples both \(P,2P\) are covered by (1) even at \(j=\lfloor P_*^{1-\theta}/(10b)\rfloor\). Indeed the upper endpoint is asymptotically at least \((95/12)P_*^\theta\), using \(n>19P_*/8\). Meanwhile \(P/c\to\infty\). By [the affine result](scale_support_barrier.md#the-affine-guarantees), simultaneously at every one of these orders the large sets of physical even supports span the global even-length space even after edge deletions, and still meet every consistent system of the specified number of affine tests. None is a single circuit.

Thus in this range a common set of physical names hitting the repetitions of every such cover cycle must have cardinality greater than \(j\). We can avoid all those prescribed names completely. In fact the construction below gives many physically disjoint projected supports at each short enough scale by selecting disjoint subtrees. No assertion concerns all graph minima or all smaller scales.

## Cycles linked along a tree

The following direct construction explains why simplicity in the double cover is much weaker than physical simplicity, even with the parity of repeated positions imposed.

Take a tree \(T\) on \(t\ge2\) vertices. At each vertex \(v\) put a physical simple cycle \(C_v\) of parity \(\deg_T v\bmod2\), with these cycles vertex-disjoint. Represent each tree edge by a physical path between the corresponding cycles. Require disjoint interiors off the cycles, and distinct attachment sites for different paths at each cycle. Then there is a simple cycle in the bipartite double cover of length
\[
                              \sum_v |C_v|+2\sum_e |P_e|.           \tag{2}
\]
Root the tree and traverse each cycle once. At each attachment to a child go down its path, traverse that subtree, then come back on the same path and continue the parent cycle. This is an even closed walk by the degree sum. Only sites along the tree paths, including their two attachments, occur twice in its cyclic list. The two occurrences of one such site on a connecting path are separated by an odd number of steps. Indeed on the side toward the corresponding child, all path costs enter twice, including any partial length to the attachment, and the sum of the cycle lengths has parity the sum of degrees of the vertices on that side of the tree cut. Exactly one tree edge leaves this side, giving odd parity. Thus the two occurrences use different sheets and the lift is simple. This argument also handles a single edge between two cycles.

## Implementation in a three-port substitution

Before the last substitution of the [Petersen part](scale_support_barrier.md#three-port-substitution-and-the-short-cycles-relative-to-the-order) and the final insertion of \(Q\), there is a connected cubic graph \(M\) on \(N=n/(9b)\) vertices. Each site of \(M\) is now represented by a nine-site Petersen part with a separate \(Q\) at each site. Call this a cell. Each link between cells is one real edge.

In a cell with \(d=1,2,3\) selected external links, take a Petersen-part cycle meeting their ports. Use a nine-cycle for \(d=1,3\), and a six-cycle for \(d=2\). Here are explicit choices. Use a pentagon \(0,1,2,3,4\) and a step-two pentagon \(5,6,7,8,9\) joined at corresponding positions. Delete vertex zero. The ports are \(1,4,5\).
\[
\begin{array}{c|l}
d=1,3 & 9,7,5,8,6,1,2,3,4\\
\{1,4\}&9,6,1,2,3,4\\
\{1,5\}&8,6,1,2,7,5\\
\{4,5\}&9,7,5,8,3,4
\end{array}
\]
In the last three rows the displayed pair gives the selected external ports. Close each list by its last-to-first edge.

At each visited site take an internal \(Q\)-path between its two required ports. They lie in the same bipartition class since \(Q\) came from a bipartite graph by deleting their common neighbor. Thus the internal cost is even and the actual cycle has the desired parity. For a selected external link its end in its own \(Q\) is a third port. Connect it to the cycle transit by a path stopped at first hit, trivial if already on that transit. Distinct connections in the cell use distinct \(Q\)'s. These choices give exactly the geometry needed in (2).

At least one visited \(Q\) has no selected external link. It supplies two internal transit lengths differing by two. In detail, \(Q\) is 2-connected as a one-vertex deletion of a 3-connected graph. Its only bivalents are its three ports. It is simple and square-free since the girth retained at the last step is at least eight. Apply [the fixed-pair step theorem](fixed_two_spare_step.md) to the two required ports. The difference must be two by bipartiteness. This cited input is independent of any order minimum or growing embedded hypotheses. Different cells can use their changes independently.

For a fixed tree on cell sites let \(B(T)\) be (2) taking the lower choice of the indicated two options per cell. Make the choices once for each cell and each possible set of active links, so an unchanged set at a site always has the same option. Retaining the tree edges only, we obtain every even length in
\[
                              [B(T),B(T)+2t].                       \tag{3}
\]
The contribution at one cell to \(B(T)\), excluding the intercell edges, is at most \(15b\). Its cycle has at most \(9b\) vertices and at most three connecting stubs each contribute at most \(2b\). Its cycle has at least six edges, so
\[
                       6t\le B(T)\le(15b+2)t .
\]

## The interval after deletions

For each erased object mark a single cell, choosing the cell of either endpoint for an erased edge. Remove the marked sites from \(M\). A largest surviving component has size \(s\ge(N-j)/(1+2j)\) since each removal increases the component count by at most two. No chosen cycle at its surviving sites or selected link between them uses an erased object.

In this component grow a sequence of trees \(T_t\) by adding one new site with one new tree edge at a time. Starting with two sites, each step changes the choices at just one old cell. Thus
\[
                          |B(T_{t+1})-B(T_t)|\le30b+2.
\]
For \(t\ge16b+2\) the even intervals in (3) overlap between steps. If the range in (1) is nonempty then \(s\ge 16b+2\), the first such lower endpoint is at most \(300b^2\), and the last upper endpoint is at least \(6s\). This proves (1). All witnesses traverse at least one link in both directions, so they all have repeated physical names.

For the disjointness assertion, for each fixed even \(\ell\ge300b^2\) set \(m_0=\lceil\ell/6\rceil\). In any connected graph of maximum degree three with at least \(m_0\) vertices, root a spanning tree at a leaf. Take a deepest vertex with at least \(m_0\) descendants counting itself. Its subtree has fewer than \(2m_0\) sites. Remove this subtree, keeping a connected tree of the remaining sites, and repeat. The root has at most one child throughout. This yields at least \((N-m_0)/(2m_0)\) disjoint connected sets when applied to the original graph \(M\). Use (3) within each set as above. The construction lies in disjoint cells, so even the projected physical supports from different sets are disjoint.
