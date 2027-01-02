# Repairing lengths and connected routes after arbitrary vertex deletions

2 January 2027 UTC. The common Steiner construction of [contact restoration](radial_contact_layers.md) gives a stronger metric control on actual surviving components. No bound on degrees or on the order of individual arms is used. The main estimate is an **additive error in the original graph distance**, summed over surviving components, even with very large contact lists.

## 1. Statements

Let K be simple, 2-connected and dyadic-free on \(v\le 2N\) sites, with z sites of degree below three. Use the [signed power inputs](signed_power.md#1-result) with \(\beta=1/2+(\delta/4)^2/10^5>1/2\) as in that proof. Delete any h sites Y, \(1\le h<v\), and let U range over the components of \(K-Y\). Put
\[
             \Delta_U=\max_{x,y\in U}
                    \big(d_U(x,y)-d_K(x,y)\big).
\]
Then
\[
            \boxed{\displaystyle
                \max_U\Delta_U\ll z+v^{1-\beta} h^\beta,\qquad
                \sum_U\Delta_U\ll z+v^{1-\beta}(h+z)^\beta .}       \tag{1}
\]
In particular at \(z\le h\) even the summed excess has the first bound. If K is an induced subgraph of an actual 2-connected order minimum and Y contains all sites missing original incidences, the summed bound \(O(z+v^{1-\beta}h^\beta)\) holds directly.

There is also a route repair version. Take any family of vertex-disjoint simple paths in K with the two ends of each in one surviving component. There is one set of
\[
                         O(z+v^{1-\beta}h^\beta)
\]
edges of \(K-Y\) that suffices, together with the surviving parts of those original paths, to reconnect every pair in its own component. Only **distinct** edges are counted, and the resulting paths need not be disjoint. More generally, if the original paths together have q occurrences of sites in Y, counting repetitions across paths, the same conclusion holds with \(h+q\) replacing h. This statement is about damage to actual connectivity, without comparing routes in a graph with artificially identified labels.

## 2. Arbitrary return demands at the deleted sites

Count an edge from U into Y as an incidence, with its U end the foot. A demand chooses two such edges at one U whose Y ends are connected in \(K-U\). They may be the same site. The goal is a path inside U between the two feet. For any list of t demands, total distinct edge cost
\[
                         \boxed{\displaystyle
                         O(z+v^{1-\beta}(h+t)^\beta)}             \tag{2}
\]
suffices. This includes many requests at a single high vertex. If \(t\ge v\), use one spanning tree in each U, so take \(t\le v\).

To see the small auxiliary graph required for this, call a component requested when at least one demand uses it. Make a simple graph J on Y and a node per requested component. Use all actual Y adjacencies and each adjacency from a requested component to Y. For any two Y sites adjacent to the same **unrequested** component add their pair, keeping one witness of the adjacency. This graph is connected. After deleting one requested node U the connections among Y sites are exactly those of \(K-U\), by splitting at Y or by lifting individual contacts through connected components. Only connectivity is needed here.

In J take a connected spanning subgraph with at most \(2(h+t)\) edges preserving all these connections after a single vertex deletion. For each bridge take the edge itself. In each nonbridge block use a spanning 2-connected subgraph with at most twice its order minus two edges. Start with a cycle and while a site is missing add a path through it to two different first contacts with the current subgraph, by two disjoint approaches in the block. Each step adds at least one site and one more edge than new sites. Summing over blocks uses \(\sum_B(|B|-1)=|J|-1\). Connectivity after a deletion is preserved because each surviving portion of a block stays connected and the interblock joints are the same.

For each selected edge retain its actual edge, or the corresponding one or two real incidences when a component is involved. Add all the incidences of the demands themselves. Thus \(O(h+t)\) actual incidences and Y edges have been kept, even if there are arbitrarily many unrequested components. This pruning does not count a high-degree incidence as a vertex of its own.

## 3. The parts of the trees that actually cost length

In each component with a retained incidence, take a minimum-edge tree T spanning all its chosen feet. A singleton costs no edges. Use the physical union of the trees, selected incidences and selected Y edges. For each original demand there is a connection **outside its own U** between its two Y ends in this union. In fact use the surviving connection of §2 after deleting U from the sparse graph. Any needed path through another component uses that component's real tree between its indicated feet, possibly repeating sites in the resulting walk. Erasing loops gives the desired outside path.

It follows that every edge on the T path answering this demand is cyclic in the union. For distinct feet close it with the two incidences and the outside path. There is no interior overlap since the latter is off U. Even equal Y ends give a genuine simple cycle by using a trivial outside path. Equal feet have zero cost and require no such cycle.

We bound **only the sum of cyclic lengths** of these trees. Split each at all feet and every branch site. Their total number of segments is \(O(h+t)\). Apply the [physical exchange and disjoint neighborhoods](radial_contact_layers.md#3-isolating-the-long-parts-off-a) to these same trees, with Y in place of A. In that argument Y is just a deletion set. Neither its connectivity nor any activation outside the open components is used before the signed averaging. For clarity, each off-tree departure has endpoints on the same tree when it stays off Y, and costs at least the length of each intervening terminal-free segment or partial segment displaced by it. Thus its short neighborhoods and the [common signed-distance estimate](radial_contact_layers.md#4-signed-length-and-the-real-closure) hold with \(s=h\) and the segment parameter \(O(h+t)\). Cases with \(h+t>v\) already follow from a spanning forest. The result is
\[
              \sum_f(c l_f-E_f)_+\ll z+v^{1-\beta}(h+t)^\beta
\]
on tree segments f, where \(l_f\) is the length and \(E_f\) the supplied signed excess, at fixed \(c>0\). These interval choices are private off the indicated ends. Give value \(-1\) to each of the \(O(h+t)\) other edges in the physical union. Uniform binary averaging after suppression gives \(\sum_{f\ {\rm cyclic}} E_f\le O(h+t)\) by the same genuine single-cycle calculation. The cyclic tree edges thus have total length at most (2). Those edges alone suffice for all the requested connections.

## 4. The number of demands for many different components

Take one pair in any chosen set of components, and an original shortest K path per such pair. All excursions of a path out of its component U are between consecutive U visits. The internal sites of an excursion lie in a single component W of \(K-U\), and its two boundary edges are incidences to Y. Keep only the section from the first departure to such a W through the last return from that W, as follows.

Scan the path from its start in U. On encountering its first departure into some W, jump to the end of its last excursion into that same W. Register the two corresponding incidence edges as one demand. Continue from that last return. A jump may skip intervening U sites or excursions into other components. The retained portions in U and the recorded jumps in order still connect the two endpoints. There are at most \(c(K-U)\) jumps, where c counts components. Each can be replaced by its path from §3. Erasing loops gives one U path no longer than the length of the original path plus the **number of distinct newly supplied edges** in U. Repeated use of a replacement or part of one cannot be charged twice after erasure.

For one U there are at most h jumps, since every component off U contains a Y site. For many U, contract every component of \(K-Y\) to one site, keeping Y and suppressing loops and duplicates. In a spanning tree of this connected graph, the degree at the node for U is at least \(c(K-U)\), since these are exactly the components after deleting this node from the full contraction. Component nodes are independent, so the sum of their degrees is at most \(h+c(K-Y)-1\). Hence the total number of demands is at most this same bound. This is the step that permits arbitrary overlapping exterior portions of the original shortest paths.

We have \(c(K-Y)=O(h+z)\). For example at \(h\le N/4\) set aside at most eight components of order above \(N/4\), and put the others into a bounded number of batches of summed order at most \(N/2\), closing a batch when it first reaches \(N/4\). Restore Y in each. The graph has strict order, hence is 2-degenerate. The earliest site in a component with no K-low sites in an ordering with at most two later neighbors must follow a Y neighbor. Each Y site pays at most twice per batch. Remaining components cost original low sites. At \(h>N/4\) use \(v\le2N\) directly, and at infinite N use one batch.

If K is induced in a minimum X as in §1, then \(c(K-Y)\le3h\) without requiring \(K[Y]\) connected or bivalent. Each U lies off all missing-star sites. Removing U from X causes a failure of the required minimum degrees at some Y site, counting the possible original defect at its own requirement, by the [same ambient minimality test](expander_return_layers.md#1-setting-and-the-degree-condition). A site adjacent to four or more different U cannot witness any such failure since at least three neighbors would remain after any one deletion.

Use pairs attaining \(\Delta_U\) and sum the edge costs of §3 over their disjoint U. This proves both parts of (1). For the route repair statement one need not coalesce excursions. There are at most q of them on the supplied paths because each uses a Y visit. Apply (2) directly. These counts never require the repair paths at different demands to be vertex-disjoint.

## 5. A localized consequence

If K has the [short passage cover](expander_return_layers.md#1-setting-and-the-degree-condition) by b marked sites at price R and \(Y\) contains those marks, every site of every component U of \(K-Y\) is within U-distance R of a foot of Y. More locally, every pair of U sites has distance at most
\[
                            d_K(x,y)+\Delta_U .
\]
In particular any two supports known to co-occur at cost R in the parent remain at ordinary distance at most \(R+\Delta_U\) inside U when they survive there. This gives a direct metric assertion with total excess (1), even when all short original paths repeatedly use some deleted hub. It is not a replacement of a simple cycle retaining both prescribed sections. For one deletion with \(h\le v^\xi,\ z=O(h)\) and \(0<\xi<(2\beta-1)/(2\beta)\), the total additive loss is \(o(\sqrt v)\), since \(1-\beta+\xi\beta<1/2\).

[Finite controls](radial_contact_check.py) and [receipt](radial_contact_check.txt) verify 673 prescribed contacts, 4,272 auxiliary deletion connections, 150 cyclic metric repairs, 3,872 lifted ears in 1,114 enlarged seeds and 320 actual two-edge augmentations. Run `python -B radial_contact_check.py` with NetworkX. The synthetic tests check the graph operations independently of the signed and order hypotheses.
