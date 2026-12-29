# A weighted selection on guided rungs

29 December 2026 UTC. These are physical order and length estimates for two short disjoint rails on a path above a gap. The larger price on a selected rung need not appear when its order is tested. The same vertex of the opposite rail may be the end of many of the routes. We distinguish the matching estimate, where that repetition is not allowed.

Use a simple terminal path P with a gap g immediately below its length and with all terminal lengths at most p. Assume the ambient circumference is at most \(2p\). Use two disjoint subpaths A,B of P of combined length less than g, with A ordered along P and B **opposite** to P. Use unit edge lengths on the actual rails, writing the coordinates as x and y. A rung is a proper P-ear between A and B. The following order test also applies to rungs **not** chosen for simultaneous use.

> If \(x_i<x_j,\ y_i>y_j\) and their prices are \(c_i,c_j\), then
> \[
>                   x_j-x_i+y_i-y_j\le c_i+c_j.                \tag{1}
> \]

Indeed a violation with disjoint open interiors permits the two-rung reversal, with a positive saving below g. For a meeting of the open interiors, split at such a meeting and join the two pairs of tips on each rail separately. The total after erasing loops is at most \(c_i+c_j\). The two joined prices are at least their respective rail separations since those spans are below g. Thus (1) holds also in this case. This is the order convention of [the corridor conversion](corridor_conversion.md).

## Paying alternating turns on the actual graph

The following payment is used in the next two estimates. Suppose the ends of A have an external connection internally disjoint from A and B and from the open interiors of the used rungs. For example a crossing P-ear whose tips enclose A and leave B outside gives this connection by extending along P at the ends of A, provided the indicated supports miss the crossing. For any pairs of private rungs having disjoint closed tip intervals on A and also on B,
\[
                       \sum_{\rm paired\ rungs} c_i\le 2p.    \tag{2}
\]
Here the pairs have distinct tips, all open rung interiors are disjoint and the intervals refer to the tips **at the prices being taken**. Replace each A interval by its two rungs and the intervening B segment, in either order on B. Close this one simple passage along the external connection. This uses a single simple cycle. Equivalently use two disjoint external approaches to the ends of A from the two terminals, with the same support exclusions. The result is a terminal path costing at most p. These alternatives are exactly [the two templates](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region) from one real crossing ear e. Any unpaired proper rung individually costs at most p by insertion on P.

## A matching at one price scale

Suppose the rungs form a matching with distinct tips on each rail and disjoint open interiors. At actual prices in \([T,2T)\), \(T\ge1\), their number m satisfies, under the support condition for (2),
\[
                              m=O(p/\sqrt T).                   \tag{3}
\]
Use the designated prices themselves in (1). Partition A into disjoint bins of \(\lceil4T\rceil+1\) sites, the last bin possibly short. Keep one parity of bin indices. The B coordinates in a later retained bin are strictly higher than **all** in an earlier one, by (1) and distinctness. If a retained bin contains h rungs, take a monotone subsequence of at least \(\sqrt h\) by Erdős–Szekeres, in either orientation. Pair consecutive terms. At most one is left over in each bin. Their B intervals are disjoint within and across bins. Thus (2) gives
\[
                \sum_{\rm retained}\sqrt h
                    \le 2p/T+1+O(|A|/T)=O(p/T),
\]
using \(T\le p\) for a nonempty list. Since \(h\le6T\), summing both parities proves (3). A dyadic summation costs \(O(p/\sqrt{T_0})\) over all scales \(T\ge T_0\).

## Selecting costly alternatives with moving scales

Fix \(C\ge1\). Each record i has a real size \(t_i\ge1\) and the following data.

1. A short rung with tips \(x_i,y_i\), of price at most \(Ct_i\).
2. A guide rung with tips \(a_i,b_i\), of price at most \(Ct_i\), with \(|a_i-x_i|\le Ct_i\). In the entire collection of **different** guides a B site occurs at most twice. A simple guide traversal has this property. One guide may be designated for multiple records.
3. An actual alternative rung of price at least \(Kt_i\), with tips \(x'_i,y_i\), where \(|x'_i-x_i|\le Ct_i\), for a common \(K>0\). The open interiors of these alternatives are private and the external connection of (2) is available for them.

The guide and the short choice may overlap each other or the long choices. Each record accounts for any set of A positions within \(Ct_i\) of \(x_i\). Then **the union** of accounted positions has at most
\[
                                 O(Cp/K)                       \tag{4}
\]
sites. The same estimate holds for the sum of lengths of disjoint such intervals. No factor for the number of scales or the multiplicity at \(y_i\) appears. If the long prices divided by their sizes tend uniformly to infinity, this charge is \(o(p)\) at fixed C.

Greedily select a remaining record of largest size t and remove every record with short A tip within \(16Ct\) of its short A tip. The deleted records together account for at most \(34Ct+1\) positions. Among selected records, order by the short A tips. They have successive separations exceeding \(16C\max(t_i,t_j)\), and this holds even for any two of them. The alternative A tips have the same strict order. By (1) the B coordinates \(y_i\) are nondecreasing.

Suppose five selected records have the **same** B tip y. The guides of the middle three are different because their A tips are near the respective \(x_i\). At least one of those three, say i, has \(b_i\ne y\). Its guide A tip lies strictly between the first and last short A tips.
 If \(b_i<y\), that guide is inverted against the first short rung. If \(b_i>y\), it is inverted against the last one. In either case the A separation alone exceeds the sum of the two prices by the selection rule. This contradicts (1). More generally a bound h on guide multiplicity gives at most \(h+2\) selected records at one y.

Thus split the selected records into at most four lists, each strictly increasing on both rails. In each list use the alternative prices and pair in that order. One leftover costs at most p. By (2), the total selected alternative prices are at most \(12p\), so the sum of selected sizes is at most \(12p/K\). This proves (4).

## If the exterior crossing meets some long choices

In the setting of [gap isolation](gap_isolation.md#statement), assume A lies in an isolated closed trim. Take an exterior P-ear e of length \(o(p)\) cutting off A, with both tips at positive limiting distance from A and with at least one tip outside every possible limiting contact from A. This means in particular that a vanishing-price P-ear from a point of A to that tip is excluded. For a family of private rungs with distinct tips on A, at most a bounded number can meet the open interior of e.

Indeed use A and the open interior path of e as two rails. A single-vertex second rail suffices trivially, and an empty one is harmless. Trim every meeting rung at its first hit of the second rail. These paths are fully disjoint, even if the far B tips repeated. Every such crossing internally off P costs at least \(\delta p\) for some fixed \(\delta>0\), since otherwise following e from that first hit to the excluded tip would give the forbidden vanishing-price contact.

Use [bounded rail rank](gap_rank.md#2-bounded-rank-when-the-targets-are-distinct). At most two components off these two rails meet the rest of P. In every other component every crossing costs at least \(\delta p\), so the same two-contact and long same-rail return tests give the bound. In the exceptional components keep the shared-rung argument and discard at most one isolated rung per component. This does not require the two rails to be separated in the unrestricted graph metric.

Hence (3) still holds after dropping the requirement of disjointness from this particular e. In (4) use the argument on the greedily selected alternatives, whose A tips are already distinct. Each exceptional selected size is individually at most \(p/K\), by insertion on P. Adding the boundedly many corresponding charges preserves \(O(Cp/K)\) with a constant also depending on the fixed separation.

## Intervals at bounded ratio

For completeness, take private supports with short rungs of costs at most \(CT\), \(T\ge1\), on A,B as above and actual alternative rung intervals \([l_i,u_i]\) satisfying
\[
                         u_i-2l_i\ge\sigma T,
\]
for fixed \(\sigma>0\), \(T\le p\). Within an interval the endpoints are fixed, possibly displaced by at most \(CT\) on either rail from the short tips. The supports are disjoint off the rails and share no edge. In a dyadic-free graph their number is \(O_{C,\sigma}(p/T)\), even allowing ties and without an external connection. Indeed there are \(O_C(p/T)\) occupied pairs of bins of \(\lceil T\rceil\) consecutive sites for the short tips. Split the A bins by index modulo \(\lceil2C\rceil+3\). Within one class all B coordinates in later bins are weakly greater than all those in earlier ones by (1). The sum of the numbers of B bins met is at most their total number plus the number of occupied A bins in that class, by telescoping from first to last B bin.

Each occupied pair places the alternative tips in a rectangle of side \(O_C(T)\). Cover it with \(O_{C,\sigma}(1)\) boxes of coordinate diameter at most \(\sigma T/4\), using single positions if necessary. Two alternatives in one such box close with their within-rail connectors of total length at most \(\sigma T/2\). Even if a connector is trivial the passage sum is a genuine simple cycle test, since the intervals have positive width and the two paths are private. Their combined interval has positive excess, impossible. Thus the count follows and sums to \(O_{C,\sigma}(p/T_0)\) over dyadic \(T\ge T_0\).

These are selection and payment bounds, with no claim that the required activations are supplied by an arbitrary cut. The external connection in (2) must be available on the very same supports. Nothing in the proof uses a metric or a cycle on an abstract contraction.

The [finite controls](check_guided_activations.py) and [receipt](check_guided_activations.txt) test the bin order and turns on 46,233 permutations through length eight and the varying-scale selection on 600 seeded systems with 326 selected four-way ties. The controls test the coordinates and disjoint rail turns, without assuming a realization of the priced rungs.
