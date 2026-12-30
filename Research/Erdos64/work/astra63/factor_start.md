# Missing sockets on an initial path

30 December 2026 UTC. This is a written corollary of the uniform factor arguments. It uses no new finite table. A socket here means a vertex of a designated polygon. Its two polygon edges are always retained.

Take a family of disjoint physical polygons of one common order k. Match some of their vertices between different polygons with at most one matching edge per pair of polygons. Use the following proofs for k in the corresponding range.

* For odd k in the proved range at least nine use [the uniform odd rule](uniform_odd_factors.md).
* For the two-class test use [each verified row](even_center.md), [the pruned families](even_core.md), [the zero case](even_zero.md), [54](even_fifty_four.md) and [38](even_thirty_eight.md), [36](even_thirty_six.md), [34](even_thirty_four.md). A dyadic k itself requires no argument.
* At the ten remaining small even lengths use [the short-return test](low_even_pressure.md), with its own conclusion about the quotient in the absence of a dyadic.

Call a polygon deficient if any of its vertices are unmatched. The corresponding conclusion still holds under either of these conditions.

1. At most one polygon is deficient, with any number of unmatched vertices on it. There must be at least one matched edge somewhere.
2. There are two deficient polygons joined by a retained matching edge. One may have arbitrarily many unmatched vertices and the other has at most one.

Indeed in every proof listed here the full supply of matching edges is used at the terminal of an extending path. At earlier vertices only the indicated edges and polygon arcs are used. In case 1 start with a matching edge from the deficient polygon. If it has none, discard it and take the full system in a component with a matching edge. The path can never end at its first polygon.

In case 2 start with the specified edge in the direction toward the polygon with just one unmatched vertex. Initialize the allowed angle rule as usual. For the pruned family any supported initial shadow can be used. For the periodic rule at ten start at the prescribed first letter. At least one angle is permitted in every rule, giving two distinct sockets. At most one of them is missing, and the other cannot lead to the predecessor since the quotient is simple. Thus the path takes a second edge to a fresh full polygon. Now both deficient polygons stay strictly before the terminal. In both cases run the original continuation argument until contradiction or, for the short-return test, until obtaining the required circuits.

This proof also works with a prescribed initial path that already contains every deficient polygon before a full terminal, provided its internal angles admit a legal history under the rule being used. For the short-return tests with different rules, provide such a beginning separately for the particular rule whose conclusion is required. No assumption is made here that arbitrary separated missing sockets can be placed on a common legal path.

In case 2 one can therefore replace the single seam by an induced quotient path between the two deficient polygons, with a legal history in the indicated direction. In particular every shortest path is induced, though its turn condition still needs checking. The last deficient site still has two candidate sockets before the one loss, and no exit through either can lead to any earlier site. This supplies a full terminal for the preceding argument.

There is also a necessary routing condition when the desired conclusion fails. Start at any deficient polygon X and prescribe **any incident seam** as first edge. Extend to a longest simple path with this start and a legal history. Its terminal is deficient, since a full terminal would give the original contradiction. With exactly two deficient sites it must be the other one Y. If Y is missing h sockets, and the rule guarantees at least t distances at a terminal before losses, at least \(2t-h\) eligible exits there lead to distinct earlier sites besides the predecessor. Otherwise the path could extend by a fresh neighbor. This proves reachability to Y separately for every prescribed first seam. The paths need not be disjoint. The argument imposes no mandatory route that simultaneously realizes a collection of these witnesses.

For instance in the subcubic comparison with one bivalent site, if a spanning factor of the stated common length has no within-polygon matching edges and has simple quotient, only one socket is missing. In the two-bivalent case the two losses may be on the same polygon or on two polygons connected by an actual matching seam. The result does not rely on a comparison that would change the number of defects.
