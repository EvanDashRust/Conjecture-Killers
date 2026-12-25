# Moving a lead and counting the remaining sites

Use the private attachments D and W of [short strands](unbounded_group_strands.md) in a finite bare simple graph G with one extra vertex z. We only use one such attachment at each selected site. At W take a simple dyadic-free pole with distinct terminal sites a,r of degree at least two and all other degrees at least three. At a base x either identify a with x or join them by one edge, and identify r with z. At D use the single edge to z. Different decorations are disjoint off z and meet G only at their respective bases. Suppose the union has no simple dyadic cycle. Require the one-defect comparison for the orders of the auxiliary graphs used. This holds if the union has order below the [one-defect minimum](terminal_comparison.md). In fact no larger order is needed.

## A test on arbitrary subgraphs

W sites are independent. One proof keeping the order bound is to take the two bases, their edge and their two poles. At a W used with just one bare edge, if its lead is one **move that edge** from before a to after r, so a becomes the base, r becomes a separate site and has an edge to z. Either way the W base has degree at least three. In this two-base test z has degree at least two. This would be a forbidden comparison.

Here and below, moving a lead preserves the simple passage prices between x and z exactly. The terminals and their incidence at z are on private sides. In particular a moved edge joins different vertices, duplicates no edge, and the vertex count does not increase. A simple cycle meeting a private pole uses a passage between its two exterior contacts x,z or is wholly in that decoration. Otherwise one contact must be repeated. The latter type contains no dyadic, the former replaces independently using the original lead positions, preserving simplicity and exact length. An intersection at x or z was already a visit of the auxiliary cycle. This justifies the comparison, including when two passages share z.

Put B = V(G) minus W, so D is a subset of B. Define
\[
             p(v)=|N_G(v)\cap W|+{\bf1}_{v\in D}\quad(v\in B).
\]
For any nonempty T contained in B keep its induced graph, all incident W sites with all their contacts to T, and the decorations at those W sites and the D sites of T. Move a lead only when a W site has one retained neighbor. Write c(T) for the number of resulting incidences at z. Each distinct W contributes at least one, at least two with two or more retained neighbors. Each D contributes one. All vertices other than T and z have degree at least three, and each v in T has degree precisely
\[
                           \deg_T(v)+p(v).
\]
Thus when c(T) is at least three these scores cannot all be at least three with just one possible score of two. When c(T) equals two they cannot all be at least three. This is a hereditary obstruction, not a comparison of formal weighted walks.

## Packing consequences

The values of p are at most two by the singleton test. Write \(B_j=\{v:p(v)=j\}\). If v is in \(B_2\), every B-neighbor u belongs to \(B_0\). Otherwise the two-site test has \(c\ge3\), even if one W contributes at both u and v. Two different \(B_2\) sites cannot have the same B-neighbor. Indeed the test on that two-edge path has only its middle score possibly two, with at least three incidences at z. In fact **every B-path between two different sites of \(B_2\) has at least two internal sites of \(B_0\)**. Its ends already have four incidences counted with multiplicity and none is counted more than twice there. Such paths require no upper bound on degrees or prices.

Let E contain every site of B whose bare degree plus its direct mark indicator is below three. Each vertex of \(B_2-E\) has at least one B-neighbor, and the disjointness just proved gives
\[
 |B_2|\le |B_0|+|E|,\qquad
              \sum_{w\in W}\deg_G(w)+|D|
                    \le |B|+|E|.
\]
In particular when W are bivalent and all unmarked sites have degree at least three, with D at least bivalent,
\[
                            3|W|+|D|\le |V(G)|.
\]
No factor for maximum degree or the total mass of the poles appears.


## Peeling and the singly served sites

In fact every nonempty T has some score at most two. If \(c(T)=0\), omit z, and if \(c(T)=1\), prune it as a leaf. In the latter case its one neighbor loses a single incidence, allowed by the comparison if all scores had been at least three. Peeling one vertex at a time gives
\[
          |E(G[B])|+\sum_B p\le 2|B|.
\]
In particular \(G[B_1]\) is a forest. The earlier neighborhood argument even gives
\[
 |B_0|\ge\sum_{v\in B_2}\deg_{G[B]}(v).
\]
Thus in that estimate E can be restricted to isolated sites of \(G[B]\) belonging to \(B_2\).

A site of \(B_0\) has at most two neighbors in any one tree of \(G[B_1]\) and two must be adjacent. Indeed close the tree path through that site. A two-edge tree path gives a square. A longer one has at least four \(B_1\) sites and all scores on the resulting cycle other than the \(B_0\) score are at least three. Those four contacts give at least three incidences at z unless one W supplies all four. In the latter case two at distance two on the path give a square with W. Thus only adjacent pairs are possible. There is at most one such pair at a fixed \(B_0\) site over all trees, since two triangles from different trees would give every score at least three.

In such a triangle two D sites would have a common bare neighbor. Any W serving both positive sites gives a square through the \(B_0\) site. In the surviving D,W or W,W cases each W necessarily has a single lead, since otherwise \(c\ge3\) already. The \(B_0\) site of such a triangle has no neighbor in \(B_2\), by taking that extra site with the triangle. All scores would be at least three.

## Actual labels

For a disjoint collection of the failed tests in a dyadic-free host, use the [physical split](folded_spacers.md) of r into the two real labels of a weak piece. Direct marks also have their actual labels. Suppose the tests in the copy with z meet the order comparison and all supports outside the labels are mutually disjoint and miss every label. Each forbidden score pattern forces a simple physical power path between **distinct** labels. Indeed first undo the moved leads. The dyadic cannot miss z, or lie wholly in one folded decoration. Its two edges at z give the actual label choices. Equal ends would already close a physical simple dyadic. The equal-price projection therefore charges at most \(O(|Y|)\) tests per power for the label set Y. This assertion needs no joint good fold.

If all the supports outside Y miss the optimal path packing A except at at most k sites **per test**, then each price is at most \((k+1)m/h+k+2\) where m is the packing order and h the number of paths allowed. Indeed off A a path has at most \(m/h\) sites by optimality. Cut the opening at its A visits, ignoring both labels. Consequently there are at most
\[
             O_k(|Y|\log(2+m/h))
\]
disjoint tests for fixed k. In particular if \(|Y|=O(h)=o(m)\) this is \(o(m)\). The same estimate holds with \(m/h\) replaced by a bound on off-packing path order. It does not by itself handle larger sparse label sets, or arbitrary intersections at high-degree sites.

All comparisons here are written proofs. There is no new Lean computation.
