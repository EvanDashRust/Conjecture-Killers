# Fragmentation with a fixed charge per damaged site

Use a finite simple logical graph G of order n and maximum degree at most a fixed \(\Delta\). Every edge is bare of price one or has a weak interval \([l,u]\) of positive integer prices with \(u\ge2l+1\), and every independent sum on a simple circuit misses the dyadics. Suppose z sites are marked and every nonempty set avoiding them has at least three distinct outside neighbors. As usual one may pad to three marked sites if there was a three-site complement exception.

Use the [bare embedded loss](embedded_loss.md) theorem for the subgraphs on bare edges, for example assuming order at most N. Alternatively use [bounded-degree bare loss](linear_loss.md), after completing the marked sites for connectivity. Then there is \(C_\Delta<\infty\) such that for each \(\epsilon>0\) one can delete at most
\[
                         C_\Delta z+\epsilon n                 \tag{1}
\]
sites, leaving components of order bounded in terms of \(\Delta,\epsilon\) and the cited constants only. The coefficient multiplying z is independent of the requested accuracy. This is important when \(n/m\) can grow as the accuracy of localization at m line sites improves.

## A robust expanding block

The following auxiliary argument uses no order comparison. A nonbare edge will be called selected, regardless of its price. For any fixed \(c>0\), in a 2-connected graph B with these interval data and bounded degree, on \(q\to\infty\) sites and with edge expansion at least \(\rho=c/\log_2^2(2q)\), the number of selected edges is \(o(q)\). Edge expansion means that each shore of size at most half the order has at least \(\rho\) times its size in edges out.

Suppose the number were at least \(\alpha q\) for fixed \(\alpha>0\). Write \(H=\log_2(2q)\) and take \(\rho\le1\). We show that after forbidding any \(u=O(q/H^9)\) sites, the remaining graph contains a 2-connected subgraph of order \(q-O_\Delta((1+\Delta)^2 u/\rho^2)\) with edge expansion at least \(\rho/4\). Here all estimates are for sufficiently large q.

Delete the forbidden set, then iteratively delete any nonempty shore of at most half the current order violating expansion \(\rho/4\). If Y is the union of these later deletions then its original edge boundary is at most \(\rho|Y|/4+\Delta u\). While \(|Y|\le q/2\) this forces \(|Y|\le2\Delta u/\rho\). At a first crossing of half the order we would still have \(|Y|\le q/2+2\Delta u/\rho\). Applying the original expansion to its complement now contradicts the upper bound. Thus at most \(O_\Delta(u/\rho)\) sites are lost, and the survivor is connected and has the asserted expansion.

In the incidence tree of its vertices and blocks place unit mass on vertex nodes and zero on block nodes. Take a centroid, a node leaving no component of mass above half. It cannot be a vertex node. Otherwise each component off the corresponding vertex has boundary only to that vertex, so expansion would bound their combined size by \(4\Delta/\rho\). For the centroid block, every exterior branch off a site of the block has size at most half and thus at most \(4\Delta/\rho\). Each nonempty such branch must see the previously lost sites, since the original B is 2-connected. There are at most \(O_\Delta(u/\rho)\) branches by counting edges to those sites. The block has the claimed size and hence is a nonbridge block. For the expansion of the block alone extend each side of a cut by placing all its attachments on its side. The smaller order cannot decrease and the edge cut stays unchanged. This proves the robust claim.

In that block any two distinct edges lie on a common simple cycle of at most \(O_{\Delta,c}(H^6)\) edges. Indeed subdivide each edge once. The expanded block stays 2-connected and has expansion at least \(\rho/8\). For a smaller shore of size at least four the old sites on either side number at least half that size, and for the smaller sizes use connectivity. After deleting any one vertex the graph is connected with expansion at least \(\rho/(16\Delta)\), by losing at most \(\Delta\) boundary edges on large cuts and using connectivity on smaller ones.

With degree bounded, balls grow by a factor at least \(1+\rho/(16\Delta^2)\) until reaching half, so all these diameters are \(O_{\Delta,c}(H^3)\). Use a short path between the subdivision sites and, for each internal vertex, another short path avoiding it. The union has \(O_{\Delta,c}(H^6)\) edges and no single separating vertex between these two nonadjacent sites. Two internally disjoint paths by Menger give the required cycle after undoing the subdivisions.

## Make witnesses with bounded congestion

At each step forbid all sites already lying in at least \(\lceil H^{15}\rceil\) witnesses. Use the robust block just proved. If it has an edge still without its own witness, choose one. Give it itself as witness if selected. Otherwise choose a short cycle through it and a selected edge in the robust block. Stop when every edge of the current block has its own witness. The following counts justify the construction.

* There are at most \(\Delta q/2\) assignments, each using \(O_{\Delta,c}(H^6)\) sites. Thus the number forbidden is \(O_{\Delta,c}(q/H^9)\) at every stage by induction. The constants in the short-cycle estimate are independent of the implied constant for the number forbidden.
* The block at every stage omits \(O_{\Delta,c}(q/H^5)\) sites and is induced on its sites in the original graph. Hence some selected edge remains. The total witness count at any site never exceeds \(\lceil H^{15}\rceil\), since all new witnesses avoid forbidden sites.

For the last block use these witnesses in the **original** B. Each witness meets at most \(O_{\Delta,c}(H^{21})\) witnesses. The length bound s is \(O_{\Delta,c}(H^6)\). In [the polynomial projection proof](polynomial_active.md) replace the fair retention of vertices by independent retention with probability \(1/(2(s+2))\). Conditional on both ends surviving, the other touched sets are absent with probability at least one half by a union bound. Thus the factor \(2^{s+2}\) in (1) of that proof can be replaced by \(8(s+2)^2\), including for varying s. Nothing else in that proof requires s to be fixed.

In particular every simple minor at depth \(O(H^5)\) has at most \(O_{\Delta,c}(H^{21+12+288})\) edges per vertex. Apply [Plotkin, Rao and Smith as stated in Dvořák and Norin, Theorem 1](https://arxiv.org/pdf/1504.04821#page=2) on this last block with \(\ell=\lceil H^4\rceil,\ h=\lceil H^{400}\rceil\). A clique of order h at depth \(\ell\log_2 q\) is impossible by the preceding density bound. We obtain a balanced separator of size
\[
              O(q/H^4+H^{805})=o(q/H^2).
\]
This contradicts edge expansion \(\rho/4\) at bounded degree. Indeed one can combine components after deletion into a side of order between one sixth and two thirds of the block order, with all its exterior edges meeting the separator. This proves the auxiliary assertion.

## Charge all large blocks to damage

Now split G recursively at edge cuts with fewer than \(c a/\log_2^2(2a)\) edges, where a is the smaller side order within a current connected component. Sum the edge counts by charging each site on the smaller side \(c/\log_2^2(2a)\). Successive such sizes at any site at least halve, so the total is at most \(C_1cn\) for an absolute \(C_1\). Mark the endpoints of all these deleted edges, retaining the previous marks. This gives \(z'\le z+2C_1cn\) marks and preserves the neighbor condition.

Each nonbridge block of each remaining component has the expansion profile required for the auxiliary assertion, with a fixed constant times c. Indeed extend a cut by its attachments as above and use that \(x/\log_2^2(2x)\) is nondecreasing up to an absolute constant for \(x\ge1\) (it is increasing above four). A block of order q has expansion at least that fixed constant times \(c/\log_2^2(2q)\).

Let A be the bare loss constant, enlarged to at least one. In a nonbridge block U of order q count \(z_U\) original or added marks and articulations towards other blocks. On deleting every selected edge in U and marking its ends one obtains a bare dyadic-free graph with all other stars intact. If f counts those edges,
\[
                         q\le A(1+z_U+2f).
\]
By the auxiliary assertion there is a fixed threshold \(q_0\ge8A\) above which \(f\le q/(8A)\). Therefore \(q\le2A z_U\) on all large blocks. By [the projected mark count](weighted_turn_charge.md#work-within-blocks) the sum of \(z_U\) over those blocks is at most \(3z'\). Remove all sites of these large blocks and all the marks. This costs at most \((6A+1)z'\) sites so far. Deleting all marks ensures that previously cut edges do not reconnect the surviving pieces.

All blocks now have order bounded by \(Q_0=\max(2,\lceil q_0\rceil)\), since each nonbridge block after deletion lies within an old one. In each remaining block incidence tree root arbitrarily and repeatedly take a deepest subtree with at least k units of vertex mass. Set aside its root for deletion and remove the whole subtree **from the counting tree**, keeping the subtrees of its children as small output pieces. If this root is a vertex delete that graph site, and if a block delete its at most \(Q_0\) sites. The deleted vertex or block separates all the branches in question. There are at most \(n/k\) such steps, and each remaining component has fewer than k sites.

First take c small in terms of \(A,\epsilon\), then \(q_0\) and finally k large enough that \(Q_0/k<\epsilon/2\). This proves (1) with \(C_\Delta=6A+1\). The proof also applies to fragments obtained after removing a set of sites, by marking surviving neighbors and charging those marks first. See [the flags on the same rim](rim_flags.md) for this use.
