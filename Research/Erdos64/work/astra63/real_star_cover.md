# Polynomial cover by actual induced pieces retaining whole stars

31 December 2026 UTC. We unfold [the small-test cover](folded_star_cover.md) without any logarithm of the ambient order. This uses [the logarithmic real cover](local_full_star.md) **inside** those tests, [the path packing result](block_path_packing.md) at polynomially bounded orders and [projection from collinear bases](collinear_points.md). A measurement in a test with one auxiliary name is used only to bound the total cost of real arms after removing that name. No turn through a merged name is lifted to the original graph.

## 1. Result

Let G be any finite nonempty simple dyadic-free graph of order n. Take an arbitrary set Z of z vertices including every site of degree below three. Let N be the least one-defect order, allowing infinity, and use a parameter
\[
                   2\le V\le\min\{N,\ n/(1+z)\}.
\]
There is an absolute \(\delta>0\) and a collection of sets \(S_i\subseteq V(G)\) with marks \(M_i\subseteq S_i\) such that

* \(|S_i|\le 2\sqrt V\), and the graph on \(S_i\) is the **actual induced subgraph** \(G[S_i]\).
* The sets cover G. Every site in Z and every site used more than once is marked wherever used. Every unmarked site retains its entire G star in its piece.
* With an absolute implied constant,
\[
               \sum_i |M_i|\ll n/V^\delta,\qquad
                         \sum_i |S_i|\le n+\sum_i |M_i|.         \tag{1}
\]

All statements are existential with unevaluated constants. They do not prove that N is infinite. An arbitrary integer size threshold \(R\ge2\) can also be used in place of \(2\sqrt V\), with total mark cost
\[
                      O\left(n\left(\frac1R+
                             \frac{1+z}{n}+\frac1N\right)^{\delta}\right),
                                                                    \tag{2}
\]
after decreasing \(\delta\) if desired. For example use V the minimum of N, \(n/(1+z)\) and \(R^2/4\), and use marked singletons for bounded values.

## 2. The memberships to count

Use [the folded cover](folded_star_cover.md#1-statement) at V, with its total charge \(O(n/V^\rho)\) and order at most \(\sqrt V\) per test. We may take \(0<\rho\le1\). Write \(Y_0\) for the global removed set, including Z, so \(|Y_0|\ll n/V^\rho\). We work for large V.

We need the following additional features of that exact construction. Each output test F has at most **one** synthetic site y, which is marked. All other sites are original sites, and the edges of F between original sites are original edges. Each unmarked site has at most one incidence into y. If present, that incidence has an actual witness, an edge to a member of \(Y_0\). All unmarked sites occur just once.

Indeed the [ordinary recursive data](folded_star_cover.md#2-at-orders-above-h) consist of an induced ordinary subgraph, up to two real current poles from the parent ordinary graph, and one extra name. At the next fold the old poles and old extra name belong to \(K_0\). Thus only the new name can be synthetic. In the [depth-first groups](folded_star_cover.md#5-a-separate-depth-for-each-group) every ancestor retained individually is an ordinary original vertex. At moderate order an induced cover is applied to this actual test graph including its marks. It keeps at most the one old extra name in any piece. Ordinary vertices occurring as any pole, ancestor or copied site have been marked globally. Edges between real sites of such a test can be omitted but none are fictitious.

For each such F, list the different **actual names** at the ends of its unmarked-to-y incidences. Choose one witnessing unmarked position per different name. This position is an assigned site and its one designated edge in G is its assignment. No site has two assignments, and within any one F all the assigned names are different. Write m for the total number of assignments. Our task is
\[
                                m\ll n/V^\delta.                \tag{3}
\]
If this holds, delete the synthetic site from each F and include in its place the listed original sites as marks. Take the actual induced graph. The additions restore **every** incidence represented by the synthetic name, including the other incidences using the same actual name. At most one new site per old ordinary site is required. Add marked singletons for any missing sites of \(Y_0\). This proves (1). In particular we are counting labels per piece, not bounding the degree of a folded name.

## 3. A smaller test order for pricing

Put
\[
       B=\lfloor V^{\rho/1000}\rfloor,\qquad \sigma=1/3000 .
\]
On each F apply [the induced cover](local_full_star.md#1-cover) at order threshold B, or keep it if it already fits. Denote these second pieces by L. In this invocation keep **every** old mark as a mark. The logarithmic multiplier is bounded by a constant since \(|F|\le \sqrt V\). Thus the summed orders are \(O(n)\), and the summed mark count is
\[
           O(n/V^\rho+n/N+n/B^{1/2000})=O(n/B^{1/2000}).
\]
This includes all uses of the old y as a marked site. Let \(Y_1\) be \(Y_0\) together with all ordinary sites marked by this step; thus \(|Y_1|=O(n/B^{1/2000})\). Remove from consideration assignments based on \(Y_1\), losing at most that many. The unmarked sites of the L's now partition \(G-Y_1\), with no edges across this partition. Every component T of \(G-Y_1\) is in one L and has order at most B. Within T all stars are full in G, with all missing incidences into \(Y_1\).

At any retained assigned site of T its **original** assigned edge is still represented in L as an edge to the same synthetic site y of the parent F. This follows from the entire-star condition on the second induced cover. Consequently any simple path in T between two different assigned positions closes in L by their two edges to y. This will be used only to choose a containing block of L. Each transition for the label argument below uses G and the actual names in \(Y_0\).

There are \(O(|Y_1|\log(2B))\) components T. Indeed in each component merge just its exterior ends at one vertex. There must be an exterior incidence by the one-defect order comparison. A single incidence is also impossible after dropping it. A duplicate or forced dyadic opens to a power path of at most \(B+1\) edges between **different** actual exterior sites. Each projection at a fixed power is simple by doubling, dyadic-free by lifting and has \(O(|Y_1|)\) edges by [the absolute density bound](hub_links.md#packing-paths-of-a-given-number-of-links). This argument uses \(B+2<N\), but no comparison on \(|Y_1|\) itself.

## 4. Small sets with one other contact

Here is a useful local count. Suppose \(D_j\) are disjoint subsets of the T's, each with at most B sites. Each has, besides its edges to \(Y_1\), just one exterior neighbor \(p_j\notin Y_1\). The poles \(p_j\) are outside every counted set. Suppose each \(D_j\) has at least three edges into \(Y_1\). We then have
\[
                  \#\{j\}=O(|Y_1|\log^2(2B)).                    \tag{4}
\]
The sets may be disconnected. All their interior degrees count their actual exterior edges.

For a pole appearing at most \(C\log(2B)\) times, retain one test per such pole. Keep the set, its pole and all the indicated incidences, folding just the ends in \(Y_1\) to one site. The folded site is full unless there is a duplicate. Keeping the pole as the only possible bivalent, or pruning it if a leaf, forces a dyadic. Thus there is a power opening between different \(Y_1\) sites, possibly through the retained pole. The projections of these private openings give the bound after charging the multiplicity at each pole.

For the remaining r tests include their frequent poles among the exterior names. Fold these too. The same proof now gives openings missing all poles internally, at cost
\[
              r\le C_0\log(2B)
                      \left(|Y_1|+\frac{r}{C\log(2B)}\right).
\]
Take C large enough to absorb. Every local test had order at most \(B+2\). This proves (4).

We will also use sets with **one prescribed assignment** and a distinct pole per set. Suppose the open sets are connected. If the fold of just \(Y_1\) fails simplicity or dyadic avoidance, the same opening argument loses \(O(|Y_1|\log(2B))\) such sets. At a success there are at most two incidences into \(Y_1\) by the same degree comparison. Keep the prescribed final edge, omitting the other exterior incidence if present. The resulting through prices from the pole to this actual name have either a unit change or just the price two.

For clarity, only one site internally could be bivalent after this omission. In the block chain between the pole and the prescribed name, any hanging part must contain that possible bivalent away from its joint, by restoring the joint and pruning a leaf if needed. Thus the chain has at most one internal bivalent counting the joint of that one possible hanging part. A nonbridge block on the chain supplies the unit by [the one-spare theorem](spare_unit.md) on its two chain contacts. Otherwise it consists of bridges and has length at most two. There is no edge directly between the two outer terminals in this comparison, so the length is two. The resulting paths use just their own pole, their assigned label and vertices of the connected open set.

## 5. Moving designated contacts onto a few chains of blocks

Take in each T the incidence tree with a node for every actual vertex and a center for each block, including a bridge. A center is joined to every vertex of its block. Root the tree at an arbitrary actual site. Call a node heavy if it has at least three **strictly descendant** assigned sites. These nodes are ancestor-closed. A T with no heavy node has at most three assignments and can be set aside by §3.

The total number of leaves of the heavy trees is \(O(|Y_1|\log^2(2B))\). Indeed for a real leaf v use its strictly descendant real sites as \(D_j\), with v as pole. For a center leaf take all its descendant real sites and its parent site as pole. In either case all contacts outside T go to \(Y_1\), at least three by the assignments, and the only other contact is the indicated pole by the incidence tree. Different leaves give disjoint sets and their poles are outside all those sets, even when several leaves have the same parent. Use (4). We have therefore paid a total \(O(n/B^\sigma)\) for these leaves and for the sum of the branching degrees in the heavy trees.

Keep every **whole block** at a heavy center. Every other block descends from a first nonheavy center. At the real site v above such a first center take all descendant real sites of this center as one hanging set. These sets are disjoint off the kept sites, and each is connected with only v as neighbor in the rest of T. Indeed in a nonbridge block deleting one vertex leaves a connected remainder, and a bridge has just its other vertex left. Each hanging set has at most two assignments. This convention includes a center whose parent v is adjacent to a heavy block but is not itself heavy.

At a given v group the hanging sets with assignments until first reaching at least three assigned sites per batch. Each batch contains at most four, and at most two remain ungrouped. Across all v the batches have disjoint sets, and their indicated poles v lie outside all the sets. Apply (4) to their unions, discarding their assignments at total cost \(O(|Y_1|\log^2(2B))\). A root v belonging to no kept block can also be ignored for its at most three remaining assignments. All other assignments are now at a kept vertex or in one of its hanging sets. A vertex of a hanging set cannot head any further kept block.

At each kept v retain just one of its at most three remaining assigned names, if any. Prefer its own direct edge of price one when available. Otherwise apply the last part of §4 to the hanging set with that assignment. The sets used have distinct poles. At cost \(O(|Y_1|\log(2B))\) further assignments we obtain at the retained bases a price two or a unit change to the **true assigned name**. Thus if m' bases have been retained over all tests,
\[
                             m\le 3m'+O(n/B^\sigma).             \tag{5}
\]
All these physical links are private off their indicated ends. They avoid the rest of the kept blocks, and internally use no \(Y_1\) site. No arm exits a folded name and re-enters at a different original label. Its true final incidence is prescribed.

## 6. The connected bins and their length bill

Use the heavy blocks of one T, keeping all their original sites and edges inside T. Split them into chains as follows. In the incidence tree of the heavy centers connect them through just the real sites shared between heavy blocks, suppressing no center yet. This is a tree when there is a heavy center, possibly a single node. Its leaves are among leaves of the heavy tree or parents of its terminal real sites, with a possible change at the root. In more detail the heavy nodes form a connected subtree of the original incidence tree. Removing its degree-one real nodes, and at most the isolated real root, gives exactly the stated tree of centers and shared sites. A removed leaf produces at most one new leaf. Thus the number of leaves here is bounded by the old number plus a constant per T.

Use every branching center as a bin by itself. At each real node of degree at least three separate all incident blocks. Join the other blocks into maximal chains through real nodes of degree two whenever neither center is branching. Use the full blocks in a chain as one bin. The number of bins and total occurrences of sites shared by bins are \(O(n/B^\sigma)\). Indeed the number and total degrees of branching nodes are bounded by the leaf count up to absolute factors. Separations occur just at these real branchings or at the neighbors of branching centers, giving the claimed total. Distinct bins meet only at such shared sites and have no common edge.

Assign each retained base to one of its bins. Drop the contributions of bins with fewer than three retained bases at cost \(O(n/B^\sigma)\). In every other bin, three bases lie on some simple path of the bin. This holds within one nonbridge block by the two-fan lemma, which allows a prescribed middle site. Along a linear sequence of blocks use the order of the blocks. If the three sites are in distinct blocks, traverse the central block through its required site, between its incoming and outgoing joints. If two lie in an end block, start there with a path through both to the required joint, taking that joint last when one of them is the joint. End joints shared between consecutive blocks count only once. This argument also covers bridges, which have no internal site.

For each bin i take \(D_i\) to be the greatest length of any allowed link, bin traversal and second link between two of these different labels. Every true passage so measured has a simple **open** part of length \(D_i-2\) inside T at its maximum. Indeed at each end, omitting the final edge to the designated name leaves a route inside T up to the retained base. The two link portions use disjoint hanging sets, and the interposed traversal uses only the bin. The two original assigned positions at the ends of this open part are distinct. Add their two incidences to the common synthetic y in L. This is a simple cycle **in the test L**. It shows in particular \(D_i\le B\) and that the entire open passage lies in one nonbridge block of L containing y. No cycle in L has been interpreted as a physical cycle through the two real labels in G.

We claim for some fixed \(\gamma>0\) that
\[
                                 \sum_i D_i=O(n/B^\gamma).      \tag{6}
\]
For each bin take the open path just described. Different such paths can share only sites of meeting bins. Cut out those shared sites, losing \(O(n/B^\sigma)\) edges and making \(O(n/B^\sigma)\) disjoint path fragments in total. All fragments in a given L are vertex-disjoint and each lies in its previously specified nonbridge block. There is no path visit to y among the fragments.

The sum of orders of all these used blocks, counted once per L, is \(O(n)\) by the block sum estimate. Their number plus the sum of their internal low counts is \(O(n/B^\sigma)\). To see the low count, use in each L the block-cut forest, with an extra leaf for every mark in its component. Any leaf block with no mark off its joint would contradict the one-defect bound since \(B<N\), or be a bridge at a low site. A component with one block likewise needs marks. Therefore branching degrees sum to \(O(1)\) per mark in all components containing nonbridge blocks. A used block's low sites are real marks, possibly y, or articulations. Their count there is at most two plus the charge for branching and marked incidences. This proves the assertion also when several blocks have the same high-degree articulation.

On each used block of order w let e be one plus its low count and its number of fragments. Those with \(e>w/B^{\sigma/2}\) cost total order \(O(n/B^{\sigma/2})\), by the preceding sums. On every other used block,
\[
                  B^{\sigma/2}\le w\le B,\qquad
                       e\le w^{1-\sigma/2}.
\]
Apply [the disjoint path packing bound](block_path_packing.md#1-statement) at fixed exponent \(\sigma/2\) on this individual block, of order strictly below N. Its fragment length sum is \(O(w^{1-\eta})\) for a common \(\eta>0\). This gives \(O(n/B^{\eta\sigma/2})\) over all such blocks. Restoring the cuts and the two terminal edges per bin proves (6). In particular the bound uses no multiplication of a single-block diameter by its number of visits.

## 7. Restoring the true labels

Within each L number the bins differently, using at most B numbers. The incidence forest there has fewer centers than sites in its nontrivial components. For each number separately the indicated bins are disjoint, including all bases and their private links off \(Y_0\), since unmarked sites of the second pieces are disjoint. Apply [the collinear-base bound](collinear_points.md#1-data-and-statement) with price cap B at the actual labels of \(Y_0\). The two possible fixed short arm types and the unit-change type meet its hypotheses. In particular an individual arm price is at most B by the size of L, whether or not it was used in the chosen maximum. All selected names within one bin were distinct in the original parent F. The incidence counting uses no path with the synthetic site y.

Sum over the numbers, paying the bin weights on their actual lists and repeating the point term at most B times. We get
\[
 \begin{split}
         m'&\ll n/B^\sigma + B^{1/10000}(n/B^\sigma)
                             +\sum_i D_i + B^{101}|Y_0|\\
             &\ll n/B^{\gamma'}
 \end{split}
\]
for some \(\gamma'>0\), since \(B\le V^{\rho/1000}\). Equations (5)–(6) now give (3), decreasing the exponent with the fixed conversion from B to V. This proves the actual induced cover.

The [finite control](check_real_star_cover.py) and [receipt](check_real_star_cover.txt) concern the heavy-tree counts, transfer of one actual assignment at a hanging side, and block and chain memberships. They do not verify the long-order arguments or the conjecture.
