# Ordinary vertex cuts in many physical regions with shared exterior labels

2 January 2027 UTC. Apply [the unrestricted route proof](expander_integral_routes.md) inside disjoint physical passages, retaining the actual stars at all of their open sites. The distance is measured **inside the passage**, even if outside connections are very short and every region has access to the same high-degree labels. No bound on the greatest passage price enters the result.

## 1. A distance and width alternative

Use the simple 2-connected dyadic-free host X of order \(n\le 2N\), z low sites, strict test below N and the aggregate and slope inputs of [the integral proof](expander_integral_routes.md#1-statement). Use
\[
   2<Q<3,\qquad h=\lceil\log_2(2n)\rceil,\qquad
   B(r)=(1+z)\ln(2r)+n r^{1-Q}L_r^E
\]
at the same log conventions and sufficiently large fixed E.

Take a family of connected open vertex sets U. For each, partition **all** its actual exterior neighbors \(N_X(U)\setminus U\) into two nonempty banks A,B. All vertices in A must be connected to each other off U, and all vertices in B must be connected to each other off U. The two outside connection systems can overlap in any manner. In particular a single connected exterior containing all labels suffices. Keep the graph J on \(U\cup A\cup B\) consisting of all edges incident with U. Use proper paths between A and B with nonempty interior in U. Write
\[
   d=\min\{|P|:P\ {\rm proper}\},\qquad
   k=\min\{|D|:D\subseteq U,\ J-D\text{ has no proper path}\}.
\]
Equivalently k is the maximum number of proper paths with pairwise disjoint **open** parts. The endpoint labels may be repeated. This follows by Menger with undeletable banks, or by joining a single source and target to the respective inside neighbors and deleting the labels.

Suppose the open sets U are pairwise disjoint. At every sufficiently large integer r,
\[
   \boxed{\displaystyle
        \sum_{\min(k_i,d_i)\ \ge\ C_1rh}d_i\ll h B(r) .}          \tag{1}
\]
In fact a disjointness condition on just the **middle levels** in §2 suffices. Constants are independent of the counts of labels and of all ordinary incidence multiplicities. The open sets need not be 2-connected. For a single U with \(z\le1,\ d\ge n^b,\ b>1/Q\), this implies
\[
        k\ll (n/d)^{1/(Q-1)}\ln^{O(1)}(2n)=o(d).
\]
No simultaneous activation on distinct cycles is assumed. Section 4 makes the individual separators more precise.

## 2. The right height and an exterior parity

For one U put \(f(x)=\operatorname{dist}_J(A,x)\). Choose a minimum path \(P_0,\ldots,P_d\) from A to B. This is a genuine proper path and a J-geodesic. Define
\[
       g(x)=\max\{0\le t\le d:x\text{ is connected to some site of B
                                          in }J[f\ge t]\}.
\]
Every vertex of B has \(g=d\), every vertex of A has \(g=0\), and \(g(P_j)=j\). Exactly as in [the projection proof](expander_route_support.md#1-a-projection-on-all-real-vertices), \(g\le f\), it is 1-Lipschitz on J, and both ends of an edge increasing g have \(g=f\). The function need not be Lipschitz on X. However any X path starting in U and leaving it first hits A or B, paying at least \(\min(g,d-g)\) before leaving. This includes paths to an exterior label that sees many sites of U.

It suffices for (1) that the sets
\[
                      \{x\in U:d/8\le g(x)\le 7d/8\}            \tag{2}
\]
are pairwise disjoint, using each trial's own g. In proving this restrict to \(d\ge C_1rh\). Consider integer \(d/4\le j\le 3d/4\). Call it exceptional if some y with \(g(y)=f(y)=j\) satisfies \(d_X(y,P_j)>r\). The **total** number of exceptional indices across the family is \(O(B(r))\).

Here are the changes needed for [the packing proof](radial_thin_packing.md#2-one-type-of-failure-is-entirely-local). Set \(s=\lfloor r/3\rfloor\). On each P select exceptional indices in order with gaps greater than \(12s\), paying at most \(12s+1\) indices per selection. The centers \(x=P_j\) thus selected have disjoint closed X balls of radius \(6s\). Indeed these balls stay in (2) by the first-exit check, and on the same P a meeting contradicts g-separation inside J. Each center uses the corresponding y above. Everything through the annulus conclusion (3) of [§3 there](radial_thin_packing.md#3-the-other-centers-force-a-genuinely-expensive-parity) is local to these balls, using X triangles and the guarded rungs in X. In particular after the same charges for large balls and failed local tests, write \(u(x')=d_X(x,x')\). The component D of the annulus \(s\le u\le2s\) containing the point s steps along P back toward A obeys
\[
                    \operatorname{diam}_X(D\cap\{u=s\})<s/2 .
\]
Mark exactly the X edges between D and \(\{u=s-1\}\).

Use **two** walks joining x and y.

* The low walk follows P back to A and a shortest y-to-A descent in reverse, joining their ends off U. On the P descent u equals the first \(2s\) step coordinates since its short neighborhoods are inside J. Every later point before reaching the exterior has f-level below \(j-2s\), so cannot return to this annulus, by Lipschitz continuity inside the ball. The marked boundary is crossed exactly once, at the specified initial s-step point. On the other descent, points up to step s have u at least \(2s\) by \(d_X(x,y)>r\). Later points have f-level below \(j-s\) and cannot use a marked edge. The exterior path avoids the ball.
* The high walk joins x and y through B, using the P suffix and the high connection witnessing \(g(y)=j\), then connecting the B ends outside U. Every marked edge has its D end at f-level below \(j-s/2\) by the annulus diameter and the shortest ascent from x. All short witnesses to this diameter remain in J. Thus the high walk has no marked traversal.

These walks may meet one another repeatedly. Their concatenation is used **only** to certify nonzero parity on the cycle space of X. Indeed its odd traversal set is even and has odd marked count. Consequently some simple cycle of the minimum common representative is odd there. It must exit the \(2s\)-ball because the marked edges are a cut within that ball. As in [the common support estimate](radial_thin_packing.md#4-length-of-the-common-support-at-a-freely-chosen-scale), this spends at least s representative edges per center in disjoint balls, so the number of centers times s is \(O(B(r))\). This proves the asserted total width charge. Overlapping exterior paths require no disjointness for the parity argument.

## 3. The interior deletions

Use the support construction [on P](expander_route_support.md#2-one-fixed-set-of-ordinary-paths-and-regular-positions) at r. Include P, and test only full r-windows whose levels lie in \([d/4,3d/4]\). Use the original path elsewhere. All tested open r-ball intersections and their distance witnesses lie in (2), by the first-exit check. Every tested window is an X-geodesic. The total failures times r remain \(O(B(r))\) by alternating colors and [the compressed estimate](expander_binary_intervals.md#2-linear-support-for-the-protected-test) in X. The resulting S satisfies the linear bound (1) of the support construction on every g-interval.

In each trial take any disjoint family of g-intervals \([a,b]\subseteq[d/4,3d/4]\) of lengths at least \(C_0rh\). The conclusion (2) of [the integral proof](expander_integral_routes.md#1-statement) holds, summing the bad interval lengths across **all** trials. Badness here means a J-path between \(g\le a\) and \(g\ge b\) avoiding \(S\cap\{a<g<b\}\). To verify it:

1. Use the width charge of §2 above. Take W shortest in \(J-V(S)\) before trimming at a \(100Mr\) buffer inside the interval, as in [the choice of W](expander_integral_routes.md#2-choosing-the-shortest-avoided-path). Here M is fixed by the supporting length coefficient. Every short connector to S and every ball witness in a W test stays inside J by the first-exit check. Its g-buffer keeps that test inside the current interval. The J metric is sufficient for every geodesic comparison on P.
2. All W tests in alternating colors are in disjoint X domains. This holds across intervals in the same trial since their g-levels are disjoint and across trials by (2). Their total failures times r are \(O(B(r))\), separately from the P tests.
3. The [long-gap cycles](expander_integral_routes.md#4-a-long-time-away-from-the-supports-is-impossible) and [interpolated cycles](expander_integral_routes.md#5-large-dyadic-shifts-of-time) use only U sites. Their simplicity and the disjointness of all variable choices are exactly as there. In particular the high and low walks of §2 above are **never** used in a cycle-length calculation. The shortest W has length at most n, giving the same h for the binary shifts.

This proves the stated bound on bad interval lengths. Every good interval supplies an ordinary separator in U of size at most \(C_2(b-a)\) since g separates the two banks and the S vertices in a g-range of width l number \(O(l+r)\).

## 4. Integral consequences

Take \(l=\lceil C_0rh\rceil\) and disjoint intervals of length l inside the central half of each trial's levels. For \(d\ge C_1rh\) at a sufficiently large constant, these can account for at least \(d/4\) total length, even allowing one unused step between consecutive closed intervals. If \(k\ge C_1rh>C_2l\), no such interval can be good. The bound in §3 yields (1). In fact for the subfamily of all trials with fewer than \(d/(8l)\) good intervals in this construction, the summed d is \(O(hB(r))\). In the other trials there are \(\Omega(d/l)\) **pairwise disjoint** ordinary separators, each of order \(O(l)\). Every proper crossing meets all these separators regardless of its cost and of both label names.

One can take even just one trial with A,B connected in X and \(d_X(A,B)\ge2\). For the formal statement above choose \(U=X-(A\cup B)\), allowing a disconnected open set in this corollary. Indeed distinct components reaching both banks can be treated as separate trials with their own actual neighborhoods in A and B. Their distances are at least the global d. There is also a direct joint trial with the whole U: discard components not reaching both banks, use the original A,B throughout on the remaining ones, and apply §§2–3 unchanged. In this case J need not be connected, but every remaining component of U meets both banks. Distances to A are finite on all used U and B sites, and g is defined throughout there. Unused labels can be omitted. The low and high exterior connections hold by the two connected sets. Thus (1) uses the **total** number of disjoint ordinary passages, even with different components in U.

## 5. When the exterior already joins the two banks

There is a stronger and shorter test in one of the two exterior cases. If A and B are connected **to one another** off U, then a single parity suffices, with no condition on k. On the same family satisfying (2) one has
\[
                  \sum_{i:\ d_i\ge C_3r} d_i
                     \ll 1+z+n r^{1-Q}L_r^E                     \tag{3}
\]
for the subfamily with this stronger exterior property. Mark all edges from A to U in each trial. A genuine passage across U closed off U gives odd parity, possibly using intermediate labels on the exterior. There is a simple cycle in a minimum common representative odd for each nonzero test separately. Its successive visits to the labels include a passage through U from A to B since same-bank passages contribute even parity. That passage pays at least \(d_i/2\) cyclic edges in (2) at sufficiently large r. These payments are disjoint even if the representative cycles themselves are not. With t such tests their rank is at most t. Use [the free-scale support estimate](radial_thin_packing.md#4-length-of-the-common-support-at-a-freely-chosen-scale) at r to pay \(O(tr+1+z+n r^{1-Q}L_r^E)\). Absorb tr for sufficiently large \(C_3\) to prove (3).

Thus the main regime of (1) beyond that direct comparison is when the two banks are separately connected on the outside but **separated from one another** by U. There the incidence parity of a whole bank is zero on every cycle. The actual size of a vertex cut in the open graph then matters. Throughout, the assumptions of a physical connected exterior for each bank, and star retention for all ordinary sites, are essential to the proof.

The [shared finite checks](expander_route_checks.py) verify the projection and last-visit conditions on 994 systems of banks and the ordinary min-cut model against 2,169 disjoint passages. [Receipt](expander_route_checks.txt). These controls test the finite geometry independently of any size threshold in (1).
