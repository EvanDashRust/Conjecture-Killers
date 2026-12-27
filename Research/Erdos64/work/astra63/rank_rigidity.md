# Rigidity at the protected rank threshold

This is a finite strengthening of [Vivian 304](https://github.com/EvanDashRust/Conjecture-Killers/blob/5d68107a58fe51b80f24e8fd8333d01952ae69d6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-304.md). It uses the same **first** extremum of the [induced-forest test](induced_forest.md#actual-constraints-on-a-maximal-choice-of-i) and [forest exchanges](forest_exchange.md). The conclusions apply to subcubic graphs admitting that configuration, including a hypothetical dyadic-free cubic graph. There is no growing-order assumption.

Two new points are that the parity repair can run on a cyclic choice graph, and that equality in the protected rank bound usually fixes **one orientation of an entire path**.

## The split and a wider exchange

Take an induced forest on I. Cover the remaining vertices by disjoint simple paths P of orders \(2^k-2\), sending one link from each end to I, with an even number into each tree. Maximize \(|I|\), then minimize the sum of squares of the outside path orders. Use all configurations, before any parity cancellation.

For each P let \(t=2^{k-1}\). Split t into an ordered sum of powers of two at least two, possibly the one-part sum. At each proper partial sum h adjoin \(v_{2h-1},v_{2h}\) to I from the path in its displayed order. Write A for all inserted sites, b for the number of inserted pairs, and \(F=G[I\cup A]\). Take \(b>0\). No old end moves. Each residual path has order twice the corresponding part minus two. Retain the old links and send the two new ends by actual edges to each inserted pair. These base links give even total in each component of F. Each new site has degree at most two in F, with one incidence reserved for a new arrival.

Let \(R\subseteq I\) have a perfect matching in \(G[R]\) and \(|R|\le2b\). Put \(J=V(F)-R\) and take the matched edges of R as additional outside paths of order two. All these paths are actual, distinct and disjoint. The precise requirement for this particular replacement is

1. \(G[J]\) is a forest.
2. Each outside end has a neighbor in J. In the graph on J and all outside ends, retaining precisely \(G[J]\) and **every** end-to-J edge, each component contains evenly many ends.

Indeed contract the J trees. Each end has one or two choices. A two-choice end between different trees allows a parity toggle across an edge, and a two-choice end at the same tree needs no toggle. Starting from arbitrary assignments one can realize every even correction in a component using just a spanning tree of the toggle graph. Thus this graph can have cycles. Necessity follows by summing the required arrival parities. No hypothesis of unoccupiedness is needed for this exact test. One must use the **new** available links if the old ones are lost.

Every successful move is a strict improvement. If \(|R|<2b\) the forest grows. At equality the added paths increase the square sum by \(4b\), whereas a split path of order n with a cuts loses at least \(n^2-(n-2a)^2\ge2an>4a\). The eligibility tests below are sufficient for this move. Consequently they lead to contradictions at the extremum.

## A protected cycle survives one arbitrary unoccupied cycle edge

Call a site of I occupied if any old link lands there. Let \(F^*\) delete every old I-edge with both ends unoccupied and both of degree two in F. Vivian proves \(F^*\) cyclic. In fact the following holds.

**Survival.** For every cycle edge cd of F in the old forest with both ends unoccupied, \(F^*-\{c,d\}\) contains a cycle. The degrees of c,d may be three. The same conclusion holds on removing the ends of any induced matching of unoccupied old edges whose deletion as edges preserves all connected components of F.

Here are the checks. Start with that matching M, possibly empty. If \(F-V(M)\) has a cycle containing an edge erased in \(F^*\), add that edge to M. Its endpoints have degree two in F and both their neighbors lie on the surviving cycle. Neither they nor their neighbors are previously removed endpoints. Thus M stays induced. Deleting its edges still preserves the components, since the new edge was on a cycle missing all the old endpoints. Stop when no such addition is possible.

We have \(|M|\le\beta(F)\le b\), where \(\beta\) is cycle rank. For the second bound the components induced on A are paths or cycles containing whole inserted pairs. A path has at most two incidences into I and a cycle has none, so each increases rank by at most one. If the claimed surviving protected cycle was absent at the start, \(F-V(M)\) is now a forest. Put \(R=V(M)\). All base links avoid R. In each old component of F the graph consisting of the remaining forest and all links from R to it is connected, since it is just F with the matching edges deleted. It includes an even number of R sites. Every site of R still has a neighbor there since each removed matching edge was a nonbridge. Including the base arrivals preserves even total. Adding other possible endpoint choices can only merge even components. Thus the preceding exact repair works. This contradicts the extremum. This proof also gives the original protected-cycle test with the initially empty matching.

## A separator on a dyadic interval

On the integers from 0 through \(2^d\), \(d\ge1\), allow forward steps \(1,2,4,\ldots,2^{d-1}\). An internal set meeting every directed route from 0 to \(2^d\) has at least d sites. At equality the only possibilities are
\[
    \{1,2,4,\ldots,2^{d-1}\},\qquad
    \{2^d-1,2^d-2,2^d-4,\ldots,2^{d-1}\}.                    \tag{1}
\]
For the bound take the d routes whose internal vertices are the odd multiples of \(2^j\) in order, one route for each \(0\le j<d\). At equality there is one cut per such class. The cases \(d=1,2\) follow immediately. For \(d\ge3\) restrict to even vertices, divide by two and apply induction. They have \(d-1\) cuts. Reflect the whole interval if necessary, reversing paths, so the even cuts are \(2,4,\ldots,2^{d-1}\).

If the one odd cut is not 1, first step to 1. There are two continuations with disjoint remaining odd sites avoiding all even cuts. One uses \(3,7,\ldots,2^d-1\) and then the endpoint. The other uses \(1+2^{d-1},2+2^{d-1}\), then increases by the successive powers \(2,4,\ldots,2^{d-2}\) to the endpoint. The one odd site on that second continuation is not one less than a power when \(d\ge3\). Thus the odd cut must be 1. This proves (1).

## Equality fixes one end

Insert **all** even proper cuts h simultaneously on all outside paths, and form \(F_{\rm all}^*\) using degrees in that full insertion. For a path P of order \(2^k-2\), \(k\ge3\), write \(d=k-2\) and number its inserted pairs by \(j=h/2\), \(1\le j<2^d\). Thus pair j is \(v_{4j-1},v_{4j}\). Allowed nontrivial splits of P correspond precisely to the routes of the preceding lemma. Every protected cycle at one split survives in the full insertion. Indeed an old edge erased at full insertion would, if on a local cycle, already have both ends of degree two there, and be erased there as well.

Contract the old forest remaining in \(F_{\rm all}^*\), keeping loops and parallel edges. Each inserted-only component is a path or a cycle, consisting of entire inserted pairs, and the rank comes from the cycles and the paths with two attachments. Choose any spanning forest after contraction. Charge each omitted edge to one incident inserted pair, arbitrarily if given a choice. Every edge after contraction has such a pair.

The charges on each P must meet every route of (1). Otherwise split that path alone at the uncharged positions of such a route. A protected cycle survives in the full insertion, uses an inserted pair, and contracts to a nonempty closed trail. All of its noncontracted edges use only pairs from that route. It would lie in the chosen forest. Consequently
\[
                         \beta(F_{\rm all}^*)\ \ge\ \sum_P d_P,             \tag{2}
\]
with zero contribution from order two, recovering the rank bound.

Suppose equality holds. Fix P with \(k\ge5\). **One of the two lists in (1) is fixed for P, independently of the forest and of every charge choice.** In particular:

* Every pair from its fixed list closes a cycle **on its own** with the old forest, by two outside incidences to a single remaining old tree. There is no cycle using any other pair of P.
* For such a pair let x,y be those sites of the old tree, and Q its tree path between them. Every edge of Q has an occupied endpoint, even when the pair is not the midpoint. If \(x\ne y\), the length \(|E(Q)|+3\) is not dyadic in a graph avoiding those cycles.

For the proof, at equality each charge list has minimum size with no repeats. Changing one assignment replaces at most one entry. Exchanging a forest edge with a nonforest edge has the same effect, retaining assignments on unchanged edges. Any two spanning forests of the contracted graph are related by such exchanges. To see it, insert a desired missing forest edge, remove an undesired edge from the created cycle and repeat. For \(d\ge3\) the two allowed sets in (1) differ by \(d-1\ge2\) deletions. Thus no such change can switch the list. This proves the fixed-list assertion.

Any edge on a cycle can be omitted from some spanning forest after contraction, and then charged to either of its incident pairs when there are two. Thus a cycle cannot contain an edge linking a pair of P to any different inserted pair. That would either change the fixed list on P, change the number of charges there, or create a repeated charge. Nor can any pair outside the fixed list be on a cycle. Conversely each pair on the list has a charged incident edge in a forest complement, hence occurs on a cycle. Since each inserted pair has only its common edge and at most one further incidence per vertex, with no other pair along this cycle after contraction, both outward edges go to the same contracted tree. Before contraction this gives exactly the individual cycle stated above. These cycles may share old tree edges. The conclusion does not claim that every simple cycle before contraction uses only one pair.

For any j in the list take just the split on P using the odd multiples of \(2^{\nu_2(j)}\). These include no other listed position. The protected cycles of this split therefore consist of exactly the single cycle of j. Indeed at least one survives, and in the full insertion the only possible inserted pair of that split on a cycle is j. Its two old contacts have just one path in the original forest. The survival lemma now prohibits any edge of Q with two unoccupied endpoints. This proves the second assertion. If \(x=y\) the path is empty, and the triangle has not been ruled out.

The orientation conclusion holds even if just the contribution **from P alone** is minimal. Use the subgraph consisting of the old contracted trees and the pairs on P with all their mutual and old incidences in the full protected graph. If its rank is d the same proof applies to that subgraph, since its splits are still available. At \(d=2\) the two lists differ in just one entry, so the orientation argument is unavailable. The midpoint is mandatory. An all-short family has no rank demand in (2).

## Verification boundary

[The checks](check_rank_rigidity.py) test the cut classification, the exact link criterion and the forced rank structure on finite contracted systems. Run `python -B check_rank_rigidity.py` and compare with [the receipt](check_rank_rigidity.txt). These are finite controls on a written argument. Neither rank surplus nor the all-short case has been excluded at a finite minimum.
