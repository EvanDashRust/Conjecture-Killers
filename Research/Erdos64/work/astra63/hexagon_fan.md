# Two levels of alternating exits through hexagons

**Theorem.** Suppose a nonempty finite graph contains vertex-disjoint hexagons and extra edges joining their sockets so that every socket is used exactly once, all extra edges run between different hexagons, and no two of them run between the same pair. Then there is a simple cycle whose length is a power of two. There is **no bipartiteness assumption**. The simplicity assumption is on the quotient of these pieces. No minimality is required.

A [separate estimate](hexagon_fan.md#bipartite-regions-with-missing-incidences) below handles missing sockets and allows parallel connections in the bipartite case. Throughout take only the indicated subgraph. A socket is a vertex of a hexagon and the extra edges are seams. Let Q be the graph on the hexagons with these seams for edges. At a site of Q the distance of a turn means the shorter distance in the hexagon between its two sockets.

## Prices, signs and the two kinds of circuits

A simple circuit in Q with h sites, a turns of distance two and b of distance three, gives physical cycles of lengths
\[
                 2h+a+2b+2i+4j,\qquad
                0\le i\le a,\quad 0\le j\le h-a-b.              \tag{1}
\]
The three price lists, including one seam, are \(2,6\), \(3,5\), and \(4\). Turns at distinct sites are independent. In particular all choices for a given circuit have parity a modulo two. Color the sockets of each hexagon alternately with bits, using either starting bit. Give each seam the bit one plus the sum of the bits of its ends, modulo two. The circuit parity is the sum of its seam bits, since the arc lengths have parity given by the two socket colors. Thus the symmetric difference of two odd circuits has even sign. We will only use this for a resulting **single** simple circuit.

Require the turns of a simple path in Q to alternate distances one and two, starting with either. A path with just one edge may prescribe either next turn. Assume no dyadic cycle exists.

* **One return.** In a closed circuit with all turns except one alternating 1 and 2, the parity must be odd if \(h\ge3\). Otherwise (1) gives a power.
* **Two returns.** Consider a circuit consisting of a path of gap g edges, \(g\ge1\), and a return via a branching site, with one arm of the return having one or two edges, and likewise the other. The interior \(g-1\) turns of the first path alternate 1 and 2. The branching turn has distance two. On each arm of length two allow either one or two at its middle. At the two join sites allow any turns. If the parity is even and k arms have length two, the only possible gaps are

| k | g |
|---:|---|
| 0 | 1,4,10 |
| 1 | 3,9 |
| 2 | 2,8 |

Indeed \(h=g+2+k\). For clarity, when \(a\ge1\) and a is even the interval of even prices is filled from \(L=2h+a+2b\) through \(U=6h-a-2b\). In either test \(2a+4b\le h+10\) by counting the alternating part and charging an arbitrary turn at most four. In the second test the sharper calculation is
\[
     2a+4b\le g+2+2k+8=h+8+k .
\]
Therefore \(U-2L=2h-3(a+2b)\ge(h-30)/2\), which suffices from 30 on. The one-return case at those lengths also has \(a\ge1\). For smaller h substitute the counts directly into (1). In the one-return test there are no even misses. In the two-return test the only possible h are 3, 6 and 12, with h equal to 3 possible only when \(k=0\). The [integer check](check_hexagon_fan.py) tests the actual lists including \(a=0\).

## A longest path and its penultimate site

Take a longest simple path obeying the alternating rule, optimizing also over both initial phases. It has at least two edges by full sockets and simple Q. Remove its last site, leaving a path ending at v and remembering the phase for the next turn. At v there are two possible exits, at the prescribed distance from its incoming socket. The two exits are distance two from **each other**, for either prescription. At least one leads to a new site by the removed edge. For every new site so reached, both of its prescribed exits must go back to the old path by maximality. Neither can return to v, by simplicity of Q. Within either branch they have two distinct destinations. Call the destinations on the old path landings, indexed by their positions along it.

Every return, direct at v or via a new site, completes an odd circuit by the one-return test. For two returns with distinct landings, remove their common final portion of the old path in taking the symmetric difference. If they are in the same branch remove also their common edge out of v. We are left with one simple circuit through the two landings. Its parity is even and it satisfies the two-return test. The branching site is the new site for two landings on the same branch, and v otherwise. The remaining sites of the old path between the landings have their original turns. This argument uses the seam bits before any actual arcs are chosen.

If one of the exits at v returns directly, both landings via the other exit differ from the direct landing by multiples of three. Indeed distinct landings use the row \(k=1\), and equality costs zero. But the two via the new site differ by 1, 4 or 10, impossible.

Otherwise we have two pairs of landings, one pair via each new site. The sites are different by simplicity of Q. Within each pair the gap is in \(\{1,4,10\}\). Across the pairs every distance belongs to \(\{0,2,8\}\), using the row \(k=2\) at different landings. Put the first pair at 0 and r by translating and reflecting. With \(A=\{0,\pm2,\pm8\}\), both sites of the second pair must be in \(A\cap(r+A)\). For \(r=1\) this is empty, for \(r=4\) it contains just 2, and for \(r=10\) it is \(\{2,8\}\) with gap six. None works. This proves the theorem.

There is no need to compute a globally longest path. Start with one directed edge and a phase. Extend through a new site whenever one can do so leaving at least one further fresh exit. The initial edge has that option of a fresh exit, and when extension stops the same analysis of the two levels applies to the current path. Each tested return and eligible pair of returns has an explicit arc-sum list (1), so one can extract a physical witness.

Only the simple *quotient* circuits just specified are lifted, using one arc of each physical hexagon. Returns need not use preassigned arcs even when they use earlier path seams.

## Bipartite regions with missing incidences

Suppose instead that the retained physical graph is bipartite, with at most one seam per socket, now allowing empty sockets and parallel connections between hexagons. If it avoids dyadics and has q hexagons with B empty sockets then
\[
                                  6q\le24B .
\]
In a bipartite subcubic graph with a hexagon factor, take all remaining edges. A chord inside a hexagon would already give a square. Thus the result applies with B exactly the deficit from degree three.

Every circuit has even sign. For two parallel seams the only turn combination missing a power is a distance one at one end and a distance three at the other, by (1) at two sites. There cannot be three seams to the same neighbor since their three pairs at a site would all have odd distance. For every parallel pair forbid the distance-one turn on its side of the pair.

Use directed states given by an oriented seam and a prescription one or two for the next turn. On turning, follow the prescription, avoiding forbidden pairs, and change to the other prescription. Reverse a state by reversing the seam and interchanging the prescriptions. These transitions are reversible. The directed state graph is acyclic. Indeed a directed cycle repeated indefinitely would give a first repeated Q site. At length at least three this contradicts the one-return test. At length two the prescribed intermediate turn must be the forbidden one, since a distance-three turn cannot be prescribed.

Select the later of each state and its reverse in a topological order. This selects two states per seam. As in the [period-three proof](periodic_pentagons.md#three-edge-paths-and-their-directions), selected arriving states cannot lead to one another's reverses. At prescription two the conflict graph on all sockets is two triangles, giving at most two arrivals. At prescription one it is the six-cycle minus forbidden pairs. These pairs are disjoint because there are no triples. Unless exactly two opposite edges were forbidden the remaining graph has a perfect matching, giving at most three arrivals. In that exceptional case two three-site paths give at most four. Missing sockets may simply be ignored for these upper bounds.

If u sites are exceptional, the total number of parallel pairs is at least \(2u\), because each has a unique distance-one end. The pairs use four sockets apiece and are disjoint in sockets. Hence \(2u\le 6q/4\). Counting arrivals gives \(6q-B\le5q+u\), proving the bound.

The first theorem requires a simple quotient and the second requires bipartiteness. Neither guarantees a hexagon factor at a least graph. These arguments do not infer a dyadic by projecting a nonsimple circuit from a covering graph.

## Verification

[HexagonFan.lean](HexagonFan.lean) proves that when a is positive even, under the bound on twice a plus four times b a miss forces h to be 3, 6 or 12 and violates the one-return upper bound. It also checks the two landing obstructions and the last incidence inequality. [Pinned receipt](hexagon_fan_lean.txt) on 4.34.1. It passed on 4.33.1 and 4.36.0 as well. The geometric inputs remain written.

The [physical checker](check_hexagon_fan.py) tests the two initial phases on 2,000 deterministic circulant fixtures with varied socket assignments. It extracts each chosen cycle and checks every physical edge, length and vertex distinctness, with 509 of the 4,000 runs using two returns. [Receipt](check_hexagon_fan.txt). No host-order bound is inferred from these checks.

~~~sh
lean HexagonFan.lean
python -B check_hexagon_fan.py
~~~
