# Pass 239 — Longest-path rotations at the actual two-defect minimum

**Status: OPEN.** This pass extends the principal's [rotation-core argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/05a799d338aa376a5c4882eb2ba8226528ebc46a/Research/Erdos64/work/astra63/rotation_core.md) from a cubic one-defect minimum to the actual two-defect minimum **in its subcubic, non-Hamiltonian subcase**. Endpoints at bivalent terminals cannot be treated as ordinary cubic endpoints: rotation components can now be paths. We remove just the terminal sites from the changing subgraph to recover an odd near-perfect-matching core. This gives new finite restrictions in the smallest-boundary case. It does not imply a general upper bound on the boundary or on order.

## 1. Path or cycle of states

Use J for the actual least-order two-defect witness (then fewest edges), or the actual least-cycle-rank witness (then least order), under the additional assumption that J is subcubic. As in [Pass 226](Pass-226.md), J is 2-connected with exactly two nonadjacent bivalent terminals, all other vertices cubic, and the capped graph J+st is simple cubic 3-connected. We assume J has no Hamilton cycle. No growing hypothesis is used.

Take a globally longest path P in J, keeping its starting vertex r fixed. At a moving end z rotate using any edge zy other than the predecessor edge, swapping the edge from y to its successor w for zy and reversing the suffix. By maximality the unused neighbor y is on P. It cannot be r: the edge zr would close a cycle on the whole path vertex set, which either is Hamiltonian or can be extended to a longer path by connectedness. Every move is reversible. A cubic moving end has two distinct moves, a bivalent moving end one. Thus the entire connected state component is a cycle (all endpoints cubic) or a finite path with exactly two degree-one states (moving ends original terminals). In the latter case these two states can end at the **same physical terminal** or at different terminals.

Let F have the changing edges and their endpoints, and T be the original terminals in F. A terminal is never a pivot: an internal site on the path has two used incidences and a pivot needs a third unused edge. The root is excluded as above. Thus every terminal in F occurs as a moving end, in a degree-one state. In a cycle component T is empty; in a path component the two end states account for all of T. If |T|=2, each terminal has one changing edge. If |T|=1, that terminal has either one changing edge (the same unused edge at both end states) or two.

Put K=F-T. The two-edge walks z,y,w associated to the successive rotations concatenate along the state component. Removing the original terminals merely removes an endpoint of the first or last walk. Hence K is nonempty and connected. In the special case of a single transition between two terminal-end states it may consist of a single pivot.

Every ordinary site of F has two or three changing incidences. If it is a pivot with only two changing incidences, its remaining edge is used permanently; if a cubic moving end has only two changing incidences, both unused options are changing and the third is permanently used. The same observation for a terminal of changing degree one leaves its other edge permanently used. All sites outside F except r are internal on the fixed paths (when they belong to the original path vertex set).

## 2. A matching core even in terminal-end states

In a cubic-end state the graph of unused changing edges has degree one at each ordinary site except the moving end, where it has degree two. All terminals in F are internal in this state and have no unused edge. Delete either of the two unused edges at the moving end. Its other end (the pivot) lies in K, and the remaining unused edges are a matching of K missing exactly that pivot.

In a terminal-end state the only unused edge incident with that terminal is a changing edge to a pivot. Delete this edge. All ordinary sites except its pivot are matched by the remaining unused edges, while the other terminal (if present) is internal. Again this is a matching of K missing just the pivot.

It follows that:

* K has odd order;
* every pivot is missed by a near-perfect matching of K;
* every edge of K is in some such matching: take a state omitting it, and if it is incident with the cubic moving end delete the other unused edge there. The deleted edge at a terminal end is never an edge of K.

Thus the principal's tight-set decomposition extends to K even when a full orbit is a path. Define

    b_K = sum over v in K of (3-deg_K(v)).

The changing subgraph F has degree two or three at ordinary sites and degree one or two at the original terminals it contains. Let b_F count all F sites with exactly one permanently used edge. The fixed edges form disjoint nontrivial paths pairing r and these b_F endpoints, so b_F is odd. If |T|=1 and its F-degree is two, b_K=b_F+2. In every other case b_K=b_F (each degree-one terminal fixed endpoint is exchanged for its boundary incidence at K). Because K excludes r and both original terminals, b_K counts at least the number of actual edges out of K in the capped 3-connected graph; hence b_K is odd and at least three.

## 3. Tight barrier sets and spanning routes in actual shores

Take an inclusion-maximal A subset of K such that K-A has |A|+1 odd components. Such a set exists because K is connected of odd order. Any near-perfect matching proves this odd-component count can never exceed |A|+1. At equality every vertex of A must be matched to a different odd component except the single component containing the missed vertex. In particular no edge of A or to any even component can be used in a near-perfect matching. Edge coverage and connectedness of K force A independent and every component odd. No vertex of A can be a pivot.

The usual maximality argument proves each component W of K-A factor-critical: otherwise for some site x in W, W-x has no perfect matching; by Tutte's theorem there is a subset B within W-x whose odd-component count is at least |B|+2 (parity). Adding B and x to A gives a larger tight set, contradiction.

Write b_A for the total deficit sum(3-deg_K(v)) over A (thus not necessarily just a bivalent count). Define d_W=3|W|-2|E_K(W)|. Since W has no original terminal, this is its actual edge boundary in J+st plus twice the edges internal in J but absent from K. It is odd and at least three. Summing over the |A|+1 odd components gives

    b_K = 3 + 2 b_A + sum_W (d_W-3).                             (1)

In particular if b_K=3 then b_A=0 and every W has d_W=3. For b_K=5 at most one W has d_W>3, and it has d_W=5.

For a nonsingleton W with d_W=3, it is induced and is a cubic three-port shore, with three distinct port vertices. Indeed its actual capped boundary is exactly three, and removing a vertex incident to two external edges would leave a nonempty proper set with fewer than three outgoing edges. W contains no original terminals. The complement is connected in the capped graph (two components would each need at least three outgoing edges). Removing the cap st can leave at most two components, so

    rank(J)-rank(W) = rank(J-W)+3-c(J-W) >= 1.                   (2)

In particular adding an edge between any two nonadjacent ports of W is a legitimate size/rank comparison: all remaining degrees are at least two with at most one bivalent, it has smaller order, and rank at most the least rank (with smaller order tie-break). If W were bipartite all three ports would have the same color by bipartite degree sums. Adding their edge creates only odd cycles, a contradiction. Thus all these nonsingleton three-ports are nonbipartite.

The principal's spanning-route argument also transfers. For an exterior edge between W and A in K, choose a state omitting it. If the moving end were in W, it would be cubic; its two unused neighbors are pivots and hence not in A. Delete one of these unused edges to obtain a near-perfect matching of K missing a vertex of W but using the omitted exterior edge to A. The tight-set equality forbids that. So the moving end is outside W. The path starts outside W and visits every site of W; exactly two of the three boundary edges are used, namely the other two. Their intervening W path is spanning.

There is an additional route not available in the all-cubic proof: if a boundary edge of W is changing to a terminal in T, omit it in that terminal-end state. The moving end is already outside W, so the other two boundary edges again give a spanning W path. Hence a W with three exterior edges in K or changing to original terminals has spanning paths between every pair of ports. Fixed external edges do not have this guarantee.

When b_K=3 and |K|>1, not every W can be a singleton: otherwise K is bipartite between A and W with its three deficient ports all in W, and the preceding edge-addition comparison at K contradicts the minimum. The possible singleton K is deliberately not omitted.

## 4. Classify the smallest boundary b_K=3 by the end-state terminals

For b_K=3 and |K|>1, K itself is induced with three distinct bivalent ports. Actual exterior edges at K are exactly its fixed-path incidences and its changing incidences to T. The prefix from r cannot be paired in the fixed path graph to any moving terminal: in a state ending at that terminal the fixed prefix would then be the entire path and omit the nonempty K. This gives four compressed descriptions.

* **No terminal in T.** The orbit is a cycle, with one fixed prefix at a port x and one fixed link between the other two ports u,v. Compress the link to a virtual uv edge. The orbit is the one in the principal's argument, always using that virtual edge. If uv already belonged to K, it could not be changing since the fixed external link is always used, so the case is impossible.
* **One terminal, F-degree two.** Its two incidences go to the other two ports, and the remaining port has the fixed prefix. More directly, K plus that terminal is a proper physical subgraph of J with precisely two bivalents (the terminal and the prefix port), every other degree three. This contradicts M or R. Thus **b_K>=5** in this entire case, independent of order. The singleton K cannot occur here in a simple graph.
* **One terminal, F-degree one.** Its other edge is fixed. The prefix is at one ordinary port x, the fixed path pairs the terminal with a second port v, and its changing edge reaches the third port u. Compress the whole route between u,v to a distinct virtual edge. In the cubic-end states this edge is used. At either terminal-end state it is unused and the compressed path ends at v. The only allowed move there inserts the virtual edge; all ordinary-end moves are allowed otherwise. A move dropping the virtual edge with compressed end u is impossible in the original fixed-link structure.
* **Two moving terminals.** The prefix uses the one ordinary fixed endpoint, and the two original terminals are paired by the remaining fixed path. Compress the fixed path and the two changing boundary incidences to a distinct virtual edge uv. In cubic-end states the edge is used. At the two terminal-end states it is unused and the compressed path ends at opposite ports. There too allow only insertion of the virtual edge at such an end.

The compressed states in the last two cases must retain the edge **identity**, even if the virtual edge is parallel to an ordinary K edge. Rotating over the unused parallel edge when its opposite end is the predecessor swaps edge labels without changing the vertex order; this is a real change of the physical path. The replay treats this correctly by encoding a path as both its vertex sequence and its used edge sequence. All other moves reverse the suffix and commute with expansion/compression, including a pivot at x (the actual starting site r is outside the prefix). These compression descriptions concern the exact orbit, not arbitrary virtual path closures.

The principal's [apex classification](https://github.com/EvanDashRust/Conjecture-Killers/blob/05a799d338aa376a5c4882eb2ba8226528ebc46a/Research/Erdos64/work/astra63/apex_order.md) establishes that every dyadic-free subcubic three-port of order at most 31 is one of four templates (orders 3,7,15), given by nine recorded labeled histories. We test every port choice x, every Hamilton path starting there, and all the prescribed compressed moves on those histories. Require that the changing physical edge mask equal all edges of K. Results:
 
* zero accepted orbits with no terminal in T (the principal's one-link exclusion);
* zero accepted orbits with one degree-one changing terminal (including both choices of the fixed-link port and allowing parallel virtual edges);
* 21 accepted labeled orbits with two distinct moving terminals; these are real compressed controls, not ambient qualifying minima.

The last line matters: **the small-order exclusion from the cubic minimum cannot be blindly transferred to the two-terminal orbit path.** In a separate random non-dyadic-checked three-port control, same-terminal compressed orbit paths do occur (93 among 3,922 controls), so the zero in the second line is a finite test of the classified templates, not a universal parity theorem.

## 5. The two-terminal orbit has a second actual three-port

In the two-terminal case with b_K=3, K is joined to the exterior by exactly three connectors: one to the prefix site w, one through one original terminal s, and one through t. This statement includes the singleton K possibility, where its three external incidences share the sole K vertex. The fixed s-to-t path contains neither K nor prefix sites. Its length is at least three, since the terminals are nonadjacent and a two-edge fixed link together with a singleton K would make a square; more generally if its length were two, deleting both terminals leaves its sole interior site with two lost incidences, and the rank/order comparison below rules it out.

For clarity the latter reduction can be made directly. If s,t have a common other neighbor v on that length-two link, delete K and both terminals. Outside U=K union {s,t}, the site v loses two incidences and w loses one, with w distinct from v by disjointness of fixed paths. The remaining graph is connected (U has exactly three outgoing edges in the capped graph, and no cap edge remains outside). Its minimum degree is at least one with one leaf v and one bivalent w. Prune v; this consumes one leaf and raises the deficit at its surviving neighbor by at most one. Continue pruning any leaf. A nonempty minimum-degree-two core with total positive deficit at most two remains: before pruning the deficit was three, the first pruning reduces it by at least one, and no isolate can appear with deficit below three. There is a cycle, since the remaining connected graph has degree sum 3n'-3, with n' odd and at least three (the two boundary sites are distinct and a cubic simple completion forbids a one-edge two-site exterior with these exact degree counts; all sites other than v,w are cubic). This is a proper physical witness, contradiction. Alternatively if the third site count is three the required cubic degree at its third vertex is impossible, so the cycle rank is positive at any feasible order. Thus length two is ruled out at M/R.

We now have distinct exterior neighbors a,b of the two terminals along the fixed link, and w on the prefix outside K. Put Q=J-(K union {s,t}). The capped three-edge-cut argument shows Q is connected: cap st lies inside the deleted side. It is a simple dyadic-free subcubic graph with exactly three bivalent ports w,a,b, all other vertices cubic. Thus **J consists of two actual three-ports K and Q, with one connector of length one and two of length two (through the two original terminals)**, where K may be the degenerate singleton with coincident ports. The simple-port case has the distinction of being supplied by an actual rotation orbit, not assumed globally.

If both ordinary three-ports have order at most 31, the same completed classification applies independently to them. The replay tests the nine labeled histories on each side, includes the singleton as an extra K, and tries every prefix-port choice and every bijection of their three connector incidences. All 1,620 tests yield an actual dyadic. For a selected port pair it takes a simple path in K and a simple path in Q and the two genuine connecting routes; orders 4,8,16,32 occur in the controls. This is a literal cycle using two disjoint physical shores. Therefore at least one nonsingleton shore has order at least 33 in any such rotation configuration. In particular if K is a seven-site template, Q has order at least 33 and |J|>=42, while for a fifteen-site K we obtain |J|>=50. A singleton K still requires Q>=33, matching the known subcubic order floor 36.

A more general finite rank/order restriction when K has one of the small classified path menus follows from the comparison at Q itself. Adding a new vertex joined to any two ports creates a candidate with two bivalents; adding an edge between two nonadjacent ports creates a candidate with one. Both have smaller order than J and rank below R (the joined connected shores have rank r(K)+r(Q)+2). They thus require a Q path of respective length D-2 or D-1 for a dyadic D. For each port pair every physical Q path price p must additionally avoid the interval of dyadic sums

    p + c_i+c_j + menu_K(i,j),

where c_i=1 or 2 are the actual connector prices. The exact first possible such even/odd prices are included in the replay. For example for either seven-site K template at least one prefix-to-other port pair has K distance two and connector sum three, so no adjacency and neither q=3 nor q=7 is possible there (the K menu contains all lengths two through six); the required odd Q path has price at least 15. These are necessary exterior prices under the actual finite comparison, not an upper bound on the other shore's order.

## 6. Verification and limits

The native replay reconstructs all nine labeled apex histories from the principal's pinned output, checks compressed paths with virtual edge identity, tests the generalized rotation/matching and maximal tight-set identities on every rooted-path completion through order ten with the indicated zero/one/two bivalent-site budgets, checks the degree-relaxed same-terminal countercontrol, and verifies all 1,620 paired-shore cases and the near-dyadic exterior-price tables. The apex classification itself retains its stated earlier computational premise.

The new matching core and case distinctions avoid silently importing the all-cubic cycle-orbit argument into an actual two-defect minimum. They do not force a small boundary b_K=3, do not treat Hamiltonian or arbitrary higher-degree minima, and supply no uniform ceiling. The unrestricted Erdős #64 remains open; no Lean certification is claimed.
