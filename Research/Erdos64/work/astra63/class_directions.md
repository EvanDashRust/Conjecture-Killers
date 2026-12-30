# Degree-independent tip counts and deleting unusable directions

30 December 2026 UTC. The first count uses the [short classes](polynomial_band.md#1-the-incidence-graph) and the genuine order comparison. The second is a finite graph lemma about the suppressed graph Q. The last paragraph separates a residual projection problem from the two counts. No lifting theorem through arbitrary repeated centers is assumed.

## 1. Many candidate pairs in a single class

Let B be a nonsingleton class in the physical graph G of [the band proof](polynomial_band.md), with \(G\) of order at most the one-defect order N. Thus B is 2-connected, dyadic-free, has circumference below L and order **strictly** below N. Its bivalents are actual ports except for at most two sites that were bivalent already in G. Write z for this exceptional count in B. Select a maximal matching of pairs of its bivalent ports where a pair is allowed if there are paths between its members in B differing by one or two in length. Let k be the number selected. Then
\[
            |V(B)|\le (1+z+2k)D_L,\qquad D_L=2^{O(L^2)}.      \tag{1}
\]
The matching refers to the **tips** only. The possible paths at two different pairs are not required disjoint and will not be used together here.

Use the [treedepth bound of Vivian 510 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/main/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-510.md#1-use-the-prescribed-terminal-treedepth-lemma) with adjacent terminals. The maximum length of a path between the two is at most L, since any nondirect path closes along their edge. Putting the terminals successively at the top gives a rooted elimination tree of height at most \(d=L+2\) for B. One can require every subtree to induce a connected graph. Indeed recurse independently on the connected components after deleting the current root. After a deletion each component was confined to one descendant subtree, so this does not increase the height. Alternatively a DFS tree of height \(L^2+1\) from the vine bound gives (1) with exponent \(O(L^4)\), also sufficient for a polynomial-in-L use.

Mark the exceptional bivalents and the \(2k\) chosen ports. At any node consider child subtrees with no mark. Each has a neighbor set among at most d ancestors, including the node. If there are three such subtrees \(T_1,T_2,T_3\) with the same neighbor set S, then \(|S|\ge2\) by 2-connectivity, since any one of them has other sites outside itself and a single possible separating neighbor.

Keep the three subtrees with every incidence to S, but no edge within S. This physical graph is 2-connected. After deleting a boundary site each surviving subtree stays connected and reaches every other boundary site. After deleting an interior site in one subtree, the other two connect S, and every remaining component in the affected subtree reaches S by 2-connectivity of B. Every vertex of S has degree at least three, while all other sites keep their full B stars. Thus all bivalents are unmatched ordinary bivalent ports of B. If there are at most one, the retained graph contradicts the order comparison directly. Otherwise [movable step](movable_step.md) gives a new allowed pair between unmatched ports, a contradiction.

Therefore at every node at most \(2^{d+1}\) child subtrees are mark-free. The ancestor closure of the marks together with the root has size at most \(1+d(z+2k)\). Outside this set each descendant tree has the same branching bound and height at most d. The crude choice
\[
                          D_L=(d+1)(1+2^{d+1})^{d+1}
\]
in (1) follows. This also controls a branch center of exceptionally large degree in Q, since each of its incident edges uses a different actual port.

## 2. A count on failed directions over all deletion stages

Let Q be any finite simple graph of order q, minimum degree at least three and girth greater than \(4R+4\), where \(R\ge4\) is integral. Take an initial set S of vertices. At each \(v\in S\) suppose \(k_v\) disjoint pairs of incidences are given, each a pair of two different incident edges. A direction at v is usable if some path of at most R edges, beginning with this edge, reaches **another current member** of S. Paths are simple. Take them to the first such hit.

For an integer \(b\ge1\), deactivate in any order a member for which fewer than b of its pairs have both directions usable, until none remains. Deactivation only changes membership in S, not the graph Q itself. With \(a=\lfloor R/2\rfloor\) we have
\[
       \sum_{\text{deactivated }v}(k_v-b+1)_+
                      \le aq\,2^{1-a}.                         \tag{2}
\]
Indeed at least the indicated number of different directions were unusable at each such deletion. At the moment of deletion charge each of them a tree to depth a in Q reached through that particular first edge. The tree excludes v and contains at least \(2^{a-1}\) vertices by girth and minimum degree.

A fixed vertex z is charged at most a times. View the radius-a ball about z as a rooted tree. The charging vertices are sites of this tree at positive depth and each has charged the direction toward z. If two were incomparable, the unique tree path between them, of length at most \(2a\), would start through the charged direction of the earlier one and end at the later one. That later vertex was still in S, impossible. The charging sites are therefore comparable and one site cannot charge z twice. This proves (2).

For example if \(k_v\ge2b\) and \(k_v\ge\deg(v)/D\) on S, the sum of degrees of the removed members is at most \(2Daq\,2^{1-a}\). A use with \(D=2^{O(L^2)}\) permits \(R\) polynomial in L to make this a small fraction of q.

## 3. A projection at the graph Q level

If S is now nonempty and \(b=1000\) or larger, there is a set H of hub vertices in S and more than \(8|H|\) other vertices of S, each with one designated pair giving an edge between two H regions as follows. This is an assertion on Q, with **no** contraction inside physical classes.

For each retained site choose b doubly usable pairs and witnesses to the next S site in all these directions. Their \(2b\) destinations are distinct by the tree-ball bound. Include each site of S in H independently with probability \(1/16\). A site not in H is successful if some one pair has both destinations in H. Its probability of success together with nonselection is
\[
                    \frac{15}{16}\big(1-(1-1/256)^b\big)>1/2 .
\]
By linearity some outcome has more than \(8|H|\) successful sites.

Delete the nonhub S sites temporarily from Q. In this graph take all sites at distance at most \(R-1\) from H. Assign them to nearest hubs with consistent ties, using a shortest-path forest. Each neighbor in the successful pair is assigned, since its witness beyond the first edge avoids all deleted sites. The two assigned hubs must be different. Otherwise the two incidences through their original site and a path in one tree give a cycle of length at most \(2R\). Reintroduce each successful site only through the two designated edges. There cannot be parallel connections between the same two trees since they would give a cycle of length at most \(4R\). Each simple j-cycle in this projection lifts in Q to a simple cycle of length at most \(2Rj\), using the two designated incidences at every visited successful site. Thus it has high girth on this reduced scale as well. A single prescribed difference among one or two can be retained at the cost of at most a factor two.

## 4. What this does not establish

At a class center, selecting an actual passage changes the availability of the **physical ports on the interior of that passage**, which need not be its two designated tips. Different centers may share one such site even if their hub-forest routes in Q have no common node. Using a retained class as a physical tree can also run through a port used at one of the activated centers. A Q circuit may thus give a repeated physical vertex. The [separated selection in the bounded-degree proof](polynomial_band.md#4-keeping-every-actual-port) avoids this problem. The projection above, without further exclusions, does not replace that proof and does not give a degree-free cycle-band theorem.

[Finite checks](check_class_directions.py) and [receipt](check_class_directions.txt) verify the repeated-boundary and direction counts on small examples. The general estimates are written arguments.
