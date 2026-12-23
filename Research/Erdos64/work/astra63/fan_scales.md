# Unequal adjustable tripods have summably sparse tip density

Let P be a simple path of m≥2 edges longest between its ends in its own parity in a finite dyadic-free graph G. Each member of a family has three distinct tips on P and supplies, for each pair of its tips, two P-ears of lengths p and p+2 with those tips. Ears must miss P internally. Assume distinct members have disjoint supports, including their tips. Options and tip pairs inside a member may overlap freely. Only one tip pair of a member is used in any one cycle or lengthening. Assume all p≥R and for each member the largest p is at most K times the sum of the other two, for fixed K.

Then for R sufficiently large,

    number of members = O_K(1 + m R^(−2/9) log^(14/3)(2R)).

In particular it is o(m) for m,R→∞. The only non-elementary dependency is (1) of [the adjustable projection theorem](adjustable_projection.md) for the light pairs. The multiscale all-heavy bound below does not require adjustability or an upper price comparison.

## Separating close tips

Use the smaller lengths p everywhere. An ear whose price exceeds its span has odd gain by maximality. The corresponding closed P intervals meet pairwise, since they share a tip within a member and two disjoint intervals from different members give a simultaneous positive even gain. By interval Helly they all contain some common site q. Discard the at most one member touching q. If there are no such intervals, use just one side with no cut. Every pair on the same side has price at most its span.

Call the two tips of the cheapest pair x,y and the third z. Write S for the dyadic floor of the cheapest price and B for the dyadic floor of the middle price, **capped** at the largest power of two ≤m. At least two tips are on the same side, so S≤m. Thus S≤B. The price of xy is in [S,2S), and xz,yz cost at least B. The latter are at most 4KB unless B is the cap, allowing an enlargement of K to at least one. At scale D take bins of D/128 sites on each side, with the final one possibly shorter and with all scales starting at the same site on each side. Use R large enough that these sizes are integral. These dyadic bins form a nested family. The number at a scale D≤m is O(m/D). In particular there are O(1) bins at the cap. The tips x,y are in distinct S-bins, and z is in a B-bin different from the B-bins of both x and y.

We record two consequences of the parity maximum. Give a chosen ear the bit of its price plus its two P indices modulo two.

* For two ears in different members using a common bin pair in the same bit, if the two within-bin gaps total less than the two prices, their tip orders are reversed. Otherwise the ears strictly interlace and replacing the two within-bin gaps by the two ears with the intervening section reversed lengthens P evenly. In particular this applies if just **one** ear costs at least the scale and the other has any positive price.
* Suppose two groups of two ears each use four different members. Within each group the two bits agree, the tips at the two ends have opposite orders, and the two gaps at those ends total less than the sum of the two prices. If the four endpoint groups lie in disjoint intervals in alternating order between the two groups of ears, this is impossible. In P order the eight tips are paired 16,25,38,47. Follow 1,6,7,4,5,2,3,8 between the original prefix and suffix. It omits only gaps 12,34,56,78, gaining evenly by the two bit agreements. The groups need not have the same price scale or even arise from disjoint source bins, provided their actual endpoint groups occur as stated.

## Heavy graphs and light pairs

At each S record all short pairs xy in their S-bins, regardless of B. Separately at each B record both long pairs xz,yz in the B-bins, regardless of S, counting a member only once at any one bin pair. Call a recorded pair heavy if it has at least five distinct members. At either kind of scale the heavy simple graph is noncrossing. For a proposed interlacing take two same-bit representative ears on the first pair and then two same-bit ears on the second avoiding the first two members. Apply the two preceding observations. Thus a heavy graph has O(m/D) edges at its scale D, and every induced subgraph on h bins has at most 2h edges by outerplanarity.

Members with a light short pair at S number O((m/S) S^(7/9) log^(14/3)(2S)), by retaining one member per pair, losing a factor at most four, and applying [the adjustable projection theorem](adjustable_projection.md). For a light long pair choose one such record per member. At each B below the cap the same estimate applies with S replaced by B and constants depending on K. At the cap there are only O(1) light records even if the prices are unbounded. The sum of these estimates over dyadic scales ≥R/2 gives the claimed bound for all light cases.

## All heavy, with B varying and S fixed

Fix S only. Write X,Y for the S-bins of x,y. Orient the heavy short graph with outdegree at most four, by repeatedly deleting a vertex of current degree at most four. Rename x,y according to that orientation so X is the tail. Split into a constant number of classes by the outgoing edge index at X and the three bits for xy,xz,yz. Thus **Y is a function of X** within a class and each of the three bits is fixed. Use one class henceforth.

List all ordered heavy long labels (D,U,J) with S≤D≤cap, where U,J are the two D-bins in either order. Their total count is

    O(Σ_{dyadic D≥S} m/D) = O(m/S).

An event is one member, with source x in X and target z. Reassign it to the **smallest** D≤B in this list such that x lies in U and z lies in J. The original B-label for xz is available. No upper price bound is used for reassigned events. Both long prices are at least D. The S-bin Y of y misses J, since on a single side y,z have distance at least D, and all partitions are nested. Also X⊂U.

In each one label, at most one event has any given X. Otherwise two events have the same X,Y,J. The x tips are in X, y tips in Y, and z tips in J, three disjoint intervals. By the first observation their x and y orders must be opposite, and each of these must in turn be opposite to the z order. This is impossible.

## Interval overlay

In each label sort the events by their fine source bins X. Charge its first two and last two events directly to the label (or all if there are at most four). Let I be the closed interval of fine bin indices from the first remaining source to the last remaining source, if any. Process the nonempty I's in increasing D, breaking ties arbitrarily. For an earlier label M and later label L, we claim

    at most one L event has its source X inside I_M.                     (*)

If there is such an event then U_M⊆U_L by nesting. There are two possibilities.

1. J_M⊆J_L. Compare the later xz ear with the earliest and latest xz ears of M, separately. In each comparison both sources lie in U_L and both targets in J_L. The later price alone is at least D_L, more than both gaps together, so reverse order is forced. Its source is strictly between the two old sources, hence its target is strictly between the two old targets, inside J_M. Its source already belongs to U_M. It should have been reassigned at or before D_M, impossible. In the case D_M=D_L both nested pairs of bins would be identical and the labels could not be distinct.

2. J_M and J_L are disjoint. Both miss U_M, since U_M⊆U_L. Suppose there are two later source bins inside I_M. The two corresponding L ears go from U_M to J_L. Choose either the first two or the last two events of M so that the two endpoint groups alternate with the L groups. Explicitly, in cyclic order U_M,J_M,J_L choose the first two M events, giving source M, source L, target M, target L. In cyclic order U_M,J_L,J_M choose the last two M events instead. The four groups are separated in line order up to a cyclic rotation. Each color has opposite tip orders by its own scale and fixed bit. Its two gaps are paid by its own two prices. The four-ear route gives a contradiction.

This proves (*). The placement of J_M inside U_L in case 2 is harmless. One only uses the two **actual** later sources inside the old interval, so J_M lies outside their group.

Maintain a disjoint interval cover of the union of the processed I's, each cell lying inside an earlier interval. Overlay the new interval I_L by deleting all cells it fully covers, trimming or splitting any partial cells, and inserting I_L as one new cell. At most two old cells are partial. By (*) each cell previously covered contributes at most one source event to I_L, so the number of new events at previously covered positions is at most two plus the number of deleted whole cells. There are only O(number of labels) such deletions in total, since the number of cells created per insertion is bounded. Events at uncovered positions are charged just once to those fine positions, since the covered union only increases. This bounds the number of events by O(m/S) including the discarded boundary events. Sum over the constantly many classes and then over the dyadic short scales S≥R/2, giving O(m/R) all-heavy events.

No sum over the unknown largest price was taken for a single fine pair, and the contraction of nested target labels in (*) used no simultaneous choices within a tripod.
