# Keeping a terminal disagreement after one vertex deletion

Here is a probabilistic lemma about **ordinary connectivity**, used on the graph of intersections of fundamental paths. Let F be a finite undirected simple graph, and mark any set L of terminals. There is a distribution on subsets U of its vertices with the following simultaneous guarantee.

For **every** vertex c and **every** assignment of bits to L, if two terminals of different bits are connected in \(F-c\), then with probability at least \(1/64\), c is absent from U and two terminals of different bits are connected in \(F[U]\). The pair can change. The distribution knows L but neither c nor the bits.

## First take two forests

In each connected component with a terminal choose one as root r. Use two rooted spanning trees such that

* the two r-to-v tree paths meet only at sites separating r from v, apart from the endpoints,
* in one of the trees, for each c every component of \(F-c\) in this original component **not containing r** remains connected after deleting c from the tree.

For the second clause when \(c=r\) take all its components. To construct the trees, work block by block from the root, taking bridges in both trees. Within a 2-connected block call its entry s, the root or the joint nearest the root. Order the vertices from s to a neighbor t, each other vertex having an earlier and a later neighbor. Indeed start with the long arc of a cycle through st. Add paths between two existing vertices with new internal vertices, inserting their interiors in path order just after their earlier endpoint. Until done each outside component has two different old neighbors, giving such a path. The first tree chooses an earlier parent for each vertex other than s, using st at t. The second chooses a later parent at each internal vertex and st at t. These give internally disjoint approaches since one stays below the vertex in the order, the other above until the last edge to s. In the second tree s has degree one in this block. The block-cut tree therefore gives both claims. A joint c below the root has one component away from r per child block, and inside each such block the second tree remains connected on deletion of its entry.

Consequently if a component away from r contains differing terminals after a deletion then the second tree still witnesses this. For the component containing r choose a terminal differing from r, and one of its two tree paths avoids the deletion. The same reasoning with no deletion applies to unaffected components. Take the two spanning forests, choosing arbitrary trees in unmarked components, and pick one forest by a fair coin. It suffices to get probability \(1/32\) conditional on a tree witness.

## A random partition in the forest

Use the chosen tree in each component. Prune from consideration the parts having no terminal descendants, with a vertex counted as its own descendant. Give the pruned vertices singleton parts. In what remains call terminals and vertices with at least two children **marked nodes**. The tree is made of these nodes and chains of intermediate unmarked unary vertices. The root of a nonempty remaining tree is a terminal.

At each marked nonterminal independently choose one child direction uniformly. Join the whole chain along it, including its next marked node, into a single part with the current node. Terminals make no choice. The resulting parts are downward paths to terminals. For each unchosen chain put its strict interior in a separate part if nonempty. Keep every part independently with probability \(5/6\).

Suppose in one tree component after removing c there are different terminal bits. Root the component by the old direction, and choose a deepest vertex v having both bits below it there. All nonempty terminal sets in its separate surviving child directions are monochromatic. If v is a terminal use it and a direction with the opposite bit. Otherwise choose two directions with differing bits. In either case v is a marked node in the original pruned tree.

Follow each selected direction to the next marked node, then follow the random choices to a terminal. With probability at least \(1/2\) these routes avoid c **and no part used by the routes, including at v, contains c**. Here are all the possible conflicts.

* With c in a selected direction, there is a terminal in that direction accessible without c. On the way toward c there is therefore a terminal at which to stop or a first branching node before c with another terminal direction. At that node the chance to avoid the c direction is at least half. The part of v cannot run down to c separately along this same direction, since below the first selected chain all forward choices agree.
* With c in an unselected descendant direction, the only danger is the choice at v itself. It has either no choice to make or at least two options. If c is an ancestor of v, the connection into v from the preceding marked node must have been chosen for the two to share a part. This again has probability at most half. Unchosen chain interiors are separate, which matters even for a unary c immediately above v.
* No other c can lie in one of the used parts. In particular the parts do not branch.

Only one type of conflict can arise. Each selected direction uses at most the part at v, one intermediate chain interior and one further part leading to its terminal. Altogether the routes need at most five parts. Keeping these and omitting the distinct part of c has probability at least \((5/6)^5/6>1/16\). This proves the bound, including the initial tree choice. If the differing terminals occur in a different original component from c the omission is independent.

For clarity, if also requiring separation of an arbitrary ordered pair, mix this distribution equally with independent fair vertex retention. Then the connectivity claim holds at \(1/128\) and the ordered-pair claim at \(1/8\). In the application the extra experiment can be omitted, as explained in [signed avoidance](signed_single_avoidance.md).

## Checks

Run `python -B terminal_disagreement_check.py` with assertions. [Script](terminal_disagreement_check.py), [receipt](terminal_disagreement_check.txt). It verifies the two forest properties directly for every connected simple labeled graph on two through six sites, with vertex zero as root. Separately it enumerates all rooted tree shapes up to nine sites, every terminal marking containing the root, all deletions and all terminal colorings modulo interchange, and checks the probability over the favorite choices of having **some** differing pair with a path meeting at most five parts and avoiding the deletion's part. The least probability in this last check is one half, attained already on four sites. These finite checks support individual steps. Both written proofs received a separate reading. Neither is a Lean replay.
