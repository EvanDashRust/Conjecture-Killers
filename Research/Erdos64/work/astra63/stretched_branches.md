# A bounded branching test in the bare return core

Let A be the optimal packing in the full embedded setup of [the arbitrary tree theorem](free_failure_tree.md), \(T=A-C\), D the return core of \(X-C\) on T. We use that theorem, [the change test](full_difference_gate.md), and the earlier comparison and geometric inputs. The marks below named D and W are letters for decorations. We write \(\mathcal D\) for the graph D to keep these uses separate. **Bare** in this note means in that original return core, without its hanging components.

## Conclusion

There is a set \(S\subseteq\mathcal D\) of \(o(m)\) sites. Take U to be the union of components of \(\mathcal D-S\) meeting \(T-S\). Thus U misses \(o(m)\) packing sites and its outside boundary **in the original bare core** has order \(o(m)\). We show the following assertions in \(U-T\).

1. A simple path with all internal vertices of degree two in \(\mathcal D\) has at most **17 edges**.
2. Take any subdivision of a finite simple graph J there, with every interior subdivision site of degree two in \(\mathcal D\). All the subdivided edge lengths are multiples of one odd integer greater than one. Then
\[
          |V(J)|\le31\,|\{v:\deg_J(v)\le2\}|.                 \tag{1}
\]
In particular the skeleton J cannot have minimum degree three.
3. For any lengths at least two one can instead require girth at least 15 **in the subdivision**. In that case 255 in (1) suffices.

The graph with neighboring sites deleted can acquire new bivalents. The condition in all three statements uses the degree **before deleting S**, so that every such site has another incidence supplied in the original host. The order conclusions do not require bounded degrees at the vertices of J. We first make a sparse cut and then use a finite propagation calculation.

## Controlling the decorations after a sparse cut

At each bivalent of \(\mathcal D-T\) in the sense just specified choose one missing direction, as follows.

* A direct edge to C gives the letter D.
* A hanging component with successful fold gives W, as in [the physical interpretation](failure_tree.md#opening-tests-without-a-depth-charge).
* In the remaining case choose a failed component F. When its failed blocks are a tree of bridges of depth at most ten, choose the reduced tree of [the state proof](failure_tree.md#a-finite-tree-on-the-bridge-endpoints), still as a subgraph with decorations. It is attached by one edge from the bare bivalent to the root of that tree. Leaves have D and W, unary nodes D or W, binary nodes neither. The root's parent edge is included. No site of the attached tree is in the bare core. The bivalent itself stays unmarked in this choice.

These choices exist by the one-attachment property and the complete star at every site outside C. At an F where this tree description is unavailable mark the base as exceptional for now. In the following take all the original bare edges, and where F was chosen use the additional bridge tree. This extended graph has the marked sites just described. No label or interior of any W has yet been added. W modules with two incidences at a base use the base itself as their spare. They can share that base with the bare path or tree but their open interiors are private.

Here are local rules which we may require throughout \(U-T\) with these chosen trees. Sites of the tree are included for a test if their base belongs to \(U-T\).

* There are no exceptional bases.
* No two different sites marked D are joined by a simple path of length 2, 6 or 14. No two W sites are adjacent. No site has three different W neighbors.
* In a bare cycle of length at most 14, if an approach from outside has to first hit one of a specified set of cycle sites, some such first site must allow **all** F positions on the cycle to be antipodal to it or equal to it. For this statement we take as possible first sites all cycle vertices with an incident **bare** edge outside the cycle. We will only use the rule on cycles having bivalent open strands. Then it suffices to allow every strand end as a possible first site.

We justify one simultaneous S. A witness uses a bounded set of bare sites called its footprint. For an exceptional base take the base. For the second rule take the relevant short path or star in the extended graph, projecting used tree sites to their bases and including those bases. The footprint is connected, and may consist of one site. For the cycle rule take the whole cycle. All footprints are considered away from T.

The maximum number of disjoint witnessing footprints jointly reachable by disjoint paths from different sites of T is \(o(m)\). Here just one path to each selected footprint is required. To prove it one can always retain a fixed fraction with clean approaches. Trim at the last T site and then at the first hit of **any** selected footprint. With K an absolute bound on the number of sites per footprint, at least a \(1/K\) fraction of the footprints receive a hit by endpoint disjointness. Keep one approach per receiving footprint. All interiors now miss all those footprints.

For exceptional bases use [the arbitrary-access theorem](free_failure_tree.md). A D,D violation yields a physical dyadic or an opening at a fixed price on C. Its ends could not coincide. Across disjoint footprints these are disjoint off C. The fixed-price projection costs \(O(|C|)\). For a W,W adjacency or three W neighbors the [spacer and three-branch comparisons](unbounded_group_strands.md#three-elementary-rules) force power openings between actual labels with a connector of at most two edges between the W bases. Equal labels are again impossible. Use the [two-W count](free_failure_tree.md#two-preparatory-facts). For clarity on this use, extend the clean approach in the footprint and its trees to the first hit of the chosen connector. The prefix is private and misses both W interiors. The two prices to the W entries differ from this prefix by at most three. The W-tail calculation there applies unchanged for a diverging main maximum p. For bounded p, a bounded prefix leads to a bounded bare pattern with the two W's. It hits A just at its source, so [the common fold for bounded patterns](bounded_patterns.md#a-common-fold-on-an-arbitrary-bounded-pattern) excludes the opening, with arbitrary sizes of the W's. This last bounded case does not require the two modules to lie in a single failed component.

For a cycle violation take its actual first approach site. Some chosen F site different from it is not antipodal. Use the two cycle arcs to the F site. This gives a private approach to a failed component with positive price difference at most 14, contradicting [the arbitrary-price change test](full_difference_gate.md). In every use the required number is the number of **original footprints**, without a factor depending on the number of vertices in attached bodies.

To pass to one cut, maximize such a linked selection using endpoints anywhere in the footprints. Let R be its set of selected endpoints on the footprint side and B the union of its footprints. Then \(|B|\le K|R|=o(m)\). For every site v in a witnessing footprint disjoint from B, the linkage rank of \(R\cup\{v\}\) to T is \(|R|\), or one more footprint could be added. Hence the union of all these v together with R has rank \(|R|\), by submodularity of linkage rank (or augmentation in the vertex-split network). By Menger a cut of at most \(|R|\) sites separates the whole union from T, allowing terminal deletions. Add B to this cut to give S. No entire violation can survive in \(U-T\). This argument also explains why we do not need bounds on the number of overlaps between *unselected* footprints.

## The finite calculation

Work with rooted trees in which the marks obey the second rule. For a subtree record exactly

* the mask M of depths in \([0,14]\) at which a D occurs,
* whether the root is W,
* whether the root already has two W children.

We do not need to know whether the root has one W child, since only one parent remains to be attached. A W parent is illegal when the child root is W or already has two W children. Shift child masks up by one, dropping depths above 14. Check that depths from opposite children do not sum to 2, 6 or 14, and if the new root has a D check the same condition against depth zero. These are all new paths between D's. Take the union, including zero for a D at the root.

Start with a D,W leaf. Close under adding one D or W over one child and adding an unmarked node over two children. This gives 13 possible states, for the attached trees without any depth restriction. A **strand step** above a current state is either of the following.

1. Add one D or W as parent.
2. Add one unmarked parent with the current tree as one child and any of those 13 trees as the other.

The latter uses a whole failed decoration, not an assumption that its base behaves like a W. Starting with a single unmarked vertex, sixteen successive strand steps still leave one possible state, and seventeen leave none. To test a physical strand ignore any markings at its end vertices and use the other incidences at its bivalent interiors. Thus at most sixteen internal sites are possible. This proves assertion 1, also for longer strands by taking a subpath.

For a set of possible subdivision lengths in \([2,17]\), start once more at an unmarked vertex. From the current list take the union of states obtainable by \(l-1\) strand steps for all allowed l. Combine any two of these states under an unmarked root. Iterate. At iteration j the list includes every possible root state of a full binary tree of height j with edges so subdivided, arbitrary legal decorations at the internal subdivision sites, and original binary tree vertices unmarked. Here height counts **logical** edges. The resulting counts of root states are

| Allowed lengths | After successive iterations |
|---|---|
| 3, 6, 9, 12, 15 | 277, 254, 28, 1, 0 |
| 5, 10, 15 | 118, 4, 0 |
| 7, 14 | 27, 0 |
| 11 or 13 or 17, one fixed length at a time | 7, 0 or 1, 0 or 0 respectively |
| All 2 through 17 | 490, 2653, 4983, 3941, 749, 56, 1, 0 |

The [enumeration](check_stretched_branches.py) has no subsumption pruning. It checks the forbidden-mask expression against literal distances on all \(2^{15}\) inputs. The first four rows cover any common odd divisor using one of its prime factors.

## Lifting the tree calculation

First suppose the common odd divisor condition holds. There is no simple cycle of length at most 14 in the subdivision. Indeed such a cycle uses at least three logical edges, hence can only have lengths \((3,3,3),(3,3,6)\) or \((3,3,3,3)\) in cyclic order up to relabeling. Its first approach must hit an original J vertex since the open edge interiors are bivalent in \(\mathcal D\). The cycle rule permits F only at the antipode of this hit if there is one. Even ignoring that possible site entirely, the remaining positions interior to logical edges cannot all be assigned D,W without W adjacency or a D,D pair at cyclic path length two or six. This is the 2,496-assignment check in the enumeration. Both directions of traversal count. For example in the nine-cycle at least one of each successive pair of interior sites must be D. Two of those D choices have the same offset in their three-edge strand and are six edges apart in one direction.

For either assertion 2 or 3, iteratively delete the vertices of current degree at most two from J in rounds. If any vertex survives five rounds under the odd divisor condition, or eight under the general girth condition, unfold from it a full binary tree of that height. At a site surviving j positive rounds choose two distinct neighbors surviving \(j-1\) rounds, avoiding the preceding site. There are at least three neighbors before excluding that site. This is a tree of nonbacktracking paths. It need not be injective in J.

Replace each edge of the unfolded tree by its physical strand, copying the decorations at each internal position. Ignore all decorations at vertices of J itself. Every simple path in this tree projects to a nonbacktracking walk in the subdivision with its chosen pendant trees. The map is locally injective because the two forward neighbors and the backward neighbor are distinct and the decorations use separate incidences. The target has girth at least fifteen. A nonbacktracking walk of length at most fourteen thus has no repeated site. In particular the D,D exclusions survive the unfolding. W adjacency and the neighbor count survive by local injectivity. This contradicts the finite calculation. It would be incorrect to omit the check for short cycles before making the copies.

The next deleted layer in the peeling process has order at most twice that of the current layer. Each newly eligible site lost at least one neighbor in the current layer, whose sites each had at most two remaining neighbors before deletion. Summing over at most five or eight layers proves (1) and its variant.

For instance, in any such clean subdivision with odd divisor a 3-connected skeleton is impossible. This includes the special case of the [stable expander](stable_expander.md) in which each represented link used really has **bivalent** physical interiors in the original bare core. A general link may be a much larger two-terminal network. Taking a single path in each does not establish that degree condition. The outside boundary of U in the whole physical X may still be large.

## Replay

With Python assertions enabled run

~~~sh
python -B check_stretched_branches.py
python -B check_stretched_branches.py --all-lengths
~~~

[Odd divisors](check_stretched_branches.txt) · [full receipt](check_stretched_all.txt). This is a computer-assisted finite calculation with written graph reductions. The earlier [Lean state proof](FailureTree.lean) concerns the hanging trees only.
