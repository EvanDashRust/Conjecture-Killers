# Polynomial depth for nested regions with two outside vertices

31 December 2026 UTC. The two outside vertices can meet the region with **more than two edges**. An elementary series observation and a local cap in the next raw let us count the inclusions invisible to the ordinary descent depth.

## 1. Result

Let H be a 2-connected simple dyadic-free graph of order \(n\le N\), where N is the least order in the one-defect comparison. Allow at most two bivalents in H. Consider any strictly nested list of nonempty connected sets U avoiding all the bivalents, each with exactly two exterior **vertices** in H. Then the number of sets is
\[
                                 O(n^{1-\delta})                 \tag{1}
\]
for an absolute, unevaluated \(\delta>0\). No condition on the degree of either exterior vertex is needed. This includes a minimum one-defect example. No assertion is made for an arbitrary graph of order at most the unrestricted minimum in place of N.

We use [the polynomial depth for elementary moves](polynomial_nested_depth.md#1-claims) with saving \(\eta>0\), and the [physical signed test](all_nested_depth.md#2-a-physical-estimate-with-few-exposed-sites) for *single* passages. We may take any \(\delta<\eta/2\), with \(\eta<1\). A stronger accounting statement in §4 controls all series joins along an arbitrary chain of raw choices, even away from a global minimum.

## 2. One series chain

In the largest listed U we can suppose \(|U|+2<N\), discarding at most one set in making this assumption. Keep its two exterior contacts x,y and all edges meeting U. The complement outside U is connected and joins x to y. Indeed if it did not, some component would contact U through just one of x,y. Such a component must be a singleton to avoid a cutvertex, and the opposite side would have the same property. That leaves just x,y outside U, which can be avoided by first discarding any listed set of size \(n-2\). In particular require \(|U|\le n-3\) at the start.

The closed network X with terminals x,y is [an ordinary series slot](rigid_connector_budget.md#direct-construction-in-the-rigid-case). Each pole has degree at most two there, since a higher degree would leave deficiency at only the other, pruning that pole if it is a leaf. Every block belongs to the terminal chain, since off-chain parts could exit at only one joint. The same argument or the one-defect comparison excludes a terminal hanging off the chain as an articulation with an unused side. Every nonbridge block is a raw between its two chain ends and has both of them bivalent within the block. All its other sites are full. Two successive bridges are impossible by fullness in the interior. In particular if there are t nonbridge blocks there are at most \(t+1\) bridges. These facts apply equally inside the ordinary decomposition. All open sites of the chain have their original H stars in the chain. Only these open sites can be in further U's under consideration.

Write the chain as blocks \(B_1,\ldots,B_m\), including bridges, with successive endpoints \(x=x_0,x_1,\ldots,x_m=y\), so \(m\le2t+1\). The endpoints here are distinct sites. An identification between nonbridge blocks gives a common joint, with no intervening bridge.

**Series observation.** Every listed open set in this chain either lies strictly between the two poles of a single nonbridge block, or consists of all the sites strictly between two chain endpoints \(x_a,x_b\), taking the entire subchain and omitting just its ends.

Indeed an open set missing every chain endpoint stays in one open block by connectivity. Otherwise it meets some internal joints, necessarily a consecutive range \(x_i,\ldots,x_j\). The adjacent joints \(x_{i-1},x_{j+1}\) are outside it. Each side consumes an exterior vertex, by following paths through the respective end blocks. These vertices are distinct. In the left end block the only exterior contact there must be \(x_{i-1}\), since deletion of a different site in a nonbridge block would still leave a path to \(x_{i-1}\); for a bridge the claim is immediate.
 Connectivity after deleting this contact forces inclusion of every other vertex of the end block. Reflect at the right end. No intervening block can have a missing vertex, as that would require a third contact. No sites beyond the two bounding joints can be reached. This proves the observation.

Consequently at most \(m-1\) listed sets meet any internal joint, since in a proper inclusion between two such intervals the number of joints must strictly change. All remaining sets lie inside one nonbridge block, missing both poles. We use this estimate separately at every series chain visited.

## 3. Following one raw descent

At a raw Y with poles s,t, every remaining listed set lies in \(I=V(Y)-\{s,t\}\). Count I itself just once if it occurs. If the opening is parallel, each remaining set belongs to a nonbare branch since it is connected. If the opening is rigid, the [maximal interior construction](rigid_connector_budget.md#direct-construction-in-the-rigid-case) puts each remaining proper set in one slot interior. Indeed all of its stars are present in Y and its two neighbors there are its full exterior. Inclusion in a maximal nonempty proper subset of I behind at most two neighbors is therefore automatic. Different such maximal sets are disjoint. In either opening, nesting puts all remaining sets in the same slot.

Use §2 in this chosen slot. If any sets remain inside a nonbridge block, descend to it as the next raw. This is a single chain of the elementary moves, with genuine private slots, original unit costs and no assumption of maximizing terminal travel. The final slot may have no further chosen child. The topmost exterior network for the initial series chain was the connected complement in §2. From this point onward every chosen slot also has a connected exterior in its parent raw. In a parallel opening use the opposite branch. In a rigid opening remove its logical edge from the marker-free graph and restore all remaining slots. The result is connected since the completed skeleton is 3-edge-connected. In both cases this exterior and the slot meet only at their two poles, and have disjoint edges. Even a direct edge included in the selected slot is omitted on the exterior.

## 4. Paying only the current and next layers

List the selected slots \(X_0,\ldots,X_b\) starting with the initial network. For \(i<b\) let \(Y_{i+1}\) be the chosen nonbridge block in \(X_i\). Inside \(Y_{i+1}\) the next selected slot is \(X_{i+1}\). Put \(Y_0=H\) for counting, \(n_i=|Y_i|\) and \(n_{b+1}=n_{b+2}=0\). Include only indices \(i\le b\) for slots actually selected. In any ordinary descent without an initial network the same notation may start at the first raw as \(Y_0\).

For the price test at \(X_i\), form two physical networks between its poles.

1. Keep the outer network from §3 or the initial complement. It has missing stars at only the two slot poles and possibly the two poles of the parent raw (or the original bivalents at the initial complement).
2. Keep \(X_i\) but, if there is a next selection, replace its chosen block \(Y_{i+1}\) by the connected exterior of \(X_{i+1}\) inside \(Y_{i+1}\). This costs just the two exposed sites at that next slot in addition to the current slot poles. The whole selected block is kept when no next selection exists. Attaching by a common vertex does not lose a degree elsewhere. The next exterior retains both ends of the chosen block, even if an end is incident to the slot removed.

Both networks are connected, each has order strictly below N and each has at most four low sites counting the two main poles. At the initial complement even the two original bivalents can be counted. Any two pole passages, one from each, close an actual simple cycle since their interiors and edges are disjoint. Both passages cannot be a single edge by simplicity.

Let \(m_i\) be the number of blocks in \(X_i\), bridges included. **Every** passage in network 2 uses at least \(m_i\) edges, since each block still has to be crossed between its distinct ends. Let \(w_i\) be the sum of the two tested orders. Then
\[
                      w_i\le n_i-n_{i+2}+4 .
\]
Indeed the networks together omit all of \(Y_{i+2}\) except possibly its two poles, as the open interior is in the next removed slot. They count their own shared two main poles twice. This accounting permits the same site to persist for many levels without charging its whole neighborhood again.

Apply the signed estimate separately and add. The summed interval has strictly negative signed excess by the actual cycle. Consequently
\[
       m_i\ll\sqrt{w_i\log(2+n)},\qquad
       \sum_i m_i\ll\sqrt{(b+1)(n+b+1)\log(2+n)} .
\]
Here \(\sum_i w_i\le2n+4(b+1)\) by telescoping. There are at least \(b-1\) genuine moves between successive raws, so \(b+1=O(n^{1-\eta})\) by the [polynomial bound](polynomial_nested_depth.md). The listed sets cost at most this many plus the series counts and an absolute additive constant by §§2–3. This gives (1).

In particular the sum of all **serial block counts, including all immediate siblings** in the selected slots on any raw descent of physical starting order n below N, has this same power saving. It does not bound the sum over all paths in a branching derivation. [Finite controls](check_vertex_nesting.txt) test the series classification, next-slot removal and accounting on explicit synthetically assembled chains.
