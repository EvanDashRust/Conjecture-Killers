# Projecting the incidence core through further deletions

30 December 2026 UTC. This is the deletion and ancestry step for [the surviving core](healthy_core.md). It uses old physical classes, including every actual site of a surviving class. It does not lift arbitrary abstract circuits to physical cycles.

## Short classes under deletion

Use the [short-class decomposition](polynomial_band.md#1-the-incidence-graph) at fixed \(L,K\), where \(4\le L\), \(K\ge2L\), with no cycle of length in \([L,K]\). As in that argument every nonsingleton class has circumference below L, any two different classes meet in at most one site, and each simple path inside a class has length at most \(P=L^2\). The same facts hold in induced subgraphs. In fact an entire class of an induced subgraph is contained in one old class, since any witnessing short cycle is still present in the old graph.

Take nested cuts \(H\subseteq H'\), write \(X=G-H\) and \(X'=G-H'\), and let I and \(I'\) be the corresponding incidence 2-cores of X and \(X'\). Centers of bare edges are included. Let F and \(F'\) denote the unions of the **entire physical classes** at centers in those cores, not just the port sets. Then
\[
                                F'\subseteq F.                     \tag{1}
\]
Every center in \(I'\) projects to a center of I. More precisely, each cyclically nonbacktracking closed walk in \(I'\) projects to a cyclically nonbacktracking closed walk in I, retaining every visited center's ancestor and using no port of \(H'\). A cyclically nonbacktracking walk is a nonempty walk with no immediate reversal, including at the closing seam.

To prove this, take any old class A. All the new classes whose edges are in A are exactly the edge blocks of \(A-H'\), bridges included. Indeed each cycle remaining there has length below L. In a nonbridge block any two edges lie on a common cycle, whereas an edge outside A can share no short cycle with one in A. Consequently the incidence structure of new classes within A is a forest, even if one takes all their sites as real nodes including those used to connect to external classes.

Along the closed walk contract each maximal cyclic run of centers with common ancestor A to A, keeping its actual entry and exit ports. At least two ancestors occur because a forest has no cyclically nonbacktracking closed walk. In any one run the two ports are distinct, since its segment in the forest of A is nonbacktracking and hence a simple path. The retained ports each belong to the two different neighboring ancestor classes, so the resulting walk is indeed in the old incidence graph. At each visited node the walk uses two different incident edges, so the subgraph of used edges has minimum degree at least two. Thus the projected walk is in I. Every retained port was in \(X'\).

Finally every edge in a finite graph of minimum degree two lies on a cyclically nonbacktracking closed walk. A nonbridge lies on a cycle. For a bridge, each side after deletion contains a cycle, since at most the bridge end on that side can have degree below two and it has at least one neighbor. On each side take a shortest approach from its bridge end to a cycle, go around the cycle and return. Connect the two excursions by traversing the bridge in opposite directions. This proves the assertion for bridges as well. Every center of \(I'\) can therefore be tested by such a walk, proving (1) without assuming that all centers lie on cycles.

## Protecting directions after edge losses

Let Q denote I suppressed at its degree-two runs, apart from whole cycle components. A Q edge represents an incidence path between branch nodes, allowed to return to its first branch. It always contains an actual port, possibly an endpoint. In particular a direct incidence has its physical port, and a zero-price identification of two class centers has its common degree-two port.

Fix any collection \(\mathcal D\) of Q edges. Add to \(H'\) one actual port per edge in \(\mathcal D\), chosen anywhere on its represented path, and one actual port on each separately retained cycle component of I. No further control on \(H'\) is needed. Then **no projected walk uses any incidence edge of any of these paths or cycles**. Otherwise it would run through the entire string or around the entire cycle, since all internal nodes have degree two in I and the projected walk never reverses. This would visit a deleted port.

Here is the application to the graph J obtained in [bounded resuppression](healthy_core.md#edge-volume-and-bounded-resuppression). Take \(\mathcal D\) to include all original Q edges dropped in forming J, and optionally all original Q edges on a specified family of J edges. Each J edge adds at most ten Q edges to this charge. Mark as exceptional each original branch center of Q incident to an edge in \(\mathcal D\). There are at most \(2|\mathcal D|\) such centers. Then any ancestor A of a center of \(I'\) is one of the following.

* It is an original degree-two center on an undropped Q edge that belongs to a nonspecified edge of J. This uses the assertion about avoiding whole strings.
* It is an exceptional branch center.
* It is a branch center still present in J with **all its old I ports** retained on J directions before expansion. Indeed every old incident Q edge survives. The branch center still has its original degree at least three so was not resuppressed. If no exceptional centers are to be charged at a specified J edge, one can omit those extra edges from the exception test, retaining only the losses in forming J.

The last statement concerns ports in the earlier graph, at the stage of the test. It does not assert that the deeper walk uses every such port. The proof prevents a class from surviving only through a chain for which an earlier incidence direction was assumed but subsequently lost.

## Paying a root for one original group

Fix, in advance, for each original nonsingleton G class B a rooted elimination tree of height at most \(P+1\). A depth-first search tree of B works because every undirected edge has comparable ends. Indeed, a completed child search cannot leave a neighbor unvisited, and every root-to-site path has at most P edges. The minimum-depth site in a connected subgraph of B is unique and is an ancestor of every site in that subgraph. Indeed a path from a minimum-depth site cannot first leave its descendants through an edge to an incomparable vertex. It would have to visit a proper ancestor at that departure.

At a stage with cut H group the nonsingleton X classes by \((B,U)\), where B is the original G class and U the connected component of \(B-H\) containing the X class. For every group charged at that stage, put its unique minimum-depth site into the next cut. This costs at most one physical site per group even if the group contains many different core classes. Use the same original tree at every stage.

Suppose every nonsingleton ancestor that can survive the direction test has its group charged. In detail, it suffices to charge nonsingleton exceptional branch centers and all other nonsingleton classes in the first and third cases above, except where a whole Q string is instead hit as described there. A nonsingleton **core** class surviving at a deeper stage has a nonsingleton core ancestor at **each** earlier stage by the projection proving (1). Pick one of its physical edges and let B be that edge's original class. The successive components of \(B-H\) containing the edge are nested, and the minimum depth strictly increases after each charge, since the unique previous minimum was deleted. Such a surviving nonsingleton core class is therefore impossible after \(P+1\) such stages. All surviving core classes must then be bare, and they stay bare at every deeper stage by the same projection.

This is a conditional accounting statement. It does not infer a charge from the presence of a marked or pendant arm. The separate class tests provide the charges. Neither a degree bound nor the number of descendants of a deleted site appears in the depth cost.

[Finite controls](check_core_ancestry.py) and [receipt](check_core_ancestry.txt) check ancestry under deletion, switch of a whole core cycle to a forest after a port hit, and projection through a live bridge. They do not verify every case of the argument.
