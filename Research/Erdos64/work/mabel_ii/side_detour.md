# Using one large side before entering another

1 January 2027 UTC. This improves the logarithms in [unrestricted logical volume](../astra63/unrestricted_log_volume.md) and gives a direct bound without using a maximum-degree-to-order theorem. We use its full-star hypotheses, [the paid block cut](../astra63/bounded_interior_growth.md#3-a-long-cycle-pays-at-a-single-entrance) and the [folding charge](rooted_volume.md#2-branching-along-the-block-tree). A separate path through a second side pays for large multiplicity in a small block.

## 1. Statement

Take a finite simple logical graph G, a set Z of exceptional sites and true private slots on all edges. Require the physical expansion to be simple, dyadic-free and of order below N, with all interior stars full. Every site off Z has degree at least three. Require also the following form of the three-neighbor condition. Each nonempty set outside Z with at least three complementary sites in G has at least three distinct exterior neighbors in G. For example these conditions hold in a subgraph of a simple 3-connected skeleton where only Z can have lost any incidence. They also allow disconnected graphs.

Use \(L\ge2\) as a bound on the number of sites of a simple logical path, and r as a bound on every slot maximum. Set
\[
       B=\max\{16,L,|Z|,\lceil\log_2(2+r)\rceil\},\qquad H=\log_2 B .
\]
Then
\[
           \boxed{\quad\log_2(2+|G|)\le 2048(H+\sqrt{LH}).\quad}          \tag{1}
\]
At an ordinary opening the consequence is \(\log(2+n)=O(\sqrt{M\log(2M)})\) for logical order n, including at an unenclosed root. The application uses a split along the marker ends, as detailed in §7. This tightens [the direct subexponential estimate](order_rate.md#1-at-the-actual-skeleton). In a regime with polynomially many exceptions and polynomial log prices relative to L, the form \(L\gtrsim\log^2 n/\log\log n\) agrees in scale with the [Blanchard, Fischer, Lachish and Reidl bound](https://arxiv.org/abs/1903.02508) for 2-edge-connected cubic graphs. The hypotheses here involve a real forbidden-length comparison.

Use cuts S containing Z, padded to at least three sites (graphs of order below three are immediate). We keep \(|S|\le2B^2\). There are at most \(2|S|\) components off S. For each block D of any such component, including bridges of order two, if its circumference is below \(k\ge3\) then
\[
                              |D|\le |S|3^k.                              \tag{2}
\]
These are [the component and treedepth estimates](rooted_volume.md#2-branching-along-the-block-tree). The initial cut can have at most B sites. In particular the power comparison in that note uses at most \(2B\) different powers.

## 2. The useful sides have two contacts

In a component Q off S, root its incidence tree of blocks and vertices at a specified vertex z. Use the heavy sites, first light sites u and their entire descendant sets \(W_u\) of [the folding charge](rooted_volume.md#2-branching-along-the-block-tree). Heavy means at least three edges to S counting the whole descendant set. The root is heavy by the three-neighbor condition. The heavy sites number at most \(B^5\), and there are at most \(B^6\) groups of first light sites formed by common parent block. These absolute counts also cover all components together. Recall the proof uses one charge at each fixed depth on disjoint portions by merging the S labels, then projection separately for each power. It does not assume a bound on the order of an individual light portion.

If \(W_u\ne\{u\}\), any child block of u has a connected open side reaching at least two distinct sites of S. Indeed its only other possible exterior neighbor is u. Hence there is just one such child, its open side \(U=W_u-\{u\}\) has exactly two edges to S, to distinct labels a,b, and u has no edge to S. The same reasoning down the side gives a **chain** of at most L blocks in \(G[W_u]\) rooted at u. Every subsequent child requires both edges, so branching is impossible. The only outside neighbors of U in G are u,a,b. All calculations in this argument count logical edges.

## 3. A long route from either end of the side comparison

In such a side put \(p_u\) equal to the longest simple path length starting at u and staying in \(W_u\). There is a simple path from u to **one** of a,b with all internal sites in U, of length at least
\[
                                  p_u/15-1 .                              \tag{3}
\]
No prescribed choice between a and b is claimed.

To see this, keep the edges meeting U and complete u,a,b to a triangle. The graph is 3-connected, since after up to two deletions a component missing the remaining triangle sites would be a set in U with at most two exterior neighbors in G. By [Locke's theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) it has a simple cycle of length \(l\ge2p_u/5\).

If this cycle meets at least two triangle sites, one segment between successive such sites has length at least \(l/3\). If its length is one, (3) is immediate from any true route. Otherwise the segment is internal to U apart from its ends. If it uses u we are done. If its ends are a,b, go from u into U up to a first interior hit of the segment and keep its longer half. This is simple and avoids every added edge. If the cycle meets at most one triangle site, it is contained in \(W_u\), since a and b each have just one edge to U. Merge a,b to a new vertex w, simplifying its edges, and keep the edge uw in this auxiliary graph. This gives a 2-connected graph on \(W_u\cup\{w\}\): U is connected and reaches both ends, and after deleting an interior site each surviving component reaches one of u,w by the three-neighbor condition. Use disjoint approaches from u and w to different cycle sites, possibly a trivial approach at u. They cannot use uw. Keep the longer arc and restore the last edge to a real contact. This proves (3).

The next use of (3) needs **both labels to be available**. The fact that the path might end at an old, inaccessible label cannot be handled by replacing that label with a new edge.

## 4. How an exploration starts and advances

We follow a part of large order. Its order before a move is bounded by the order after the move times the stated factor. Start by treating the at most B initial cut sites separately and choosing a largest component of \(G-S\) with arbitrary entrance. This costs at most \(B^3\) if a component exists. The exploration is divided into stages. In the first stage the region is this component and the root is its entrance. Every subsequent stage starts at a whole nontrivial side \(W_x=\{x\}\cup U\) of §2 attached at x, with root x. In particular **only two edges of U go to the cut at the start of that stage**. The possible other incidences of x are immaterial.

For a stage let p bound the path budget exactly by taking the maximum length of a simple path starting at its root inside its starting region. If \(p\le64H\), stop. Its order is at most \(1+(|S|+1)3^p\). Delete the root, then in each component choose a neighbor of the last removed site, as in [rooted volume §2](rooted_volume.md#2-branching-along-the-block-tree). The ancestor paths starting at the root are simple and the component count uses S plus all removed sites. For a side, after removing x these components are whole components in the ambient deletion. The logarithmic cost is at most \(110H\).

Otherwise keep the threshold
\[
                             k=\lceil\sqrt{pH}\rceil
\]
fixed in this stage. On entering a new side stage (all but the initial stage), take a largest block D of its chain. Its order is at least \(|W_x|/(B+1)\), and it is an actual block of \(G-S\) since the only connection of U to the rest off S is through x. If its circumference is below k, stop by (2), with logarithmic cost at most \(12H+2k\). Otherwise perform the paid cut below in D, with entrance v on D toward x. This ensures at least one paid cut in every noninitial stage that continues.

After a paid cut, and also at the very start of the initial stage, the current piece is an entire component Q of the current \(G-S\), with an entry z. Its earlier approach from the stage root is a simple path with all previous vertices in the newly added cut, avoiding the old cut. If \(|Q|\le B^{10}\) we may stop. Otherwise choose a group with common parent block D whose \(W_u\)'s have total order at least \(|Q|/B^7\), possible by §2. The group sites u differ from the entrance v of D toward z. If D has circumference at least k, perform the paid cut. Otherwise go to §5.

**Paid cut.** In D there is a cycle through v of length at least \(k/2\), by two disjoint approaches to a cycle of length at least k and its longer arc. Add this cycle and a path to v from the current entry meeting D only at v to S. On the initial move of a side stage the path goes from x. The new sites are connected, include the current entry and number at most L, since a simple path can cover them. Each component of D minus the cycle can be entered by extending the approach by at least \(k/4\) edges. It has a contact other than v by 2-connectivity, so take the longer arc from v to that contact and step into the component.

On the move for a group, a nontrivial side at a deleted u can be entered by that same rule, going to u on the cycle and stepping into the side. Sides at surviving u remain connected to u. These are all the required pieces, since the access path before v does not meet the chosen groups. There are at most \(2|S_{\rm new}|\le4B^2\) resulting components in total. Select a largest one among those just specified, with an entrance as described. These are whole components within the starting region of the stage. For the side-starting move x was added, so nothing outside the side can return to its interior without meeting the cut. At most L vertices have been lost directly. If they account for at least half the mass just chosen, stop at logarithmic cost at most \(12H\). Otherwise the ratio of orders across the entire move, including group or largest-block selection, is at most \(B^{12}\).

All vertices added to the cut this stage form a connected subgraph containing the stage root. Indeed the next current entrance is adjacent to the previous addition. At each step the accumulated approach path enters the new component at its endpoint, never internally. Thus all gains for consecutive paid cuts add on a single simple path, even if a choice of component changes which contact is used.

## 5. Leaving a small parent block

Now a group at D has been selected and \(|D|\le 2B^2 3^k\). The singleton portions together have order at most that. If they carry at least a third of the group, stop with logarithmic cost at most \(12H+2k\).

In the initial stage select a largest nontrivial portion \(W_u\) and start a new stage there. This costs at most \(B^{12}3^k\). The same bound works even without any earlier cut, and this initial expense is used only once.

In a subsequent stage write \(S_{\rm old}\) for its cut at the start. There are at most **two** nontrivial portions of the group having an edge to \(S_{\rm old}\). Indeed the region began as \(W_x\), its root x was added to the cut by the first move and only two old edges could leave its open side. The different portions are disjoint. Among the remaining nontrivial portions put aside one j of largest \(p_j\) as in §3, if any. Call it and the at most two old-contact portions exceptional. Every other nontrivial portion i satisfies
\[
                        p\ge p_j/15-1+p_i,\qquad p_i\le p_j.                \tag{4}
\]

For (4) use a path from the stage root **within the connected new cut** to the end of the route (3) for j. This is possible whichever of the two contacts (3) gives. Reverse the route to its joint, take a simple path in D from that joint to the joint of i, then use a longest rooted path in i. All new cut vertices are outside the current component. The two open parts are distinct branches outside D, and the last path does not visit D again. Thus this is one simple path wholly inside the original stage region. We do not add the prior paid gains to (4). Those gains are certified by a different path. Since \(p>64H\), (4) implies
\[
                                  p_i\le(31/32)p .
\]

If the exceptional portions carry at least one third of the selected mass, restart at the largest such portion at an order ratio of at most \(B^{12}\). Otherwise the remaining nontrivial portions carry at least one third. Restart at a largest of them, paying an order ratio of at most \(B^{12}3^k\), now with the stated factor decrease. In every restart we can reach the chosen joint from z within the current component without entering its open side. This continues the accumulated paid path. In particular for a stage with m paid cuts and next path budget \(p'\), regardless of (4),
\[
                              p'\le p-m k/4.                             \tag{5}
\]
For a final stage take \(p'=0\). The price in (5) is logical path length. No artificial triangle is used on this path.

## 6. Summing the costs

There is enough space in the cut budget. Even before using the square-root thresholds, (5) allows at most L paid cuts since each costs at least one step. The same assertion within an unfinished stage follows by the accumulated entrance path. Thus \(|S|\le B+L^2\le2B^2\) at every move. A final attempted cut which ends the proof on a direct loss can add at most L more sites and need not be performed. There is no infinite sequence of moves, since each continuing noninitial stage pays at least once.

By (5) the drop in square root of the budget is at least \(m\sqrt H/8\), so the total number of paid cuts is at most \(8\sqrt{L/H}\). At most one more restart than this is possible. Each paid cut or restart spends at most \(12H\) in logarithmic cost plus the extra \(k\log_2 3\) on the indicated expensive restarts. Apart from the first stage those restarts decrease p by the factor \(31/32\). Their \(\sqrt p\)'s sum to at most \(64\sqrt L\), by monotonicity on all other transitions. With \(k\le2\sqrt{pH}\), the initial extra expense and the final stop included, the total is bounded by (1). All local comparisons apply to one of the stated cuts. In particular there is no factor exponential in the number of earlier attachment labels.

## 7. Back to M

In the [marker split](slot_counts.md#1-component-accounting), a final graph T is a triangle or is 3-connected. On its sites use just the induced real graph and mark all surviving sites of the original cycle Z through the marker ends. Those are the only possible sites of missing incidences. A set avoiding them has exactly the same exterior neighbors as in T. All real paths have length at most \(5b/2\) by Locke applied to T, where b is the local marker-free logical circumference. Take \(L=4(b+1)\) and r the largest real price on the opening, and sum over fewer than b graphs. We obtain
\[
          \log_2(2+n)\le
             \log_2 b+2048\big(H+\sqrt{4(b+1)H}\big),\quad
          H=\log_2\max\{16,4(b+1),\lceil\log_2(2+r)\rceil\}.
\]
For a derivation with global M, [the price bound](smooth_slices.md#1-result-and-scales) gives \(H=O(\log(2M))\), proving the stated consequence. At terminal maximum P one can instead use \(b\le2P,\ r\le P\). Thus the top opening has at most \(2^{O(\sqrt{P\log(2P)})}\) sites. The bound applies before expansion. The binary alternative count of [the physical order argument](order_rate.md#2-the-rate-for-physical-terminal-order) is still needed after expansion.

[Structural checks](check_volume.py) and [receipt](check_volume.txt) include rooted deletions, the two-contact restriction, concatenation through target blocks and constructions with multiple sides, repeating contacts and inaccessible old labels. They also test the rigid drop-two alternative in [order rate](order_rate.md) and finite splitting counts. The artificial side systems verify path assertions, with no claim about forbidden cycle lengths or their actual ownership in an ordinary opening.
