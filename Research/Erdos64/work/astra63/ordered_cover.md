# A local cover or a cycle with short physical connectors

A finite consequence of the order comparisons in [two path targets](two_path_targets.md) and [ui scales](ui_scales.md). The proof uses two **source-to-label** arms at each record. It needs no long passage between its two labels. The quantitative version uses the physical sumset estimate in [logarithmic amplification](logarithmic_amplification.md). The last two sections give a distinct linear packing statement and a limitation for a single prescribed traversal.

## Setting and conclusion

Let P be a longest simple path between its fixed ends in a dyadic-free graph. Use m for its number of sites. A record has a source x on P and two different labels y,z on P. Sources are distinct and no source is a label. Each of the two arms x to y and x to z has a nonempty finite length menu, realized by paths internally off P using no edge of P. Different records are private except at their actual labels. Within one record there is no disjointness requirement.

Write d,p for the minimum and maximum of any one arm menu. Thus p is at most its rail distance by longestness. Assume p≥R for both arms. The first, purely geometric assertion below does not require proportional excess. In the quantitative statements suppose

    p−2d ≥ ρ p,        0<ρ≤1,        ρR≥16.                 (1)

Use the following sumset input. For each collection of k independently usable arm menus with maxima at most H, their sum contains all integers in

    [Σd+u, Σp−v],     u,v≥0,    u+v≤E(H).

Such an interval can be a singleton. The application to genuine physical menus in [logarithmic amplification](logarithmic_amplification.md) gives E(H)=O(H log(2H)) for a bounded number of deficient sites per piece, the prescribed order bound and gcd one. A fixed translation of each menu does not increase endpoint loss. For instance take a leaf turn of [binary transits](binary_transits.md) with maximum M, minimum D and M−2D≥ηM. An access and exit of total fixed cost e≤ηM/2 give (1) with ρ=η/3 when η≤1. This calculation **does require paying for the access**. Without that bound or another proof of (1), only the geometric and packing conclusions follow.

Put b=floor(ρR/8), with bins of b consecutive sites on P. Suppose first that p≤KR with fixed K. Then there is a set of

                     O_{ρ,K}(m log(2R)/R)

actual labels meeting every record's pair except those with **both labels in one bin**. In particular it covers every pair at separation at least b. The assertion is also local on any subinterval containing the three tips of all records being counted, replacing m by the interval order plus O(b). For p≤R^K the same proof gives O_{ρ,K}(m log²(2R)/R). There is a version with no comparability restriction below.

This bounds a cover, not the total multiplicity at it. A single pair may support arbitrarily many records as far as this conclusion is concerned. Nor does the assertion bound the order of a global minimum.

## A finite geometric dichotomy

First use any integer bin size 1≤b≤R/8. Take k records with **pairwise disjoint label pairs**, no label pair contained in a single bin. Thus all 3k tips are distinct. Write B for the number of bins containing tips. Each source bin differs from both its target bins.

In a directed list X to T put the source positions in X of records with a target in T. Its two bins are different. Within any such list the targets are strictly decreasing in their interval as the sources increase. Indeed two same-order pairs would give the usual reversal. Temporarily join the ends of P by a formal edge. In cyclic order on four tips the inserted arms would be 13,24. Delete the rail portions 12,34, keeping the rest. This is a single circuit using the formal edge, and deleting that edge lengthens the fixed-end path. Both gaps are inside individual bins and the two gained arms pay strictly more.

The four-arm version uses cyclic order on eight tips, with arms

                         16, 25, 38, 47.

Remove gaps 12,34,56,78 inside bins. The new circuit goes in order 1,6,7,4,5,2,3,8,1 and retains the formal edge. Hence these arms too are impossible. In both tests the formal edge is only a way of specifying the retained ordinary path portions. Each gained arm is a real simple path and the used records are different.

Call a directed list heavy if it contains at least four records.

* The underlying unordered heavy bin pairs do not cross in the circular bin order. If two crossed, choose two records from the first heavy list and two others from the second. In each bin pair the within-bin orders reverse. The four-arm version applies. Thus there are at most 2B such unordered pairs by the elementary noncrossing edge bound, and at most 4B heavy lists with directions counted.
* A record in two heavy lists lies among the first or last **two** sources of at least one of those lists. Otherwise name the target bins T,U in cyclic order starting just after the common source bin X. Use two earlier sources from X to T and two later ones from X to U. They are four different records, with the earlier two grouped before the later two in X. The two within-list reversals give exactly the forbidden four arms. Charging these extreme positions costs at most 16B records.

For each remaining record select one light list containing it and the corresponding arm. At most six records use each unordered pair of bins. Retain one per pair. This gives a simple graph on the bins with at least (k−16B)/6 edges, each backed by a different record. Every simple circuit of length l lifts physically, using precisely l independently variable arms and at most l(b−1) ordinary rail edges. Indeed in each visited bin use the interval between the two participating tips. The bins are distinct, and all arm interiors miss P. A third tip does not have to be traversed inside a record.

This is already a dichotomy for arbitrary long arms. For example if k>16B+6B(t−2) with integer t≥3, a circuit with at least t arms exists. A graph of circumference below t is (t−2)-degenerate, by taking a longest path in each nonempty subgraph and considering its endpoint. Also, from any such lifted circuit a single traversal between the fixed ends of P can use at least half its arms. Cut the circuit at the first and last rail site that it uses, take the arc with more arms, and prepend and append the unaltered tails of P. The tails are disjoint from the chosen arc except at the intended ends. This only guarantees a number of changes of order k/B in general. The **circuit** is the object with the short connector bound.

## Turning that dichotomy into a cover

Take b=floor(ρR/8) and H=KR. On a lifted circuit the total fixed connector cost g is at most lb. Including g in the above interval leaves excess at least

              l(ρR−b)−2E(H).

If nonnegative this interval contains a dyadic, as the assembled cycle has length at least three. Thus, setting

              t = max(3, ceiling(2E(H)/(ρR−b))),

the preceding matching has at most (16+6(t−2))B records. A maximal matching of label pairs in different bins has its endpoints as a vertex cover of all such pairs. Using E(H)=O(H log(2H)) proves the first bound. This proof only requires the physical sumset input for the chosen circuits, without an assumption of simultaneous routing of different circuits.

If each arm only has a unit change and maximum at most an integer H, the entirely elementary bound E(H)=H² works instead. Use H terms each supplying consecutive prices for a seed interval of width H, then extend using both extremes of every other term. If there are fewer than H terms take a singleton. This gives the finite formula with its weaker dependence on H.

For a large ratio of prices, keep the same bins and the heavy-list step. Partition the selected light edges by 2^j R≤p<2^(j+1)R. At each j the circumference is O_ρ(log(2^(j+1)R)) by using the actual lower scale and H=2^(j+1)R. The bins are still small enough. Sum the edge bounds on the same vertices. For p≤R^K this proves the asserted log-squared bound. Without a polynomial upper bound the resulting estimate is O_ρ(m log²(2m)/R).

## A cover without any upper bound on the ratio

Here a second kind of localization is allowed. For each arm use D_j=2^j R≤p<2D_j and bins of size b_j=2^j b starting at the same end of P. For a given record call the two arms small and large according to their scale, with ties broken arbitrarily. Exclude from the cover requirement a record if, **at the larger arm's bin size**, the small arm's label lies either in the source bin or in the large arm's target bin. All other label pairs have a vertex cover of size

                           O_ρ(m log(2R)/R).

To prove this take a matching among the records requiring coverage. Form directed lists at each scale from the arms at that scale. If both arms of one record give the same list, count the source once and choose one target. Within-scale reversal and noncrossing hold as before. A record with a light arm is assigned to just one such list. Its count at that scale is at most O_ρ(B_j log(2D_j)) by the circuit argument, with B_j the number of bins.

For a record with two heavy lists, the small source bin is contained in the larger source bin by nesting. The two target bins are disjoint and outside the larger source bin by the localization test. If the record is interior after trimming two positions at both ends of each list, choose two earlier and two later records in the same cyclic target order as before. Each list gives a reversal using its own scale. The four gaps are all at most the larger bin size. The two larger arms alone pay strictly more than those gaps. Thus the four-arm test applies, so again every remaining record can be charged to a trimmed position. The cost is at most 16B_j per scale. Summing uses B_j=O_ρ(m/D_j) since D_j≤m, and the geometric series with one logarithmic factor. This proves the claim.

This last version can be used even when the turn between labels is short. If the two source arms are very different in scale, a surviving pair need not be close in absolute distance. The precise alternative is the larger-bin condition just stated.

## Linear packing when three turns are available

There is a separate statement without longestness or even dyadic avoidance. Take k disjoint triples of contacts in order on P. For each record allow all three possible pair turns on a support private from other records. These use no rail edges. If a turn traverses its unused contact, allow that as its only further contact with P. Require a turn and a single rail interval between its ends to give a simple cycle whenever those two ends are paired below.

Pair the 3k contacts consecutively from left to right, leaving only the last contact unused when 3k is odd. Project each record to a vertex, and include the paired rail intervals as edges, allowing loops and parallel edges. The resulting multigraph has degree three except possibly one vertex of degree two. Each even edge set is a collection of disjoint circuits. They lift to simultaneous simple physical cycles, with every chosen turn freely variable. The unused contact of a visited vertex is not interior to any active rail interval and is not an endpoint of an active one. The total rail cost for the **entire collection** is at most the length of P.

There is a collection visiting at least k/4 records. A uniform even edge set contains each nonbridge edge with probability one half by toggling a circuit through it. There are at most k−1 bridges and floor(3k/2) edges. The expected number of chosen edges is at least k/4. Every chosen vertex has degree two, so this counts the records. The conclusion concerns a collection of cycles. Each separate short circuit would have to pay its own sumset loss. This is not an assertion that the cycles concatenate on a single prescribed traversal.

## Limitation for a single traversal

Even for three disjoint records, a full traversal need not use them all. Put their contacts on the rail in the order

                              0 1 1 1 0 2 2 2 0.

In each record let a private three-spoke star connect its three tips. A path through the outer star 0 must skip one of the two enclosed pieces, since each enclosed piece has only the two bounding outer contacts for exits. Recursively define a word of height zero as three copies of its own symbol. At the next height put copies of the preceding word on fresh symbols between the first and second, and the second and third occurrences of a new symbol. The maximum number of stars on one fixed-end traversal is 2^h among 2^(h+1)−1 stars. Indeed at each recursion, the best count is the larger of twice the child maximum and one plus that maximum. This does not disprove a linear lower bound with a smaller constant.

For a physical degree-relaxed example with arbitrarily large prices, use a chain of t≥5 seven-site tiles on each spoke. A tile on 0 through 6 has edges 13,34,42,51,26,35,50,06,64. Use ports 0 and 1, one ordinary joining edge between successive tiles and one edge to each end of the spoke. The tile contributes [2,6] and has no dyadic. A two-spoke turn contributes every price in [6t+2,14t+2], with a power, a unit change and proportional excess. For k stars take an integer e with 2^e>4k(14t+2) and give successive rail gaps lengths 3·2^(e+3j) for distinct nonnegative integers j. Any cycle other than a local tile cycle uses a whole gap. For its largest gap 3D, the smaller gaps total less than 3D/7, and all turns together cost less than D/4. Thus its length lies strictly between 2D and 4D. The original rail is longest between its ends, since one omitted gap pays for all turns. Extra bivalents remain throughout. This example has sparse sources, and its label turns do not satisfy a successful fold. Its function is to test the routing assertion alone. Alternatively the private pieces and accesses of [repeated turns](repeated_turns.md) can be used, enlarging e to pay for their actual maxima. This retains successful folds and also the degree deficiencies of those controls.

Run `python -B check_ordered_cover.py` and compare [check ordered cover receipt](check_ordered_cover.txt) for the reconnection checks, all triple words through four records up to renaming, even-set averages and the tile calculation. The general cover, pairing and recursion are written arguments.
