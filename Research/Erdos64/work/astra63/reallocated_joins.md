# Removing a block by reallocating its joins

**Exact finite descent.** Use the order N and edge tie-break of [the one-defect minimum](terminal_comparison.md#exact-reduction). Suppose H attains N with bivalent q. Consider any series string in [the recursive decomposition](rigid_connector_budget.md), including the chain in \(H-q\). We prove a cost inequality for **every individual block** in the string. It also applies to a path of full two-contact pieces with no other contacts at their joints. It does not require two different forced dyadics to have the same exponent.

## Setup

Let the two endpoints of the string be fixed. Its k nonbridge blocks \(P_1,\ldots,P_k\) are disjoint before assembly, have bivalent ports and every other degree at least three. There are \(k-1\) internal joins, each an identification or an ordinary edge. Either use just those joins and keep the two outer ports fixed at the endpoints, or include both endpoint joins in the budget as well. The second convention applies to a nonbare link of an opened rigid skeleton in [the construction](rigid_connector_budget.md#direct-construction-in-the-rigid-case), where either endpoint can accept just one incidence from the string. It also applies between two high sites having at least two exterior incidences each. In this convention suppose there is no other edge between the endpoints if we need to create one.

All internal sites are private to the string, with all degrees and incidences counted, and q is outside. The exterior meets the string only at the two endpoints. There are b available joins, \(b=k-1\) or \(b=k+1\); write a for the number of ordinary edges and \(z=b-a\) for the number of identifications. In the internal-only convention the endpoint degrees supplied by the string are two. In the second convention assume the remaining sites have the required degrees if a single incidence at each endpoint is supplied. This holds on a rigid link because of the other logical incidences, including the actual exterior of its parent at the parent's terminals.

## The inequality

Fix one block P. Retain **a proper subgraph** of P connecting its two ports by the following series of steps.

* Each step is a single actual edge or a two-terminal subgraph with both terminals bivalent, all other degrees at least three inside it. A terminal step of the latter kind will be called a retained piece.
* Successive steps meet only at their common site. The steps have no other intersections with one another. Use the old ports as the two ends.

Let t count single-edge steps and r the retained pieces. In particular one may choose just a simple port path, with no retained piece. Then
\[
                                  t-r\ \ge\ z.                   \tag{1}
\]
This uses the actual exterior unchanged. More generally the same argument applies to a proper serial block of a string even if the blocks are not maximal in H.

**Proof.** If \(t-r<z\), discard P and insert its r retained pieces as independent blocks before assembly, in their original order. There are \(k-1+r\) blocks now, and \(b-1+r\) possible joins. Use \(a+t\) ordinary edges and make every other join an identification. The assumed violation gives exactly the required capacity \(a+t\le b-1+r\). When no blocks remain, the only possible case is the endpoint convention with \(k=1,r=0,a=0,t=1\). Use the single edge there.

This is a simple graph. Each port has only one partner or one assigned endpoint, all intermediate junctions are distinct, and there is no extra edge between different blocks. A direct edge between the fixed endpoints could be introduced in the no-block case, or by a single remaining piece with no paid lead. The endpoint convention excludes a parallel edge. In the internal-only convention, if there is just one remaining piece and it supplies a direct edge, the fixed endpoints have a physical exterior edge only if the original string with that edge gives a full minimum-degree-three graph omitting q, impossible. The only possible other exterior coincidence would require a vertex private to a piece to have been used a second time. All intermediate degrees are at least three. At an identification the two terminal degrees add to four. At an ordinary join both bivalent ports become cubic, apart from an exterior endpoint which receives its required incidence. The degree condition at every unchanged site, including the possible bivalent q, follows.

If \(n_i,m_i\) are the orders and edge counts of the r retained pieces, the selected subgraph inside P has
\[
                 1+t+\sum_i(n_i-1)\ \text{sites},\qquad
                 t+\sum_i m_i\ \text{edges}.
\]
The change in the whole graph is precisely these numbers minus the order and edge count of P respectively. Indeed the identification count changes from z to \(z-1+r-t\), and the edge count for the joins increases by t. The chosen subgraph was proper, so either the order decreases or it is unchanged and the edge count decreases.

A cycle inside one piece is old. A cycle wholly exterior is unchanged. Any other simple cycle traverses the new string once from end to end and uses one simple exterior return, since no other site is accessible from outside. Its price in the string is
\[
            a+t+\sum_{j:P_j\ne P}\ell_j+\sum_i h_i,
\]
where the first sum denotes all untouched occurrences and the second the chosen transits of the retained pieces. In the original graph the selected serial subgraph inside P offers exactly \(t+\sum_i h_i\) between its ports, with no repeated site. Use this option and the original a joins. Together with the very same exterior path this lifts the cycle simply at exactly its length. Thus avoidance is preserved and minimality is contradicted. This proves (1).

## What it removes from the recursive problem

* Taking a shortest port path in any block gives \(z\le d(P)\). A 2-connected block has a proper shortest path and \(|P|-1>d(P)\). In this case the descent would be a **strict order** decrease.
* On a chain entirely joined at shared degree-four sites, \(k-1\le\min_i d(P_i)\). With two flexible high endpoints included, \(k+1\le\min_i d(P_i)\). In particular on [the high-center chains](shore_forest.md#zero-joins-at-a-high-origin), the total number of blocks is bounded by the distance in **each** constituent, even with no bound on the size or length of a genuine exterior route. Under [the third margin](third_margin.md), a chain between two such high ends has at least \(k(2k+6)-(k-1)\) sites including the ends. This last estimate alone uses the earlier computer-assisted margin.
* If P has two parallel alternatives of [the recursive kind](rigid_connector_budget.md#three-possible-operations), select one. A bare choice gives \(t-r=1\). A choice through a child with its two actual leads also gives \(t-r=2-1=1\). Thus **no string with two available identifications can contain a parallel block**. This can be a much stronger test than the physical shortest length.
* If P is rigid with opened skeleton G, select any simple port path Q of G with all its underlying constituent blocks, counting actual joins along Q as edge steps. The resulting physical subgraph is proper since the skeleton has a link outside Q. Using the notation of [the connector theorem](rigid_connector_budget.md), the inequality becomes
\[
                  |E(Q)|-\sum_{e\in Q}z_e\ \ge\ z .              \tag{2}
\]
Here z is the **ambient** identification count in the string containing P. Thus a long chain of identifications forces not just a large physical distance but a lower bound on every path in each child's actual skeleton with cost \(1-z_e\) per link. Negative individual costs are allowed. Every internal cycle has cost at least two by [the ring test](rigid_connector_budget.md#counting-joins-around-any-circuit). The same route may be expanded further by replacing some retained pieces by actual serial choices within them.

The [finite control](check_string_descent.py) verifies 31 internal-only and 744 endpoint-inclusive reassemblies by comparing orders, degrees, terminal spectra and complete cycle-length sets. The synthetic pieces have squares. The [receipt](check_string_descent.txt) checks the exact operation without exhibiting a dyadic-free minimum.

In a completely paid string the bound uses \(z=0\). When all contacts are cubic this leaves room for arbitrarily many unit joins, so the test by itself cannot finish the subcubic branch. In particular it is invalid to count an extra available unit solely because q elsewhere is bivalent.
