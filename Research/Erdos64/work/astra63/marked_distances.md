# Weighted positions on cycles and a power-path forest in arbitrary degree

A **packing** uses pairwise edge-disjoint objects. In particular it may revisit a high-degree site on different objects, but no path or cycle called simple has any repetition internally. All edges below are ordinary physical unit edges. This is a second way to obtain the [forest criteria](forest_turns.md), with an additional choice of the allowed path lengths and a high-degree version of the [induced-forest test](induced_forest.md).

## Power paths

In any finite simple graph G with no dyadic cycles there is an odd number of packings of **simple paths of lengths \(2,4,8,\ldots\)** such that

* the unused edges form a spanning forest F, including isolates, and
* every component of F contains an even number of path ends, counted with multiplicity.

The empty packing is permitted and contributes exactly when G is a forest. More precisely on **every** G the indicated parity equals that of all packings of simple dyadic cycles including the empty packing. In particular the test holds on every spanning subgraph of a graph without dyadics.

The forest condition is checkable on the unused edges. Equivalently every component of F contains an even number of sites which were odd in G, since the total number of selected path ends at a site has the parity of the removed degree there. With n sites, m edges and c components of F,
\[
                    \sum_P |E(P)|=m-n+c .
\]
This is even, so \(c\equiv n-m\bmod 2\). At minimum degree two with at most one bivalent the sum is at least \((n-1)/2+c\). No growth or order comparison is needed.

## The general block rule

Use an alphabet of positive lengths containing 1. Let \(L(z)\) be its indicator series in \(\mathbb F_2[[z]]\), with no constant term. Define the two series
\[
               C(z)=\frac{zL'(z)}{1+L(z)},\qquad
               P(z)=\frac1{1+L(z)} .                             \tag{1}
\]
Fix an even terminal set A. Compare the following counts modulo two.

1. Pack simple cycles of lengths in the support of C, together with simple paths pairing the sites of A whose lengths lie in the support of P. All pairings are allowed. Count an unoriented collection once, with no order among its members.
2. Pack simple paths of any length in L **greater than one**, and simple cycles of **odd** lengths in L greater than one. The paths can have common ends and a path end can occur at any site including A. No requirement of pairing up A is imposed in this count. Let F be the graph of all unused edges. It must be a forest. For each component of F, the number of chosen path ends in it plus the number of terminals of A in it must be even.

These parities agree. Notice the second test does not itself ask for a dyadic cycle when \(L\) consists of powers.

### Proof

Write D for the union of the chosen long objects in count 2. First allow an arbitrary unused-edge graph F. Instead of its test choose \(B\subseteq F\) with \(\partial(B\cup D)=A\), using odd-degree boundary. For fixed long objects there is an odd number of choices precisely at the given forest and component condition. Indeed a cycle of F can be toggled, and on a forest the boundary determines the selection uniquely if feasible.

To compare with count 1, consider instead an edge set S with \(\partial S=A\). Pair incident edges at each of its sites, leaving one loose end at each terminal and none elsewhere. This gives closed and open trails. On a closed trail choose at least one turn as a cut. On an open trail use both ends as cuts. Allow additional cuts at any internal turns. The consecutive **blocks of edges** must have lengths in L. There is no weight or artificial edge at a cut.

For a fixed open trail of length a the possible block lists are compositions counted by \([z^a]P(z)\). For a closed trail of length b fix a reference edge and a direction. The block containing that edge has l possible reference positions when it has length l, and the rest is an ordered composition. Thus the parity is \([z^b]C(z)\). One does not divide by the number of cuts. The count depends only on the lengths of the trails.

As in [the pairing calculation](forest_turns.md#removal-of-nonsimple-trails), a fixed edge set forming a single nonsimple closed trail has an even number of such transition systems. At a repeated site of degree \(2d\ge4\), fix all other pairings. Any successful completion joins its d resulting path pairs around a single circle, with \(2^{d-1}(d-1)!\) choices. For an open trail add a distinguished closing edge between the two distinct ends. Thus grouping by the trail edge sets leaves exactly count 1. This works simultaneously at all degrees since pairings within different parts of a partition are independent.

Now group the same marked systems by the edge sets of the long blocks (length greater than one) and the singleton edges B. A long block is an open trail, possibly returning to its initial vertex. For different ends the parity of its internal realizations is one precisely for a simple path, by the same closing-edge test. For equal ends the underlying closed realization has a distinguished boundary turn. There are l such turn positions at length l, including distinct visits to the same site. This gives odd parity precisely for a simple cycle of odd length. The singletons each contribute just their own two loose incidences. The only remaining data at each vertex are the pairings of the loose block ends to one another, leaving one loose end instead if the vertex is in A. With \(2h\) loose ends this gives \((2h-1)!!\) choices, and with \(2h+1\) loose ends and one external end it gives \((2h+1)!!\). Both numbers are odd, using the empty choice at zero. The required parity of the number of loose incidences at every vertex holds exactly when \(\partial S=A\).

Any such gluing works. A long block returning to its start can be followed by itself as a closed trail, in which case the distinguished turn is its one cut. In all gluings the joining positions are cuts, even when consecutive blocks both have length one. Thus a marked transition system is recovered uniquely by these choices, including when a site belongs to several blocks. The parity is count 2, as required.

## Families targeting powers

Write \(T(z)=z+z^2+z^4+\cdots\), so \(T(1+T)=z,\ T'=1\). Taking \(L=T\) gives \(C=T,\ P=T/z\). With A empty this proves the power-path assertion. With \(A=\{s,t\}\) and G dyadic-free, the same power-path forest count with the two changed component parities equals the parity of s,t paths one below a power. This includes an edge st, when present.

To test an s,t price **two** below a power in a dyadic-free graph, adjoin just one new leaf at s, and use the new leaf and t as the terminal set. This changes the tested path price by precisely one, without introducing a new cycle. Thus the power-path rule also detects the exact [missing terminal price](terminal_comparison.md). For the original two-pole the total-degree conditions of this auxiliary graph need not hold. This is only a parity identity.

More generally **all** series with \(C=T\) are precisely
\[
                     1+L=(1+T)J(z^2),\qquad J(0)=1.               \tag{2}
\]
Indeed equality of the logarithmic derivatives in (1) says the quotient by \(1+T\) has derivative zero, equivalent to having only even powers. This supplies many simultaneous necessary conditions at an actual finite order. In particular:

* Use \(L=z+z^3+z^7+z^{15}+\cdots\), so \(1+L=T/z=1/(1+T)\). Then \(C=T,\ P=1+T\). Count 2 permits **both paths and cycles** of lengths \(3,7,15,\ldots\), with the same forest and endpoint tests, in arbitrary degree. An s,t test uses powers directly, or the missing price on adding two leaves in total. The odd cycles in this version cannot simply be dropped.
* Use \(J(z^2)=1+z^2\). The allowed long lengths are now three and the two lists \(2^j,\,2^j+2\) for \(j\ge3\), together with six. The only permitted long cycle is a triangle. On a triangle-free graph this gives odd parity for a family of **paths of length at least three**, if dyadics are absent.
* No choice in (2) can simultaneously remove the two-edge paths and the triangles. If the coefficient of \(z^2\) in \(J(z^2)\) is a, the coefficients of \(z^2,z^3\) in L are \(1+a,a\), respectively.

## Consequences at degree three

Take the power-only alphabet with A empty. In a subcubic graph the selected paths have disjoint interiors avoiding all the ends. Otherwise a site would have at least four selected incidences or precisely three with one interior passage and one endpoint. In the latter case it would be isolated in F with odd endpoint count. Three coincident ends are excluded the same way.

Thus the selected union itself consists of disjoint paths and cycles. For fixed union, the forest test is independent of its internal partition. Each path of length l can be partitioned into the allowed power lengths in an odd number of ways exactly when
\[
                  l=2^k-2>0 .
\]
Indeed after halving each length this is the composition calculation \([z^{l/2}]\,(1+T)^{-1}\) for even l, and odd l is impossible. On a cycle with at least two constituent paths, each first block contributes an even number of possible reference positions. If a single block would be the whole cycle, it is excluded as a simple path, and it too had even multiplicity in the circular count. Thus every cycle component cancels.

Consequently a subcubic graph with no dyadic has an odd number of spanning forests with the prescribed component parity and complement made of paths of **even edge lengths** \(2,6,14,\ldots\), plus isolates. The earlier [complementary forests](forest_turns.md) give a different odd count, with odd edge lengths \(1,3,7,\ldots\). In the even version one may bisect each complementary path into two actual arms of common length \(2^{k-1}-1\), but those arms share their midpoint. No theorem here allows the two lengths in the same decomposition to be changed independently.

For the odd alphabet \(3,7,15,\ldots\) in count 2, only the odd lengths of cycles are present. At subcubic degree one can give each chosen odd cycle one marked site in an odd number of ways. Treat it as a path returning to that marked site. The interior sites of the resulting paths are private, since a vertex of degree three covered by a path interior and an end would again be a forbidden isolated component of F. Hence all cycles of F, if any, could only occur on the sites I which are not internal to any chosen path. Between those sites F is the entire induced graph. Any non-I pendant sites can be stripped. This also gives the [induced forest formula](induced_forest.md) with A empty.

The results concern exact parity identities. A way to force a violated parity condition from the degree bound alone, or an exact smaller comparison from one of the guaranteed path families, is still needed.

Run `python -B check_marked_distances.py` for the [control](check_marked_distances.py) and [receipt](check_marked_distances.txt).
