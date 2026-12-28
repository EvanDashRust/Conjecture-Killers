# Physical changes with the exterior fixed

**Written finite consequences.** A fixed feasible pairing at a four-edge visit can be varied without changing the matching. Two applications are a step with prescribed oriented edges and a bound on disjoint shores from the spectrum through **one** edge. The third test below uses an actual longest cycle and its saved lengths. A step at an arbitrary price is not guaranteed.

## Two oriented edges

Let \(G\) be finite, simple, cubic and 3-connected with no square or octagon. Take two distinct directed edges \(e,f\) it is possible to traverse in those directions on one oriented simple cycle. Then the lengths of cycles traversing both in those directions include two numbers differing by one or two.

For incident edges delete their common vertex. There are three bivalents and the rest of the remaining graph is cubic. It is 2-connected by 3-connectivity. Apply [the two-spare step](fixed_two_spare_step.md) between the two specified neighbors. The two removed edges close each choice in the specified direction.

Otherwise delete just the two edges. The remaining graph K is connected by 3-edge-connectivity, has four distinct bivalent ports and is cubic elsewhere. The given cycle induces one feasible pairing. Preserve it. If K is bridgeless it is 2-connected by subcubicity. Every nonempty vertex set avoiding its ports retains all its original cut edges. The [every-pairing theorem](every_feasible_steps.md) now applies. Appending \(e,f\) restores the same single circuit and direction pattern at both totals.

If K has a bridge, each side contains two ports by the original cut bound of three. Neither side is a singleton by the internal degree bound of two. The original pairing must link the two ports of each side to each other, since two disjoint paths cannot both cross the bridge. The cut in G around one side has size three. Its three tips on that side are distinct. Indeed a shore of cut size three in a cubic graph has odd order, so here has at least three sites. Deleting at most two vertices covering its internal cut ends would contradict 3-connectivity. Inside, the shore has no bridge since both subpieces of such a bridge would require two further cut edges each. It is again 2-connected. Apply the two-spare step to the two indicated ports in either shore and hold the other path fixed. This finishes all cases.

## One real edge sees the whole bank

In the same G, let there be \(m\ge3\) pairwise disjoint connected induced shores of at least three vertices, each with three or four boundary edges. For a specified edge e let \(s_e\) count the distinct odd parts of lengths of cycles containing e. Then
\[
                   \boxed{\quad m\le 1+s_e^{5/4}.\quad}
\]
This holds for **every** e independently. For the proof discard a shore containing e internally, if present. Shrink the remaining shores if necessary as in [the four-edge transfer](fixed_shore_transfer.md#an-odd-part-consequence-in-the-cubic-case). Each is now 2-connected with three or four distinct bivalent ports. Keep one anchor per shore. Apply [Liu, Yu and Zhang, Theorem 1.1(a)](https://arxiv.org/pdf/1708.08865#page=2) with unit vertex weights at these anchors, zero elsewhere, requiring e and any adjacent edge. There is no 2-edge cut. A single cycle through e visits anchors of at least
\(k=\lceil (m-1)^{4/5}\rceil\)
different shores.

Fix k such visits. At each use the [single-visit theorem](fixed_two_spare_step.md) or [double-visit theorem](every_feasible_steps.md). In the latter case the exact pairing from the given cycle works. Hold every exterior edge fixed, including the cut edges, counting an edge between two shores once. All choices of the two passage systems in each visit are simultaneous because the fixed pairings restore the same circuit. In particular e survives. If there are j unit differences, the resulting lengths include
\[
                    L+\{0,\ldots,j\}+2\{0,\ldots,k-j\}.               \tag{1}
\]
Here L includes every exterior cost and takes the lower option at each visit. There are at least k internal edges and at least k cut edges in every realization. Thus \(L\ge2k\). Taking one step at a time gives \(k+1\) distinct lengths in \([L,2L]\). Only the endpoints of this interval could share an odd part. Hence \(s_e\ge k\), as claimed.

A near-spanning shortcut may have a large connector cost. This argument uses its true price. It does not replace a four-edge shore by one logical node and assume that every crossing has price one.

## Savings on a longest cycle, with no change of pairing

Now let C be any longest cycle that meets eligible three- and four-edge shores and lies wholly in none, with the disjointness assumptions in the transfer. Use k visits to distinct shores and retain the current pairing in every shore. Let \(A_i\) be the set of savings in total length possible inside shore i from the actual C passage. Thus \(0\in A_i\), and all entries are nonnegative by longestness, even for two visits to the same shore. Every sum of one entry from each \(A_i\) is an actual saving on a simple cycle with the fixed exterior.

For each i there is a pair \(r_i,r_i+b_i\) in \(A_i\), \(b_i\in\{1,2\}\), by the step theorems. The following sufficient test can incorporate any number of other actual menu entries.

1. Use any nonempty set of these pairs. Put \(u=\sum r_i,\ t=\sum b_i\) over it. Put \(h=1\) if any of its steps is one and \(h=2\) otherwise. Every saving in \(u+h\{0,\ldots,t/h\}\) is available.
2. At an unused shore take a nonempty increasing list of savings all in the same residue modulo h. If consecutive entries differ by at most \(t+h\), add the least entry to u and the span to t. The same progression claim holds. Indeed translates by the list overlap or are consecutive on the common grid. Singleton lists are allowed.
3. If \(h=2\), one unused shore may instead supply two such lists of opposite parities. Compute the two resulting progressions as in step 2 using the same old values. With starts \(p_1,p_2\) and ends \(q_1,q_2\), all integers from \(\max(p_1,p_2)-1\) to \(\min(q_1,q_2)+1\) are available when this interval is nonempty. Every integer in it belongs to the list of its own parity after translation. One may continue with that interval and \(h=1\).

Keep zero at unprocessed shores. If \(c=|C|\), then a power \(D\ge4\) with \(c-D\) in any produced set gives an actual dyadic. These tests apply also to maximum-price lifts of an individual circuit in the [chord rank test](chord_rank.md), using its actual maximum length in place of c and no claim that it is globally longest.

For a useful uniform case suppose that the largest consecutive gap of any full savings set is \(b\), and some unit step exists. Choose a group I of at least \(b-1\) visits containing such a step. Use one short step at each of them, including a unit choice, and now incorporate **all** other menus at step 2. With \(w_i=\max A_i\) this gives every integer in
\[
 \left[\sum_{i\in I}r_i,\quad
     \sum_{i=1}^k w_i-\sum_{i\in I}(w_i-r_i-b_i)\right].
\]
No common bound on the \(w_i\) or on the physical maximum prices was used. The two end losses depend only on the chosen short steps. Exchanging an initial pairing for a more convenient pairing could invalidate the assertion that the given cycle is the zero-savings reference, which is why the every-pairing result matters.

The [ten-site control](audit_feasible.md) has the menu \(\{2,5,6,7\}\) for one pairing. In particular a step near a specified endpoint of a menu is a separate question. Neither a collection of such local steps nor a large edge-local count proves that the available total savings cover any one prescribed dyadic difference.
