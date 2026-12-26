# A temporary apex for three deficient vertices

**Finite computer-assisted classification.** Take a nonempty finite simple dyadic-free subcubic graph Q with exactly three bivalent vertices, called ports, and every other vertex cubic. If its order is at most 29 then up to isomorphism it is the triangle, one of the two seven-vertex graphs of [the old classification](spare.md), or the fifteen-vertex graph of [the extended calculation](extended_terminals.md). In each graph every pair of ports realizes every simple path length from its distance through order minus one. The order restriction is on Q. There is no prescribed attachment pattern in any larger graph.

## Structural reduction

Use the [subcubic two-defect minimum](cap_order.md) \(m=M_3\), at least 36 by the earlier computation. More generally suppose \(|Q|<m\). The graph is connected, since otherwise some component has at most one bivalent. It is 2-connected. At any cut vertex retain one off-component with at most one port and restore the cut vertex and its edges to that component. The retained cut vertex might be a leaf. In that case prune it and then prune its neighbor too if it becomes a leaf. At most two bivalents remain, and a nonempty graph survives since the off-component could not be a single vertex of Q. This contradicts m.

Add one fresh apex z joined to all three ports. The resulting cubic graph is **3-connected**. A separating set of size at most two containing z would disconnect Q after at most one deletion. A separating set avoiding z would leave an off-component C missing z and hence containing no original port. In Q retain C, its one or two boundary vertices and all edges touching C. All sites in C have degree three. Prune any boundary leaves. If both losses were at one vertex and it becomes a leaf, prune that vertex too. A nonempty graph remains since each original site of C had three distinct neighbors and the two possible boundary losses could not isolate a site. At most two bivalents remain, contradicting m again.

This permits an order search with **one marked vertex** instead of a prescribed terminal pair plus a third exception. No two-foot component or prior table of smaller three-port shapes is needed.

## Search

The [program](apex_order.cpp) takes the first and last lengths to search, and the order cap including the apex. Take a longest cycle of length L through z, where \(4\le L\le30\). The lower bound follows from 2-connectivity of Q, using a path of length at least two between two ports. Start with just this cycle, with z numbered zero. All partial graphs remain 2-connected, by adding chords or ears, including a three-armed tree as two successive ears. Vertices have degree two or three and a candidate foot must have degree two.

A chosen unsupplied site has a missing incidence in a genuine completion. It leads to an old site by a chord, or to a component outside the old graph. Such a component has at least three distinct old neighbors by 3-connectivity of the target. Inside it keep a minimal tree joining the inside ends of the chosen edge and two more edges at distinct feet. With the three feet attached this supplies a tripod with positive arm lengths.

For an ear of price p, disallow price one at an existing edge. For every simple old path of length j between the two feet, disallow p when

* the path contains z, including at an end, and \(p+j>L\), or
* the path avoids z and \(p+j\) is a power of two at least four.

A newly formed cycle uses the ear once and an old path. For a tripod a cycle through its center uses precisely two arms, so use the three pair tests. An individual price is at most \(L-1\), since between two feet there is an old path through z by 2-connectivity, using a two-fan when needed. The order cap K gives the additional bound \(p\le K+1-n\) for current order n. For two chosen pair prices A and B from the first foot, try every triple of positive lengths \(i,A-i,B-i\) with third price \(A+B-2i\) allowed. It inserts \(A+B-i-2\) new sites.

A depth-first traversal computes a full row of allowed prices from one foot to the other unsupplied sites. Already saturated vertices can be used internally. It stops a continuation only when there is no unvisited target with a surviving price. The pivot minimizes the number of possible moves. A truncated list only rules out a pivot that cannot improve the present minimum. A missing move at a necessary pivot closes the branch. At a completely supplied graph the program emits all adjacency masks. Such a graph cannot have a further connected cubic extension. The search need not discard complete graphs whose apex completion is only 2-connected.

## Results and reproduction

The [receipt](apex_order.txt) has 27 marked cycle lengths, 12,402,454 search calls and 99,317,946 price rows. The nine completed histories have physical orders 3, 7 and 15. A [separate checker](check_apex_order.py) checks the counter identities and reconstructs the graphs. It verifies all physical cycle lengths, port paths and isomorphisms against the four stated templates. Its [receipt](check_apex_order.txt) counts histories, not distinct numberings of abstract graphs. This check validates the output. Exhaustiveness rests on the reduction and search.

With Python assertions enabled and a C++20 compiler run

~~~sh
g++ -std=c++20 -O3 apex_order.cpp -o apex_order
./apex_order 4 30 30 > repeated.txt
diff -u apex_order.txt repeated.txt
python -B check_apex_order.py repeated.txt
~~~

The test was run with Zig 0.14.1 as C++ driver. A fresh build and execution agreed on all 36 lines including the nine graph rows. The Python checker gave the same results on replay. A T row gives cap, L, calls, dead ends, chords, tripods, computed masks by starting site, complete histories, maximum depth and maximum stored order, then CLOSED. A G row gives L, completed order and the adjacency masks with apex at zero. The checker imports basic graph operations from [the local count](check_five_profiles.py). No Lean verification is claimed.
