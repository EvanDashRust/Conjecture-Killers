# An adjacent pair at every five-socket site

30 December 2026 UTC. This is a choice lemma for the socket arguments. It applies also to parallel seams, and needs no length or minimality assumptions.

**Lemma.** Each site has five sockets in a cyclic order. Some sockets are paired across different sites, at most one pair per socket. One can mark two consecutive sockets at each site such that no external pair has both sockets marked. More strongly, if all sockets are paired the external edges can be oriented with indegree two or three everywhere and an adjacent incoming pair at every site.

For empty sockets, take two disjoint copies of the whole arrangement and pair each empty socket with the corresponding one of the other copy. It suffices to solve the full case and then restrict. In the full case a balanced orientation exists. For example, in each component pair up the odd-degree vertices by extra edges, orient an Euler tour consistently, and drop the extras. Only a vertex with two nonconsecutive incoming sockets can violate the desired property, since every three sockets include two consecutive ones. Call a violation a defect.

Fix a defect. We will reverse an **edge-simple trail**, whose vertices are allowed to recur. During this operation a site may borrow an edge at a socket which was outgoing in the initial orientation of this operation and has not yet been used. This reverses that edge and passes the request to its former head, which has just lost one incoming socket. The rules below give all choices in the local cyclic order, up to rotation and reflection.

1. At the starting defect with incoming 0 and 2 borrow 1. If a request later reaches this site, the loss is 0 or 2 and leaves an adjacent pair, so stop.
2. At any other site initially receiving a consecutive pair 1 and 2, on first losing 1 borrow 3. If it is visited again the loss must be 2. Borrow 4. The two successive resulting pairs are 23 and 34.
3. At any other defect initially receiving 0 and 2, on first losing 0 borrow 3. On the possible second visit the loss is 2, and one borrows 4. Again the resulting pairs are 23 and 34.
4. At a site initially receiving three, stop if the loss leaves an adjacent pair. Otherwise the remaining two are diagonal. If their common neighbor in the five-cycle was outgoing, borrow it. Any possible second loss then leaves an adjacent pair, so stop on that return. If their common neighbor was the edge just lost, the initial three were consecutive. Borrow either of the two available outgoing edges. On any further loss that does not permit stopping, borrow the other available edge. If a third loss occurs it leaves those two originally outgoing edges, which were adjacent, so stop.

For rule 4 in the final case the possible third loss necessarily removes the last of the three original incoming incidences. More generally, every loss uses a distinct originally incoming edge. Hence the specified borrows are always available and no edge is used twice. There must be a stop by finiteness. At that point every touched vertex has indegree two or three with an adjacent incoming pair, and the rest are unchanged. Repeating eliminates all defects. The lemma follows by selecting an adjacent pair of incoming sockets at every site.

## A signed application

In the [pentagon certificate](pentagon_supplies.md), suppose each T has at most one P incidence. Call P sites with at least three direct P contacts high, and suppose the graph induced on the high sites by direct seams has maximum degree one. No bound is imposed on the number of high neighbors reached via an intermediate nonhigh pentagon.

We can always realize conditions 1 and 2 of that certificate, retaining the matching of high–high seams. Thus, in the absence of physical dyadics, **every dyadic of the smaller cubic graph is entirely on P sites**. This statement only localizes a remaining case.

At the high sites make a pairing of sockets for each direct high–high seam and for each chain of two direct seams with both ends high and middle nonhigh. The latter uses both direct contacts of its middle P. Endpoints are distinct by the absence of parallel P seams. Pairings are disjoint. At a high P call a socket deletable if it faces a nonhigh P. There are at least two deletable sockets there, with at most one other direct socket.

Use the lemma to mark adjacent pairs, to be the positive contacts at the high sites. There must be a deletable socket immediately beside the marked pair on one of its two sides, or we can arrange this without creating any double mark. To see it, write the marked pair as 12. If neither 0 nor 3 is deletable, at least one of them goes to T. Suppose by reflection that 3 does. Move the marked pair to 23. At least one of 1 and 4 is deletable, since at least two of 1,2,4 are. This move introduces no double mark since 3 faces T.

At each high site omit one such deletable seam adjacent to the outside of the marked pair. The marked pair now occupies one end of the two-vertex replacement. Give the other end negative signs. Omit all nonhigh–nonhigh direct seams. Complete the signs at the nonhigh sites as in the certificate. A nonhigh with two retained direct seams has at most one high end marked by the lemma, so this completion works. A direct high–high seam also has at most one positive end. The first two conditions follow. A cycle with exactly one T would require two P incidences at it. Thus all cycles using T lift at twice their logical price.

If the graph of the original pairings on high sites is a forest, condition 3 follows too. The stronger independent-high theorem in the certificate uses different choices to allow arbitrary cycles of two-step connections. The present application alone gives no forest guarantee for mixed direct and two-step connections.

[Independent local test](check_five_socket_orientation.py) and [receipt](check_five_socket_orientation.txt) include repeated visits during the reversals. The lemma is a written proof.
