# A weighted edge deletion lemma at finitely many shallow depths

This is an auxiliary finite graph proof. The reason for using edge weights is that every parallel occurrence in a quotient represents its **own** removed physical slot. A small fraction of quotient vertices need not meet a small fraction of those slots.

For integers \(K\ge1\) and rational \(0<\epsilon<1\) there are finite integers \(r,d\) with the following property. Suppose every simple depth-r minor of a finite graph has at most K times as many edges as vertices. This includes ordinary subgraphs. Each minor branch set has a tree of radius at most r inside it, and the branch sets are disjoint. Then deleting at most an \(\epsilon\) fraction of the total weight of arbitrarily nonnegative weighted edges leaves a graph of tree-depth at most d. Thus there is a rooted forest with at most d vertices on any root-to-leaf path in which the ends of every surviving edge are comparable. For multigraphs use the underlying simple graph for the hypothesis and for tree-depth, sum parallel weights, and keep all loops.

We give the proof because we only wish to assume a constant density bound up to **one finite depth**, for the chosen K and budget. All the numbers can be found by finite searches given K and the budget. They will not be small.

## Partition at one step

Fix a rational loss fraction \(\eta>0\). For this step write \(a=2K\), and choose a positive integer k with \((1-1/(4a))^k\le\eta\). Put
\[
                R=(3^k-1)/2 .
\]
Under the hypothesis through depth R we can partition the graph into connected pieces of internal radius at most R with total edge weight between different pieces at most \(\eta\) of the original.

Start with singleton pieces. After j rounds the pieces have internal radius at most \(R_j=(3^j-1)/2\). In the simple quotient on the pieces sum the current interpiece weights between each pair. Orient its edges with outdegree at most a, by successively removing a vertex of degree at most a. This is possible by the hypothesis on **all subgraphs** of the simple shallow minor.

Color pieces independently red and blue with probability one half. Some coloring keeps at least a quarter of the total interpiece weight on red-to-blue edges. At each red piece keep only its heaviest such edge if any. These edges form disjoint stars, and pay at least a fraction \(1/(4a)\) of the interpiece weight. Merge each star, using the center piece's center. The new radius is at most \(R_j+1+2R_j=R_{j+1}\). All edges now inside a piece are kept, whether selected or not. This proves the partition claim after k rounds.

## Recursion with increasing radii

Use that step with \(\eta_i=\epsilon 2^{-i}\) on round \(i=1,2,\ldots\), and call the corresponding radius \(R(i)\). Split each current graph into pieces by this rule and discard only the crossing edges. In each nonempty piece choose a center \(v_i\) with that radius bound. A history follows one descending sequence of pieces \(X_i\) before their centers are set aside. Each \(X_i\) includes the entire induced graph at that stage on the piece.

At round j, in the piece \(X_j\), first choose its center \(v_j\). For every earlier \(i<j\) on its history choose a simple path \(P_{ij}\) from \(v_i\) to \(v_j\) **in the old piece \(X_i\)**, with length at most \(R(i)\). Set aside from \(X_j\) the center \(v_j\) and every vertex of these paths still in \(X_j\). This uses at most
\[
                      1+\sum_{i<j}(R(i)+1)
\]
sites. Keep all their incident edges in this piece. The next round partitions what remains. In the witnessing rooted forest put the sites set aside on one chain above all descendants of this piece. Thus all kept edges touching those sites have comparable ends.

If the recursion stops at bounded depth, summing the displayed bounds gives d. The total discarded edge weight is at most \(\epsilon\) times the initial weight since on each round its current pieces are disjoint. We next prove a uniform stopping bound. A fixed radius chosen after seeing a required recursion depth would not justify this step.

## Long histories give a dense shallow minor

For each \(i<j<k<l\), \(P_{ij}\) and \(P_{kl}\) are disjoint. Indeed \(X_k\) is contained in what remained after removing all sites of \(P_{ij}\) in \(X_j\). Likewise \(P_{ij}\) misses every later center. We show that any sufficiently long such history produces a \(K_{b,b}\) minor, \(b=2K+1\), of bounded radius in the union of its paths. This violates the density hypothesis since \(b^2>2Kb\).

For each positive integer m there are just finitely many possible diagrams of length m, recording the ordered lists of sites of the paths and the centers up to renaming. In fact every path starting at index i has length bounded by \(R(i)\), regardless of its other end. Require distinct centers and the disjointness just proved. Use only vertices and edges in these lists. If arbitrarily long diagrams had no \(K_{b,b}\) minor, then by passing to fixed finite prefixes in succession we would get an infinite diagram with no such minor in any finite prefix. No property of arbitrary infinite graphs is needed for the following argument.

In the infinite diagram pick an index i. Among paths \(P_{ij}\) to later indices, restrict to an infinite subfamily whose vertex sets have a common intersection S and are pairwise disjoint outside S. This elementary sunflower step uses bounded set sizes. If a site belongs to infinitely many sets, restrict to them, remove that site and induct on size. Otherwise choose disjoint sets greedily. Initially S contains \(v_i\). Use the entire first path of this subfamily as a connected set U. For all remaining paths, their tails from the last exit of U to the later centers, excluding the vertex in U, are disjoint and nonempty. Indeed U contains S and later centers avoid U.

Repeat b times, each time choosing the next index i and all later indices from the retained infinite set after the end of the last chosen path. This gives disjoint connected sets \(U_1,\ldots,U_b\), by the history disjointness. Keep the common infinite list of future centers. For each a the paths from \(U_a\) to these centers have tails disjoint for different centers. Discard finitely many indices so that none of the tails meets any \(U_c\). This is possible by finiteness of the sets and tail disjointness for fixed a. For a given future center, the union of its b tails is connected since they share that center. These unions for b different centers can be chosen pairwise disjoint greedily, since each chosen finite union meets only finitely many other ones. Each union is adjacent to every \(U_a\). This gives the required minor in a finite prefix, a contradiction.

Accordingly some m suffices. One can search m by enumerating diagrams and checking for an ordinary \(K_{b,b}\) minor inside each. Every such witness has depth at most
\[
                       m+\sum_{i<j\le m}(R(i)+1)
\]
by the bound on all vertices in the diagram. Take r at least this bound and all \(R(i)\) through round m. The recursion must stop before any history reaches m. This proves the assertion.

## Consequence

A graph of tree-depth at most d has no simple path on more than \(2^d-1\) vertices. In a rooted tree remove its root. A simple path uses at most two of the resulting subtrees and at most one root occurrence. Induct on d. In [the slot application](wide_exterior.md) we need this consequence on the remaining simple quotient, and the **number of removed links** on the original multigraph. Neither the degrees nor the sizes of the retained components have a uniform bound.
