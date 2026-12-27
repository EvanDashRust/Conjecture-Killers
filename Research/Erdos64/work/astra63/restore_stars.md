# Two simultaneous stars at a cubic minimum, with bounded exceptions

This answers one part of the [two-star obstruction](two_stars.md). That obstruction is to oddness with every **scalar** invariant series. Here selected physical paths themselves are marked in a [word series](colored_forests.md). The conclusion is stronger on the forest side than in the final path partition. It does not imply a prescribed alphabet with zero exceptions.

## Statement

Let G be a simple cubic 3-connected graph without dyadic cycles. Use two different vertices v,w in one of the following cases.

* They are adjacent and their edge is not in a triangle.
* Their distance is at least four and the two seven-site patterns of [the finite incidence exclusion](closed_poles.md) are absent. This absence holds in the no-defect cubic branch of the actual one-defect minimum with the stated preference. For this second case one may more weakly assume just the local exclusions at the particular sets used below.

Prescribe each star as a simple two-edge turn and its remaining edge a singleton. At adjacent sites the prescription uses vw as the common singleton. In the second case choose the two turns independently.

There is a normal partition of all physical edges into simple paths, with one endpoint per vertex, containing both prescriptions. **All but at most nine other paths** in the adjacent case, or **fifteen** in the distant case, have lengths in
\[
                         1,2,3,5,9,17,\ldots .                   \tag{1}
\]
There is no price bound on each exception. For the intermediate forest result below the number of exceptional components is at most three or five, and prescribed connecting paths occupy actual consecutive positions in that forest. No order or size estimate is being substituted for an exact cycle comparison.

## The residual graph and a forest evaluation

Delete v and w, leaving the connected W. Its degree-two sites, here called roots, are precisely the four or six remaining neighbors of the removed sites. They are distinct by the hypotheses. All other sites of W are cubic. Write \(2k\) for the number of roots. A normal partition of W must use each root internally and never as an end. Thus on restoring the chosen turns and singletons each root receives its one required end, as do v,w.

Use a reversal-symmetric unit word weight A on vertex words, with singleton value one. Suppose its cyclic transform, defined by [the circular cut rule](colored_forests.md#the-word-calculation), vanishes on each actual simple cycle of W. Write \(B=A^{-1}\) for its concatenation inverse. Consider the following weighted sum.

* Take a spanning linear forest D in W with complementary edges F forming a forest. Each tree of F must have at most one root and every rootless tree must have even order. Isolates are included in these rules.
* Give each component of D the A weight of its vertex word, including singleton components. Multiply across components and sum over D in characteristic two.

The sum equals
\[
             \sum_{\mathcal P}\prod_{P\in\mathcal P} B(\mathbf v(P)),     \tag{2}
\]
over vertex-disjoint simple paths pairing any subset of the roots, including the empty family. The paths can pass internally through unused roots. To see this, sum the marked forest test over all possible terminal subsets of the roots. For fixed D and a forest F, the number of terminal subsets satisfying the component parities is odd exactly under the two tree rules. Each tree with at least two roots gives an even number of choices, each with one root gives exactly one, and a rootless tree must have even order since all its sites are cubic. The total terminal count is even by summing the parities over the trees. Equivalently first choose a subset of F to adjoin to D. Its resulting odd-degree set must be contained in the roots. On the resulting selected graph the open portions are simple paths and cycles, since only degree-two roots can have odd selected degree. Each cycle needs at least one marked joining edge and cancels by the cyclic hypothesis. All cuts of the open portions into consecutive nonempty vertex words are permitted, giving (2).

## Choosing the initial linkages

Write \(Q_i\), \(1\le i\le k\), for vertex-disjoint oriented paths in W with ends \(a_i,b_i\) pairing all roots. We will use the following conditions.

1. There are no edges between two different starts or between a finish and a different path's start. Each \(a_i,b_i\) is nonadjacent unless \(Q_i\) itself is that one edge.
2. Put \(K=W-\bigcup V(Q_i)\). At a start there is only one incidence besides its first path edge. If this reaches K, call its neighbor there \(x_i\) a live site. All live sites are distinct.
3. If there are three live sites, they do not form a triangle.

Here are the actual choices. Roots in opposite stars are nonadjacent: in the adjacent case an extra edge gives a square, and in the distant case a path of length three between the centers. Roots on the same side cannot have a common neighbor in W by square exclusion. In particular among the roots in either side there is at most one edge.

If one side has no adjacent roots, use that side for the starts and take disjoint paths to the other side, in any matching. For adjacent v,w these follow from two internally disjoint v,w paths off vw, since deleting an edge from a 3-connected graph leaves a 2-connected graph. For distant v,w take three internally disjoint v,w paths. In both cases the available incidences force use of all the roots exactly once. Conditions 1 and 2 hold without any further freedom. In the distant case, three live sites forming a triangle would give the seven-site graph with that triangle, the three starts and their common center (mask 380208). Each start has a third edge, the first edge of its own path, to the exterior of these seven vertices. This is the first excluded pattern.

If each side has an adjacent pair of roots, take those two edges as \(Q_1,Q_2\). For the adjacent case this suffices as a pairing. In the distant case join the remaining two roots by a path \(Q_3\) avoiding both triangles, starting on the first side. To see it exists, contract the two disjoint triangles to vertices in G. Each has three distinct exterior neighbors by square exclusion. In this case the two triangles have no joining edge. The contraction of a triangle with distinct outside neighbors preserves 3-connectivity: if its representative survives the deletions project old paths, and if it is deleted with at most one other site, every remaining component must have at least two edges to the old triangle. Otherwise deleting the unique contact on the triangle, if any, together with that other site would disconnect the original. The three external incidences cannot serve two components. The second contraction has the same property, since no vertex of one triangle has a neighbor on the other. Deleting both representatives proves the needed connectivity.

Orient \(Q_2\) to avoid a repeat with any live site of \(Q_3\), then orient \(Q_1\) to avoid a repeat with the live site of \(Q_2\), if present. For each two-end choice, two available live neighbors would be distinct by the common-neighbor test. The starts of \(Q_1,Q_3\) already have distinct live neighbors whenever both are present. This also works with no \(Q_3\), omitting the first restriction. If three live sites make a triangle, the first center, the starts of \(Q_1,Q_3\) and their two live sites make a pentagon. It has triangles on two vertex-disjoint sides (the original first triangle and the live triangle), the other excluded seven-site graph 439472. All three conditions follow.

## Forcing the linkages in (2)

Let \(A_0\) be a reversible unit word weight with singleton one and zero transform on the actual cycles of W. Put \(B_0=A_0^{-1}\). A concrete choice follows shortly. For each i introduce an independent variable \(t_i\), and set \(M_i=1+t_i[Q_i]\). Here 1 is the weight on the empty word alone, and the bracket is the indicator of the **entire oriented vertex word** of \(Q_i\), zero on all other words. Put
\[
       M=M_k\cdots M_1,\qquad A=M A_0 M^*,\qquad
       B=(M^*)^{-1} B_0 M^{-1}.
\]
Each \(M_i\) has zero cyclic transform on actual simple cycles. A circular segmentation using its nonempty term more than once would repeat a site. Using it once would require the one edge closing \(Q_i\) to a simple cycle, impossible by condition 1. The same applies to the reversed words. By the [additive product rule](colored_forests.md#the-word-calculation), A therefore meets the hypotheses of (2). All words marked here have order at least two.

Take the coefficient of \(t_1\cdots t_k\) in (2). Each \(Q_i\) must appear as a whole block in one path, with \(b_i\) at the outer end. Indeed two consecutive such marked words on the same side of \(B_0\) would require an edge between a finish and a different start. Each path therefore contains at most one marker on each side. A path bearing only one marked word must end at its other end \(a_i\), since every other root occurs already in one of the other words, and every path and the whole family are vertex-simple. No unmarked path can remain. Two marked words on one path are joined by a simple path from \(a_i\) to \(a_j\) with open interior in K. Its interior word contributes \(B_0\). Conversely every such joining path works with the other marked words taken separately. Unoriented paths are counted once: the choice of reading direction just interchanges the prefix and reversed suffix roles. Since \(k\le3\), there can be at most one joined pair.

Consequently the coefficient is
\[
                  1+\sum_{\substack{i<j\\ x_i,x_j\ {\rm live}}}
                         \sum_{R:x_i\leadsto x_j\ {\rm in}\ K}
                                      B_0(\mathbf v(R)).         \tag{3}
\]
There is no term from a direct edge between starts, and no singleton interior, by conditions 1 and 2. The distinction between the interior word and the whole word is essential.

## Getting a nonzero coefficient despite the joined terms

Write \(T=z+z^2+z^4+\cdots\). We can arrange a nonzero coefficient in (3) with at most two more marked portions in the forest evaluation.

* If no two live sites communicate, use \(A_0=1+T\) by order. Then (3) is one.
* If just two live sites communicate with one another, with any third isolated from them, use the [two-color rule](colored_forests.md#the-word-calculation) on \(B_0\), choosing the order series \(T/z\) and marking just one of those two sites red. Thus \(B_0\) on any word with those two different ends is zero. Its inverse is a permissible \(A_0\), since inversion preserves the cyclic transform in characteristic two. The underlying order series of \(A_0\) away from the one red site is \(1+T\).
* Otherwise all three live sites communicate. Choose an ordered pair \(x_i,x_j\) with a shortest route R between them avoiding the third live site \(x_l\), such that \(x_j\) is not adjacent to \(x_l\). If any live sites are adjacent, take such an edge with its last site having no further live neighbor, possible by condition 3. Otherwise use a pair of minimum mutual distance in K. Thus the whole word of R cannot be closed to a simple cycle by one edge.

  Use the same two-color rule on a weight \(B_*\), with baseline \(T/z\), this time marking only \(x_l\) red. Set
  \[
           N=1+u[R],\qquad B_0=N B_* N^*,\qquad A_0=B_0^{-1}
  \]
  with a fresh variable u. These again have the required transforms on W: an edge joining the ends of R would already be in K, and the one-edge case cannot close a simple digon. The coefficient of u in (3) is one. A term using that marker starts, up to reversal, with the whole word of R. Ending at \(x_j\) forces exactly R and the remaining word is empty, of weight one. To reach \(x_l\) it must go on to a new site y besides the predecessor at \(x_j\). Such a site differs from \(x_l\) by choice of the orientation of R. The remaining nonempty word from y to \(x_l\) has different-colored ends and contributes zero.

By the equality (2), taking the indicated coefficient on the linear-forest side leaves an odd number of contributing terms. Choose one. Every \(Q_i\) is an end segment of a path of D starting at \(a_i\), by the positions of its marking factors and the absence of consecutive such markers on the same side. Some paths may carry two of the words at opposite ends. The optional word R also occurs contiguously, now in the factors of \(A_0\) if it was used. Every component of D except those with a chosen word or containing the one red site has **order a power of two**, since away from them the weight is \(1+T\). This bounds the exceptions by three or five as asserted on the forest side. It is an existence statement about a single actual spanning linear forest and its complementary forest satisfying the tree constraints in (2).

## From a marked forest to simple paths

First work with open trails, allowing repeated vertices. For a fixed D, let each nonroot choose one incident F edge to send outward, each root choosing none. Require every F edge to be used from at least one side. A doubly directed edge makes a singleton. A singly directed edge supplies the tip at its head to the corresponding D path. A site in W has \(2-d_D(v)\) incoming singly directed edges. Thus the words of D are precisely the internal sequences of nonsingleton trails. For a singleton D component concatenate its two received edges. The two tips on any one internal sequence must be distinct as no site sends twice. No tip edge is repeated. This procedure permits a tip to land back on its own internal sequence as an endpoint.

Conversely, in an open-trail partition with the required ends each site of W appears internally exactly once, since all degrees are two or three. Thus no internal sequence has any repetition. Its peeled graph is just such a D. The number of orientations at a tree with one root is one, directing toward the root. At a rootless tree it is its order minus one, by choosing the doubled edge. These counts are odd on the permitted trees.

For the parity argument we must include all F, before taking this orientation count. A component with b roots has \(n-b-m\) doubled edges for order n and size m. Thus any remaining possibility has zero orientations or is a rootless unicyclic component with two orientations, which cancel. The count in (2) therefore also equals the weighted count on the unrestricted open-trail partitions of W, using the internal words as weights and each singleton weighted one.

Take the indicated coefficient and expand by which trails receive each variable. Call the at most three or five trails receiving markers or containing the red site internally exceptional. All other nonsingleton trails have lengths from (1). **One can require every nonexceptional trail to be simple at this stage.** Indeed group by the edge set and endpoints of each trail, by the allocation of variables and by the transitions in the exceptional trails. Whether a site is internal to a given trail is determined by that edge set and its endpoints in a subcubic graph. The weights on the other trails depend only on lengths. Any nonsimple one therefore cancels by the same even transition count as in [complementary forests](forest_turns.md#removal-of-nonsimple-trails). This cancellation is not applied to a marked word, which could change on reversal of part of a trail. The resulting choice in the trail calculation need not have the same D or even a forest F as the previous choice in the forest calculation.

It remains to repair at most twice the exception count of repeated endpoints. The following local argument uses the structure of W. Its root subgraph is a matching with possible isolates because there is at most one adjacent pair on each side. In particular no cycle of W contains only one cubic site: the other sites would need to be exactly two adjacent roots, and these would already share their removed center as well as that cubic site, contrary to square exclusion.

Take a nonsimple open trail with a repeated endpoint x and other end y. Read it from x up to its next visit to x. This is a simple cycle, since no site occurs twice internally. There is a cubic site z on that cycle different from x,y, or there is one on the analogous cycle from y in the reverse reading. To check this, if the first cycle has no such site it must visit y, by the preceding one-cubic-site exclusion. Then y too is repeated. The two cycles cover the whole trail, consisting of three internally disjoint x,y arms. If neither cycle provides z, all their internal sites are roots, and the full trail exhausts a connected component of W. Since W is connected, there would be four or six internal sites, distributed with at most two per arm. In the six-site case the three adjacent pairs cannot occur among the roots. In the four-site case the possible arm lengths, after sorting, are \(1,3,3\) or \(2,2,3\), each giving a square. This proves the claim.

Use the direction giving z. The site z is the endpoint of another trail, with other end w. Join that trail at z to the arc of the first cycle going to x and avoiding w. Such an arc exists since w differs from x,z. Use the other arc from z to x followed by the remaining old tail from x to y as the second new trail. These are real edge-disjoint trails with the same four distinct endpoints in a new pairing. There is no new repeated endpoint. Indeed z was not internal to its other trail, and that trail cannot have an internal site on the cycle, whose incidence pairs were already used there. The choice of arc avoids a new visit to w. An old repetition of y may stay but none can be introduced. The repetition of x is gone. No edge is lost.

Repeat until all paths are simple. Each switch uses one trail with a repeated end and can therefore bring at most one previously unaffected trail into the exception count. There are at most two switches per initial exceptional trail in total, so at most nine or fifteen final paths need unrestricted lengths. The indicated star paths are now restored unchanged. This proves the opening statement. The final paths are not asserted to retain all the marks of the forest calculation.

### Exact limitation

The simultaneous prescribed local paths are literal. The other paths of unrestricted length cannot be omitted when making a subsequent arithmetic comparison. The proof exploits the first nontrivial polynomial coefficient, and neither asserts oddness for two stars in a uniform scalar alphabet nor obtains a dyadic cycle. The [relaxed example](two_stars.md) illustrates why the new degrees and nonuniform word freedom matter.

Run `python -B check_restore_stars.py` for the [finite controls](check_restore_stars.py) and [receipt](check_restore_stars.txt). They test the separation of marked roots, parity extraction on the residual words, and rerouting of repeated ends. They do not assume the existence of a cubic counterexample.
