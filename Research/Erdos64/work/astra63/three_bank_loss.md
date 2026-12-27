# Linear loss for disjoint three-port pieces, including adjacent critical turns

**Theorem.** In a finite connected simple dyadic-free host take disjoint connected induced pieces, of order at most P each. Each has three bivalent ports with one outward edge per port. Every other site of a piece is cubic with no outward edge. Assume

1. adding one apex at the three ports of each piece gives a simple 3-connected graph,
2. each nonempty proper subfamily within one component of the logical graph has at least three physical edges out of its union,
3. each piece is nonbipartite.

The logical graph Q has one site per piece and every physical joining edge between different pieces. Write U for the physical union, z for the number of edges leaving it, and t for the number of pieces that are triangles. For an effective constant depending only on P,
\[
                        |U|\le C(P)(1+z+t).                     \tag{1}
\]
The seven-site piece of mask 439472, including **any arrangement** of its turns of negative slack, has no charge in t. There is no assumption on distances between pieces, overlap of cuts outside the family, or growth of a global minimum.

In a 3-edge-connected cubic host the first two cut conditions hold for any such disjoint three-edge shores. For the first, the boundary in the apex graph of any set avoiding the apex is the physical cut, and cubic 3-edge-connectivity gives 3-vertex-connectivity. In a least cubic [one-defect comparison](terminal_comparison.md#exact-reduction) the third condition holds automatically. Indeed a bipartite three-pole has all ports on one side by degree sums. Add one edge between two ports. Every new cycle is odd, yielding a smaller dyadic-free one-defect witness. This is also a separate alternative to (1) if a bipartite piece occurs in a larger candidate.

In particular a spanning assembly without single-triangle pieces has bounded order under these conditions. If the family lies in a qualifying core W of a cubic host, put \(a=|W\setminus U|\). Then \(z\le3a+|\delta(W)|\) and
\[
                   |W|-a\le C(P)(1+3a+|\delta(W)|+t).
\]
The cut conditions also hold for the eligible three-shores of [Vivian's Pass 250](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md) under its exclusion of cyclic full one-shores. A connected subset with boundary one or two in a piece or any proper connected union with that boundary would itself be a full cyclic lower shore, excluded by eligibility. For disconnected sets apply this to a component, since the relevant outward cuts are positive. Nonbipartiteness is still a hypothesis unless the separate comparison applies.

One can also omit a triangle from t when it is assigned a neighboring donor piece with whole-turn slack at least three on both turns using the seam between them. Require distinct donors. Assign two units from the donor to the triangle across that seam as in [the width test](three_bank_width.md#statement). Use these adjusted slacks in the score comparisons below. They sum to the same amount on a closed cycle, and each is at least minus one. At a trivalent paid triangle mark only the pair avoiding the assigned seam as negative. At a donor the other pair already has slack at least one, since no exceptional seven-site piece or triangle can be a donor. At a charged bivalent the bound of minus one still suffices even if its paid incidence is missing from a block.

The constant is very large. Neither the existence of the family nor a sufficient bound on the single-triangle count follows from the inequality. In particular (1) alone does not dispose of all small cores.

## Price inputs and a strip

Use the [whole-turn margin](three_bank_margin.md) and [the score and matching lemmas](three_bank_width.md). All graphs in the proof below count **logical** sites unless physical edges are specified. A logical simple cycle independently realizes a whole price at each site, including one seam. Use a and V for the least and greatest whole prices at a turn and \(\gamma=V-2a\). Every turn has width at least one. Use \(L=200P\), \(R=3\cdot2^L\), with P an integer at least three. Two consequences of [the price argument](three_bank_width.md#when-a-cycle-is-long-enough) are useful.

* A logical cycle of length at least L with sum of actual \(\gamma\)'s at least minus two gives a physical dyadic. Here every cycle is parity eligible by hypothesis 3.
* For any logical cycle of \(k\ge P+1\) sites whose summed extrema are A and V, every even price in \([A+E,V-E]\) occurs, with \(E=P(P+2)\). Indeed reserve P turns with a change of one or two, set aside one additional turn for parity and drop at most one odd maximum jump. Each of these at most \(P+2\) charges is at most P. As in the price argument, all remaining jumps extend the interval. No slack premise is needed here.

A strip consists of consecutive disjoint layers. Each contains two vertex-disjoint tracks joining the two entering positions to the two exiting positions in some order, possibly with a track a single vertex. In each layer there is a rung joining the two tracks and meeting them only at its ends. Successive layers are joined by two disjoint paths continuing the tracks, with interiors private to that interface. Suppose the chosen tracks and rung of any one layer together with the interior sites of its **preceding** interface use at most c sites, \(c\ge2\).

Put \(W_c=4cP\) and let \(H(c)\) be the least power at least \(P(2E+W_c+P+2)\). There cannot be \(H(c)\) layers. In fact the first and j-th rungs, with the intervening tracks, give one simple cycle for each \(j\ge2\) on \(2j\le k_j\le cj\) sites. If \(V_j\) is its greatest physical price, then
\[
                        V_{j+1}-V_j\le W_c .
\]
The same two tracks are continued from the first rung. The first portion is unchanged up to the two ends of rung j. At most two old turns there change, and all new sites belong to the last two layer budgets. No monotonicity is needed.

Write \(D=H(c)\). We have \(V_2<D+E\) and \(V_D\ge2D\). At the first j with \(V_j\ge D+E\), we have \(V_j<D+E+W_c\), and \(k_j\ge V_j/P\ge2E+W_c+P+2\). Since \(V_j-A_j\ge k_j\), the second price assertion realizes D. This strip uses each logical site just once, regardless of the order of connections inside different layers.

## Opening the logical graph

First work in a simple 2-connected subcubic graph D of logical sites, with given incidences at their physical pieces. Mark as **charged sites** all sites of degree two in D and all sites carrying triangle pieces. Write q for their number. Assign score +1 on every turn except the unique distance-three pair of a trivalent site carrying mask 439472, which gets −1. At a charged site use +1 on every turn. Here we give the unadjusted proof, with the donor variant using precisely the changes above. Away from charged sites each score is at most the actual \(\gamma\). At every site, charged or not, \(\gamma\ge-1\).

Apply the matching deletion in [the width proof](three_bank_width.md#a-matching-deletion) to D, obtaining the spanning 2-connected graph F. Every bivalent in F has retained score +1, and any edge that could join two negative turns in F belongs to a cut of size two. We use the following consequence proved there. Each nonempty proper side of a two-edge cut of F has a simple passage, counting both turns at the cut edges, with **total score at least one**. In particular an uncharged such side has a passage with actual slack sum at least one. These conclusions concern the assigned scores and need no bound on q. The edge restoration and width bounds of that note are not needed for (1).

If F is a cycle, all its sites have positive score. Summing the actual slack gives at least \(|F|-2q\). Thus \(|F|\le L+2q\). Otherwise fix one trivalent root site.

### A tree of highly connected parts and two-edge cuts

We specify a decomposition of F to make the later estimates on all the contacts simultaneous. Its nodes alternate between parts and rings.

* At the root compress every maximal two-edge side avoiding the root site into a virtual edge. As in the positive-passage proof these sides are disjoint and nonadjacent by submodularity. Each has two different outside neighbors by 2-connectivity. The complement is not a singleton since the root has degree three. All bivalents are absorbed. The resulting cubic torso T has no cut of size at most two. Cuts lift across the virtual edges, and a remaining two-edge side avoiding the root would already have been absorbed. The retained torso vertices form one part.
* Each replaced side X is connected. Its bridges all separate its two attachments, since there is no bridge of F. Therefore deleting its bridges divides it into a **linear sequence** of connected blocks from one attachment to the other, each a singleton or a nontrivial bridgeless graph. The sequence can have one member. Form a ring node incident with the parent part and with the parts rooted at these successive blocks. The two old attaching edges and the bridges between the blocks are the actual seams around this cyclic list. When there is just one member there are two seams to the parent.
* A singleton block is a bivalent site of F and gives a singleton leaf part. A nontrivial block Y has two distinct attachment sites x,y. Treat it as in the [positive-passage construction](three_bank_width.md#a-positive-passage-through-every-side-of-a-two-edge-cut). Compress its maximal two-edge sides missing x,y, and add a marked edge xy for the parent ring. Its torso is again cubic and 3-edge-connected. The retained vertices form this part. Each further replaced side gives another ring and the recursion continues.

Part vertices partition \(V(F)\). Every torso edge is direct or represents one incident ring. In the latter case removing the part from that ring opens a chain between the two ends of this torso edge. The chain together with all its attached offshoots is a two-edge side of F. In particular a tree edge of the decomposition separates F along exactly the two ring seams at the incident part. These statements follow inductively from the ordered bridge description, and also describe the parent edge of a nonroot torso. The regions represented by different virtual edges at a single torso are disjoint. They can be expanded along positive passages independently.

A direct edge of a torso cannot join two negative turns. The projection of a two-edge cut of F separating its ends to the torso sites would give a cut of size at most two there, by using the internally disjoint representatives of the edges. Hence every cycle in a torso which avoids charged part vertices and uses only virtual edges representing uncharged regions lifts to a cycle of nonnegative actual slack. In fact every such virtual passage contributes at least one. On counting it as a positive entry next to the endpoint turns, there are no consecutive negative entries around the circuit. This also holds on a pair of parallel torso edges, whose actual representations give a simple cycle since F is simple. Such a lift has fewer than L sites.

## Bounding one uncharged branch

We first bound the order of the whole descendant subtree at a nonroot part, **provided it contains no charged site**. The corresponding physical portion of F is a single block of the preceding ring with its two attachments. The singleton case has order one. At a nonsingleton part every torso cycle avoiding the parent edge lifts with nonnegative slack as above. Deleting the parent edge leaves a 2-connected graph for a simple cubic 3-connected torso. Indeed it stays connected on deleting any one site, since the original graph with one site deleted is 2-connected. The two-site triple-edge case leaves two parallel edges.

Thus every other torso edge is on a cycle avoiding the parent edge, and the torso has at most R vertices by the cubic ball bound, since its diameter after the deletion is at most L. Every downward virtual edge has a positive representative passing through **all** its child blocks in order, choosing a positive passage in each. It uses fewer than L sites in total since it is on such a lifted cycle. In particular at most L child parts occur on any downward ring. The number of child parts of this part, over all downward rings, is at most \(2RL\).

To bound depth, follow any downward branch of nonsingleton parts. At a part with both an entrance and a chosen downward exit, denote these two virtual edges in its torso by e and f. There is a cycle containing both, by 2-connectivity. On deleting e,f from the cycle the rest gives two disjoint tracks, allowing trivial tracks for shared endpoints. The torso with e,f removed is connected by 3-edge-connectivity. Thus there is a rung, obtained by trimming a shortest connection between the tracks. In the two-site triple case both tracks are trivial and the third edge is the rung.

Expand all used virtual edges other than e,f by their short positive representatives. A traversed downward ring connecting this part to the chosen child yields two linking paths. They go around the ring on its two sides up to that child, traversing all intervening sibling blocks by their short positive passages. The combined number of their interior sites is less than L. All other virtual expansions and different interfaces are disjoint by the tree description. Consequently this is a strip with budget \(c=4RL+4\), since there are at most R torso sites and fewer than \(2R\) edges to expand there. The strip bound proves that
\[
             N_0=R(2RL+1)^{H(4RL+4)+2}                            \tag{2}
\]
bounds the order of the uncharged descendant subtree. There can be a last nonsingleton part without an exit and a final singleton. Counting those two levels is sufficient in (2).

## The subtree carrying the charges

Let S be the minimal subtree containing the root part and all parts with charged sites. Mark these parts and also every node of S of degree different from two in S. There are at most \(b=3(q+1)\) marked nodes. Indeed every leaf is among the prescribed parts, and the number of nodes of degree at least three is less than the leaf count. A one-node tree is included. The other nodes form alternating paths. A part in S contains its own sites only, excluding the sites assigned to other parts of S.

At a nonsingleton part in S write r for the number of its incident rings in S and j for its own charged site count. Remove in its torso the r corresponding virtual edges and every edge incident to a charged site. This deletes at most \(d=r+3j\) edges. Every cycle left is shorter than L by positive lifting. Each component after additionally removing all bridges has at most R sites. Indeed a nontrivial bridgeless subcubic component is 2-connected. If there are several components of this last kind, counting also singletons, contract them and retain the bridges, obtaining a forest. Each node of degree at most two in the forest needs an incidence of a previously deleted edge by 3-edge-connectivity of the original torso. There are at most \(2d\) such nodes and no more branching nodes, so the original torso order is at most \(R(1+4d)\).

Thus each unmarked part of S has order at most \(B_0=9R\). In a path of at least two consecutive unmarked parts of S joined by unmarked rings we next bound the actual size of each layer and its connectors after excursions off S.

### Clean paths have bounded length

At such a part let e,f be its two virtual edges toward S. Every remaining virtual link h in its torso is a chain of p uncharged child blocks on a ring outside S. These have combined order at most \(pN_0\) by (2). We claim
\[
                             p\le L+2B_0 .
\]
If h belongs to a cycle after removing e,f, use its positive representative to get \(p<L\). Otherwise h is a bridge after the removal, since the remaining graph is connected. On restoring the two removed edges **both cross the cut of h** by 3-edge-connectivity. In particular any path between the two ends of e avoiding e,f has to use h. Name the edge toward an unmarked neighbor e, interchanging e and f if necessary. Choose such a simple path at this part and the analogous path between the ends of the incoming virtual edge in the neighboring part, avoiding its two S edges. These exist by the same connectivity assertion. Complete the cycle by the two routes on the intervening ring, using positive passages through all intervening uncharged child blocks. All expansions are private. In the resulting simple cycle at most \(2B_0\) original torso sites can contribute negatively, each by at most one. The expansion of h contributes at least p. Thus if p exceeds \(L+2B_0\) the cycle is long and has nonnegative slack, impossible.

The same argument, just choosing the two connecting paths on opposite sides at successive unmarked parts, bounds by \(L+2B_0\) the total number of off-S child blocks on their intervening ring. In this case the positive contribution comes from those blocks themselves. An unmarked ring has exactly two neighbors in S. All its other neighbors are uncharged descendants because S contains the root.

Use the two tracks and a rung in each of these unmarked torsos as in the depth argument. Expand the other virtual links and the joining routes between parts. The strip budget can now be taken to be
\[
                    c_1=B_0+(2B_0+1)(L+2B_0)N_0+2 .
\]
It follows that each unmarked path in S has at most \(2H(c_1)+1\) nodes, including its ring nodes. Paths with zero or one part already meet this bound. Suppressing all such paths leaves a tree on the marked nodes. Hence
\[
           |S|\le b(2H(c_1)+2),\qquad
           n_S\le R(9|S|+12q),                               \tag{3}
\]
where \(n_S\) is the total number of logical sites of the parts in S. The second inequality sums \(R(1+4r+12j)\), using that the sum of r over the parts of S is \(|S|-1\). A singleton contributes just one.

## Charging the remaining rings without counting a charge repeatedly

Compress the off-S excursions as follows. Retain the \(n_S\) original sites of the parts of S, and every direct edge between them. For a ring of S, between cyclically consecutive S parts replace the entire intervening chain of off-S child blocks by one edge. For a ring outside S incident with an S part, replace the sequence around it back to that part by one edge. These are exactly the remaining connections. Each new edge e represents \(p_e\) uncharged child subtrees in series, allowing zero for a direct edge. All these subtrees are disjoint and account for all sites off S. A ring outside S returns to distinct sites in its incident torso. A direct link along a ring between consecutive retained parts is counted only once, with zero intervening blocks. No singleton part of S needs such a return, since the root is nonsingleton and a singleton is a leaf part. Thus the compressed multigraph is loopless. It is connected and bridgeless since the original graph F is and each removed chain has just two contacts. It remains subcubic.

Any simple cycle of this compressed graph on k sites lifts by the positive passages to a cycle with at least \(p=\sum_{e\text{ on cycle}}p_e\) sites and actual total slack at least \(p-k\). This is a **simple** cycle in F, since the replacement paths have private interiors. A pair of parallel edges has at least one genuine expansion since F is simple. Each retained site has actual slack at least minus one regardless of the charges. If \(p\ge\max\{L,k\}\), this forces a physical dyadic. Therefore \(p\le Lk\).

Take a uniformly random even edge subset of the compressed graph. Each edge occurs with probability one half since toggling a cycle through it reverses its membership. Every such subset decomposes into vertex-disjoint cycles by the subcubic degrees, allowing a pair of parallel edges. The preceding bound on each gives
\[
      \tfrac12\sum_e p_e\le L n_S,
      \qquad |D|=|F|\le(1+2LN_0)n_S.                            \tag{4}
\]
This is an average of a cost bound already proved for single circuits. It requires no inference from the length of a disconnected even support.

## General logical graphs

Equations (2)–(4) give, for instance, \(|D|\le A(P)(q+1)\), where
\[
            A(P)=(1+2LN_0)R\big[27(2H(c_1)+2)+12\big].
\]
This includes a single cycle by the initial observation. Return to the logical graph Q. Components of order at most two can be charged directly. Every larger component is simple, since parallel links would leave at most two incidences at their pair, contradicting condition 2.

For a larger component of exterior count \(z'\), delete its bridges. Contract the resulting blocks, including singletons, to form a tree. If there is more than one block, each tree site of degree at most two requires a missing incidence by condition 2. Thus there are at most \(2z'+1\) blocks in all. The sum of positive deficits from three on their vertices is \(z'+2(\#\text{blocks}-1)\), counting the deleted bridges. Each nonsingleton block is 2-connected and the preceding bound applies with q no greater than this block's deficit plus its triangle count. A singleton is also covered at that cost. Summing gives a bound of \(A(P)(7z'+t'+1)\) for the component with \(t'\) triangle sites. In a connected host the number of components is at most \(z+1\). This proves (1), for example with \(C(P)=8P A(P)\).

## Status and controls

The graph steps here are written deductions. The [margin theorem](three_bank_margin.md) uses an earlier finite classification. The [matching and positive-passage assertions](three_bank_width.md) have finite controls. The separate [strip check](check_three_bank_loss.py) verifies the crossing arithmetic and the ring decomposition on explicit small graphs. Run `python -B check_three_bank_loss.py` with assertions on. No Lean verification is claimed.
