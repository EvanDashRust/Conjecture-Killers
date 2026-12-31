# A proportional matching between two node-well-linked sets at arbitrary treewidth

31 December 2026 UTC. Proposed finite strengthening of [the two-cluster lemma](two_linked_clusters.md). The reference argument for cluster splitting is [Chuzhoy, Improved Bounds for the Excluded Grid Theorem, Theorem 6.3 and §7](https://arxiv.org/pdf/1602.02629). The claim here is only about two new sets, not the simultaneous preservation and cross-linkage of additional prescribed subsets in that theorem.

## 1. Result

There is an absolute \(\alpha>0\) such that every finite simple graph of sufficiently large treewidth t admits **two disjoint vertex sets X,Y and a matching of at least \(\alpha t\) edges between them**, whose respective tip sets are node-well-linked within \(G[X]\) and \(G[Y]\). All matched edges are genuine edges of the original graph. No bound on order, degree, or longest path relative to treewidth is required.

The proof uses two changes to [the bounded-ratio argument](two_linked_clusters.md). We spell out the order of deductions to avoid any circular use of the boundary-size estimate.

## 2. Before finding the cluster

First assume 2-degeneracy. Choose the initial terminal set T by [§1](two_linked_clusters.md#1-statement-and-terminology) at \(a=1\) and reference n=t, with fixed separation bound c. Its size is comparable to t. Take the graph H spanning and edge-minimal for this same bound on T.

We can now use the first assertion of [§3](two_linked_clusters.md#3-the-internal-boundary-reaches-the-exterior-terminals) **immediately**, on any vertex set \(\Gamma\) having fixed bound h in H. To recall precisely what its proof needs, suppose a separator Z of size \(z<|\Gamma|/(10h)\) leaves an open side M disjoint from T with at least half the \(\Gamma\) vertices. Minimize M. For \(|\Gamma|\ge10\), the no-internal-edge case is excluded by isolating \(\lfloor|\Gamma|/4\rfloor\) members with that same cut if necessary. For an internal edge use a violating separation for T after removing it and the two restored corners of §3. This gives two closed subsets covering M, each with \(\Gamma\) mass at most \(hz\), impossible. This proof uses only edge-minimality, the two separation bounds, and sufficiently large \(|\Gamma|\). It does not use the size or construction of a smaller boundary, and (1) for \(\Gamma\) in any \(H[S]\) implies it also in H.

In particular
\[
                           |\Gamma|\le10h|T|                       \tag{1}
\]
whenever \(|\Gamma|\ge10\). Otherwise take **T itself** as Z, and the whole remainder as the open first side. This also gives a direct test of the natural scale in this minimal graph.

Now choose the inclusion-minimal \(S_0\) of [§2](two_linked_clusters.md#2-finding-a-small-but-internally-linked-boundary). Apply (1) to \(\Gamma(S_0)\) with \(h=c_0=\max(100,c)\). This replaces the only use of the depth-first path bound there. The number of balanced shrinkages required is at most \(1+\log_{10/9}(10 c_0/\rho)\), an **absolute constant**. The rest of that section, including deleting one site with at most two internal neighbors when a balanced test fails, gives a boundary with both upper and lower linear size bounds and a fixed absolute separation bound. [Sections 3–4](two_linked_clusters.md#3-the-internal-boundary-reaches-the-exterior-terminals) now apply to that actual boundary, obtaining the matching and the two node-well-linked sides with an absolute proportional count. This proves the 2-degenerate case.

## 3. From subdivisions back to the original graph

In an arbitrary graph G replace every edge by two edges with its own new middle vertex. This graph is 2-degenerate and its treewidth is at least t by contraction. Apply §2 to it. On at least half the matching edges the endpoint in the first cluster is an original vertex. Exchange the side names if needed, and keep precisely such a submatching. Write X and Y now for the original vertices in the two disjoint clusters. The retained first tips are distinct sites \(x_i\in X\). Their matching partners \(z_i\) in the second cluster are inserted vertices. Use a list of size at least four, which is possible at sufficiently large t.

The degree of \(z_i\) within the second cluster is at most one, since its other neighbor \(x_i\) is absent. It must have a neighbor \(y_i\in Y\) by well-linkedness. These neighbors are all distinct. If \(y_i=y_j\) for \(i\ne j\), the two tips \(z_i,z_j\) cannot link disjointly to two other retained tips. The original edges \(x_i y_i\) thus form a matching. Within the first cluster suppress the inserted vertices on linking paths between its original tips. In the second cluster strip the pendant tips off the required paths, and then suppress the inserted vertices. In each case vertex-disjoint paths become vertex-disjoint paths on the corresponding original vertices. The paths in the second cluster join precisely the designated distinct \(y_i\), since each pendant edge was compulsory. This proves §1.

## 4. Consequences

First, if the maximum simple path order is p, the [shortening and pruning](bounded_rank_treewidth.md#3-shortening-with-arbitrary-path-intersections) now give \(\Omega(t)\) actual terminals and proper terminal paths of length \(O(p/t)\) having disjoint rate at least \(1/2\) across **every** split. To see this directly, keep \(m=\Omega(t)\) matched names. A split of smaller size s on the X tips gives s disjoint paths via the Y side and their two matching edges. For \(D=\lceil100p/m\rceil\), fewer than \(m/50\) can have length above D by the [exterior matching test](linked_matching_traversal.md). All have internally avoided X. Prune on terminal endpoints only at the one-half threshold as in that proof. This improves the two variable-ratio powers in the earlier statement.

Second, the two induced subgraphs have treewidth \(\Omega(t)\) each by the weighted centroid test on the matching tips. Thus the proof gives two vertex-disjoint large-width subgraphs. Iteration yields a constant \(A<\infty\) such that h pairwise vertex-disjoint subgraphs of width at least r are available whenever the width of G is at least \(A h^A r\), for positive integers h,r: carry a fixed fraction of the width at each of \(\lceil\log_2 h\rceil\) levels, enlarging A to cover the fixed threshold. One can retain just the connected component containing the linked tips at any step. This is a structural consequence only, with no algorithm, no optimized exponent and no claim of priority for a general partition result. For comparison see [Chekuri and Chuzhoy, Large-Treewidth Graph Decompositions and Applications](https://arxiv.org/abs/1304.1577).

The treewidth application to qualified openings only needs the earlier bounded-ratio case. The argument here does not strengthen its physical price hypotheses.

[Local checks](check_treewidth_extensions.py) and [receipt](check_treewidth_extensions.txt) include the matched pendant projection, with the earlier corner controls in the two-cluster proof. These are limited finite controls.
