# A full ordinary block chain with arbitrary single-label branches

2 January 2027 UTC. This is a different extension of [the single-center charge](shared_leviathan_centers.md), permitting unbounded depth along one ordinary block path. The main point is to bound even the longest paths obtained when **all of the true labels are restored and can be visited internally**. An order-preserving pairing on one side of the chain pays for arbitrary turns from a label into that chain. This applies beyond any fixed bound on the number of successive mixed blocks.

## 1. Setting and result

Use a connected open owner Z with k different exterior labels on a genuine shortest receiver path Q. Keep all the owner edges and its label incidences, no Q edges, in its individual test. Use the strict order, open low count cap and price hypotheses of [the block induction](shared_leviathan_depth.md#1-the-parameter-and-result), in particular
\[
                    p_{xy}\le R d_{xy}\quad(x\ne y)
\]
for the true proper prices at every pair. Write P for their largest maximum and s for the span on Q of the labels. Thus \(k\le s+1\) and \(s\le P\) by geodesicity. We use constants allowed to depend on R, the fixed open loss bound and the specified signed inputs.

Suppose two labels with prescribed incident edges give a chain of ordinary blocks of Z between their feet such that **every component off this chain sees at most one distinct true label**. This includes any ordinary block tree which is itself a path between two such feet. We allow unboundedly many attached single-label components, unbounded degrees, and several true label edges into the same block. The two defining labels of the chain need not attain P. Coincident feet with a single-site chain are covered by the preceding center result.

Then the entire terminal graph with labels restored has
\[
              \boxed{\quad P^*\ll_R P,\qquad P\ll_R s+1,\quad}    \tag{1}
\]
where \(P^*\) is its greatest simple path length between different labels, even allowing other labels internally. The **total** proper excursion price for any list of disjoint simple paths or one cycle in this owner satisfies the same order bound \(O_R(s+1)\) when no label is used more than twice as an endpoint.

For a family of such disjoint owners along one Q of length d, all those with \(k\le\delta P\) obey
\[
                          \boxed{\sum P\ll_R d}                 \tag{2}
\]
for sufficiently small fixed \(\delta>0\). If necessary restrict to sufficiently large P first. On any sublist with \(k=o(P)\) uniformly and \(P\to\infty\) this implies \(\sum k=o(d)\). Thus this part of the high exposure cannot use sparse contacts even along arbitrarily long strings of mixed blocks. Notice that (1) alone, summed over owners, could pay the **same** exterior positions many times.

## 2. The price budget along the chain

Write the ordinary blocks in order \(B_1,\ldots,B_l\), including bridges. Each has prescribed entrance and exit gates, starting and ending with the two chosen feet. Consecutive blocks share just their gate, and the gates in the chain occur in strict order. Use \(b_j\) for the true maximum of a passage between the two prescribed gates **inside** \(B_j\), and \(c_j\) for the circumference of that block, taking \(c_j=2\) for a bridge. Then
\[
                       \sum_j b_j\le P,\qquad c_j\le 2b_j .
\]
The first inequality follows by simultaneously traveling at all the maxima between the two fixed distinct original labels. For the second use disjoint links from the gates to a longest cycle and the longer arc. In particular arbitrary shortest connections inside the individual blocks cost at most \(c_j\).

Every component off the whole chain attaches at just one site. Retain the components with a label as arms at their joints. A direct label incidence is also an arm. At a shared gate assign such arms once to either of the two blocks. An arm has exactly one actual label. In each block with its assigned arms count the two gates as possible low or marked sites. Apart from the original losses, an omitted label-free branch at any other site costs an original loss off that site by the one-defect test. Thus the **marked** single-center estimate of [the block induction](shared_leviathan_depth.md#2-freezing-the-shared-gates) applies to the blocks with at least two different labels, in the same family, at a bounded depth. They have just one ordinary block and single-label attachments, with at most the two shared gates marked per test. Use the actual Q interval of length s as the common exterior.

Take any list of proper passages whose open parts are disjoint and whose label endpoints occur at most twice. All passages between arms assigned to the **same** block therefore have total cost \(O_R(s)\) by this estimate. Here even at a shared gate a connection between two arms in one assigned block cannot leave the block and return on the opposite side, by the block tree. A passage starting and ending in distinct blocks uses an entrance part in one, all intervening blocks from gate to gate, and an exit part in the other. Interior block traversals in the whole list cost at most \(\sum b_j\). Each end part in \(B_j\) travels from a label along one arm to its projection and then inside \(B_j\) to a specified gate, allowing zero further cost at that gate. There are at most two such end parts in one block, one per direction, since each uses the actual gate. The list can be divided into at most three sublists having at most one end part per block and no repeated label, by greedy coloring of occurrences having at most two conflicts.

## 3. A single list of end parts

Order one sublist by increasing block index. For its ith end part denote the actual label by \(x_i\), the block index by \(j_i\), and the minimum through length of the specific arm being used by \(a_i\). At each consecutive pair put
\[
                   g_i=c_{j_i}+c_{j_{i+1}}
                              +\sum_{j_i<j<j_{i+1}} b_j .
\]
The sum of these \(g_i\) is at most \(5P\). In all cases the proper minimum between \(x_i,x_{i+1}\) is at most \(a_i+a_{i+1}+g_i\), by the two shortest block links, the intervening chain and the two shortest arm passages. Conversely every chosen traversal of the ith arm extends by such a route to the other label. Thus its **maximum** is at most \(R(a_i+a_{i+1}+g_i)\).

Suppose
\[
                  a_{i+1}\le 2a_i,\qquad g_i\le a_i .
\]
Then the ith arm has maximum at most \(4R a_i\) and full internal stars apart from the fixed ordinary losses. At sufficiently large \(a_i\) it therefore supplies an actual interval with excess at least \(\gamma a_i/2\) by [the connected signed estimate](label_detour.md#1-statement-and-price-input) at tolerance \(\gamma/(16R)\).

All these arms together have summed a-cost \(O_R(P+s)\). To verify this use the actual Q interval of length s and a connected subgraph of the chain containing all the projection sites of this sublist. For the latter take one passage between the prescribed gates of every block and one shortest connection from each projection to a gate in its own block. Their **union** costs at most \(\sum_j(b_j+c_j)\le3P\) since the sublist uses just one projection per block. The selected arms are private between these two graphs, disjoint off their ends. Give the connecting graphs value minus one per edge and the arms their positive values. With two or more arms every one is cyclic. Every simple circuit of nonnegative value would lift to a forbidden actual cycle by private choices. Even-set averaging gives the count. For just one arm its minimum is at most P, since it came from a proper passage. The connecting graphs need not otherwise be disjoint internally within the chain.

Sum the \(a_i\)'s of the entire sublist. Bounded terms cost \(O_R(k)\). The last term costs at most P. For every remaining uncharged term either \(a_i<a_{i+1}/2\) or \(a_i<g_i\). Thus at most half the sum plus \(5P\) is still to pay. Absorption yields \(\sum a_i=O_R(P)\).

Now measure the **actual** end-part costs, which include the possibly nonshort movement in their assigned block. For each end part leaving by the gate toward a larger block index take the next sublist entry for comparison. Its actual movement up to that gate also extends to a proper path to the next label, since from that gate onward the blocks are disjoint from the interior of this end part. This bounds the whole cost by \(R(a_i+a_{i+1}+g_i)\). For a smaller index use the previous sublist entry. Each of the at most two entries without the required neighbor costs at most P. The resulting bound on this sublist is \(O_R(P)\). Applying it to the bounded number of lists finishes the cost comparison of §2.

## 4. Actual exterior overlap

The bound just proved applies to the list of proper passages between successive label visits on any simple path in the graph with all labels restored. This yields \(P^*\ll_R P\). For true labels x,y with proper maximum P, their distance in that graph is at least \(P/R^2\) by [the tree-distance comparison](shared_leviathan_tree.md#1-a-tree-through-the-whole-list-of-private-excursions). Freeze the visits to all k labels. The [marked connected estimate](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) now gives a route of value
\[
                         \gamma P/R^2-\nu P^*
                                      -C_\nu(1+2k+z_0).
\]
The label sites may all be low in this test, and every one has been paid. Taking \(\nu\) sufficiently small, this is at least \(c_R P-C_R(1+k)\). Its closure along the Q subinterval must have negative value, using the [fixed-visit rule](shared_leviathan_depth.md#2-freezing-the-shared-gates). This proves \(P=O_R(s+1)\) since \(k\le s+1\). The previous bound on disjoint excursions therefore gives the same order at their whole list.

For sufficiently small fixed \(\delta\) and \(k\le\delta P\), the chosen route has value at least \(c_RP/2\) after increasing the minimum price scale. One can now sum over all owners on the same exterior by the very same fixed-visit rule and even-set averaging. Each added edge is cyclic by Q connectivity and all modified open portions are private. This proves (2). Owner totals for disjoint excursions over this subfamily are then \(O_R(d)\).

The estimates do not cover an arbitrary number of mixed branches off this chain. Nor does (2) by itself cover a family with \(k\) proportional to P in every owner. Terms with many repeated labels inside a single ordinary block were paid by the single-center comparison, not by a sum of many distances to one fixed label.
