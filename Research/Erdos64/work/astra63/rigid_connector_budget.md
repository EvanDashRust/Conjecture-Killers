# A recursive reduction with exact connector budgets at a finite minimum

**Finite written theorem.** This isolates where nonlocal information is needed after [matching full shores](fixed_comparison_matching.md). It uses the actual [one-defect minimum](terminal_comparison.md#exact-reduction) N, minimized by order and then by edge count, preferring a bivalent next. No degree-square tie-break is required. There is no large-order hypothesis in the reduction. We use the [embedded coefficient](effective_embedded_loss.md) only in the final size corollary.

Suppose the minimum H has a bivalent q. Write \(\mathcal D=\{4,8,16,\ldots\}\). All graphs are simple, all cycles and paths simple. A pole P here is connected, has two distinct terminals s,t of degree two and has all other vertices of degree at least three with every original H incidence present. The open interior need not be connected. It omits q, is a subgraph of H and has order less than N. Individual terminals can have extra exterior incidences. Start with \(P=H-q\). A child below is always another such pole. No use of M or of rank minimality is made here.


[Pass 284](https://github.com/EvanDashRust/Conjecture-Killers/blob/947e363c22834c26f54d146acd1336c4d720453b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-284.md) independently gives the two-lead normalization for a whole child and the ring cost inequality for cycles through such children. Below we open **all nonbridge blocks in series**, count identifications even deep inside a slot, and can spend a saved join at another position. This gives the end constraint, signed comparisons, active star forest and deletion tests. The direct construction also avoids assuming a decomposition of a pre-existing weighted graph.

## Three possible operations

Write \(L(P)\) for the set of s,t lengths. The rules below produce all paths for this purpose and account for all cycles. They decrease the order of every child strictly. A bare edge has price one.

**Series.** If P is not 2-connected, all its blocks are on the terminal chain. No piece can hang at just one site with neither terminal beyond it. Otherwise that piece with its joint, pruning a leaf joint if necessary, is a smaller one-defect graph. Neither terminal can be a cutvertex by the same test. The terminal blocks are nonbridges and two successive bridges would create an extra bivalent. Each nonbridge block has its chain ends bivalent within the block. A larger degree there would make the block a smaller one-defect graph. These blocks are the children. With j actual bridges, \(L(P)=j+\sum_i L(P_i)\). Internal cycles are in one block. A shared chain end counts as one vertex and costs zero edges.

**Parallel.** Now P is 2-connected. If st is present or \(P-\{s,t\}\) is disconnected, then P consists of exactly two branches. Each is either the bare edge st, or a child with an actual unit lead at each end. Indeed each remaining component meets both terminals, and each terminal has just two edges. In the adjacent case there is just one remaining component. The two inward neighbors in a component are different, since a single common one would be a cutvertex or a singleton of degree two. On deleting the two leads the connected component has at most two bivalents. If either were full this would violate N. Thus the branch prices are one for a bare edge and \(L(P_i)+2\) for a child. Take the union for \(L(P)\). A cycle crossing branches has length in the sum of their two price sets, and every such sum is realized.

**Rigid.** In the remaining case there is a simple graph G with vertices including s,t and \(st\notin E(G)\), such that \(G+st\) is 3-connected. The added edge is only a marker. G has degree two at s,t and at least three elsewhere. Along each edge e of G are \(k_e\ge0\) children that are 2-connected poles in series. There are \(k_e+1\) possible joins, including the two exterior ones. Of these \(a_e\) are unit edges and
\[
                     z_e=k_e+1-a_e
\]
are identifications. A bare edge has \(k_e=z_e=0,\ a_e=1\). Write
\[
       A_e=a_e+\sum_{i=1}^{k_e}L(P_{ei}),\qquad
       L(P)=\bigcup_{Q:s\leadsto t\text{ in }G}\ \sum_{e\in Q} A_e .
                                                               \tag{1}
\]
Every simple cycle C in G gives the full sum \(\sum_{e\in C}A_e\), disjoint from \(\mathcal D\). Together with the internal cycles of the children this accounts for every cycle in P. The same assertion for a passage *through* P and an exterior path holds whenever only the two terminals meet the exterior. In particular at the root every s,t price must miss \(\mathcal D-2\). In any smaller child with at least two omitted H sites some terminal price **must** hit \(\mathcal D-2\), by adjoining a fresh bivalent. These are different tests.

## Direct construction in the rigid case

Use \(I=V(P)-\{s,t\}\), which is connected. Take the inclusion-maximal nonempty **proper** subsets of I having at most two outside neighbors in P. Every such subset has exactly two outside neighbors by 2-connectivity. It cannot have s,t as its whole boundary by connectivity of I.

Two maximal sets cannot overlap or be adjacent. An intersection has at least two outside neighbors, so submodularity bounds the union boundary by two. For adjacent disjoint sets at least one outside neighbor on each side is absorbed in the union. In either situation the only possible obstruction to merging them is that their union is I. But then one sees s and the other t, as neither can see both. The one seeing s contains both neighbors of s. Its only other outside neighbor separates it with s from t, contradicting 2-connectivity and the absence of st. This proves disjointness and nonadjacency.

Each such set has two poles x,y outside all the maximal sets. Distinct maximal sets cannot have the same pair, since the union would have boundary in that pair and could not be all of I. Keep the remaining vertices, replacing the set and all its incident edges by a single edge xy in G. Include any old direct edge xy **inside** that expansion. Keep every other original edge bare. Each component inside an expansion meets both poles. Any excursion from the rest through it enters and exits by different poles. Thus the simple graph G is 2-connected by projecting paths after any one surviving-site deletion. Its order is at least four. With at most one remaining nonterminal, s and t could not be nonadjacent in a 2-connected G. Each terminal has degree exactly two by its two original incidences.

After removing s,t, G stays connected since I was connected and every actual path avoiding s,t projects to a walk avoiding them. For any separating pair of \(G+st\) other than s,t there would be a component missing the surviving terminals. Adjoin to its vertices all interiors of expansions incident to it. This makes a set with at most two exterior neighbors in P, lying in I, containing a surviving nonterminal of G and omitting at least one deleted nonterminal. It is a proper subset of I and would have been covered by a maximal set. This proves 3-connectivity.

For a nonbare edge, its expanded network has only x,y as exits and is 2-connected upon adjoining the edge xy if necessary. Indeed after one deletion the interior portions reach surviving poles by 2-connectivity of P. A pole has at most two incidences in this network. Otherwise keep it and the network and prune the opposite pole if a leaf. This gives a smaller one-defect graph. Internally the block chain has all nonbridge blocks bivalent at their ports, by the same argument as for series. It has at least one such block since a pure path with nonempty interior would have a bivalent there. No two consecutive bridges are possible. This gives exactly the representation in (1), including the cases with direct pole edges inside an expansion. Each child is strictly smaller than P since other skeleton vertices are omitted. This proves the decomposition without assuming 3-connectivity of P or of H.

## Exact movement and strict comparison

At one rigid node P, each order of the children in each string, either orientation of each, and **any** choice of \(a_e\) unit joins in that string is permitted. Use distinct copies before the joins. All terminal prices of P and all lengths of its internal cycles are unchanged. For a comparison one can even change the numbers \(a_e\) themselves as below.

Here are the checks. At a join there are distinct ports. Each port is joined to just one partner, or attached to one skeleton endpoint. No two skeleton sites are identified. Distinct strings can meet only at their incident skeleton sites. A duplicated edge between two such sites would require parallel edges of G. Ports at a shared internal join give a degree-four site, and at a unit join become cubic. A skeleton site has at least its G degree. A zero join at the end of a nonempty string adds one to that degree compared to an ordinary incident edge. These statements allow a single child with adjacent terminals. No string creates a loop. A simple cycle using a string externally traverses it once, and a path joining different skeleton sites cannot enter and return at a single endpoint. Within a string a cycle is internal to a single child. These facts prove (1) in every layout.

In H, sites off P are untouched. The original pole P has no other attachment. An exterior edge st possibly present outside P cannot duplicate an edge produced inside P, since \(st\notin E(G)\). The two original terminals had degree two in P, so in a new layout they do not lose degree. They have at least one other incidence in H. Consequently the whole graph retains the one-defect degree condition with q unchanged. A change of a zero to a unit costs exactly one vertex and one edge, and the reverse saves one of each. In particular the fixed-total movements preserve order and size. Every unchanged-menu layout is itself a minimum, so also has independent high vertices and cubic neighbors of q.

**End rigidity.** Every nonbare link of G incident to s or t has
\[
                            a_e=k_e+1 .                            \tag{2}
\]
If any identification is available, move it to the indicated terminal. The resulting P still has order below N and avoids dyadics but now has at most one bivalent. This is impossible. This argument rules out an identification even deep inside a series string.

**Signed changes.** Let \(h_e\) be any integers in \([-z_e,a_e]\) for nonbare edges, zero on bare edges. Use \(a'_e=a_e-h_e\). If \(\sum_e h_e>0\), there is a forced dyadic of the new graph since this is a strict order decrease. Inside each affected link a single passage now has prices \(A_e-h_e\). A cycle must meet an affected link externally. Thus for some cycle C of G, or an s,t path C of G with an actual exterior s,t path of length p, we have
\[
       D+\sum_{e\in C}h_e \ \in\ p+\sum_{e\in C} A_e,\qquad
               D\in\mathcal D,\quad \sum_{e\in C}h_e\ne0 .          \tag{3}
\]
In the cycle case take \(p=0\). In the exterior case a passage means a path off P except for its ends using only exterior edges. No simultaneous choices in different C are needed. A negative sum along the witnessing C is possible even with a positive total change.

There is a stronger **internal** test if some \(a'_e<k_e+1\) on a link incident to a terminal. Place a zero there. Whenever
\[
                      |P|-\sum_e h_e<N ,
\]
(3) must then hold on a cycle in G alone. Indeed P after the changes is a smaller one-defect comparison by itself. This covers net change zero and even some net cost increases at a proper child. In particular shortening a single terminal string by any \(j=1,\ldots,k_e+1\) forces an old physical cycle of price \(D+j\) using that string, avoiding q. This internal test has no exterior pathway alternative.

## Unavoidable restrictions at every rigid node

A skeleton vertex other than s,t is active if either its G degree is at least four or it is incident to an edge with \(z_e>0\). Call those latter edges flexible. Both ends of a flexible edge are internal by (2). They can be made high individually, though the same identification cannot be used twice.

**The subgraph induced by the active sites is a forest of stars and isolated sites, with the flexible edges exactly its edges.** At every flexible edge at least one end is cubic in G and is incident to no other flexible edge.

Indeed let \(e=uv\) have internal ends. Suppose that at each end separately the G degree is at least four or there is a flexible edge other than e there. Those two other edges, when needed, are distinct by simplicity. Allocate a zero join at each indicated end, preserving each link's total. Now drop e with its entire interior, keeping u,v. At either end its remaining incidence count is at least \(\deg_G-1\), plus at least one if needed. Both ends stay full. No other surviving degree changes, since the dropped sites are private. This is a physical subgraph of an equivalent minimum, contradicting N or the edge tie-break even when e is bare. This proves both the exclusion of extra edges between active sites and the asserted endpoint of every flexible edge. A finite simple graph in which each edge has a leaf endpoint is a star forest.

In particular **there is one equivalent layout in which every active vertex except at most one per nontrivial star is high**. Use one zero on each leaf. A star center already of high G degree remains high. A flexible edge with at least two zeros can supply both ends. The distribution on internal joins does not affect the passage sets.

### Simultaneous deletion test

This version checks all vertex deletions in the skeleton, with the original exterior fixed. Retain a proper subset Y of its vertices containing s,t. Retain the induced G edges and discard all other strings and their interiors. Use targets \(d_v=2\) at s,t and 3 elsewhere in Y. For the retained edges let \(b_v\) count incident edges with \(z_e\ge2\), and let J consist of the retained edges with \(z_e=1\). Put
\[
                     r_v=(d_v-\deg_{G[Y]}v-b_v)_+ .
\]
There must exist \(U\subseteq Y\) with
\[
                    \sum_{v\in U}r_v >
                       |\{e\in J:e\cap U\ne\varnothing\}| .        \tag{4}
\]
Otherwise match each of the \(r_v\) identical requests at v to a different incident edge of J by Hall's theorem. Testing full groups suffices, as partial groups have the same neighbors. An edge with two or more zeros can pay for both ends by choosing both end joins zero. An edge of J can pay at either one of its ends. All these movements are independent. Make the indicated placements in the intact graph before the deletion. The remaining part together with the original exterior has the one-defect degree condition and avoids every dyadic by physical inclusion in that equivalent layout. Its order decreased by at least one skeleton vertex. This contradiction proves (4). A disconnected graph is allowed in the order comparison.

### Counting joins around any circuit

Let C be any simple cycle in G. Write \(k=\sum_{e\in C}k_e\), \(z=\sum_{e\in C}z_e\), \(t=|E(C)|+k-z\) for the total unit cost **outside** the k nonbridge constituents. Then
\[
                     z\le |E(C)|-2 .                            \tag{5}
\]
For \(k=0\) this is immediate. Otherwise its physical expansion is a ring of k poles with t connecting edges. Suppose \(t\le k+1\). Reassemble the same poles cyclically with t unit joins when \(t\le k\), using identifications at all others. For \(t=k+1\) use one two-edge join and all others unit. This gives at most one bivalent. The order is \(\sum_i |P_i|+t-k\), precisely that of the old closed expansion, less than N. For \(k=1\) the only relevant possibility is \(t=2\), since the simple skeleton cycle has at least two other edges. At \(k=2\) there is at least one other edge or at least two other edges if both constituents are on the same slot, so \(t\ge1\) and double identification is unnecessary. At \(k\ge3\) no two pieces share two sites. All constructions are simple. A cycle lies in one pole or has a price in \(t+\sum_i L(P_i)\), entirely physical in the old expansion. This is impossible by N.

Here is a useful bound with no maximum degree assumption, and even for arbitrarily long strings. Suppose every nonbridge child in this node has order at most \(B\ge4\). Then, writing \(m=|E(G)|,\ v=|V(G)|\),
\[
             \sum_e k_e\le 4B^2 m,\qquad
             m\le 4v\big(1+\lfloor\log_2(8B^3+1)\rfloor\big).        \tag{6}
\]
For the first inequality take a cycle with \(k\ge B+1\). By [terminal comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths), each child has both parities and a difference of one or two. By [the interval calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) their sum covers every integer from the sum of minima plus \(B(B+1)\) to the sum of maxima minus \(B(B+1)\), provided these are in order. That calculation only uses the bounded ranges, both parities and the small differences. It needs no cubicity. By [the computer-assisted third margin](third_margin.md), maxima exceed twice minima by at least three in each child. If \(2k\ge |E(C)|+3B(B+1)\), adding \(t\le |E(C)|+k\) leaves an interval with upper end at least twice its lower end. It hits a power, impossible. Thus \(k\le4B^2|E(C)|\), also true for smaller k. Average this inequality over the uniform even edge set of G, decomposing into edge-disjoint simple cycles. Each edge occurs with probability one half by toggling any cycle through it, since G is 2-connected. No disjointness of different cycles at vertices is necessary.

At least half the links now have \(k_e\le8B^2\). Each has a passage of power length including one or two, at most \(8B^3+1\) by counting sites. For a nonbare edge one can directly use a pole edge or common neighbor. Otherwise identify the two poles of the entire expansion. The merger has degree at least two and only it could be deficient. This is a smaller comparison, and a forced dyadic opens to the required physical passage. At each chosen price the corresponding graph of links is simple, dyadic-free by lifting through independent strings, and 2-degenerate since \(v<N\). Counting at most \(2v\) edges per power proves (6). In particular all these expanded strings together use only \(O_B(v)\) sites. The bound on a single branch or on a single cycle does not itself imply an order bound for H.

## Distinct-anchor costs without a bound on the slot orders

[Pass 284, section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/947e363c22834c26f54d146acd1336c4d720453b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-284.md) uses equality of three incident passage sets to exclude repeated triples of branches. The following complementary test involves the **whole set** Y of possible targets. It needs no equality, comparison of powers, or bound on the sizes of the expanded links.

Let \(Y\subseteq V(G)\), \(y=|Y|\ge2\). Outside Y count as rows the sites with at least three distinct neighbors in Y. One can also count a row with just two neighbors there if at least one such edge has \(z_e>0\). Let m be the number of counted rows. Then
\[
                m+|E(G[Y])|\le 2y-2.                             \tag{7}
\]
If every row uses three neighbors, the upper bound is \(2y-3\), or \(2y-4\) when \(y\ge3\) and there are no internal edges of Y.

Choose three links in the first case and both links in the second. At a two-link row move an available zero to the row site. No two row sites ask for a zero on the same link. Keep these expanded links and all expanded edges inside Y, with only the original Y vertices and the chosen centers as skeleton vertices. All internal sites of a retained string and every row have degree at least three. All layouts preserved the original menu of every slot. The graph is thus a dyadic-free subgraph of an equivalent minimum omitting q. It cannot contain a one-defect witness, even after edge deletions.

While a row or internal edge remains, some used label has logical degree at most two. Otherwise each used label has physical degree at least three as well. Remove that label and all rows and internal edges incident to it. At most two objects are lost. With two labels left there are at most two objects, since three would give logical degree at least three at both labels and all centers are full. This proves (7). With only three-link rows, two remaining labels allow at most one internal edge. With no internal edges and three remaining labels there can only be two rows, proving the further saving.

In particular, if y labels cover every edge of the rigid skeleton, \(v\le3y-1\) since every nonterminal outside has at least three neighbors there. If s and t are among the labels, \(v\le3y-3\). For three fixed labels there are at most two common neighbors in G outside the labels by the same test with no internal edges retained. These bounds are at N. In particular they use the entire physical expansion of the selected links within a graph of order below N. The local duplicate-menu test also has versions in other comparison settings.

## Finite controls

Run `python -B check_rigid_connector.py` with assertions enabled. [The script](check_rigid_connector.py) and [receipt](check_rigid_connector.txt) check the maximal-side construction and all terminal path lengths on 805 small rooted cases, the exact internal and external length identities on 128 synthetic layouts, and 16,384 Hall tests against explicit orientations. The synthetic children are diamonds and contain squares. These are controls on the operations, with no claim that the synthetic graphs satisfy the avoidance premise. The reductions remain written proofs.

## Where the size comparison applies

If z now denotes the **number of nonbare edges** of G, retaining just the bare edges leaves a physical dyadic-free graph of order v. The exceptional sites are the ends of the omitted edges and s,t. Off them all stars agree with those in the simple 3-connected skeleton \(G+st\). Thus [embedded loss](effective_embedded_loss.md#verification-of-the-returned-bound) gives
\[
                              v\le A_*(3+2z).
\]
This forces positive density of expanded links at a large rigid node. They may all have fully paid unit connectors, in which case the active forest restriction alone is weak. Equation (3) can use a different cycle for every assignment. No proof here shows that an assignment avoids all the forbidden shifted sums.

The constituent structure of the reduction accounts for the full terminal exterior at every depth, without an upper bound on the number of levels. The obstruction to finishing is now precise. In the rigid case the independent passage sets and signed changes have to be used together, with the real terminal prices along the remaining exterior. The series and parallel cases still require their actual price tests. A bound on a single skeleton with the nonbare edges removed is not a bound on the orders of its children.
