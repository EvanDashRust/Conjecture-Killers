# A matching costs at most quadratically in its simultaneous load

29 December 2026 UTC. A finite order argument requiring neither degree bounds nor prices. The opening application is [given separately](rigid_ladder_load.md). The actual cost of a connector plays no role in this reduction.

Let C be a simple cycle and T a matching of proper ears. The open ear interiors miss C and one another, and all tips are distinct. Suppose at most A of the ears can be used on **any one simple cycle** in this union. We can take \(A\ge1\) if the matching is nonempty.

Apart from \(O(A^2)\) exceptional ears, T splits into \(O(A)\) ordered ladders, each between two disjoint closed C intervals, **all** rail intervals disjoint. On each ladder the rungs are monotone up to reversing one interval. An exceptional ear may touch the interior of a retained interval. No lower bound on the number of rungs per retained ladder, or upper bound on intervening gaps, is needed. The conclusion is nontrivial when these ladders themselves carry many rungs.

## A piercing calculation

For a family of unions of at most d intervals along a line, a maximum disjoint family of size k gives a set of at most \(8d^2 k\) sites meeting every object. All intervals use actual sites, including their endpoints. For a proof, let W be the total weight of any fractional packing. Sample each object independently with probability its weight divided by \(4d\). Intersecting pairs have an endpoint of an interval of one object in the other. The sum of products of packing weights over unordered intersecting pairs is at most \(2dW\), since the weight at any one site is at most one. Thus the expected sample after deleting at most one per conflict has size at least \(W/(8d)\). By finite linear programming duality there is a fractional transversal of weight at most \(8dk\). In each object choose an interval on which this transversal has mass at least \(1/d\). Taking first right endpoints greedily on the line hits these intervals, and the intervals generating the points are disjoint. This proves the estimate. Circular intervals can be split at one origin if necessary.

## First cut

Take both closed C arcs between the tips of every ear as separate intervals. Disjoint arcs can all be replaced by their respective ears in one cycle. Thus at most A are disjoint and \(O(A)\) cut sites hit every arc. Delete rungs at the cut sites for the selection, at most \(O(A)\). Every remaining ear goes between two different interval pieces.

Next take any triple between the same two pieces whose orders are neither the same nor reverse. Make a double interval from the hull of the three tips in each piece. At most \(A/2\) such objects are disjoint. Indeed when reaching a fresh one both its intervals are still on the cycle, and whatever their current directions two rungs alternate. Replace the two gaps between their respective tips by these two rungs to keep one simple cycle. No previously used rung is lost. Thus a further \(O(A)\) cut sites meet every such double interval. Split and discard affected ears as before.

Call the resulting pieces old pieces. There are \(O(A)\) of them. Between any two, all surviving matches occur in monotone order, since otherwise a nonmonotone triple exists.

## The pair obstruction

In an old piece I take four sites \(x_1<x_2<x_3<x_4\) whose first two matching partners lie in one old piece J and last two in a different old piece H. Neither is I. Make a three-interval object from the **whole** span \(x_1\) to \(x_4\) and the two respective partner intervals in J and H. Again at most \(O(A)\) such objects are disjoint.

To see this, suppose s are disjoint. Each provides two four-port switches, one replacing the two gaps of the first rung pair by those two rungs, the other doing the same for the last pair. The \(n=2s\) switches have disjoint windows. Switch all and write k for the number of resulting circuits. We have
\[
                              n+1-k\le A/2.
\]
Indeed while there are several circuits, some switched site meets two circuits in its two passages. Otherwise reverting every site would still leave them separate. Revert one such switch to merge, continuing until a single physical cycle remains. Every unreverted switch supplies its two rungs.

There are \(2n\) exterior connectors along C, joining consecutive switch windows. At most \(O(A)\) go between different old pieces, by the cut-site count. A one-connector circuit must use such a connector since a rung joins different pieces. If \(k_1\) counts these circuits, the number of connectors not on a two-connector circuit is at most
\[
                              k_1+3(2n-2k+k_1)=O(A)
\]
by summing the surplus above two at circuits of size at least three. In each chosen object the gap \(x_2\) to \(x_3\) is a connector, by disjointness of the whole source hulls from the other objects. If on a two-connector circuit, the other connector joins J and H. Different objects require different such connectors since the gap in any source hull is within just one old piece. Hence \(s=O(A)\).

Pierce the three-interval objects by \(O(A)\) sites, giving the refined pieces. Again omit ears at the cuts. At the final list of \(O(A)\) pieces discard pairs of pieces carrying fewer than three surviving ears, costing \(O(A^2)\) in all.

## The remaining order

In each refined piece I' all remaining partners lie in a single **old** piece. Indeed if two different old partner pieces were involved, take three matches to each from one refined target piece apiece. The earlier second occurrence in I' gives two sites before the last two sites of the other triple. All three intervals of the resulting pair obstruction miss the piercing sites, impossible.

Thus for any old pair I,J, all retained matches lie in lists which are still monotone in the old orders. Split each list into runs on which its two refined pieces are fixed. There are at most as many runs as incident refined pieces since each side is monotone through its pieces. Each refined piece is charged to only one old pair. Hence the number of runs is \(O(A)\) in total. Their two rail hulls are mutually disjoint for the same reason. This proves the assertion.

For arbitrary ears the exceptional count here is an upper bound only. Unbounded ladders are possible, for example with a closing cap on each side and no exits from the rails.
