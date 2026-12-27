# Two prescribed stars can defeat every even unit series

Use the [path-series transfer](path_series.md) and the [local turn prescriptions](localized_turns.md). A normal partition uses every edge exactly once in simple paths and has one endpoint at each odd-degree site, none elsewhere. The weight series is
\[
       f=TJ(z^2),\qquad T=z+z^2+z^4+\cdots,\qquad J(0)=1
\]
in characteristic two. Write \(K(z^2)=1/J(z^2)\). Every singleton and every two-edge path has weight one. In the closed cycle test the selected lengths are precisely powers, and the free root pair weights are
\[
                   h=1+z^{-1}+\frac{1+T}{z}K(z^2).              \tag{1}
\]

At a cubic site the prescription will consist of an indicated two-edge path through that site, together with its third edge as a singleton. Use actual physical edges throughout. Two adjacent prescribed stars use the shared edge as one common singleton. At two nonadjacent sites below, all nine choices of the two star groupings are compatible as edge sets.

## The obstruction

There are finite simple dyadic-free graphs with all degrees one and three, with adjacent distinguished sites v,w or with v,w arbitrarily far apart, having the following properties simultaneously.

* The girth can be arbitrarily large. Every site within any required radius of the entire cyclic core is cubic. After stripping the pendant trees and suppressing the degree-two sites of the resulting core one obtains a **simple cubic 3-connected graph**. All three incidences at each distinguished site are unchanged in this core.
* Each of the three possible **turns** at each of v,w occurs on a simple cycle of length \(D+1\), for D a power of two at least four. In the distant case, even after forbidding any one incidence at either v or w, the available simple v,w paths include a power, a power minus one, and a power minus two. These three tests are separate.
* Every grouping at either site individually occurs in an odd number of normal partitions for the alphabet \(1,2,3,5,9,\ldots\). Every single edge individually occurs as a singleton in an odd number of power-length partitions.
* Nevertheless at the two sites together the completion sum of the prescribed stars is identically **zero as a polynomial in all the coefficients of J**. This holds for every compatible pair of groupings. It is a parity statement and does not exclude a positive even number of completions.

The extra leaves are essential to the scope. The suppressed physical links are allowed to have degree losses before the pendant trees are restored. They are not being offered as full two-pole donors in a least counterexample. This is a control against a proof by the joint odd count from local prescriptions and a 3-connected topological frame alone.

## One nonvanishing cost family in the residual graph

Take a power \(p=2^j\ge256\). Use the following prices, once each,
\[
             \Lambda_p=\{2p-1,2p\}
                      \cup\{2p-2^i:1\le i\le j\}.
\]
Then \(\sum_{l\in\Lambda_p}h_l=1\) identically. Indeed writing \(K(z^2)=\sum k_i z^{2i}\), \(k_0=1\), the even prices give \(k_p+\sum_{a=0}^{j-1} k_{p-2^a}\) and the odd price gives this same sum plus one by (1). The compensation uses all scales down to half the largest price, without a truncation of the permitted series.

Realize these prices between roots a,c by two disjoint copies of the same full binary tree with \(j+2\) leaves. Give each tree edge length three. Match corresponding leaves by new private paths. For a price l at leaf depth d measured in physical steps put \(l-2d\) edges on that connecting path. Every d is at most \(3(j+1)\), so these lengths exceed two. The terminal prices are exactly \(\Lambda_p\). At the first split each side of the split meets the rest only at the two corresponding split sites. A simple passage chooses one side, and recursion gives exactly one listed route.

Every simple cycle here uses two different listed prices l,r from the two sides of some split, at common physical depth b. Its length is \(l+r-4b\) by the same recursion. Since the smallest two prices are p and \(3p/2\), every such length lies strictly between \(2p\) and \(4p\). In fact \(4b\le12(j+1)<p/2\). The two roots have degree two.

Join v to a and c to w, each by one edge, giving the first channel A. Its price set is \(2+\Lambda_p\), with minimum \(p+2\) and maximum \(2p+2\). No other channel uses its interior.

## Additional channels

A useful component has three sockets and two other vertices, called the twins. Use all six edges of the complete bipartite graph between the two classes, giving each edge physical length b by private subdivisions. Its cycles have length \(4b\). Between two sockets its prices are \(2b,4b\). The involution exchanging the twins and their corresponding subdivided paths fixes each socket. A passage between sockets changes under it, since it takes a different first inward path. This remains true if it visits the third socket.

Use such a component in a channel from v to w, joining the two designated sockets by outside leads to v and w of lengths 12 and 13, respectively. Reserve the third socket for the later topological completion. For a power \(D\ge16p\) set \(b=(D-p-26)/2\). The total channel menu is
\[
                   D-p-1,\qquad 2D-2p-27 .                      \tag{2}
\]
Its internal cycles have length \(2D-2p-52\), strictly between D and \(2D\). Use \(D=16p\) for channel B, and in the distant case \(E=16D\) in place of D for channel C. In the adjacent case use the single edge vw as channel C. These three channels are in parallel, with private interiors.

Here are the crossing cycle checks before any further insertions.

* The first price of B with any A choice lies in \([D+1,D+p+1]\), and the second with any A lies in \((D,2D)\). This also holds for the expanded C after changing the letter D to E.
* For expanded C, the first C price with either B price lies in \((E,2E)\), the second in \((2E,4E)\), by (2).
* With C a single edge, its sums with B lie in \((D/2,D)\) and \((D,2D)\), respectively. Its sums with A are \(3+\Lambda_p\). They miss powers since the only possible one is \(2p\) and \(2p-3\) is not listed.

The A,B turn already occurs on a cycle \(D+1\), using the minimum of each menu. The A,C turn likewise occurs on a cycle of length \(E+1\) for expanded C, or \(2p+1\) using the A price \(2p\) for the adjacent case.

## Providing the remaining incidences and shifts

For an expanded channel reserve four edges on its two leads. Measured from the corresponding outer end, use positions 3 to 4 and 8 to 9 on either lead. Each reserved edge may receive an extra path of length \(\Delta+1\) between its ends, adding the optional shift \(\Delta\) to its through menu. Retain the original edge. Every cycle using the new path is either its own length-\(\Delta+2\) circuit with the old edge, or a crossing circuit of that channel with this shift. The two ends were ordinary consecutive interior sites on a lead. The same assertion holds successively with all earlier choices retained. All shifts are positive.

For expanded C first use a new power P greater than eight times the entire present edge count. Let \(b_1=D-p-1,\ c_1=E-p-1\) be the first B,C prices. On C use
\[
                        \Delta=P+1-b_1-c_1 .
\]
Its local cycle lies in \((P/2,P)\). The shifted first C price with \(b_1\) gives \(P+1\), and with either B price exceeds P. With A it lies strictly between \(P/2\) and P since \(\max A<b_1-1\). The shifted second C price itself exceeds P since the increment between the two C prices is \(E-p-26>b_1\). All shifted sums are below \(2P\).

For each \(i=0,1,2\), separately on B and on expanded C in the distant case, use one further shift to make a price \(P-i\). At each step choose a fresh power P greater than eight times the new current edge count *before* making the insertion. Subtract the original minimum of the channel from \(P-i\) to define the shift. Each new local cycle lies in \((P/2,P)\). Every shifted crossing sum lies strictly between P and \(2P\) since the minimum price of either other channel exceeds two. In the adjacent case make just the \(i=0\) insertion on B, where the other channel of cost one suffices. Its shifted minimum with vw gives the remaining required turn on a \(P+1\) cycle. None of the insertions reduces girth.

Thus, before the topological completion, every simple cycle has been tested, and both distinguished stars have the asserted turns. In the distant case the three displayed shifts can be chosen in either B or C. Since the two channels have distinct first and last incidences, either allows avoidance of an incidence prescribed at one end if the other channel uses it. This does not claim to avoid two prescribed incidences in different channels simultaneously.

## A simple 3-connected core, with arbitrary protection radius

Call the graph obtained so far A₀. All its degrees are two or three. It is 2-connected. Every site lies on a v,w path, and at least one of the three channels remains intact after a deletion away from v,w. This proves the one-deletion test, including deletion of v or w.

Let Y consist of its bivalents. The subgraph on the trivalent sites is a forest. In the A channel only the two root edges at v,w can join trivalent sites, since all tree edges have length three and the leaf joins are longer. In the other channels the only such edges, besides the possible direct vw, are the reserved edges that received new paths. Each bivalent is adjacent to at most one trivalent site. This follows from the separations of at least three on the leads between consecutive reserved pairs and from either outer end or the designated socket, and from the lengths of the tree edges, arms and inserted paths. There are at least three bivalents.

Take a new ring on \(|Y|\) sites in any order. Join its sites bijectively to Y by single edges. The result is simple, cubic and 3-connected.

* On removing two old sites, each remaining component in the old graph has a surviving site of Y. Otherwise its k trivalent sites induce a tree with \(k+2\) boundary edges. These have distinct outside ends: a bivalent meets at most one trivalent site and another trivalent site meeting two would form a cycle in the trivalent forest. Two deletions cannot account for all the boundary.
* On removing one old and one ring site, both sides remain connected, with at least one joining edge.
* On removing two ring sites every surviving ring site has a link to the intact old graph.

The same proof with fewer deletions is immediate. This ring graph is only an intermediate topology. Its cycles have not been claimed to be physically safe.

Replace each ring vertex by the two-twin, three-socket graph used above, one of its three exterior incidences at each socket. Before subdivision these replacements preserve simplicity, cubicity and 3-connectivity. Indeed the socket graph capped by a cubic site is the complete bipartite graph with parts of size three. For one replacement, with no deletion inside, contract the connected replacement for the connectivity test. With one deletion inside and at most one outside, the replacement stays connected, as does the old graph minus the replaced site and that outside deletion. At least one of the three joining edges survives. With two inside, every remaining part of the replacement meets a surviving socket by connectivity of the capped graph after the two deletions. The exterior is connected. Apply this successively to the original ring sites.

Choose a power M larger than the number of edges of A₀ together with all the ring and joining edges. In every new replacement give all six internal edges length \(3M\), with distinct subdivision sites. A simple cycle wholly inside a replacement has length \(12M\). Every other cycle that visits a replacement uses exactly two of its joining edges and an internal passage of price \(6M\) or \(12M\). The cut has three edges and an even positive number must be used. Thus each such cycle has length
\[
                        3aM+b,\qquad a\ge1,\quad 0\le b<M.
\]
It cannot be a power: the coefficient at \(b=0\) is divisible by three, and at positive b the length is greater than M but not divisible by M. These visits cannot shorten the previous v,w distance or decrease the previous girth. This checks **all** circuits, not just ones traversing a whole original channel. The remaining cycles are those of A₀.

Only the newly inserted subdivision sites still have degree two. Attach a full finite binary tree to each by one edge, using new private sites and height larger than any prescribed radius. This creates no cycle and gives degrees one and three. Its only leaves are at the far ends. Pruning these trees and suppressing the remaining bivalents gives the simple cubic 3-connected core just proved. No such pruning or suppression is used in a price test.

## Why no invariant series recovers the paired prescription

Delete the edges of the two stars, ignoring v and w as isolates. The only even sites of positive degree are their former neighbors other than v,w. These roots are distinct, and each lost only one edge. Every prescribed star grouping consumes exactly one path end at each of these roots. The remaining normal completion is therefore the [root-path sum](path_series.md) with weights (1) on the residual graph. The designated paths had weights one. No residual dyadic cycle is available.

All terms using any of the replaced ring sites cancel. Take the first used replacement in a fixed order. Every path using it must enter and leave via different joining edges because all roots are exterior. At most one visit is possible among the entire family since there are only three joining edges and the family is edge-disjoint. Switch its interior by exchanging the twins, keeping the sockets fixed. The path remains simple with exactly its former price. The switch is a fixed-point-free involution: the first inward path changes and the two exterior ends of the route distinguish its directions. Pendant trees cannot appear on any root path. It is not necessary to demand an automorphism of different pendant trees on paired subdivided links.

After those cancellations only routes in A₀ remain. Deleting v,w leaves its different channels separate. On B and on expanded C a route between their two roots must use the socket graph. The same twin switch cancels it for **all** choices on the optional lead detours, whose costs stay fixed in that switch. What remains is the empty choice and a single root path from a to c in A. Each listed price occurs once. The total is identically
\[
                              1+\sum_{l\in\Lambda_p}h_l=0 .
\]
All operations preceding this evaluation used the actual single, double and near-power channels, and every actual original cycle was checked in the construction. The [local prescriptions](localized_turns.md) apply to each star alone. In particular the failure is one of simultaneous parity even after keeping every term of the invariant series. No claim is made about the number of ordinary completions over the integers.

The remaining way for this strategy to use the true minimum is through the absence of the remote leaves, or through additional comparison tests affecting the interiors of the pieces. Choosing a larger finite radius of cubic degrees at the marked stars is insufficient.

## Controls

The [checker](check_two_stars.py) and [receipt](check_two_stars.txt) use exact integer lengths on the suppressed chains. They enumerate the first-channel prices and circuits, test every allowed lead choice and all crossing sums, check compensation coefficients, and verify the topological deletion conditions. The large ring prices and arbitrary depth of the pendant trees are handled by the written proof and local switching checks. Run with Python 3 and assertions enabled.
