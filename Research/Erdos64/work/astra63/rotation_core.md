# Rotating a longest path at a finite cubic minimum

The ambient graph H here is the **cubic** case of the [one-defect minimum](terminal_comparison.md#exact-reduction), including its tie-break. It is [3-connected](serial_reassembly.md#the-branch-without-a-bivalent-vertex). Assume H has no Hamilton cycle and take a globally longest path, keeping its starting vertex r fixed. The two extra assumptions are real restrictions. The argument uses no diverging sequence, upper cutoff on the order of H or comparison with a two-defect minimum.

Rotate at the moving end z about either neighbor y other than its predecessor. The neighbor is on the path by maximality. It is different from r, since a cycle through all path vertices would be Hamiltonian or could be extended to a longer path by connectedness. Write w for the successor of y. The move replaces yw by yz and reverses the suffix, with new moving end w. Take the entire component of path states under these two choices. It is a cycle since each move is reversible and gives one of two distinct neighbors. This is the usual [lollipop graph](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf#page=2) idea with the starting end kept out of all moves.

Let F consist of the edges that change membership and their endpoints. Let b be the number of bivalents in F. Call y a pivot for the move above. The following statements hold.

1. F is connected, has degrees two and three, and has odd order. Every edge belongs to a matching of F missing just one vertex. Each pivot can be the missing vertex.
2. The bivalent sites of F have one permanently used edge each. They are the ends of a fixed prefix from r and \((b-1)/2\) disjoint fixed paths pairing the rest. In particular b is odd and \(b\ge3\). For \(b=3\) the changing subgraph is an induced three-edge shore. Its order exceeds 31 by the [small classification](apex_order.md) and a short independent test below.
3. Take an inclusion-maximal set A for which deleting A leaves \(|A|+1\) odd components of F. Then A is independent and consists of moving ends that are never pivots. All components W of \(F-A\) are odd and factor-critical, meaning that deleting any one vertex of W leaves a perfect matching of W. Write \(b_A\) for the number of bivalents of F in A. Put
\[
           d_W=|E_F(W,A)|+|\{v\in W:\deg_F(v)=2\}|.
\]
Then
\[
             b=3+2b_A+\sum_W(d_W-3),\qquad
             d_W\ge3,\qquad d_W\text{ odd}.                     \tag{1}
\]
In particular \(b=3\) forces \(b_A=0\) and every W has exactly three edges to its complement in H. For \(b=5\) at most one W can have more, and even that one has at most five.
4. If \(d_W=3\) and W has more than one vertex, the three exterior edges of W have distinct ends there. **For every** exterior edge in F there is a path in W visiting all of W and joining the ports of the other two exterior edges. In particular a W with all three edges in F has spanning paths between every pair of ports. For \(b=3\) at least one W is nonsingleton.

## Unused edges of a state

Each move uses a two-edge walk from old to new end through its pivot. These walks concatenate, proving connectedness and minimum degree two in F. They omit r. Each moving end has both of its unused edges in F by the two choices. Every site in F is a moving end somewhere or is a pivot. At a pivot the third edge is currently used. Thus if a site has degree two in F its remaining edge must be used permanently, including when the site is sometimes a moving end. No vertex outside F changes any of its incident edges. The permanently used edges are a subgraph of a path. Its nontrivial components therefore have ends at r and exactly the bivalents of F. This gives the stated prefix and pairings. Sites on the original path outside F other than r are internal on these fixed paths.

In a state with moving end z the unused edges **in F** give degree one at each vertex except z, where the degree is two. Delete either edge at z from that unused graph. This gives a matching missing just its other end, the corresponding pivot. In particular F has odd order. Any edge of F is unused in some state and can be retained in the matching, by deleting the other edge at z if necessary.

The number of edges out of \(V(F)\) in H is at most b. Every nonempty proper vertex set in H has at least three edges leaving it. For b equal to three every bivalent of F must use its last edge externally. Consequently F is induced, and the fixed path between the other two bivalents has at least one interior site.

## Matching decomposition

Write \(a=|A|\). Such an A exists, starting with the empty set. For every vertex set U the number of odd components of \(F-U\) is at most \(|U|+1\) by the matching missing one vertex. At equality, each such matching uses every vertex of U to reach a different odd component, leaving one odd component containing its missed vertex. Indeed all but at most one odd component must have a matching edge to U. No matching edge can be internal to U or go from U to an even component. Since every edge is in such a matching and F is connected, U is independent and no even component is present. A vertex of U cannot be a pivot, so it has to occur as a moving end.

If W were not factor-critical there would be a vertex x of W with no perfect matching in \(W-x\). By [Tutte's theorem](https://courses.grainger.illinois.edu/cs598csc/sp2010/Lectures/Lecture7.pdf#page=1) there would be a set B in \(W-x\) leaving more than \(|B|\) odd components there, hence at least \(|B|+2\) by parity. Adjoining B and x to A contradicts inclusion maximality, since the resulting set still attains equality.

For each W,
\[
                        d_W=3|W|-2|E_F(W)|
\]
is odd. This counts every actual edge out of W in H, and twice each edge internal to W present only in H. Thus \(d_W\ge3\). Summing gives \(3a-b_A+b-b_A\), proving (1). When \(d_W=3\), W is induced in H and has exactly three exterior edges. A nonsingleton W has at least three vertices. Its complement has at least two vertices when A is nonempty, and when A is empty it is the exterior of F, which in this case includes r and the interior of the paired fixed path. Repeated ends on either side would allow moving one vertex across the cut to leave a nonempty proper side with fewer than three outgoing edges.

Choose one of the three exterior edges lying in F, from W to A. Take a state omitting that edge. If the moving end were inside W, both unused edges at it would stay inside W, since their other ends are pivots and no pivot lies in A. Deleting one of the two edges would give a matching missing a vertex in W but also using the omitted exterior edge. This contradicts the equality description, where no matching edge joins A to the component containing the missed vertex. Thus the moving end is outside. The path visits every vertex of W and starts outside, so has exactly two crossings. These are the other two exterior edges and the intervening segment is the claimed spanning path.

Finally if \(b=3\) and all W are singletons, F is bipartite between A and the singleton components, with all three bivalents on the latter side. Adding one edge joining any two bivalents gives a smaller graph with one remaining bivalent. The added edge joins two sites of the same color, so every new cycle is odd. This contradicts the one-defect minimum. In fact **any** proper bipartite three-port of this kind is impossible, since bipartite degree counts place all three bivalents on one side.

## One fixed link

For \(b=3\) write x for the first vertex of F after the fixed prefix and u,v for the two other bivalents. Remove the prefix before x and compress the fixed u,v path to one edge. In every state this gives a Hamilton path starting at x in \(F+uv\), always using uv, with both rotations at its other end available. Indeed the moving end never lies inside the fixed path and every unused option at it is in F. No rotation can break the fixed path. Reversal of a whole fixed segment commutes with compression. A pivot at x is allowed. The changing edges in the compressed orbit must be exactly F.

The [classification through order 31](apex_order.md) supplies nine labelled histories representing four graphs. In the triangle u,v are adjacent and no choice is possible. Indeed even without the three-edge cut argument, if uv were an edge of F it would have to occur in some state along with the longer fixed path, giving a cycle inside that state. On the other histories the [checker](check_rotation_core.py) tries each choice of x and every Hamilton path starting there in \(F+uv\) that contains the added edge. It explores both choices at each new state and tests the entire changing set. None succeeds. This is a computer-assisted exclusion conditional on the earlier classification. The checker also tests the matching statements on a separate set of path states without assuming dyadic exclusion.

## Two fixed links and seven independent exits

The b bound for one fixed link cannot simply be transferred to two. A relabelling of the small [rotation obstruction](rotation_barrier.md#the-skeleton) has changing edges
\[
                  12,23,67,45,17,36,25,47
\]
and fixed links \(3,8,9,4\) and \(5,10,11,12,13,14,6\), where the two-digit shorthand in the display uses only the vertices 1 through 7. The prefix ends at 1. Use the state
\[
                  0,1,2,3,8,9,4,5,10,11,12,13,14,6,7
\]
with 0 the last prefix site before the fourteen-vertex tail J. The tail alone has simple cycle lengths \(5,6,7,9,10,11,12,13,14\). There are eight rotation states. Its missing incidences, once the prefix is attached, are at \(U=\{8,\ldots,14\}\). All moving ends are cubic. This example by itself is far from full minimum degree.

If this is a suffix with those fixed links in H, there must be **seven** paths from U back to the earlier prefix, internally disjoint from the original longest path and from one another. The first step of each is the extra incidence. Their lengths in the order \(8,\ldots,14\) are bounded respectively by
\[
                           2,2,2,3,4,3,2.
\]
At least six of the earlier prefix endpoints are distinct, since only r has room for two.

Indeed the minimum distances along the rotated paths from these seven sites to the moving end are at most \(1,1,1,2,3,2,1\), as follows by listing the eight states. Any path from such a site internally and finally off the original vertex set has length at most the corresponding distance, since it could replace that suffix. An ear with both ends on the path and interior off it has length at most the distance between its ends in **every** state.

The small check rules out every added chord between two sites of U by simplicity or an actual dyadic. It also rules out every length-two ear there, by the distance test or an actual dyadic. No off-path component can see two sites of U. An ear of length at least three with an end in \(\{8,9,10,14\}\) would violate the suffix bound on deleting its last edge. Between two of \(11,12,13\) it would violate the pair bound on their common link. Thus each spare edge goes directly to the earlier prefix or to its own outside component. Such a component has another contact because H has no bridge. That contact can only be on the earlier prefix. Take a path to it and apply the suffix bound up to the last step. This proves the assertion.

The attachments can still be far apart along the earlier prefix. They need not yield a prescribed return length. The following is a separate limitation on trying to shorten J.

## Exact preservation inside a replacement

For a general test retain the eight labelled boundary incidences of J, namely the one at 1 to the prefix and those at U. Allow omitting at most one. Require a distinct vertex in the replacement per retained incidence, joined by the old external edge. The remaining graph outside J stays unchanged. This is a local test on labelled incidences and assumes no further information about the exterior.

For every family of disjoint paths in the replacement pairing a nonempty subset of its boundary sites, require a family in J with **the same pairs and the same total length**. The replacement is itself simple and dyadic-free. This is sufficient for exact lifting. A crossing cycle decomposes into disjoint internal paths and an exterior system. Keeping the pairs preserves connectivity and using disjoint paths preserves simplicity. Their total price preserves the length. An ambient minimum could therefore be reduced if the new order were smaller and the degrees qualified.

There is **no** such replacement of order at most 13 under the following degree rules, even testing just individual paths. Each port needs degree at least two internally, and all other replacement sites need degree at least three. If all eight incidences are retained, one of these requirements can be relaxed by one. Otherwise charge the omitted incidence as the one deficiency in the exterior. This matches the cubic, one-defect budget. Higher degrees in the replacement are allowed.

Here is the exhaustion in [check_rotation_replace.py](check_rotation_replace.py). Adjacent ports must have a length-one path in J, so are among the five pairs on the two chains \(8,9\) and \(10,11,12,13,14\). Two ports at a common neighbor must be one of the pairs
\[
                              (10,12),(11,13),(12,14).
\]
This list is triangle-free. Each extra vertex therefore sees at most two ports, and the same pair cannot be used twice, including at old ports, by square exclusion. Enumerate the retained edges among the ports and the pairs using extra vertices. Additional single contacts are an arbitrary multiset satisfying the port lower bounds with room left for isolated port neighborhoods. Permuting the extra vertices has no effect. Finally decide the edges between the extra vertices one row at a time. A forbidden cycle or unavailable single path already present cannot be removed by further insertions. A finished degree deficit cannot be repaired by later rows. These are all the pruning steps. The check has 119 initial choices, 59 surviving initial assignments and 2,274 tested rows.

There is a different conditional test for a bipartite exterior. Write the color of each exterior end on its corresponding port. In a cubic H the counts of the eight ends in the two parts differ by a multiple of three, by subtracting the degree sums in the exterior. Up to reversal there are 43 assignments, with splits \(1+7\) or \(4+4\). In a crossing cycle the external edges contribute even total length and the parity inside the exterior is the sum of the colors of the used ports. It suffices to match internal systems only when this gives even total length. The program tests all labelled seven-cycles on seven of the ports and all disjoint triangle and five-cycle choices on all eight. Each of these 3,552 choices fails for every such coloring already on a single path.

These failures concern sufficient tests. A given exterior can have further restrictions beyond parity, including the absence of particular path lengths. A replacement could also change the exterior, change the interface, or lift a new cycle to a *different* dyadic length. None of these is excluded.

## Reproduction

~~~sh
python -B check_rotation_core.py
python -B check_rotation_replace.py
~~~

Run with assertions enabled, Python 3.10 or later, with [apex32.txt](apex32.txt) present. [Core receipt](check_rotation_core.txt) and [replacement receipt](check_rotation_replace.txt). The first checker also exhausts completions on 6, 8 and 10 vertices of a labelled path with a starting leaf and all remaining vertices cubic. It tests the orbit, matching and tight-set rules, without any ambient connectivity or girth assumption for those tests. The order-31 exclusion uses the earlier classification. These are finite checks, with no formal verification claimed. The general matching proof is independent of the experiments.
