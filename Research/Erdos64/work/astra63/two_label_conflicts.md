# An exact finite test for the two-label length problem

This gives a finite extension and a sharp limitation of [median reflection](median_reflection.md#a-finite-hit-with-three-approaches). It is independent of the order comparisons, analytic inputs and asymptotic counting. In particular use **actual costs including access** even for a successful folded piece.

## Pair tests without a prescribed scale

Suppose records i have different sources \(a_i\) and a common pair of possible actual targets y,z, different from every source. For each price \(b\in L_i\) there is a simple physical path of b positive edges to at least one of these targets. The supplied paths meet the targets only at their last site. Different records are disjoint off the targets. For each pair of sources we may have any set \(G_{ij}\) of costs of simple connecting paths that miss the targets and meet the two arm supports only at the corresponding sources. A single use needs only one such connector. The sets may be empty.

Make a finite graph on the occurrences \((i,b)\). Join two occurrences from different records if
\[
                          b+b'+g=2^j,\qquad
                     g\in G_{ii'},\quad j\ge2 .                 \tag{1}
\]
If this graph is not bipartite, a dyadic is forced. Indeed choose a real target for each occurrence independently. An odd cycle gives an edge with equal targets. Its two arms and one connector are a simple cycle of the exact required length. Choosing a target once for each occurrence is logical bookkeeping. Only the two selected paths are used together.

Conversely a proper two-coloring specifies a consistent assignment to abstract labels avoiding **all** these pair tests. It need not be realizable by a graph satisfying degree constraints. If both targets are known available for an occurrence, a conflict on either choice already forces a hit. More generally if different records use different target pairs, represent each occurrence by a binary variable with the permitted choices. For each edge and shared possible target forbid the assignment selecting that target at both ends. This is a two-literal clause, with unit clauses for prescribed values. Unsatisfiability suffices under the same physical privacy conditions. Satisfiability concerns only this information.

## Exactly where a common meeting point can force a cycle

Suppose the connectors have prices \(g_{ij}=d_i+d_j\) for all distinct records, with nonnegative integer \(d_i\). For example use internally disjoint branches of a tree from a common site, allowing one source there. This always works on three sites of a tree with d measured from their median. Write \(r=b+d_i\) for an occurrence's adjusted price.

On the distinct positive prices ignore equality for the moment and join different values summing to a power of two at least four. This graph is a forest. A price r has at most one smaller neighbor since the corresponding power would lie strictly between r and \(2r\). In any cycle the largest site would have two such neighbors. For a nonpower the unique possible smaller neighbor is
\[
                           2^{\lceil\log_2 r\rceil}-r.
\]
It has the same 2-adic valuation as r. On all positive integers, iterating reaches \(2^{\nu_2(r)}\), the only power in that valuation class. The neighbor can of course be absent from the supplied menus.

Delete the equal-price edges of (1) and call the resulting occurrence graph F. It is bipartite by pulling back the forest colors. Copies of one price in F can be in different components but have the same forest color. Within each valuation class **the only deleted edges** are between different records at the single root price \(R=2^{\nu_2(r)}\), provided \(R\ge2\). They form a clique. Thus one of the following finite events is necessary and sufficient for an unavoidable hit under arbitrary binary label assignments in this setting.

1. Three records offer the same adjusted power \(R\ge2\).
2. Exactly two records offer that adjusted power, and their two occurrences are connected in F.

In case 2 their connecting path is even and the restored edge closes an odd cycle. If neither event occurs, for each root with two occurrences flip the coloring of one component if necessary so the restored edge is proper. There is no second root in that valuation class and different valuations have no edges between them. This proves sufficiency of the coloring. At root one, the prospective sum two is not dyadic under our convention. In particular even very large adjusted menus avoiding all repeated powers cannot by themselves force a binary collision using these common-point connectors. The conclusion does not extend to arbitrary families of different connectors by replacing their prices with shortest distances.

## An obstruction requiring more than three choices

Use three records with adjusted price sets
\[
                      \{4,12\},\qquad \{4,12\},\qquad \{20\}.
\]
They can be read at three consecutive sources on a path, with discounts \(d=(1,0,1)\). The actual offered prices are then \(\{3,11\},\{4,12\},\{19\}\). The graph (1) is a chordless five-cycle. The two 4 occurrences are adjacent. Each connects to the 12 of the opposite record, and both 12 occurrences connect to 20. Whatever their labels, a physical dyadic of length 8, 16 or 32 is forced. No triple even forms a triangle in the test.

In fact the shortest odd obstruction can be arbitrarily long. Start \(r_0=4\), and repeatedly choose a power \(U_j>2r_j\) and put \(r_{j+1}=U_j-r_j\). This gives a strictly increasing path in the price forest. For \(n\ge1\), give each of the first two records \(r_0,\ldots,r_{n-1}\) and the third only \(r_n\). The only edges are between consecutive levels in different records, plus the root edge. Indeed each new value has its unique smaller neighbor at the preceding level, and all later values have valuation two and are larger than 4. The graph is a chordless cycle of length \(2n+1\). Any proper subset of its occurrences admits labels avoiding every remaining test.

## Where this fits

At [the successful sides](successful_block.md) there is a sparse set of exterior labels. The two targets of different records need not be the same pair. For a common pair, the three-source computation accounts for all prices of any given independent arms and their median connectors, without needing a full interval or comparable scales. One still needs to force an obstruction among actual records. In particular, a power supplied by the pole **before** adding the private approach or a connector branch does not certify a root occurrence here.

Run `python -B check_two_label_conflicts.py` and compare [the receipt](check_two_label_conflicts.txt). [The test](check_two_label_conflicts.py) compares the root rule to explicit label assignments, checks longer obstructions and enumerates the physical cycles for all binary assignments in the five-cycle example. No general degree or occurrence condition is certified computationally.
