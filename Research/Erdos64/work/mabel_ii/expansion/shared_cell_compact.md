# Overlapping cells with no bound on the multiplicity of shared contacts

2 January 2027 UTC. We can dispense with the [number of disjoint approaches to missing stars](shared_cell_diameter.md#3-a-circuit-consequence-with-a-linear-threshold-for-the-lost-incidences) when the chosen physical pair has a sufficiently large through core. The change is made on two different graphs. The count of prices needs only a metric bound on the graph of permitted passages. The unit change comes from the original physical incidences, including the forbidden extra labels. Its final realization uses no such extra label.

## 1. Counting on a longest path by bisection alone

Let F be any simple finite graph with terminals x,y, no edge xy, and at least one simple x,y path. Assume that \(F^+=F+xy\) has the bisection property at \(t\ge1\). Thus a geodesic in this graph is within distance t throughout of any competing path with the same ends. Let A be the prices of x,y paths in **F** and \(p=\max A\). At \(p\ge1000(t+1)\) one has
\[
                \boxed{|A|-1\ \gtrsim\
                          \frac{p}{(1+t)^2}.}           \tag{1}
\]
The proof combines the unweighted coverage with the [short change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) and the [tree count](../../astra63/tree_normalization.md#an-ordinary-terminal-count). No degree or order comparison or activated-path premise is needed for this estimate.

Take a longest simple path P at these terminals, of p edges, and put \(r=\lceil100(t+1)\rceil\). Every position more than r from both ends has a P site within r positions supporting an ear through r, strictly cheaper than its P span, **excluding the marker**. This is the [coverage test](metric_price_power.md#2-the-initial-domain) used alone. Here are the details.

If there is no such site nearby, the P window extending \(2\lceil t\rceil\) each way is geodesic in \(F^+\). Indeed a shortening decomposes at successive P visits and a first violating leg costs at most \(4\lceil t\rceil\) within this search. The marker could not have been reached because displacement before the first violation is bounded by that cost. Return by the two P flanks and the marker. The middle window site is within t of this competing path, hence reaches a P position at displacement at least \(2\lceil t\rceil\) within t steps. Splitting again at the first violation proves the coverage. Thus \(\gtrsim p/r\) distinct internal P positions support such ears.

Let \(k=|A|-1\). Assign one such ear per covered **supporting position**. The positions assigned chords cost \(O(k)\) by the short change count at one price, separating the two orientations. For every used component of \(F-P\), choose just one of its assignments. These chosen ears have private open parts and distinct assigned tips. Separating the two orientations again gives \(O(rk)\) used components at the r possible prices, by the same count. This method does not charge a separate short ear for each visit to a single component.

For all assignments to a single component connect the assigned P sites as pendant leaves through a tree otherwise in that component, ignoring lists of fewer than five here. Pairwise tree paths have cost at most their P spans by longestness of P. In disjoint consecutive groups of five leaves, the three leaves numbered 1,3,5 have pairwise tree paths **strictly** shorter than their spans. The two paths via any intervening leaf overcount the direct tree path by at least twice its positive leg. The ordinary tree count cited above now bounds the number of these groups by \(O(k)\) in total, exactly as in [the initial assignment step](../../astra63/linear_terminal_unbounded.md#1-statement). It permits overlapping tree routes in a single component. At most four unused designations per component remain. Consequently the total number of supporting positions is \(O(rk)\). This proves (1). The argument uses longestness here, so it does not have to thin general witness positions to prescribe a longest path as in [the arbitrary price count](radial_local_prices.md#3-a-longest-path-made-by-thinning).

## 2. A unit on the same actual pair

Now work in the [physical setting of overlapping cells](shared_cell_portals.md#3-the-incidence-graph-for-overlapping-closed-cells). For one connected induced U let Y denote **all** its exterior labels. Fix distinct \(x,y\in Y\) and take F equal to U with just x,y and their actual incidences to U. Let C be the set of U sites on simple x,y paths in F. Assume
\[
             |C|> C_1\big(1+|Y|+z_U+|U-C|\big),                \tag{2}
\]
where \(z_U\) counts sites of U low in the **original X** and \(C_1\) is sufficiently large for [the private input](finite_private.md#1-local-lemma) at one unit. One may replace \(|U-C|\) on the right by the number of C sites adjacent to \(U-C\).

Use the real induced graph on \(C\cup Y\), marking all Y, the original low sites there, and C sites adjacent to \(U-C\). These marks cover every missing incidence. Apply the private input. Its bounded adjustable open network is contained in C. Take a proper x,y passage in F using any one of its open sites. The passage cannot visit an omitted label, and it must traverse the network between both actual contacts because its endpoints are outside the open part. Consequently neither contact can be an omitted label. The unit change survives on a simple x,y passage still proper through U. Thus A contains a pair differing by one. The same argument with its own fixed constant gives any fixed number of unit changes.

In particular \(C=U\) whenever U is 2-connected and x,y have a choice of distinct feet there. Take any such two feet. Every U vertex lies on a simple path between them, by disjoint approaches to the two feet or a trivial use at a foot itself. Restore just the two chosen incidences. In this case there is no loss term in (2) except for the original lows and the number of labels. Even though all the omitted labels of Y were present in the local test, **none** is used in this physical traversal.

## 3. Circuits with many such turns

Use X of order \(n\le2N\) with \(T=n^{o(1)}\) in its original bisection bound. Use \(Y_i\), incidence circuits, their true proper maxima p and [the contact diameters L](shared_cell_diameter.md#1-a-fixed-pair-without-moving-an-endpoint) as there. The two selected labels are in one exterior component by the rest of a simple incidence circuit. Include the private inputs of §2. Fix
\[
              0<a<1,\qquad 0\le\zeta<a/3 .
\]
At all turns of such a circuit assume \(L\le n^{\zeta+o(1)}\), so the proper-pair graph \(F^+\) has bisection at \(t=n^{\zeta+o(1)}\). Count as successful the turns with \(p\ge n^a\) satisfying (2). Let j out of l be successful.

Then
\[
              \boxed{\quad j\le n^{4\zeta+o(1)}
                           +l\,n^{3\zeta-a+o(1)}.\quad}        \tag{3}
\]
Indeed all proper minima are at most \(n^{3\zeta+o(1)}\) by [the fixed-pair price bound](shared_cell_diameter.md#1-a-fixed-pair-without-moving-an-endpoint), obtained by applying [the sparse power estimate](metric_sparse_power.md) with the marker in \(F^+\). The same argument bounds the largest gap at a successful turn by \(p^\lambda\) for a fixed \((3+3\zeta/a)/4<\lambda<1\). All the estimates hold uniformly at growing n. The degree-free count (1) gives \(|A|-1\ge c p\) for some common \(c\ge n^{-2\zeta-o(1)}\) with \(c\le1\), and §2 supplies a unit pair. The count and the unit are both for the menu at the very same two labels.

Use the [constant number of price classes](cell_turns.md#3-a-constant-number-of-exceptions-with-no-shared-price-band) on the successful turns at fixed trimming fraction \(1/8\). At each class the [finite overlap lemma](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) requires just \(O(c^{-2})\) members even for this varying c. Thus the total number set aside is \(n^{4\zeta+o(1)}\) or fewer. Add the resulting intervals and keep all other turns at their minima. Every choice uses the actual prescribed pair in its own private interior. By the same dyadic comparison, the sum of the retained maxima is at most a constant times the sum of the l minima plus a constant, including the rounding loss of the bounded number of classes. Every retained maximum is at least \(n^a\), proving (3).

## 4. A separator paying no repeated incidences

Suppose in particular that the \(U_i\) are disjoint 2-connected regions, with no edges between them. Their exterior labels all belong to a set Y disjoint from them. They have circumference at least \(2n^a\), and each has at most \(n^{o(1)}\) actual labels and original low sites. Assume each pair of labels occurring together on an incidence circuit admits distinct feet in that region. This follows, for example, when all shared labels have degree at least four and high sites are independent, as in [the distinct-feet argument](shared_cell_portals.md#3-the-incidence-graph-for-overlapping-closed-cells). Then every turn has maximum at least \(n^a\) by the two disjoint approaches to a longest cycle, and (2) holds.

If the contact diameters L are subpower on all such turns, every simple incidence circuit has length \(n^{o(1)}\) by (3). The [physical separator](shared_cell_portals.md#4-a-physical-separator) therefore costs
\[
                         |S|+|C_Y|+n^{o(1)}
\]
sites, with S the distinct neighboring uncovered sites and \(C_Y\) a vertex cover of edges within Y. No count of all shared sites is paid when Y is independent. The original high multiplicities at each label are unrestricted.

Using (2) of [the contact diameter proof](shared_cell_diameter.md#2-what-a-large-value-of-l-requires) with subpower short generator scale, a polynomial-length incidence circuit under the other assumptions requires at least one omitted label with two neighbors at polynomial separation inside a tested \(F^+\). Their distance is still polynomial in X after deleting the omitted labels of that one region. In the three-label case this is an actual single-vertex turn. If all circuits have a positive fraction of turns satisfying the maximum and through-core conditions, the same conclusion holds.

This does not imply that deleting shared labels preserves 2-connectivity or a large circumference in their private remainder. In particular the through-core condition is essential to the unit argument as given here. [Finite controls](shared_cell_compact_check.py) and [receipt](shared_cell_compact_check.txt) check the coverage, the two-contact insertion, and the class costs on synthetic inputs.
