# From protected terminal intervals to thin geodesic triangles

2 January 2027 UTC. This uses just the [strict interval with the open-ball constraint](expander_sphere_strict.md) or its [lower-scale version](cheap_seed.md) for the input. No rank calculation is needed after that point. Both the thinness and the resulting layer bound refer to the **actual metric** of the tested graph. We also give the version for induced regions away from all lost stars.

## 1. The geometric implication

Let X be a simple dyadic-free graph. Suppose at integral distance L, for every geodesic section of length L there is a simple path between its ends at **every** integer price in
\[
                         [(1+\epsilon)L,\,(2+\mu)L]
\]
whose internal sites lie strictly inside both L-balls about those ends. Assume \(0<\mu\le1/2,\ 0<\epsilon\le\mu/10,\ L\ge100/\mu\). Then every side of any geodesic triangle lies within
\[
                                10^4L/\mu                         \tag{1}
\]
of the union of the other two sides. Corners and portions of different sides may coincide. Pairwise disjointness of the three original sides is not an assumption.

The same proof works for a fixed number of sides, with a factor for the number of sides. More precisely for any closed walk formed by q successive geodesics, every site on one specified geodesic lies within \(2000qL/\mu\) of the union of the others. Only the distinct original geodesic **occurrences** count in q. A side can be visited again as a different occurrence.

## 2. Shortening the connecting portions

Write \(w=4L\). Suppose a site v of a specified side P has distance \(D>2000qL/\mu\) from all the other sides. Consider closed walks using one nontrivial subsegment of P with v in its open interior and possibly one nontrivial subsegment of each other original side, in original cyclic order. Successive retained pieces are joined by arbitrary paths of cost at most w, including trivial joins. Every original piece is used in its original direction. Minimize the total number of **retained original edges**, not the connector cost. This collection is nonempty by the given closed walk. In the case of one piece the connector must join its two ends.

There is an important qualification to avoid an artificial tiny single-piece loop around v: require the retained P segment to include the original subsegment of radius \(D-w-1\) about v. This whole subsegment exists since both original P ends lie on other sides. A sole retained P piece is then impossible by geodesicity.

In the minimum, an interior site of one retained piece has distance **greater** than w from every site of any other retained piece. Otherwise follow the two pieces to such contacts, replacing the portion between them missing v by a shortest connector. If P is shortened, the new contact on it has distance at least \(D-w\) from v, so it still retains the required subsegment. The side with the chosen interior site strictly loses retained length. A possible zero-length fragment at a cut **endpoint** requires a little care because two short joins might meet there. For this reason permit single-site pieces in the minimization, charging zero retained edges for them and still at most one such piece per original occurrence. This convention still rules out a sole P piece. The shortening fits that convention and contradicts minimality.

Thus each connector misses every retained open interior. Indeed a point on the connector is within w of its end on some different retained side, including for the side incident with its other end. All retained original open interiors are disjoint and visited just once. The walk can have repeated vertices elsewhere. Keep the simple cycle containing v by splitting at repeated vertices and taking the closed portion containing v each time. Since v has distinct predecessor and successor and occurs just once, it survives on a genuine simple cycle, not on a reversal of one edge. This cycle keeps the entire chosen P portion, as none of its internal sites is repeated. Every other retained piece with an internal vertex is either kept in full or dropped in full for the same reason. At most \(qw\) connector edges and at most q additional single edges are needed outside the surviving nontrivial geodesic portions.

## 3. Actual length gain on one simple cycle

On every surviving geodesic portion omit up to w edges at each end, then take consecutive L-step intervals with the possible final remainder omitted. Keep the omitted edges and all intervening connectors fixed. The total fixed cost f is at most
\[
                           q(3w+L+1)\le14qL .
\]
The modified sections have total original cost a, with \(a+f\ge2(D-w-1)\) by the retained part about v.

All choices are compatible. On one geodesic this is [the strict open-ball calculation](protected_interval.md#1-tiling-sections-whose-small-balls-stay-inside). A modified open portion misses the other original pieces and all the choices on them, since its endpoints are internal sites of the retained piece at distance greater than \(4L\) from different pieces. It misses every connector as well: one end of that connector is on a different retained piece and the connector has length at most \(4L\). For this last claim, when the connector length is exactly at the radius of the separation argument, note that **every point on this connector lies within \(2L\) of at least one end**. An end on the same retained piece is at geodesic distance at least \(4L\) from each chosen interval endpoint, and an end on another piece is farther than \(4L\). Thus every connector point is at distance at least \(2L\) from the interval endpoints. This also applies to the remaining portions of a connector after splitting the walk.

There are \(a/L\) intervals. All integer sums of their prices are attainable on one genuine simple cycle, with fixed exterior of cost f. The upper end minus twice the lower is at least
\[
                        (\mu-2\epsilon-3/L)a-f>0
\]
by the choice of D. This forces a power of two, proving the assertion. The proof needs only the tested scale L. No changes are required in the discarded portions.

## 4. A layer estimate and its price consequence

Put \(h=\lceil10^4L/\mu\rceil\). In a component on n sites each geodesic lies within
\[
                      H_0=L+h\lceil\log_2(2+n/L)\rceil
\]
of **any** specified simple path with the same ends. Divide that other path in half, applying (1) to the geodesic and the two geodesics to the middle vertex. Continue until the comparison pieces have length at most L, where either end suffices. This is a one-directional statement from the geodesic to the competing route.

At root o, take two sites x,y of level t connected at level t or higher. Use the geodesic from o to y and the high connection to x to supply such a comparison (erase loops if necessary). For \(t>H_0+1\), the point on an o,x geodesic at level \(t-H_0-1\) cannot approach the high connection within \(H_0\). Thus it approaches an o,y geodesic within \(H_0\), whence \(d_X(x,y)\le4H_0+2\). At smaller t this bound follows immediately. The proof does not control the number of sites per level.

With the guarded inputs and the strict factor from [the improved seed](cheap_seed.md#1-distance-threshold), one may take
\[
     L=\left\lceil C\left(z+
       n^{(2-\theta)/(q+2-\theta)}
       \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n)\right)\right\rceil
\]
at fixed \(0<\theta<1/8\) and \(q\ge2\) under the stated guards there. All levels therefore have part diameter \(O(L\ln(2+n/L))\). The [ambient two-collar construction](two_sphere_interval.md#3-two-short-collars) can use this value for its H, with the new scale in place of the old seed T: its starting interval follows at once from the strict protected conclusion, and the crossing estimate uses only \(z+\tau_m+\ln(2n)=o(m)\) at a sufficiently large multiple of this scale, meaning an arbitrarily small fixed ratio by increasing that multiple. This obtains the full coefficient \(\lambda-\epsilon\) at \(C_\epsilon L\ln(2+n/L)\) without the square lemma. In particular \(q=2\) already permits every exponent above \(15/31\).

For an induced graph J satisfying the [intrinsic guard](expander_sphere_middle.md#1-statement-and-the-inductive-guard), the same local argument on any polygon with every chosen L interval guarded gives the same contradiction. It is not enough to know the guard just at the original two endpoints if an arbitrary new geodesic system in J is used.
