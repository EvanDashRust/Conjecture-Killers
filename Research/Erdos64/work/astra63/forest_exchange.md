# Exchanges at the center of a path in a complementary forest

Use [the induced-forest identity](induced_forest.md), with empty terminal set, in a nonempty finite subcubic graph G with a cycle and no simple cycle of length \(4,8,16,\ldots\). There is an odd number of configurations, counting the chosen links. Write I for the induced forest and call a vertex in I receiving at least one of the chosen links **occupied**. A path in the complement has order \(2^k-2\). Its two ends send one link each to I. Each component of I receives an even number. We derive two different extremal tests, with no assumption that the same choice satisfies both.

## Minimizing the lengths after maximizing I

Choose a configuration maximizing \(|I|\), then minimizing the sum of the squares of the orders of the outside paths. **Do not** discard even link multiplicities before taking this extremum. Let
\[
       P=v_1,\ldots,v_n,\qquad n=2^k-2,\quad k\ge3,\qquad
       a=v_{n/2},\quad b=v_{n/2+1}.
\]
By [the midpoint test](induced_forest.md#actual-constraints-on-a-maximal-choice-of-i) there are neighbors x,y in I of a,b respectively, belonging to one tree C of I. They may coincide. Let Q be the tree path from x to y.

**Every edge of Q has an occupied endpoint.** In particular the vertices of C that are outside the chosen link targets form an independent set on Q. Each interior vertex of Q occupied by a link has exactly one such link, and has degree exactly two in C.

Indeed suppose cd is an edge of Q with neither end occupied. Move a,b into I and remove c,d. The graph induced on \(I\cup\{a,b\}\) has exactly one new cycle, consisting of Q and \(xaby\). Removing c,d breaks the cycle. Its remaining vertices are connected, and the components formerly attached to the cycle at a site other than c,d stay with them. Call this the main tree. At c and d there can be at most one detached tree each because two incidences have already been used on the cycle. This works even when c or d is an endpoint of Q.

Keep the original links. They miss c,d. Keep the two residual parts of P as paths of order \(2^{k-1}-2\), sending their new ends to a,b respectively. Both arrivals land in the main tree. Keep cd as a two-site outside path. For c choose its link to its detached tree if that tree exists and has an odd number of original arrivals. Otherwise use the remaining cycle edge from c to the main tree. Make the same decision independently at d. Every detached tree receives even total, and the total over all pieces of C has increased by four. Thus the main tree also has even total. The edges are genuine, and the outside paths have disjoint vertex sets. The new configuration keeps \(|I|\) but
\[
                        2(n/2-1)^2+4<n^2 .
\]
This contradiction proves the assertion.

Let r count all outside paths. The union of all these Q's has at most \(4r\) different **edges**. Indeed at most \(2r\) sites in I receive links, and each such site has forest degree at most two. This bounds the union without counting repeated tree edges more than once. If x and y differ then their distance cannot be one since that would close a square. Hence Q contains an occupied vertex, and \(d_C(x,y)\le4r\).

## When the two midpoint neighbors coincide

Assume \(x=y\). There is a triangle \(a,b,x\), and x has at most one additional neighbor. It cannot be adjacent to either end of P, since the first or last half together with the edge from x to its end and the corresponding middle edge would close a dyadic of length \(2^{k-1}\). This calculation applies whether or not the end would use the indicated edge as its chosen link.

In fact x is unoccupied. A chosen arrival would use its last incidence, leaving x isolated in I with exactly one arrival, impossible. Each end of P must have **two neighbors in I in one tree**. To see this, first remove x from I. It is isolated or a leaf there, and it had no arrivals. Forest components therefore still have even numbers of arrivals. If the first end \(v_1\) has at most one neighbor in each remaining tree, adjoin \(v_1\) to the forest. This preserves acyclicity, as the graph is subcubic and the path successor is still outside. In place of P take
\[
                         v_2,\ldots,a,x,b,\ldots,v_n .
\]
This has the original order. Send its initial end to \(v_1\), replacing the old link from \(v_1\) into one of the merged trees. All counts in the new forest are even. The new path has midpoint pair x,b. But all neighbors of b are outside the new forest: its former neighbor a, its old path successor, and x account for all three incidences. This contradicts the midpoint test at the new configuration of the same maximum \(|I|\). Reversing P treats the other end. Since x was not an end neighbor, this proves the claim for the original I as well.

## A different extremum that retains odd link counts

Now keep only the choices of I and the outside paths for which the number of allowed link assignments is odd. There is at least one by the induced-forest identity. An exact criterion uses a graph J containing I and all outside path **ends**. Keep \(G[I]\) and **all** edges from an end to I, including both options where two are available. Do not include edges between ends. Require:

* every end sees I,
* J is a forest,
* every component of J contains an even number of ends, counting each end once even if it has two choices.

Indeed contract each component of \(G[I]\). A forced end is a leaf, and a two-choice end subdivides one edge in the graph of choices, including an underlying loop in the case of two options to the same tree. Cycles in that graph give binary toggles preserving all parities. In its absence the assignment is unique when feasible, by determining the last remaining incidence at each leaf before deletion. The remaining feasibility condition is one even total per component: the number of forced ends plus the number of two-choice ends there. This is exactly the criterion above.

Maximize \(|I|\) **among these odd choices only**. The two preceding exchange claims concern the earlier extremum and are not used at this one. Now on each outside path P of order \(n\ge6\) the four central sites
\[
                 v_{n/2-1},\quad a,\quad b,\quad v_{n/2+2}
\]
obey the following test. Either there is an edge from the first of the four to b or from the last to a, or there are two incidences of the four into the same component of J. Count incidences to I from any of the four, and incidences to old path ends only from a,b.

Indeed move a,b into I and turn the first and last of these four into new outside ends. The old ends stay ends on the two new paths. Thus the whole four-site path joins J. The only possible extra edges within the four are the two listed above, since the outer pair becomes two ends. In the absence of either obstruction the path joins distinct old trees or stays separate. It introduces two ends, so every component still has even total. All ends see the new I. This contradicts maximality among the odd choices.

## More than one cut

At the **first** extremum, even without the secondary preference, there is a simultaneous obstruction on each path. Write \(n=2^k-2\). Take any ordered composition \(2^{k-1}=t_1+\dots+t_j\) into powers of two including one, with \(j\ge2\). At each proper partial sum h move \(v_{2h-1},v_{2h}\) into I. The induced graph on I with these new sites must have a cycle.

Indeed the residual parts have orders \(2t_i-2\), with the zero parts omitted. Retain each previous endpoint link where its end stays outside. When lost, the former link joins its two sites in the new induced graph. Each new end uses its edge to the adjacent inserted pair. For a maximal consecutive run of inserted sites in the interior, both neighboring ends send links there. At a run reaching one end of P, one new link arrives and one old arrival in that same merged component is lost. For a run covering P, both old arrivals disappear in the same new component. Thus if the enlarged graph were a forest, every component would have even total and this would be a larger admissible choice. In particular for \(k\ge3\) one may use the two cuts at one quarter and three quarters, neither using the midpoint pair.

These are necessary conditions on the subcubic reduction. They neither show that every optimum admits such a move nor promise an odd choice at the unrestricted optimum.

## Independent controls

Run `python -B check_forest_exchange.py` for [the construction test](check_forest_exchange.py) and [its receipt](check_forest_exchange.txt). The script builds actual subcubic supports with possible extra degree-two vertices, verifies the entire induced forest after each move and rechecks every sending link and component parity. The 1,844 edge exchanges include 1,208 detached trees of odd original arrival count. The triangle tests use orders through 510, and the composition tests cover every ordered power composition at half-sizes through 16 on two types of support. These local move tests do not need dyadic avoidance. They give no success claim on a graph where every attempted insertion is cyclic.
