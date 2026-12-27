# Through arbitrary degrees at bounded skeleton order

This note and [the price argument](general_pole_price.md) extend the bounded-atom method beyond cubic bodies. The [finite conclusion](general_pole_bound.md) uses no maximum-degree hypothesis. The critical issue is a join by identification in place of an ordinary edge. This can change the parity of the total length across a layer. We keep that actual cost throughout.

## Physical bodies and decomposition

Let N be the [one-defect minimum](terminal_comparison.md#exact-reduction), using infinity if appropriate. A body P is finite, simple, dyadic-free and 2-connected, with two bivalent ports and all other degrees at least three. Use \(|P|<N\). No ambient graph comparison at order N is needed in this note. All lengths are edge counts of simple paths or cycles.

Apply the [physical decomposition](rigid_connector_budget.md#three-possible-operations) recursively, flattening each series of blocks. We recall the comparison scope because in this application P need not be embedded in an order-minimizing witness.

* A parallel node consists of two alternatives between the ports. At most one can be a direct edge. Every other alternative consists of two ordinary leads and a connected full two-port graph with bivalent ends. In fact the alternatives arise when the ports are adjacent or deleting them disconnects the body. Each component has contacts at both ports and uses one edge at each. Its inward tips are distinct by 2-connectivity and the degree test. On dropping the leads at most those tips are deficient. They are both bivalent since otherwise that component would contradict N. At this node use a dipole for the underlying atom, with the third edge as the incoming marker.
* Otherwise use [the maximal interior construction](rigid_connector_budget.md#direct-construction-in-the-rigid-case). This gives a simple rigid atom R, 3-connected, with opening edge e between the ports, and slots on its other edges. The ports have degree three in R. Every nonbare slot is a series of 2-connected bodies with each successive interface, including the two outside ones, either a single ordinary edge or an identification. Each interior maximal set has exactly two contacts, and neither contact can have more than two incidences on its side, counting the direct contact edge when present. Keeping that side alone would give a smaller one-defect graph after pruning a possible leaf. Other contacts are retained only as the two poles. There are at least two other skeleton sites omitted from this comparison.
* The block-chain test behind both rules is local. In a connected two-terminal side with at least two incidences at its ends and all other sites full, any off-chain part with its joint would itself contradict N, pruning a possible leaf joint. The same holds if one of the two ends is a cutvertex with a side not needed to reach the other. In a slot trim a possible leaf at either end first. The two inward ports cannot coalesce, since a nontrivial part would then have just one contact and the isolated single-tip case lacks the required degree. No two successive bridges can have a common bivalent internal site. Each nonbridge block has its two chain ends bivalent there, since a larger degree would give a one-defect comparison. Thus the children are again bodies. Only parallel nodes and the rigid skeletons remain after recording the series lists. Children strictly decrease in order.

All of this uses order comparisons on subgraphs of P. There is no need for the later edge tie-break or for movable identifications. At either kind of atom a nonbare slot with k children has \(z\le k+1\) identifications, and \(z\le k-1\) at parallel nodes. At a rigid node the ports are bivalent in the physical body, so a slot incident with one of them uses an ordinary edge at that end. Bare means just a single edge. We do not contract any path in a cycle test.

For a body with actual port lengths L write \(X=1+L,\ m=\max X,\ f=|X|-1\). These quantities are charged prices and counts. The physical price set of a nonbare slot is
\[
                          A=1-z+\sum_{a=1}^k X_a,                 \tag{1}
\]
including every lead. At a bare slot \(A=\{1\}\). Every simple circuit in the opened atom gives genuine cycle sums, independent choices on its slots, and every route between its two ports gives true terminal prices by summing. Indeed a slot can meet another only at a shared skeleton vertex. Identifications inside it never identify its two different ends. The traversal of a full slot meets every shared port once. Each simple path or cycle in the corresponding skeleton uses a skeleton vertex only once. Conversely a simple terminal path projects to such a route, since the only outside contacts of an open slot are at its ends. Simplicity and the fact that the realization is the original graph exclude a doubled unit edge. In particular an actual terminal option in an inner piece can be substituted into any fixed route choosing it, with no change to the rest.

Throughout, the order of every simple rigid atom is at most \(B\ge4\). The dipole has order two. The [difference tests](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) and [ordinary margin](ordinary_margin.md) give, for every subtree, difference gcd one, a difference of one or two, and
\[
               m-2\min X=2\,\operatorname{diam}X-m\ge\gamma m     \tag{2}
\]
for some fixed \(\gamma>0\). Use also the [additive comparison](detour_margin.md) at bounded m exactly as in [the cubic bound](atom_bound.md#inputs-and-the-interval-step). These properties hold on unrestricted nonempty integer sums of the sets as well. We use the cited margin with its separate written and computer-assisted dependencies.

## A maximizing descent

Choose a route maximizing the charged price. Retain its children and do the same recursively. With \(\ell\) the number of slots used and z now summed over those slots,
\[
         m=1+\ell-z+\sum m_i,\qquad
         m-1\ge\sum(m_i-1),\qquad 1\le\ell\le B .                \tag{3}
\]
The middle inequality uses \(z\le\ell+k\) for k retained children. All child charges occur on some route. The maximum drops strictly on descent even to an unselected child. At a rigid node a route through its slot has at least one other slot of positive price. At a parallel node both outer leads are ordinary. Thus bounded maximum gives bounded depth, and bounded order as well, since at a slot of bounded maximum the child count is bounded by (1). Here and below the order of an expansion is at most the number of its skeleton vertices plus the orders of its separately expanded children.

Follow one retained child in a slot g. Call U the set of possible advances from that child's charged price to the parent's on routes using g, keeping the other children and their options available. It is independent of the price in the continuing child. Write \(\Delta=m-m_{\rm child}=\max U\). Each advance is positive. More explicitly, each of the two portions in g outside the chosen child is a path, possibly of length zero. Their combined prices are
\[
                   w=2-z_g+\sum_{\text{other terms in }g} X_a .
\]
This is nonnegative and includes both interfaces at the continuing child. Add the through totals between the e and g contact pairs in the other slots. They are the lengths of two disjoint tracks, permitting a trivial track at a common site. Every pairing possible in this way gives an actual through option. The cycle in the atom with e,g restored uses both, and no other side of g is traversed a second time. We have \(X_{\rm child}+U\subseteq X_{\rm parent}\).

A **plain** step is a parallel node with only the chosen child on its selected branch. Then \(U=\{2\}\). The opposite rung is a unit or supplies both an even power and an odd price. For a nonunit its series interior W with a fresh bivalent between its ports is strictly smaller than N since W omits both outer fork sites. This gives the power with the two leads counted. Adding the port edge in W forces a power minus one inside W if the ports are nonadjacent, and otherwise take the direct edge. Either way we have an odd price after restoring the two leads. The power cannot occur on the selected branch by the closed cycle test, and the unit cannot occur there by cost. Hence \(f(P)\ge f(\mathrm{child})+1\).

### Nonplain steps and the possible third edge

At a nonplain step U has two prices differing by one or two. An additional child on g gives this directly. So does any expanded slot jointly traversable with g on an e-route. In the remaining rigid case any incompatible slot h makes a three-edge cut with e,g, by [the three-edge criterion](zigzag_choices.md#the-branching-nodes-at-a-fixed-count). In the common-vertex case that vertex is an e end of degree exactly three. There is at most one such h, by symmetric difference and 3-edge-connectivity.

If there is no incompatible nonbare h, and only g is expanded, use [the two-mark step theorem](two_mark_step.md) on the simple atom for disjoint e,g. Their deletion is physical and avoids squares and octagons. When they meet at a vertex v, use the [fixed-pair step](fixed_two_spare_step.md) in the 2-connected atom minus v at the other ends. The one additional neighbor of v is the only possible extra bivalent. The normalization \(2-z_g\) merely translates the choices. When an incompatible nonbare h occurs, the next paragraph gives the step.

With h incompatible the deletion of e,g,h gives two shores. Each is a singleton or has three distinct contacts and is 2-connected. Indeed in a nonsingleton shore at most two contact sites would give a vertex cut of size at most two, unless all its vertices were contacts and it had order two, impossible by simplicity and the minimum degree. At a cutvertex of a shore, one side of its deletion would have at most one of the three contact incidences. Deleting the cutvertex and at most one opposite end separates that side from another surviving side of its own shore, contrary to 3-connectivity. Internal edges expanded into the physical slots preserve 2-connectivity. Each expanded edge can be bypassed in its shore, and after one deletion the remaining portions of the expansion can reach a surviving terminal, by its block chain. The three contacts have degree at least two there and all other sites at least three. They need not all have degree two.

For these expanded shores take the e-to-g passage sets \(L_1,L_2\), zero for a singleton. The corresponding through menu is exactly \(U=w+L_1+L_2\) with w varying as above. In fact any circuit containing e,g crosses that cut using just e,g. In a nonsingleton shore the [one-spare estimate](spare_detour.md) gives \(\max L_i\ge2\min L_i\), and [the one-spare unit step](spare_unit.md) applies. Thus in this case, including a parallel node with a nonunit opposite branch interpreted as two singleton shores,
\[
             2\operatorname{diam}U\ge\Delta-2,\qquad
             \gcd(U-U)=1\quad\text{at nonplain steps}.             \tag{4}
\]
For a parallel node whose opposite is a unit and with another child in the continuing slot the step follows from that child. No condition is needed on the other side's degrees at the contacts beyond the stated one-spare assumption.

## Bounded-advance positions on a clock

Fix T. At a step with \(\Delta\le T\) every other child on g has bounded maximum and therefore bounded order. The same holds for all terms in compatible slots. Indeed on any route via g these other passages can be taken at maximum, and summing their charged maxima minus one gives a lower bound on the advance by the join count. All but possibly the incompatible slot h have bounded physical size.

Use a chain of selected descendants ordered from outside to inside. For step i choose reference advance \(u_i\in U_i\). Use \(F_1=0,\ F_{i+1}=F_i+u_i\). The crucial data at any step are an **upper** cap of cost a, a true parent passage avoiding the child’s edges and open interior, and a **lower** cap of cost b which adds to every true child passage to give a physical simple cycle. The tests at \(i<j\) are then on
\[
                         b_i+F_j-F_i-u_i+a_j .                   \tag{5}
\]
The entering and leaving caps are alternatives at one step. Formula (5) holds by substituting the passage at j through the intermediate layers, each child being used only between its two ports, and finally closing at i. Variations in distinct intermediate steps are independent. This justification includes layers touching at an identified port. It does not require a fresh vertex where the interface actually cost zero.

Here is a construction valid for any chosen reference through pair.

* If h is nonbare and incompatible, take in each of the two shores an approach from its h contact to the first hit of its selected e-to-g track. Use c for the sum of approach costs, and d for the sum of the two distances to their hits from the e ends along the tracks. For a price p of h the upper cap follows the prefixes to the two hits and joins across h, giving \(a=p+c+d\). The lower cap uses the suffixes and the two flanks in g, giving \(b=p+c+u_i-d\). Singleton shores present no difficulty. Here c is bounded in terms of B,T and \(0\le d\le u_i\).
* If all slots apart from g are bounded, work in the expanded remainder of the atom after omitting e,g. It is connected since the underlying atom stays connected after omitting two edges. Join the reference tracks by a path missing both internally, at cost p. For instance use a shortest path between their vertex sets there. Take \(c=0\) and use d as above. The same cap formulas hold. In this case p is bounded. If the atom is a dipole, use its ordinary opposite branch for either construction.

The lower cap uses the same flanking passages as the reference but does not traverse the continuing child. The concatenation through that child stays simple even if its port coincides with a g end, since no other part of the slot has any contact except at the prescribed ends. Thus \(a+b-u_i\) is even, and with costs in the displayed cap form (5) equals
\[
                   (p_i+c_i)+(p_j+c_j)+(F_j+d_j)-(F_i+d_i).
\]
The integral positions \(F_i+d_i\) are nondecreasing and have multiplicity at most two since \(u_i\ge1\) and they lie in \([F_i,F_{i+1}]\). Ties may be split into two subfamilies in any density test. The menus at h are counted in real physical units, even when one or both of its exterior connections are identifications.

This is the input for [the arbitrary-degree price proof](general_pole_price.md). In particular the **advance itself may be odd**. Cubic degree balancing in a bipartite two-edge deletion would not in general pay the cost of an identification in g.
