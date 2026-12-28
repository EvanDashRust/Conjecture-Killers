# Linear count by bare-only sites via a transition separator

One can omit \(d_v\le2h_v\) altogether in the [rooted forest argument](root_forest_loss.md). Use the same simple logical graph G with bare edges of fixed price one, all other edges heavy with an integer interval of positive prices of excess at least one, and independent circuit lifts avoiding dyadics. Let
\[
             S=\{v:\ \deg v<3\ \text{or v has no heavy edge}\}.
\]
Then \(|V(G)|=O(|S|)\) with an absolute unevaluated constant. There is no comparison-order or maximum-degree hypothesis. This proof uses the [seven-circuit argument](disjoint_rails_loss.md#seven-intervals), the [balanced subdivision theorem](https://arxiv.org/abs/2204.12012), and [Liu and Montgomery](https://arxiv.org/abs/2010.15802) on average degree and dyadic cycles. In the actual logical application one can instead use hereditary logical 2-degeneracy for the edge bound.

Write L for the sum of lower prices and w for the signed cost, one on bare edges and minus the interval excess on heavy edges. An admissible walk is nonbacktracking and never uses consecutive bare edges. It is simple by \(w\ge3\) on each cycle and \(w\le1\) on such a walk. There is at most one admissible path between any two sites by the same calculation on an excursion. The seven-circuit test excludes a topological \(K_4\) with all six branch costs \(w\le B\) and lower lengths \(L\ge2B\), \(B\ge1\). Thus a family of internally vertex-disjoint admissible paths with ends in a set A and nonempty interiors outside A has size \(O(|A|)\). Project them to a simple graph on A by uniqueness. A balanced \(K_4\) with p links per branch would lift to \(w\le p,\ L\ge2p\).

Suppose \(n=|V(G)|\to\infty\) with \(|S|=o(n)\). Every induced subgraph on r sites has \(O(r)\) edges, since its heavy edges are a forest and its bare edges are dyadic-free. By [the slow degree cutoff](apex_limit.md#choosing-the-thresholds), after subselection there is a set \(Y\supseteq S\) of order \(o(n)\) such that the original degrees outside Y are uniformly integrable on scale n. In particular every \(o(n)\) sites outside Y have total degree \(o(n)\). We do not presume any control of the degree sum on Y yet.

## A small cut in the transition graph

Ignore the edges inside Y. Use the directed graph on oriented edges with the genuine admissible transitions at vertices outside Y. It is acyclic by nonrepetition. Take as source states the edges directed outward from Y and as target states the edges directed into Y, with vertex capacity one including at both lists of states. A directed source-to-target path gives an admissible path between different members of Y with nonempty interior off Y. Returning to the starting site would already give a forbidden cycle.

The maximum number of vertex-disjoint directed paths in this test is \(o(n)\). Otherwise take at least \(\alpha n\), \(\alpha>0\) fixed. They use \(O(n)\) oriented edges in total. Keep at least \(3\alpha n/4\) paths of bounded length. Each outside vertex v is on at most \(\deg v\) such paths, by the distinct incoming states. Thus by uniform integrability one can keep at least \(\alpha n/2\) paths with bounded internal degrees. Greedily retain a positive fraction disjoint on their internal vertices. This contradicts the projection onto Y above. The argument permits arbitrarily many initial incidences at the same member of Y.

Delete \(o(n)\) states by vertex Menger. Remove the underlying edges in **both orientations** and let Z be their endpoints outside Y. Thus \(|Z|=o(n)\). We do not delete Y or Z or charge their neighbor sets at this step. All vertices outside \(Y\cup Z\) retain at least three incidences and a heavy edge.

## Make all the hubs sources

In the remaining transition graph add arcs from **every** incoming Y-state to **every** outgoing Y-state. This keeps the graph acyclic. A directed cycle with a new arc would give an old outgoing-to-incoming path between consecutive new arcs, or around the one new arc in the case of a singleton. This is exactly what the cut excluded. The added arcs are used for ordering only.

Take a strict topological numbering and orient each remaining logical edge in the direction of its higher-ranked state. Every edge touching Y now points away from Y. At any v outside \(Y\cup Z\), two different incoming edges must both be bare. Otherwise the admissible transitions from each incoming edge to the reversal of the other contradict the rank inequalities. Choose one outgoing edge per such v, heavy whenever possible. If there is no outgoing heavy, the only incoming edge is heavy and at least two bare edges are outgoing. So the choice can follow any incoming edge.

The chosen edges form trees rooted at Z on the vertices outside Y. Forward walks are admissible so cannot cycle, every site off Z in this forest has one successor and none can lead into Y. All paths within a tree have signed cost at most two by breaking at the common ancestor. Each remaining edge from y in Y to v outside \(Y\cup Z\), followed by the chosen route, gives an admissible y-to-root path. Consequently there is at most one such edge per y and tree. This uses the genuine transitions only.

If \(\Omega(n)\) edges cross from Y in the original graph, the same is true of these edges after the cut and omitting visits to Z. The deleted list costs \(o(n)\) edges, and Z costs \(o(n)\) incidences by uniform integrability outside Y. Thin to \(\Omega(n)\) edges whose outside tips are at pairwise distance greater than 40 in the graph minus Y. Indeed in that graph every \(o(n)\) sites have \(o(n)\) total original degree and therefore their fixed-radius neighborhoods still have \(o(n)\) total original degree, by iteration. A maximal separated choice of size \(o(n)\) would cover all tips with these neighborhoods.

Project the remaining edges to Y versus Z, recording the root of the tree of each outside tip. This is a simple bipartite graph of unbounded average degree. Use a balanced subdivision of \(K_{10}\), and concatenate pairs of its subdivided edges using six different spare vertices to get a balanced \(K_4\) with t edges per branch, \(t\ge4\). Indeed the first subdivision length is even by bipartiteness. Lift in each internal tree on the Z side via its path between the two tips. In a tree of a branch vertex use the median of its three tips and their three legs to that median. At Y use the actual sites. All six paths are internally disjoint and have no further branch-site visits, since different trees are disjoint and the paths within any one branch tree meet only at their median. Each lifted branch has
\[
              w\le t+2(t/2-1)+4,\qquad
              L\ge40(t/2-1).
\]
There are \(t/2-1\) internal Z visits when the branch ends are both on the Z side. When the ends are on the Y side there are \(t/2\) such visits but no end legs, still within the upper bound. This contradicts the seven-circuit test. Thus \(o(n)\) edges cross Y, and the edge bound inside Y also gives \(o(n)\) there. The degrees on the whole graph are now uniformly integrable.

## Finish

Repeat the ordinary [rooting](root_forest_loss.md#rooting-without-losing-a-vertex) on the original graph with terminal set S, using no cut or special transitions there. Its final uniformly integrable argument applies. In brief, there are \(\Omega(n)\) nonforest edges by the degree bound. Each joins distinct trees by uniqueness. Among parallel projected edges each pair gives with its two tree paths a cycle of signed cost at most four. Split the tree turns at common ancestors and include each extra edge in the part starting at its head. These four parts are admissible, proving the cost bound. The resulting cycle has odd lower price, since its full interval avoids the powers and has deficiency at most four. Three such parallel edges would give three odd lower prices with even sum by counting tree edges modulo two. Thus the projection loses at most a factor two.

A maximal selection with all tips more than 40 apart in their trees retains \(\Omega(n)\) edges, using uniform integrability as before. In a bipartite subgraph on the trees retain at least half those edges, then lift a balanced \(K_4\) with t edges per branch, \(t\ge2\). The branch bounds are \(w\le3t+2,\ L\ge40(t-1)\), again impossible.

This proof of the linear bound uses no approximate stationarity of a transition flow through an unbalanced star. The degree argument uses a slow cutoff and uniform integrability, without a preassigned maximum. In particular it does not yet bound the number of bare-only sites in an all-bare transition.

## Finite controls

Run `python -B check_bare_source.py` to compare with [the receipt](check_bare_source.txt). It tests the seven-cycle character inequality on all three-level assignments satisfying the largest-power condition, and checks ordinary and source-oriented rootings on deterministic sampled graphs carrying priced intervals. At each instance the separator is computed using a split vertex for each oriented edge, with a direct augmenting-path calculation. The last controls use two k-leaf stars centered at the ends of one heavy edge. Their \(2k\) crossing incidences at the leaf set give directed rank just two. Thus a proportion of disjoint directed paths in the original total boundary demand is not available at arbitrary unbalanced stars. The proof above only uses a hypothetical linear rank in the contradiction before supplying the source orientation.
