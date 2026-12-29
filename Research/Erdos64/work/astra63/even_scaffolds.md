# Limits on enforcing an even offset by reattaching whole poles

29 December 2026 UTC. This is a structural reduction for a class of fresh tests on a plain binary tree. It identifies the only possible large comparisons of the stated form. It does not exclude the use of previously unknown pair prices, cycles through three large poles, or comparisons which open just part of a pole.

## 1. The test

Use a full rooted binary tree T of height h with a menu \(A_v\) at each node. Suppose that at each split with children x,y the parent menu is the union of \(2+A_x\) and \(2+A_y\), and that **each branch separately** supplies a dyadic. Suppose also that \(2+A_v\) supplies a dyadic for each v, including the root. In an actual ordinary derivation this last test is automatic for nonroots by the fresh bivalent comparison, and holds for the root when its order plus one is strictly below the one-defect minimum N. It also holds on the [numerical model](fresh_pair_model.md).

Take a finite connected loopless auxiliary graph G. There are bare edges of cost one, forming a simple dyadic-free subgraph of order strictly below N, and marked edges with different labels i in a fixed **antichain of T**. Each marked edge stands for a complete two-terminal menu \(A_i\) applied between its endpoints. The order restriction is on the bare graph including those endpoints. No weight is assigned to a dummy port or to an identification. A marked incidence contributes two to physical degree, as when identifying a bivalent pole with the endpoint. An explicit lead remains a bare edge. Require physical degree at least three except at most one vertex of degree two. Circuits use simple cycles in G, allowing two parallel edges as a circuit, and each price of every used label may be used independently.

Consider these restrictions.

1. Every circuit uses at most two labels.
2. On every circuit with two labels i,j the bare cost is exactly \(2d_T(i,j)\), their original seam cost. Indeed the branches from their lowest common ancestor would close with two units per descent edge.
3. Every circuit with one label has even bare cost at least four.

**Conclusion.** Some one-label circuit already hits a dyadic by a branch power or the two-lead test on an original subtree. More precisely, a whole collection of one-label tests includes either an entire original branch or \(2+A_v\) for an original node v. Consequently these hypotheses cannot force a further even-offset test on a menu passing the indicated elementary ones. If the bare degree comparison fails on a smaller subgraph, that is a separate obstruction; it is not a forced new offset in these tests.

The proof uses [the one-spare unit theorem](spare_unit.md) only on bare subgraphs, [bipartite pairing with one spare](bipartite_pairing.md), and ordinary reduced SPQR decomposition. In particular it does not invoke N on a fresh assembly containing the large poles.

## 2. One block and its inactive directions

It suffices to work in a cyclic block B whose physical degrees satisfy the same degree condition within that block. If G is not itself such a block, choose a leaf block having no exceptional vertex except possibly its articulation to the rest. There are at least two leaf blocks, with pairwise disjoint interiors off their articulations. A single bridge cannot be this chosen leaf block, since its leaf endpoint has physical degree at most two. In a cyclic block even the articulation has physical degree at least two within the block. A purely bare such block is impossible by the comparison through its order. Thus B has a label. A block of just two parallel edges without further edges is already excluded since its sole circuit has one or two labels and too small a bare cost.

Any two edges of a 2-connected block can be put on one circuit. In particular the two-label cost prescription applies to **every pair** in B by hypothesis 1. We use ordinary [reduced SPQR conventions](clean_strands.md#decomposition-and-clean-pieces), now unrooted, retaining real edges as leaves. At a skeleton each incident link has an expansion, a genuine two-terminal graph with private interior admitting independent simple through paths. An edge placed in that expansion lies on a through path since on adjoining the virtual return its graph is a block. A circuit in the skeleton is tested by independently replacing each of its links along it, including at a parallel skeleton.

A link is active if its expansion contains any label. Every inactive expansion is a bare path of one or two edges. Indeed its block chain runs between its two ports, with full interior degrees except possibly a single bivalent. In a nonbridge block the same degree condition holds off its two passage contacts. [The one-spare unit comparison](spare_unit.md) would give two passage lengths differing by one. Extend with identical other choices onto any circuit with this direction and a marked edge elsewhere. Such a circuit can be selected using the common-circuit fact at the skeleton and a passage containing that marked edge. The change by one contradicts either the fixed two-label cost or the even one-label cost. The same argument works for any completely unmarked two-terminal side in this decomposition. A bare path of two edges consumes the sole spare.

A single label in B would itself leave one such unmarked two-terminal side opposite it, so its one-label price shift would be at most two, impossible. Hence B has at least two labels.

## 3. No rigid node

We show that a simple 3-connected skeleton R cannot occur. It has at least one active link. With only one, use the expansion of R with this link omitted. This is a bare 2-connected graph since the deletion of one edge preserves 2-connectivity of R and all inactive links are paths. Its terminals are the ends of the deleted edge and its only possible other bivalent is the spare. Its unit variation again contradicts either kind of price restriction, using any passage through the one active link containing a label.

With at least two active links, there is one label on any passage chosen to use a label in one of them. A second such direction can be used with it in a circuit, so there cannot be two labels on the first passage. Any three active links have no common circuit. By [the three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports) they share a vertex or form a three-edge cut.

* Suppose two of the active links meet at v. Any third active link must be incident to v since \(R-v\) is 2-connected and a path between the other two ends can use any prescribed other edge there. With three active links at v, in the subdivided bare \(R-v\) all paths joining each pair of three different active neighbors have constant lengths by hypothesis 2. This is impossible. Between either pair involving a chosen neighbor one can go through the third, forcing each of two constant lengths to exceed the other.
* With three disjoint active links forming a cut, each of the two shores is 2-connected with three distinct contacts, as in [the three-contact calculation](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). No further active edge can occur inside a shore. Any one can be used on a path between two of these contacts and hence put in a circuit with the corresponding two crossing links. Expand the inactive edges of a shore into their physical bare paths. At most the third contact and a spare can now be bivalent outside the two selected contacts. All paths between those two would have constant lengths by hypothesis 2, contrary to [the fixed-pair step](fixed_two_spare_step.md).

Exactly two active links g,h remain. Fix one passage through each that uses its label.

If they share v, say their other ends are a and b, consider the bare 2-connected \(R-v\) with its remaining links expanded. Every a,b path has constant length. In the [fixed-price observation](bipartite_pairing.md#no-nonbridge-block) take the two disjoint pairs of internal bivalents with a common neighbor in each pair. All these bivalents except possibly one see v by a direct bare edge. Indeed an original site can lose at most its one incidence toward v. If this is subdivided the spare is on that incidence, and if the spare was retained elsewhere all incidences to v are direct. One of the pairs therefore gives a bare square.

Finally suppose g,h disjoint. In the bare W obtained from \(R-\{g,h\}\) with its possible single subdivision, all paths between the ends of g have one parity. This follows by closing them with the fixed passage on g. Moreover every edge of W lies on such a path by 2-connectivity of \(R-h\). Hence W is bipartite. Indeed each 2-connected block met by a path can be traversed between its two chain sites with the outside fixed. A nonbipartite such block would offer both parities, by two disjoint approaches from the sites to an odd cycle, followed by either arc. Every block with an edge occurs since each edge is on a path. Now [bipartite pairing](bipartite_pairing.md) gives two distinct linkage totals between the pairs of ends of g,h. With the two fixed passages these are different costs on the same two labels, a contradiction. This excludes all rigid nodes.

## 4. The remaining tree of distances

Retain the smallest subtree of the reduced SPQR tree connecting all marked real edges, counting those edges as leaves. It has only S (series) and P (parallel) internal nodes. The retained degree of each internal node is the number of its active directions, at least two. Each S has retained degree exactly two, since all its links may be used in one circuit. At each P at most one inactive direction is possible. Indeed two bare paths with lengths in \(\{1,2\}\) cannot have the same length, by simplicity or square exclusion. If different, either can be combined with a fixed marked passage on another direction, contradicting hypotheses 2 or 3. A possible inactive direction at P is called a cap and has length one or two. In particular any P of retained degree two has a cap.

Suppress each retained S, replacing it by an edge in a tree U on the P sites and label leaves. Give this edge weight equal to the total number of bare edges on the two flanks between the active directions of S, one flank possibly empty. A direct incidence of a marked edge at P has weight zero. There are no consecutive S or consecutive P nodes in the reduced decomposition. Consequently every edge between P sites has positive weight. If an S is the whole interior of the retained tree this convention gives just one edge between the labels.

All these weights are at most two, except possibly one weight three using the spare. In fact an interior vertex of either bare flank is bivalent in B, since it is incident just to two bare path directions in S or is internal to one of them. It cannot have a further attachment at another skeleton. Distinct flanks and caps cannot spend the same bare bivalent. In particular weight three and a cap of length two cannot both occur.

Write \(d_U\) for total weight on tree paths. For two leaves i,j we have
\[
                             d_U(i,j)=2d_T(i,j).                \tag{1}
\]
At each intervening P take just the two directions on the path, and at each S both flanks. By the SPQR substitutions this is a circuit with precisely these labels. The same calculation gives a circuit of bare length \(d_U(i,v)+c_v\) for a leaf i and a cap of length \(c_v\) at v. For distinct caps v,w there is a bare cycle of length \(c_v+d_U(v,w)+c_w\). These claims follow also by starting with the two directions at any intervening P (including a cap when available) and extending each side until its specified label or cap. The intervening P nodes choose one through direction on each continuation and S nodes keep all their inactive links. Contacts shared by virtual edges retain their true identifications.

Suppress degree-two internal sites of U and add their successive weights. The resulting tree has positive edge lengths. A zero pendant length with at least three leaves would give equality in a triangle inequality for three different leaf distances, by choosing the other two leaves in different branches at its adjacent internal site. This cannot hold for an antichain of T. With two leaves positivity follows at once from (1).

This reduced weighted tree is exactly the minimal subtree of T containing the labels, with edges doubled in length and degree-two sites suppressed. To recall uniqueness in this setting, every branch vertex is the common median of a triple of leaves. Its distances to this triple follow from their three pair distances. Its distance to any other leaf is the maximum of that leaf's distances to the triple minus the respective median distances, since a path to at least one of the triple goes through the median. Thus every branch vertex is recovered as its vector of leaf distances. Distances between recovered sites are the maximum absolute coordinate differences, by continuing their joining path to a leaf. This determines the tree including all remaining lengths.

## 5. The only long reduced edge

All reduced lengths are even, at least two. The edge containing the lowest common ancestor a of the labels in T has length at least four, since a has two directions toward the labels and is suppressed. Call this the central edge. Distances from a branch point of the reduced tree to any leaf are even.

On each reduced edge consider the positions of degree-two sites of U. Every one carries a cap. By hypothesis 3 its distance to any leaf has the parity of the cap length. Thus a unit cap must be at an odd position on the reduced edge and a two-step cap at an even position. Such a degree-two site is not at an endpoint position, since an incident zero weight toward a leaf would give an inadmissible bare cost one or two on that leaf. Internal zero edges of U are impossible.

There cannot be two successive sites of this kind on the same reduced edge. Two unit caps would have an even positive separation at most three, hence two, making a bare square. A cap of length two consumes the spare, allowing separation at most two to a unit cap, necessarily one by parity, again a square. Two length-two caps are impossible by their spare cost.

Any reduced edge of length at least four therefore has exactly one such cap. Its two segments meet the following exhaustive alternatives.

* The cap has length two. Both segment lengths are even and at most two, so both equal two.
* The cap has length one. Both segment lengths are odd and at most three, with at most one above two. They are one and three in some order.

In both cases the reduced length is four and the spare is used. Hence the central edge is the only edge of length more than two, and all remaining edges have length two. In the original T this means no degree-two vertex other than a was suppressed on the minimal subtree. The selected descendants therefore give a complete set of stopping leaves below a, possibly at different depths. At every intervening node both child directions are represented.

With a two-step central cap the one-label cycle menus at that cap together include
\[
               \bigcup_i \bigl(A_i+2d_T(i,a)+2\bigr)=2+A_a .
\]
With a unit cap use just the labels on the side of the segment of length one. Its distance from that endpoint is one less than the midpoint distance, so the one-label tests at the cap include
\[
                       \bigcup_{i\text{ on that side}}
                                    \bigl(A_i+2d_T(i,a)\bigr),
\]
which is the entire corresponding outgoing branch at a. The stated dyadic in each case is exactly one of the original tests. This proves the conclusion.

## Interpretation

An even-offset test that does more must leave at least one of the three stated restrictions or the whole-pole antichain setting. This is an obstruction to this comparison method, not evidence that the leaf spectra in the numerical examples are physically attainable. In particular the proof does not handle a two-label circuit whose missing total needs a separate argument at a different seam, or any test using partial routes inside one pole.

[Finite checks](check_even_scaffolds.py) and [receipt](check_even_scaffolds.txt) verify the weight, cap and stopping-leaf computations. The graph decomposition and the input theorems remain written arguments.
