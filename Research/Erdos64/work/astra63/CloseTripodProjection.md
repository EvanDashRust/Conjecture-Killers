# Signed tripods with two feet in the same bin

29 December 2026 UTC. Finite weighted projection argument. This extends [the signed tripod saving](SignedTripodSaving.md) to two-bin records. It is not valid to charge the two feet to distinct abstract bins while reusing the same rail.

## Statement

Take vertex-disjoint physical path bins of at most \(B\) sites each, in two classes A and B (the letter B for a class is separate from the numerical bound). Each record joins two different bins, with two tips \(s<c\) on its A bin and one tip \(t\) on its B bin. All tips are distinct. Require the closed intervals \([s,c]\) of the records on each A bin to be pairwise disjoint. The order of the records and of their B tips is arbitrary.

Use private supports off the bins as in [the core proof](SignedTripodCore.md). A pair route misses the unused tip and every other bin site. Require fixed positive integer prices
\[
                 p=st,\quad q=ct,\quad r=sc,\quad
                 d=\text{rail distance from }s\text{ to }c
\]
common to all the records and at most \(B\). Some signed expression \(p+q-r,\ p+r-q,\ q+r-p\) has absolute value a nonzero power of two. We require genuine simple routes, but no two routes of a single record are used simultaneously.

If every bin pair carries at most \(h\) records and \(z=B/h\) satisfies \(\log_2(2B)\le z^{.0001}\), a dyadic-free system on \(n\) bins has
\[
                             O(nB z^{-.001})                      \tag{1}
\]
records. The statement is used only when \(z\to\infty\).

## The core

Give each record weight \(1/h\). The minimal dense induced system, shadow expansion and protected incidence vertices from [the signed core](SignedTripodCore.md#1-dense-core-and-incidence-expansion) use the two-bin incidence graph, with the weight and pair cap as in the link case there. For the expansion into paths keep both incidences to the A bin, one at each tip. A spanning tree in the unexpanded incidence graph uses only one of these when it chooses that adjacency. Every visit through a record in the expanded graph still has the required signed-star pricing, with total on the two spokes equal to one of the three positive prices.

The large-order contradiction there changes only at the central configuration. Apply the flank selection counting **records** on both sides, not individual contacts of a record. Each A bin has the disjoint interval order. Thus a central record has flanking exits strictly before \(s\) and after \(c\), with at least \(20h\) choices on each side. Choose two distinct protected neighbors through opposite flanks of its B bin at \(t\), and two more through opposite flanks at the A bin. The same disjoint linkage after deleting the central bins and records gives exterior paths from \(t\) to \(s,c\) of prices \(V_1,V_2\), meeting only at \(t\) and missing the whole open \(s,c\) interval. The three standard circuits have prices
\[
                       p+V_1,\quad q+V_2,\quad r+V_1+V_2 .
\]
These give \(p+q-r\) by adding the first two and subtracting the third. For the other signs use
\[
        (q+d+V_1)-(p+V_1)+(r+V_1+V_2)-(d+V_1+V_2)=q+r-p
\]
or interchange \(p,q\) and \(V_1,V_2\). All four circuits in this identity are genuine. Each uses both central bins and at least one protected outside bin. Between \(s,c\) use the original bin segment or a record route, as indicated. No external path crosses that segment internally.

Use the three-stem construction separately on each of the indicated circuits, keeping the auxiliary topological and price conventions of the core proof. The number of signed changes per system is at most twelve. For clarity, in the notation \(R=\max(B,\lceil\log_2(2n')\rceil)\) at a core of order \(n'\ge B^{5000}\), take \(R^{165}\) systems in place of \(R^{145}\). The number of arrays of signed differences from circuits of bill \(O(R^{10})\) is \(O(R^{120})\). Thus one obtains at least \(R^{40}\) identical systems while using \(O(R^{190})\) outside incidence vertices and \(O(R^{165})\) reserves, inside the original budgets. Take a distinct system per signed change. The final directed-cycle and padding calculation is unchanged. This proves availability of the same small core of order below \(B^{5000}\).

## Parents and a residue correction on one passive path

Argue by contradiction with at least \(nh z^{.999}\) records as in the cited saving proof. Use the \(st\) pair to construct the long parents and preserve the **whole record** as an option at each free contact. The bipartite parent path alternates the two classes. Count free internal contacts only at its B bins, still a constant fraction in the parent count. Before random activation discard any such contact whose A bin is on that very parent, at cost at most \(2\lceil z^{.004}\rceil h\) per B bin by the multiplicity cap. The passive labels for the remaining candidates are whole A bins outside the active parents. Thus both \(s,c\) of a retained record belong to the same intact passive path. The order used at this label is the order of \(s\).

Use Sections 1–3 and 5 of [signed saving](SignedTripodSaving.md) with those conventions. All fixed price classes are automatic. The peeling thresholds, multiplicity \(2\lceil z^{.004}\rceil h\), passive samples and active sector construction at the \(B\)-side tips are exactly the pair case. All initial chain turns on the passive side use \(s\) positions and route prices \(p\). The progression step \(W\le W_0=\lceil z^{.014}\rceil\) results from the active turns alone. Only the odd part \(u\) of \(W\) needs the tail correction.

At the last active label take the usual exit to a fresh passive A bin. From its arrival record choose an exit record on a fresh active parent with \(s\) in the same residue modulo \(W\), leaving at least one entire record interval strictly between the two chosen intervals. This costs at most two additional exclusions in the ordered class beyond the ordinary fresh-label test. At the intermediate unused record only its \(sc\) option will be needed. In particular the unused tip in its B bin, which can be on a visited parent, is never entered. This middle record is fresh because the passive bin is new and a record has only one passive bin. The two endpoint records and the optional middle record have distinct private supports.

Whether the traversal goes in increasing or decreasing order on the A bin, the two active links with the intervening passive passage now offer these four changes of the provisional residue:
\[
                   2p,\qquad p+q-d,\qquad p+q+d,\qquad 2p+r-d.
\]
The first uses \(s\) at both ends. Switching to \(c\) at the geometrically earlier record shortens the rail gap by \(d\), and at the later one lengthens it by \(d\). The last option instead bypasses the untouched middle interval by its \(sc\) route. The old provisional end link of price \(p\) is replaced by another of that price, and all new active turns are zero modulo \(W\).

The integer span contains \(r-d\), so it contains
\[
        (p+q-d)-(r-d),\qquad
        (p+q+d)-2p+(r-d),\qquad
        2p-(p+q-d)+(r-d).
\]
These are the three signed expressions. Therefore the four genuine changes generate all residues modulo \(u\) by nonnegative sums, and at most \(u-1\) extension steps suffice by shortestness in the residue graph. Each extension has actual additional bill \(O(B)\), negligible in the original common-window comparison since the active scale is \(B z^{.002}\) up to rounding. Reserved end links still use \(s\) at their passive ends. The terminal choice and common-window proof now gives a dyadic and proves (1).

## From an isolated long span to two narrow rails

Let \(F\ge L=\lceil\log_2(2M)\rceil\) tend to infinity, and write
\[
 \begin{split}
 h_0&=2^{\lceil(\log_2 F)^{110}\rceil},\quad \mu=\log_2 h_0,\\
 H&=2^{\lceil\mu^{100}\rceil},\quad b_0=2^{\lceil\mu^{220}\rceil},
             \quad U=2^{\lceil\mu^{8000}\rceil}.
 \end{split}
\]
Here \(h_0\) is independent of the multiplicity symbol \(h\) in (1). Suppose \(UL^2=o(M)\). Take at least \(M/F^a\) records as in [three separated contacts](SpareRail.md) with the same fixed \(a,c\) there, but imposing a cyclic span of at least \(4U\) on just one pair. That result removes the subfamily with all three spans at least \(2h_0\). Every remaining triple thus has exactly one close pair, of span below \(2h_0\), and its other two spans are above \(2U\) by the triangle inequality.

Cut the original cycle at the \(O(L^2)\) exceptional steps of [the price trim](route_trim.md) and one further step as needed, paying \(O(h_0 L^2)\) triples whose short arcs meet a cut. Indeed only a bounded number of tips can have each coordinate within the required rank distance, by disjointness. The sum of physical lower bills of all remaining short arcs is \(O(h_0 M)\) by the same overlap count. Omit arcs of bill above \(h_0^2\), at cost \(O(M/h_0)\). Keep only one short-pair designation and order on the cycle and thin greedily so all closed short arcs and opposite tips are disjoint, including across records. This costs a factor \(O(h_0)\) by logical distances and distinctness. Orient the short-pair arc as \(s\) then \(c\), with \(t\) its opposite tip. Keep a common \(p,q,r,d\), losing \(O(F^{3c}h_0^2)\) using \(c\) here for the fixed price exponent. One may also require common coordinate residues modulo eight for all feet, and a common designation of the short arm. There are at least \(M/h_0^{10}\) records eventually.

Use aligned physical coordinate bins of widths \(U,b_0\) on the trimmed pieces. At either width \(B\), cut-crossing short arcs cost \(O(M/B+L^2)\) records by disjointness. The A and B tips of any remaining record are in different bins. Color the finer bins by the independent red-blue assignment of their containing \(U\)-bins. Keep a fixed fraction with the double-tip bin red and single-tip bin blue. At both scales the hypotheses of the two-bin estimate now hold. Apply it to the subbank on pairs of multiplicity at most \(\lfloor B/h_0^{30000}\rfloor\). All numerical conditions hold for large \(F\), including the logarithmic one in (1). Thus at each scale only \(O(M/h_0^{30})\) records are on these thin pairs. Preserve the intersection of the two remaining banks.

Each bin has only \(O(h_0^{30000})\) possible neighbors in its scale by the original high multiplicity. Discard \(U\)-pairs with fewer than \(U/h_0^{40000}\) surviving records. This costs at most \(O(M/h_0^{10000})\). Select greedily disjoint \(U\)-pairs, giving at least \(\Omega(M/(U h_0^{10}))\) pairs since each choice excludes at most \(2U\) records. Within each, discard \(b_0\)-pairs with fewer than \(b_0/h_0^{80000}\) surviving records. There are at most \(O((U/b_0)h_0^{30000})\) pairs there before the discard, so \(O(U/h_0^{50000})\) records are lost. A greedy selection gives \(\Omega(U/(b_0 h_0^{40000}))\) mutually disjoint \(b_0\)-pairs in each selected \(U\)-pair.

All remaining rails have the required physical lengths. Every double-tip hull is disjoint from every other in its own rail order, and no small bin silently uses another bin's middle. Membership in a \(U\)-pair prescribes only the two rail intervals, with arbitrary relative order of its smaller pairs. The extraction is designed for [the clustered-tripod test](clustered_tripods.md) with ordered target scale \(H\).

[Finite controls](check_spare_rail.py) test the exterior identities, tail congruences and simultaneous spare-rail passages. [Receipt](check_spare_rail.txt). The asymptotic savings rely on the indicated core and progression results.
