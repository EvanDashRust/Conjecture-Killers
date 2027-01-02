# Independent arm connectors outside a common set of three-price witnesses

2 January 2027 UTC. Combine the true comparison at all retained ordinary sites, the actual old hub legs of Vivian 924–927 and the equal-power test of [SwitchCores](SwitchCores.md). No restriction on degrees at the hubs or on their additional outside neighbors is needed.

## 1. A finite lower bound on independent connections

Let H be the actual vertex-minimal one-defect graph of order n and let m cleaned arms have the geometry in [SwitchCores](SwitchCores.md), including the **full cubic stars** at their \(v_i,b_i\). Use F obtained by dropping all those interior sites and the two hubs s,y. Choose **any** set \(W\subseteq V(F)\). A connector is a simple path in \(F-W\) between ports of different indices, with all other sites off **every** port. Its open part is allowed to be empty. Require a packing to use disjoint vertices and each arm index at most once, even among endpoints at different ports. Let p denote maximum packing size. Then
\[
                             \boxed{m\le2|W|+14p+3.}            \tag{1}
\]
In particular a single ordinary site cannot mediate all inter-index paths at \(m\ge6\). The low-degree graph of [SharedCenter §6](SharedCenter.md) fails this test for every \(m\ge6\), despite obstructing every nonempty selection in the exact switching problem. A surviving minimum must add many paths avoiding that site. They need not have the prices in the Boolean clauses.

### Proof of the separation cost

Suppose \(Y\subseteq V(F)\) rules out all connectors. In \(H-(Y\cup\{s,y\})\) the m paired interiors lie in m different components. Otherwise a path between different arms, split at all visits to ports and arm interiors, has a subpath giving a connector. The \(v_i,b_i\) survive even when both of their ports were removed.

Omit one of these m components to secure strict order. In any nonempty list of the remaining ones take their entire union and all their actual incident edges into \(Y\cup\{s,y\}\), using only nonisolated boundary vertices. Every vertex inside has its original star, including at most one original defect. While at least three components remain, both hubs have degree at least three. Some nonisolated vertex of Y must have degree at most two, since otherwise this strictly smaller simple subgraph is admissible and dyadic-free. Discard all components incident with that vertex, at most two. It cannot be used again. Hence
\[
                               m\le2|Y|+3.                     \tag{2}
\]
Unused components of the deletion need never be included. The estimate uses the actual occupancies at s and y simultaneously.

### Proof of the packing

Contract each arm interior pair together with its surviving ports in \(H-(W\cup\{s,y\})\) to one terminal named by that index, dropping loops and duplicate edges. The contracted sets are connected and private. Paths between terminals with no other terminals internally lift to connectors by taking the incident edge at each end and stopping at its port. A packing of vertex-disjoint terminal paths therefore lifts with no index reused. This quotient is used only for selection.

Take an inclusion-maximal forest whose components are subcubic trees with at least two leaves each, having all leaves terminals and all other vertices nonterminals. Remove its leaves and degree-three sites. There is no remaining terminal path. If there were one disjoint from the forest, add it. Otherwise attach a prefix from an unused terminal to its first forest site, now of degree two. This also contradicts maximality.

A tree with L leaves in the forest has \(L-2\) branch sites and supplies \(\lfloor L/2\rfloor\) vertex-disjoint leaf paths. To see the latter, suppress degree-two chains for the choice, then expand again. With at least three leaves, choose two leaves at one branch, join them and remove their path. The other leaves remain together, so take their minimal subtree and iterate. Existence of that branch follows by counting leaf edges at the \(L-2\) branch sites. The two-leaf case gives one path directly.

Lift the transversal, paying both surviving ports at each removed terminal and the vertex itself at every removed branch. The resulting set together with W meets all connectors, since they project without internal terminal visits. Per tree the extra cost is at most
\[
                     2L+(L-2)\le7\lfloor L/2\rfloor.
\]
Apply (2) and the packing lower bound from the trees. This proves (1) without a path-packing theorem as an additional input.

## 2. A common exclusion of three offsets

For any power \(D\ge4\) consider the connectors in F of positive prices
\[
                                 D-4,\ D-5,\ D-6.              \tag{3}
\]
Every one gives an s,y path of length D in H. Indeed the two legs from each end have lengths two to its own hub and three to the other hub. Use respectively the two near legs, one of each, or the two far legs to reach D. If the chosen legs end at the same hub this is an actual old dyadic cycle, impossible. Otherwise they give the stated s,y path. The indices are distinct, so these uses are disjoint and miss F except at the two relevant ports. In particular the first and third prices require different types and the middle price requires like types.

Two such connectors at the same D cannot belong to an independent packing even if the two offsets differ. The s,y paths would close together at \(2D\). Thus choose a maximal independent packing from the union of (3) over **all** powers, one packing at once. At most \(\lfloor\log_2 n\rfloor\) members occur. Let W consist of their vertices and the unused partners of their endpoint ports. Every connector in \(F-W\) avoids all three price families at all powers. Choices made in forming W need not coexist with any later route through W.

One may add to the list at a given D a path in F from \(p_i\) to \(c_i\) of price \(D-4\), or a path of price D from s to y supported by other vertices with no interference, whenever the same private-leg conclusion holds. No far-far closure at one index is being assumed. The three-price assertion above requires only the inter-index connectors.

## 3. Quantitative consequences and one further conditional exclusion

Without any external bound, using (3) only through a price level \(D\le B\) costs \(|W|\le 2B+3\lfloor\log_2 B\rfloor\) by geometric summation. For example for \(m\ge1024\) take \(B=\lfloor m/16\rfloor\). Equation (1) gives at least \(m/28\) independent connectors after removing W. For their **fixed** endpoints every alternate proper connector still in \(F-W\) avoids the same three prices through that level. Replacing one by an alternate may require giving up other connectors.

With the uniform disjoint-path bound of [SupportDamage §1](SupportDamage.md#1-the-support-estimate), the all-power cost is \(O(n^{1-\delta}\ln^\delta(2n))\). Thus if \(m\) dominates this quantity by a factor going to infinity, there are at least \((1-o(1))m/14\) independent connectors off a transversal of **all** such witnesses. This application carries the additional uniform hypotheses. There is no assertion that an unbounded bank is so large.

If the full-bank switch formula admits no contradictory subsystem on four indices, include also all proper connectors of price \(D-2\). At most one of this latter kind per power can occur in a packing, by SwitchCores §5. The preceding W estimates then hold with a factor two. This last condition concerns clauses **in the all-switched instance**, not all partial assignments. The additional hypothesis is necessary for this argument. No exclusion at \(D-2\) is asserted for unrestricted minima.

## 4. Limits

The selection gives no lower bound on the maximum inside each selected support, or the number of independent passages of a particular length. One large component may connect many pairs. Conversely, a proof that every large inter-index connector family has a common small transversal for **all its prices** would be incompatible with (1). A proof for just the three indicated prices does not suffice.
