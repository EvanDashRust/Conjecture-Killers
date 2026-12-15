# A dyadic physical cycle in simple alternating triangle–pentagon incidence graphs

Let Q be a finite, nonempty, simple bipartite graph. Its S vertices have degree three and its U vertices degree five. Replace each S by a triangle and each U by a pentagon, with one original edge at each separate polygon vertex in any port order. Then the physical cubic graph contains a simple cycle of length a power of two at least four. This is unconditional for this family, without a leastness or connectivity hypothesis. Equivalently it excludes the entire simple-incidence short-circle case left unresolved by the [fourfold matching reduction](fourfold_triangle_matching.md).

On a simple incidence circuit with h triangles and h pentagons, let t count turns between nonconsecutive ports on a pentagon. For h>=2 the independent physical arc choices realize every integer in

    [4h+t, 8h-t].

There are exactly 2h single-edge seams. The h distinct triangles each offer one or two internal edges. The pentagons offer one or four at consecutive ports, and two or three at other ports. Starting with the triangle interval of width h, the subsequent increments of one or three preserve absence of integer gaps because h>=2. The regions are disjoint and visited just once, so the result is always a single vertex-simple cycle. If t=0 the interval contains a dyadic. If 0<=t<=4 and h is not a power of two, write s<h<2s for a power s. Then 4h+t<=8s<=8h-t by h<=2s-1 and h>=s+1. Thus a miss on a circuit with at most four nonconsecutive turns forces h to be a power of two, in particular even.

Take a simple path in Q that is maximal for extension at its final end among paths with all internal pentagon turns consecutive. Start with an edge. At an endpoint pentagon the incoming port has two consecutive neighbor ports and both lead to earlier, distinct triangles, other than its predecessor, by simplicity and maximality. Close the suffix from either triangle by that edge. All its pentagon turns are consecutive and the preceding interval gives the result.

At an endpoint triangle x its two neighbors other than its path predecessor are distinct earlier pentagons p,q, in that order. Close each suffix from p or q to x by its own edge. Both circuits have at most one bad turn, at their starting pentagon. Let h1>h2 be the triangle counts of these circuits. If neither gives a physical dyadic then both counts are powers of two at least two. Take the path segment from p to q, followed by qx and xp. Its only potentially bad turns are at p and q. It has h1-h2+1 triangles: the segment between the two pentagons has h1-h2 internal triangles and x is additional. This number is odd and at least three, so its physical interval contains a dyadic. All three circuits use distinct vertices on the indicated segment and each closing edge is off that segment.

The argument uses only freely selectable turns at S, a minimum of three distinct neighbors there, at least one extension at U, the full-good physical criterion, and the even-half-length obstruction on cycles with at most two bad turns. This formulation can be applied to other regions only after verifying the same physical criteria and distinct usable ports. It does not reduce arbitrary graphs to polygons.

### Why the matching countermodels do not contradict the result

The cubic hosts of orders 60, 90 and 120 in `pentagon_obstruction.py` have five distinct labels per pentagon and no physical four- or eight-cycle. In each host no nonempty collection of triangles has all its corners matched by disjoint single pentagon edges. Every one has an explicit physical 16-cycle; the new argument supplies a different mechanism for every order. The direct subset-and-maximum-matching check permits one omission in each of these three examples. `fourfold_physical_replay.py` verifies 29,260 individual simple lifts on the sampled one-hub hosts and gives an explicit 48-vertex physical countermodel to unconditionally lifting every two-hub donor square by the prescribed routes. These finite checks are separate from the written proof.

With parallel incidences, two adjacent pentagon sites belonging to the same triangle force a square. Three sites of one label include an adjacent pair. If a pentagon contains two doubled triangle labels, each occurring in nonadjacent positions, their four sites interleave; two disjoint unit arcs connect the two labels, producing a physical eight-cycle using both triangles. Under dyadic exclusion the doubled pairs therefore form a matching of tiles. In the incidence graph with doubled seams identified, each such triangle has two distinct pentagon neighbors. At its doubled pentagon any of the three remaining ports is adjacent to at least one of its two sockets. Thus a turn involving the doubled incidence can be chosen consecutive there. At a deficient endpoint triangle reached along its single seam, the other neighbor, when already on the path, gives a fully good suffix via this choice. An endpoint reached along its doubled seam has only its remaining single seam for closing. The simple-incidence proof does not use such a suffix twice.

Written graph proof. No new Lean kernel verification.

## All parallel incidences in the original cubic graph

In fact no simplicity assumption on the incidence quotient is required. Triangles and pentagons in the original graph are pairwise vertex-disjoint, each vertex has exactly one external seam, and every seam joins a triangle to a pentagon. No minimality, prescribed terminals or restrictions on cyclic orders are needed.

After the preceding local four/eight-cycle exclusions merge every doubled pair into one region F. Name the pentagon sockets 0,1,2,3,4 in order and the triangle corners 5,6,7, with internal joins 0–5 and 2–6. The three surviving pentagon sockets are 1,3,4, and 7 is the sole triangle socket. The exact simple path lengths between distinct surviving sockets are as follows, by exhaustive path enumeration on these eight named vertices (see the independent replay).

| Pair | Internal lengths |
|---|---|
| 1 and 3, or 1 and 4 | 2,3,5,6,7 |
| 3 and 4 | 1,4,5,6 |
| 1 and 7 | 3,4,6,7 |
| 3 and 7, or 4 and 7 | 3,4,5,6,7 |

Call the remaining unmerged triangles A and pentagons P. In the new quotient a loop at F would have been a third original incidence. A multiple edge involving A or P would have required an original doubled pair that had not been merged (or two outgoing triangle sockets in the same F). Parallel edges between distinct F nodes must be reciprocal, from the sole triangle socket of each to a pentagon socket of the other. These two regions supply physical passages from 3 through 7 with the common menu {3,4,6,7}. In particular the two three-edge passages with two seams make a physical eight-cycle. Hence the new quotient may be taken simple with degrees 3,5,4 at A,P,F. Every neighbor of P is A or F; each F has at most one P neighbor.

On a simple logical circuit let a,p count nodes A,P. Write b for F turns using two pentagon sockets and c for F turns using socket 7. Each used seam consumes one triangle-socket end and one pentagon-socket end, so a=p+b and the number of seams is 2a+c. Put h=a+c. In particular h>=2, since 2a+c is at least three on a simple circuit. Let t count diagonal turns at pure P, and j count turns of type 1 to 3 or 4 among the b turns. The physically attainable lengths include the entire interval

    [4h+t+j, 8h-t+2b+j].

The displayed endpoints follow by adding the local minima and maxima with the seams. Every A supplies an independent one-unit increment. At every F using socket 7 restrict to {3,4,6,7}, with the same endpoints; this is 3+{0,1}+{0,3}. This gives h>=2 independent unit increments at once. All remaining menus have successive gaps at most three. Adding them consecutively to an interval of width at least two leaves no integer gap. The disjoint-region embedding realizes every sum on a simple cycle.

Every circuit with t=0 succeeds since the upper endpoint minus twice the lower equals 2b-j>=0. For t=1 a miss forces b=0. Indeed if 2b-j>=3 the interval doubles. Otherwise b<=2 because j<=b. For b=1 or 2 the left endpoint is at most 4h+3 and the right is at least 8h+1. If h is a power use 8h, and otherwise the first dyadic strictly above 4h is at least 4h+4 and at most 8h. Thus a missing one-bad circuit has b=0 and h a power of two by the original one-turn bound.

Take a maximal simple path, only restricting the internal pure P turns to be consecutive. At a terminal P a permitted continuation hits an earlier free A or F, closing a fully good suffix. At a terminal F at least one of its nonpredecessor neighbors is free, since at most one is P. That suffix is fully good as well. At a terminal A the same reasoning applies if either nonpredecessor neighbor is free. The remaining two earlier neighbors p,q are pure P. Both missed suffixes have b=0 and h a power of two. In the middle circuit all F transits occur unchanged on the longer suffix, so b=j=0. Its h is h1-h2+1: in all three circuits h counts each visited A or F once and neither endpoint p,q contributes. The third circuit has t<=2 and odd h>=3; its displayed interval contains a dyadic. This completes the full alternating cubic theorem. In particular neither a matching of the pentagons' sockets nor an advance bound on the number of doubled incidences is required.
