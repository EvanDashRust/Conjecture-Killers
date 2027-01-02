# Fixed-rank linkages and many protected terminals at linear cost in the deletion

2 January 2027 UTC. We first work in arbitrary finite simple unit-edge graphs. There is no minimum-order assumption in the finite lemma. The application uses the proposed [BoundaryBall](BoundaryBall.md) transfer.

## 1. One cover bound

For a graph G take positive integers K,b,r with the following property. For every vertex set D, the surviving sites can be covered by at most
\[
                            K(b+|D|)
\]
sets of diameter through r, measured by actual distances in \(G-D\). In particular sets in different components have to be separate. This property is inherited by a union of components. A surviving geodesic uses at most \(r+1\) sites per set of the cover. Thus the **sum** of intrinsic diameters of the components of \(G-D\) is through \((r+1)K(b+|D|)\).

In the application \(G=X-S\), take \(b=1+|S|\), \(K,r=n^{o(1)}\) using BoundaryBall and the original low count of X. We can keep arbitrary whole components only, and can also restore selected members of S individually with any edges between them and into the retained parts. Use those restored sites as singletons when necessary. The cost is uniform in S. A fixed number of vertex or edge losses can always be paid by increasing b, putting the ends of deleted edges aside then back as singletons. More generally a graph with at most h boundary vertices, all other sites keeping every ordinary edge in their component off those vertices, has this property with \(b=1+h\). Distances through omitted parts are never used.

## 2. Unpaired linkage

Suppose there are j disjoint paths from a terminal set A to a terminal set B, with each site including a terminal usable once, and no prescribed pairing. Put
\[
                   L=100K(r+2).
\]
There is such a linkage with **total order** at most \(L^j b\). In particular at every fixed rank the price in the application is \((1+|S|)n^{o(1)}\), even for polynomial \(|S|\). The same argument works when an individual source or sink is common to several paths and the internal sites have capacity one, restricting every used neighbor to one use. Treat shared source or sink sites as external terminals. If both are common, use any direct edge only once.

Take a current integral flow on disjoint paths with t used ordinary sites. Use the usual split graph with a gate from each entrance to its exit, and unit capacity, a supersource and supersink and the directed adjacency arcs. For disjoint paths it suffices to give every adjacency unit capacity. Discard cycles. A shortest residual augmenting path in **arc count** exists until the required rank is reached. In the residual graph the entrance and exit nodes at used sites are visited at most \(2t\) times in total by simplicity. Apply the cover with D equal to those t sites. If two free entrance nodes occur on the augmentation at sites in one cover set, there is a directed path between them costing at most \(2r\) arcs along unused sites. Thus all entrance visits to one cover set lie in one interval of at most \(2r+1\) positions of the shortest augmentation. Free exits can be counted the same way, or paired with their entrance. This works even if the augmentation repeatedly leaves and reenters the free part between visits to the same set.

The augmented flow uses at most
\[
               t+2t+2(2r+1)K(b+t)+4
\]
ordinary sites, after discarding any cycles. Hence the new total plus b is at most \(L(t+b)\), proving the claim by induction. For a common endpoint send units directly from the source to the allowed neighbors, or from the allowed neighbors to the sink. This also supplies disjoint approaches to a set of terminals with arbitrary landing when the sinks have capacity one. Coincident source and target sites in the set version can use a trivial path. No particular pair of fixed free vertices is protected throughout augmentation.

## 3. A small sparse graph on the terminal names

For each fixed nonnegative f, every simple graph J has a spanning subgraph with \(O_f(|J|)\) edges preserving all connections among surviving vertices after any f vertex deletions. Here is an elementary proof so that the needed order estimate is explicit.

Process the edges of J one at a time, keeping uv only if a deletion of at most f vertices other than u,v still separates them in the current subgraph. Each omitted edge is replaceable after any permitted deletion. In any nonempty induced subgraph of the final graph carrying an edge, the last inserted edge still has a witnessing separation after its removal. Let N' be the number of vertices of such a subgraph and put \(d=f+1,\ C=10(d+1)^2\). We claim the edge count is at most \(C(N'-d)\) for \(N'\ge d+1\). This holds directly through \(2d+2\) by simplicity. Otherwise if any vertex has degree at most C delete it and use induction. In the remaining case the separation above gives a partition into two nonempty sides and at most f deleted vertices, with just the last inserted edge crossing between the sides. Each side with the deleted vertices restored has order at least \(d+1\) by the degree lower bound. Apply induction on the two smaller graphs, allowing the deleted set to be counted twice. The bound becomes
\[
                     C(N'+f-2d)+1\le C(N'-d).
\]
This proves the claim. The subgraph is just a list of pairs and has not been lifted with disjoint edge realizations.

## 4. Protect all specified sites under f further losses

Given a terminal set T of t sites, some subgraph of G of order
\[
                     \le (b+t)\,[C_f K(r+2)]^{f+1}              \tag{1}
\]
contains T and preserves **every** connection between two surviving members of T under **every** deletion of at most f vertices in G. We may keep any already prescribed edges among T. Here \(C_f\) depends only on f. This is simultaneous connectivity, with no assertion about disjoint routings for different demands.

In one round let A be the present set of sites, initially T. In the graph on A put every direct edge and every pair connected by a path otherwise off A. Apply §3 at f to this graph and keep its \(O_f(|A|)\) links. For each nondirect kept link select one component of \(G-A\) and one foot in it at each end. Within each used component connect all its assigned feet, using only
\[
                         O_f(K(r+2)(b+|A|))
\]
additional sites **over the whole list**. Here are the details. Restrict a cover at deletion A to a partition by assigning each point to one of its covering sets. Every nonempty set has a center chosen from it. In each used component the adjacency graph of the sets is connected, even if a set is disconnected as an induced graph. Choose a tree there. Connect the centers of neighboring sets along each tree edge by a walk of at most \(2r+1\) edges using that adjacency and shortest paths in \(G-A\). Join each assigned foot to its center using at most r more edges. The global set count and total foot count give the bound. Count only actual vertices and edges. Routes may share parts.

Add all those connections and incidences to A, keeping its earlier sites. Repeat for \(f+1\) rounds. For every particular deletion of at most f vertices there is a round with **no** deleted vertex among its newly added sites. At that round a G connection between surviving old sites avoiding the deletion projects at consecutive A visits to the graph on A with the lost old sites removed. It can be rerouted in its sparse subgraph by §3. Every edge of that sparse route is realized avoiding the deletion by the choice of round. Erase loops. This gives the required connection. Multiplying the one-round size bounds gives (1).

In particular one can protect \(\Theta(h)\) sites of a punctured graph at order \(O(1+h)n^{o(1)}\), including sets chosen after seeing the actual graph. Protecting every individual pair at the square of its separate distance bound would not give this dependence on h.

## 5. A passage through a particular marker

For any edge uv on any simple x,y path, §2 at rank two gives an x,y path through it at cost at most \(L^2 b+1\). Use source set \(\{x,y\}\), sink set \(\{u,v\}\), then restore uv. The approaches avoid uv by endpoint capacity. For a vertex w in the open part, use any edge at w on a qualifying path, or route from the common source w to x,y. For a proper path inside one chamber with x,y restored as ends, omit any direct xy edge. No other exterior vertices have to be reinstated.

This also prices a bounded two-contact marker with all its private changes. Visit one open site. The path takes the whole transit between the two outside contacts exactly once, since neither path endpoint is open in the marker. Put in the required actual options at an additional price no greater than the closed support order. Thus the estimate applies to the **same distinguished** marker and the **same end pair** as any already known passage. It does not require the new path to keep other visits of the old one.
