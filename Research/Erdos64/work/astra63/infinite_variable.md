# Infinite blocks seen from large successful attachments

Use the reached logical law with finite groups in [the priority construction](priority_separator.md#the-diagonal-law-on-this-base), including the [variable-patch test](variable_patch_cut.md) in the reference preparations. A site of the enlarged graph J is tagged when it has an original reference success of infinite maximum, possibly down a bounded failed part. The tag means the diverging-price bit in the finite transfers, not an arm of infinite price in a path. Sites of the base are the roots used for mass transport.

**Conclusion.** On any connected component event with a tag, every infinite 2-connected block B has the following properties almost surely.

1. B is bare. Every finite 2-connected subgraph of B has some pair of distinct sites for which all its simple passages have equal length.
2. Every cycle of B of length \(2l\) is contained in a **finite** exact two-terminal subgraph of B of common passage length l. It has all B incidences at its internal sites. Such pieces exist for arbitrarily large l.
3. For every prescribed site x of B there is a finite 2-connected subgraph containing every B neighbor of x and offering two different passage lengths from x to **every** other site of this subgraph. A finite list of prescribed sites can be handled in one such subgraph.

The last assertion is compatible with the first. The pair left exact can move farther away as the subgraph grows.

## Projecting the tags

For an infinite block B assign to it all sites of B at which there is a path to a tag meeting B only at that site, with a zero-length path allowed. This set is nonempty on the stated event. Distinct assigned sites have disjoint paths to their respective tags: components off a block cannot attach to the block twice. Two attachments would add an ear to a maximal block.

The assignment is infinite almost surely for each such B. Indeed each infinite block lies entirely in the base, since every appended group is finite and attaches only at its base. If an infinite block has finitely many assigned sites, each of its vertices sends one unit split among these sites. The expected number of infinite-block memberships at a base vertex is at most its expected base degree, which is finite. Send one unit per qualifying membership. Each recipient receives infinite mass, contrary to mass transport. A nonempty invariant set of such recipients is visible with positive probability at the base root on a positive occurrence event, by transporting from a bounded neighborhood. This accounts also for tags in the added groups.

Any finite 2-connected subgraph with all pairs variable can be enlarged, still 2-connected inside B, to contain two assigned sites. All pairs in the enlargement are still variable. Indeed by Menger the two sites of any pair link disjointly to different sites of the original subgraph, stopping at first hits. The same exterior links work with two different passages. The needed finite enlargement exists since any finite vertex and edge list in a locally finite 2-connected graph lies in a finite 2-connected subgraph, by successive fans. For clarity, two disjoint links from a new vertex to a finite 2-connected set can be found in a finite union of paths. Take one path, then a bypass avoiding each possible single separator on it. Finite Menger supplies the fan.

The two paths to the tags and this enlargement would now contradict the variable-patch test. All data are present on a finite witness, including their finite connector lengths and the two distinct reference joints. On a positive probability event bound the witness order and the sizes of the inspected groups first. The diagonal includes the corresponding fixed test, and both tags exceed its threshold. This proves assertion 1. A nonbare slot is impossible because it lies on a finite cycle, and on a cycle every pair can use the arc containing the slot with either of two prices.

## An exact piece enclosing a cycle

First recall a deterministic fact. A finite 2-connected graph L with some exact terminal pair has a parallel decomposition at those poles, with each branch a series of edges and smaller exact parallel parts. This follows by the [crossing argument](exact_line.md#parallel-parts-and-the-unused-branch). Two internally disjoint equal-price alternatives cannot have their open interiors joined away from their terminals, since two crossed passages would have larger total. Constant length passes to each child by substitution. No binary bound or decorations are needed here.

Take any simple cycle C in L. Some parallel constituent contains C with its two poles on C, and C consists of passages through two different alternatives there. Indeed a cycle in a series stays in one factor. At a parallel part, stay within a single alternative when possible and otherwise use the two-pole crossing. Thus C has even length \(2l\), and the selected constituent has through length l. Its internal sites have all their L incidences inside the constituent. Each one lies on a through route, so is at distance at most l from the first pole.

Now exhaust B by increasing finite 2-connected subgraphs containing the chosen C. Each admits an exact terminal pair by assertion 1, with no requirement that these pairs be consistent. For the selected constituent at C, choose a subsequence with the same two poles p,q on C. There are finitely many choices. Let H consist of p,q and all components of \(B-\{p,q\}\) meeting the interior sites of C, with all their edges to the poles. Every such site of H lies within l of p. Indeed its fixed path to an internal C site avoiding p,q eventually occurs within an exhaustion member, and cannot leave the selected constituent there. Thus H is finite by local finiteness. Omit any edge pq when defining H. It is not needed in the constituent, since a path through the constituent has length l at least two.

All edges of H apart from a possible pole edge are now seen in one exhaustion member. Each lies on a constituent passage, which must stay in H since its internal sites are connected without p,q. All H passages have length l by inclusion in that constituent. This proves assertion 2. The lengths are unbounded: B has vertices arbitrarily far apart and any two lie on a common simple cycle.

## A specified site can be made variable against every other one

First take a finite 2-connected subgraph \(L_0\) containing x and all its incident edges in B. In any finite 2-connected enlargement L inside B, an exact partner of x must be in \(L_0\). Otherwise all neighbors of x stay connected in \(L_0-x\) while avoiding that partner. This contradicts the parallel decomposition of L at x and its partner. Here x cannot be adjacent to an exact partner, since a cycle through that edge gives a second, longer passage.

For each of the finitely many other sites of \(L_0\) choose two simple paths from x in B with different lengths. This is possible since each site of B is on a simple path between the pair, by a two-fan, and B is infinite and locally finite. Enlarge \(L_0\) inside B to contain all the chosen paths. No exact partner remains. The property persists under further 2-connected enlargement by the same neighbor argument. Take all the required enlargements for a finite list and enclose them together. This proves assertion 3.

## Precise remaining obstruction

Apply [the uniform exact bound](exact_two_sites.md) to a long H if every internal B-bivalent there can be decorated by a private D, W or V with a valid common fold. This is impossible. In particular a claimed completion must justify **all** incidences used from outside B, including ones going to a high site deleted only when forming the rooted law. The common fold on just the earlier reference labels does not automatically do this. Nor does the argument yet apply when no large success is visible, or when every block in the component is finite.

## Finite consistency test

Run `python -B check_infinite_variable.py` for [the check](check_infinite_variable.py) and [receipt](check_infinite_variable.txt). The test includes every labelled simple 2-connected graph of orders three through six and fourteen larger nested examples. It reconstructs possible exact pairs and enclosures by direct enumeration of paths and cycles. The three-outlet calculation checks the distinct last hits used in the later-root argument. These finite tests neither construct the limiting law nor certify an unrestricted order.
