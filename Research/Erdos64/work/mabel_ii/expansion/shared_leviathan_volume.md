# Arity-free migration at an order-dependent price

2 January 2027 UTC. Combine [the tree extension at distinct used labels](shared_leviathan_tree.md#1-a-tree-through-the-whole-list-of-private-excursions) and [the true Steiner repair](radial_contact_layers.md#2-a-physical-forest-joining-the-assigned-inward-feet). The price bound requires moderation only on pairs in a **numerical minimum tree of used endpoints**. Its threshold depends on the aggregate volume of the affected owners.

## 1. A physical list

Use X simple, dyadic-free, 2-connected and of order at most \(2N\) under strict numerical comparison. Let F be a connected subgraph of s sites. Use any subfamily \(\mathcal Z\) of the components of \(X-V(F)\). Count z vertices below degree three in X in these open sets, and put
\[
                                  v=s+\sum_{Z\in\mathcal Z}|Z|.
\]
For a family of pairwise vertex-disjoint simple paths, or one simple cycle, consider their excursions into these components between different F sites. An excursion has nonempty open part wholly in one such component. Let \(L_Z\) denote the set of **distinct actual endpoints used at that component**. Ignore components with no excursion. Thus \(\sum |L_Z|\le 2s\), including when the same site is used in two different components. Each exterior endpoint of one excursion can occur at most one more time.

On \(L_Z\) take any minimum spanning tree with edge weights the proper minima \(d_Z(x,y)\) in Z with all its true incidences. Assume \(p_Z(x,y)\le R d_Z(x,y)\) on just these selected numerical pairs, with p the actual proper maximum. Then under the [signed-power and guarded path inputs](radial_contact_layers.md#1-the-two-extension-bounds) with their stated \(\beta>1/2\), the summed physical length P in all these excursions obeys
\[
                    \boxed{\displaystyle
                      P\ll R\{1+z+v^{1-\beta}s^\beta\}.}         \tag{1}
\]
The constant is independent of R, arity, order and the number of different price scales. No bound on pairs outside these numerical trees is needed.

## 2. Using the actual volume once

For each Z select one actual contact edge at each site of \(L_Z\), and a minimum-edge tree \(T_Z\) in Z spanning the ordinary ends of those edges. These trees are selected without requiring them to contain the original excursions. Mark all those ordinary ends and all the branching sites of \(T_Z\). There are \(O(s)\) segments in all.

We justify the use of [the Steiner length bound](radial_contact_layers.md#3-isolating-the-long-parts-off-a) at order v. Take F and the full selected components with all their original incidence edges. There are at most \(s+z\) low sites in that graph K. For each Z, the open set with its contacts is contained in one nonbridge block of K. Indeed if one site w off F is deleted, every remaining open site of Z can still reach a remaining F vertex, since X is 2-connected and the first hit on F stays in Z before that hit. The connected F therefore joins everything. If \(w\in F\), then Z is still connected, and all its remaining contacts are connected through it. Thus no single vertex can separate two surviving sites of Z or its contacts. This proves the block assertion, including singleton open sets with two contacts.

The [isolation argument on segments](radial_contact_layers.md#3-isolating-the-long-parts-off-a) uses the same deletion set \(V(F)\) and just the selected contact edges. The Menger path families in the cut count lie within individual nonbridge blocks by the preceding paragraph. Thus the disjoint path bound on K applies with \(O(s+z)\) original low sites as in [the arbitrary-connectivity version](signed_power.md#3-separating-branching-blocks-from-the-serial-passages). More explicitly at \(r=20+\lceil(v/s)^{1/q}\rceil\), \(q=1+1/(1-\delta)\), there are \(O(1+s+z+v/r^{1/(1-\delta)})\) such disjoint paths of length at least \(\lfloor r/2\rfloor\), by solving the bound on their total covered order. Only the original disjoint path estimate at orders through \(2N\) is used here. On restoring F before the common deletion, the signed-price power estimate is valid at arbitrary connectivity. It charges \(O(1+s+z+v^{1-\beta}s^\beta)\) as in [the signed length calculation](radial_contact_layers.md#4-signed-length-and-the-real-closure).

Finally every tree edge lies on a circuit with retained edges of F and the selected contacts. Its two sides have a selected foot each, and the corresponding **distinct** labels have a connection in F off Z. A spanning tree of F suffices in every such closure. Thus the same cyclic averaging gives
\[
                            \sum_Z |E(T_Z)|\ll 1+z+v^{1-\beta}s^\beta .
\]
At \(s\) comparable to v the trivial order estimate also suffices. The omitted components incur no losses outside F.

Adjoin the selected leaf edges to each \(T_Z\). The weight \(M_Z\) of the numerical tree on \(L_Z\) is at most twice the resulting tree size by the leaf tour. On a separate occasion force one matching of the selected excursions into a tree as in [the extension argument](shared_leviathan_tree.md#1-a-tree-through-the-whole-list-of-private-excursions), using arbitrary leaf edges at other **used** labels. All leaves outside \(L_Z\) are pruned. Every tree edge lies on a path of a numerical tree pair. Thus the matching costs at most \(R M_Z\). Three matchings suffice. Summing proves (1). The forced trees in the final step may differ from one another and from the minimizing trees.

## 3. The simultaneous restriction in a receiver

For the [Leviathan receiver](leviathan_exposure.md), take as F the true shortest path of d edges. The selected owners off it retain their full stars apart from the original defect. They are genuine components of the ambient minimum after deleting F since the entire exterior of the receiver meets only its two original ends on F. We have \(s=d+1,\ z\le1\). Thus for any fixed R the volume needed to pay P in such owners is
\[
                      v\gtrsim d\,(P/(R d))^{1/(1-\beta)}
\]
for \(d\ge1\), with constants as in (1). The exponent on the price ratio is strictly above two. In particular when a target length is much larger than \(v^{1-\beta}d^\beta\), only a vanishing fraction of that price can be spent in any fixed pair-moderate class of this total volume, including high-arity owners.

Conversely if P is large relative to that threshold, some actual pair among the numerical edges at **used endpoints** has ratio at least a constant times \(P/(v^{1-\beta}d^\beta)\). The extrema attached to this pair are actual ones in its open component. This does not assert either that both were selected on the long path or that any particular long-to-short price ratio is guaranteed to exceed the threshold.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.
