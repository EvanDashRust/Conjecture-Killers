# Repairing arbitrary terminal requests at additive cost in the actual losses

2 January 2027 UTC. The [one-pair bound](radial_distance_damage.md) admits a simultaneous version with a subpower allowance per requested site, even in different surviving components. The charge uses actual lost degrees. It complements [the shared metric theorem](expander_shared_metric.md), whose advantage is an error even when arbitrarily many sites lose incidences.

## 1. Result

Let X be any simple dyadic-free graph of order \(n\le2N\) with strict one-defect comparison. Use the [same protected-price inputs](radial_distance_damage.md#1-result). Delete a vertex set Y of size h and put \(H=X-Y\), \(z_H=\#\{v\in H:\deg_H v<3\}\). There is a list of pairs with t **distinct** requested sites in H, each pair connected in H. Write m for the minimum number of actual edges in a subgraph of X connecting all pairs, with no congestion or pairwise disjointness requirement.

Take \(r=\lceil C_c n^c\rceil\) at any fixed \(c>0\), or \(r=\lceil\exp(C\ln^{3/4}(3n))\rceil\) under the [additional quantitative inputs](expander_forward_spacing.md#5-a-quantitative-consequence). There exists an actual subgraph of H connecting all requests with at most
\[
            \boxed{\displaystyle m+O(z_H+(h+t)r\ln(2n))}         \tag{1}
\]
edges. The logarithm can be absorbed in r by first taking a smaller power or increasing C as appropriate. There is **one** charge for \(z_H\). We can restrict h to Y sites actually visited by a chosen optimum in X.

In fact one may retain every old edge of that optimum surviving in H. The number of required additional edges satisfies the same error estimate. Each requested pair can use the resulting network independently. No simultaneous passage claim on the different requests is needed.

## 2. The two minimum forests

Choose a minimizing G in X. It is a forest with every leaf a requested site. Remove redundant isolated vertices, allowing any isolated requested site as a marked singleton. X may have other edges not in G. The count of G edges meeting Y is \(O(h+t)\) by summing degrees at those sites, since the total excess above degree two there is at most the leaf count. Put \(G_0=G-Y\), retaining isolated surviving sites of G. Thus \(G_0\) has \(O(h+t)\) components.

Give all \(G_0\) edges for free. Choose a minimum set F of other H edges for which \(F\cup G_0\) connects every request. This is possible since each individual pair survived. After contracting the components of \(G_0\) to terminals we have a forest with every leaf a terminal, by minimality. It has \(O(h+t)\) components, leaves, branching vertices, and incidences at the contracted sites in total. Retain any unused contracted sites as singleton trees. In the actual graph, \(F\cup G_0\) is again a forest and any two sites of one contracted component are freely connected in it.

In G take as breaks all requested sites, all branching sites and its Y sites. In \(G_0\) additionally break at the neighbors on G of Y and the sites used by F. In the contracted F forest use all terminals and branching vertices as breaks, and take the corresponding actual edge segments in F. Thus each family \(G_0,F\) has \(O(h+t)\) segments between breaks. A segment is a simple path whose open vertices have degree two in its own forest and in \(G\cup F\), and are off all requested sites. Subdividing at additional breaks only shortens the segments.

Each F edge lies on a cycle of \(G\cup F\). Removing it in H from \(G_0\cup F\) would disconnect some requested pair. Its ends can therefore reconnect using the two sides of that broken path and G's old connection. A segment with one cyclic edge is wholly cyclic in \(G\cup F\), and lies in one nonbridge block of \(H\cup G\). We will keep the actual G edges available for the comparison, even the ones meeting Y.

## 3. A separation bound between components of one optimum

The following argument is applied twice. First use G with distances in X, then use \(F\cup G_0\) with distances in H. In the second application work only with the paid F segments. Use the **actual** restored forest in that second application. The free components have been restored, so paths through other trees can use their free connectors as well as their paid edges. Take \(g=\lceil20\log_2(2n)\rceil\) and \(B=100gr\).

A paid segment is geodesic in its indicated graph by the same exchange as in [the tree proof](radial_terminal_tree.md#3-clear-windows-inside-the-minimum-tree). In the first application we mean all original segments, including when only a surviving subsegment is used. A shorter connection in the first application saves old edges and in the second saves paid new edges. Any point at least B steps from both ends on a paid segment cannot reach a site of its own tree outside that segment at cost below B. The connection would permit omitting the whole part of the segment leading from the point to the end toward that outside site, with no required site or branch in the deleted interior.

Mark all such deep points within distance \(10r\) of another tree. In each source tree take a maximal sublist of them at mutual **tree** distances at least B. From every selected point direct one arrow to another tree, by an actual connection of cost at most \(10r\). There cannot be two arrows from one source tree to one target tree. Indeed such arrows would join the two points by the connections and the already available target tree. In their own tree the path from the first point toward the second begins with at least B paid steps without any internal break. Drop these steps, retaining the first point and the site reached after those B steps. The resulting components are reconnected by the added paths at a cost at most \(20r\), a strict saving. The added paths may even intersect the removed portion, since their full costs are charged.

Color the trees independently red or blue with equal probability and retain the arrows from red to blue. The resulting simple graph has girth above g. A shorter cycle would join the two selected points of one source through the rest of the cycle at additional cost at most \(10gr\), using only existing edges in the intermediate trees. The same deletion saves strictly. Thus by breadth-first growth there are fewer than twice as many retained edges as vertices and by expectation \(O(h+t)\) selected points in total.

The tree ball of radius strictly less than B at one selected point lies within the same segment, since it cannot reach a break. Thus we can discard \(O((h+t)B)\) steps of segments so that the remaining sites are far from **all** other trees. More precisely use intervals at the marked centers and the two B-margins per segment. This uses \(O(h+t)\) intervals of length \(O(B)\). The same conclusion holds on the \(G_0\) segments under the first application, with distances even in X to other original G trees. Distances to separated branches of their own original tree were already covered by the within-tree exchange.

## 4. Price tests in the two forests

All remaining deep F sites are farther than \(10r\) in H from \(G_0\). Indeed every \(G_0\) site belongs to the paid forest with the old edges restored, and the only appearance of an old site on a paid segment is at a break. In particular those F sites cannot reach Y in \(H\cup G\) in \(10r\) steps, since first entry to Y in that graph must be via an old site. Their r-windows stay geodesic in the enlarged graph. A remaining deep \(G_0\) site is already far from the used sites of Y in X by §3 since all old Y sites are breaks.

For \(G_0\) eliminate also any remaining deep sites within \(3r\) in H of the discarded F portions. These portions consist of \(O(h+t)\) intervals of length \(O(B)\), so cover them by \(O((h+t)B/r)\) balls of radius r centered there. For one ball the \(G_0\) sites affected lie in an H ball of radius \(4r\). They can belong to at most one original surviving segment by their mutual separation at different segments from §3. Within that geodesic their coordinates have range at most \(8r\). Thus these extra losses cost \(O((h+t)B)\), in \(O((h+t)B/r)\) intervals. No degree bound was used.

Tile each surviving portion of a cyclic segment in either list by consecutive full r-windows, losing under r at each remainder. Total length on cyclic segments now uncovered is \(O((h+t)B)\). Every included window is separated by over \(2r\) from any other segment of its own list, and from the **whole** other list by the exclusions above. For the F sites the distance is in \(H\cup G\) at this scale, and for \(G_0\) no short route in this graph can encounter Y either. The original G edges through Y meet a surviving G position only at a break. Thus protected choices on any kept window miss all other parts of the edge union apart from the stipulated joints on that same rail.

## 5. One total damage bill

In \(H\cup G\) use all nonbridge blocks containing a cyclic edge of \(G\cup F\). There are \(O(h+t)\) such blocks since each relevant segment stays in one of them and only \(O(h+t)\) old edges meet Y. Their own low counts sum to \(O(z_H+h+t)\).

For detail, \(H\cup G\) has at most \(z_H+h\) low sites. Take in each block-cut tree the smallest subtree connecting its selected block nodes, omitting trees with none. The total degree of the selected nodes in these subtrees is \(O(h+t)\), since all leaves are selected. Charge the indicated cutvertex occurrences directly, including any repeated low sites. All other original lows on selected blocks occur only once. For every remaining newly low joint there is a hanging part away from the connecting subtree. These parts are disjoint off their respective joints. Each has a true low of \(H\cup G\) off the joint or at least \(N-1\) sites off it, by the same strict comparison as in [the block calculation](radial_distance_damage.md#2-one-graph-containing-exactly-the-needed-added-incidences). This proves the summed bound.

Use [the one-scale protected test](metric_damage.md#4-application-to-damage) in each selected block on the included windows of that block. Alternating windows on one segment have disjoint two-ball domains with restored ends. Windows on different segments have them disjoint outright by §4. The summed failed length is therefore \(O(z_H+h+t)\).

Choose a uniform even subset of the edges of \(G\cup F\), in which each cyclic edge has probability one half of occurrence by toggling a cycle through it. Each included successful window lies on one simple cycle in an edge decomposition because its internal vertices have degree two. On each simple cycle separately all the successful included windows are independently usable by §4 and the two-ball clearance on each geodesic. The sum of their positive excesses is at most the fixed cost there, or its price interval supplies a dyadic. As in [the tree average](radial_terminal_tree.md#4-averaging-counts-on-individual-cycles), sum over cycles and take expectations. The fixed cyclic length available is \(O(z_H+(h+t)B)\), counting the old edges meeting Y, all discarded portions and the failures. Each successful window contributes at least \(\mu r/2\). Thus the total cyclic edge count in \(G\cup F\) is \(O(z_H+(h+t)B)\). In particular every paid F edge is covered. This proves (1).

[The finite checks](radial_forest_damage_check.py) solve both minimum problems exactly by subset enumeration on synthetic graphs including disconnected survivors, verify the incidence counts on cyclic segments and test short inter-tree exchanges. [Receipt](radial_forest_damage_check.txt). These checks do not assume dyadic exclusion on the fixtures.

## 6. Severing a sparse matching of crossing edges

Let H now be any **spanning subgraph** of X preserving the indicated requests. The same conclusion holds with h replaced by the number of G edges missing in H. To see this, define \(G_0\) by deleting just these edges from G, keeping all its sites. In the first forest use both ends of the missing edges as additional breaks. The same proof has \(O(h+t)\) segments, and now it is these endpoints which cannot be reached early by any retained short test. Indeed they are in \(G_0\) as sites, even when isolated. A step missing in H but present in \(H\cup G\) can first be taken only from such an endpoint. The actual low count of this union is at most \(z_H\), and the number of exceptional cyclic edges is at most h. This proves (1) in this form.

In particular take disjoint induced parts of a partition of X and cut all edges between the parts. Suppose these crossing edges have matching number b. For requests whose two sites are always in the same surviving component, one support after the split uses at most
\[
                    m+O\big(z_H+(b+t)r\ln(2n)\big)
\]
edges. The ends of a maximal crossing matching cover all crossing edges and have order at most \(2b\). Their total degree in the minimum G forest is \(O(b+t)\) by its leaf count. The conclusion keeps the actual degree losses on **both** sides in \(z_H\).

When the requests are in different surviving components, one per component at endpoints \(x_i,v_i\), the left side for a minimum new support is exactly \(\sum_i d_H(x_i,v_i)\). One may upper bound m by \(\sum_i d_X(x_i,v_i)\), obtaining
\[
          \sum_i(d_H(x_i,v_i)-d_X(x_i,v_i))
                         \ll z_H+(b+t)r\ln(2n).
\]
Alternatively when both pairs' ends are connected by a shared tree of cost much less than those summed distances, (1) charges that shared tree only once. The corresponding statement for vertex deletion uses h rather than b.
