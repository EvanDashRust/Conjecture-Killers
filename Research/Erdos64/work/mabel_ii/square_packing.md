# Full outside-edge coverage of a perfect matching in a cubic host

1 January 2027 UTC. An explicit large improvement to [the cubic sampler](explicit_packing.md) for the **fractional** question. We use the cycle cone and treat alternating squares before deciding how to turn in the quotient. All weights below are nonnegative rational numbers.

## 1. Which capacities matter?

Let G be finite, simple, cubic and 3-connected. Let F be a **perfect matching**, \(m=|F|\ge4\). There is a fractional family of simple cycles each using at least three edges of F, with edge loads
\[
             L_e=1\quad(e\notin F),\qquad
             1\le L_f\le2\quad(f\in F).                                  \tag{1}
\]
Thus the outside-capacity LP in [the actual toll calculation](layers.md#3-the-actual-lp) covers every designated edge at least once. The LP imposing capacity one on **all** edges covers at least half of each edge of F simultaneously. One may view (1) itself as a fractional packing of congestion two, with congestion one everywhere a toll is charged.

More exactly, make a graph H on F in which two marks are adjacent if they alternate with two unmarked edges on a square. Choose any maximal matching of H and let s be the number of exposed vertices of H for that choice. In (1) these s marks get load two. Each of the other marks gets load \(1+\gamma\) for the local turn amount in §3. Thus the total outside-LP reward with unit scores is at least \(m+s\), and the all-capacity reward is at least \((m+s)/2\). It is exactly m for the all-capacity LP if \(s=m\), or if \(s=0\) and all the local turn amounts vanish, by using half of (1) or (1) itself respectively. Every mark in a cubic graph can have at most two neighbors in H, since distinct alternating squares at a mark use different unmarked incidences at either end. H may include isolated sites.

If H is empty the outside-LP value is exactly \(2m\): any simple cycle uses at least as many unmarked edges as marks by the matching condition, and there are \(2m\) unmarked edges. No statement here replaces integral edge-disjointness by fractional coverage when actual disjoint paths are required. At \(m=4\) the **all-capacity** value can be three, as in [the rational examples](lp_witnesses.json). The [outside value three](stress_cubic.txt) at matching size four is a partial matching on ten sites. At size three even the perfect case can be a 3-cut, as on a triangular prism.

## 2. Resolve a maximal collection of squares

Regard every matched pair of H as a single region consisting of its square, and every exposed member as a region consisting of its one edge. First suppose there are at least three regions, automatic for \(m\ge5\). The regions partition the vertices of G. Each has exactly four free incidences, one per square vertex in a paired region. A square has no diagonal since a diagonal would leave at most two exterior edges, violating 3-edge-connectivity. Contract the regions to form a loopless 4-regular multigraph J. Every nonempty proper cut has size at least four, since the corresponding cut in G has size at least three and J has even degrees. In particular any two different sites of J share at most two edges, by the cut of that pair.

Split each site of J into two vertices joined by a new central edge, with two of the old incidences at each of the two vertices. At a single mark take the original split by its endpoints. At a square **put the two edges to any repeated neighbor together**. This is possible, since any two such demands are disjoint pairs among four incidences. Split the remaining incidences arbitrarily subject to two per vertex. Call the resulting multigraph T. It need not be 3-connected.

On T put load two on the central edges and one on every old edge. This vector is cut admissible: no edge of a cut has load greater than the total of the others. Here is a direct check.

* If no central edge crosses, this is a cut of J. If at least two cross, the check is immediate.
* If just one central edge crosses and at most one old edge does, put its two ends on the same side, choosing the side to leave at least one other complete site on the opposite side. If all other sites are on just one side of the original cut, the split vertex on the other side already has both its old edges crossing. Otherwise the change gives a nontrivial J cut with at most three old edges, impossible.

By [Seymour's cycle cone theorem, as stated by Srinivasan §5, p. 11](https://www.math.iitb.ac.in/~mks/papers/threshold.pdf#page=11) this is a nonnegative rational sum of simple cycles. One may subdivide every old edge once with both parts carrying the same value to work only on a simple graph. The cut condition survives: a new cut with an old vertex on each side contains each formerly crossing path once and possibly whole pairs of new crossed edges. If old vertices are all on one side the cut consists only of such pairs. The cycles suppress back in full subdivided paths.

At each vertex of T the central-edge load equals the sum on the two other incidences. Thus no positive-weight cycle takes both old incidences at any vertex. Every positive-weight cycle alternates between central edges and old edges. On contracting the central edges it visits each visited region **only once**, since both sites of its split have already been used. A projected circuit of length one is impossible in J. A two-edge circuit would need to switch halves at both of its sites. At a square this contradicts the repeated-neighbor rule. At two singles it would give another alternating square between two exposed members of H, contradicting maximality. Hence every projected circuit has at least three different regions.

## 3. Lift each cycle

For each visit to a single region use its original mark. For a square start by considering the two perimeter paths between the actual contact vertices, provisionally splitting the cycle weight equally between the alternatives. With several square visits make these choices independently. Different regions have disjoint vertices, and the two contacts at a square are distinct. Every resulting cycle is simple in G. Each perimeter arc contains at least one mark **except** when the two contacts are joined by a single unmarked edge. For that pair the short arc has no mark and the long arc has two.

In this exception **always use the long arc**. We verify the load exactly. Name the two unmarked square edges \(a_1a_2,b_1b_2\). The two turns on the endpoint pairs \(\{a_1,a_2\}\), \(\{b_1,b_2\}\) have equal total weight \(\gamma\). Indeed the total number of used external ends, counted with multiplicity, is two on each side. Every other turn consumes one end from each, whereas one of these turns uses both ends of just its own side. Thus \(0\le\gamma\le1\). Moving all the mass of those two turns to their long arcs removes \(\gamma/2\) from each unmarked edge and restores exactly \(\gamma/2\) to it from the opposite turn. Each mark gains \(\gamma/2\) from each turn.

Under the provisional half choice every square edge received load one, since the total on the central edge is two and the two arcs partition the perimeter. Consequently the corrected loads are one at the unmarked edges and \(1+\gamma\) at both marks. All external edges have their original unit load. Each lifted cycle now uses at least one mark in **each** visited region, so at least three. This proves (1). The correction is essential on a three-region circuit where even one zero-mark turn would be costly.

One may set \(\gamma=0\) in advance at any square where the repeated-neighbor demands permit grouping the endpoints of each unmarked perimeter edge together. A switch of halves then cannot be one of the exceptional turns. For a separate verification at the other extreme, if the incidences are grouped by the two marked perimeter edges, the exceptional turns are possible and the diagonal turns still carry exactly one mark.

### The remaining perfect matching on eight sites

If only two regions occur, both are squares, with four unmarked edges between them. These give a bijection between the corners of the squares since exactly one such edge leaves each corner. Name their four links. On the link names each square has a perfect matching of the pairs whose corners are joined by an unmarked perimeter edge.

If these two matchings agree, use each of their two pairs once, with the longer perimeter arc in both squares. These two cycles each have four marks. Every external or internal unmarked edge has load one, and each mark has load two. If the two matchings differ they are disjoint. Use each of the four pairs with weight one half. On the square giving the pair take its longer arc with two marks. On the other square split equally between both arcs, each having one mark. Each exterior edge has load one. Each unmarked perimeter edge gets one half from the opposite long turn and one half from the other two turns. Each mark gets one plus a half. This proves (1) in the last case.

## 4. Why the LP bound pays the actual outside cost

If the outside edges carry nonnegative tolls \(q_e\) and all qualifying cycles satisfy
\[
                  \sum_{e\in C-F}q_e\ge\sum_{f\in C\cap F}w_f
\]
for nonnegative \(w_f\), summing on (1) gives
\[
                    \sum_{e\notin F}q_e
                   \ge \sum_{f\in F}w_f+\sum_{\rm single\ f}w_f .
\]
One can also include the two extra \(\gamma\) contributions at a paired region. Thus in [the band estimate](layers.md#3-the-actual-lp) the right-hand side \(Q+B\) pays at least \(c s_{\rm price}(m+s)\) whenever these hypotheses hold. A marker among the outside edges has load one and is charged by the actual terminal inequality. The perfect matching must be a set of true designated positions. No virtual central edge is charged physically, and the two links at a square are restored before any use of menu arithmetic.

## 5. A partial matching with a cut condition

The same argument allows unmatched sites under this additional hypothesis. Every marked endpoint has degree three, \(m\ge5\), the host is simple and 3-connected, and there is no nontrivial 3-edge cut **consisting of unmarked edges only**. The last condition is automatic for the perfect matching in a cubic host by parity. Write \(D_0\) for the sum of the degrees of all sites not touched by F.

Leave these sites intact in J and T and keep old-edge load one. Square regions still have four incidences. Two marked regions cannot share three exterior edges by the cut of their union. Apply the grouping rule only for repeated neighbors that are marked regions. If a marked region sent three edges to an unmarked site no grouping would be demanded by that site.

The only new cut issue in T is a cut splitting precisely one central edge and using at most one old edge. Splitting a singleton in this way would give a cut of size at most two in G. At a square region, placing both ends on either one side or the other gives a cut in J with at most three edges. There must be other vertices on both sides since both outgoing incidences on a lone split half would cross. The resulting cuts in J lift to cuts of G made only of unmarked edges. One can choose the placement so both shores contain at least two original vertices: assign the square to the smaller remaining shore, since the other marked regions contain at least six more vertices in all. This contradicts the cut hypothesis. With no central edge split the cut bound three already suffices.

The positive-weight cycles now alternate at the split sites, with no restriction at unmatched sites. Any such cycle using no unmatched site has the same three-region lower bound. Make the corrected lifts of §3 on every cycle, then discard those with fewer than three actual marks. Each discarded cycle meets an unmatched site and loses at most two marks. The total weight through unmatched sites, summed over the sites, equals \(D_0/2\). Thus the outside-capacity reward is at least
\[
                             m+s-D_0 ,
\]
and half of this remains under all unit capacities. This partial result requires its own cut hypothesis. The [general matching packing](transversal.md) still applies where the estimate is empty.

## 6. Allowing arbitrary cuts at imperfect matchings

Still assume the designated endpoints have degree three, with all other degrees arbitrary, and \(m\ge5\). Drop the extra cut hypothesis of §5. We claim the outside-capacity reward is at least
\[
                           m-f-D_0\ \ge\ m/2-D_0 ,                       \tag{3}
\]
where f counts certain paired regions, given below. Half the displayed reward is again available under all unit capacities. In particular there is no term depending on the number of *unmarked* nontrivial 3-cuts. The exact first bound of §5 need not apply by its previous proof.

Use the same split graph T. It has no bridges. A cut using no central edge projects to a cut of size at least three in G. If only one central edge crosses and no old edge does, putting its two ends on the same shore gives an original cut of size at most two, impossible as in §2. Call a central edge forced if it occurs in a cut of size two with an old edge. No single-mark region can be forced: this cut would lift as is to G. Let f count the forced central edges, so \(f\le(m-s)/2\).

Lower the value on each forced central edge from two to **one**. These values are cut admissible. It is enough to check 2-cuts and a cut consisting of a central edge and an old edge works by definition. For two central edges sharing such a cut, if one is forced, taking the symmetric difference of the two 2-cuts shows that the other is forced too. Decompose by the same cycle cone theorem.

At an unforced region every visit still crosses its central edge. For a forced one with central edge h and old partner d in a 2-cut, a cycle missing h also misses d. In that case it cannot visit both halves of this region, since the cut separates them. Thus projection **still gives a simple circuit**, now allowing one visit to a region using only one split half. At each half of such a region with three unit incidences, each of the three possible turns has weight exactly one half, by the three edge-load equations. Across the whole region the total weight of visits not crossing h is therefore one. The total weight of all visits is two. In particular the square correction of §3 is unchanged.

As in §5, discards through unmatched sites lose at most \(D_0\). Consider a remaining discard. It must visit just two regions, one mark per visit. If both were singletons this would violate maximality of the square choices. No paired region can participate via its central edge since the two parallel links go to the same half. Thus each involved square is forced and uses a turn missing its central edge. All such visits cost at most f marks by weight. The other charged visits can only be at single marks. Each can have at most two double-link neighbors among the paired regions, and each such pair costs at most one half by the turn equations at its paired neighbor. This adds at most s to the loss. Starting from at least \(m+s\), we obtain (3), as claimed.

This repair concerns multiple uses across a fractional family. It never routes two passages through one square on one projected circuit. A genuine edge expansion can be chosen anew on each resulting simple cycle.

[The independent lift calculation](check_square.py) and [receipt](check_square.txt) solve the cycle-cone system in the split graph, reconstruct rational coefficients and test all lifted supports and corrected loads against direct cycle enumeration in the original graph. They include open cases of the extra cut condition and forced central sites in capped ladders. The LP algorithm can choose different feasible bases, so the counts of particular positive columns may be platform-dependent. Each claimed inequality in that check is replayed exactly.
