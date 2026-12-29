# Every logical path has length at most a logarithmic factor times the circumference scale

29 December 2026 UTC. This is an open-path use of [the circuit cut](circuit_tile_cut.md). Take the same actual ordinary derivation, global maximum logical circumference \(M\) and \(L=\lceil\log_2(2M)\rceil\). The conclusion uses the earlier written comparison inputs including [absolute prices](absolute_prices.md), [the connected margin](damaged_margin.md) and [embedded loss](embedded_loss.md).

In every opened atom \(G\), for **every** simple logical path \(P\), there is an absolute constant \(C\) with
\[
 |E(P)|\le CML^2,\qquad
 \#\{e\in E(P):p_e>J\}\le C L^2(1+M/J) \quad(J\ge1),                  \tag{1}
\]
where \(p_e\) is the true maximum through price of the slot. In fact after removing \(O(L^2)\) edges the sum of the true maxima on the remaining edges is \(O(ML^2)\). These statements do not assume bounded degree or bounded relative gaps.

## An open traversal

For the moment let \(P\) be a simple logical path between the two marker ends in one opening, with \(r\) edges. Its physical options and all actual alternative terminal paths belong to the raw menu of the body \(Y\). Every interval in this raw menu has upper minus twice lower at most \(M\), by [the immediate parent comparison](route_trim.md#price-sums-charged-to-an-actual-interval-test). At the root use failure of the weak singleton test instead. In particular if \(Y\) sits in a slot with \(k\) children on a parent cycle of length \(c\), a raw excess above \(c-2k\) would make an impossible cycle interval there. This invokes neither dyadic exclusion on a terminal path alone nor an artificial closing edge.

Apply the proof of [the circuit cut inequality](circuit_tile_cut.md#the-cut-inequality) to a partition into consecutive nonempty sections with length at most \(B\), retaining their private pieces exactly as there. Take a section alone or use all the sections. The sections have the same low-degree charge \(z_i\). The price bound \(P_*=2^{139}M^{76}\) on the whole root maximum bounds each piece maximum, since its option extends to the full terminal path of \(Y\) and thence to the root. This extension is by actual slots and the prescribed orientation in each series. The local margin, nonbare edge and signed-count arguments still apply. A side hanging from the terminal block chain with no charged site would have a single joint despite retaining all its original stars. If there are fewer than three sites outside such a side, use the 2-connectivity of the opening, since at least the two section endpoints are outside.

The change to (5) there is to use \(r+M\) in place of \(r\) on the right because of the permitted excess \(M\). This includes the shell estimates. The coefficient to absorb is still \(1/(1+\xi)+\xi/8<1\). Hence for an absolute \(C_1\ge1\),
\[
                  r\le C_1\bigl(M+\textstyle\sum z_i+B L^2\bigr).     \tag{2}
\]

**Choice of pieces.** Every chord of \(P\) and every component off \(P\) has contact span at most \(M\). Join the two extreme contacts and close along \(P\), using a chord or a path through the component. The resulting actual simple logical cycle cannot exceed \(M\). For one contact the bound is automatic.

Cut \(P\) into \(\lceil r/B\rceil\) consecutive sections of length at most \(B\). In each retain all chords and attached components whose contacts occur within that section. Resolve ties at single shared sites arbitrarily. Sites charged for discarded incidences are within \(M\) positions of some section end. All interiors of the attached components have full stars, since the only original marker ends are on \(P\). Therefore
\[
                  \sum z_i\le 2(M+1)\lceil r/B\rceil.
\]
Choose \(B=\lceil 8 C_1(M+1)\rceil\). Equation (2) absorbs at most \(r/4\) from the term proportional to \(r/B\), giving \(r=O(ML^2)\).

## Other paths

Restore the marker **only for connectivity**. By [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363), ten cycles of this simple 3-connected graph cover every edge of the specified path at least four times. A cycle using the marker has length at most \(1+O(ML^2)\) by the open traversal. A cycle avoiding it has length at most \(M\). This proves the length assertion. Applying [price trimming](route_trim.md#arbitrary-logical-paths-and-packing) with this bound for the longest path yields the sum assertion, and hence (1). No physical price was assigned to the restored marker.

## Removing the largest true prices from a return core

For a union \(A\) of \(q\) disjoint simple logical paths, there is a set \(Z\) of at most
\[
                           O(qL^4(1+M/J)^2)                       \tag{3}
\]
original vertices such that every slot on the return core of \(A-Z\) in \(G-Z\) has true maximum at most \(J\). Subdivide each edge of maximum greater than \(J\) once and use the new middle sites as the marked set. A simple path in the subdivision visits at most \(O(L^2(1+M/J))+2\) marked sites, by trimming a possible midpoint at either end and projecting to an original path. Use [the weighted return cut](weighted_return_cut.md#finite-statement) with no exceptional passages and the subdivided bases, giving (3). Replace any deleted midpoint by either of its original ends. A surviving path between original surviving starts could still be subdivided without hitting the old cut. Therefore it uses no marked edge. Every edge of the induced return core lies on such a path. Indeed at two distinct core vertices there are disjoint links to distinct remaining starts, permitting trivial links, by the two-path theorem. Deleting either site still lets the other reach one start along its defining path, and deleting any single third site cannot block both directions from both sites. Concatenate those links with the edge. In the absence of two starts the assertion on edges is vacuous.

For example, in an opening attaining \(M\) take the sites of **any** longest cycle as the single base, dropping one cycle edge when listing its vertices. For any fixed \(a>0\), one can clear all prices above \(\lceil\sqrt{M} L^{(a+4)/2}\rceil\) from its residual return core using \(O(M/L^a)\) sites for large \(M\). At \(a=8194\) the cut is smaller than half the budget in [core persistence](core_rims.md#distinct-high-targets-after-a-cut) eventually. Thus the many distinct high targets there must survive even within a core where **every** retained slot has that true price cap. One may use half the same budget for any further original-site deletion before taking the core.

The last step uses monotonicity of the union of surviving paths under further deletion. It does not cap prices in hanging sides, and the cap is not a fixed gap ratio. The gain over the old \(M^2\) bound for arbitrary logical paths is a sublinear price cutoff at the same deletion budget. No absolute circumference bound is claimed.
