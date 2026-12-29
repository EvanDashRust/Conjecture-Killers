# A growing integer reserve with a long exterior

29 December 2026 UTC. Written consequence of the earlier [two-contact or three-contact density alternative](low_density.md), [consecutive runs](consecutive_linear.md), [parallel passage argument](parallel_passage.md) and [no linear packing](no_lines.md). No value is asserted for the order thresholds. We use this reserve to remove the residue qualification in [the near-power argument](power_reservations.md).

## Statement

Use a growing sequence of finite simple 2-connected dyadic-free graphs G of order at most the [one-defect minimum N](terminal_comparison.md). Write c for the circumference, tending to infinity. Suppose \(z=o(c)\) sites have degree below three. Fix any longest cycle C.

There are distinct sites x,y, a true x,y reserve K with \(o(c)\) vertices and a connected physical subgraph F meeting K in just x,y with **no** common edge, such that

* K offers an integer interval \([l,l+r]\) of simple x,y prices with \(r\to\infty\) and \(l+r=o(c)\);
* F has \(o(c)\) sites below degree three, its minimum x,y price is \(o(c)\), and its maximum p satisfies
\[
                              c/2\le p\le c-l-r ;
\]
* every simple x,y path in F and every one of those reserve choices close together as a simple physical cycle.

For each fixed required run length, one can in fact choose the reserve of bounded order with a bounded additional low-site bill, independently of c. Different choices of the reserve may use different terminals. K can have exterior neighbors in G. In taking F it is the low-site cost of omitting those incidences that matters.

## 1. A reserve away from a prescribed longest cycle

Write \(n=|G|\). We have \(c=o(n)\) by [the long-object packing result](no_lines.md). Indeed along this sequence \(N=\infty\), so all its fixed-order one-defect tests are available. Its physical terminal test follows from the [three-edge result](full_third.md) and [unit change](unit_passage.md) for bona fide two-contact pieces. In particular it applies to each single longest cycle. Also every subgraph is 2-degenerate, so the degree sum is at most \(4n\).

Fix \(r\ge1\) first. Mark the sites of C, the low sites and if necessary additional \(o(n)\) specified sites. A two-contact interior U will mean a connected nonempty set off the marked sites with exactly two outside neighbors x,y.

For any such U keep U and x,y with just the edges touching U. Every vertex is on a simple x,y path. For an interior vertex take two disjoint approaches from it to different exterior contacts by 2-connectivity and first hits. No approach can leave U earlier. All interior sites are full. Thus if U contains a path of more than w edges, with w fixed sufficiently large for r, [the consecutive-run theorem](consecutive_linear.md) supplies \(r+1\) consecutive lengths. The number of low sites in this comparison is at most two. All graphs used for this step are at or below the actual order comparison.

If there is a linear packing in n of such disjoint open interiors, then one has bounded order by averaging. We may in fact keep a linear subfamily with this bound. Their outside neighbors need not be distinct. Use any one of them with its two contacts as the reserve. No contact lies in the interior of this chosen piece and C misses its open interior.

Otherwise pass to a subsequence with packing size \(o(n)\). Use [the original hitting argument](low_density.md#from-disjoint-interiors-to-a-cut). Among eligible interiors containing such a long path take a maximal disjoint collection of inclusion-minimal ones, and mark their neighbors and one site inside each. This kills all the eligible interiors. Indeed every eligible set contains a minimal one. Any such minimal one touching a selected set either leaves it by a now marked neighbor or is that same minimal set. At most \(o(n)\) marks have been added. A connected interior behind at most one vertex is already impossible off the marks by 2-connectivity.

We now have the exact small two-contact hypothesis of [the central-block application](parallel_passage.md#from-a-central-block-to-arbitrary-terminals-in-a-larger-graph). There are linearly many disjoint supports off the marks containing an actual 2-connected central block J. The blocks can be required to have arbitrarily large **fixed** minimum order. As in [the median-block argument](low_density.md), there are three distinct sockets in J and every other site retains its full ambient star. In more detail, take the two genuine inward label sites and the entry site in a weak record. When the entry has two incidences retain it in the record graph, otherwise start at its inward neighbor. The three spokes to the median block have bounded orders by the preceding two-contact exclusion, so the long-record threshold can be taken to force the prescribed large block. All other contacts with the outside of J are at its three sockets. This step concerns actual subgraphs, without using the artificial merger as a path choice.

In J every pair of distinct sockets has \(r+1\) consecutive prices for sufficiently large fixed minimum order by [consecutive runs](consecutive_linear.md), since at most three sites are bivalent. Of the disjoint supports we can choose one of bounded order on which the total **ambient degree** is bounded in terms of r. Indeed the total ambient degree of all of them is at most \(4n\). Use this J as the reserve. It is completely off C.

The argument with a linear packing or a sublinear subsequence gives fixed bounds along the whole growing sequence. Otherwise take a subsequence requiring bounds tending to infinity. For the given w either a positive linear packing occurs on a further subsequence, contradicting that requirement, or the small two-contact hypothesis and the central-block argument give the same contradiction.

## 2. The exterior

In the two-contact case there are disjoint paths between the two contacts and two distinct sites of C, internally off C and off the reserve, with possible trivial paths. If both contacts are on C use them. Otherwise Menger from the two contacts to C gives disjoint paths, neither of which can go inside U, as it would need one of these same two contacts to leave. Stop at first hits. In the three-contact case take two disjoint paths from the block J to C, trimming at their last J sites and first C sites. These two distinct J contacts are among the sockets. Take them as x,y. No particular pair was predetermined.

Delete the open reserve vertices other than x,y, deleting the reserve edges too. Keep the component F containing the two approaches and C. The longer C arc with the approaches gives an x,y path of length at least \(c/2\). For a two-contact interior the new F losses can be charged at x and y alone. For the central block they cost at most its total ambient degree plus two. In either case every reserve passage is now private from every F passage apart from the endpoints. Even two unit choices on different sides cannot coincide because the graph is simple and the edge sets are disjoint. This proves the asserted maximum bound by using the largest reserve choice.

Finally increase r to infinity sufficiently slowly that the bounds on reserve order and additional losses are \(o(c)\). This is a diagonal choice from the fixed-r statements, imposing no numerical rate. A shortest path inside the reserve has length \(o(c)\). Apply [the ambient distance theorem](external_distance.md) to F using this path. Its maximum is at most c and its number of low sites is \(o(c)\), so its genuine minimum is \(o(c)\). This proves the statement.

In particular a growing integer reserve can be used while descending in a *different* connected physical graph retaining a long path. Mere existence of consecutive prices on some paths in the whole graph would not justify this placement.
