# An ordered list with a second contact on the starting rail

31 December 2026 UTC. This is a path-bill transfer for a special order. The bill is now paid between the **specified** crossing ends. It can be added over subproblems whose prescribed passages are inserted simultaneously. There is no need to add arbitrary longest paths in those subproblems.

## 1. Result

Take disjoint paths X,Z, with integer coordinates measured from their specified ends. Let K denote the number of prices of simple paths from the specified X end to the specified Z end in the given union, U the maximum such price, and
\[
                        B=1+\operatorname{length}(X)+U.
\]
Take private records with two different X sites \(x_i,y_i\) and a Z site \(z_i\). All \(x_i\)'s are different and none is any \(y_j\). Repetitions among y sites and among z sites are allowed. Each record gives a prescribed \(x_i,z_i\) path of price \(p_i>0\) and a \(y_i,z_i\) path. Each path misses the rails internally. They can overlap within the record. Different records have disjoint open supports. No paths from x to y are needed here. Assume
\[
              p_i\le C |x_i-y_i|
\]
with fixed \(C>0\), and within each z group assume \(x_i+p_i\) injective. Both signs may be used as a hypothesis to allow reversal of the measured X coordinate.

Take r records with x increasing and z **weakly increasing** from the specified ends. Suppose one more crossing, the guard, goes from an X site strictly beyond **all x and y sites in the list** to a Z site strictly beyond all its z sites. Its interior misses the rails and tested supports. Then
\[
                       r^2\le10^5(1+C) B K .                     \tag{1}
\]
The hypotheses apply also in a subrectangle if K and U count in a larger system using this guard. We may extend along straight rails to reach each end.

## 2. True payment of the distinct groups

Keep a record of greatest price at each different z, giving representatives of prices \(h_j\). We prove
\[
                         \sum_j h_j\le 4C |E(X)|+8U,              \tag{2}
\]
where \(|E(X)|\) is physical length, subdividing integer prices. Split the representatives by whether x precedes y or follows it. In the second list read both orders backwards temporarily. Within either list we thus have x before y and **strict** increase in the z order.

Form the X intervals \([x_i,y_i]\) of the list. Choose an inclusion-minimal subcollection covering all its x coordinates. This has depth at most two, since among three intervals through one site two cover a redundant third. Color them with two colors of disjoint closed intervals, using the left-endpoint order. The selected representatives pay at most \(2C|E(X)|\) by the price hypothesis.

Assign each unselected representative to a selected covering interval. In a fixed selected interval of record i the assigned x sites are strictly after \(x_i\) and strictly before \(y_i\). Their z sites are strictly after \(z_i\) in this order. For intervals of one color the hulls of all these z sites including their pivots are disjoint and ordered, since the corresponding x sites are. No y coordinate of an assigned representative will be used.

For an odd positive number of the assigned representatives in one interval, make the two disjoint passages across its X and Z hulls as follows.

* From Z at \(z_i\) use the pivot to \(y_i\) on X.
* Enter X at \(x_i\), advance to the first chosen x site, cross to Z by its true record, advance to the next chosen z site, cross back to X, and continue. The last crossing ends on Z. Leave by the remaining Z suffix of the hull.

The pivot uses no \(x_i\). The other passage never reaches \(y_i\) and visits Z strictly after \(z_i\). None of the unused arms are required to avoid their own alternative. The two passages use every chosen price in full. If the number assigned is even and positive, use two odd lists together covering it, for instance all but the final member and the final member alone. With an odd number use one list. The empty test is the straight pairing.

All first tests in one color can be installed in a pair of disjoint through paths with either resulting pairing, by joining at the straight connecting stretches. The same holds separately for the second tests. For the reversed list restore the original orientations by reading the two through paths backwards. Close the far ends by the **one guard**. Every test now gives a single simple path between the original prescribed ends, regardless of the number of swaps. Thus each color pays at most \(2U\) on unselected representatives. This proves (2).

## 3. Weak order

We give the count using the last-position observation of [Vivian 635 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b42c836e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-635.md). The one-crossing prices \(\lambda_i=x_i+z_i+p_i\) are distinct within each z group. For each value keep the last x site attaining it. There are at most K such sites. With a group j of first and last x coordinates \(a_j,b_j\), every value of that group has its last site in
\[
                            [a_j,b_j+h_j].
\]
Indeed a later occurrence has no smaller z coordinate and its x displacement is at most \(p_i\). These intervals have summed integer cardinality \(D\le 1+|E(X)|+\sum h_j\le 10(1+C)B\), by disjointness of the original group ranges.

Keep groups of size at least \(r/(2D)\) times the cardinality of their interval. At least half the r records remain. Select intervals greedily by decreasing length subject to disjointness. Their total cardinality is at most \(2DK/r\) by the distinct last sites in the selected intervals. Threefold enlargements cover every retained x position and these are different integers. Hence \(r/2\le6DK/r\) for positive r. This proves (1) with room.

[Finite controls](check_ordered_wing_bill.py) and [receipt](check_ordered_wing_bill.txt) construct the two paths, close by an actual guard and test the payment including reflected lists and repeated y,z sites. They concern the routing and arithmetic in this lemma.
