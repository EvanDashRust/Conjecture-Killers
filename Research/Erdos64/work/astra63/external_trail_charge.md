# Weighted charging on external open trails

29 December 2026 UTC. This is the external version of the [relative-price argument](relative_trail_radius.md). A small number of open trails can encounter many distinct components. In the estimate below neither the price of those open trails nor the price of the intermediate components is multiplied by the inverse tuning radius.

## Statement

Use a finite loopless multigraph \(H\) of maximum degree four, with separate edge identities. Fix \(b\ge1\) and assume real edge prices at least \(100b\). At each site an unordered pair of incident edges gives a traversal of nonnegative reference charge at most \(21b\). Complementary traversals are compatible, and the reference of a trail is the sum of its edge prices and all passage charges. Assume **no nonempty closed trail** of reference \(F\) has a power of two of size at least four within \(F/K\) of \(F\), with \(K\ge2\). This is the metric hypothesis available from the [regular-site extraction](relative_trail_radius.md). We only use it for actual closed trails.

Prescribe \(p\) edge-disjoint trails, called axes. They may be open, closed or singleton trails, with repeated sites and meetings between axes allowed. Let \(X\) be their total edge price. Deleting their edges leaves an even graph. On each remaining connected component \(T\) with at least one edge, choose one Euler tour with reference \(w(T)\). Include all axis endpoints in a set \(B\), using a chosen initial site for a closed axis and the sole site for a singleton. Assume every nonempty proper site set disjoint from \(B\) has at least four edges leaving it. Require each \(T\) to meet an axis or a site of \(B\), automatic from this cut condition if there is an axis. Put \(t=p+|B|\).

For any real \(r\ge100b\) define
\[
   S=\sum_{w(T)\le r}w(T),\qquad M=\sum_{w(T)>r}w(T).
\]
Then, with an absolute constant,
\[
                   \boxed{\quad S=O(Krt+X+M).\quad}                \tag{1}
\]

In particular \(M=0\) is permitted. If a larger original graph is cut to obtain \(H\), all lost incidences affecting the cut condition have to be accounted for in \(B\) or by a separate cut argument. The proof allows arbitrary odd degrees at \(B\).

### A basic insertion inequality

Write \(Q=Kr\). Call a \(T\) short when \(w(T)\le r\). If a nonempty closed trail of reference \(F\) meets one or more unused short tours, the sum of their references is at most
\[
                              4F+32Q .                            \tag{2}
\]
Here unused means no edge in common. At a meeting site, splice an unused tour into the existing trail by changing the two passes into the cross pairing. At that site there are exactly the four relevant incidences. All other transitions stay fixed. Each insertion increases the reference by between \(w(T)/2\) and \(2w(T)\), since the total change in charges at the join is at most \(42b\) in absolute value and \(w(T)\ge200b\). Different tours of the even remainder have distinct sites. If (2) fails, the successive references pass a power between \(\max(F,4Q)\) and \(2\max(F,4Q)\) in steps of at most \(2r\), impossible by the relative exclusion.

## Positions, including a doubled axis

Break the ordered axis lists at every visit to \(B\), and use only the remaining positions. There are \(O(t)\) resulting lists by the degree bound, counting every singleton axis in \(p\). A singleton axis contributes no edge or position to these lists. Its site is in \(B\), including when another axis visits the same site. Each nonsingleton visit at a site of \(B\) uses at least one distinct incidence there, so at most \(4|B|\) such visits can cause splits. The remaining lists are consecutive lists of interior visits, and a one-position list is allowed. Each position has one of two forms.

1. The vertex is visited once on the axes and once by a \(T\). Its two axis incidences and two tour incidences are distinct.
2. The vertex has **two** axis visits and no residual incidence. Keep the two visits as separate positions. Regard them as joined by a virtual tour of two parallel edges of cost zero, one edge for each direction around this tour.

Indeed every site outside \(B\) has degree four by the singleton cut condition, unless there are no edges at all. A virtual tour is assigned price zero and never carries any charge in the counting argument.

This is a bookkeeping split only. A closed trail on split sites using distinct edges projects by identifying the two copies and erasing virtual edges. When it has a real edge this projects to a nonempty closed trail with no repeated edge. Its turns are charged **after** projection, between consecutive real edges. In particular no assertion that the two virtual edges can be traversed as two additional physical paths is needed. An open strand can project to a trivial path, and the same erasure rule is used on the full concatenation.

Partition every list greedily into consecutive clusters of internal axis edge bill at most \(Q\). Extend one cluster until the next step would exceed the budget, then start the next cluster at the next position. The number \(b_0\) of clusters is \(O(t+X/Q)\), since each nonfinal cluster together with the step following it consumes more than \(Q\) on its axis. An unusually expensive step simply separates clusters.

Set aside from the short charge those \(T\)'s meeting \(B\), at total short cost \(O(rt)\). Assign each remaining short \(T\) to one of its axis contacts with its full price. All later sums of charges on positions use this one assignment per \(T\).

Classify the contacts as follows.

* For a \(T\) meeting \(B\) or of price above \(Q\), split its Euler tour into consecutive chunks of internal edge bill at most \(Q\), treating the ordered visits as separate even at a repeated site. This is the same greedy cut on the linearized tour. There are \(b_1=O(t+M/Q)\) chunks in all, since a tour above \(Q\) pays for its own initial chunk. Call all their contacts mixed.
* Each remaining \(T\) and every virtual tour is ordinary for the following argument. Its price is at most \(Q\). It is pure if all its contacts lie in one cluster and mixed otherwise. A contact has the status of its own tour.

Every ordinary \(T\) has all its contacts at the positions retained above. A genuine ordinary tour with \(r<w(T)\le Q\) is called intermediate. Virtual tours always have two contacts.

## Charge between contacts and on pure runs

The interval between any two contacts of the same ordinary tour in one cluster carries at most \(50Q\) assigned charge, including both ends. Indeed the intervening axis portion and an arc of that tour close at edge bill at most \(2Q\), hence reference at most \(4Q\). With a virtual tour the axis portion closes on its own after projection. In either case there is at least one real axis edge. All assigned short tours there except possibly the one being used are available for (2). The same bound holds for two contacts of one chunk, using the portion inside the chunk.

A pure run is a maximal interval of consecutive pure contacts within a cluster. For each pure tour take its span in that cluster from its first to its last contact, allowing a singleton. At most one cut between consecutive positions of a pure run is uncovered by these spans. For otherwise take all sites of the axis interval strictly between two uncovered cuts, together with the full \(T\)'s that meet it. Every one of their contacts is in the interval, since the tours are pure and neither cut is covered. If a vertex occurs twice on axes, its two positions are either both in this interval or both outside by the same observation on its virtual span. All added \(T\)'s avoid \(B\). Thus just the two cut edges leave this nonempty proper site set, a contradiction.

Split the run at the possible uncovered cut, obtaining at most two parts. A singleton has charge at most \(r\). In each longer part \(I\), choose a minimum-cardinality chain of pure spans covering every cut of \(I\). The spans may extend beyond \(I\) but are contained in its cluster. Let their endpoint indices be \(a_i,b_i\), in order from the left, for \(1\le i\le k\). Distinct endpoints, the covering property and minimality imply
\[
                 a_i<a_{i+1}<b_i<b_{i+1},\qquad b_i<a_{i+2}
\]
whenever defined. In particular a position strictly inside a cut-covered part need not itself supply a chain tour.

Let \(w_i\) be these tour prices, \(d_i\) the axis edge bills of their spans,
\[
                       U=\sum_i w_i,\qquad U_m=\sum_{w_i>r}w_i .
\]
We have \(\sum_i d_i\le2Q\), since no step belongs to three spans. We claim
\[
                      U=O(Q+U_m),\qquad
                      \operatorname{charge}(I)=O(Q+U_m).          \tag{3}
\]
The span bills are not assumed controlled by the corresponding tour prices.

### Proof of the chain estimate

Use the [three-strand construction](LargeDiameter.md#three-paths-through-the-chain). Split each selected tour between its two extreme contacts into two edge-disjoint trails from \(a_i\) to \(b_i\), together using its entire edge set. A virtual tour gives its two single virtual edges. In layer \(i\) include those trails and the forward axis piece from \(b_{i-1}\) to \(a_{i+1}\), with \(b_0=a_1,\ a_{k+1}=b_k\). At the next transition use also the backward overlap from \(b_i\) to \(a_{i+1}\). Of the two arrivals at \(b_i\), send one onto the next forward axis piece and the other backward along the overlap. The backward and forward arrivals at \(a_{i+1}\) start the next two tour trails.

Thus all edges of the chosen tours and the axis hull are partitioned into three strands with common ends. Two strands close to one trail. On a consecutive range of layers \(p,\ldots,q\), keep the same transitions between those layers. At the start extend a chosen initial forward piece back to \(a_p\) by the omitted preceding overlap if needed. At the finish extend a final forward piece to \(b_q\) by the next overlap if needed. Those two overlaps were not used internally. Closing such a pair again uses no repeated edge, and a nonempty projection has the required traversal interpretation.

Suppose \(U>10^5(Q+U_m)\). Take the two strands of greatest combined real edge bill. Their sum \(F\) of open references is at least \(U/3\), since the real edges of the tours alone carry at least half of \(U\). Assign each real edge to its layer, counting a backward overlap with the preceding layer. Assign a turn after erasure of virtual edges to its preceding real edge. Thus
\[
       0=F_0\le F_1\le\cdots\le F_k=F,\qquad
                 F_i-F_{i-1}\le2(w_i+d_i).
\]
Only layer membership of the preceding edge matters, even for turns across a strand portion with no real edges.

Mark layers with \(w_i>r\) or \(d_i>r\). Their total increment is at most \(2U_m+8Q\). Indeed the short-price layers marked by span have \(w_i\le d_i\). All unmarked increments are at most \(4r\). Choose a power \(P\in[F/4,F/2]\). Some \(z,z+P\) lie strictly inside two unmarked increments in the cumulative interval. Removing both translates of the marked increments and the finite endpoints leaves positive length in \((0,F-P)\). Call their layer indices \(p,q\), necessarily distinct. The sum of the increments from \(p\) through \(q\) differs from \(P\) by at most \(8r\).

Closing the corresponding restricted strands changes the reference by at most \(10r\) more. The two end overlaps have edge bill at most \(r\) each, one may be removed and used in the opposite direction, and charges on those overlaps are at most \(21/100\) of their edge bill. Aside from them only the two ends of each projected strand can have changed transitions, even if virtual edges disappear there. Allow eight additional turns of cost at most \(21b\) each. These bounds suffice since \(r\ge100b\). The resulting closed trail is nonempty and within \(18r\) of \(P\), impossible as \(P\ge U/12>10^3Kr\). This proves the first part of (3).

The assigned short charges in \(I\) belonging to chosen tours total at most \(U\). Assign every other such charge to the strand using the axis there. Its representative is not a boundary contact of a chosen tour, so the axis passes through it on one strand. Choose two strands retaining at least two thirds of this unused charge. If the retained charge is positive, their closure contains real axis edges and has reference at most \(2(U+Q)\). All the retained unused tours are available for (2). This proves the second part of (3), including the case of zero unused charge.

### Removing expensive parts

Choose an absolute \(C\ge100\) for which the second inequality of (3) is at most \(C(Q+U_m)\), also covering singleton parts. Erase the **assigned charges only** in every part of charge greater than \(2CQ\). For each such part we erase at most \(2CU_m\). An intermediate tour appears in chains of at most two erased parts. Indeed its span meets each part whose chain uses it. If it met three disjoint erased parts it would contain the entire middle one, contradicting the \(50Q\) span bound. Thus the total erased charge is \(O(M)\). Every pure run now has charge at most \(4CQ\).

## Using all red intervals of a cycle

In each cluster select mixed positions in order, requiring charge at least \(200Q\) on the open interval between successive selections in that cluster. Pick the first mixed position if one exists, and thereafter the earliest eligible one. If \(N\) positions in all are selected, the remaining charge is \(O((N+b_0)Q)\). Between two selections the charge before the last rejected mixed position is below \(200Q\) and the following pure run costs at most \(4CQ\). The same argument covers the final tail, and each individual position costs at most \(r\). By the \(50Q\) span test each ordinary mixed tour or chunk has at most one selected position in a given cluster.

Use the following auxiliary multigraph, retaining the contacts from which the edges were drawn.

* A chunk is one blue vertex. Each selected position belonging to it gives a proposed edge from its cluster to that vertex.
* For each ordinary mixed tour having at least four selected positions, make one additional blue vertex. Again propose the edge from each such position's cluster to that vertex.
* For an ordinary mixed tour having one to three selected positions, choose one of them. Choose any contact of that tour in a **different** cluster. Propose one directed edge from the selected cluster to that other cluster with these contacts as its feet. This uses the mixed condition.

Color clusters red and blue independently with equal probability. Keep only proposed edges from red clusters to blue vertices or blue clusters. Let \(h\) count the selected positions using the first two rules. There are at most \(h/4\) additional blue vertices in the second rule. The expected number of kept edges is at least
\[
                         h/2+(N-h)/12 .
\]
There are at most \(b_0+b_1+h/4\) vertices. Thus if \(N>12(b_0+b_1)\), some coloring gives a cycle, allowing two parallel edges. Use a simple cycle and let \(a\) be its number of red vertices.

At each cluster on that cycle take the axis segment between its two indicated positions. A blue vertex of the first rule uses the segment of its chunk between the two contacts. A blue vertex of the second rule uses one arc of the indicated ordinary tour. Each edge of the third rule uses one arc of its own ordinary tour between the two feet. A virtual arc just joins the two occurrences of its site in the split description.

This gives one closed trail. No axis edge is repeated since each cluster is used once on a simple cycle. Distinct chunks, even on one \(T\), supply edge-disjoint pieces. Every ordinary tour supplying an arc is used just once. Distinct incident proposals at a blue cluster have distinct feet there since their tours are different. Extra meetings at physical sites cause only complementary turns. After erasure of virtual edges the trail remains nonempty since every red cluster segment spans positive charge and real edges.

The edge bill is at most \(5aQ\). There are at most \(2a\) cluster intervals, at most \(a\) blue-vertex arcs and at most \(2a\) arcs for the last rule. Thus the reference is at most \(10aQ\). On the other hand the disjoint **red** intervals carry at least \(200aQ\) charge in all. The ordinary tours whose edges were used cost at most \(3ar\) in **short assigned charge**. The chunks carry no short assigned charge. Every other short tour counted on the red intervals is unused and insertable on this same trail at its own representative. Their combined price exceeds \(4(10aQ)+32Q\), contradicting (2).

Consequently \(N\le12(b_0+b_1)\). Restoring the erased and initially set-aside charges gives
\[
              S=O\big((b_0+b_1)Q+M+rt\big)
               =O(Krt+X+M)
\]
as claimed. In particular the argument does not incur a loss on \(M\) depending on \(K\). This is a written argument using simultaneous physical alternatives only along each specified closed trail.

## Computational controls

The [finite replay](check_relative_charge.py) balances 128 synthetic lists of price choices. It builds 1,320 chains with virtual tours and checks each pair of strands on every consecutive subchain, including empty projections, testing edge identities and the error bound after erasure. It also checks 400 red cycles on synthetic ordered sites with zero connectors, multiple chunks of one tour and a total of 8,200 insertions. The [receipt](check_relative_charge.txt) concerns these constructions. These samples do not establish the asymptotic theorem or certify it in a proof assistant.
