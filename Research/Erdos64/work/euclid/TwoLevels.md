# Two transverse joins give small cuts throughout a low hull

2 January 2027 UTC. This is the step from the metric packing of [AmplifiedSlabs](AmplifiedSlabs.md) to **one physical set of separators** for all the heights together. The arithmetic of the cut is independent of the finite spread inputs. An application to one-direction prices appears in [MarkedSpread](MarkedSpread.md).

## 1. A local cut

Use the low-graph data G,s,t,d,k,W of [MovingSlabs](MovingSlabs.md). Every site lies on some route of price at most \(d+k\) and the next W prices are missing. Use the same functions \(h=d_G(s,\cdot),\ f=d-d_G(\cdot,t)\), satisfying \(h-k\le f\le h\). Fix an integer \(L\ge10(k+1)\). For
\[
                      j=i+1400L\le d,\qquad i\ge0
\]
assume that every proper crossing of \(A_i=\{h\le i\}, B_j=\{f\ge j\}\) has cost at most \(j-i+k\). It suffices that \(W\ge10^4 L\), by MovingSlabs §2 applied at this width, or that **every** s,t price in G is at most \(d+k\).

Take a largest vertex-disjoint list of paths from \(A_i\) to \(B_j\), with capacity one also on side sites. Trim to proper crossings. Call them rails, each oriented from the first side to the second. Every rail starts at height i, ends at height in \([j,j+k]\) and has total length in excess of its h displacement at most k. All steps have nonnegative excess. Thus an appearance on one rail more than k higher than another appearance has to come later. The same holds on any proper crossing.

Use the two levels
\[
                    q_0=i+300L,\qquad q_1=i+900L .
\]
On each rail choose one site of each exact h level. For each level use a graph on the rail names. Join two names when there is a path between the rails, with interior missing the entire rail list and all h values in \([q_b-100L,q_b+100L]\) at that level b. A physical edge is allowed. Such paths are entirely off both sides.

There is no three-name path using the upper graph then the lower graph. Otherwise start on the first rail, take its upper join onto the middle rail, go backwards to the lower join on that rail and then exit on the third rail. The two joins are in disjoint height ranges and their interiors miss all rails. All three rails are disjoint. This is a simple proper crossing with an h drop of at least \(400L\), which is impossible.

At a name of positive degree in both graphs, the upper and lower neighbor sets must therefore be the **same singleton**. The partner obeys the identical constraint. The names of positive degree in both thus come in mutually isolated pairs. Split the names as follows.

* Take all names isolated at the lower level and one per such pair. They are independent in the lower graph.
* From the remaining names outside the pairs take those isolated at the upper level. This takes every still uncovered name outside the pairs and is independent in the upper graph.

Use the sampled sites at the indicated level. If two chosen sites of one level were at distance at most \(100L\), a shortest connecting path would stay in that height range. Reading its consecutive rail hits connects their names by edges of the level graph. For the first list the endpoints are in different **components**, since they are isolated or from different isolated pairs. For the second list they are isolated. Both cases are impossible. The levels themselves are separated. Thus from r disjoint crossings we have at least \(r/2\) sites at pairwise distance greater than \(100L\) in **G**.

By Menger there is a site cut of size r between the stated sides. An inclusion-minimal such cut has all its sites in the height range \([i,j+k]\), since each is the sole cut hit on some path, which can be trimmed to a proper crossing still using that site. This argument treats disjointness at the actual endpoints.

## 2. The common cut

Take every \(i=2000L b\) for integers \(b\ge0\) for which \(j\le d\). The selected sites of §1 in different bands together still form a packing. Write \(\mathcal P\) for the maximum cardinality at that separation in G. The sum of cut sizes is at most \(2\mathcal P\). Take S to be their union together with s,t. Each component of \(G-S\) has h range at most \(4000L\). Otherwise some tested i is at least its minimum height and has \(i+1400L+k\) at most its maximum. That component meets both sides of the test, which is impossible. This argument uses \(h\le d+k\) even when the maximum of h exceeds d.

Consequently for \(L\ge10^{40}(k+1)^2\) with \(10^{10}L\le\min(d,W)\), in a simple dyadic-free graph of order at most N,
\[
                           |S|\ll 1+z/L ,
\]
where z counts the sites of degree below three. At strict order below N with the computer-assisted site-deficit input of [CompactExterior §1](CompactExterior.md#1-a-connected-representative-for-any-contact-list), \(L\ge10^{40}(k+1)\) suffices. In both cases this follows directly from AmplifiedSlabs. **If the entire terminal spread is at most k**, W can be taken as large as necessary, and for \(d<10^{10}L\) take \(S=\{s,t\}\) with h range at most \(10^{10}L+k\). Thus under the full spread assumption the conclusion with \(O(L)\) range has no lower guard on d.

## 3. Restore the exposed sites without counting an entire star

For each component of \(G-S\) group it according to the bin of its minimum h, with bins of length \(C L\) for a fixed integer C bounding the ranges in units L. In one bin retain **all** those components with every incident edge, including the actual endpoints in S. Take the connected components of this union as the tests U. Leave edges internal to S out. In each test the height range is at most \(2CL+2\). Write \(S_U=V(U)\cap S\). Then
\[
                    \sum_U |S_U|\le 4|S|,\qquad
                    \sum_U z_U\le z+4|S|.
\]
Indeed in one bin a reused cut site joins the touched components and occurs just once. By unit height changes it can occur in at most four bins. Outside S every ordinary site keeps its entire G star in precisely one test. Here \(z_U\) counts all sites of degree below three in U. Each U has at least one cut site by connectedness of G.

In the ordinary block and articulation tree of U each leaf block, if there are several blocks, contains a **nonarticulation** site of \(S_U\). Otherwise its interior outside its one joint retains full incidences, has neither terminal and cannot be visited by a simple s,t path in G. This uses the through coverage at each ordinary site, even in a block consisting of one bridge. Thus the number of leaves, branch nodes and maximal chains without branching in the tree are all \(O(|S_U|)\), treating a single block separately.

A physical graph obtained by merging the cut sites is never tested. The bound on cut occurrences, the h range and the bound on the number of chains hold for the same family with all open stars restored.
