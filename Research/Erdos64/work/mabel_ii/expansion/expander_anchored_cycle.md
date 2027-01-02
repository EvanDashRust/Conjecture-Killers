# No short adjustable cycle meeting a fixed return block twice

2 January 2027 UTC. This strengthens [the universal return test](expander_universal_return.md). The initial cycle can meet arbitrarily many openings and anchors. One does not have to find all the changes on an arc between **consecutive** visits to the expanding block. This gives an alternative proof of [the common-front charge](expander_front_rank.md#2-the-compact-union-at-arbitrary-scales), without the fixed-modulus marked logical input.

## 1. The concrete prohibition

Let X be any physical subgraph of a simple dyadic-free graph G, on h sites, with expansion at least a fixed positive \(\epsilon_0\) internally. Take E, B and the bounded ordinary integer H of [the prescribed endpoint proof](expander_universal_return.md#1-the-return-statement), with \(L=\lceil\log_2(2h)\rceil\) and \(M_0=h/L^{130}, M_1=h/L^{120}\). Fix \(k\ge 2H+8\) uniformly over the possible integers H at this expansion lower bound. Fix any finite upper order for an individual unit-choice body.

For sufficiently large h, no simple G cycle C of length at most \(M_0/10\) can both

* contain at least two different sites of B, and
* carry k vertex-disjoint two-port bodies of bounded order with all their nonport G stars, traversed between the ports on C, with two actual unit-separated choices per body and independent substitutions on C.

Only the stated actual cycle is considered. It can use sites in \(E-B\) or outside X, and any number of consecutive or nonconsecutive B visits. This assertion needs only the compact arithmetic and access argument, not the one-defect condition.

## 2. Choosing the entrance contacts after the cycle

Use §2 of [the universal return proof](expander_universal_return.md#2-a-preliminary-list-with-fixed-starts) with **no initial suppressions**, using all of \(C\cap B\) as the list of starts in E instead of a specific pair. After any one loss at least one remains in the giant, because B is 2-connected and of linear order and the lost components have only bounded order. The preliminary group construction therefore gives a rank-two family for every target group separately, with the same bounds and with two different starts per group. The two starts need not agree from group to group.

In selecting the permanent and moving trees additionally omit a set W consisting of all E sites on C or in the k specified bodies, and every component of E off its anchors meeting these sites. Each such component has bounded order, so \(|W|=O(M_0+k)=o(k_1)\) at the first rank \(k_1=\lceil h/L^{24}\rceil\) of that proof. The trees avoid W and the whole preliminary path union. The auxiliary entrance graph \(J_0\) can be freshly pruned off the two trees and W. It again loses \(O(k_1)\) sites relative to E. Keep only the bounded number of preliminary pairs with their different final sites surviving, exactly as in [the small-union argument](expander_universal_return.md#3-a-small-union-with-rank-two). The selected preliminary paths themselves are taken in E, so they may use sites on C. The one-loss criterion still holds, since from each pair an intact entrance from **some** start remains. The actual short-rank linkage in that union gives two disjoint paths to the two different tree contacts, of total order \(O(L)\). Trim both at their last sites on C. Their new starts are distinct; their remaining open parts avoid the whole C. A trimmed start may be outside B or at an internal site of an opening.

Each such exit to its protected tree necessarily meets an E anchor, possibly at its start. Otherwise it lies entirely in a component off the anchors that meets C, and the tree would meet W. Take the first such anchor on each exit as the two fixed arithmetic ends a,b. They are different by disjointness. The prefixes between the C contacts and these two ends are now fixed. Reserve the actual entrances, C and all k bodies. Entire reserved material off the trees is \(O(M_0)+O(L)=o(k_5)\). It suffices in particular to omit from every later P trial all of W and the used exits. We do not count the size of an unused preliminary graph as a price or a permanent reservation.

## 3. The simple power cycle

Drop from the list of switches any body containing either final C contact of the exits. There are at most two such bodies. The exits miss the full supports of the others: their only possible entrances are through the ports on C and the protected trees miss the supports. Every other switch lies on one of the two arcs between the C contacts. At least H of them lie on one arc. Keep this arc with all other choices at their original settings. With the two fixed prefixes it gives a genuine simple a,b path, with H consecutive prices (indeed at least H steps) available by independent binary choices. Its cost even after substitutions is at most \(M_0/10+O(L)+O_k(1)\).

Apply the ordinary completion from [§4 of that proof](expander_universal_return.md#4-ending-the-prescribed-route) from the same two held contacts. It gives an a,b path in E, using the already chosen remaining parts of the exits, of any length in \([M_0,M_1]\) of residue \(\phi(a)+\phi(b)\bmod H\). This uses the actual coverage of the two anchor ends by the entrance paths, not an endpoint residue for arbitrary internal positions of a slot. No part of C or any selected body is used after entering the two trees. The initial short budget for the return's **length** is \(O(L)+O(R^2)=o(M_0)\) with \(R=\lceil L^{25}\rceil\). The additional \(O(M_0)\) forbidden vertices have only been used in the deletion and sampling budgets, where \(M_0=o(M_1)\).

Choose a dyadic in \([2M_0,M_1/2]\) and its matching arc choice. The required remaining price falls in the stated interval and residue. The two selected a,b paths meet only at their terminals, forming the prohibited simple cycle. This proves §1.

## 4. Consequence using the short-edge tail

Use the hypotheses of [the prescribed-edge tail](expander_edge_tail.md), including its alternative physical local inputs. In particular G is 2-connected at \(n\le2N\) with at most one low site. For a family of expanding subgraphs \(X_i\) as in [the common growth calculation](expander_common_front.md#1-statement), take the common k in §1 large enough for every corresponding \(H_i\), and permit the fixed body size in that edge tail. For all \(h_i=|X_i|\) in a dyadic range \([H_0,2H_0)\), use the length cutoff
\[
                          R_0=H_0/(40\lceil\log_2(2H_0)\rceil^{130}).
\]
Every edge of the union of their B blocks is unpaid at \(R_0\), by §1.

Each such edge lies on a cycle of length between the fixed \(B_k\) of the tail test and \(R_0/10\) in its own B. To see this, B is 2-connected, has fixed positive expansion, and hence has a spanning tree of logarithmic height. Its fundamental cycles have length \(O(\ln(2H_0))\). These generate the cycle space, so all edges are in one class under edge overlaps of cycles through that cutoff. Otherwise parity within one class at a shared site is a nonzero functional by 2-connectivity and vanishes at every generator. The circumference exceeds \(2B_k\) by the linear bag-size lower bound from expansion and the [depth-first decomposition at bounded circumference](gap_support.md#3-cutting-only-the-light-graph). If the circumference is below ten times the cutoff, a cycle through the specified edge can have at least half that circumference by disjoint approaches. Otherwise apply [the fixed-edge crossing test](expander_rich_class.md#1-crossing-a-price-threshold-while-keeping-one-edge) at one hundred times the cutoff, taking that cutoff at least \(B_k\). These estimates are all below \(R_0/10\) eventually.

The **second** line of the edge tail thus bounds the number of different edges in that union by
\[
                        O_{\epsilon_0}\big(n H_0^{-q}
                                        \ln^{132q-1}(2H_0)\big).
\]
Every B site is incident with an edge, so its order obeys the same estimate up to a factor two. Summing the geometric tail over all dyadic ranges starting at h gives exactly (2) in [the rank proof](expander_front_rank.md#2-the-compact-union-at-arbitrary-scales), without a relation between h and n. The proof of the shared-label consequence and the variable-width summation is unchanged. This gives an alternative to the fixed-modulus local test; its separate dependencies are the genuine label-pair theorem and weighted physical extraction of [the local alternative](expander_local_alternative.md).
