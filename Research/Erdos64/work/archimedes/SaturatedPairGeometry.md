# Extracting two real shores at one physical pair

These are **finite** reductions at the one-defect vertex minimum. The first extraction does not require a series assumption, bounded degree, a large terminal gap, or a long exterior interval. A later variant marks bounded adjustable networks and needs the corresponding local input. All prices here are unrestricted physical lengths unless an explicit cutoff is imposed.

## 1. A minimum balanced cut cannot have only small components

Let \(S\) be a minimum half-balanced separator in H, \(h=|S|\le n/8\). The larger-h case would already pay the desired bound. Write the components of \(H-S\) in decreasing order \(C_1,\ldots,C_m\), with sizes \(w_i\) and label counts \(k_i=|\partial_H C_i|\). There are at least two. At each \(s\in S\),
\[
                         \sum_{i:s\in\partial C_i}w_i
                                      \ \ge\ \lfloor n/2\rfloor .        \tag{1}
\]
Indeed restoring just s must violate balance. On the other hand, **deleting \(C_1\) from H** must leave some label with at most two remaining incidences. Otherwise the retained graph, possibly disconnected, has the required degrees, with at most the original defect. This gives
\[
                     w_1+2w_2\ge\lfloor n/2\rfloor,\qquad
                     w_1\ge\lfloor n/2\rfloor/3 .                      \tag{2}
\]
No bound on the total degree of the labels was used.

Also \(m\le3h\). Use the physical deletion weight of M/radial_return.md. For each \(C_i\), deleting it requires some remaining vertex u to lose at least \(\deg_H u-r_u+1\) incidences, with \(r_q=2\) at the defect if present and three elsewhere. Charge the sum of lost incidences divided by these thresholds to S. Each component costs at least one and the total available weight at an S site is at most three. Hence \(w_2\ge(n/2-h)/(3h-1)\ge n/(8h)\).

Choose T inclusion-minimal **inside S** separating \(C_1,C_2\) in H. The two components U,V of \(H-T\) containing them each meet **all** of T, since restoring any one site must connect them. Thus \(2\le t=|T|\le h\). We have
\[
                         |U|\ge\lfloor n/2\rfloor/3,\qquad
                         |V|\ge n/(8h).                               \tag{3}
\]
Their open stars are intact on adjoining the actual T incidences. Each closed test has order strictly below N, since it omits the other nonempty component. Only one side at most can contain the defect internally.

A degree-sensitive choice is also possible. Put \(b=\sum k_i\le\sum_{s\in S}\deg s\). Components with \(w_i<n k_i/(4b)\) together have weight at most \(n/4\). At least two other components remain, since \(n-h-n/4>n/2\). Use these two in the same construction. The initial separator can be taken inside **either** label list. For simultaneous size control use a minimum-cardinality subset of S separating the two, so \(t\le\min(k_i,k_j)\). Then
\[
                          \min(|U|,|V|)/t\ge n/(4b).                    \tag{4}
\]
This prices label occurrences, which may be cheaper than the degree sum. Equations (3) and (4) are separate choices.

## 2. The actual pair that carries mass on both sides

For each side W, take any list of \(m_W\) different ordinary sites (or one site per disjoint marked support). On a pair \(x,y\in T\) count \(a_W(x,y)\), the number of listed sites that can occur **individually** on a proper x,y passage through W. The path may depend on the site and uses no other T site.

**Claim.** For each listed site v, the eligible pairs are the edges of a complete multipartite graph on T with at least two nonempty parts. Indeed consider two routes from v through W to two different labels, disjoint except at v. These are equivalent to a simple proper passage through v. All labels are reachable. In the graph on W with incidence edges to T, use labels only as final sites, for example by directing those edges out of W. A failure for x,y is equivalent by vertex Menger to a single site other than v blocking every route to both. It cannot itself be a label, since a route to the other label avoids it. This is an equivalence relation after adding the diagonal. For transitivity take a blocker for x,y and another for y,z. They occur on any simple route from v to y. The earlier one blocks the later one from v, since otherwise one could continue along the suffix to y and erase loops. It therefore blocks all three. Finally there is an eligible pair. In the graph with a new terminal attached beyond the labels there cannot be one blocking vertex for v to all labels by 2-connectivity of H, since W has no other exits. The same statement follows by a two-fan from v to T.

Every spanning tree on T crosses each listed site's partition. In particular the sum of \(a_W\) over any such tree is at least \(m_W\). Thus the graph of pairs with \(a_W<m_W/(t-1)\) is disconnected. Take one nontrivial cut across which **all pairs** have the opposite inequality. Two nontrivial cuts of a common complete graph share a crossing pair. Indeed if every crossing of the first lay within a class of the second, that connected spanning bipartite graph would make the second cut trivial.

Consequently a **single** pair x,y satisfies both
\[
                  a_U(x,y)\ge m_U/(t-1),\qquad
                  a_V(x,y)\ge m_V/(t-1).                              \tag{5}
\]
All choices on the two sides combine in a genuine cycle because the two interiors are disjoint. No auxiliary adjacency, cycle length bound or path disjointness **within** a list was assumed. In particular taking all sites and (3) gives \(\Omega(n/h)\) on one side and \(\Omega(n/h^2)\) on the other. Under (4) both counts are at least \(n/(4b)\).

**Relation to the original demand problem.** T is a physical subseparator, not necessarily balanced. Its components may include other sites of S. If the original grouped shores put \(C_1,C_2\) on opposite sides, put the lists just in those components to obtain old cross-shore endpoints. There is such a linear grouping. Keep \(C_1\) alone on one side and the other components on the other. Then (2) gives the required linear sizes. Every constructed cycle visits x,y, but it may meet other S sites. The pair is a legal **broad** charge for the old cut and an exact first-exit pair for the new one. This does not prove it is the overfull pair of a particular fixed matching, and the product in (5) need not be a positive fraction of the original complete product. For fresh component choices in (4), put the two chosen components on opposite sides and distribute the remaining components to the lighter side. A final smaller side below \(n/8\) would force the larger side above \(3n/4\), impossible since the final imbalance is at most \(n/2\).

## 3. A stronger simultaneous price and volume test

A possible issue in (5) is that many different vertices might be served by paths of bounded *maximum* at a frequently reused pair. The following bound treats **all** cheap pairs together, even for unbounded t.

Let W be one component off T and keep its full T incidences. For \(J\ge2\) let \(L_J\) be the set of ordinary sites lying on any proper path at any pair whose largest proper price is at most J. Then
\[
                \boxed{|L_J|\le B_J\,t,\qquad
                     B_J=100(J+2)4^{4J+6}.}                         \tag{6}
\]
This uses the actual minimum. A short witness at a pair of unbounded maximum does not count as a cheap pair.

**Block geometry.** Use the incidence tree of W with all actual sites and all block centers, including bridges. For each cheap pair e take the hull of all ordinary neighbors of its two labels. This is the union of the tree routes between a neighbor of one and a neighbor of the other, allowing coincidence. Adjoin **all site neighbors of each included block center** to form a subtree \(D_e\). Its actual sites are exactly the sites on proper passages for the pair. Within a nonbridge block any site can be included in a simple passage between its indicated entrance and exit. Conversely the block tree forces the route. The claim also holds for a singleton W.

For any two feet of these labels, the greatest W-path length between them is at most \(2J\). For opposite labels this follows by appending the two terminal edges. For feet of the same label apply the triangle inequality for greatest simple path lengths via any foot of the other. This inequality follows by taking a longest route and approaching it to first contact from the third site, then using its two arcs separately. It includes coincident feet. Thus tree distance between feet is at most \(4J\) and each \(D_e\) has diameter at most \(4J+2\). For each of its block centers, some traversal between two different sites of the block has maximum at most J, by extending it to an actual proper passage with its two fixed ends. Here and below maximum refers to the maximum over all traversals between those two sites.

**A small spine.** For each label incident to a cheap pair select one representative ordinary foot. Let F be the subtree spanning those at most t sites. Skip the argument if there is no cheap pair. Every \(D_e\) contains a selected foot in F. The union of all \(D_e\) meets F at \(O(Jt)\) nodes. To see this, suppress degree-two nodes of F that are not selected. The remaining tree has at most \(2t\) vertices and \(2t\) edges. Only the first and last \(4J+3\) positions of a suppressed segment can be within \(4J+2\) of a selected site. This bounds the total by \(40(J+2)t\), including the one-site case. Mark exactly the actual sites of F in this union and call them Y.

Call a center or site active if it belongs to at least one \(D_e\). Off F the active portion in every branch is ancestor closed toward F, since each \(D_e\) contains a selected site there. Thus off the marked sites, any component containing active sites is one of two types. It lies in a branch at an active F site, or it uses branches at one active F block center together with that block minus Y. To pass farther along F one would have to use a marked site. In particular an edge of a block not in the union does not join two distinct active sites off Y. Inactive portions in such a component can hang from only a single active site each. This follows directly in the tree, since going away from F there is no active node below an inactive one. Unmarked parts of F disjoint from the union cannot attach off Y to an active branch. These facts concern paths off T as well.

**Depth of the active part.** In each type take the central block or the first block of the branch as root, working initially with the blocks intact. There is an ancestor forest on its active sites with every edge between comparable sites and height at most \(4J+6\) vertices. Here are the path costs for this assertion. A single block has height at most \(J+1\) by the [two-terminal height construction](DetourBridge.md#2-bc-radial-suffices-without-changing-the-ambient-graph), also for a bridge. It can start at any one entrance at cost at most one extra site, by removing that site from the forest and putting it above all roots.

For each nonroot block with further active blocks below, take its parent joint as first terminal and select, among joints leading to active child blocks, one minimizing the maximum simple passage from that first terminal. The resulting rooted height contribution **after** the entrance is at most this chosen maximum by the same construction. Glue the child trees at their own joints. On any downward sequence of block centers, one \(D_e\) containing the last center contains all preceding centers back to the root by the path to its foot in F. The path between first and last centers extends at both ends to a path between ordinary feet defining this hull. In particular every internal block is traversed from its actual parent joint to its actual exit joint on that path. These actual maxima sum to at most \(2J\), by the two-foot bound and independent concatenation in the block tree. The individually minimized contributions are no larger. Extend the list to a terminal active block if necessary. The first and last blocks cost at most \(J+2\) each. Restricting the ancestor order to active sites off Y can only reduce height.

**Payment.** Include with each active site the inactive branches belonging just to it. These connected pieces need no depth bound. For any descendant set of active sites delete it with all its assigned branches. Its outside neighbors lie among T, Y and the ancestor chain, since different incomparable subtrees have no edge between them. The true deletion weight from §1 is at least one for each nonempty descendant set. The summed root weights are at most \(3(t+|Y|)\). The summed child weights at a node are at most the parent weight plus three, since only the active parent site itself can supply new incidences to children. Thus the total number of active sites off Y is at most \((t+|Y|)(4^{4J+6}-1)\), proving (6). In particular an unbounded number of incidences to a single label cannot cause a separate linear charge per pair.

## 4. Two simultaneously large systems

Discard from the marking list on each side the sites counted in (6). Whenever \(m_U,m_V\ge2B_J t\), the spanning-tree proof yields a common pair with both maxima **above J** and at least \(m_U/(2(t-1)),m_V/(2(t-1))\) individually accessible markers respectively. In (3) this works at every fixed J if \(h=o(\sqrt n)\). If \(h\le n^{1/2-\epsilon}\), one can take \(J=c_\epsilon\ln n\) for a sufficiently small fixed \(c_\epsilon>0\). At (4) use \(b=o(n)\) instead. These are simultaneous price and count lower bounds.

For adjustable markers fix k before any order limit. Under M/finite_private.md, take disjoint nonadjacent bounded open supports in each original component \(C_i\), marking all its T or S contacts and the possible defect. Greedy selection marks each preceding support and its contacts. When \(w_i\gg k_i+1\) with diverging ratio this supplies \(\Omega_k(w_i)\) markers in \(C_i\), as the support orders are bounded at that fixed k. Use one ordinary site per network. Visiting it on a proper path forces a through passage between the two network contacts, since its open stars are private and the terminals of the request are outside the network. All k unit changes are available on a suitable passage. In (3) one may instead select in U,V with only t contacts if one does not require endpoints in the two original components. With \(h=o(\sqrt n)\) both choices have ample order. The two-shore choices are independent with x,y fixed. See [TwoShoreMenus](TwoShoreMenus.md) for the price, phase and substitution consequences.

No rate for the *number* of different prices follows just from the number of markers. The lemma forces actual large maxima at the same contact pair under the indicated slack. It does not yet place their attainable prices in complementary dyadic phases.
