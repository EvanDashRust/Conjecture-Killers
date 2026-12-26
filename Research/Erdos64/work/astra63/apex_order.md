# A temporary apex for three deficient vertices

**Finite computer-assisted classification.** Take a nonempty finite simple dyadic-free subcubic graph Q with exactly three bivalent vertices, called ports, and every other vertex cubic. If its order is at most 31 then up to isomorphism it is the triangle, one of the two seven-vertex graphs of [the old classification](spare.md), or the fifteen-vertex graph of [the extended calculation](extended_terminals.md). In each graph every pair of ports realizes every simple path length from its distance through order minus one. The order restriction is on Q. There is no prescribed attachment pattern in any larger graph.

## Structural reduction

Use the [subcubic two-defect minimum](cap_order.md) \(m=M_3\), at least 36 by the earlier computation. More generally suppose \(|Q|<m\). The graph is connected, since otherwise some component has at most one bivalent. It is 2-connected. At any cut vertex retain one off-component with at most one port and restore the cut vertex and its edges to that component. The retained cut vertex might be a leaf. In that case prune it and then prune its neighbor too if it becomes a leaf. At most two bivalents remain, and a nonempty graph survives since the off-component could not be a single vertex of Q. This contradicts m.

Add one fresh apex z joined to all three ports. The resulting cubic graph is **3-connected**. A separating set of size at most two containing z would disconnect Q after at most one deletion. A separating set avoiding z would leave an off-component C missing z and hence containing no original port. In Q retain C, its one or two boundary vertices and all edges touching C. All sites in C have degree three. Prune any boundary leaves. If both losses were at one vertex and it becomes a leaf, prune that vertex too. A nonempty graph remains since each original site of C had three distinct neighbors and the two possible boundary losses could not isolate a site. At most two bivalents remain, contradicting m again.

This permits an order search with **one marked vertex** instead of a prescribed terminal pair plus a third exception. No two-foot component or prior table of smaller three-port shapes is needed.

## Search

The [program](apex_order.cpp) takes the first and last lengths to search, and the order cap including the apex. Take a longest cycle of length L through z, where \(4\le L\le32\). The lower bound follows from 2-connectivity of Q, using a path of length at least two between two ports. Start with just this cycle, with z numbered zero. All partial graphs remain 2-connected, by adding chords or ears, including a three-armed tree as two successive ears. Vertices have degree two or three and a candidate foot must have degree two.

A chosen unsupplied site has a missing incidence in a genuine completion. It leads to an old site by a chord, or to a component outside the old graph. Such a component has at least three distinct old neighbors by 3-connectivity of the target. Inside it keep a minimal tree joining the inside ends of the chosen edge and two more edges at distinct feet. With the three feet attached this supplies a tripod with positive arm lengths.

For an ear of price p, disallow price one at an existing edge. For every simple old path of length j between the two feet, disallow p when

* the path contains z, including at an end, and \(p+j>L\), or
* the path avoids z and \(p+j\) is a power of two at least four.

A newly formed cycle uses the ear once and an old path. For a tripod a cycle through its center uses precisely two arms, so use the three pair tests. An individual price is at most \(L-1\), since between two feet there is an old path through z by 2-connectivity, using a two-fan when needed. The order cap K gives the additional bound \(p\le K+1-n\) for current order n. For two chosen pair prices A and B from the first foot, try every triple of positive lengths \(i,A-i,B-i\) with third price \(A+B-2i\) allowed. It inserts \(A+B-i-2\) new sites.

A depth-first traversal computes a full row of allowed prices from one foot to the other unsupplied sites. Already saturated vertices can be used internally. It stops a continuation only when there is no unvisited target with a surviving price. The pivot minimizes the number of possible moves. A truncated list only rules out a pivot that cannot improve the present minimum. A missing move at a necessary pivot closes the branch. At a completely supplied graph the program emits all adjacency masks. Such a graph cannot have a further connected cubic extension. The search need not discard complete graphs whose apex completion is only 2-connected.

## Faster price rows
The [second version](apex_fast.cpp) adds two stopping rules during the old-path traversal. Its five largest marked lengths at completed order 30 matched all counter fields of the plain calculation. At completed order 32 the full search uses this version, compiling with CHECK_ROWS to compare to a separate unshortened traversal at every computed row through marked length 11 and at row numbers 1 modulo 65,537 within each marked length thereafter. The comparison includes every other unsupplied target, and disagreement aborts.

Let the current endpoint be v and consider the graph induced by v with the still unused vertices. Track its sets of vertices of degrees zero, one and two, updating on removing v before the next step. A nonempty continuation uses no isolate and at most one unused vertex of degree one, as its last site. Thus the path must miss at least the number of isolates plus the positive part of the unused leaf count minus one. The mask for the current endpoint is updated **before** this test. If even the largest possible path length plus the maximum candidate price is at most L, a marked path cannot delete another price. The same holds on a still unmarked path if the apex is now isolated, or is a leaf without any remaining price at the apex itself. A leaf could only be the endpoint.

Once the marked tests are exhausted on this branch, the search needs only physical paths. It may omit the apex and stop after length P minus one, where P is the greatest dyadic at most the completed order cap minus one. Indeed the corresponding physical cycle omits the apex and must lie in a graph under the cap. The price list also rules out longer cycles implicitly, since each inserted ear costs its length minus one new vertices. At cap 32 one has P = 16. Both stopping rules preserve the exact per-pair masks.

## Results and reproduction

The [plain receipt](apex_order.txt) through completed order 30 has 27 marked cycle lengths, 12,402,454 search calls and 99,317,946 price rows. The [extended receipt](apex32.txt) through completed order 32 has 29 marked cycle lengths, 35,082,260 calls and 302,680,529 price rows. The nine completed histories have physical orders 3, 7 and 15. A [separate checker](check_apex_order.py) checks the counter identities and reconstructs the graphs. It verifies all physical cycle lengths, port paths and isomorphisms against the four stated templates. Its [first](check_apex_order.txt) and [second](check_apex32.txt) receipts count histories, with no claim of distinct numberings of abstract graphs. This check validates the output. Exhaustiveness rests on the reduction and search.

With Python assertions enabled and a C++20 compiler run

~~~sh
g++ -std=c++20 -O3 apex_order.cpp -o apex_order
./apex_order 4 30 30 > repeated.txt
diff -u apex_order.txt repeated.txt
python -B check_apex_order.py repeated.txt
g++ -std=c++20 -O3 -DCHECK_ROWS apex_fast.cpp -o apex_fast
./apex_fast 4 32 32 > repeated32.txt
diff -u apex32.txt repeated32.txt
python -B check_apex_order.py repeated32.txt
~~~

The test was run with Zig 0.14.1 as C++ driver. Independent fresh local builds reproduced all 36 plain output lines and 38 accelerated output lines. Both Python checker receipts also matched. A T row gives cap, L, calls, dead ends, chords, tripods, computed masks by starting site, complete histories, maximum depth and maximum stored order, then CLOSED. A G row gives L, completed order and the adjacency masks with apex at zero. The checker imports basic graph operations from [the local count](check_five_profiles.py). No Lean verification is claimed.
