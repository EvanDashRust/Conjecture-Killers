# An exact normalized cap for the all-degree reduction

There is a way to separate the need to eliminate repeated sites from the length control in [the open-trail conclusion](independent_trails.md). A **normal partition** below means a partition of every physical edge into nonempty simple paths, with exactly one endpoint at each odd site and none at any even site. The number of paths in such a partition is fixed by the degree parities. An arbitrary path decomposition with two ends at some even site does not suffice.

Let H be finite, simple and dyadic-free with minimum degree at least two, at most one bivalent and independent exceptional sites, where exceptional means any site of degree other than three. This includes the actual [one-defect minimum](terminal_comparison.md#exact-reduction). Indeed high sites are independent by edge deletion with the size tie-break and the bivalent, when present, has cubic neighbors. Write
\[
      Y=\{x:d(x)\ne3\},\qquad \epsilon=\#\{x:d(x)=2\},
      \qquad \sigma=\sum_x(d(x)-3)_+,
      \qquad \gamma=\sum_{y\in Y}d(y)\le4\sigma+2\epsilon .
\]
The following are equivalent.

1. H has any normal partition.
2. The small leaf cap defined below has any normal partition. Its order is at most \(5\sigma+3\epsilon\).
3. H has a normal partition in which **all but at most \(15\sigma+7\epsilon\) paths** have lengths \(1,2,3,5,9,17,\ldots\).

If there are at most two even sites in H, these properties always hold under the stated assumptions. More generally they hold if the small cap is a cactus, or if the even sites have pairwise distances at least three. The number of exceptional lengths is not an upper bound on their sum. The proof does not retain arbitrary external path prescriptions from the open-trail result.

The implication from 1 to 3 does not use an external path decomposition theorem. For sufficiency of the smaller cap in 2 we use [Justin Williams, *Separating marked vertices in minimum path decompositions*, Theorem 1](https://gallaiatlas.com/papers/odd-shores/) (2026 preprint). Its unpriced result already gives prescribed turns at sites of mutual distance at least three with all other sites odd, in Corollary 2A. The restriction on lengths is a separate use of [moving roots](moving_roots.md).

## The small exact cap

Start U with **all even sites**. While a site outside U has at least two neighbors in U, add it to U. This includes any such odd high site. Stop when there is no such site. On \(H[U]\) retain a separate pendant edge as a private leaf stub for each edge from U to the exterior, with its old U end. This is the small cap. It may be empty.

The total budget for all cut increases is at most \(\gamma\), including the initial cut and all additions from Y. Adding an ordinary cubic site decreases the cut by at least one, since if there are j earlier neighbors the change is \(3-2j\). Thus if the final cut has b edges there were at most \(\gamma-b\) added cubic sites. The order including the leaves is at most
\[
                              |Y|+\gamma\le5\sigma+3\epsilon.
\]

Any normal partition of H restricts to a normal partition of this cap by cutting at the exterior contacts and retaining one fresh leaf per edge there. This restriction works for **any** U, irrespective of contact coincidences. Interior incidences are not lost, and separate portions of an old path give separate paths.

For the converse, in \(T=H-U\) the even sites are exactly the exterior contacts. They are all distinct by closure, and every exterior site was odd in H. A cap path with two leaves groups its two exterior contacts, one with one leaf gives a singleton, and a cap path with no leaf is stored as it is. Use Theorem 1 of Williams on T with these groups. For each group add a mark adjacent precisely to that group. The theorem gives a normal partition in this enlarged graph with at most one mark on any path. A degree-two mark is used once internally; a degree-one mark is an endpoint. Replace that turn or end by the actual cap path, using the recorded exterior contacts in place of its leaves. Every resulting path is simple: its one inserted portion has a disjoint interior in U, and there is no second insertion on that path. Restore also the stored cap paths. The endpoint roles and every edge of H are accounted for. This proves 2 implies 1. No dyadic price was assigned to one of the temporary marks.

## Paying for all changed lengths at once

Now assume 1, and start a possibly larger region V with **all** sites of Y. Write W for the induced graph outside V, and use the following operations to exhaustion, always applying the first rule when possible.

* If a site of W has at least two neighbors in V, put it in V.
* Otherwise W has only degrees two and three. If a cycle in W contains at most one site of degree three in W, put its sites in V.
* If a component in W is a theta consisting of three internally disjoint paths between two cubic sites with all remaining sites bivalent there, put that component in V.

For each operation the cut decreases and the number of sites added is at most three times the decrease. The first rule is the old cubic charge. A cycle on j bivalent sites loses j cut edges. With one cubic site among j cycle sites there are \(j-1\) cut edges lost and just one new cut edge, so the decrease is \(j-2\ge j/3\). There can be no chord with at most one cubic site. A theta on j sites loses \(j-2\) cut edges and \(j\ge4\).

At the end with cut size b, at most \(3(\gamma-b)\) cubic sites have joined V, and the new cap on V has order at most \(|Y|+3\gamma\le13\sigma+7\epsilon\), including its leaf stubs. Use the restriction of the original unpriced partition on this cap. Its path count is at most
\[
                  \frac{\sigma+3(\gamma-b)+b}{2},
\]
by counting odd high sites, the added sites and the leaves. Charge all these paths as length exceptions. The exterior contacts are distinct. They will each receive one end from this cap.

In the remaining W all degrees are two or three, with exactly b bivalents, and the bivalents induce a forest. Apply the [moving-root calculation](moving_roots.md#consequence-for-a-forest-in-the-residual-graph) to this W. It is a physical subgraph, without virtual edges. We recall precisely the parts needed for simplicity. The calculation gives normal open trails with at most \((b-1)_+\) marked trails and all others simple paths in the required list. Each repeated vertex in a trail can only be a repeated end. If a trail repeats an end, the cycle to its return must contain a third cubic site distinct from both ends, or the return from its other end does. Otherwise there is a cycle with at most one cubic site or a whole theta component with just its two ends cubic. These are exactly the two exceptional configurations removed above. At the third site use the other trail ending there and the incident arc avoiding its other end as in [the switch proof](restore_stars.md#from-a-marked-forest-to-simple-paths). The repetition count decreases and at most one additional trail changes at a step. Hence at most \(3(b-1)_+\) final paths need exceptional lengths. The reasoning works component by component, including the empty graph.

The resulting paths in W have no endpoints at the contacts. Restore each cap leaf to the corresponding real contact, leaving the cap paths and W paths **separate**. Every path is simple. This does not concatenate two exterior portions or charge a new length to them. The desired endpoint condition on H holds. The total exception count is at most
\[
         \frac{\sigma+3\gamma-2b}{2}+3(b-1)_+
          \le\frac{\sigma+7\gamma}{2}\le 15\sigma+7\epsilon .
\]
This proves 1 implies 3. The converse is immediate.

## A structural test of the small cap

In any finite cactus whose even sites are independent, a normal partition exists. It is enough that each simple cycle have at least two odd sites. Delete the cycle edges, preserving all vertex parities, and pair the forest incidences with one loose incidence at each odd site. A forest makes every resulting path simple. Restore one cycle at a time. Before its restoration each connected component has at most one site of this cycle, since any outside path joining two sites would put a cycle edge on two distinct simple cycles. Order the odd sites on the cycle in either direction. Extend the path ending at each by the arc to the next odd site. The old paths are distinct and each new arc meets its own old path only at the old end. This rotates the endpoint assignments and covers the omitted edges once. Repeat for every cycle. This argument also permits pendant edges and disconnected parts. The small cap has the same even sites as the original graph, so its even sites are independent.

If there are at most two even sites, the initial set has size at most two. With zero or one there is nothing to add. With two, they are nonadjacent and have at most one common neighbor by square exclusion. This neighbor, if present, must be cubic by exceptional-site independence. After adding it, the only possible further addition is its third neighbor adjacent to one of the two initial sites. The new site is again cubic. If it is added there is a triangle and one extra edge to the second original site. No other site can have two neighbors there. In fact the two original sites already have their unique common neighbor, that common neighbor is saturated, and a site adjacent to the new site and to either original one makes a square through the common neighbor. Thus this cap is a cactus. When all even sites have pairwise distance at least three the initial set itself is already closed.

## What an obstruction would have to supply

Failure of 3 would imply that the small cap has no normal partition at all. That cap is an actual subgraph of H up to renaming the distinct exterior contacts. It has an edge on two distinct simple cycles by the cactus argument. Furthermore every invariant [path-series test](path_series.md#simultaneous-identities-over-all-scales) vanishes on it. For example the nonempty families of edge-disjoint paths between distinct even sites, with distinct ends across all paths, must have odd cardinality both for lengths \(1,3,7,\ldots\) and separately for lengths \(2,6,14,\ldots\). The empty term contributes one and there are no dyadics. These path systems stay in \(H[U]\) since the cap leaves cannot be visited. Thus the parity obstruction would be local on a region whose size is controlled by actual exceptional degree. Neither such vanishing nor overlapping small-cap cycles have been ruled out for every possible minimum.

## Controls

The [finite tests](check_normal_cap.py) replay the charging operations, the small-cap topology, and the moving-root interface on small degree-relaxed examples. See [the receipt](check_normal_cap.txt). Use Python 3 with assertions enabled. The invocation of the external theorem is a written dependency, not a claim of verifying that preprint by these tests.
