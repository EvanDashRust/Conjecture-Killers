# A constant short cover, a complete set of adjustments and a growing top gap

2 January 2027 UTC. This is a negative control for [a sparse cover by fixed pairs](expander_cycle_cover.md) and [short pairwise co-occurrence](expander_paired_cores.md). It adapts the cyclic class balance in [Xingzhi Zhan, Hamiltonian graphs with prescribed minimum degree and no near-spanning cycles, Theorem 2](https://arxiv.org/pdf/2609.05468#page=9). The added complete graph of contacts supplies very short coverage of all edges. Modular subdivisions and separate adjustable passages enforce dyadic avoidance while preserving the upper gap. The number of deficient sites in these examples is linear.

## 1. Statements

Fix any positive integer t. There are arbitrarily large simple 2-connected dyadic-free graphs X on n sites with terminals x,y for which

1. Every edge is on an actual simple x,y path of length at most \(C_t\).
2. There are \(\Omega_t(n)\) pairwise disjoint nonadjacent bounded open networks with a common pair of exterior contacts. Each has t disjoint, independently selectable one-unit changes on a passage. A simple x,y path of length at most \(C_t\) can use any one chosen network, retaining every one of its changes. Any **two** different networks can be placed on one simple cycle of length at most \(C_t\) with all \(2t\) changes independent.
3. The largest x,y price is \(\Theta_t(n)\). Its gap from the next smaller attained price is \(\Omega_t(\sqrt n)\).

In the explicit unconditional construction the changes are triangles and the networks have low sites. If a fixed ordinary two-terminal donor with a unit change is available, a variant puts genuine full-star repeated ordinary sections inside each of the corresponding adjustable passages. In that version the disjoint full networks may have distinct outer contacts on their leads. Both versions have \(\Theta_t(n)\) low sites in X, allowing additional dependence on the fixed donor where used. These are obstructions to proofs based on the cover and switches alone. They are not growing first failures at the one-defect cutoff.

## 2. The ordered contact graph

Let \(k\ge2\) be an integer, \(f=k+1\), and take f cyclically ordered classes of h hubs each, with \(h=8\). Put all hubs in one clique. Order the \(m=hf\) hubs cyclically, listing each class consecutively. Use one disjoint path of \(2k+3\) new sites for each consecutive pair of hubs in this order, including the last pair to close the order. Call these paths blocks for this construction only.

At the left end of a block join its first site to every hub of its left hub's class. Join its last site to every hub of the right hub's class. Join each of the next k sites in from the left end to every hub of the **successor** of the left class. Use the successor of the right class for the k sites immediately preceding the right end. Join the single middle site to every hub of any one class. This defines a simple graph G of order
\[
                              v=m(2k+4)
\]
with a Hamilton cycle traversing the blocks in order. Deleting any one vertex leaves it connected, even if one specified internal block edge has also been removed. Every remaining site off the clique still has at least seven hub neighbors.

There is no cycle of length \(v-j\) for \(1\le j\le k\). Such a cycle must meet all m blocks. Deleting its hubs gives at least m nonempty ordinary segments, yet there are at most m hubs. Hence it uses every hub, no edge of the hub clique, and one nonempty interval of each block. Each end of such an interval goes to a hub. Initially each class had \(2h\) such incidences along the displayed Hamilton cycle. On the proposed cycle each class must still have \(2h\). At either end of each block an omission of one to k sites moves its incidence one class forward, and an unchanged end keeps the same class. Summing class indices modulo f, the total number of moved ends is zero modulo f. It lies between 1 and \(j\le k<f\), impossible. This is why edges among the hubs can be added without opening the forbidden top range.

## 3. The real lengths

Choose an internal edge \(xy\) of one block on the displayed Hamilton cycle. Take
\[
       Q=2^b-1,\qquad r=3\cdot 2^{b-4},\qquad 2^b>64(t+1)
\]
with b the least integer meeting the inequality. Replace each edge of G by a private path of length Q. Call the resulting graph \(G'\). Take two fixed different hubs u and w. Add v further u,w passages with private interiors. In each form a chain of t vertex-disjoint triangles. In a triangle the through choices have lengths one and two. Use one edge to enter, one edge between consecutive triangles and one edge to exit, extending the final lead by \(r-(2t+1)\) unit edges. This nonnegative extension gives exactly the through prices
\[
                  [r,r+t]\subset(2^{b-3},2^{b-2}).
\]
The resulting graph is simple. Every new interior site is on some u,w passage, and every new edge is on such a passage. For X omit the **entire** replacement of \(xy\) including its open sites, keeping x,y. This deletes no part of a new passage. The base \(G-xy\) is 2-connected by §2, so its subdivision remains 2-connected. The additions preserve 2-connectivity, since every one of their sites is on a new simple u,w path. There are \(O(v)\) edges of G even counting the clique, since \(m^2=O(v)\). Thus \(n=\Theta_t(v)\), and the private bivalent subdivision sites alone number \(\Theta_t(n)\).

Even before omitting the replacement of \(xy\) the graph is dyadic-free. A cycle within one new passage is a triangle. Every other cycle either has length a multiple of Q, or traverses one or two of the new passages properly. In the latter cases its residue modulo Q lies strictly between successive powers, respectively in
\[
                 (2^{b-3},2^{b-2}),\qquad (2^{b-2},2^{b-1}).
\]
Every power of two has residue one of \(1,2,\ldots,2^{b-1}\) **that is itself a power of two**, by reduction of the exponent modulo b. This excludes all cases.

Close any x,y path of X by the omitted Q-edge passage. Without any added u,w passage its cycle length is Q times a simple cycle length of G. With one added passage, replace it by the clique edge \(uw\) in the projection to G. It cannot also use the original subdivision of \(uw\), since the cycle contains the chosen \(xy\) replacement. Thus the projection is again a simple cycle. It uses a clique edge and hence cannot be Hamiltonian by the block count in §2. Its price before projection is at most Q times its projected length. Two added passages would leave no room for \(xy\). Therefore the largest true path length is exactly \(Q(v-1)\), attained on the old Hamilton cycle with the chosen replacement omitted. Every smaller price is at most \(Q(v-k-2)\). This proves the claimed gap of at least \(Q(k+1)\).

## 4. Short coverage with the very same terminals

Every original edge of G different from \(xy\) belongs together with \(xy\) to a cycle of length at most eight in G. Indeed if both are block edges, their union consists of one or two ordinary path segments. Attach each of the two ends of each segment to different hubs, using distinct hubs throughout. Connect these through the clique into one cycle. With a prescribed spoke instead, include that spoke in a segment, choosing every other used hub distinct from its hub. With a prescribed clique edge take two different hubs off that edge for the x and y attachments, and close through the prescribed clique edge. The availability of eight choices for each free hub suffices. On every physical subdivision edge, the lifted cycle minus the omitted passage gives a true x,y path of length at most \(7Q\).

For any one new u,w passage choose hubs \(a,b'\) outside \(\{u,w\}\), different from one another, at the x and y ends respectively. Follow
\[
                 x\ \to\ a\ \to\ u\quad
                      \text{new passage to } w\quad
                      \to\ b'\ \to\ y
\]
on the actual subdivisions. The price is at most \(4Q+r+t\). Every added edge can be included by appropriate choices, and the whole interval is independently accessible on that particular passage. Any two new passages close immediately on u,w and give independent intervals on one simple cycle. Thus the same \(C_t=8Q\) works throughout. Deleting u,w leaves a separate open component per added passage. Two groups of half these added passages each have linear order and give complete pairwise co-occurrence across that separation. There are no other contacts of their open sites.

## 5. A fixed ordinary donor, if available

Suppose there is a fixed ordinary two-connected dyadic-free graph B of order V with two distinct bivalent terminals, full remaining stars and a unit change. Replace each chain of triangles by t disjoint copies of B in series with the same entry, unit joins and exit. Take b fixed sufficiently large in terms of \(t,V\) and extend the last lead by r additional unit edges. Even using the crude upper bound \(tV+1\) for the unextended arm, all through prices still lie strictly in \((2^{b-3},2^{b-2})\). Every B edge is on a simple path through its two terminals by 2-connectivity. Internal cycles of the chain are confined to a single B. The same proofs therefore apply.

The union of the t copies including the joins is a bounded open network with two actual contacts on the leads. Every one of its open sites is full since each terminal gained one incident lead or joining edge. It is disjoint from the corresponding networks on the other passages. The controlled defect count required of the entire host in [the nested lower argument](nested_lower.md) still fails, both on the remaining original subdivisions and on the long leads. There is no assumption of an available donor in §§1–4.

[Finite controls](radial_cover_gap_check.py) and [receipt](radial_cover_gap_check.txt) check 224,367 covered base edges, 62,504 local endpoint trims, the reachable global loss residues, 510 physical variable-arm paths and over one million modular tests. Run `python -B radial_cover_gap_check.py` with NetworkX. The cyclic-class step uses the stated counting argument, with no claim of an exhaustive enumeration of simple cycles at large k.
