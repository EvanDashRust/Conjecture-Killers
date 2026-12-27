# All roots in an arbitrarily deep cubic neighborhood

Let P be the subdivided Petersen graph with ports w_i from petersen_incidence.md. For **every integer R≥0** there is a finite simple 2-connected dyadic-free graph with degrees two and three, all bivalents independent, having the following simultaneous properties.

* It contains P as an induced graph. Every site at distance at most R from P is cubic.
* Every two distinct sites in this ball satisfy the full cubic tests 1 and 2 from petersen_incidence.md. This includes the newly restored ports with all the cubic incidence requirements.
* Every turn centered in the ball satisfies test 3, including turns out of its outer layer.

Thus the roots and turn centers can range over a prescribed deep cubic region. The construction leaves additional bivalents outside. It makes no claim about all roots of the completed graph. Nor is the host 3-connected. In particular it is not an example of a one-defect minimum.

## Requests on a finite graph

Grow a disjoint binary tree from each w_i, with one child of w_i at depth one and two children at each depth one through R. Stop at depth H=R+1. At each terminal site of depth H reserve two outward incidences, called slots. We will attach separate binary trees at these slots. All choices of an outward direction below mean continuing to any descendant slot. Mark all sites so far, including P, and write M(i,j) for the simple path lengths in P between w_i and w_j.

A request specifies two disjoint arms from marked sites x,y to slots at **different terminal sites**, and asks to join their extensions by a fresh link to give x,y length D−h. Take h=1 for test 1 or h=0 for test 2. The arms may have length zero. With a the sum of the two arm lengths and b the length of *any* old simple path between their terminal sites, the requirement for a request is

                    b ≠ a+h,       b ≥ a+h−1.                    (1)

Extending the two arms into their assigned binary trees adds exactly the same amount to both sides of the comparisons. We arrange two choices with different first and last incidences whenever required. All requests are made before the links are installed.

**Two sites outside P.** If neither is an ancestor of the other, send each downward in either child direction, using different directions for the two requests. If y is a strict descendant of x, send y in either child direction. From x take the other child than the one toward y for one request. For the second go up one step and then into the sibling branch. If the parent is w_i, go there and take a shortest path inside P to some other port w_j, then down that tree. In the latter case the shortest choice suffices since every old terminal connection uses a route between these same ports. In all cases b≥a+dist(x,y), proving (1) since h=1 is only requested for nonedges. These arms also miss a common neighbor whenever one exists.

**One site in P.** Let x be in P and y be at depth r in the tree of w_i. Choose a path in P from x to another port w_j with length t, allowing t=0 if x=w_j, and continue down that tree. Send y downward. Condition (1) reduces to

           t+h−r not in M(i,j),       t+h−r ≤ min M(i,j)+1.      (2)

Indeed every old connection from one terminal to the other goes up to the root of each tree and uses one route between those roots. For every i,x,r and h, except for the adjacent pair x=w_i,r=1 when h=1, there are at least two different first incidences at x satisfying (2). A zero path in P uses the exterior incidence at its port. Choose different child directions at y. When r=1 and x neighbors w_i, there is also a choice avoiding w_i for each h, so include this request too. These are finite checks for 1≤r≤15, recorded also at r=16. For r≥16, t≤14 makes the left side negative, so the choices at 16 continue to apply. When x=w_i and r=2 the common neighbor lies on the unused upward path from y.

**Two sites in P.** Use the old witnesses from petersen_incidence.md. For test 2 at an adjacent port w_i and its neighbor v the previous internal witness supplies only one initial incidence at w_i. Use also the new h=1 request between v and the child of w_i avoiding w_i. Add the two edges through w_i to get a cycle of length D+1, and open it at w_i v to get a length D path starting out of w_i through its new child. The other end already had the required two choices.

**Turns.** For a turn with one or both ends outside P, the requests with h=1 and h=0 avoiding its center close through the turn to give D+1 and D'+2. All turns inside P already have such cycles. No new common neighbor or short adjacency among marked sites is created by the distant links.

## Installing the links

For each slot attach by one edge a binary tree with one terminal leaf for each request using the slot. A tree may be just one leaf, and otherwise all its nonleaf vertices have two children. Both slots at every terminal site were used by the requests to P. Route each arm to its own assigned leaf. The two leaves of a request lie in trees at different terminal sites. The graph built so far, of order N, is the old graph for the following price argument. Recalculate a after these extensions. Every corresponding old return price b extends by the same two segments, so (1) persists.

For K requests choose distinct powers D separated by factors of at least 32, the least exceeding 32(K+1)(N+1). A requested link is to have shortest length L=D−h−a. If adjacent bivalents were allowed one ordinary path of that length would suffice. To keep all bivalents independent use the following twelve-site graph, listed by unordered edge pairs.

~~~
0 1    0 5    1 6    2 7    2 11
3 6    3 8    4 7    4 9    5 10
5 11   6 8    7 9    8 10   9 10
~~~

Its internal cycle lengths are 3,6,7,10,11,12. Its passage lengths from 1 to 2 are 4,6,7,8. After one external edge at each of 1 and 2 the remaining bivalents are precisely 0,3,4,11 and are independent. Write L−1=5m+e with 0≤e≤4. Form a chain of m fresh copies with one joining edge between successive copies and one to each leaf of the request. Subdivide e different **internal** joining edges once. There are more than enough since L≥32. The shortest traversal costs 5m+1+e=L, the longest costs at most 9m+1+e ≤ 9L/5, and there is **no** traversal costing L+1. Choose shortest traversals for the requested witnesses. All new bivalents, including the leaves of the binary trees, are independent. All sites through depth H are now cubic.

## Every physical cycle

Without links a cycle lies in P, or locally within one twelve-site copy if that copy is included. Every other cycle visiting a link uses the entire chain once, since it has only two ends. A cycle using only one such link has length

                       D + (b−a−h) + e',

where e' is either zero or at least two. By (1) this is not D. It is strictly between D/2 and 2D by the link bounds, b<N and the choice of D. A cycle using several links has length greater than their largest assigned power D* since the sum of the other powers exceeds the total subtractions, which are at most K(N+1). Its length is at most

                       (9/5)(32/31)D* + N < 2D*.

Here the N term counts all old edges on the simple cycle. Thus no dyadic occurs anywhere.

Each attachment is on a cycle. One can also see this by first taking a shortest traverse of each new link, then observing that each extra edge of a twelve-site tile belongs to an internal cycle. For a binary branch edge above a terminal site there are requests from descendant slots to different rooted trees, by the one-site-in-P requests. Within a slot's attached binary tree each descendant leaf links outside that slot. These give alternative paths after deleting the branch edge. The graph is connected and bridgeless, hence 2-connected since a cut vertex of a bridgeless graph of this order would have degree at least four. Routes through new links cannot shorten any distance into the marked ball since their lengths exceed the order of the old graph. The new binary trees and link interiors are outside radius R.

## Replay

Run python -B check_petersen_incidence.py and python -B check_petersen_ball.py in the same directory. The latter verifies (2) by complete path enumeration, the twelve-site tile and the literal request system for R=0,1,2. The test stores long links by their exact integer prices and checks physical arm disjointness, old return bounds and leaf assignments. The all-radius construction and the cycle bounds are written proofs. The two receipts are check_petersen_incidence.txt and check_petersen_ball.txt.
