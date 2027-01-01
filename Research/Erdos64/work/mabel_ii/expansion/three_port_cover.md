# Two and three real interfaces cannot cover a minimum at one price scale

1 January 2027 UTC. This extends [the exhaustion test](port_exhaustion.md) to three contacts, using [the common overlap test](price_overlap.md). The order of a covered piece may be arbitrarily large and need not be comparable to any other order. We count the **different uncovered sites next to a covered site**, with no bound on their degrees. Neither girth nor 3-connectivity is assumed on the ambient graph or after suppressing the pieces.

## 1. Setup and result

Work in a 2-connected graph H at the true ordinary or one-defect vertex minimum, with the possible original defect left uncovered. The edge tie-break is unnecessary. Take disjoint connected induced pieces. Each has precisely two or three edges to its exterior in H, at **different** internal sites called ports. Require at least two incidences inside the piece at every port. Every other site of the piece has its full H star. On the simple paths between **each pair** of ports in a piece write A for a set of available true lengths, d and p for its extremes, g for its largest adjacent gap.

Use fixed \(0<c,\epsilon\le1\) and an integer \(T\) sufficiently large in those constants and the order V of a fixed ordinary donor. Suppose every such pair can be given data with
\[
  |A|-1\ge c p,\quad A\text{ contains a unit pair},\qquad
       p-2d\ge\epsilon p,\qquad g\le T\le p .                   \tag{1}
\]
For the replacement step below require in addition \(p\ge16V(d+1)\) on the same menus. This last inequality can be omitted if only §2 is needed.

The result for m pieces and s distinct neighboring uncovered sites is
\[
                          \boxed{m=O_{c,\epsilon,V}(s+1).}        \tag{2}
\]
In particular an unbounded exact partition of this kind is impossible. There is no condition on how many incidences meet the same uncovered site. If the pieces are 2-connected and strictly below N, the extra inequality holds for large enough T by the [guarded detour comparison](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) at the fixed ratio. The [unit theorem](../../astra63/spare_unit.md) and [linear count](../../astra63/linear_terminal_unbounded.md) apply at each pair since at most one other site is below degree three. The common overlap \(g\le T\le p\) at **all turns** remains a substantive condition. In this application an absolute V can be used whenever an ordinary piece exists, by the [leaf comparison](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold). More generally a donor must be supplied or its existence established before invoking replacement.

Let S be the full uncovered set, so \(s=|S\cap N_H(V(H)-S)|\). Form a multigraph Q with one vertex per piece and one per uncovered site in S. Keep every edge between different parts, including those between sites of S. There are no loops and parallel edges are allowed. Q is connected and bridgeless, since a bridge would also split H after deletion of that very edge. Each piece vertex has degree two or three. Lifting a simple circuit uses each visited piece between two different ports and visits each uncovered site at most once. Chosen interior paths are independent since the pieces are disjoint. A digon through a piece gives a physical cycle of length at least three. No other circuit of Q is used.

## 2. The number of places touching the uncovered set

Choose \(\xi=\min(\epsilon/8,1/(4V))\) and B as in [the equalized-window lemma](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus), increasing B to at least four. No simple circuit with \(j\ge B\) pieces and at most j uncovered sites is possible once \(T>8/\epsilon\). Indeed the sum on its pieces fills an interval from at most \(\sum d_i+\xi\sum p_i+1\) to at least \((1-\xi)\sum p_i-1\), with all its charged edges still to be added. The number of those edges is at most \(2j\). After their inclusion the upper endpoint minus twice the lower is at least
\[
                       (\epsilon-3\xi)\sum p_i-2j-3>0 .
\]
This gives a genuine dyadic length. In particular every cycle of \(F=Q-S\) has fewer than B vertices.

Call a vertex of F exposed if it has at least one neighbor in S. There are \(O_B(s)\) such vertices. To prove this take any list of vertex-disjoint simple paths in F between different exposed vertices, each using at least B vertices. Complete the ends to actual vertices of S, using one exterior edge each. The two S sites cannot coincide as that would give a prohibited circuit. The multigraph recording these pairs on the s available vertices of S is a forest. Any cycle in it, even a parallel pair, uses separate open paths and different S labels around the cycle. It gives a simple circuit of Q with at least B pieces per S site, impossible. Thus the list has size at most s. This inference uses no disjointness claim for arbitrary concurrent paths at one high site.

For a count of the exposed vertices, set \(D=1+3(2^B-1)\). A ball of radius B in any subcubic graph has at most D sites by elementary branching. Choose one rooted spanning tree in each component of F. Repeatedly take a deepest subtree with more than D exposed sites and remove that subtree. Each removal has at most \(3D+1\) exposed sites and supplies a tree path between two exposed sites with at least B vertices by the ball bound. The paths for distinct removals are vertex-disjoint. The leftover in each component has at most D exposed sites. Moreover there are at most \(3s+1\) original components. Indeed in H the unions of pieces in respective components have no exterior beyond S. If S is nonempty apply the [deletion weight](radial_return.md#1-the-deletion-charge) to each union; each costs at least one and only the s actual adjacent names pay anything, at most three each. With S empty F is connected. Hence the exposure count is at most
\[
                       (3D+1)s+D(3s+1)
\]
and is zero if S is empty. This proves the desired count even when a single uncovered site has unbounded degree. The number of edges between F and S is at most three times this count.

## 3. The remaining paths cannot be long

Delete the bridges of F within each of its components. Each remaining connected piece of F is a singleton or has no cutvertex. Indeed, in a bridgeless graph a cutvertex has at least two incident edges toward each of two components, impossible at degree at most three. Parallel pairs are harmless. Every two vertices in such a nonsingleton piece lie on a common circuit. Its diameter is bounded by B, so it has at most D vertices.

Contract these connected pieces in F to obtain trees. Mark each node containing an exposed vertex. Every leaf in a nontrivial tree is marked. An unmarked leaf would have only one edge to its complement even in Q. Mark also nodes of tree-degree at least three, and any isolated node. By §2 and the degree sums of trees there are \(O_B(s+1)\) marked nodes and \(O_B(s+1)\) maximal stretches of consecutive unmarked degree-two nodes. It suffices to bound each such stretch.

Suppose a stretch has at least B nodes. Take **all** cells represented by its nodes. The corresponding open part in H has exactly two exterior edges, the actual bridges at the ends of the stretch. Within the stretch choose one simple path in F between their inside endpoints visiting each node of the stretch. It exists by taking a simple path inside each node between the appropriate bridge ends, trivial if these coincide. It uses \(j\ge B\) pieces. At a node with coincident bridge ends the entering and leaving incidences still use distinct physical ports of that cell. With the exterior edges omitted, an actual passage through the chosen cells costs
\[
                          j-1+\sum_{i=1}^j A_i .
\]
Only this one path in F is needed. The unchosen pieces in the same nodes can be discarded in the replacement since all their physical stars are confined to the stretch.

Put \(P=\sum_i p_i\) and replace the open part by \(\lfloor P/(2V)\rfloor\) fresh copies of the donor, with single joining edges and the two exterior edges restored at the new end ports. The new order inside is at most \(P/2\), and the old order was at least \(P+j\). All sites have the required degrees, even if the two exterior edges lead to one common vertex. All internal cycles stay inside an individual copy. Any simple crossing cycle uses both exterior edges and one entire passage. Every new passage has price at least \(P/V-3\) and at most \(P/2\). These two bounds fit inside
\[
          [\,j-1+\sum_i d_i+\xi P,\quad j-1+(1-\xi)P\,]
\]
since \(\sum_i(d_i+1)\le P/(16V)\), \(j\ge4\) and \(\xi\le1/(4V)\). By §1 of [price overlap](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) all integer prices there lift into the old graph on the prescribed physical cells, with the same outside portion of the cycle. This contradicts minimum order.

Each remaining stretch therefore has fewer than B nodes. Multiplying the bound on the total number of nodes by D proves (2). For the actual comparison, if such a stretch exists its own two-terminal region with the exterior edges omitted has a chain of blocks, each nonbridge block ordinary whenever individually below N. Thus the usual bounded donor is available, for example if this entire stretch has strict order. At ordinary order reaching N, a separate donor license should be used. The result as stated assumed one.

As a consequence, if all pieces have order at most A, at least \(c_{c,\epsilon,V} n/A-O(1)\) distinct adjacent sites must be left outside this list. A common price window can hold even if the true maxima differ by unbounded factors. Failure is possible through missing common windows, through pieces with four or more interfaces, or through a substantial unassigned graph. This restriction is on arbitrary arrangements at the real minimum, not just a single serial block. A conclusion for every order n would require more control on these alternatives.

## 4. Reaching the three-port case from a bounded-degree arrangement

There is a conditional extension with an explicit local hypothesis on four *specified* contacts. Allow up to \(\Delta\) exterior edges per piece for fixed \(\Delta\), still with distinct ports. For two pairs of four distinct ports in one piece, consider the sums of lengths of two **vertex-disjoint** paths going from the first pair to the second in either matching. Require a menu satisfying (1) on these true totals, at the same T and constants, for every such choice. The extra factor \(16V\) is only needed on single transits. Then (2) holds with a constant depending also on \(\Delta\).

Indeed the exposure and forest proof still works with any fixed maximum degree on F, increasing the ball bound D. Its cycles have length less than B. We show that every bridge-free component in the old tree construction has bounded order even if it now has articulation vertices. Use its block tree. Each nonbridge block has bounded order from the diameter argument and degree bound. Along any chain of N consecutive nonbridge blocks take in each block a simple cycle through the two successive joints indicated there, or just through the one indicated joint for each terminal block. This is possible in a 2-connected block, including the parallel-pair case. Different cycles have no common vertex except neighboring ones at their indicated joints. At any such joint the four incidences lead to four different ports in its piece. Open the two consecutive circuits there and join by a genuine pair of disjoint through paths between their two pairs of incidences. Either matching merges two separate cycles into one. Inducting along the chain gives a single simple physical cycle for every assignment of those independent transitions and the ordinary single transits at all other visited cells. At the next joint its two earlier incidences still lie on the merged cycle. The disjoint interiors are used only in their own cells.

There are at least \(N-1\) menu terms, and the number of actual intercell edges is at most twice the number of terms since a joint is counted just once. Thus for \(N-1\ge B\) the argument of §2 gives a contradiction. The block tree has bounded degree and now bounded diameter. This proves bounded order of its entire component. With that change the remaining string deletion argument of §3 uses only single transits as before. The four-port hypothesis is additional. Linear counts on separate individual paths would not justify a sum in this argument.

## 5. A necessary condition across any complete partition

In *any* vertex partition of H, take the pieces qualifying under §1 for the same T and fixed parameters. Write b for the sum over all the other parts of the number of **inside** sites incident with a different part. There are only \(O(b+1)\) qualifying pieces. Indeed the s actual names used above are among these b occurrences. There is no cost proportional to the order of an unqualified part or to the number of edges at its exposed sites.

In particular at bounded contact count per part an unbounded family of such partitions has a fixed fraction of unqualified parts. This conclusion also holds at one particular price scale with unbounded variation between the participating prices. A single arbitrarily large receiver with boundedly many boundary sites cannot subsidize arbitrarily many such **other** pieces. A long bounded-price bank is still possible because its constituents need not pass the large-price margin used here.

[Finite checks](minor_checks.py) and [receipt](minor_checks.txt) include 2,054 bridge components, the path-to-circuit lift including 92 digons, and every sequence of switches through one to nine double transitions. The tests do not prescribe paths in a general four-contact piece.
