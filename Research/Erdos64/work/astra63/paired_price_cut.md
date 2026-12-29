# The price and length of a bank between two disjoint paths

29 December 2026 UTC. This uses [the two-axis transversal](arbitrary_ladder_matching.md#a-geometric-cutting-calculation) with [the path price bound](path_price_cut.md). In contrast to the ladder application, the two paths need no link order and no rungs already in place.

In any actual opening of the least failed singleton derivation, put \(L=\lceil\log_2(2M)\rceil\) for the maximum opened logical circumference \(M\). Let \(P,Q\) be vertex-disjoint logical paths. A connector has one contact on each, avoiding both paths internally. Require disjoint supports including the contacts across the bank. Different options within a connector use the same contacts and are alternatives. All real choices below obey the private slot requirements.

## A packing bound for heavy options

Take \(T\ge1\) and a connector family each with a chosen simple passage with some slot of true maximum greater than \(T\). There is a set of
\[
                             O(L^2(1+M/T))                       \tag{1}
\]
sites of the two paths such that, after dropping connectors touching the set and cutting the paths there, at most one connector remains between any pair of the resulting pieces.

Indeed for each two connectors consider the two intervals of their contacts as one pair of intervals. From any disjoint packing of these objects, follow \(P\), replacing each corresponding interval by the two chosen connector passages and the intervening interval on \(Q\). This yields one simple path containing two different expensive slots per object. Estimate (1) of [path control](path_price_cut.md) bounds the packing number. The two-interval hitting estimate supplies the desired set of at most 32 times that number. This proof also applies to a bank whose chosen passages have logical length at least \(T\), using the same bound on the total number of steps of a single path.

## Matching tests with an adjustable option

Suppose \(2\le T\le M\) and each connector also offers a passage of at most \(CT\) logical steps through a nonbare slot, or a translated menu from one fixed finite list of bare adjustment sets of minimum zero and difference gcd one or two, with each option of logical length at most \(CT\). Take \(C\) fixed. Then the bank size is
\[
                        O\bigl(ML^2 T^{-2/9}
                                      \log^{14/3}(2T)\bigr).        \tag{2}
\]
Split the remaining rail portions further into disjoint bins of at most \(T\) sites. This makes \(O(ML^2/T)\) bins by (1) and the open path bound. The projection is simple by (1). Apply [the mixed bin rule](logical_ladders.md#two-projection-and-order-rules) at \(O(T)\). The dropped connectors are also covered by (2). No independent use of the heavy option and the adjustment within one connector is required. In particular this holds for disjoint \(P,Q\) paths of logical length in \([T,2T]\) containing any nonbare slot on each path.

A connector offering a path of physical price a power of two up to \(CT\) can instead use [the power-link bound](SignedTripodSaving.md). Split at the \(O(L^2)\) exceptional steps of each rail and bin to physical order at most \(\lceil CT\rceil+2\) at chosen lows. The remaining total price of the rails is \(O(ML^2)\), so there are \(O(ML^2/T)\) bins, charging each rejected step once. Use simple projection with multiplicity one. This gives \(O(ML^2 T^{-1/1000})\), also valid at bounded scales by increasing the constant. A power far above \(CT\) does not suffice.

## All lengths at once

In particular among disjoint **individual** \(P,Q\) paths the number containing a slot of true maximum greater than \(J\), \(2\le J\le M\), is
\[
                       O(ML^2 J^{-2/9}\log^{14/3}(2J)).               \tag{3}
\]
For those of logical length at most \(J\), (2) applies directly at \(T=J\). For longer ones apply (2) by logical length at \(J,2J,4J,\ldots\), using the length alternative in (1). Each such path through the expensive slot supplies its own active adjustment, possibly away from the maximum. Beyond \(M\) the same argument works through \(O(ML^2)\), the bound on any one path. Indeed \(1+ML^2/T=O(ML^2/T)\) throughout this range. The dyadic tail is summable with the first bound dominating.

This allows any fixed power of logarithmic saving at an independently chosen logarithmic price threshold. For example at \(J=L^{9(a+5)}\) the count is \(o(M/L^a)\). The conclusion concerns a packing of paths, not a transversal for such paths meeting two prescribed different terminal sets. In particular no vertex cut of the same order is inferred from it. Nor can the two disjoint rails be identified to give the same test on local ears of a single path.
