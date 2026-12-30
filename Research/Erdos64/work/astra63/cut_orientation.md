# What survives a cut at unbounded logical degree

30 December 2026 UTC. This uses only the strict comparison and full internal degree in the real logical opening. No price, density, growth or degree assumption is needed. It applies to the true return core after arbitrary deletions of sites, but does not restore any omitted slot on an actual circuit.

Let G be the simple logical graph of one rigid opening below the [one-defect minimum](terminal_comparison.md). Give bare and nonbare edges the same status in this note. The original missing marker ends, or more generally all originally incomplete stars, are included in a cut S. Let U be an induced subgraph of \(G-S\) such that every component off U in \(G-S\) has at most one neighbor in U. For example, take [the return core](r2.md#the-return-core-and-a-separator-lemma) on a specified terminal set, including singleton terminals.

Write \(\ell(x)\) for the number of original neighbors of \(x\in U\) not in U. Then there is a set \(Z\subset U\) with
\[
                         |Z|\le 2|S|
\]
and an acyclic orientation of U such that
\[
                d_U^+(x)+\ell(x)\le2\qquad (x\in U-Z).        \tag{1}
\]
In fact one orientation works at every cut simultaneously, changing only Z. The outdegree counts even edges going into Z when oriented that way.

Indeed G is 2-degenerate. Any subgraph of minimum degree three would give a physical subgraph of minimum degree three by fully restoring all its slots, forbidden at the strict comparison order. Use an ordering with at most two later neighbors at each site and orient edges from earlier to later. Group each site x of U with all components off U attached at x. These groups are disjoint. Put x into Z if any member of its group receives an oriented edge from S. There are at most two outgoing edges per site of S, which gives the bound.

In every other group, x is earliest. Otherwise the earliest site lies in a hanging component. Its only possible neighbors are in this group or S. Every one is later since no incoming edge from S was present, contradicting its degree at least three and outdegree at most two. At x all edges to hanging components and S therefore point outward. This gives (1).

### Consequences

* Except at \(2|S|\) joints at most two original incidences are missing. In particular every site of original degree at least five outside Z still has degree at least three in U. This differs from an estimate on the cardinality of the outside neighborhood, which could be much larger.
* The vertices of \(U-Z\) with positive loss induce a forest. Every vertex of this induced graph has at most one outgoing edge, and every undirected cycle would have a first vertex with two outgoing edges. Every tree has at most one site with loss two, since the sum of outdegrees in a tree is one less than its order. In particular a path in \(U-Z\) between two loss-two sites has a loss-zero interior site.
* More generally, every nonempty subgraph J of \(U-Z\) has a site x with \(\deg_J(x)+\ell(x)\le2\), by taking its earliest site. Thus at most \(2|S|\) pairwise disjoint regions of U can meet the minimum-three inequalities when their original losses are all credited. This gives the same packing bound when U is just \(G-S\).
* If U contains a fixed path or rim then all but \(O(|S|)\) of its sites with positive loss are incident with at most one outward step on that path or rim. Every consecutive run of positive-loss sites outside Z has at most one reversal from forward to backward edge orientation and no reversal from backward to forward in the interior. This follows by prohibiting two outward path edges at one site.

The bound is not a bound on sites of loss one. In particular, at a bivalent of U the rank-one loss to a single high-degree label need not have a competing distinct loss.

The [finite checks](check_cut_orientation.py) and [receipt](check_cut_orientation.txt) cover all 2-degenerate labelled graphs on three through six vertices and 520,182 choices of positive-size U and cut S satisfying the grouping condition and degree requirement outside S. They test the orientation and forest conclusions only.
