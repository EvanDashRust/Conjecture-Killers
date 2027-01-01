# Growing one genuine cycle by retesting the pieces it used

1 January 2027 UTC. This is a different approach to the light price bill. It starts with a cycle of physical price roughly t times a logarithmic factor. All further selections are **additional simple ears** on light intervals. The new, potentially long, active cycle need never be tested arithmetically. Each test on a piece of it has a much shorter return, even after many substitutions. The companion [projection step](expander_nested_loss.md) treats exceptional edges, since just finding a cycle before those exclusions is insufficient.

## 1. Weighted graph and target

Let t grow, \(u\ge t\) with \(L=\lceil\log_2(2u)\rceil=O(\ln t)\), and fix
\[
        0<x<y\le1/2,\qquad A=t^x,\quad B=t^y,\quad
                       \rho=y-x,\quad\Gamma=B/A .
\]
Consider a simple 3-connected graph T on at most u sites with positive integral prices. Assume:

1. The maximum edge price is \(O(t)\), diameter \(O(tL)\), and there is a simple cycle of price at least \(tL^2\).
2. For each edge e, from its two ends there are disjoint paths in \(T-e\) to two distinct sites of **any** specified set of at least two vertices, of total price \(O(tL)\). A shared source and target may give a trivial path. The pairing is unrestricted.
3. Each edge costs either less than \(A/2\) (light) or more than \(B/2\) (heavy). No positive signed sum of at most \(1000L\) simple cycle prices, each at most \(tL^{10}\), lies in \([A,B]\). Terms may repeat.

We will prove that T has a simple cycle of price at least \(tL^2\), up to a factor tending to one, whose total light price is at most \(1/L\) times its heavy price. A late cycle may greatly exceed the price cutoff in item 3. Only individual short test cycles enter signed expressions.

## 2. Every site is close to a heavy end

Each site can reach an endpoint of some heavy edge along light edges of total price \(O(A L)\). Here are the details of the [incidence argument](expander_two_prices.md#4-reaching-a-costly-spot-from-a-light-stretch). Group light edges by overlaps on edges of simple cycles of price at most B. Such a cycle costs less than A by item 3. Each nonsingleton class is 2-connected and has diameter and circumference less than A. Indeed along a chain of generating cycles, moving a designation while retaining the initial edge gives successive cycles of price increasing by at most A at each step, by [marker propagation](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). They never reach A since the first crossing would cost less than \(2A\). This bounds the distance to every edge. The [middle length test](expander_series.md#2-a-middle-length) then excludes any longer cycle inside the class.

Include heavy edges as singleton classes and use the incidence graph of classes and shared sites. Removing the heavy centers leaves girth greater than \(2B/A\). An incidence cycle on at most \(B/A\) centers would give an even edge set by joining each indicated contact pair in its own class at cost at most A. The total price is at most B. Each simple cycle in a decomposition must stay in a single light class, impossible by odd contact degrees within each participating class. A nonsingleton center has at least three shared sites. Otherwise its private sites are separated by at most two vertices unless it contains all T sites. In the latter exception the only other possible edge lies between two shared sites. This exception is impossible in item 1. Any simple path inside the class has at most \(A^2\) edges, by comparing to a shortest path and counting displacements via the circumference. Even its **price** is at most \(A^2\), by summing each displacement in price, bounded by A, over at most A comparison edges. Adding the price of one outside edge does not reach \(tL^2\).

Away from heavy endpoints, site nodes have degree at least two and at degree two see a nonsingleton center by minimum degree three in T. Singleton centers have degree two. Thus a ball in the light incidence graph avoiding heavy endpoints for a sufficiently large constant times L levels would be a tree of minimum forward branching two every bounded number of levels. Its order would exceed the polynomial order of the incidence graph. A site private in one class first reaches a shared site in that class, if necessary. This proves the assertion.

## 3. A common short closure for any two sites

Choose a simple cycle \(C_0\) of price between \(tL^2\) and \(10tL^2\) by the middle length test and item 1. Begin with this active cycle. Keep the **entire** graph H consisting of the original cycle and all subsequently installed ears, including intervals no longer used on the current cycle C. A round makes simultaneous substitutions at disjoint intervals on C. Each new ear has price \(O(tL)\), two distinct contacts on a single old piece, interior off H before the round, and distinct new ears have disjoint sites. A piece is the original cycle opened at one edge for coordinate purposes, or a single installed ear. A chord is allowed as an ear when distinct from the replaced edge.

We will use a bounded number of rounds depending just on \(\rho\). The following two closure properties are preserved.

* Any two distinct sites of H lie on one simple cycle in H of price \(O(tL^2)\). Indeed for each site retain the piece on which it was first introduced, its parent piece, and so on to the initial cycle. The two ancestral lists together have only a bounded number of pieces. Their union with the initial cycle is 2-connected, since every retained ear has two distinct ends already in its parent's graph. Use a simple cycle through the two sites in this small union. This avoids every path with open part outside H except for its prescribed contacts, provided no such path duplicates an H edge.
* Any interval within one piece lies on such a short simple cycle containing the interval as an actual arc. For an installed ear, at its introduction return from its ends through its parent piece, using a simple parent interval. For an initial interval use \(C_0\). These closures are in H and need not be used by the current active cycle.

For a proper H-ear Q of price at most \(O(tL^3)\), twice its price is a signed sum of three eligible cycle prices. Use a short common cycle through its ends, add the two cycles made from Q with its two arcs, and subtract the common cycle. For two contacts on the same piece the doubled price of the intervening interval is also obtained in three terms, using the second closure property. Throughout, an H-ear has only its ends in H and is not a single edge of H. A proper chord is an H-ear. If the interval is light and costs at most \(B/2\), its price must therefore be below \(A/2\). This statement does not require Q itself to be light.

## 4. Few nonlocal contacts

Put
\[
                W=B/(100L),\qquad U=A L^4 .
\]
Partition the sites of H into windows, each either a singleton, or an actual light interval of one piece of price at most W. Split at all contacts between pieces, using singleton windows at such joints and at both endpoints of every heavy edge and at any opening of the initial cycle. Thus the nonsingleton windows have disjoint sites and their open portions belong either to the current cycle or wholly to retired intervals. Make further subdivisions greedily at W. If M heavy edges have been installed or initially present, p ears have been installed, and z is the total light price in H, the number of windows is
\[
                           v=O(1+M+p+z/W).                      \tag{1}
\]
Indeed cuts at contacts and heavy ends are linear in their number. Thereafter each maximal light interval before a further cut would exceed W on inclusion of the next edge. The omitted light cost is \(O(vA)\) since each omitted light edge costs below \(A/2\).

Fix a sufficiently large constant c. Mark every contact of a proper H-ear of price at most \(ctL\) with other endpoint in a different window. In each window choose a maximal set of marked sites at separations at least U. There are \(O(v)\) chosen sites in all, with constants independent of H. We give the argument also for use in the projection step.

For each selected site take one witnessing ear. Count a chord as a private group. If it was chosen in both directions retain one, losing a factor at most two. For the nonempty interiors take one root per ear with multiplicities. In the weighted graph off H choose an occupied root and a ball of radius \(jctL\) such that the number of roots in the ball of radius \((j+1)ctL\) is at most twice the number within \((j-1)ctL\). Some \(1\le j\le4L\) works by doubling. Keep the witnesses rooted in the inner ball, remove all witnesses meeting the middle ball and take that middle ball as one connected group. All removed witnesses were counted in the outer ball and the kept interiors lie entirely in the middle ball. Repeat in the remainder. This keeps at least half and gives disjoint groups outside H within each of which two indicated contacts are joined by a proper H-ear of price \(O(tL^2)\). Paths inside a ball can be taken via its center.

Two selected sites in one window cannot belong to the same group by the doubled interval test. For groups assigned at least two sites form the bipartite graph of windows and groups, one edge per retained start. A cycle through \(d\le20L\) windows would give a simple cycle in T using one private ear per different group and the interval between its two indicated contacts in each window. All groups are disjoint off H and all windows disjoint. Each interval costs at least U. Doubling this cycle's price and subtracting each of the d doubled ear prices gives twice the sum of the interval prices, between A and \(2dW<B\). This uses at most \(2+3d\) eligible cycle terms, each costing \(O(tL^3)\), by §3. Hence the incidence graph has girth above \(40L\). It has \(O(v)\) edges since group vertices have degree at least two. Indeed after pruning leaves the [entropy girth estimate](basis_moment.md#3-localizing-the-girth-estimate) gives average degree less than 2.4 for large u at this girth and order at most \(2u\). Thus edges are at most 1.2 times total vertices also before pruning.

For the groups assigned only one start take the originally chosen outside target in another window. Independently color windows in two colors and keep at least one quarter of the arcs from first-color starts to second-color targets. In this directed list the underlying multigraph has girth above \(20L\), by the same subtraction, using the guaranteed intervals just on the first color. On the second color a repeated target requires a trivial passage. Even a parallel pair would give a genuine simple cycle since its first-color contacts differ. The retained count is \(O(v)\) again. This proves the claim.

Equivalently the argument applies to a **given** collection of groups with disjoint open vertices, if any pair of their indicated H contacts can be joined privately at price \(O(tL^2)\) and the same two closure tests hold. In that case there is no need for the ball selection.

## 5. Reaching a private new ear

We use a consequence of the interval closure that avoids adding an error for every individual jump. If two sites in a single window are joined by a light path of total price \(l=O(A L)\), with all H contacts in that window, their displacement there is at most \(4l+3A\). To see this, split at all H contacts. Common edges of H account for at most l of the covered displacement, since all joints were cut. Other portions are proper ears and their coordinate intervals cover the rest. If the displacement exceeded \(4l+3A\), select disjoint closed intervals on that window of total length greater than \(l+A\) by greedy longest-first selection. This is possible since triple dilations cover all the candidate intervals. The portions giving these intervals have disjoint interiors, as they come from one simple path. Substitute them simultaneously on the short cycle containing the window from §3. The result is simple since the open parts miss H, including the entire return, and the intervals are disjoint. The difference of the two cycle prices exceeds A and is at most W, impossible. This comparison uses two eligible terms, however many intervals were selected.

Suppose at the start of a round the heavy price b on the active cycle is less than L times its light price w. Only light intervals of price below \(A/2\) will be replaced, each by a new ear using at least one heavy edge. Consequently no old heavy edge ever leaves the cycle, and
\[
            M\le2b/B,\qquad p\le M,\qquad
                      w\le z\le w+p A/2=w+o(w).                 \tag{2}
\]
The active total price is nondecreasing, so \(w\ge tL^2/(L+1)\). It follows from (1) and (2) that \(vU=o(w)\). After charging omitted edges and intervals of radius \(10U\) at all window ends and chosen marks we can select \(\Omega(w/U)\) active light sites, with separations at least \(10U\) in their own windows. For example greedily take a maximal separated subset outside these neighborhoods. A light edge has price less than \(A/2=o(U)\), so uncovered positions are within \(11U\) of an excluded center or a selected site.

At each selected site x take the light path of §2 to a heavy edge e, stopping on first reaching a heavy endpoint. It costs \(l=O(A L)\). No H contact on this path leaves the window of x. Otherwise its last H contact before leaving lies within \(4l+3A=o(U)\) of x. A common edge cannot leave there, by the cuts, and a proper ear to another window would mark that last contact, impossible. Write a for its last H contact, still within \(o(U)\) of x.

In \(T-e\) use item 2 from the ends of e to the sites of H, stopping at first hits, and adjoin e. This gives an H-ear Q of price \(O(tL)\) through e. In fact e cannot already be an edge of H since the reached endpoint would then have a singleton window. The path from a to the reached endpoint and Q together give paths from a to both Q contacts, with open parts outside H when the contacts differ. To check this when the reached endpoint itself is in H, a equals that endpoint and Q already has the stated property. Otherwise follow the light suffix from a to the endpoint and either arc to the required end, erasing loops. The graph used has no edge of H. Choose c of §4 large enough for these paths and for joining two such witnesses at any intersection outside H. Their prices are \(O(tL)\). Every contact must therefore be in x's window, as a lies far from the selected marks. Each is within \(A/2\) of a by the doubled interval test. The two Q ends themselves have span below \(A/2\) by the same test.

These new ears are disjoint even before substitution. Their contacts in a common window are in disjoint intervals by the selection spacing. A shared interior site would join contacts by a proper H-ear of price at most \(ctL\). Between windows this forces a mark too near one of the selected sites, and in one window it contradicts the doubled interval test. We can therefore substitute **all** these ears in their separate intervals of the active cycle. Only light edges were lost. Each gained ear contains a heavy edge and spans an interval of price less than \(A/2\), as used in (2). Retain the previous H and all the new ears as the next H.

## 6. Termination

An unpaid round increases the heavy price by at least \(c_1 B w/U\) for a fixed positive \(c_1\). Before it \(b+w\le(L+1)w\), so the new active price is at least
\[
                       c_2\Gamma L^{-5}(b+w)
\]
for a positive constant. If the polynomial order bound is \(u\le t^m\), take a fixed integer number of rounds greater than \(3(m+2)/\rho\). In each the short ancestral returns of §3 remain \(O(tL^2)\), now with a fixed constant depending on this number. If no paid cycle were found, for large t the repeated factor would exceed \(t^{\rho/2}\) at every round and force a price larger than \(O(ut)\), impossible on a simple cycle. Thus the required cycle exists. It retains at least the initial price \(tL^2\).

This proof never inferred a large signed offer from the price of the final cycle. Its order and degree data still need to be handled on the individual links when used for expansion.
