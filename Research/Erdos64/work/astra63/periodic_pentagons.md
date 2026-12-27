# Missing incidences in a region partitioned into pentagons

**Finite theorem, 27 December 2026 UTC.** Let F be a finite simple graph of maximum degree at most three, partitioned into q disjoint pentagons. Write \(b=\sum_v(3-d_F(v))\). If F has no simple cycle of power-of-two length, then
\[
                           q\le9b,\qquad |F|\le45b.             \tag{1}
\]
Graph order counts vertices. F need not be connected. Edges in a larger host can be ignored when testing F, with their loss reflected in b. In a cubic host the **induced** F costs exactly its edge boundary. This is unconditional at every order, including regions with two, three and four edges to the exterior.

This strengthens the [pentagon factor theorem](pentagon_factor.md). It needs neither order comparisons nor a return through the exterior. We prescribe diagonal turns periodically, eliminate two specific short returns, and count edges by ordering the remaining allowed directions.

## The period-three rule

The graph Q obtained by contracting the q pentagons for indexing is simple. A diagonal within one pentagon gives a square. For parallel seams take one internal path in each pentagon. Two consecutive pairs use lengths 1 and 1, two diagonal pairs use 3 and 3, and mixed pairs use 4 and 2. With the two seams this gives four or eight. Each vertex of Q thus has five cyclically ordered sockets, possibly empty, with a distinct seam per occupied socket. We have \(2|E(Q)|=5q-b\).

A consecutive pair is a good turn G and a diagonal a bad turn B. On a simple circuit in Q of length h with t bad turns the physical cycles realize the prices
\[
                 2h+t+3i+j,\qquad 0\le i\le h-t,\quad 0\le j\le t.       \tag{2}
\]
Indeed one seam and a turn cost 2 or 5 at G, and 3 or 4 at B. The visited pentagons are distinct. The following small cases list **all** t for which (2) misses a power, by substitution.

| h | Missing at t |
|---:|---|
| 3 | 0, 3 |
| 4 | none |
| 5 | 1 |
| 6 | 0, 5, 6 |
| 8 | none |

Suppose a walk in Q has repeating turn sequence B,G,G, starting in any phase, and consider its first repeated vertex. Every turn uses two different seams so the intervening circuit has \(h\ge3\). Only the pivot turn at the repeated vertex is free. Thus
\[
          \lfloor(h-1)/3\rfloor\le t\le\lceil(h-1)/3\rceil+1 .
\]
The **only possible** circuits are an all-good triangle and a five-cycle with one bad turn. For \(t\le1\) this follows from the table and the bounds. For \(t\ge2\) the prices fill \([L,U]=[2h+t,5h-t]\). The spacing gives \(U\ge 2L-4\). If this misses a power then \(L-1\) must be a power, since otherwise the power immediately below L doubles into the interval. Also \(U\le2L-3\). Hence \(3t-h=3\) or 4. Substituting \(h=3t-3\) or \(3t-4\) gives \(L-1\equiv0\) or \(5\bmod7\), impossible for a power of two.

## Controlling both short returns

Two all-good triangles cannot share an edge since Q has no square. Nor can they share just one vertex. In its pentagon the two disjoint consecutive pairs use four sockets. The two neighbors of the omitted socket belong to different pairs, as do the other two sockets. Connect across pairs by the length-two path through the omitted socket and by the one edge on the remaining sockets. These paths are disjoint. This joins the two excursions into **one** simple cycle. With six seams, the three edges just used and lengths 4,1,1,1 internally at the four other pentagons it has length 16.

Let p count the five-cycles in Q. Each has four G turns and one B. We claim \(3p\le q\).

* If two meet just at a vertex good on both, use the same cross-connection there. The ten seams, three edges at their meeting, two diagonal paths of length 2, and six consecutive paths of lengths 4,4,4,1,1,1 give a physical 32-cycle.
* Every five-cycle is induced by square exclusion. If two contain a common nonadjacent pair, their two-edge paths between the pair must be identical since otherwise there is a square. Thus the intersection of distinct fives with at least two common sites is one edge or a two-edge path. Four common sites would force the same fifth site by the same two-edge test. Just an edge gives an eight-cycle, impossible.
* In the common two-edge path case the complementary paths form a six-cycle. There are at most four bad turns on it, at most one inherited on either path plus the two ends. Thus all six turns are good. At either end the two outer edges are consecutive. The edge on the common path cannot be consecutive with both, since a pentagon has no triangle. Thus there must be a bad turn from a five at each end. This spends exactly the two bad turns, one from each five at opposite ends.
* Consequently a site good on two fives must be the middle of their common two-edge path. All fives good there use the same socket pair, hence the same two-edge path. There are at most two since any two must spend their bad turn at opposite ends. On a given five only the two neighbors of its bad turn can be such middles. At least two of its four good incidences are therefore private among the good incidences.

Counting sites once, each five pays at least \(2+2/2=3\) sites on average. This proves the claim.

## Three-edge paths and their directions

Choose an orientation of the cyclic socket order at each Q vertex. On each all-good triangle fix a cyclic traversal and choose the orders so each of its turns advances one socket in that traversal. These choices are consistent by disjointness. Elsewhere choose freely.

Make a multigraph A on the same q sites. For each potential middle seam xy of Q try the path \(a,x,y,d\) whose edges xa and yd use the **immediate predecessor sockets** of xy at x and y respectively. If either socket is missing, discard the candidate. Never skip over a missing socket. Each missing socket kills at most the single candidate whose middle uses its successor. Thus
\[
                      |E(A)|\ge |E(Q)|-b .
\]
Each retained path gives one edge ad of A, with the actual endpoint sockets used by ax and dy. Each socket occurs at most once as an end since ax first determines x, then the successor of xa at x uniquely determines the middle edge. A retained path cannot close a triangle. Both its internal turns are good so the third would also have to be good by the table. But the two internal turns advance and retreat respectively, impossible on either traversal of an all-good triangle. Hence A has no loops. Parallel edges are allowed.

Allow a turn at a site of A precisely when its endpoint sockets are diagonal, except that the unique bad pair of each Q five-cycle is forbidden there. Form a directed graph with the two directions of each A edge as separate states. Put an arrow from a direction to the next if they concatenate with an allowed turn. This directed graph is acyclic. Otherwise iterate the directed cycle indefinitely and expand each edge into its three Q edges. The resulting walk obeys the period-three rule. Its first return cannot be an all-good triangle, since two successive good turns come from one of our retained three-edge paths. On a five-cycle at least one of the four prescribed turns would be bad. The unique bad turn would then be at an A junction, precisely the forbidden pair. This proves acyclicity. The first-return test takes place **before** selecting any physical paths in the pentagons. Different A edges need no global disjointness.

Take a strict topological order of the directions and orient each A edge in the later of its two directions. Two incoming edges at the same site cannot form an allowed pair. If they did, each incoming direction would precede the reverse of the other, contradicting both choices. Among the five sockets the graph of diagonal pairs is a five-cycle of independence number two. Removing one available pair raises the independence number by at most one, since dropping one endpoint from a newly independent set suffices. Thus the indegree at a vertex is at most two plus the number of forbidden pairs charged there. Summing gives
\[
           (5q-b)/2-b\le |E(A)|\le 2q+p\le 2q+q/3.
\]
This proves (1).

## Consequences for a core and its exterior

A subcubic [qualifying set](pass250_review.md#which-order-is-large) with b deficits has \(100b\le n\), already incompatible with (1) when all n sites can be partitioned into pentagons. In a cubic host the same argument bounds **any** such covered shore with two, three or four boundary edges by 90, 135 or 180 sites respectively. An exterior shore with that coverage obeys its own bound. There is no minimality assumption to transfer between the two.

More generally take **any packing** of disjoint pentagons in a subcubic J of order n, with original deficit b and z sites left over. On its covered sites alone the deficit is at most \(b+3z\). Thus
\[
                             n\le45b+136z .                         \tag{3}
\]
In particular every packing in a positive-order qualifying core misses at least
\[
                    \frac n{136}\left(1-\frac{45}{100\log_2(2n)}\right)
\]
sites. This also shows why the argument cannot yet remove the small-core loophole. The other sites can include vertices on overlapping pentagons, triangles or no short cycle. A general high-degree core might lose many more incidences in passing to a subcubic subgraph. No assertion of sufficient coverage at an arbitrary minimum is made.

## Checks

[PeriodicPentagons.lean](PeriodicPentagons.lean) proves the periodic miss classification for all h, the modular restriction, the orientation comparison and the final counting implications from their stated hypotheses. [Pinned receipt](periodic_pentagons_lean.txt) on 4.34.1, also checked on 4.33.1 and 4.36.0. These proofs use the physical price formula and graph counts as inputs. They do not formalize the construction of A or the intersection arguments.

[Finite control](check_periodic.py) and [receipt](check_periodic.txt) test the arithmetic, cross-pairings and the directed construction. Through five quotient vertices the test uses all labelled simple graphs without squares and all socket assignments up to local dihedral symmetry. After the simple-circuit and triangle filters it searches the physical graph for simple dyadic cycles, including repeated Q sites. The two overlapping fives have two surviving assignments in the separate seven-site test. A longer tree checks the directed transitions using the fact that all seams are bridges. The checks are independent of the proof's order range.

~~~sh
python -B check_periodic.py
lean PeriodicPentagons.lean
~~~
