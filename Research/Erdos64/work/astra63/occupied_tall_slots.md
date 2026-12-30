# A bounded list of large final slots per bin at a light matching

30 December 2026 UTC. Uses [linear slot cardinality and the two-unit margin](rigid_width_exit.md#2-a-bounded-number-of-real-splits), [the adjustable tail](adjustable_bare_tail.md) and [occupied light clusters](occupied_light_clusters.md). The proof counts **all allowable label choices on each surviving record**, even when paths into different final slots of the same record are incompatible.

## 1. Data and conclusion

Use the stopping path A, domain, parameter n and the width and bill exponent \(\kappa\) of [the adjustable tail](adjustable_bare_tail.md#1-conclusion). Let D grow with \(D=O(n)\), \(\log(2n)=D^{o(1)}\). Take \(O(n/D)\) disjoint rail bins of unprotected physical and score diameter at most \(D/128\). Fix a matching of records with tips x,y in different bins. Each unordered bin pair is used at most C times for a fixed C.

A receiver h for a record is a site of A in a **third** bin. From each of x and y there is a proper approach to h through the allowed domain of the following form.

* A fixed path of length at most \(CD\), followed by one full genuine nonbare slot to h. There is no restriction on the price of that slot, apart from the usual polynomial true bound in the stopping body. The two approaches may use the same slot and need not be disjoint. Use whole slots at the indicated prices on all prefixes.
* The paths have no other A contact. Across different records their supports are private except at the final labels. Do not use protected slots or excluded endpoints. The choices available on one record need not be mutually private.

The hypotheses concern one simultaneous family of record supports. They apply, for example, to disjoint bare returns of lengths in \([4D,CD]\) with a direct nonbare slot at any middle site, at least D bare steps from both ends, to an actual occupied h distinct from their tips. Such an h is automatically in a third bin by the single-gap comparison.

Put \(\alpha=\min\{10^{-8},\kappa/10^7\}\), \(z=D^\alpha\). Restrict here to high choices in which both indicated final slots have true maxima at least \(C_*D\), where \(C_*\) is a sufficiently large fixed constant depending on C and the absolute slot margin. Classify each approach by dyadic floor of the slot maximum. After discarding \(O(n z^{-.001})\) records the following hold.

1. At a fixed bin X the possible high labels from that bin at any one dyadic class form a set of **bounded** size, uniformly in D, n and the class. In total the list at X has size \(O(\log n)\).
2. All possible high labels over the retained records lie in a common set of size \(O(n D^{-2} z^{.159})\).

When the two approaches use the **same** slot and each prefix has score at least D, allow also prices below \(C_*D\) in both conclusions, replacing the list-size bound for these lower prices by \(O(z^{.08})\). This last part is [the low-price result](occupied_light_clusters.md), using the unit pair on the final slot and the actual prefixes. The power of D in the allowed cost there absorbs \(C+C_*\).

## 2. Initial label reduction

Take a maximal matching between record identities and high labels. At a retained label choose a single approach from x. If a matched label is a tip of another selected record, point to that record and thin by a factor at most three to avoid all these conflicts. Use an actual maximum of every slot of the approach for the designated return, and the unit pair of the final slot with the rest fixed for its two changes. This is an adjustable family at price threshold at least D in the original domain. Thus [the tail bound](adjustable_bare_tail.md#1-conclusion) gives
\[
                         O(n D^{-\kappa/10^6}\log^{10}(2n))
\]
matched labels and records. Remove the matched records and also all others touching these labels with their tips. Write Y for the matched labels. Every high choice left ends in Y. We have \(|Y|=O(n z^{-5})\), and no label in Y is a remaining starting tip.

## 3. Distinct represented pairs

Fix a dyadic class with slot maxima between P and \(2P\), with \(P\ge C_*D/2\). Regard **either** of a record's two source bins as eligible at this class if its approach qualifies. In each case choose a maximal matching of record identities to pairs
\[
                   (\text{eligible bin }X,\ \text{actual }h).
\]
One matching considering both roles at once suffices. Thus the represented pairs in this class have a genuine physical realization by **different** records. Draw their simple bipartite incidence graph on the bins and Y. Although the two sides are formal copies, we account below for a label physically occupying one of the bins.

This graph and every subgraph have \(O(1)\) ratio of edge count to vertex count. Indeed independently color the actual bins with two colors, retaining links from bins of the first color to sites lying in bins of the second color. Every edge in the subgraph has probability one quarter of retention by the third-bin condition. A simple cycle of r surviving links gives a genuine simple physical cycle: use the two tips' rail interval in each used first-color bin and a zero turn at each used label. Different labels are different sites even if they lie in the same second-color bin, none of which is traversed. All open supports are private. Each final slot is used once and can take any of its prices independently.

Write d and p for minimum and maximum of an individual final slot, so that \(p-2d\ge\gamma p\) with \(\gamma>0\) fixed. Its ordinary price count minus one is at least \(p/F\) for an absolute F. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test), at all r beyond a fixed constant the sum of these slots attains every integer between its extreme sums with at most \(24FP+1\) trimmed at either end, enlarging F if needed. The fixed cost of the prefixes and bin turns is at most \((C+1)rD\). Choose \(C_*\) so that this is at most \(\gamma rP/2\). For sufficiently large constant r the resulting interval has upper end greater than twice its lower end, hence supplies a dyadic. This is impossible.

So the surviving graph has bounded circumference. Every nonempty subgraph of such a graph has a vertex of bounded degree by considering the last vertex on a longest path. This yields the linear edge estimate in the selected colors, and the expectation argument gives it with an absolute factor four on every original subgraph. Orient the edges in the **original** bipartite graph with outdegree at most a fixed integer K, by peeling vertices of bounded degree. In the notation \(X\to h\) the bin owns h at this class. Each h owns at most K bins.

Do this at all \(O(\log n)\) classes. Remove the matched records in each of the pair tests regardless of any overlap of their choices across tests. This costs \(O((t+|Y|)\log n)\), where t is the number of bins. Every option still present now has **both its pairs in their respective oriented graphs** by maximality. In particular no claim was needed that all possible incidences were originally simultaneous.

## 4. Removing every nonowned occurrence

Given a choice at a remaining record with bins X,Z and label h, suppose h owns at least one of X,Z. If h owns both, the number of possible records is at most
\[
                      C |Y|\,(K\,O(\log n))^2 .
\]
Indeed both endpoint bins are in the corresponding outgoing list of h and the original bin pair has multiplicity at most C. If X owns h and h owns Z, count the directed paths \(X\to h\to Z\). They give at most \(C t(K\,O(\log n))^2\) records. The reversed case has the same bound. Delete every such record. The cost is \(O((t+|Y|)\log^2 n)\) in total and is absorbed in §1. Both bins now own every eligible h at the respective approach classes. This proves conclusion 1.

For conclusion 2 choose **one** label per record in an arbitrary subfamily with available high choices. Use the graph whose edges are the records between \((X,h)\) and \((Z,h)\), with multiplicities at most C. All nonisolated vertices belong to the \(O(t\log n)\) owned pairs. Peel those of current degree below \(D z^{-.08}\). The total deleted edges are \(O(t D z^{-.08}\log n)\). Each remaining h accounts for at least \(c_C D^2 z^{-.16}\) edges by the degree bound and bounded multiplicity. The greedy capacity argument of [light clusters §5](occupied_light_clusters.md#5-counting-whole-clusters-and-making-the-conclusion-uniform) works again. Assign labels where possible up to half this lower bound. Every assigned record is paid by the peeling estimate. The unassigned records have only saturated choices, giving at most
\[
            O(n D^{-2}z^{.08}\log n)=O(n D^{-2}z^{.159})
\]
possible labels. This proves the two uniform assertions.

This conclusion places no upper bound on how many arms may reach the **same** owned label. Simplicity and the bounded original bin-pair multiplicity have separate roles. The first applies to the represented bin-label graph, the second to the paths of length two in its orientation and the degree count of a surviving color.

The [finite controls](check_occupied_light.py) and [receipt](check_occupied_light.txt) check the disjoint repeated-label intervals, parity adjustments, loss under degree peeling and bounded ownership counts. They do not certify the asymptotic projection argument or the comparison inputs.
