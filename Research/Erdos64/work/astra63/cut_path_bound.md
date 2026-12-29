# Off a circumference cut, disjoint paths cost only their count and the cut size

29 December 2026 UTC. Written consequence of [physical chain pricing](physical_chain_prices.md), with the same comparison and inference dependencies. There are no assumptions on terminal menus, degree maxima, packing size, or the size of a component behind a two-vertex cut.

## Result

Let G be 2-connected, finite, simple, dyadic-free, of order **at most** the one-defect minimum N. Let A consist of \(a\ge1\) real vertices including all vertices of degree below three. Assume \(F=G-A\) has circumference below an integer \(L\ge4\), allowing a forest. Put
\[
                      B_L=2^{C L\log_2^2(2L)}
\]
with an absolute sufficiently large constant C. Every family of k vertex-disjoint simple paths in F, allowing singletons, covers at most
\[
                         B_L(a+k)                              \tag{1}
\]
vertices. The endpoints need not be on any previously chosen packing. In particular:
* Any k A-paths of length at least D with disjoint open interiors and no internal A visit satisfy \(k\le 2aB_L/(D-1)\) for \(D-1\ge2B_L\), **allowing arbitrary endpoint reuse**. The term counting the number of primary rims has disappeared.
* The whole graph has order \(O(a\,2^{O(B_L)})\) by the elementary last step, sharpened to \(a2^{O(L\log^2(2L))}\) by [the order argument](cut_order_bound.md). Thus for each fixed physical circumference threshold L a maximal family of disjoint cycles of lengths at least L covers a positive order fraction, up to inclusion of the original defects. Maximality here is by inclusion, independently of lengths already chosen. The constants are not small.

In the first consequence take just the open interiors as the paths in (1). The proof of the second is below. The main step is to charge **all** long sections on a physical subgraph in which the charged sections are cyclic. Individual projected cycles of formally collapsed blocks would not suffice.

## A self-contained power budget

Temporarily set \(D_*\) equal to the maximum of 1 and the largest ratio of path coverage in F to \(a+k\), over all k and all such families. It exists for this finite graph. We will eliminate it.

In applying the chain-price theorem let the marked vertices include A, and subsequently let any projection set H include these marked vertices. Take true paths between distinct H labels, with private open interiors containing no label, each a power of at least two. Then the number of paths is
\[
                         O(|H|\log_2(2D_*)).                   \tag{2}
\]
Indeed paths of price exceeding \(4D_*\) have more than \(2D_*\) interior sites each, all in F. By the definition at most a such paths occur. For the others use the usual 2-degenerate projection at each price, with \(O(\log_2(2D_*))\) prices. There is a site outside the projected graph whenever there is a path to count.

Thus in (1) of [the physical chain theorem](physical_chain_prices.md#statement-on-actual-paths) use
\[
                           J_* = O(\log_2(2D_*))
\]
in place of the global power count. For clarity, this substitution is made in the **proof**, not as a claim on the longest physical path. In [two-direction service](two_direction.md) use (2) for the test at the receiving end, the failed sites, and all the disjoint pairs including those of long signed arms. For the collision spans the price cap \(4K\) is a further option, so take the smaller bound. Sets enlarged by marked rail vertices still contain A. If an inequality in that proof uses the size of just the active projection, keep the entire original label set when counting, including its inactive members. The cost after the second use is \(O(|H|J_*^2)\) at the original H. In marked variable links and the short-price window tests the only uses of J are the disjoint power projections. The thinning by a power price there already uses the local cutoff, which is left unchanged. All tests in this argument are inside subgraphs of G, even when a new vertex in a comparison stands for one or more original labels.

## A sparse incidence skeleton

Use the incidence forest T of the blocks of F, including bridges as two-site blocks. Keep nodes for **all** actual sites of F, including isolated vertices. Each block has one additional center joined to its member sites. The graph obtained by adding A and all original edges incident with A will be called Q. It is connected. The block centers and their edges are used solely to select a physical subgraph.

First, every bridge of Q has a leaf end which is a real site of F. An actual edge incident with A has a bypass since G is 2-connected and every path in F maps to a walk in T. For a real site v of F, \(Q-v\) is connected: paths of \(G-v\) still map into it, and every center retains a neighbor. Consequently an incident bridge to a center would force v itself to be a leaf.

Take the k paths under test. For each, select the path in T between its endpoints. These are exactly its successive positive-length block visits, by uniqueness in the block tree. In particular a physical path containing many edges of one block still uses its center only once. Mark all the chosen endpoints, at most \(2k\) sites. Do the following.

1. Complete the set of selected forest paths in each touched tree of T to the minimal subtree containing them. Obtain a connected subgraph Y of Q containing this forest and A as follows. To connect A take at most \(a-1\) paths between A sites with open interior in T, by a spanning tree on the projection of all such connections (including actual edges within A). For each touched tree of T still unattached, use a path in that tree to one incidence with A. Each tree has such an incidence. Fill the minimal subtrees inside T again. At most \(O(a+k)\) edges touching A are used. Every leaf in \(Y\cap T\) is a chosen endpoint or has a retained incidence with A.
2. Split Y into chains at A, the marked endpoints, and all nodes of degree different from two. Include the real neighbors of A among the split sites. There are \(O(a+k)\) chains, since \(Y\cap T\) is a forest with \(O(a+k)\) leaves and isolated vertices, and only \(O(a+k)\) edges incident with A. The sum of degrees at split sites is also \(O(a+k)\).

3. Consider a chain containing a Y-bridge. All its edges are bridges in Y by the degree-two condition and it is a path. For an edge e there which is not a bridge of Q, take a bypass in Q. Between consecutive visits to Y this gives an excursion with its ends on opposite sides of e. Every such excursion must have an endpoint in A. Otherwise it lies wholly in T and its ends are already connected there in \(Y\cap T\), by the filling operation, impossible in a forest. The same reasoning covers a new one-edge excursion.
4. Each such excursion crosses the bridge cuts in either a prefix or a suffix of this chain, allowing the entire chain. Indeed at most one endpoint can be strictly internal to the chain since A sites are split sites. Keep one reaching farthest from either side as needed. Thus at most two excursions per chain suffice to provide cycles for every bridge of Y that is not a bridge in Q. Add the selected excursions and fill every touched subtree of T once more.

Call the resulting graph Z. Each added excursion lies on a cycle with an old path between its ends. Any newly filled path in T connects already present sites and is cyclic as well. Hence every Z-bridge is an original Q-bridge, at a real leaf. There are still \(O(a+k)\) selected edges incident with A. The leaves and isolated sites of \(Z\cap T\) are again among original marked endpoints and sites with a selected A edge. These facts do not bound the number of degree-two nodes. If Q or Y has no edges in the trivial case, there is no path length to charge.

## Retaining the right physical terminals

Call a block center of degree at least three in Z a branching center. All other retained centers have degree two, since a center is neither an original endpoint nor a neighbor of A. Mark a set U of **real** sites, consisting of A and the following sites of F in Z:
* the original path endpoints and sites incident with a selected A edge,
* those whose degree in Z is different from two,
* all Z-neighbors of branching centers.

There are \(O(a+k)\) marks, with \(O(a+k)\) total incident edges in Z, including the sum of degrees of branching centers at this scale. This follows by the same forest degree sum as in step 2.

The remaining tracts of degree-two centers are chains between distinct marked sites of F. Write one as
\[
                v_0,B_1,v_1,\ldots,B_t,v_t .
\]
It has t blocks. For \(t\ge3\), retain the middle from \(v_1\) to \(v_{t-1}\) for pricing. Its block list is \(B_2,\ldots,B_{t-1}\). The two end transits will be paid at cost at most \(2L^2\). Shorter chains cost that much in their entirety.

The middles belong to **different connected components** of \(G-U\). Indeed the tree path between any two middles in one original component of F is already in the filled subtree, and passes through a marked real site. Any physical connection after deletion of U would give a walk in that tree missing the mark. Also no block on a middle contains a marked site, since the edge from its center to that site would have to be in the filled subtree. A simple physical path from \(v_1\) to \(v_{t-1}\) must use exactly the middle block list in succession. It cannot leave a block chain and return through the same cutvertex. Thus one may take its true maximum \(r_i\) in that component and its alternatives stay in those blocks.

All vertices outside U originally have degree at least three, and the circumference of \(G-U\) is below L. Apply the physical chain theorem with (2) for its projections. On each middle there is a genuine interval of signed cost \(s_i\), and
\[
           s_i\le -\eta r_i+e_i,\qquad
           e_i\ge0,\qquad
           \sum_i e_i\le 2^{O(L\log_2^2(2L))}(a+k)\log_2^2(2D_*).
                                                               \tag{3}
\]

## Simultaneous physical payment

Compress each indicated chain to one edge between its marks, choosing fixed actual transits at the first and last block with the interval from (3) on the middle. For short chains choose only fixed transits. Give every retained A edge its unit price.

Replace each branching center, with d selected neighboring sites, by a real tree inside its block joining all d sites. This takes at most \((d-1)L^2\) edges: join the neighbors to one of them by paths in this block, then take a subtree. Keep **every actual vertex of this tree**, including every entry site. Different retained blocks meet only at common real sites of the filled incidence subtree. Indeed any common vertex lies on the unique incidence path between their centers. Thus the trees introduce no overlap with an interior of a compressed chain. In particular an extra branching vertex of a tree is never an invisible second visit to a vertex of some other block.

Let K be this physical graph with the remaining priced chain edges. On **each simple cycle** of K, any choices from the chain intervals lift to one actual simple cycle. Distinct transits inside one branching block are disjoint because K uses the actual tree, not a single site offering arbitrary pairings. Any short apparent parallel pair would also lift to one actual cycle, since the supports have no common internal sites and the physical graph has no duplicated unit edge. Every chain edge with \(t\ge3\) is cyclic in K. Its original incidence chain had no bridge or else the entire chain would consist of bridges, impossible since only edges at real Q-leaves can be bridges. An outside bypass in Z still gives a walk between the two real endpoints when the other centers are replaced by trees, so there is still a bypass.

For any edge interval \([l,u]\) use the signed cost \(2l-u\), equal to its length on a fixed route. Every cycle in K has positive total signed cost since its interval sum avoids dyadics and starts at least at three. Take a uniform binary even edge set of K. Each nonbridge occurs with probability one half by toggling a cycle, and bridges never occur. Decomposing into simple cycles gives
\[
              \eta\sum_i r_i\le \sum_i e_i+O((a+k)L^2).
\]
The last term pays for short chains, the first and last blocks, trees at branching centers and actual edges incident with A.

## Eliminate the temporary ratio

Each degree-two center can be used by at most one of our k paths, and an internal site on a chain cannot be the endpoint of a chosen path. The lengths of the chosen traversals on all middles are therefore bounded by \(\sum r_i\). At a branching center each path passing inside the block uses two of its retained incidences. The real paths are vertex-disjoint, so at most d such visits can occur, each of length at most \(L^2\). The remaining blocks and singletons cost \(O((a+k)L^2)\). This proves a coverage bound of
\[
              2^{O(L\log_2^2(2L))}(a+k)\log_2^2(2D_*).
\]
Take a maximizing family. For \(D_*>1\) this bounds \(D_*\) by \(2^{O(L\log_2^2(2L))}\log_2^2(2D_*)\). Since \(\log_2^2(2x)\le C'\sqrt{x}\) for \(x\ge1\), the temporary ratio is eliminated and (1) follows.

## From paths to order

Take \(B_L\) integral by rounding up and a maximal disjoint family of paths of \(2B_L\) vertices in F. By (1) there are at most a of them. Put all their sites together with A in S. Its size is at most \((2B_L+1)a\). Every remaining path has fewer than \(2B_L\) sites.

We use the [component count of Vivian 433](https://github.com/EvanDashRust/Conjecture-Killers/blob/79892f68/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-433.md#1-small-logical-circumference-bounds-the-logical-order-without-w) directly on physical sites, with a small provision for equality in the order comparison. When \(|G|<N\), each subgraph is 2-degenerate. At equality we can assume G is edge-minimal for its order among graphs in the one-defect class only if that extra assumption was given. The following variant needs no tie-break.

For every nonempty \(S'\supseteq S\), the number of components off \(S'\) is at most \(2|S'|+1\). When there is a component, omit one. Keep all other components with all their edges to \(S'\). This is a proper subgraph in order, so 2-degenerate. Every retained site outside \(S'\) has its full degree, hence some site of \(S'\) has degree at most two. Remove it and the at most two components it meets. The other components still have their full neighborhoods. Repeat until no sites in \(S'\) remain. No component is missed, since G is connected.

Use a depth-first forest of \(G-S\). After adding the earlier levels to S, the next level has at most one root per surviving component, since edges between incomparable subtrees are impossible in undirected depth-first search. Each level therefore multiplies the size of S plus one by at most three. There are fewer than \(2B_L\) levels, proving
\[
                         |G|\le ((2B_L+1)a+1)\,3^{2B_L}.      \tag{4}
\]
The independent constants are not evaluated. This is a relative bound for an arbitrary cut with bounded remaining circumference. For a family maximal among vertex-disjoint cycles of lengths at least L one can take its union with all deficient sites, padding to one site if necessary. It is not an order bound independent of a. If all cycles below L are disallowed from the packing, an arbitrarily large number of cycles above L could still be needed. There is no exclusion of one finite minimum here.

## Verification boundary

The [control](check_cut_paths.py) applies the incidence-forest construction, the chain bypass choice and the physical tree substitution to small 2-connected inputs. The labels and endpoints vary. It also tests the first-light-site assignment in [the sharper order proof](cut_order_bound.md). See the [recorded run](check_cut_paths.txt). These are checks of finite topology on inputs that need not be dyadic-free. They do not verify the earlier analytic and minimum-comparison arguments.
