# Shortening a physical cycle with a lower bound on the number of edges removed

2 January 2027 UTC. This strengthens [asymmetric shortening](port_asymmetric.md). A lower bound on the old edges removed, **much larger** than the number inserted, lets us descend through many consecutive edits while charging the broken intervals of the original cycle just once. The argument does not require numerical order comparisons or a degree bound.

The stronger ratio used for [active windows](expander_surviving_units.md) is in [§6](#6-stronger-ratio-via-the-short-interruption-lists), valid for every \(4\delta<\epsilon\). Sections 1–5 give an independent version with separate bounds on the two edge counts at \(16\delta<\epsilon\). Both use the new coverage in §2.

## 1. The edit

Let \(X\) be a simple connected graph with bisection at \(T=n^{o(1)}\) on a growing scale n. Every site on a geodesic must be within T of each path joining the same ends. Take fixed \(0<16\delta<\epsilon\). For all sufficiently large n, every simple cycle of length \(m\ge n^\epsilon\) and every edge e on it admit a shorter simple cycle through e with
\[
 \boxed{\quad n^{10\delta}\le u\le m n^{-\delta},
                          \qquad v\le n^{5\delta}.\quad}        \tag{1}
\]
Here u counts old edges missing, and v new edges inserted, using undirected edges in both cases. New length is \(m-u+v\).

We use the [metric editing proof](metric_price_power.md#2-the-initial-domain) with separate scales for lengths of the links and distances **on the old cycle**. Below we verify the changes to that proof, including the selection and final assembly. Write
\[
 \begin{split}
   P&=C-e,\qquad m'=m-1,\quad g=\lfloor m'/n^\delta\rfloor,
                 \quad k=1+\lceil m'/g\rceil,\\
   A&=\lceil n^{10\delta}\rceil,\qquad r=\lceil100(T+1)\rceil,
                 \qquad d=100r A .
 \end{split}
\]
Suppose no edit in (1) exists. A link is a P ear through r edges with span **at least A**, excluding e. Its interior misses P. Thus every link has span at least g, by direct substitution. Any P ear excluding e of length at most \(3r\) and span below g has span smaller than A by the same test. It may still be strictly cheaper than its span. No estimate by its exact price is needed.
## 2. Coverage by the longer spans

Take any link, or the closing edge e, and a site t of P more than d positions inside its span. Some link has a tip within d positions of t. Indeed suppose otherwise. Every walk of at most r edges beginning within \(10r A\) positions of t has all its P visits within \(r A\) positions of the first. Split at P visits. Every move costs at least one and moves at most A positions, since reaching a tip of e is impossible on this budget and any offending ear would be a link.

Join the two P positions \(5r A\) either side of t by a geodesic in X. Project each of its vertices within T to that P window by bisection, keeping the endpoints. Consecutive images are joined by walks of length at most \(2T+1\le r\), so they move at most \(r A\) positions. One image is within \(r A\) positions of t. The same geodesic site is within T of the opposite route along the flanks and the closing link or e. Continue to a nearer tip if on the closure. This joins the image to a P position at least \(4r A\) away by a walk of length at most \(2T+r/2\le r\), impossible.

Use robust crossings with all successive gaps above \(10d\), replacing the old spatial scale r by d in [the domain choice](metric_price_power.md#2-the-initial-domain). More explicitly take a shortest link span \([a,c]\) among links without such a crossing, and enlarge by \(20d\) each way within P to form I. A link starting more than \(20d\) inside the span ends in I, since otherwise it crosses robustly. Every link strictly inside the span has a robust crossing. If no such uncrossed link exists use \(I=[a,c]=P\). Thus I has length at least g and every position more than \(50d\) inside I is within d positions of an I-link tip. In the lists use only links entirely in I.
## 3. Centers and projections

Use [the ordered rectangles](metric_price_power.md#3-centers-and-ordered-lists) with d in place of r on the old path. Here are the required comparisons. Use disjoint consecutive bins of diameter at most \(g/50\), in number \(O(k)\).

* Link starts at separation above \(2d\) but below g have disjoint open parts. An intersection gives an ear through \(2r\) contradicting §1. The same conclusion holds for any two ears through r, not only links.
* If two ears through r between the same bins strictly interleave, the sum of their within-bin separations is at most \(2d\). If larger and the interiors are disjoint, reversing the middle loses precisely that sum and adds at most \(2r\), violating (1). If the interiors meet, one of the two separations exceeds d, excluded already by the ear through the meeting. Thus the order test holds in spatial units d.
* The center choice uses pairs of links with source separation above \(20d\) and different targets. To separate different destination bins the two pairs used in the [four-link reversal](shared_anchor_matching.md#4-actual-third-destinations) have four mutually separated sources, in one bin. Their interiors are private by the first observation. Within each pair their order must be reversed by the second. The traversal drops the four within-group gaps, totaling at most \(4g/50\) and above A by the source gaps. It inserts at most \(4r\) edges, impossible. This gives the same separation of the source ranges for different destinations.
* Consequently there are \(O(k^2)\) centers, stellar links with a tip within \(500d\) of a center, and \(O(k^2)\) paired lists with disjoint projection interiors. Monotone running coordinates differ from actual coordinates by at most \(2d\). The counting of splits at centers uses only the order test.

For [full steps and projection](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run) take
\[
 b=10^4 d,\qquad R=10^9 k d,\qquad U=\lceil m'/k^4\rceil,
            \qquad q=\lceil10^5 r\rceil,\quad Q_0=q+10 .
\]
In particular the number q of steps depends only on the **length** budget r.
In any q consecutive small steps there is a stellar departure as in the projection proof, with the clearance now \(100d\). Take the robust crossing of the middle anchor. Its gaps above \(10d\) give the same earlier or later subrun of \(\lfloor q/4\rfloor\) steps bracketed by the crossing. Only the order and separation comparisons above enter this choice. On the two entire bins, successive actual anchor tips have separation at least \(R-4d\). A same-bin move by a P step or by an ear through r changes the rank by at most one, since its separation is at most A. An opposite-bin ear through r changes rank by at most three by the strict interleaving test. A walk of length at most r therefore changes rank by at most \(3r\) before first exit. A departure outside the two bins from an interior rank, more than \(10r\) ranks from the subrun ends, must use a stellar link. The last position before exit is still deep in the rank interval and farther than \(500d\) from centers. A step cannot exit and an exiting ear is long enough in span to be a link. As in the projection proof it stays inside I, and the ordered lists forbid a different paired destination there.

If there were no such departure, take x,y at the quarter and three-quarter ranks in this subrun on the same rail, rounding to tips. The entire rail portion used for the projection is more than \(10r\) ranks from the ends. Project a geodesic between them within T to that portion. Consecutive images move at most \(3(2T+1)\) ranks, so one is within that many ranks of the middle. The same geodesic site projects to the route around the crossing. Its P sites are outside these rails or at ranks no larger than x or no smaller than y. Reaching P from a projection onto a link, including the crossing, costs at most \(r/2\) more. Thus a walk through \(2T+r/2\le r\) contradicts the rank bound or the exit prohibition. The ratio \(q/r\) therefore suffices without any lower bound on \(q/d\).
## 4. The final edit

The separate estimates in [asymmetric shortening](port_asymmetric.md#2-rebalancing-the-trimming-lengths) are now
\[
 \begin{split}
  R&=o(U),\qquad Q_0 k^2 U=O(m n^{-2\delta+o(1)})=o(g),\\
  q(k^2+m'/U)R&=O(n^{15\delta+o(1)})=o(g),\\
                     rq(k^2+m'/U)&=O(n^{4\delta+o(1)}).
 \end{split}
\]
Use d as spatial scale throughout [the trimming](metric_price_power.md#5-exposed-parts-and-the-number-of-offers). Thus the summed hub lengths and the total available end trimmings are \(o(g)\). Each ordinary segment has a departure between \(2b\) and \(3b\) from each end, by coverage within d. Central pairs have an ordinary stellar departure beginning in the run starting at step four, and \(100k\) opposite candidates in step two with separations above \(10d\), by the size of R. The departure offsets and ordering on both projections are the same as there. In particular the gap on the ordinary side of a mixed end is at least \(R-4d\).

In the [conflict test](metric_price_power.md#6-conflicts-and-real-landings), different candidate starts met by a common candidate are joined by ears through \(3r\). Their separation above \(10d\) forces separation at least g, giving the same \(k\) bound. Thus one still selects a conflict-free list, converts the mixed choices meeting ordinary options, and uses the forest of true arrivals. A forest option returning to its own hub would have span below g and above A, by the departure offsets, and cost at most \(2r\). This too is excluded by §1.
In [the single final path](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost) some endpoint assignment changes. An ordinary change by itself drops at least \(2b\) old segment edges. At a mixed end the possible nonzero losses before hub joins are
\[
                          a_1,\quad a_2+b_2,\quad a_1-a_2+b_2 .
\]
Here \(a_1-a_2\ge R-4d\) and both rung offsets \(a_2,b_2\) are at least \(R-b-602d\). Thus **at least A** old segment edges are missing in all cases. Hub joins use only old edges of the hubs or off-P portions, never those lost segment edges. All losses together are \(o(g)\), including whole hubs. Only \(O(rq(k^2+m'/U))\le n^{5\delta}\) new edges are used, since each actual option costs at most \(2r\) and the mixed moves toward a hub use the old edges there. Suppressing the mixed joins and using first forest meetings still give one simple path with e excluded. Restoring e contradicts the denial of (1).

## 5. Cumulative cost

Starting at length M, descend by (1), always while eligible. For **every prefix** of these edits,
\[
        \sum_j v_j\ \le\ \frac{M}{n^{5\delta}-1}.              \tag{2}
\]
Indeed \(u_j\ge n^{5\delta}v_j\) and the net lengths telescope. In particular every subsequent cycle is assembled from at most \(1+M/(n^{5\delta}-1)\) contiguous arcs of the original cycle and at most \(M/(n^{5\delta}-1)\) edges outside it. Cut a current simple cycle at its edges outside the original one. Every surviving run is a contiguous original arc in one of the two orientations. This last assertion does not require the arcs to survive in their original cyclic order.
## 6. Stronger ratio via the short interruption lists

For just the ratio and the upper bound on u, the [two-thirds edit](expander_metric_optimal.md) gives a sharper exponent. Let \(0<4\delta<\epsilon\), \(m\ge n^\epsilon\), with T and e as in §1. There exists a shorter simple cycle through e with
\[
            \boxed{\quad n^\delta v\le u\le m n^{-\delta}.\quad}       \tag{3}
\]
In particular \(v\ge1\) and \(u\ge n^\delta\). This proof uses the [interruption count including §7](expander_channel_forest.md). We give details since a saving on the number of inserted edges without regard to the number removed would not suffice.

Suppose no such edit exists. Keep all the definitions in §§1–2 except use
\[
                      A=\lceil100r n^\delta\rceil,\qquad d=100r A .
\]
Now every ear excluding e at price at most \(6r\) and span at least A has span at least g, by direct substitution. Use short links through r and a second list through \(2r\), **both** requiring span at least A. The domain and coverage from §2 use only the short list. All lengths on the old path in [the two-list arrangement](expander_metric_optimal.md#2-scales-and-centers) use d in place of r as slack. In particular the following checks keep the relaxed denial.

* In the [thick and thin test](expander_channel_forest.md#1-hypotheses-and-the-two-lists), an interior intersection joining two starts separated by more than \(20d\) in one bin provides a direct substitution through \(6r\). An interleaving reversal loses a sum of within-bin gaps above \(2d\) in its strict use and inserts at most \(4r\). The four-link reversal loses within-bin gaps totaling above \(20d\) and inserts at most \(8r\). These tests all obey (3), including the initial witness-range separation with source gaps above \(40d\). Thus the coarse rectangles, order rule, and the alternatives to centers for a thin pair are valid with spatial slack d and actual alternative prices through \(4r\).
* In [the high-girth interruption charge](expander_channel_forest.md#4-two-switches-at-each-rectangle-on-a-cycle), a circuit through j rectangles drops at least the j unchanged C-bin losses, each above \(20d\), and adds at most \(6jr\) edges. The proof there merges the interim circuits before testing this. All changes are within at most three short projection intervals per rectangle and hence omit fewer than g old edges in total, so (3) rules the circuit out. Choosing the physical rungs uses the same \(6r\) intersection test. The coarse-bin refinement works with \(g/(Hd)\to\infty\) for \(H=\lceil10^5\log_2(2k)\rceil\).
* In the rank projection on a run use r for the length of the walk and d for all clearances, as in §3. An exiting leg with source far from the bin ends has span above A and is on the short list. An exit by a thin pair gives the required price-\(4r\) center approach. The argument on thick pairs, including the adjustment of the central start, uses only these ranks, actual coverage within d and the order rules above. The [doubled-threshold test](expander_metric_optimal.md#4-departures-with-the-new-grouping) uses opposite tips at separation above \(10d\), with the two paths through a meeting of cost at most \(2r\). Their spans thus qualify for the second list. The remaining mixed links are disjoint as before.

The scales for the [cost calculation](expander_metric_optimal.md#3-peeling-only-where-necessary) are
\[
 \begin{gathered}
 b_0=10^4d,\quad R=10^9d,\quad J=kH,\quad q=\lceil10^5r\rceil,\quad
                Q_0=q+10,\qquad U=\lceil\sqrt{m'qR/J}\rceil,\\
 R=o(U),\quad
  k^2d+q(J+m'/U)R+JU
       =O(k^2d+qJR+\sqrt{m'JqR}+J)=o(g).
 \end{gathered}
\]
Indeed \(k=n^{\delta+o(1)},\ d=n^{\delta+o(1)}\), so \(k^3 Hqd=o(m')\).
Finally use the [forest and endpoint assignment](expander_metric_optimal.md#5-the-actual-loss). A return by a forest approach to its own hub would have price at most \(5r\) and span above A but below g. Each ordinary change separately loses at least \(2b_0\) segment edges at cost at most \(5r\). At each changed mixed end the three nonzero loss formulas in §4 give at least \(R-b_0-1202d\) old segment edges at cost at most \(6r\), using the adjusted end group from the two-thirds proof. These losses are on disjoint segment ends and no new edge is required for hub joins beyond those already charged. The nonidentity assignment gives
\[
                     n^\delta v\le u,\qquad u=o(g)
\]
by summing just the changed-end comparisons for the first inequality and the full cost bound above for the second. This contradicts the denial and proves (3). The resulting cumulative estimate is (2) with \(5\delta\) replaced by \(\delta\).
