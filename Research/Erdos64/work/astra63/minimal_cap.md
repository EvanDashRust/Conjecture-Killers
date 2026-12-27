# Physical caps of minimal two-defect sets

**Finite structural lemma.** These deductions use no numerical search, graph order limit, maximum degree bound or dyadic exclusion. They clarify [the cut scope](clarence_review.md#core-and-cut-scope) of the recent joint work and extend the [subcubic apex argument](apex_order.md) using the same truncated deficit.

For a finite simple graph K write
\[
        b(X)=\sum_{x\in X}(3-d_{K[X]}(x))_+ .
\]
Assume \(b(V(K))=2\) and \(b(X)\ge3\) for every proper nonempty X. Write s,t for the two bivalents.

1. K is 2-connected. The bivalents are nonadjacent and every neighbor of either has degree three in K. The simple completion K+st is 3-vertex-connected.
2. Every two-edge cut either isolates s or t, or separates them on two nonsingleton shores. In the latter case the four endpoints are distinct, of degree three, and different from s,t. Each induced shore has exactly three bivalents, is 2-connected, and completing it by one fresh apex at its three bivalents gives a simple 3-vertex-connected graph.
3. If K is dyadic-free and has order less than the one-defect minimum N, every such nonsingleton shore has a power of two among the lengths of its simple paths between **each** pair of its three ports after charging one extra edge. Here two is allowed. No such shore is bipartite with all three ports on a common side.

In particular the three-connectivity assertion concerns the **completed** graph. The new edge or apex need not preserve avoidance. The actual comparisons below use only one controlled new edge at a time.

## A deficit test for a separator

The degree facts are direct. An isolate costs three. A leaf costs two and its removal leaves a nonempty graph of deficit at most one, impossible. The whole deficit now gives two distinct bivalents. Removing one costs at most one net unit and must increase the deficit, so both neighbors have degree at most three. Removing two adjacent bivalents would retain deficit at most two. This proves the assertions on their stars.

For later use let L have minimum degree at least two, exactly k bivalents with \(k=2\) or 3, and deficit at least three on all proper nonempty subsets. It is connected, since otherwise a component containing at most one bivalent contradicts the subset test. Suppose v is a cut vertex. Group the components of L-v into two nonempty sides. Choose a side C with at most one bivalent of L. If v has one edge into C, use C itself. Otherwise use \(C\cup\{v\}\). Either choice adds at most one deficit over the original bivalents of C. Both are proper, a contradiction. Thus L is 2-connected.

For k equal to two join the two bivalents if necessary. For k equal to three add a new apex joined to the three bivalents. This gives a simple graph. In the first case there are at least four vertices since a triangle has three bivalents. In the second case the apex gives order at least four. If the deleted set of at most two vertices includes the new apex, the remainder is connected by 2-connectivity of L. Otherwise all surviving bivalents are in one component, using either the terminal edge or the surviving apex. Choose a different component C missing all original bivalents and the apex. In the two-terminal case with both terminals deleted one may take any component.

Every vertex of C had degree at least three in L and all its neighbors in L belong to C or the deleted set D. Retain C and just those members of D with at least two neighbors in C. Each retained boundary site costs at most one unit. Omitting each other boundary site loses at most one incidence. Thus the retained subset of L has deficit at most two. It is proper, because some other component contains an original vertex. In the apex case at least one of its three neighbors survives. This proves both completion claims.

## Nontrivial two-edge cuts

Let X,Y be nonsingleton sides of such a cut in K. Its two edges have distinct endpoints on both sides, or deleting a repeated endpoint would disconnect K. If a side contained no original bivalent it would have deficit at most two. Thus each side contains exactly one. Its deficit is exactly three by the subset test, since losing two edges increases its original charge by at most two. Both cut endpoints there must have original degree at most three. An endpoint equal to the bivalent would become a leaf of that side. Removing the leaf decreases the side deficit by at least one and leaves a nonempty set, impossible. Therefore all endpoints had degree three. Each shore has the three specified bivalents, and inherits the subset test from K. Apply the previous argument with k equal to three.

If K is dyadic-free and smaller than N, add an edge between any two nonadjacent ports on one shore. That graph is simple and has one bivalent, at the third port. Its order is strictly less than N. A forced dyadic must use the new edge since the old shore was dyadic-free. Opening it gives the claimed price, exactly. Adjacent ports give a one-edge path of price two directly. If all ports were on one side of a bipartition, every old path between any two would have even length. The forced price would be odd and at least three, impossible. This argument uses no identification between one-defect and unrestricted minima.

## Where these pieces occur

Inside any induced region with deficit at most two choose an inclusion-minimal nonempty subset of deficit at most two. At an unrestricted minimum of order m, if the original region has order s with \(2s-1<m\), a deficit of zero or one at the chosen subset is impossible by the [wedge comparison](linear_pocket.md). The present lemma applies with \(|K|\le s<N\). This includes the two-weak conclusion at \(4u\le m\). K may have fewer vertices than the original region. The outside neighbors of its ports need not agree with the outside neighbors of that region.

If an order-M graph with at most two bivalents exists, minimize its edges second. It has exactly two bivalents. A lone bivalent could be deleted at smaller order, and from a graph of minimum degree three one could delete an edge at the same order. A proper nonempty subset of deficit at most two would give a smaller such graph after pruning a possible leaf. Thus the completion statements hold there too. The strict inequality \(M<N\) would have to be justified before invoking any comparison at order M itself. The proper shores in item 3 already have order strictly below M when this last application is used.
