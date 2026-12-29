# Moving a label through a tree with many nearby exits

29 December 2026 UTC. Written finite argument for the repeated leaf alternative. Every cyclic list is realized in one original graph, with a separate genuine replica per link. The argument allows repeated names at the moving positions and arbitrary physical slot prices. It does not identify distinct physical hubs.

## Statement and exact support assumptions

Use the tree and private arms of [replica tours](replica_tours.md). Let \(H\ge2\) bound the **logical diameter** of the tree. There are \(k\) distinct actual anchor labels with one arm each. A fixed integer \(B\ge2\) bounds the logical length of these arms. Each offers either a bounded bare menu with difference gcd one or two or a selected passage containing an active slot with its chosen interval. Use its low \(a\), the unit increment and its entire interval for different tests. Thus the translated menu for the increment calculation comes from a finite list. Use the same tree metric \(d\) with a twig of length \(a\) per anchor. The tree edges are units or have independent intervals \([l,2l+1]\).

The additional assumption concerns **exits on the tree**, which can go to names occurring anywhere, including the anchor names. For a fixed integer \(b\ge B\), on every path between anchor bases suppose every bare subinterval of \(b\) steps has an exit. An exit is a passage from a site of the subinterval to an outside label, using at most \(b\) logical slots, disjoint from the path except at that site. It can follow a branch off the path. For use on a part of the path, from a center toward one end, it must also avoid the part of the tree and the arms on the center side used by the entering and leaving anchors. This is automatic for a branch of the tree leading to a label through a private arm, or a direct label spoke. Two exits from distinct sites used below must have disjoint interiors and the inter-arm test along the subinterval must hold for them at all chosen prices. It suffices to require this when their sites are at least \(b\) steps apart.

Assume the finite replica property in [the recurrence argument](leaf_label_recurrence.md#1-a-finite-pattern-can-be-repeated-with-its-actual-label-names) on the anchor pattern and with **one extra exit** at a time. This last condition is enough even when two extra exit names are used on one cycle. Only one lies on each of the replaced projected links, and the two names must differ. Require actual disjoint copies for the finite list of requested links, with all the names preserved simultaneously.

Then
\[
       \boxed{\qquad k\le \exp\!\big(O_b(\sqrt{\log(2H)})\big).\qquad}       \tag{1}
\]
In particular a polynomial logical diameter in the number of different names is impossible.

One extra direct spoke can be included in the replica count although it need not give any change by itself. Any pair involving that name and an anchor has a variable passage via the anchor's leaf. If both names meet that same leaf, use the internal two-contact test there. Otherwise use the route in the indicated tree. Thus the bounded cluster projection gives a clique on the anchor names and the one extra name. For each fixed pattern size and price cutoff its count is linear in the number of outside labels, exactly as in [repeated leaf groups](repeated_leaf_groups.md#5-repetition-of-connected-clusters). In a typical limiting component choose all required single-extra patterns at the same finite occurrence. Their arbitrarily many disjoint replicas can be thinned greedily to make different chosen patterns disjoint off the labels, since each chosen finite support hits only boundedly many members of any one disjoint list. This does not assert a clique test between two direct spokes.

## Selecting pairs and a center

By the four-point comparison in replica tours, keep a fixed fraction of the anchors with physical diameter \(O_b(H+1)\). Give an anchor's twig weight equal to the interval width on its selected active route, or zero for a bare menu. Give tree edges their actual chosen widths. Write \(W_{uv}\) for the total weight on a path between two labels. It is at most twice its physical metric length, since a slot of lower \(l\) has width at most \(l+1\). It is an available interval width on a passage using those two arms. Put
\[
                 h=\sqrt{\log(2H)},\qquad \rho=e^{-h},\quad
                 J=\lceil e^{2h}\rceil .
\]
Suppose along a sequence that \(\log k/h\to\infty\). By the first metric diameter bound in replica tours \(H\to\infty\). Throughout the following selections the remaining set has size much greater than \(J\).

For the current labels write \(D\) for the physical diameter and \(W=\max W_{uv}\). Make these reductions, restarting the tests whenever a reduction occurs.

* If \(W>0\) and there is no matching of \(J\) pairs with \(W_{uv}\ge W/2\), delete the endpoints of a maximal such matching. This removes fewer than \(2J\) labels and more than halves \(W\).
* Choose a vertex \(w\) of the tree with at most half the labels in any branch off \(w\), counting twigs. Such a vertex is obtained by walking into an overweight branch until none exists. Partition the branches into two classes \(U,V\) each containing at least one third of the labels. One can use a single branch of mass between one third and one half if present, and otherwise accumulate branches up to one third.
* If neither class contains a matching of \(J\) pairs of distance at least \(\rho D\), retain one class and remove the endpoints of a maximal such matching there. At least one third of the previous size minus \(2J\) labels remain and the diameter drops below \(\rho D\).

Widths and diameters never increase. The first reduction occurs \(O_b(\log(2H))\) times and the second \(O_b(h)\) times, since the diameter stays at least two and positive widths are integral. Their total multiplicative cost is \(\exp(O_b(h))\) and the additive loss at most \(O_b(J\log(2H))\). Thus a final choice exists with both required matchings, the first unnecessary if \(W=0\). Call \(U\) the class having the distance matching.

Write \(R=\max_z d(w,z)\), so \(D/2\le R\le D\). Follow the tree path \(P\) from \(w\) toward one of these farthest labels, stopping before the final twig. At least half the labels lie off that first branch, in a set \(L\). The twig's length is at most \(B+W\), since a chosen arm has signed cost at most \(B\). The total width on \(P\) and this twig is at most \(W\), by extending the path to a label of \(L\). If \(P\) is empty, the same claim follows using any other branch.

## Finding a net of inexpensive exits

In each bare run along \(P\), cut successive full intervals of \(24b\) steps. Each supplies an exit of lower price at most \(256b\) at an interior site. Indeed select an exit in each of the four subintervals
\[
                  [b,2b],\ [3b,4b],\ [20b,21b],\ [22b,23b].
\]
Write \(a,g,c\) for their successive separations, so \(a,c\le3b\) and \(g\ge16b\). Suppose all four lower prices \(l_i\) exceed \(256b\). For each pair \(12,34,13,24\), the summed arm and intervening bare path interval avoids powers. Its lower is
\[
                 l_i+l_j+d_{ij}=D_{ij}+e_{ij},\qquad
                 1\le e_{ij}< b+d_{ij}/2
\]
where \(d_{ij}\) is the path separation and \(D_{ij}>400b\) is a power. These are four separate tests. Cancellation gives
\[
 0<2g-e_{13}-e_{24}+e_{12}+e_{34}
    =D_{13}+D_{24}-D_{12}-D_{34}<60b .
\]
Indeed the lower bound exceeds \(g-2b-(a+c)/2\). The difference is divisible by the smallest occurring power, a contradiction.

From these intervals take one inexpensive exit each. The coordinate \(q\) of this station is the distance from \(w\) along \(P\) at the chosen lows plus the exit's low. Sort by this coordinate, retaining label names, breaking ties arbitrarily. Put
\[
                               \delta=1000b(1+W).
\]
If the list is empty then \(R\le\delta\). Otherwise its minimum is at most \(\delta\), its maximum at least \(R-\delta\) and at most \(R+\delta\), and consecutive gaps are at most \(2\delta\). Indeed there are at most \(W\) active steps, their total low length at most \(W\), and at most \(24b(W+1)\) unused bare steps. The last twig costs at most \(B+W\). The displacement to a station in a full interval and through its exit is at most \(24b+256b\). These bounds control the endpoints and every intervening gap, regardless of the order of the stations after adding the exit costs.

## Keeping names disjoint

Place each remaining anchor name independently in a set \(A\) with probability \(1/2\), except that the first station's name is kept out if present. No other names are put into \(A\). There is a choice with these properties.

1. \(A\) retains at least one quarter of each of \(U,V,L\). In each of the one or two specified matchings at least \(J/8\) full pairs remain.
2. Every consecutive run in the sorted list using only names in \(A\) has at most \(4\lceil\log_2(2H)\rceil\) different names.

For the first claim use the variance bound for independent indicators, noting that removing the one prohibited name costs at most one pair of each matching and that different pairs of a matching have disjoint ends. The failure probability tends to zero. For the second use the union bound over at most \((H+1)^2\) sublists and the probability \(2^{-m}\) for any \(m\) distinct permitted names. No independence of successive station positions is assumed.

Take a longest run using only \(A\), measured by **coordinate span** \(L_0\), and set aside all its names. If there is no such station put \(L_0=0\). Even when the chosen run is a singleton, reserve its name. All permanent anchors will be chosen from the rest of \(A\). There remain \(\Omega(J)\) full pairs in each matching and many more than \(J\) individual available sites in each of the three indicated sets.

Select the following disjoint roles for a cyclic order.

* When \(W>0\), reserve \(200000b\) pairs of the width matching. Keep each pair consecutive throughout. Their intervals supply aggregate width at least \(100000bW\).
* Keep a separate fixed number of anchors with one common translated arm menu, large enough to supply every even increment in \([E,E+100000b]\), for a constant even \(E\) depending only on \(b\). Use both incidences at each such anchor and the finite-menu sumset argument. These anchors are disjoint from the preceding pairs.
* Reserve two further disjoint pairs with both ends in \(L\), each consecutive in the initial order. Finally keep one consecutive pair \(u_0,v\) with \(u_0\in U,\ v\in V\).

All these numbers are fixed before the growing graph is seen. They are available eventually. The prescribed pairs and singletons can be put in any order as consecutive units. The width and activation reserves together give all even increments starting at \(E\) with span at least \(40\delta\). This allowance is valid at every order used below. If necessary round down the aggregate available width at the width pairs to an even integer. Their choices are independent of those of the fixed translated-menu anchors.

## Two moving stations

For a pair \(u,u'\) reserved in \(L\), insert a station name between them. In the two fresh replicas take the same exit at the same coordinate \(q\). This changes the baseline by
\[
               d(u,w)+d(w,u')-d(u,u')+2q .
\]
The constant term is even and independent of the station. The paths to the station go through \(w\), by the choice of \(L\) and the exterior branch condition. The two paths meet only at the actual inserted name. They need not and do not use the same physical exit support.

If there is an \(A\)-run use the first reserved pair to move through the chosen run. Consecutive increments change by at most \(4\delta\), so the even intervals join and the span grows by \(2L_0\). With no such run keep the pair unchanged.

Use the second reserved pair for stations outside \(A\). Their first coordinate is the minimum of the list, and their last is at least the overall maximum minus \(L_0+2\delta\). Consecutive gaps are at most \(L_0+4\delta\). The doubled jumps are covered by the previous width. The two moving names and all permanent names are distinct, so these are independent choices of the two positions in one cyclic order. The resulting even span is at least
\[
                 40\delta+2L_0+2(R-4\delta-L_0)\ \ge\ 2R .
\]
If the list is empty the fixed span already suffices. All baselines start at even integers. The least price obtained is \(O_b(D+1)\) since the number of permanent roles is fixed, \(W\le2D\), and every used coordinate is at most \(R+\delta\).

## Inserting the long pairs

Among the remaining full pairs of the distance matching in \(U\) keep \(\Omega(J)\) avoiding every already used role. Insert their members in successive pair order just before \(v\), initially on \(u_0,v\). Each insertion replaces a link \(u,v\) with \(u\in U\) by \(u,z,v\) with \(z\in U\). Its baseline increase is in \([0,2R]\), since
\[
      d(u,z)+d(z,v)-d(u,v)
       = d(u,z)+d(z,w)-d(u,w)\le 2d(z,w)\le 2R .
\]
The two moving positions and the other reserves retain exactly their same increments. The new orders therefore join in one even interval. The final baseline is at least \(\Omega(J\rho D)\) from the consecutive long pairs. Since \(J\rho\to\infty\), the interval reaches at least twice its starting price and contains a dyadic. Each price is offered by a single honest cyclic order with private replicas. This contradiction proves (1).

## Scope

The argument works when the exits are direct spokes or bounded logical branches to terminal arms, including unbounded chosen lows. It requires the fixed mesh of exits on bare stretches. A branch that reaches an arm only at an uncontrolled logical distance is not automatically such an exit. Actual terminal names at the moving positions need not be represented by the anchored leaves. The proof uses no upper bound on through prices outside the chosen intervals.
