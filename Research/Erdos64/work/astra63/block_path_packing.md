# Long physical paths have a power loss even in arbitrary packings

31 December 2026 UTC. This uses [power loss for a cycle packing](polynomial_cycle_packing.md), [the two cuts, one with shared capacities](path_packing_cuts.md), [the single path in a block](block_path_power.md) and [the common Steiner forest](signed_steiner.md). A sampled graph need not stay 2-connected. We give the accounting that recovers genuine regions in the original graph when the sampling creates many cutvertices.

## 1. Statement

Let G be finite, simple, dyadic-free and **2-connected**, with order \(n\le2N\) for the one-defect minimum N, infinity allowed. Suppose at most \(C_0 n^{1-\epsilon}\) vertices have degree below three, with \(\epsilon>0,C_0<\infty\) fixed. For each fixed \(s>0\), there is \(\eta>0\) such that every packing of vertex-disjoint paths in G, each on at least \(n^s\) sites, covers
\[
                              O(n^{1-\eta})                      \tag{1}
\]
sites. The constants may depend on the fixed parameters. Equivalently, any \(O(n^{1-s})\) disjoint paths of unrestricted lengths have a power saving in total order. Indeed use threshold \(n^{s/2}\) in the first assertion, and for the converse count the number of paths possible. In both versions the paths may be taken after arbitrary deletions by viewing them in G.

As with the physical circumference theorem, this is an asymptotic statement under the order comparison and does not exclude a first finite counterexample.

## 2. Accounting inside an actual subgraph

Take an actual subgraph F of G with a list Z of marked sites containing every vertex missing any original G incidence and every low vertex of G occurring in F. Consider disjoint nontrivial paths in F, with both ends of every path marked. Ignore components missing these paths. We explain a decomposition of **all visits**, without changing the paths.


Use the incidence forest with a node for every real site and one center per block, including bridges, with edges from a center to all its sites. In each component keep the minimal subtree joining the marks. Every block center is kept. Otherwise an entire nonempty branch, attached just at one real site v, would contain no mark away from v. In detail take an omitted center as close as possible to the retained tree. At the transition away from it, or one step earlier if this transition is at a center, there is a real site v and a side after deletion of v containing an omitted center and no mark. The side has an actual site besides v since every center had at least two incident sites. All G stars there are intact. A different mark exists outside that side since the component had two distinct marked ends. This contradicts 2-connectivity of G. Consequently every omitted real site belongs to only one block and is full there.

Every retained center has degree at least two in these trees. The leaves are real marked sites. Call a center branching at degree at least three. The sum of all branching degrees, including real branching sites, is \(O(|Z|)\) by the tree degree sum. Split at every marked site and every real branching site, and also at every real neighbor of a branching center in the retained forest. Apart from the edges at branching centers this leaves \(O(|Z|)\) chains
\[
                         v_0,B_1,v_1,\ldots,B_j,v_j
\]
with real distinct split sites as ends and every center of degree two. For the count, suppress the remaining degree-two vertices in the retained trees, keeping branching centers and split sites. Every internal real site of a chain is unmarked.


Each chain represents a physical region consisting of the full indicated blocks and all their edges. Distinct regions meet at most in shared ends. All G incidences at every internal site of the region belong to it. Indeed such a site is either a nonsplit degree-two node in the tree or an omitted real site of one block. There is a genuine exterior path in G between the ends of each region unless the entire G consists of this single region. To check this, delete all region edges and open vertices. If the two ends have no route between them, the remaining component of either end can contain no other site, since that end would separate the site from the opposite end in G. There can be no component missing both ends by connectivity. In the exceptional case the whole graph has no cutvertex so the chain has just one block, and its visit is paid by the [single-path estimate](block_path_power.md).

A path under test projects to the tree path between its ends, using each visited block from one actual site to another by a single passage. This follows from the block tree, since an excursion returning to one joint is impossible. The projection need not list a vertex crossed inside one of these passages. Different projections are edge-disjoint, since each incidence edge used requires a visit to its real endpoint. They can share only centers. A projected visit to any center of a chain must follow the **whole** chain from end to end. Thus at most one path uses it, at length no more than the true maximum in the corresponding region.

For each branching block the number of low sites within the full block is at most the degree of its center in the retained tree, by the omitted-site observation. The sum of the orders of the branching blocks is \(O(|F|+|Z|)\). Count the omitted sites once and use the branching degree sum for all others.


Lastly call a block shared if at least two test paths visit its center. Such a center is branching. With r original paths there are at most \(2r\) **visits to shared blocks in total**. Indeed form the bipartite incidence graph between original paths and shared centers. A cycle in this graph would lift to a nonempty closed trail in the forest. Between successive centers of the cycle use the intervening portion of the indicated tree path. All these portions have disjoint edges. The incidence graph therefore is a forest with every shared-center degree at least two, proving the count.

## 3. A family of sampled graphs

Consider any collection of these tests \(F_j,Z_j\) in one G, having total order \(O(n)\) and total marks small, where small means \(O(n^{1-\gamma})\) for some fixed positive \(\gamma\). If graphs meet, require every common site to be marked in each. Suppose each original path is tested in just one graph.

The sum of all visits in nonshared blocks, in physical edges, is small. The unshared branching blocks are used by at most one path each. There are only a small number of them, with small total low count. They are genuine 2-connected graphs since bridge centers cannot branch. Apply [aggregation on blocks](block_path_power.md#3-local-and-aggregated-savings) to pay them.

The chain regions across the collection can share **vertices only at common ends** since all marks are split sites and no marked real site lies internally in a region. They could share an edge between their common ends. A region having this direct edge consists of one block, since such an edge cannot cross a cutvertex. Pay all one-block regions directly. A bridge costs one and each nonbridge has at most two low sites, so the same aggregation applies. This also takes care of the exceptional region in §2.


The remaining regions are edge-disjoint, have disjoint open parts, each allow an exterior between their ends, and have at most two low sites in each. Their number h is small and total order \(O(n)\). Write \(p_i,c_i\) for the true terminal maximum and circumference of each. By [the common forest and linear omission](signed_steiner.md#5-use-for-long-block-strings),
\[
        \sum_i p_i\ll C_0 n^{1-\epsilon}
                   +\sqrt{nh\log(2+n)}+h+\sum_i c_i .            \tag{2}
\]
We use this on a sequence with \(n\to\infty,\ n\le2N\), so \(N=\infty\) and the order condition in linear omission holds. Apply [physical circumference](physical_circumference_power.md) to each region individually. For some fixed \(0<\alpha<1\),
\[
                 \sum_i c_i\ll \sum_i |V_i|^{1-\alpha}
                                \ll h^\alpha n^{1-\alpha}
\]
with \(V_i\) the vertex sets of the regions. No disjointness of circumferences at the shared ends is needed here. This proves the asserted small total for nonshared visits.

## 4. Setting the exponents

If (1) fails there are fixed \(\epsilon,C_0\) and a sequence of permitted graphs on orders tending to infinity with packings covering \(n^{1-o(1)}\) sites, each path of order at least \(n^{a-o(1)}\) for some fixed \(a>0\). Call such an exponent bad. Use
\[
                       a_*=\sup\{a:\ a\text{ bad}\}
\]
over **all** fixed allowed degree-loss parameters. We do not assume that \(a_*\) is attained. No exponent at or above one is bad, by [the block path estimate](block_path_power.md). Choose one bad \(0<a<1\) with
\[
                            a>a_*-a_*^2/100 .                    \tag{3}
\]


Work on its sequence with the corresponding fixed \(\epsilon,C_0\). Subdivide the test paths into rows of one common order \(T=n^{a+o(1)}\), at most the shortest test order. Dropping partial remainders keeps at least half the coverage. The number of rows is \(k=n^{1-a+o(1)}\). All later bounds concern the rows, which have nontrivial paths for all large n.

Use [the two cuts](path_packing_cuts.md#1-data-and-statement) with the [cycle packing input](polynomial_cycle_packing.md). In their notation keep per row i a set \(U_i\) consisting of

* every component of \(G[A_i-X_i]\) meeting that row,
* \(X_i,Y_i\) and \(S\cap V(P_i)\).

The set contains the row. We have \(\sum_i |U_i|=O(n)\) since the \(A_i\) are disjoint, the \(Y_i\) have small total size and the rows are disjoint. Drop at most a quarter of the rows to require \(|U_i|\le 4\sum_i|U_i|/k=n^{a+o(1)}\) individually, using the original total. Put
\[
                            b=\max(a,1-a/4).
\]
Partition the remaining rows arbitrarily into batches of at most
\(\max(1,\lfloor n^{1-5a/4}\rfloor)\) rows, filling each batch except possibly the last. This gives at most \(n^{a/4+o(1)}+1\) batches. For each batch take as F the actual induced graph on the union of H and the selected \(U_i\). Then uniformly
\[
                         |F|\le n^{b+o(1)} ,                    \tag{4}
\]
since \(|H|\le n/T=n^{1-a+o(1)}\) and \(1-a\le b\).


Mark all H, all included \(X_i,Y_i,S\cap V(P_i)\), both ends of each selected row, and all low G sites present. All common sites across batches are marked in each since only S sites can be common. The cut property retains every G neighbor at every unmarked site. The total charge for H is \(O(n^{1-3a/4+o(1)})\) by the count of batches. The other sites have small total charge by the cut budgets, disjointness of the \(A_i\), and the bounds on k and the original low count. The graphs have total order \(O(n)\). Thus §3 applies. This use of the capacity T is what allows the sampling exponent \(a/4\) to be fixed **before** the power in the cycle packing bound is known.

## 5. Escape to a higher exponent

The remaining rows cover \(n^{1-o(1)}\) edges. By §3 these must still contribute \(n^{1-o(1)}\) edges in shared blocks. If \(a\ge4/5\) each batch consists of one row so there are no shared blocks, already a contradiction.

Let \(a<4/5\). Shared blocks have total order \(O(n)\), each is 2-connected and has order at most \(n^{1-a/4+o(1)}\) by (4), and their total number of low sites is \(O(n^{1-\lambda})\) for some fixed \(\lambda>0\) by the branching degree sum in §2. Within any given block the visits are vertex-disjoint. Discard blocks of order w with more than \(w^{1-\lambda/2}\) low sites. They cost \(O(n^{1-\lambda/2})\) edges of coverage since \(w\le n\). There remain \(m=n^{1-o(1)}\) edges in shared blocks.


By the \(2k\) count of §2, retain only visits of length at least \(m/(4k)\), losing at most \(m/2\) edges. By the total order bound, some shared block of order w has coverage-to-order ratio at least \(m/(C n)\) for an absolute C. In this block
\[
         n^{a-o(1)}\le w\le n^{1-a/4+o(1)} .
\]
It is dyadic-free and of order at most \(2N\). It has a packing covering \(w^{1-o(1)}\) sites with path lengths at least
\[
                    n^{a-o(1)}
                   \ \ge\ w^{\,a/(1-a/4)-o(1)} .
\]
This witnesses a bad exponent \(a/(1-a/4)\) under the possibly different but **fixed** loss parameters \((\lambda/2,1)\). The exponent is greater than \(a_*\) since the gain is at least \(a^2/4>a_*^2/100\) by (3). This is impossible, proving (1).

As a separate application of §3 after (1), suppose a family of connected subgraphs meets only at marked sites and contains every original star away from its marks. Include all original low sites present among the marks. At small total marks, total order \(O(n)\), and a small total number of vertex-disjoint paths per family (disjointness needed within each subgraph), the sum of their lengths is small. Indeed mark the endpoints too. Nonshared visits are paid as in §3. A contrary sequence with near-linear coverage on the shared blocks would yield a single block violating (1), exactly as in this section with \(k=O(n^{1-\xi})\), using the threshold \(n^{\xi/2}\) on visit lengths. No batch shrinking is needed for that application. This includes disjoint two- or three-terminal chambers keeping all stars except at those terminals, even if the individual chambers have cutvertices.


[Finite controls](check_block_path_packing.py) test the decomposition on 225 synthetic subgraphs with a real exterior at the marked sites, including 1,197 shared-block visits. [Receipt](check_block_path_packing.txt). They do not verify any of the asymptotic or degree-comparison theorems.
