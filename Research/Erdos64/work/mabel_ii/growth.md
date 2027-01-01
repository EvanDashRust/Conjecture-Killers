# A short path packing to a sparse cover, or exponential order

1 January 2027 UTC. The [two-round result](two_pass.md) does not assume a small cover on the circumference scale. Here we exploit such a cover, allowing the logical order n to be much larger. The argument counts an arbitrary set of repeated centers by its size alone, regardless of the exterior degrees. The exponential is in the **lowest unpaid price**.

## 1. Conclusion

Use the hypotheses of [two passes §1](two_pass.md#1-statement) without any upper order hypothesis. Suppose the unpaid edges F have a vertex cover Y of size \(o(M)\). Then
\[
                       n\ \ge\ M\exp(\delta H)                  \tag{1}
\]
eventually for some \(\delta>0\) on this sequence. More precisely it suffices that \(|Y|\le\epsilon M\) with a sufficiently small fixed positive \(\epsilon\) depending only on the fixed test, qualification and c. Thus this applies whenever the maximum matching of F is sufficiently small in units of M. In particular **one star**, or any bounded number of stars at arbitrary prices, is covered. The condition is on all the unpaid edges together, with no loss for their price classes.

Equivalently there are constants \(a,\epsilon,\delta>0\) and a fixed threshold so that for large M, if \(H\) exceeds that threshold, \(|Y|\le\epsilon M\), the exceptional sites number at most \(\epsilon M\), and all other unpaid slots have \(p\ge H\) with count loss at most \(ap\) in every window, (1) holds. Otherwise take a denying sequence with tolerances decreasing to zero and thresholds increasing to infinity. Use [the unit-toll bound](unit_toll.md) to locate this case when the window tests hold. Outside this case there must be a matching of size \(\Omega(M)\), even though a cover of size \(O(1+n/H)\) is always available at full-range prices.

## 2. A finite flow estimate

Here is the elementary quantitative fact we need. In an undirected graph D on at most n vertices, let A be m starting vertices, T a target set, possibly containing starts. Assume for every set U disjoint from T, with its external vertex boundary in D,
\[
              |U|\le C\big(z+|\partial U|\big),\qquad
             C\ge1,\quad 0\le z\le m/(8C).                      \tag{2}
\]
Then for \(L=\lceil 1000 C\log(2n/m)\rceil\) there are at least \(m/(1000C)\) vertex-disjoint paths from A to T, each using at most L **vertices**, counting its two ends. They may use the same vertex as both ends of a zero-step path. One can trim each to have no other A or T vertex.

To prove this maximize
\[
                  \sum_P(1-|V(P)|/L)\, f_P
\]
over fractional path packings with unit vertex capacities, using simple A-to-T paths. An integral optimum exists. Split each vertex into an in-site and an out-site with capacity one and cost \(1/L\) on the internal arc. Use the doubled directions of the old edges, a source to A and exits from T to a sink, at zero cost. Close the flow by a sink-to-source arc of cost \(-1\), with all non-unit capacities taken to be n. Integer-capacity minimum-cost circulation has an integral optimum. For example a nonintegral optimum with as few fractional arcs as possible would have an undirected cycle of fractional arcs by conservation. Perturb either way around it. The cost change must be zero, and one can make another arc integral. Discard cycles missing the sink-to-source arc. This proves the assertion about the path LP by decomposing ordinary flows, also for fractional values. We can discard zero-gain paths.

If the optimum were less than \(m/(1000C)\), duality would give \(x_v\ge0\) of total cost less than this with every A-to-T path having vertex weight at least 1 at weights \(x_v+1/L\). Let \(U_t\) be the set reached from A at total weight at most t, counting both ends. For \(1/4\le t<1\), this set avoids T and has size at least \(m/2\) by the one-site tests on A and the total cost. Consequently (2) gives \(|\partial U_t|\ge |U_t|/(2C)\).

For \(t\in[1/4,3/4]\) put \(J_t=\partial U_t-U_{t+1/L}\). A vertex v of this set, of weighted distance d, satisfies
\[
                    d-1/L-x_v\le t<d-1/L .
\]
The lower inequality follows by extending from a reached neighbor. Thus \(\int |J_t|\,dt\le\sum_v x_v\). On a grid of spacing \(1/L\) in this half interval, shifted uniformly within the first step, some shift has total \(|J_t|\) at most \(Lm/(1000C)\). At most \(8L/1000\) grid tests have \(|J_t|>m/(8C)\). At every other step
\[
              |U_{t+1/L}|\ge(1+1/(4C))|U_t|.
\]
We have at least \(L/3\) such steps, other steps never shrink, and \((m/2)(1+1/(4C))^{L/3}>n\), a contradiction. Each positive-gain path contributes at most one, giving the packing claimed. This argument charges the vertices of a long path against a growing ball only through their **dual price**.

## 3. Short access to an unpaid spoke

Take C the maximizing rim of [two passes](two_pass.md). For this application write B for the constant in marked slot loss at fixed \(J,\gamma\). Work in the opening with Y deleted and disregard the exceptional edges. Let A be the C sites outside Y and T the vertices outside Y incident with F **in the original graph**. We have \(m=|A|\gtrsim M\). For U in the remaining graph disjoint from T, retain its sites, their incidences and their other endpoints, omitting the exceptional edges. Mark the boundary sites, Y, the marker ends and all exceptional sites, including those of U. No F edge touches U. All other sites kept as unmarked have their complete stars with the permitted effective prices. Three neighbors are supplied by the original completion, also for a set whose outside neighbors are marked. Thus (2) holds with \(C=\max(B,1)\) there and \(z\le3+|Y|+\#\text{exceptional sites}\). This argument still works with isolated additional marks, and the marked comparison counts exactly one site per high center. Choose the tolerances on \(|Y|\) and exceptional sites to make (2) applicable.

The resulting \(\Omega(M)\) stems have length \(O(\log(2n/M))\) and distinct ends in T. Trim at the last A visit before the first T hit. Append an F edge at that hit. Its other end must be in Y, since Y covers F. The extended paths are private except for the last labels. At most \(O(1+M/H)\) can simply follow a C edge. The number ending at off-C labels is at most \(2|Y|+o(M)\) by [the quantitative exterior test](../astra63/off_rim_price_tail.md#1-setting). Every extension has a genuinely nonbare F edge and a diverging price. Taking \(\epsilon\) small enough still leaves \(\Omega(M)\) proper C-ears through F.

If \(\log(2n/M)=o(H)\), all these ears violate [arms (2)](arms.md) together. By subselection this gives a positive lower bound on the ratio, proving (1). No smaller-order comparison identifies all Y endpoints simultaneously. A logical expansion estimate, actual disjoint stems and the price test on a simple rail are used in that order.

The same flow conclusion only needs a **local** cover. It suffices that the edges incident to vertices reachable without passing Y within L steps of A have the fixed alternatives or end at Y with the stated F data, since the reached sets in the dual comparison are confined to this radius. Off the reached sets the original clipping and exterior tests must still hold. Without an order bound, a large distance between C and the affected leaves remains possible.
