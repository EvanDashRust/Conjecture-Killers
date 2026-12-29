# Closing a two-contact component at first use

29 December 2026 UTC. This is a structural reduction for the [two-defect circumference screen](two_defect_circumference.md) and a separate implementation using genuine [ear profiles](priced_ear_profiles.md). We keep a minimum in the class with circumference at most a specified number. All order comparisons in the first argument are deletions. They do not require a price inequality or any assumption about the global one-defect minimum.

## An exact two-contact rule

Use a nonempty finite simple graph avoiding dyadic cycles with minimum degree at least two and at most two bivalents. Minimize order first and then edge count, optionally subject to the given circumference bound. Call the result H. It is 2-connected, with exactly two nonadjacent bivalents. Their neighbors are cubic, and no two sites of degree above three are adjacent. By [the minimum argument](two_defect_circumference.md#minimum-properties), if removing two vertices gives multiple components, there are exactly two, each containing one of the bivalents in its interior.

Let K be an actual 2-connected partial graph of H containing a longest cycle C, \(|C|=c\). Suppose A is a component of \(H-V(K)\) with exactly two contacts x and y in K. Use all of A, both contacts and all incidences into A for the side, excluding the possible edge xy. Both contacts are present by 2-connectivity. At least one old vertex other than x and y exists. Thus A contains one defect.

**Both x and y have exactly two neighbors outside A, and those are already their K neighbors.** Indeed both already have at least two there by 2-connectivity. In \(H-A\) every other site has its old degree and just one old defect remains. If one contact had at least three remaining neighbors, this would be a smaller graph in the same comparison, impossible. In particular the arm occupies **every further incidence** at x and y. Neither contact can be used as the end of an additional chord, tripod or side later.

The assertion also works after previous such steps. For the physical K, regard each previously processed side as present in full. The side with its two contacts becomes 2-connected on adding a cap xy, since every component after a one-vertex deletion must still meet a surviving contact. The union with the prior K is therefore 2-connected. The cap is absent from the test. In a separated side the open interior now has its complete star and both contacts are closed. Future attachments cannot enter the represented interior. No charge is made for a second defect inside that region.

## Keeping a set of prices

Every proper passage in the side has at most \(\lfloor c/2\rfloor\) edges. Take two disjoint paths in K from x and y to C at distinct first hits, permitting trivial paths. The longer arc and these accesses supply an exterior path of length at least \(\lceil c/2\rceil\). This argument is on the real K, even if a previous side has been represented by just a row of prices in the calculation.

For \(c\le31\), the maximum price is therefore at most 15. The [profile result](priced_ear_profiles.md) supplies one of the following entire rows of actual alternatives:
\[
                    [2,2],\ [3,4],\ [4,7],\ [5,8],\ [6,15].
\]
Branch on the choice of row, retaining it only when **every** member is compatible with every old simple path between x and y. The paths need not fit together within a single row. There is one genuine choice per traversal in each test, and choices across different rows are simultaneous on different physical interiors. Ignoring other prices of the same component is a relaxation.

Represent A by a dummy of degree two between x and y. It has no further obligations and pays one of the two possible bivalents in the original H. For a row \([a,b]\), a path using this dummy gains \(a-2\) over its displayed number of edges and allows a further independent integer increment from 0 to \(b-a\). Only real endpoints occur in the price tests. Every path through a dummy therefore uses both its incidence edges. Sums of these increments are exact on the chosen rows. Two different dummy interiors do not intersect. In testing a chord or a tripod leg pair we omit a price if **some** choice on the old simple path creates a dyadic or exceeds c. A third leg is absent on that particular cycle. The pointer to the old price set is independent of the chosen path on every other cycle.

Closed contacts have stored degree three. Their true degree may be larger. Neither they nor their dummy can receive a further incidence. Degree prohibitions involving a high site are imposed only where its stored real incidences already certify that it is high. Missing a high-site restriction at a closed contact only relaxes the test. No rule about the neighbors of an actual bivalent is applied to an artificial dummy.

## Coverage and replay

Keep the [initial symmetry and 2-connected construction](two_defect_circumference.md#partial-construction). Every chosen old real deficient site can be frozen as bivalent, or followed through a missing incidence to a chord or a component with at least two contacts. Three or more contacts give an actual tripod with that site among its leaves. Exactly two give the rule above. A true completion survives at least one branch. A graph satisfying every obligation would stop this search as unresolved, since the relaxations alone cannot certify a physical counterexample.

The [code](paid_side_search.cpp) uses a mask of permitted ear lengths, with an interval of offsets attached to the current simple path. The low price can be clipped at c because every positive addition then exceeds c. There are at most two dummies and the maximum combined width is 18. Price endpoints cannot be dummies. Saturated sites can be visited internally. Cached rows are used only for the same current partial graph. The optional check inserts the path, enumerates simple cycles through the new edge, and tests the full offset range on each. Vertex and depth storage overflows are failures of the run.

The optional fourth argument runs a fixed number of workers. The main thread makes all branches through depth two. Each depth-two record consists of the entire partial graph and the lower chord-span bound inherited from the first case. Each is given once to a worker, with its own path tables and counters. The covered-record count and the global branch counts are checked before reporting completion. With one worker the same enumeration is executed recursively. The third argument specifies the last literal price audit. The output columns agree with the original screen, with orders now counting a dummy as one site.

## Current receipt

The [ledger](paid_side_search.txt) includes all completed rows in this run. Compilation used C++20 under Zig's C++ driver with optimization. Compute the first rows with `paid_side_search 3 24 12 5` and subsequent ones with `paid_side_search 25 31 0 9`. A separate single-process traversal through 26 gave exactly the same counters. The rows at 29, 30 and 31 closed after 32,965,030, 79,479,974 and 187,162,442 calls respectively. Together these rows exclude a nonempty dyadic-free two-defect graph through physical circumference 31. Results through physical circumference 29, skipping powers as initial circumferences, agree with the answer of the [uncompressed computation](two_defect_circumference.txt). This is finite computer-assisted evidence using a different set of intermediate states. At 28 the new search took 14,567,484 nodes and 79,298,030 path rows, compared with 27,084,737 nodes and 166,942,269 path rows. The program is designed for ceilings at most 31 and does not claim a search through an arbitrary circumference. See [the extended search](paid_extended.md) for the higher rows.
