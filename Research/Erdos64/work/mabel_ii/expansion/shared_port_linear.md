# A separator linear up to subpower loss in the number of distinct contacts per region

2 January 2027 UTC. This extends [the incidence width proof](shared_port_recursion.md) in three directions. The individual label budget can be polynomial, an uncovered exterior can remain at a cost in actual sites, and the separation in X need not pay a second factor for the cost of replacing region names. The proof uses a sparse graph on the deleted labels and weights in the terminal selection.

## 1. Statement

Let X be a connected dyadic-free graph of order n with bisection at \(T=n^{o(1)}\). Choose disjoint nonempty connected induced regions \(U_i\), with no edges between them. Write \(Y_i\) for all actual exterior neighbors of \(U_i\) in X, \(Y=\bigcup_i Y_i\), \(V=Y\cup\bigcup_i U_i\), and
\[
                        R=\max(1,\max_i |Y_i|).
\]
Choose \(D_0\subseteq Y\) meeting every edge in \(X[Y]\). Suppose \(C\subseteq X-V\) is such that each component of \(X-(V\cup C)\) meets at most one vertex of \(V-D_0\) by adjacency. One can take all exterior sites seeing \(V-D_0\) for C. Use
\[
                         J= R+|C|+|D_0|.
\]

Let F be the bipartite incidence graph on \(Y-D_0\) and the region names i. For each i with at least two neighbors in F require the two turn tests (1) and (2) of [the incidence result](shared_port_recursion.md#1-statement) at **every** pair of distinct labels in \(Y_i\), including omitted ones. Thus for some \(1\le m_i\le n+2\) and fixed c independent of the pair, the menu of proper prices at those two labels, with nonempty open part in \(U_i\), satisfies
\[
              d\le c m_i,\qquad m_i\le c p,\qquad
        |A|-1\ge p n^{-o(1)},\qquad 1\in A-A                 \tag{1}
\]
where d and p are its minimum and maximum. The losses are uniform.

Give labels weight one and give each region name an integer weight \(1\le\rho_i\le R\) with \(\rho_i\le m_i n^{o(1)}\) when that name has at least two neighbors in F. Then
\[
       \boxed{\ \min_{\mathcal T}\ \max_{B\in\mathcal T}
                   \sum_{x\in B}\rho_x\ \le J n^{o(1)} .\ }    \tag{2}
\]
Here the minimum is over all tree decompositions of F. One always has the unweighted version.

When \(|Y_i|\le m_i n^{o(1)}\) for every name of degree at least two in F, (2) gives an **actual separator of size \(J n^{o(1)}\)** for any nonnegative mass supported on V. Every remaining component of X meets at most half this mass unless contained in one of the regions. In this assertion a region with no surviving labels can be arbitrarily large.

For example take \(n\le 2N\) with the same strict comparison, private test and proper-count inputs as in [the physical application](shared_port_recursion.md#1-statement). Suppose each relevant \(U_i\) is 2-connected, has \(z_i\) original lows, admits distinct feet at each pair, and satisfies
\[
 |U_i|\ge C_*(1+|Y_i|+z_i),\qquad
 z_i+(1+|Y_i|)\ln(2n)=o(\operatorname{circ}(U_i)).
\]
A sufficiently large fixed \(C_*\) suffices. Then (1) holds at \(m_i=\operatorname{circ}(U_i)+2\) by the same private insertion and the [linear omitted-label cost](shared_cell_count_global.md#1-strengthened-count-and-transverse-version). This example allows polynomial R. A subpower maximum cardinality of \(Y_i\) and of the original low sets still suffices with only the first size inequality. In that case the argument applies at polynomial p and elsewhere the unit alone supplies the needed subpower density.

## 2. A linear exterior bill

Use [the exterior support lemma](shared_port_return.md#1-statement) with its notation F, K, S, \(b=|S|\), \(s=\lceil 2T+1\rceil\). Here F in the lemma denotes a connected ambient graph of order at most n. We can retain a graph \(F_0\) with
\[
       \text{bisection at } O(T^2\ln(2n)),\qquad
       |E(Z)-E(K)|=O((1+b)T^2)                             \tag{3}
\]
on every simple cycle Z of \(F_0\).

Indeed use the same forest and one true path to K per root. On the root set form the simple graph of pairs at distance through \(2s\) in \(F-V(K)\), weighted by that distance. Put \(q=2\lceil\log_2(2n)\rceil\). Consider those edges in order of nondecreasing weight, retaining a pair only if it is still at **unweighted** distance greater than q in the previously retained graph. Every rejected edge of weight d now has a replacement of total weight at most qd. The retained graph has girth greater than \(q+1\), by inspecting the last added edge in a putative short cycle. Its edge count is at most \(2b\). Otherwise removing sites of degree at most two until none remain gives a nonempty subgraph of minimum degree at least three. A breadth-first tree of depth \(q/2\) there has distinct outward children at all levels through that depth by the girth bound, so would contain more than n vertices.

Keep one real shortest exterior path only for each retained pair. The additional edges now total at most \(5sb\). Each local excursion of length d through s in [the transfer proof](shared_port_return.md#2-keep-the-short-connections) is reproduced at cost at most \(7qd\) using the replacements at every root transfer. Every added site remains within \(3s\) of K. Consequently the two estimates \(7s\,d_F(x,y)\) and \(6s+49s^2\) there become \(7qs\,d_F(x,y)\) and \(6s+49qs^2\), giving the first part of (3). The cycle argument still cuts at at most \(2(b+1)\) crossing edges plus the additional edges. Every remaining exterior forest run costs at most \(2s\), proving the second part. The estimates concern simple cycles actually present in the retained graph.

## 3. A robust block for weighted bags

If (2) fails along a sequence, take \(h\ge J n^\epsilon\) for fixed \(\epsilon>0\) such that the left hand side exceeds \(2h\). Replace each vertex x of F by a clique of size \(\rho_x\) with complete joins across the original edges. This graph has minimum maximum bag size equal to the left side of (2). In one direction take all copies in every old occurrence. In the other direction record x in a bag just when all its copies occur there. Its occurrence tree is a nonempty intersection of subtrees by the clique property, and every original edge is covered since the two sets of copies together are a clique.

Apply [the elementary retention test](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) in this auxiliary graph and count its h terminals as integer mass on sites of F. A vertex receives mass at most its weight. After deleting a set of total weight \(t\le h/10\) in F, one component has at least \(h-t\) mass since deleting the corresponding cliques costs precisely t. From now on all paths, blocks and skeletons are in F itself.

For \(t=o(h)\) use the central block \(B(D)\) after deleting D of weight t and its 3-connected skeleton, as in [the block construction](shared_port_recursion.md#3-a-block-that-persists-after-small-deletions). Here each one-joint group has at most \(t+R\) mass, and the joint with this mass assigned has at most \(t+2R\). Each two-contact suppressed part in the weighted block has at most \(t+2R\) assigned mass by restoring its one-joint groups and paying for both contacts. These estimates suffice in the union and nesting arguments there, since \(t+2R=o(h)\). In particular a later block is a subgraph of every ancestral one, and the later anchors are earlier anchors. There are more than three anchors as the total mass per anchor or per pair is \(o(h)\).

Some simple cycle of \(B(D)\) has summed vertex weight \(\gtrsim h\). Indeed a weighted decomposition with every bag below \(h/20\) would have a centroid bag for the assigned terminal mass. Deleting it and D would leave no component of more than half mass, a contradiction as in the unweighted proof. To pass to cycles, use a depth-first tree in the block rooted at any site. At each x use the bag consisting of x and all its proper ancestors adjacent to its rooted subtree. An ancestor belongs along the path to its descendant adjacency, so the bags are connected at each site and cover every edge. If there is an ancestor above the parent in the bag, take the highest such ancestor a and a neighbor y of a in the subtree. The fundamental cycle of ay contains the whole bag. Other bags weigh at most \(2R=o(h)\), proving the assertion.

## 4. Iteration and transfer

Build D using **labels only**, and write \(t=|D|\). Let \(B=B(D)\) and suppose the scales on its region names are at most M. Contract in the original X only the private regions whose names are in B, using the underlying simple graph. As in [the block charge](shared_port_recursion.md#4-the-charge-in-a-surviving-block), the projection has subpower bisection and B is induced. Off B and \(S=C\cup D_0\cup D\) each component meets at most one B site. To check this, a putative path between different B sites, otherwise outside B and avoiding S, cannot use a component off V, by the hypothesis on C. Within V project it to \(F-D\), contracting the remaining private regions. This gives a path with distinct B ends otherwise outside B, contradicting maximality of the block.

Apply (3) at B and S. Every retained simple cycle has at most \((J+t)n^{o(1)}\) ordinary edges, meaning edges incident to no contracted name. Its active turns use actual distinct pairs in the complete \(Y_i\), including possible removed labels. Every choice lifts independently because no other part of the graph uses the contracted region's open sites. The [uniform circuit estimate](shared_port_recursion.md#2-a-uniform-circuit-estimate-in-the-presence-of-exterior-edges) therefore gives
\[
                      \sum_{i\in Z}m_i\le(M+J+t)n^{o(1)}
                                                               \tag{4}
\]
for every simple cycle Z of B, summing over region names.

Choose \(0<\gamma<\epsilon/20\). Start at \(M=n+2\) with no deletions. While \(M>J n^{6\gamma}\), maintain \(t\le J n^{4\gamma+o(1)}\). Mark names with \(m_i>M n^{-\gamma}\). By (4) every cycle of B uses at most \(n^{\gamma+o(1)}\) of these. Apply [the disabling step](shared_port_recursion.md#5-disabling-all-the-most-expensive-names) in the original unexpanded B. Its intermediate deletions cost at most \(n^{4\gamma+o(1)}\) **vertices**, hence total weight at most \(R n^{4\gamma+o(1)}=o(h)\). The weighted block nesting of §3 is all that step requires. Replace every deleted region name by all its F-neighbors at cost at most R apiece. As before, restoration of a name now isolated does not affect the new block. Now decrease M by the factor \(n^\gamma\). There are only \(O_\gamma(1)\) iterations in total, preserving the claimed t bound.

At termination every cycle has summed region scales at most \(J n^{6\gamma+o(1)}\) by (4). Since the cycle alternates names and labels and \(\rho_i\le m_i n^{o(1)}\), the same bound holds for summed vertex weights. This contradicts §3, proving (2).

For the separator assertion choose \(\rho_i=\max(1,|Y_i|)\). Charge the original mass on \(V-D_0\) once to F and use a centroid bag in (2). Delete \(D_0\cup C\) and the labels of that bag, also deleting all true labels of each name in the bag. This costs at most \(J n^{o(1)}\). A region named in the bag is now wholly separated. Every other remaining component with mass projects on F to at most one side of the bag, since off V the surviving portions can meet only a single surviving label each. This proves the assertion.

In particular this covers an arbitrary occurrence count at one high shared site, with no assumption that the same residue or a compatible choice of a moving label is available elsewhere. It still requires (1) at the actual turns. A region whose shared labels split its interior into tiny pieces does not automatically supply those menus.

[Finite checks](shared_port_linear_check.py) and [receipt](shared_port_linear_check.txt) test the sparse weighted root graph, weighted bags against actual fundamental cycles, and the additive budgets.
