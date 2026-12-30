# Packing after arbitrary three- and four-seam contractions

30 December 2026 UTC. The [mixed bare and flexible proof](mixed_turn_quota.md) admits a fourth seam. In particular no matching or orientation on the four-seam sites is needed.

## 1. Result for cubic graphs

Let H be a finite 2-connected simple cubic graph without a dyadic cycle. Partition its vertices into nonempty connected pieces of orders at most B with \(B\ge2\). Take **all** edges between pieces as seams. Assume each piece has three or four seams. Allow parallel seams in the quotient. Let n be the number of pieces and \(G=10^{50}B^8\).

Then **every** maximal packing by vertex-disjoint simple quotient circuits of orders from two through G covers \(s\ge n/21\) quotient sites. Parallel pairs count as circuits of order two. The pieces need not be induced cycles, 2-connected, disjoint internally from every short physical cycle or supplied with a fixed order of transit. Only the quotient packings are considered.

## 2. A maximum-degree-four extension of the mixed quota

Take a nonempty simple logical graph Q of order m, maximum degree at most four and girth at least G. Use disjoint connected pieces of order at most B and unit seams for the logical edges. Require at each turn either common contacts or two actual simple passages between the distinct contacts differing by one or two. Require in addition that at a site of logical degree four **all** its contacts are distinct. Define
\[
                  z=\sum_{x\in V(Q)}\max(0,3-d_Q(x)).
\]
If the physical graph is dyadic-free, then \(m<10z\).

Here are the details of the changes to the [mixed quota](mixed_turn_quota.md). Assume \(z\le m/10\). Keep all constants and use the same choice of successive shortest cycles as polygons. In the notation of the [tree-label proof](short_quotient_packing.md#2-greedy-polygons-and-small-tree-labels), let \(h_S,h_T\) count the sites of degree four among the polygon and forest sites. Then
\[
                S+h_S-z_S=2a+f,\qquad f=v+2c+h_T-z_T .
\]
In particular \(2S+h_S\ge m-z\), so \(S\ge0.30m\). To cut off trees of order at most r use the subtree threshold \(\lfloor r/4\rfloor\), since there can be four child subtrees. This uses at most \(5v/r\) cuts. In each resulting tree of order w the total of contacts, incident cuts and deficits is at least \(w+2\). Each tree meets each polygon at most once, by the same shortest-cycle test. Two contacts even at one polygon site give a short cycle, since two edges with the same ends are excluded by simplicity.

Keep the same fractional links of total weight E. Now
\[
        2E\ \ge\ S+h_S-z_S-z_T/2-5v/r
             \ \ge\ S+\max(0,m-z-2S)-z-5m/r .
\]
This still gives \(E>0.38S\). For \(S\ge0.45m\) simply drop the maximum. For \(S<0.45m\) the right hand side is at least \(0.8m-S-5m/r>0.76S\).

Each position on a polygon has weight at most two, and at most one if its degree is below four. Each label still appears at most twice per polygon since it has at most one contact there. The pair count of 400 is unchanged. In that calculation two distinct labels may have coincident contacts at one or both ends. The intervening arc there is trivial. Two internally disjoint links between the same two vertices still give a simple cycle unless both are a direct edge, which simplicity forbids.

### Real baselines and returns

Assign a fixed spanning tree inside each physical piece. Use the actual paths in these trees for every baseline passage. A degree-four tree metric need not be a sum of incidence labels. In the nested-return calculation use **actual positions on the expanded baseline path**, measured in edges. For clarity, replace every logical site structurally by its fixed tree, and every site-to-site edge by its seam. A label tree is then still a tree after expansion, a polygon window is a tree, and an active polygon has one cycle with trees attached. For the chosen spanning tree inside a fresh active polygon or the path terminal, delete a single seam of its cycle.

In the [blocked-neighbor construction](uniform_path_edges.md#blocked-neighbors) use the same matching of labels and sites. Stop an approach at its first physical meeting with the base path inside its specified old object, a polygon, window or label tree as appropriate. For an approach in a polygon take a path to the base path which also projects to a simple path in the logical polygon until the first site used by the base path. In that site's piece follow the tree to first physical contact. This gives a single tree path at the junction when joined to the retained side, even when the third or fourth seam arrives at a branch off the path inside the piece. For a used label or window use uniqueness of paths in the expanded tree. In all cases there is only one passage through any physical piece of the resulting return. Indeed a simple path in an expanded tree of pieces cannot reenter a piece after leaving it, and at a polygon junction the part before the first occupied site avoids all used polygon sites. In a fresh polygon or in the terminal the chosen spanning tree is also a tree of pieces. Widely separated old objects and distinct labels and fresh sites give exactly the disjointness used in the cited construction.

The outer, inner and exchanged physical circuits therefore have the original parity identity, with the tip positions measured inside expanded pieces. The one divisible by four admits the [long-section price argument](mixed_turn_quota.md#4-a-long-return). The cost estimates remain the same since a single transit in one piece, with its outgoing seam, costs at most B. Changing an internal active arc replaces its tree passages independently. None of its logical pieces can appear elsewhere in the circuit.

### Sparse and dense departures

Use exactly the [density test](mixed_turn_quota.md#2-baselines-tree-labels-and-scales) with \(\lambda=10^{-6}/B^2\). All degree-four positions are marked on any polygon containing them. On sparse polygons discard the links at marked sites at cost at most \(2\lambda S\). Each remaining contact there has weight at most one. Therefore the active-block calculation gives the same list of at least \(0.36D\) positions on sparse polygons, and all the sparse Fourier choices apply. Unmarked turns have coincident contacts, and their equal endpoint corrections still cancel.

On a dense polygon the \(0.36D\) residual weight gives at least \(0.18D\) positions. The proof for a dense polygon needs **only one** exit in the block different from the arrival position. In a passive window there is no need for a different position, since a single transit suffices between the two contact seams. Even here one could discard the arrival position at cost at most two within the slack of the passive threshold. The pressure bound at a terminal uses at most \(800H+8\cdot400\) links for the exclusions.

The charge per active block is therefore still \(3D/8\), the total passive charge is still below \(0.001S\), and the discarded \(2\lambda S\) fits the margin against \(E>0.38S\). This proves §2.

## 3. Handling every four-seam piece

A three-seam piece has the required passages by [the block-tree test](mixed_turn_quota.md#6-full-pieces-with-three-or-four-seams). For a four-seam piece make the following refinement as needed.

1. If two seams share a contact, in a cubic graph that vertex has internal degree one. Separate it as a singleton, keeping its one internal edge as a seam to the remaining connected piece. Both resulting pieces have three seams.
2. If all contacts are distinct, each contact has internal degree two and every other site has degree three. The only obstruction to the block-tree test would be a pair of contacts joined by an all-bridge route. As proved there, it is a single bridge. On removing that bridge, each side contains its given contact and at least one other seam of the original piece. Indeed the endpoint has a further internal incidence, so the component hanging there must lead to a seam, by 2-connectivity of H. Thus each resulting piece has exactly three seams including the bridge. Split there.
3. Otherwise retain the piece intact. All pairs have the required switches and all contacts are distinct.

The refinement never needs more than two pieces per original site. It can create parallel pairs, which pose no problem in the next step.

Remove the s packed sites **in the original quotient**, then refine the surviving pieces as above using the original contacts. In the resulting logical graph each original piece has been replaced by a vertex or by a single edge. Every circuit projects to a nonempty closed trail in the remaining original quotient using no seam twice. Such a trail contains a simple circuit of order no larger, counting parallel pairs. Hence the refined remainder is simple of girth greater than G. All retained turn options and the distinct-contact condition at degree four persist. Prior to deletion each refined site had degree at least three. At most two seams per deleted original site went outside the removed set, since two incidences were used by its own circuit. Therefore \(z\le2s\) in the refined remainder. Its order is at least \(n-s\), and §2 gives \(n-s<20s\) unless it is empty. This proves §1.

The result is a written restriction on surviving cubic graphs. It puts no upper bound on the number of bounded logical circuits. A [local checker](check_four_seam.py) with [receipt](check_four_seam.txt) tests the degree count and block-tree cases.
