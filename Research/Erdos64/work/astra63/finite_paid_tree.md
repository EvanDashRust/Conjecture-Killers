# A finite incidence argument for paid paths

29 December 2026 UTC. This replaces Sections 5 and 6 of [linear packing](linear_packing.md). No limiting law is required. The proof uses a count of discrepancies over the integers, then a single range where every relevant continuation set agrees with a periodic set. Only paths below the chosen finite cutoff are required to lift.

## Input and conclusion

Use the priced bin system in case 3 of [Sections 3 and 4](linear_packing.md#3-physical-pricing-of-the-prefix), with its private supports off H. The bins lie off H. Fix a common type, including whether there are two or three bins per record and the role of a possible cluster. Recall the data.

* Every bin has one role. Each record has one incidence in each available role and its incidence at a bin has a distinct primary tip. In the two-bin case one role may carry a second tip within the same bin, making a cluster. These closed intervals are disjoint there. Different records in one bin have primary distances at least L.
* The positive arm price at role 0 is \(b_0\), with alternatives U. The arm price at role 1 is \(b_1\), zero for a simple pair. A triple has three positive prices with \(b_2\) at its third tip, even in a cluster. A turn costs the sum of the two chosen arm prices and uses only one through route in that record. All costs and turns have the genuine physical lift of [the private-prefix construction](linear_packing.md#2-private-prefixes-possibly-with-a-third-exit).
* At an unused record the payments from its primary tips of roles 0 and 1 are \(a_0,a_1\), ending in H. We have
\[
              a_0+a_1=2c+b_0+b_1,
\]
where c is a power of two, allowing one or two. If U varies, twice c is divisible by the two-part of its difference gcd. If U is constant, c is divisible by the two-part of \(b_0\).
* Fix \(T\ge200\) bounding the bin orders, individual arm prices including the alternatives, and both payments. Write m for the number of records and n for the number of bins. Let q count a maximum packing of disjoint physical cycles off H with lengths in \([L,2^{C T^2}]\).

For an absolute computable C sufficiently large,
\[
                          m\le 30n+2^{C T^2}(q+|H|).                \tag{1}
\]
The only graph comparison in this estimate itself is fixed-power projection in the stated ambient order class. All records are assumed supplied. There is no effective value here for the constants in the prior cut-order argument.

## Reductions at a finite scale

At each bin split its incidences into consecutive groups of at most 200, taking disjoint subpaths that retain every cluster interval. There are now at most \(n'=n+3m/200\) bins. The bipartite incidence graph has maximum degree 200.

Set
\[
       D_0=10^5T^2,\qquad U_*=2^{2T+12},\qquad
       J=10^6 T,\qquad P=D_0 U_*^{\,2J}.
\]
All are integers. Thus \(P=2^{O(T^2)}\). Take a maximal vertex-disjoint family of incidence circuits of length at most \(10P\). The physical lift of one uses primary contacts and has length at least L and at most \(30TP\), included in the stated range on taking C large. These lifts are disjoint. Delete the union, discarding all incomplete records. At most \(2000Pq\) records are lost. The incidence girth is greater than \(10P\).

We show that whenever the remaining number \(m'\) of complete records exceeds \(20n'\), a paid opening of dyadic price at most P exists. The construction requires at most \(10P\) incidence vertices. Delete those vertices and all incomplete records, losing at most \(2000P\) records, and repeat until the threshold fails. For each deleted bin regard its entire physical subpath as occupied. Include every record and bin used in any payment or local replacement, including all the neighboring bins of the used records. Thus the resulting openings have disjoint interiors off H. At most \(2|H|\) occur at any single price by [fixed-power projection](two_direction.md#two-local-comparisons), with \(O(\log(2P))\) prices. This will give
\[
                       m\le20 n'+O(Pq+P\log(2P)|H|)
\]
and hence (1). Every peeling and choice inside the following proof of **one** opening is temporary.

## Discrepancy accounting

Peel all bins of degree below ten and their records. This costs at most \(9n'\). Retain all surviving incidences and write E for their number, so \(E\le3m'\). Each record has degree two or three and each bin degree at least ten.

For a directed incidence e let \(A_e\) consist of all continuation prices from its head, not counting the cost of e, on finite nonbacktracking walks. These are purely numerical sets until a short walk is selected. At a record entered from role i leave via a different role j paying \(b_j\). At a bin of role i, from the incoming primary tip move to the primary tip of a different incidence, paying the rail distance. Either end there with payment \(a_i\) for \(i=0,1\), or enter the next record at cost \(b_i\). Permit any alternative from U in place of the latter cost at role 0. At a cluster bin we also allow either of the following singly.

* Use the other tip of the outgoing record for its entrance, with the actual new distance and price \(b_2\) replacing \(b_i\).
* Replace the entire interval of a strictly intermediate cluster in a primary bin traversal by that cluster's turn of price \(b_i+b_2\).

For every directed nonbacktracking turn from e to f let \(w_{ef}\le2T\) be the baseline move cost. By concatenation
\[
                        A_e\supseteq w_{ef}+A_f.
\]
There is no prohibition on revisiting an old vertex in the definition of these formal sets, apart from the immediate reversal. Choose e uniformly among the \(2E\) arrows and f uniformly among its nonbacktracking successors. Then f is uniform too. Consequently for any nonnegative R,
\[
 \mathbb E\,|[0,R]\cap(A_e\setminus(w_{ef}+A_f))|
  \ \le\ \mathbb E\,(|A_e\cap[0,R]|-|A_f\cap[0,R]|)+2T=2T .
\]
Every ordered turn has probability at least \(1/(400E)\). Taking R arbitrarily large proves that the **total number of discrepancies**, summed over every ordered turn and all prices, is at most \(800ET\).

Take the J disjoint intervals \([D,U_*D]\) with \(D=D_0 U_*^{2j}\), \(0\le j<J\). For one such interval at most \(0.0008 E\) turns have any discrepancy. Remove both records involved in each such turn, or the one record if the turn is at a record. This costs at most \(0.0016 E\) records. Next peel bins of degree below six, removing at most \(5n'\) more records. On every surviving directed turn we have the exact equality
\[
                {\bf1}_{A_e}(x)={\bf1}_{A_f}(x-w_{ef})
                  \qquad (D\le x\le U_*D).                          \tag{2}
\]
Here \(A_e\) are the **original** sets from after the initial ten-degree peeling. They can still be used for short paths after these temporary restrictions.

## A common period on the middle of the interval

At a bin take two primary tips i and j neither first nor last in the surviving order. Use common exits before both and after both in (2). The two translations comparing the incoming sets are opposite and of magnitude \(d=|x_i-x_j|\), the tip distance. Thus on the interval trimmed by \(2T\) at both ends the indicator at i is the indicator at j shifted by either \(d\) or \(-d\). On trimming by \(4T\), the indicator at i therefore agrees with a \(2d\)-periodic subset of the integers. Indeed two positions \(2d\) apart there have equal values by using j at their midpoint. Propagate this description to every other incoming incidence by a common exit, and to every outgoing one by an incoming incidence. For each directed arrow e this gives a set \(Q_e\) of period at most \(2T\) agreeing with \(A_e\) on
\[
                          [D+10T,U_*D-10T].
\]

From (2), \(Q_e=w_{ef}+Q_f\) on the whole integer line, since agreement holds through at least \(4T^2\) consecutive positions, at least the least common multiple of the two periods. All these sets within a surviving connected component have the same least positive period g. Indeed at a bin all the directed incidences are related by translations using common exits or entrances, and every record connects all of its bins. We have \(g\le2T\), and g divides twice the distance between any two internal primary tips as above.

Whenever a different move of cost \(w'\le4T\) is also available at a turn, the original continuation sets satisfy \(A_e\supseteq w'+A_f\), so \(Q_e\supseteq w'+Q_f\) by periodicity on the same long interval. Equal residue cardinalities imply equality and \(g\mid w'-w_{ef}\). Thus g divides the difference gcd of U in the varying case. For a cluster at role i and tip spacing h, use alternative exits from each direction and a strictly intermediate replacement to obtain
\[
                        g\mid b_2-b_i\pm h,\qquad
                        g\mid b_i+b_2-h.
\]
Hence \(g\mid2b_i\) and \(g\mid2b_2\). There are enough tips for these tests because the degree is at least six.

## Establishing an occupied residue

At every surviving bin delete its first and last incidences and their records. Partition the other incidences by primary coordinate modulo g, with g taken in the component **before** this deletion. There are at most two classes per bin. Repeatedly drop any classes with at most one remaining record, deleting those records too. The total loss in this paragraph is at most \(4n'\). We still have at least
\[
                         m'-18n'-0.0016 E>0
\]
records.

Choose a surviving record with primary contact in a role 0 bin and call its arrow to that bin e. Start with its payment \(a_0\). We may now follow any prescribed finite word of bin roles beginning with 0 and ending with 1, with no adjacent repetition. At each bin use an exit in the same class as the incoming contact, different from it, and then cross the entire record to the desired next bin role. At the last bin choose a different incidence in the same class for the payment \(a_1\). Use the baseline moves. By construction every turn in a bin costs zero modulo g. If role i occurs \(n_i\) times, the total including both payments is
\[
                               2c+2\sum_i n_i b_i\pmod g.            \tag{3}
\]

Write \(g=2^\nu u\) with u odd, and take \(r=\lceil4D/g\rceil\). We attain zero modulo \(2^\nu\) and \(2c\) modulo u as follows.

* When U varies we have \(2^\nu\mid2c\). The same holds for a cluster at role 0 in the exact case since \(g\mid2b_0\). Use the word \((0,1)^{rg}\).
* Otherwise U is exact. Choose \(0\le k<g\) with \(u\mid k\) and \(2^\nu\mid2c+2kb_0\), possible by the two-part assumption. For two bins \(g\mid2b_1\), since either \(b_1=0\) or a cluster is at role 1. Take \((0,1)^{rg+k}\). For three bins take \((0,2,0,1)^k(0,2,1)^{rg-k}\). Roles 1 and 2 then occur \(rg\) times each and role 0 occurs \(rg+k\) times.

There are between \(8D\) and \(14D\) bin visits. The actual continuation price on this word is at least \(8D\) and at most \(50TD\), since every bin turn is positive. It lies in the interval of agreement between \(A_e\) and \(Q_e\). Thus \(a_0+Q_e\) contains the entire desired residue in (3). Some dyadic between \(4D\) and \(2^{2T+4}D\) has that residue, since above \(2^\nu\) the powers on the odd part repeat with period at most \(u\le2T\). Subtracting \(a_0\) gives a member of \(A_e\) by the same agreement. The word has proved occupancy of the residue, while the opening may use an entirely different continuation.

## Why the short witness lifts

The terminal cost obtained is at most P. Take a witnessing continuation in the graph of the first peeling. The number of bin visits is at most P since every visit contributes a positive distance, including when a cluster interval is replaced. The main incidence walk, including its two endpoint records, is nonbacktracking. At a bin using a cluster replacement, the extra record differs from both adjacent records. The main walk is a simple path and these extra records are new, by girth. In fact the pattern obtained by including all incidence neighbors of the used records has at most \(4(2P+1)<10P\) vertices, so it is a tree with no unexpected identifications. In particular the other primary tip of a paying record, if traversed as part of its payment, has an unused bin.

Therefore all turns lift to genuine simple physical passages. Bin intervals used by different visits are in disjoint bins. Each record has only one use, including any local bypass or payment. Closing at equal labels would give a real dyadic. At distinct labels we obtain the asserted paid opening, completing the proof of (1).

This argument is an alternative to the stationary step. The earlier [finite controls](check_linear_packing.py) test the residue words and ordered-tip identities. Neither the covering parameters over the original graphs nor a certified absolute numerical obstruction bound are provided here.
