# The physical detour ratio diverges on all large ordinary bodies

29 December 2026 UTC. Written combination of [the sparse logical theorem](sparse_logical_detour.md) and [short-route agreement](short_route_agreement.md#1-the-cost-of-a-circuit-union), with their dependencies, including the new [signed interval theorem](bounded_ratio_surplus.md). No assumption on W, V, maximum degree, abundance of private occurrences or true gap ratios.

## The result

Take any sequence of actual ordinary bodies Y of order below the [one-defect minimum N](terminal_comparison.md). These are finite simple 2-connected dyadic-free graphs with exactly two bivalents as poles and all other degrees at least three. For the shortest and longest simple pole-to-pole prices d,p,
\[
                   p\to\infty\quad\Longrightarrow\quad
                               d=o(p).                         \tag{1}
\]
This holds for passing and failing roots alike. In particular the ratio \(p/d\) must go to infinity even on a growing sequence where every root offers a favorable terminal interval. Equivalently, for every fixed R the class with \(p\le Rd\) has bounded price and hence [bounded order](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). The bound is not evaluated.

An ordinary body here is 2-connected. A chain of copies of one fixed ordinary body joined in series would preserve a bounded ratio, so cannot be treated as one ordinary body in (1).

## Two cheap logical routes after a small edge deletion

For any connected logical subgraph G of a finite simple 3-connected H with private physical slots and the comparison orders in [the agreement lemma](short_route_agreement.md), fix two terminals and let p be their maximum physical price. Suppose \(p\to\infty\), with \(o(p)\) logical sites missing any H incidence. Delete **any** \(o(p)\) logical edges, provided that the terminals remain connected. In the component containing them every newly damaged site is an endpoint of a deleted edge. Its expanded routes still give genuine original passages, so their maxima are at most p.

The new shortest logical route has \(o(p)\) edges. Otherwise we could take a subsequence with its logical length at least \(\epsilon p\) for fixed \(\epsilon>0\). Its damaged-site count would be little-oh of that length, so (1) of [sparse logical detour](sparse_logical_detour.md) would force a physical price exceeding p. The same reasoning gives an initial short logical route by taking the empty deletion. No bound on the degrees at deleted-edge endpoints was used.

For any such short logical route A in G write \(d(A)=\sum_{e\in A}d_e\), using the actual minimum of each edge slot. Define \(p(A)\) by the true maxima. We have \(p(A)\le p\). For any two short routes A and B the agreement lemma gives
\[
                              d(A\triangle B)=o(p).             \tag{2}
\]
Indeed their edge symmetric difference is even, its total maximum is at most \(2p\), and it has \(o(p)\) edges. The circuit argument decomposes only this edge set and lifts one circuit at a time.

Let J be the set of edges whose deletion would separate these terminals. There are two simple logical routes \(R_1,R_2\) whose common edges are precisely J. For example double all edges of J and use edge Menger, then forget the copies. Fix any short A. Delete \(A\setminus R_i\) in turn, meaning those **edges** of A, and find a short terminal route \(B_i\) in the remaining component. Connectivity is witnessed by \(R_i\), which need not be short. Then
\[
   A\setminus J\ \subseteq\ (A\triangle B_1)\cup(A\triangle B_2),
                       \qquad d(A\setminus J)=o(p).              \tag{3}
\]
In particular the whole minimum terminal cost is \(d(J)+o(p)\), even for an opening with some compulsory edges. This two-deletion test removes the last dependence on the rate at which \(|A|/p\) tends to zero.

For an ordinary Y in a rigid opening take G to be its skeleton minus the marker. It is 2-connected and the only missing incidences are at its two terminals. Thus J is empty. The minimum price on the short route A is at least d, proving (1). In a parallel opening the two independent slots themselves form a circuit. Apply the same signed slot estimate as in (2), since both slot maxima are at most p and both minima at least d. The two branch sum is a genuine cycle family, giving \(2\gamma d\le2\eta p+2C_\eta\) for every fixed \(\eta>0\). This proves (1) also in that case.

## A stronger result for arbitrary physical terminals

In **any** finite simple dyadic-free 2-connected graph X of order at most N, fix distinct sites s,t. Write d,p for the shortest and longest physical lengths between them, and z for the number of bivalents in X, including those among the terminals. Then
\[
                 p\to\infty,\quad z=o(p)
                       \quad\Longrightarrow\quad d=o(p).       \tag{4}
\]
Equivalently for every \(\epsilon>0\) there is an absolute \(K_\epsilon\) with
\[
                              d\le\epsilon p+K_\epsilon(z+1).
\]
This last form follows by taking a denial sequence and using \(d\le p\).

To see it, mark s,t and all the bivalents, padding to at least four marked sites. Take the inclusion-maximal nonempty sets of unmarked sites with at most two outside neighbors. A set here is allowed to be all the unmarked sites. Each has exactly two outside neighbors by 2-connectivity. As in the [direct construction](rigid_connector_budget.md#direct-construction-in-the-rigid-case), overlapping maximal sets would have union boundary at most two by submodularity and the intersection bound. Adjacent disjoint ones absorb at least one exterior neighbor from each boundary, again allowing their union. Thus they are disjoint and nonadjacent, their poles are kept sites, and no two have the same pair of poles.

Replace each such set by one slot between its poles, including any direct edge between them in the expansion. Keep all other edges bare. Every component of an open set meets both poles, and after any one deletion every surviving piece reaches a surviving pole, by 2-connectivity in X. In particular the slot is 2-connected upon adding its pole edge. Its physical interior has all its full stars and its order is strictly below N by the four marked sites. It is therefore a genuine ordinary series slot by [the block-chain calculation](general_pole_geometry.md#physical-bodies-and-decomposition). More explicitly, every site lies on a simple pole passage and the nonbridge blocks in the chain have the two passage contacts bivalent by the strict one-defect comparison. There are no consecutive bridges meeting in an internal bivalent. A direct edge as one of several alternatives is inside the ordinary block in this description.

The remaining simple logical graph G is 2-connected by projecting connections after a surviving-site deletion. No nonempty set U of its unmarked sites has fewer than three outside neighbors in G. Otherwise include the interiors of **every** slot incident with U, including boundary slots, to make a set in X with at most two outside neighbors. This set still misses every mark. It contains a surviving site, impossible by the maximal-set construction. Complete G to a simple 3-connected host by making the marked set a clique. Indeed after deleting at most two sites, every component must contain a surviving mark, and the surviving marks are joined. Only the \(z+O(1)\) marks can lose a host incidence. No added edge is used physically.

The two terminals are kept and a simple terminal path projects to a simple route using each visited slot between its two poles. The converse uses independent private choices. Thus the logical application has exactly the original physical extrema. Use (3) again, with no compulsory edge. This proves (4).

The proof is a sequence argument with the same comparison and arithmetic dependencies as the inputs. In particular no particular finite value of \(K_\epsilon\) has been certified. A long maximum passage can have very small minimum compared with its maximum, which remains compatible with (4).

[Finite checks](check_physical_detour_diverges.py) on marked graph-atlas cases and additional systems test maximal-set disjointness, clique completion, preservation of the entire price set and the two edge deletions. [Receipt](check_physical_detour_diverges.txt). The fixtures are for the routing geometry only. There is also a [different weighted argument for the rigid case](weighted_short_route.md), with [its own finite checks](check_weighted_short_route.txt). See [the connected version](general_signed_distance.md) for what remains of the price information when there are cutvertices.
