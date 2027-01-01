# A cut-admissible load loses at most four per matching edge

1 January 2027 UTC. This is a different fractional theorem from [the cubic result](square_packing.md). At high regular degree it gives nearly the full **outside-capacity upper bound**, including in the presence of alternating squares. The general form has an explicit error for turns at unmarked incidences. It needs no connectivity or degree hypothesis besides its cut conditions.

## 1. Weighted input and guarantees

In a finite simple graph take a matching F of \(m\ge1\) designations. Let rational \(x\ge0\) obey
\[
  x_e\le1\quad(e\notin F),\qquad x_e\le x(\partial U-\{e\})\quad(e\in\partial U)
\]
on every edge cut. The loads on F need not be bounded by one. Define
\[
            D=\sum_v \big(x(\delta(v)-F)-x(\delta(v)\cap F)\big)
             = 2\left(\sum_{e\notin F}x_e-\sum_{f\in F}x_f\right)\ge0 .
\]
Here \(\delta(v)\) is the set of edges at v. Each summand is nonnegative by the cut condition and the matching property.

There is a nonnegative rational packing of **simple cycles, each through at least three members of F**, using every edge e to load at most \(x_e\), with total marked coverage
\[
                         \boxed{\quad x(F)-D-4(m-1)\quad}                  \tag{1}
\]
or more. If no two matched pairs span a complete four-site graph the last loss may be decreased to \(3(m-1)\). If also the graph of alternating squares has no triangle, use \(2(m-1)\) instead. With no alternating squares the last loss is zero.

For a d-regular d-edge-connected graph with a perfect matching, \(d\ge3\), take \(x_f=d-1\) on F and one elsewhere. This is admissible and \(D=0\). Consequently for the outside LP and then for the all-unit LP, respectively, the values are at least
\[
                (d-1)m-4(m-1),\qquad m-\frac{4(m-1)}{d-1}.                 \tag{2}
\]
Use division by \(d-1\) for the latter. The upper bounds are \((d-1)m\) and m, by counting unmarked steps on each simple cycle and by the marked capacities. These formulas have no hidden dependence on degree. At degree three the [separate packing](square_packing.md) is much stronger. For an imperfect matching in the same regular host the input still works with \(D=d\,|V(G)-V(F)|\). An abstract cut test on x cannot be replaced by only the balance at individual vertices.

## 2. Which losses can survive the cycle decomposition?

By [Seymour's cycle cone theorem](https://www.math.iitb.ac.in/~mks/papers/threshold.pdf#page=11), x is a nonnegative rational sum of simple cycles after clearing denominators and scaling back. Keep all cycles with at least three marks. In the original decomposition the total weight of visits with both edges at the visit unmarked, summed over sites, is \(D/2\). A simple cycle through one or two marks making such a visit can therefore be discarded with total loss at most D in marked count. We never need to count a cycle without marks.

All remaining losses would be alternating squares: the edges must alternate between matching and nonmatching, and there is no two-edge cycle. For each such square let \(\lambda\le1\) be its coefficient. A given unmarked edge belongs to at most one alternating square, since the two mates at its ends determine the opposite edge. The two unmarked links of that square have both become available to at least this amount. The marked edge at each corner pair has gained that much slack too.

## 3. Rebuilding the square weights with a signed graph

For each level \(0<t\le1\), use the squares with \(\lambda\ge t\). Make a multigraph on the m marks, with an edge for each such square. Label the two sites of each mark 0 and 1 arbitrarily. The two nonmatching links of a square form a bijection between the two label pairs it joins, either preserving or interchanging bits. Give that multigraph edge a binary value one **plus** its interchange bit, calculated modulo two. A cycle is balanced if the sum of these values is zero. Two parallel edges have opposite values, since there are only two different bijections, so a balanced cycle has at least three edges.

Take a balanced simple cycle of length j. Choose a first endpoint of its first mark and traverse that mark. Then use the uniquely specified square link to the next mark, traverse it, and continue. The balanced condition is precisely that this returns to the chosen starting endpoint. Distinct marks are vertex-disjoint and never revisited until the closure, so this is one real simple cycle through j marks. Changing the initial bit gives a second such cycle using the other link of each square. Each square link is now used once. Each visited mark is used twice, paid by its **two** different incident squares in the multigraph cycle. This recovers all the marked reward on these squares in this layer.

Remove balanced cycles one at a time, down to a graph with none. In the remainder any three internally disjoint paths between the same two distinct vertices would give a balanced cycle: two of the paths have equal bit sum. Thus every nonbridge block is a single cycle, allowing a parallel pair. Indeed in a 2-connected block containing a cycle any chord or nonempty exterior component with two contacts supplies the forbidden three paths. If there are no such additions that cycle exhausts the block.

For a remaining cycle of length \(j\ge4\), omit the switch at one chosen mark, taking the two consecutive links through one endpoint of that mark. This toggles the parity and again produces two simple cycles using all its links, now with \(j-1\ge3\) marks each. Only two units of reward are lost on the residual block. A bridge costs two by dropping its square, a parallel pair four, and a triangle six. Summing over blocks the charge per \(|V(\text{block})|-1\) is at most four, dropping to three or two in the indicated special cases. The sum of these block sizes less one over the graph is at most \(m-1\), by the block forest. This proves the layer loss.

Integrate the layers from 0 through 1, equivalently sum over the finitely many intervals of constancy with their rational widths. Each surviving original cycle is counted as before. No unmarked link gains more than its discarded square coefficient, and a mark gains at most the sum of the discarded coefficients incident to it. This proves (1) with the claimed **coordinatewise** capacities.

## 4. Sharpness for load vectors

Keep two central sites joined by a marked edge. Add \(m-1\) further disjoint marked pairs. For each latter pair add all four unmarked links to the central pair. Each pair of the latter type gives two alternating squares. Take x to be the sum of all these square vectors once each. The unmarked loads equal one, \(D=0\), and \(x(F)=4(m-1)\). There is no qualifying simple cycle. A cycle through the central marked edge can visit at most one other pair. Without that edge a simple cycle can use at most two outer pairs, because their only connections are through the central sites. Thus the full additive loss in (1) really can be needed for arbitrary cut-admissible inputs. This example has a two-vertex separator. It is not a sharpness claim for the regular specialization.

For loss \(3(m-1)\) with no complete four-site subgraph on two pairs, take a signed graph consisting of triangles sharing only one central vertex, every edge using the bit-preserving bijection. Use a pair for each vertex and the two links of that bijection for each edge, with the analogous sum of all alternating squares. Every such triangle has odd bit sum. A simple cycle meeting both central endpoints and choosing an excursion through one outer component between them must switch bits an odd number of times there, hence uses at most one of its two outer marks. A simple cycle meeting just one central endpoint can use at most two outer marks in one component. If it includes the central mark it has just one outside excursion. A cycle missing both central endpoints stays in a single outer component. This proves the second sharpness assertion.

In the [outside toll calculation](layers.md#3-the-actual-lp), (1) can be used for any chosen matching in the band. All its qualifying columns are real cycles in the chosen host representation. The restrictions on marker costs remain the same. The signed graph here only controls which real vertices of a marked pair are used. No parity of an actual physical edge length has been inferred from its bit value.

[The binary lift checks](check_signed_layers.py) and [receipt](check_signed_layers.txt) test the two cyclic lifts with all marks and with one omission, together with the residual loss bounds and both extremal constructions.
