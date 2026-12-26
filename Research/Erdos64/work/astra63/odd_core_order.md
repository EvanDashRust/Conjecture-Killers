# Order of a bare terminal core with exceptional sites

Use the [original return core](stretched_branches.md) in the full embedded packing setting. That note and [the entry rule](bounded_entry.md) permit any fixed finite footprint bound when making the sparse cut. Write \(\mathcal D\) for the original return core, T for the surviving packing sites, and U for the region after cutting. The outside boundary in \(\mathcal D\) and the number of omitted packing sites are \(o(m)\).

**Theorem.** For a sufficiently large fixed footprint bound there is a constant C such that every network K in \(U-T\) satisfying the following conditions has
\[
                          |V(K)|+|E(K)|\le C(1+d).
\]

* K is the union of simple paths between two distinct terminals. A single edge is allowed.
* Except at the terminals and at d further sites, all original \(\mathcal D\) incidences are retained.
* The prices of these paths agree modulo some odd integer greater than one, possibly depending on K.

There is no logarithmic factor, degree restriction or dependence on the sizes of W decorations. This result concerns the bare core. It is a written and computer-assisted implication using [the odd slot theorem](odd_slot.md), the entry rule, [the chain test](odd_chain.md) and their earlier dependencies.

## Accounting on the rooted decomposition

Fix an odd prime divisor q of the modulus. Root the reduced SPQR decomposition at a new terminal edge, opening each node at its parent. Through prices at each expansion agree modulo q by substitution higher up. Use the conventions of [clean strands](clean_strands.md#decomposition-and-clean-pieces). If \(d=0\), the odd slot theorem gives a path of at most 17 edges.

Keep the nodes with an exceptional site in the open interior. These form a rooted subtree. At a node let k count its kept children, called holes, and j count exceptional sites introduced there among the nonpole skeleton vertices. Then \(\sum j=d\). Ordinary child expansions are actual paths of length at most 17 by the odd slot theorem. Their poles may be exceptional. Every open position on these paths is bivalent in the original bare core.

We prove a bound \(O(1+j+k)\) per node, including unkept expansions but excluding the open interiors and edges of holes. At P at most one ordinary link is possible. Two such paths with their common ends form a full congruent nonpath subnetwork, excluded by the same theorem. At S split off the k holes and j exceptional positions. Each remaining interval has at most 17 edges by the branching test, giving the bound there.

## Rigid nodes with holes

Use the [band description](odd_slot.md#rigid-pieces-and-their-bands) at R, representing each hole by any actual through price for the congruence tests. Every ordinary link internal to a band has length divisible by q. At most \(2k\) bands meet a hole endpoint. There cannot be eight consecutive intermediate bands avoiding all hole endpoints by [the short cycle argument](odd_slot.md#bounding-the-number-of-bands). That proof uses only their actual internal links and intervening seams, with no mark conditions at skeleton sites. Thus there are \(O(1+k)\) bands.

For an intermediate band remove its internal holes. The remaining skeleton graph has at most \(4+2k'\) sites of degree below three, where \(k'\) is its number of internal holes. Its physical ordinary strands have original bivalent interiors. The [branching bound](stretched_branches.md#lifting-the-tree-calculation) gives at most \(31(4+2k')\) sites including isolated ones.

### An end band with a high-degree terminal

At a band with one or both actual terminals take G consisting of the band, its actual terminals, all ordinary internal edges and all ordinary arms to those terminals. Count logical edges, keeping their physical prices. Do not include the parent edge. Put in Z the actual terminals, seam endpoints on the band and endpoints in G of holes. Thus \(|Z|\le2k+6\). Every other site of G retains **its full star in the capped skeleton R**, even if it was exceptional for another purpose. Write \(n=|V(G)|\).

From the actual terminals take distance layers in G. With \(M=10^4\) choose a layer at some \(1\le l\le M\) of size at most \(n/M\). Add it to Z, writing B for this enlarged set. In the induced graph at distance at least l, including the sites not reached, all edges are internal to the band. Low degree can occur only in B. The branching bound gives at most \(31|B|\) such sites.

The near graph through layer l has at most two components, each of diameter at most \(4M+1\). The two terminal balls are either separate or touch at distance at most \(2l+1\) between terminals. Each nonbridge block inherits the diameter bound, since an exterior excursion cannot help a simple path between two block sites. Its physical expansion has diameter at most \(17(4M+1)+34\).

Each such block contains at most one F subdivision site in its expansion. Here we count only F's in open strands. Use [the fundamental cycle proof](odd_slot.md#at-most-one-f-even-before-an-order-bound) within this block. Each fundamental cycle has order below \(1.4\cdot10^6\). For a run of those cycles avoiding F subdivision sites and using at most one actual terminal per cycle, the nonterminal skeleton sites are in one component of the clean internal graph. This uses overlap on at least two sites between successive cycles. That component has order at most seven by [the orientation argument](odd_slot.md#components-using-clean-internal-strands). Such a run thus lies on at most nine skeleton sites and the strands between them. The same shortest-chain estimate, with at most three runs and four other fundamental cycles, stays below the \(10^8\) footprint allowance.

For a logical nonbridge block H in the near graph call its sites of B and its cutvertices of the near graph **ports**, and let t be their number. Removing the actual terminals from H gives at most \(t+1\) components. If there is more than one, each must have a port. Indeed without a port every incidence of R at these sites lies in H by full stars and privacy of nonjoint vertices. The component could then leave only by the actual terminals, violating 3-connectivity since another component survives. Each such component has at most fourteen sites. After deletion of the at most one internal strand with an F position, every remaining connected piece has at most seven. Hence
\[
                             |H|\le 2+14(t+1).
\]
An H with \(t\le2\) has an unmarked nonjoint site. The set of all such sites in H can leave in R only via the t ports, so H must span R. In that case it is the only nonbridge block and we are done with the near bound.

Otherwise take the block incidence forest of the near graph, using a star center for each nonbridge block and ordinary edges for bridges. Delete all unmarked leaves adjacent to block centers once. A center now has degree t, at least three. Every unmarked site outside nonbridge blocks still has degree at least three by full stars. Every other surviving unmarked site is a joint of degree at least two. Thus the sum of center degrees is at most \(3|B|\) by the tree degree sum and the marked leaves. There are at most \(|B|\) unmarked sites off the nonbridge blocks. Isolated sites are marked. Adding the block bounds, the near graph has at most \(100(|B|+1)\) sites. Together
\[
                      n\le131(|Z|+1+n/M)=O(k+1)
\]
after absorption, with an absolute constant.

### Paying for the edges

The total number of skeleton sites at R is \(O(k+1)\). There are linearly many ordinary edges. Indeed the seam and arm counts are linear by simplicity of the local capped bands. Within each band the ordinary internal edges are 2-degenerate, by applying the odd-divisor branching test to every subgraph. Each ordinary edge accounts for at most 17 physical steps. This finishes the per-node estimate.

## Long strings with one continuing child

A kept leaf has \(j>0\). Nodes with positive j and nodes with at least two kept children together number less than \(2d\), and the sum of k over them is \(O(d)\) by the rooted tree identity. It remains to pay for \(O(d)\) strings of nodes with \(j=0,k=1\).

Each of those nodes has bounded bare size by the estimates just proved. At each nonseries entry one ordinary P bypass or the ordinary links of R remain, with two entrance poles and two poles of the single hole. Between successive such entries there is at most one S, contributing one flank path on each side, allowing length zero. Every internal site of each ordinary path or flank is a true bare bivalent. Two successive P entries have some positive flank length between them by reduction. These are exactly the hypotheses of [the chain test](odd_chain.md), which gives a constant bound on the length of these strings. The end S nodes are counted directly.

For the order of constants, the \(10^8\) footprint bound suffices for the per-node estimates. With the resulting absolute size bound per unexceptional one-child node, the chain proof then chooses a larger fixed footprint allowance if necessary. Use the cut for this larger allowance from the beginning. Neither the per-node constants nor the old finite template tests use the larger bound as an input to their numerical estimates. This proves the theorem.

In particular a set of d internal losses of bare incidences is sufficient for this accounting, even if those d sites have high degrees. An outside set of only d **neighbors** that causes incidence losses at many other sites gives a different problem. The conclusion concerns an odd common divisor. A common divisor of four alone is not covered.
