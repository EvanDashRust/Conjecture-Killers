# Many short adjustable exits from a large minimum tree of boundary feet

2 January 2027 UTC. The endpoints on one deleted label can recur over an arbitrary number of different open components and long paths. The bound here pays for all labels once across the family. Almost all the tree cost cannot be carried by active substitutions within individual short segments. Otherwise we would obtain one physical cycle largely covered by independent one-unit changes. To do this we close **many segments at once** before selecting a simple cycle.

## 1. Statement

Let X be a 2-connected simple dyadic-free graph of order \(n\le2N\), with strict comparison below N. Use the following inputs.

* Ambient bisection T and binary generation scale s are \(n^{o(1)}\), as in [the linkage setup](timed_linkage.md#1-result). Write z for the actual count of vertices low in X.
* Use [the bounded private lemma](finite_private.md), [the rank formula](expander_front_rank.md#1-lower-bound-for-any-edge-wave) and [unit survival](expander_surviving_units.md). Its weaker edit exponent 16 suffices. We do **not** need a bound on maximum degree or assume short-linkage conclusions at high degree.

Take any deleted set Y. For any family of different components U of \(X-Y\) choose actual feet \(F_U\subseteq U\) adjacent to Y. In U choose a tree \(T_U\) with as few edges as possible subject to containing \(F_U\). The size objective is the ordinary edge count. Two feet of \(F_U\) are related if they have neighbors in one component of \(X-U\), with a common neighbor allowed. Retain the union of tree paths between all related pairs. Put
\[
 f=\sum_U|F_U|,\qquad b=|Y|,\qquad
 M=\sum_U\text{number of retained tree edges}.
\]
One can also retain only the union requested by a sublist of related pairs. Choose the minimum trees **before** dropping any edges. Omit components without feet.

Fix \(k\ge1\). A permitted arm starts at a site of the retained forest, ends at an actual vertex of Y and is otherwise in its own U off its **whole** tree. It traverses a bounded private network with k independent unit changes. The open network misses all trees and Y. Every option has the same two ends, is simple and satisfies the same interior requirement. The order of the support and all prices are through \(r_0=C_k s\lceil\ln(2n)\rceil\) at a sufficiently large constant. Include the whole bounded open set in the support. Write a for the minimum number of vertices **off Y** meeting the supports of all permitted arms. Their starts count as possible hits. Then
\[
           \boxed{\quad M\ \le\ O_k(a)+(1+b+f+z)n^{o(1)}.\quad}      \tag{1}
\]
In (1) one can even use the minimum transversal meeting every actual arm realization rather than its larger support, since this can only increase a.

In particular when \(M\ge(1+b+f+z)n^\epsilon\), \(\epsilon>0\) fixed, one needs \(\Omega_k(M)\) distinct starts and \(\Omega_k(M)\) distinct final neighbors off Y. There are \(\gtrsim_k M/r_0\) arms with pairwise disjoint supports off Y, each at its own actual label with the stated choices. They can be required to end at labels individually receiving at least \(n^{\epsilon/2}\) selected arms, by dropping \(o(M/r_0)\) arms. This is a count of individual tests. Only one pair at a label could be used on a single simple cycle.

The two-feet case includes a shortest path after deleting Y, whose ends see one actual common label, or two different labels connected outside its component. The full result applies to trees with many shared prefixes, without a factor for the number of leaves or a radius for the deletion. It does not charge a tree path that serves no externally connected pair.

## 2. Sampling the branches

Work at \(M\ge(1+b+f+z)n^\epsilon\), taking \(0<\epsilon<1\). All estimates in this regime are uniform, with constants in the lower bound on a depending only on k and the given fixed inputs. Mark the feet and all vertices of tree degree different from two. All leaves are feet in a minimum tree, so splitting at the marked sites gives at most \(2f\) segments in total. Each is wholly retained or wholly omitted. Use only retained segments to count lengths. A segment is an actual geodesic in U. Moreover if x is inside one segment and p is any point of \(T_U\) off this segment, then
\[
                d_U(x,p)\ge \text{distance on the segment
                                        to its nearer end}.            \tag{2}
\]
Indeed the tree path from x to p contains the entire portion from x to one end of the segment. If there were a shorter connection than that portion, delete its edges and isolated unmarked interior sites, insert the connection, and take a spanning tree. Both remaining parts stay connected and every foot is retained. This strict cost improvement is impossible. The same exchange between any two sites of the segment proves geodesicity.

Every site x at distance more than \(10(T+1)\) from both ends of a retained segment sees Y at X-distance at most \(10(T+1)\). Otherwise take the centered arc of radius \(2\lceil T\rceil\) along this segment. It is geodesic in X since any shortening would stay in U. Use one of the tree paths between related feet containing this segment. Around the centered arc there is a competing simple path via its two flanks, the two incidences into Y and a path exterior to U. The middle site cannot reach the exterior portion through cost T, since this would meet Y. It cannot reach either flank at this cost by geodesicity and (2), as a path through T steps must remain in U. This contradicts bisection. Trivial exterior joining at the same label is allowed.

Use two integer lengths
\[
                  H=\lceil n^{\epsilon/2}\rceil,\qquad
                  L=\lceil n^{\epsilon/200}\rceil .
\]
On each retained segment take samples at multiples of H in one orientation, keeping at least H distance from either end. At each sample take a shortest route in X to Y and trim at its last visit to the tree. The new tip is on the same segment within \(10(T+1)\) positions by (2). This gives connectors to Y, otherwise off all trees and Y, of price at most \(10(T+1)\). The connectors have disjoint supports off Y. Any meeting would join two samples cheaply in U by their prefixes, contrary to geodesicity or (2). Different U cannot meet except at the last label.

Use the chunks between successive tips on the same segment. Their lengths are \(H+O(T+1)\), and the omitted end portions including entire short segments cost \(O(fH)=o(M)\). We keep the original tips, not their approximating samples.

## 3. Why many small blocks must lack a local change

Within every chunk use disjoint consecutive blocks of L edges, dropping any final tail. The dropped length is \(O((M/H)L)=o(M)\). Set \(r=10r_0^2\), increasing \(r_0\) if needed. Call a block active if some subpath between tips more than \(20(r+T+1)\) from both block ends has two replacement prices \(u,u+1\le r\) using simple paths inside U, avoiding the tree except at the tips and possibly on the replaced subpath itself. A choice can use the original subpath. In this test the old subpath has length at most r by geodesicity.

If the total inactive block length were at most \(M/100\), choose one active test in each active block. Install the lower price in each. The changed blocks have lengths in \([L,L+r]\), since shortening was impossible. They now give one-unit windows. Their supports are compatible with all other blocks and the connectors. Indeed a meeting off the tree gives a connection in U of length at most \(2r+10(T+1)\) between protected tips, contradicting (2) or geodesicity and the margins. At a tip shared by two blocks no substitution made near it was permitted. Neither the lower nor the upper paths can meet a label in Y.

For the selection of a genuine cycle, use the graph consisting of the tips, their true labels in Y, one edge for each connector and one for each changed chunk between successive tips. This graph is simple and has a subdivision in X via the installed paths. Every simple cycle lifts to a simple physical cycle with every one of its intact window choices independent. In particular even if a label is used by very many different connectors in the graph, on a simple cycle just two of them enter and leave it.

There are at most b chunk edges that are bridges. Contract each star of connectors with its actual label to a single site. A bridge among the chunks remains a bridge, since otherwise a competing path would lift to a walk missing that edge. There are at most b sites after contraction and the bridges form a forest.

On the original tip graph give a chunk the weight of its modified length. All nonbridge chunk edges together have weight at least \(M-o(M)\), because the bridge loss is \(O(bH)=o(M)\). A uniformly chosen binary even subgraph contains each nonbridge edge with probability \(1/2\): toggle one cycle containing that edge. Thus there is an even subgraph containing chunk weight at least \((M-o(M))/2\). Decompose this particular subgraph into **edge-disjoint simple cycles**, by repeatedly subtracting one such cycle. Every cycle has at least one whole chunk, since the connectors alone are a forest. The total weight in inactive blocks and tails over all these cycles is at most \(M/100+o(M)\). The total length of used connectors is at most \(O((T+1)M/H)=o(M)\). Thus on at least one of these simple cycles the activated fraction in its physical lift is greater than \(3/4\).

That cycle has length at least \(H-O(T+1)\). Apply [unit survival allowing a changed old interior](expander_surviving_units.md#2-two-variations) at exponents \(\epsilon/3\) on length and \(\epsilon/100\) on window size. The windows have length at most \(L+r=o(n^{\epsilon/100})\) and \(16\epsilon/100<\epsilon/3\). Even the weaker edit suffices. The fraction can only be \(1/2+o(1)\), impossible. Consequently more than \(M/100\) of the original edges lie in inactive blocks eventually.

## 4. The true hitting test

Use margins \(B_0=100(r+T+1)\), with upward rounding. Let I consist of the sites farther than \(2B_0\) from either end of an inactive block. There are \(\gtrsim M\) such sites and at most \(M/L\) runs. A simple path through r from I in U to the tree has its last site in the same block with margins sufficient for that definition, by (2) and geodesicity. In particular there is no activated return between two different sites of I through r, internally off Y and the trees, and no immediate bounded private replacement preserving all these margins on the tree.

We show that any set of vertices off Y meeting all the indicated arm supports with starts in I has size \(\gtrsim_k M\). Take a proposed transversal P of size at most \(\kappa M\) for a sufficiently small fixed \(\kappa\). Block its tree starts. For each other proposed site v reachable from I through \(r_0\) internally off all trees and avoiding Y, either block its sole possible start or obtain a compulsory site \(c_v\) on every such path together with two disjoint approaches from it to different I sites of combined cost at most \(r_0(r_0+1)\). This is [the first common point argument](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut), using the entire tree set in place of the rail. Explicitly take a reference path and one avoiding path for each avoidable site of it. At the first common site in the reference order no one earlier vertex blocks all the selected prefixes. Apply Menger in their union, stopping at the first I sites. The two approaches meet just at their starting point, avoid Y and miss the trees otherwise. Put all such off-tree compulsory sites into Z. There are at most \(|P|\) additional blocked starts and \(|P|\) such new sites.

There can be no adjustable short approach from a remaining start to Z, with open network off the trees, Y and Z and with support size and prices through \(r_0\). Splice at the corresponding two-approach path. If that path already meets the open network then use it directly, since both its ends are outside the network. Otherwise take the portion of the new approach carrying the network between successive visits of this path. Substitute it between the two hits. If the network occurs before the first hit, continue from this first hit to a different I site along the two-approach path. These splices keep the whole unit adjustment and are simple by the first or consecutive hits. Both prices are at most \(4r_0^2\), giving an excluded active return. A formerly blocked I site is still eligible as the other end of this obstruction.

Now use [the local wave](shared_anchor_local.md#2-the-localized-wave) with remaining starts, seeding the incident block edges. Its terminals are the trees, Y and Z. There are \(O(M/L+|P|)\) seed components. Any reached nonstart tree terminal is a blocked site or within \(r_0+2\) positions of an end of some I run. Indeed a short witness from I to a tree avoids Y, and (2) prevents exit to another segment. Thus at most
\[
                     O(r_0 M/L+b+|P|)
\]
exceptional terminals are relevant.

For detail, in round j grow at sites with a mixed turn from an old to a missing edge on a cycle of length through s, except at terminals other than remaining starts. Start afresh at a remaining start. Else use the witness at the old edge, stopping along the new turn at its next terminal or its first other witness visit. An old witness hit, including either endpoint, gives substitution between the hits. A new terminal gives the old prefix followed by the new portion. The far end of the old edge ensures a stop before returning. This adds at least the first missing edge at each usable mixed site while maintaining a witness through \(js\) from an allowed start to another terminal for every new edge. Use only previous-round witnesses for this simultaneous operation.

At w reached sites with h missing-star sites the [rank formula](expander_front_rank.md#1-lower-bound-for-any-edge-wave) gives at least h/2 minus the component count in mixed sites. Hence at least
\[
                       h/4-O(r_0 M/L+b+|P|)
\]
edges are added. The reached order is at least a fixed positive multiple of M throughout. Mark all missing-star sites, reached nonstart terminals, original low sites, and **all reached sites of P**. The last provision controls a putative hit in the part of a private network not used on a specific option. The cost apart from h is at most \(o(M)+O(\kappa M)\). Choosing \(\kappa\) sufficiently small, failure of the bounded private test forces growth by a fixed fraction of w, since \(b,z=o(M)\). The hereditary linear edge bound used in [the priced crossing](expander_cell_wave.md#3-a-local-unit-change-reached-cheaply) gives success within \(O_k(\ln(2n))\) rounds. Take \(C_k\) large enough that a witnessing path, the whole bounded network and its choices fit \(r_0\).

If the private open set meets the trees it meets a remaining deep start. The tree traverses this network between both its contacts because it is on the interior of the segment, far from all segment ends, and the network has bounded order. It cannot contain any other part of the same tree far away in tree distance, by (2) and geodesicity. We obtain an excluded local change on the inactive block.

Otherwise a witness through an open site traverses the private network between its contacts. It cannot end in Z by the splicing argument. A tree endpoint would give the forbidden local substitution, possibly at a nonstart still in the same block with ample clearance. A Y endpoint gives the desired arm, which must hit P. Its open network misses P, its start is not blocked and the end is off P. Hence the hit lies at an off-tree vertex on the actual path. Its eligible prefix would require a blocked start or an earlier Z visit, both impossible. This proves (1), and greedy removal of supports proves the packing claim.

## 5. Further consequences

Choose the disjoint packing just proved. Each arm uses only its one final site in Y. At any two arms ending at a common label, if their starts are on the same tree, the two arms and the tree path between the starts form a genuine simple cycle with both adjustments. They need not work jointly with any third arm. The support test charges actual activated exits at the original labels. It does not force these exits away from a high-degree vertex.

For a cap on proper prices, take the single region U, its two labels connected exteriorly and a prescribed foot for each. A shortest tree is a geodesic. Unless the price is at most \((1+b+z)n^{o(1)}\), some linear charge in (1) is mandatory for activated approaches to the actual exterior. This includes choices of the feet prior to computing any distance. For a list of requested cuts within each U take one or more feet of the desired boundary labels, counting the number of selected feet in f. Every requested pair with exterior connection is then supported by a tree segment in the retained forest, at the combined cost (1). Distinct requests may share any of these edges. A simultaneous family of disjoint transits has **not** been asserted.

[Checks](shared_port_forest_check.py) and [receipt](shared_port_forest_check.txt) test minimum-tree exchanges, the cost of the bridge chunks and the cycle extraction with one physical tip per sampled connection.
