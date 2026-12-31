# Reducing the physical prices on the large block of a logical expander

31 December 2026 UTC. We work on a logical graph with **arbitrary** menu maxima. Only the number of occupied dyadic price ranges enters the deletion cost. All short routes in the expansion argument below count logical edges. Exact lengths used in the arithmetic test are sums of genuine passage prices.

## 1. Theorem

Let H be a simple graph of order n with at least \(1/t\) vertex expansion up to half its order, where \((\log n)^4\le t\) and \(t^{300}\le n\). Each edge e is bare of cost one or has a finite menu \(A_e\) of positive integers with minimum \(d_e\) and maximum \(p_e\). Fix \(\gamma,\delta>0\). Each nonbare menu has difference gcd one and satisfies
\[
              |A_e|-1\ge\delta p_e,\qquad p_e-2d_e\ge\gamma p_e .
\]
Require every sum on every simple logical cycle to avoid powers of two at least four, with independent choices of the menus **on that cycle**. Assume at most \(t^4\) different values of \(\lfloor\log_2 p_e\rfloor\) at \(p_e\ge t^6\). This permits polynomial maxima in n and larger values.

For all sufficiently large n, delete at most \(t^{88}\) vertices, retaining an induced J of expansion at least \(1/(2t)\). Its large 2-connected block B has
\[
                     \max_{e\in E(B)} p_e < 2t^6 .               \tag{1}
\]
Here B contains every 2-connected subgraph of order larger than \(2t+1\), and has order at least \(|J|/(2t+1)\). At a later expansion stage on a further induced subgraph of J of order \((1-o(1))n\) with expansion at least \(1/(4t)\), the new large block lies in B. So (1) remains true on it. The statement does not bound prices on the small one-joint sides or on edges to deleted sites.

The hypotheses apply to the slots in an ordinary opening strictly below N, with the marker omitted, whenever the expansion and price-range tests hold. Use [the ordinary slot constants](rigid_width_exit.md#2-a-bounded-number-of-real-splits). The two units in the raw margin pay the two outer leads even for a single block, and a fixed fraction of the summed maxima remains. Every nonbare slot has a unit change. In this application no relative mesh or weak interval condition is imposed.

## 2. Blocks in the nested graphs

In a graph J of order \((1-o(1))n\) with expansion at least \(1/(2t)\), take all maximal connected sets of at most half the order with one exterior neighbor. These are disjoint and nonadjacent by the boundary argument in [pocket torso §2](pocket_torso.md#2-separate-all-small-sides-at-once). Each has order at most \(2t\). Their union at any fixed joint also has size at most \(2t\). Otherwise a first subcollection crossing this size has order at most \(4t\) and just that one exterior neighbor, contradicting expansion. Each joint is outside the union of the open sets.

The remaining sites are precisely those which, under deletion of any **one other** vertex, lie in the giant (the component of more than half the original order). They induce a graph B of order at least \(|J|/(2t+1)\). Every path between them stays in B since otherwise it would revisit a joint. Consequently B is connected and remains connected after any one deletion. It is 2-connected and every simple cycle using a B edge stays there too. Any 2-connected subgraph meeting one of the removed sides must stay inside it with at most the joint added. This proves the block and nesting assertions, also on changing the expansion to \(1/(4t)\) for a later graph by the analogous size bound.

Call a site robust if it survives **two** other deletions in the same sense. A specified edge e of B occurs on a path between two different robust sites x,y, with at most \(4t\) open vertices all confined to a single small side of J with outside neighbors x,y. We allow the path to be just e. Indeed take the maximal small sides now with boundary at most two. Each remaining vertex is robust. If e is not between robust sites it is in or incident with one of those sides. That side has two outside neighbors since e is in B. Those neighbors x,y are robust, hence in B. An x,y path through e exists in B by 2-connectivity. Such a simple path must cross that side from x to y, with no other portion. It has at most \(4t+1\) edges.

## 3. Removing one price range

Fix an integer \(k\ge3\) with \(k\gamma>100(1+1/\delta)\). At the beginning of the phase let \(H_0\) be the current induced expander of expansion at least \(1/(2t)\). Its large block \(B_0\) has no price at least \(2D\), with \(D\ge t^6\). The aim is to leave no price at least D in the next large block.

Reserve \(2k\) disjoint buffers in \(H_0\) as in [the protected construction](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports). For clarity, take the same candidate count \(\lceil t^{150}\rceil\), buffer size \(\lceil t^{50}\rceil\) and diameter bound \(t^2\). Only a fixed number of candidates are used. Halving the initial expansion merely changes absolute constants in the proof, as does starting with \((1-o(1))n\) vertices. In particular we may prune after removing other buffers, keeping more than half of each test buffer in a graph of expansion \(1/(4t)\). Further forbidding at most \(t^{43}\) sites off it still leaves a connected graph of diameter \(O(t\log n)\) meeting the buffer and missing only \(o(n)\) sites. Use **only** the phase-start graph for these buffer comparisons.

From \(H_0\) exclude the buffers and prune to expansion \(1/(2t)\) by the cumulative procedure of §4. Repeat as long as there is a price at least D in the current large block, up to k steps. At each step choose one such edge e. In the current pruned graph take the path in §2 through e and reserve its small side, if any, plus the two robust ends. Assign two unused buffers at this step. Make two disjoint short attachments from the robust ends to the two buffers, missing this small side internally.

Here is the length and availability check. In the auxiliary graph of [simultaneous attachments](expander_entrances.md#6-two-simultaneous-short-attachments), loss of any one site leaves a route from a surviving end to the giant of the working graph off that side, both ends and the further loss. Delete the other end and this further loss before using robustness. The chosen end cannot visit the private side and then continue to the giant. The giant has diameter \(O(t(t+\log n))\) since the side costs at most \(4t\) sites. The giant intersects the separately pruned graph of a surviving sink buffer. This latter graph may forbid all earlier supports within the phase, the present small side with its ends, and the one further loss. It is a graph in \(H_0\). We can stop at its first buffer hit. Thus one surviving source can reach a surviving sink in \(O(t^2)\) steps after each single loss, including losses of a source or sink. A short path and one alternative avoiding each of its vertices cost \(O(t^4)\) sites in all. Directed vertex Menger in that union gives the required joint pair.

Reserve the whole support off the buffers, including the selected path, all its small side, and both attachments. It costs \(O(t^4)\) sites. Prune again. It is harmless for the attachments to use sites of \(H_0\) already pruned during this phase, provided they avoid all reserved sites. Subsequent working choices avoid their full supports.

If all k selections succeeded, join their free buffer roots in cyclic order. Each join can use a path of length \(O(t^2)\) inside \(H_0\), missing all other buffers, supports and earlier joins. This uses the buffer property above and the forbidden budget \(O_k(t^4)<t^{43}\). The resulting logical cycle C is simple, traverses all k selected edges and has length at most \(C_k t^4\). It lies entirely in \(B_0\). Indeed each selected edge is in \(B_0\) by nesting, and **the connectors are in \(H_0\)**. It would be insufficient to know only that the selected paths, before attaching their buffers, have small prices.

Let u be the count of bare edges and let X be the sum of all nonbare maxima on C. We have \(u\le C_k t^4\), \(X\ge kD\). For the sums of all maxima and all minima, P and d respectively,
\[
              P-2d\ge\gamma X-u\ge k\gamma D-C_k t^4.
\]
Apply [uneven interpolation](uneven_sumsets.md) to the nonbare menus shifted by their own minima, including the connector terms. Widths are at most \(2D\) because C lies in \(B_0\), total width at most X, and total excess cardinality at least \(\delta X\). Thus every integer in \([d+E,P-E]\) occurs, where \(E=\lceil24D/\delta\rceil\). Our choice of k implies \(P-2d\ge3E\) for large t. The interval must contain a dyadic, contrary to the physical cycle test.

Thus fewer than k selected supports suffice before no such edge remains. Neither the unused giant paths in the auxiliary graphs nor a comparison after changing the selected endpoints is priced in this calculation.

## 4. Cumulative pruning and order

The permanent exclusions are just the buffers of the phases and the reserved sites of the fewer than k supports of each phase. Treat any newly forbidden sites already absent from the working graph as already paid. After each new exclusion, remove a set of up to half the remaining sites whenever its external boundary in the remainder has size below \(1/(2t)\) times its own size. Use a fresh fixed rule at each such step. **Never bring back a previously discarded site** into a later working graph. Buffer tests in §3 separately use the phase-start graph throughout that phase.

For cumulative initial exclusions F and additional removals U, the original boundary of U is at most \(|F|+|U|/(2t)\). Every surviving neighbor was present when the corresponding part was removed. As long as \(|U|\le n/2\), original expansion gives \(|U|\le2t|F|\). There can be no first crossing. At such a step the newly removed part V has
\[
                    |V|/t\le |F|+|U_{\rm old}|+|V|/(2t),
\]
so it has order \(O(t^2 |F|)=o(n)\). Here even the ultimate budget is \(|F|\le t^4 O_k(t^{50}+t^4)\le t^{55}\) for large t. Consequently the additional removals never exceed \(2t|F|\). The same threshold therefore works at every stage.

Run §3 downwards on the occupied dyadic ranges \([D,2D)\) with \(D\ge t^6\). The premise that no larger class occurs on the phase-start block follows inductively by nesting. Empty ranges require no phase. The cumulative bound above is smaller than the stated \(t^{88}\), and the smallest dyadic threshold at least \(t^6\) is below \(2t^6\). This proves (1).

The [finite checks](check_weighted_core_cut.py) and [receipt](check_weighted_core_cut.txt) exercise the projection to a path between robust ends, nesting of the large block, and cumulative pruning. The inequalities and real-price interpolation are written deductions with the cited inputs. This proof does not charge the prices in components protected only by a single joint, even if those components contain a large fraction of the original logical order.
