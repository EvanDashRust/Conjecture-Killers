# Cheap changes in a system of flexible four-port sites

29 December 2026 UTC. Written consequences of the [flexible site test](FlexibleSites.md#compression-parity-and-a-stable-reference-length). Here the problem of realizing a *fixed* connected even support is separated from finding a sequence of supports that passes a power. The latter task is still a restriction on the geometry.

Use a finite loopless multigraph G of maximum degree four with physical sites representing its vertices. Its intersite edges are private segments of positive integral prices \(w(e)\), meeting sites only at their ports, one edge per used port. Every single traversal at a site and every pairing of its four ports has a family of physically disjoint routes satisfying the fixed-pairing identity in the cited test. For each state there are prices \(A,B,C,D\) between 1 and b with
\[
                    (B-A)+(D-C)=2,
\]
A and C of the required port-color parity. Increase b to include the constant factor in the test. Assume the edges have bit zero after coloring their ports, as holds on the two rails after choosing a common rung class. Every connected even support with at least one edge lifts using the indicated choices on its Euler tour to a simple cycle. Assume all such realizations are dyadic-free. These hypotheses include the case of a site at one end of a rail, where fewer than four ports have external edges.

## References decreasing under restriction

For each nonempty state take the least price m among available fixed-parity layouts of that pairing using the common basic prices. Include as a candidate every single-visit sublayout of an available two-visit pairing at the basic prices. This is valid because each individual path has the required parity between its own ports and remains usable alone. In particular the palette must have this restriction property, as the fixed basic rung prices do. We have \(m\le A,C\). Charge a state
\[
                              r=m+1/4.
\]
The empty state costs zero. Erasing either of two visits and keeping the same port pair at the other does not increase this reference. The reference of a specified tour is its total edge price plus one charge per visited site, even at a site visited twice.

For a tour visiting N sites, \(N\ge 1000 b^2\), every even integer within \(N/(32b)\) of its reference is attained. Indeed group the sites by the single difference \(B-A\) and pair equal differences, losing at most \(2b\) sites. A pair i,j can retain the two minima or use the two sums
\[
                    A_i+C_j,\qquad B_i+D_j=A_i+C_j+2 .
\]
The latter two choices have center increment \(A_i+C_j+1-m_i-m_j\) between 1 and \(2b\) above the sum of minima. Take such pairs until the sum of their center increments first reaches \(N/4\). There are enough pairs, and at least \(N/(8b)\) are used. Their step-two progression has that many units of radius, with center at most \(2b\) above the tour reference. The lower choices have the common parity specified by the port colors. This proves the assertion with room to spare. In particular none of the single-site phase choices of the two-role argument need be imposed at a fraction of a visit.

## A compulsory support calculation

Write \(p(e)=w(e)+10b\), \(p(E)=\sum_{e\in E}p(e)\). For a connected nonempty set T of edges let \(f(T)\) be the minimum reference of a single Euler tour of any connected even support containing every edge of T, or infinity if unavailable. Take \(f(\varnothing)=0\).

If e is a further edge meeting T (arbitrary at the initial step), and lies on a circuit C in \(G-T\), where only **edges** of T are deleted, then
\[
                 f(T)\le f(T+e)\le f(T)+p(C).                    \tag{1}
\]
Allow a two-edge circuit of the multigraph. To check (1), take a minimizing old tour when finite. If e is already present there is nothing to do. Otherwise toggle the edges of C. The resulting even support still contains T and now e. Keep the component containing them, unique by connectedness of the forced edges.

At retained sites away from C retain the old pairings. At sites of C use any required new pairings. This gives at most \(2|C|\) circuits, since cutting the old tour at its visits to C cuts it at most that many times and every new edge meets C. More explicitly every retained circuit visits a site of C, which has at most two visits. Re-pair two circuits at a common site to join them until one remains, possible by connectedness. At most \(3|C|\) changed states are charged and each costs at most \(b+1\). The edge increase is bounded by \(w(C)\). This proves (1), including the initial step by using the circuit alone.

Suppose all gap prices \(w\le W\), \(W\ge b\). Let T grow by one incident edge at each step, starting empty, and require a witness C with \(p(C)\le R\) at each step. The number t of possible steps satisfies
\[
                              t=O(W(b^2+bR)).                    \tag{2}
\]
Indeed, the final minimum is at least t, by positive integral edge prices. At the first passage of a power \(P\in(t/2,t]\), the tour has reference in \([P,P+R]\). Its site count is at least \(P/(4W)\) since the support has maximum degree four. If \(P\ge 4000 W b^2\) and \(P\ge128WbR\), it therefore realizes P, a contradiction. The edge order here must have connected prefixes. Merely summing the prices of a disconnected even support would be invalid.

### The two-path application

Let G be the union of two spanning paths A and B with different edge identities, on n flexible sites. Examine an edge e of A in a fixed direction. Call it bad at scale R if there is no circuit of p-price at most R containing e and otherwise using only B and the **later** edges of A. For \(R\ge 100 W\log_2(2n)\), the number of bad edges is at most
\[
                          O(nW\log(2n)/R).                       \tag{3}
\]

Divide B into consecutive bins of \(\lfloor R/(100W\log_2(2n))\rfloor\) sites, with a possible last short bin. Project just the bad edges to their bin pairs. A loop, parallel pair or simple circuit of length at most \(3\log_2(2n)\) gives a true circuit by the B turns, allowing singleton turns. Its p-price is below R by the bin bound and \(p(e)\le11W\). It contradicts badness of the earliest used A edge. A graph on at most n vertices with no such circuit has at most twice its number of vertices in edges: otherwise peeling vertices of degree below three leaves a nonempty graph of minimum degree three, and breadth-first search up to radius \(\lfloor\log_2 n\rfloor+1\) forces a repeated vertex by binary growth, giving a short circuit. Counting bins gives (3), with the tiny n cases direct.

Every run avoiding these bad edges satisfies (2) by adding edges in the indicated direction, starting with that run alone. Thus (2) and (3) describe opposite demands on the gaps between bad edges at **every** threshold and orientation. Their numerical ranges overlap. In particular this alone does not force a long affordable run.

## A metric obstruction on unions of short cycles

For two distinct sites u,v let \(d(u,v)\) be the least reference of a single tour of a connected even support visiting both, allowing infinity. Set \(d(u,u)=0\). If v,w are on one circuit C, then
\[
                         d(u,w)\le d(u,v)+p(C).                  \tag{4}
\]
In contrast to (1), the circuit can share edges with the entire old support. The point is that only two specified visits have to be retained.

Represent the old tour by a circle, keeping the two visits to the same site distinct except that **all** old visits at C are joined at their original site. Choose one occurrence of u. Unite this circle with C using each common edge only once. Every edge is still on a closed trail, the circle or C, so the connected union has no bridge. There are two edge-disjoint paths from the chosen u to w in this representation by edge Menger. Their union is connected and even.

A tour of this union projects back to one closed trail. Away from C the old visit pairings have only been restricted, so the reference cannot increase at those sites. This is why the restriction property is useful. New site charges are at most \((b+1)|C|\), and the only added edge prices are on C. This proves (4), with the coincident cases immediate.

In the subgraph formed by the union of all circuits of p-price at most R, each connected component therefore has ordinary edge-count diameter in the **ambient graph** at most
\[
                                 O(W(b^2+bR)).
\]
Indeed along a path in that union the d distance from the start has increments bounded above by R. Its first crossing of a sufficiently large power is impossible by the same site-count and parity calculation as in (2). Ordinary distance is bounded by the length of a path in the minimizing tour and hence by its reference. This is a necessary condition on each component. The d distance need not be realized inside the union of short circuits.

These arguments keep the parameters b and W separate. A bound on the price of each local four-port test does not bound the price of a long intervening rail gap. No regularity of such gaps is being inferred here.
## Checks

[This small replay](check_flexible_cost.py) uses every pair of spanning paths up to relabeling through five vertices, retaining parallel edge identities. It exhausts the connected even supports, minimizes charges over their tours, and tests increments on connected compulsory sets and two-end costs, for one realization of random local traversal charges per instance. Separate arithmetic trials use grouped role types. [Receipt](check_flexible_cost.txt). The trials are finite tests of the comparisons, not a search for dyadic-free flexible graphs satisfying all the hypotheses.
