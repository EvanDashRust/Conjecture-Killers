# Order bound after a cut meeting every long cycle

29 December 2026 UTC. This is an order version of [the off-cut path theorem](cut_path_bound.md), subject to its inputs. We first bound the depth separating branches with many exits to the cut and then use the [treedepth theorem of Briański, Joret, Majewski, Micek, Seweryn and Sharma, Theorem 2](https://arxiv.org/pdf/2211.11410#page=1). Each 2-connected block has an elimination forest with at most its circumference many levels. Restrict such a forest to an induced subgraph by keeping the closest remaining ancestors. Edges still join comparable sites, so at the start of a level each surviving component contains at most one site of that level. Bridges need just two levels. No upper degree bound is used.

Use the assumptions of that theorem. A finite simple 2-connected dyadic-free G of order at most the one-defect minimum N has a nonempty cut A of a sites, including every site of degree below three. Suppose \(G-A\) has circumference below \(L\ge4\). Then
\[
                          |G|\le a\,2^{O(L\log_2^2(2L))}.                  \tag{1}
\]
In particular any maximal packing of vertex-disjoint cycles of lengths at least L covers at least \(|G|2^{-O(L\log_2^2(2L))}\) sites minus the original number of deficient sites and at most one extra site. For an ordinary two-terminal body include its two real terminals in the cut. The implicit constants are absolute and unevaluated.

The distinction from enumerating the ball of an arbitrary representative path is the price of **all paths taken together** in (1) of the preceding note. Write \(B=B_L\) there, rounded up. Take a maximal disjoint family of paths of \(2B\) vertices in \(G-A\), and let S include A and all their vertices. As there it has size \(O(aB)\). Pad to at least two sites if needed. In \(Q=G-S\) every path has fewer than \(2B\) sites. If Q is empty we are done.

## Count the branching toward actual labels

Use the block-site incidence forest of Q with one real node per actual site (including singletons) and one center per block including bridges. Root each component at any real site. The real depth is the number of centers on the forest path to the node. It is below \(2B\), since concatenating physical passages in the successive blocks takes at least one edge per such center. Distinct blocks on one forest path intersect only at their consecutive common sites.

For a real node v let \(Q_v\) be its entire descendant subgraph including v. Call v heavy when at least three edges go from \(Q_v\) to S. This includes edges from v. Heavy real nodes form an ancestor-closed set Y.

Keep \(Q_v\) and its incidences to S, merging the encountered S labels to one z. A duplicate gives a length-two opening. Otherwise z is full. Every real site except possibly v is full. If v is a leaf, prune it; the remainder is nonempty and at most one neighbor loses one incidence. Indeed a leaf v cannot have its only neighbor at z in this case, by connectedness and the three incidences. The order before pruning is at most \(|G|-|S|+1<N\). Thus a dyadic occurs and gives an actual opening at two different S labels, since every other cycle is old. The price is at most \(2B+1\), as the interior is a path in Q.

At a given real depth the descendant sets are disjoint. The projected openings therefore cost \(O(|S|\log(2B))\) at each depth, by [fixed-power projection](two_direction.md#two-local-comparisons), including repeated neighbors and price two. Hence
\[
                    |Y|=O(B|S|\log(2B)).
\]
A long unary part is charged only once at each level, without multiplying the charges for different levels.

## Bound a light descendant subgraph

Let u be any real node outside Y. All descendants are light, with at most two incidences to S in their whole union. For every child block of any such real node, all its descendant real sites together must send an edge to S. Otherwise those sites are full with only their joint outside, contradicting the one-defect comparison by restoring and possibly pruning the joint. The joint is not included in this count of incidences. At one depth the descendant portions of different such blocks are disjoint. Thus at most two block centers at each depth in the subtree of u need be counted.

In each such block only the parent site and at most two other sites can have degree below three. Any other loss comes from a child site with an incidence to S or another child block. Each consumes a different incidence to S in that descendant subtree. Every block admits the elimination bound above. Mark its at most three deficient sites. Every nonempty block here has a deficient site by strict order. The 2-degenerate component count of [the preceding proof](cut_path_bound.md#from-paths-to-order) applies inside the block with the marks retained. Use the restricted elimination forest off the marks with at most L levels. Adding a level at a time at most triples the marked count plus one. Hence each such block has order \(O(3^L)\), and
\[
                        |Q_u|=O(B\,3^L).                  \tag{2}
\]

## First light sites

Let U be the set of light real nodes with no earlier light real ancestor. Every light vertex belongs to exactly one of their descendant subgraphs. In \(Q-Y\) every component on U alone belongs to a single block, or is a singleton. Indeed two first light sites cannot be ancestor and descendant. The forest path between any two that remain connected cannot use a heavy real node. Thus they have the same parent block if distinct. The remaining vertices of \(Q-Y\) are attached in private descendant portions at individual sites of U. A simple path with distinct ends in U cannot enter such a portion internally.

Use G with \(S\cup Y\) marked. Take the union of the restricted elimination forests on the components of **the induced graph on U**. It has at most L levels. After marking all previous levels, two different next-level roots are in different components of the whole unmarked graph. Their subtrees in U are incomparable, and no discarded light descendant portion can connect them. The [physical component count](cut_path_bound.md#from-paths-to-order) thus gives
\[
                       |U|\le (|S|+|Y|+1)3^L.
\]
By (2),
\[
     |G|\le |S|+|Y|+\sum_{u\in U}|Q_u|
                    =O\bigl(a B^3\log(2B)\,3^{2L}\bigr).
\]
Since \(\log B=O(L\log^2(2L))\), this proves (1). At no stage do we assume a bound on degree at an original cut site, at the receiver of a power opening, or at a block that has many first light sites.

This also gives a packing statement in reverse. For growing \(|G|/a\), the graph outside any cut including the deficient sites has a cycle of length at least \(\Omega(\log(|G|/a)/\log^2(2+\log(|G|/a)))\). Unlike an order-free assertion about one specified finite witness, (1) does not give a bound if the cut size may grow proportionally with the graph.
