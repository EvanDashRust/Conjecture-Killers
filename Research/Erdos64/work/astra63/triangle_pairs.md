# Contracting a matching among isolated triangle pieces

30 December 2026 UTC. A degree-preserving extension of [the six-type filtering argument](six_types.md). Here we use all types **except P**. In particular R2 is allowed in any number together with X and the two kinds of triangle contacts, including seams between T pieces.

## Statements

Use the physical assemblies of [the six-type table](six_types.md#1-physical-setting-and-conclusion), omitting P and adding T with edges 01,12,20 and ports 0,1,2. As there, seams are between distinct pieces with at most one per port, and b counts the unused ports, \(0\le b\le2\). Let H be the graph **just on T pieces** using their mutual seams. If there is a square or octagon there is nothing to prove in any of the following assertions. Otherwise H is simple. In this note a rich neighbor means R4, R5 or R6.

In a nonempty dyadic-free assembly of these types each of the following hypotheses gives a strictly smaller simple dyadic-free graph of minimum degree at least two with at most b bivalents, or minimum degree three for \(b=0\).

* Every component of H is a single vertex, a single edge or a path on four vertices.
* H has maximum degree two and each T site of H-degree two has **only rich neighbors outside H**. The neighbors of the endpoints of all paths are arbitrary. All odd and even cycles in H are allowed.
* Every component of H is an even path, an even cycle or a single vertex. At every non-T piece at most one seam joins a T site of H-degree two. Any non-T piece with such a seam has at least one unit of spare degree above three after losing one incidence per parallel pair, computed before subtracting missing ports.

These conclusions exclude the corresponding assemblies at the respective order minima \(N_3,N,N_2\). No restriction is imposed on the graph of non-T pieces other than those specified. We give a more flexible local test below.

## 1. The smaller graph

Choose any matching of H. In the quotient with one vertex per piece, contract the matching edges to form pairs. Each contracted pair has four sockets, two on each side. Its internal joining seam is still a real edge in the host, but is no longer used as a quotient edge. Call the new graph Q. There are no loops, since two seams between T pieces would give four in the host. An unpaired T represents a vertex of original degree three, a paired vertex has original degree four. Throughout these original degrees do not subtract the b missing sockets.

On a simple quotient circuit interpret one passage per vertex, counting the outgoing seam as well. A single T or a paired turn on the same side is called weak, with prices 2 and 3. A paired turn from one side to the other is called strong, with prices 4,5,6. Indeed the latter uses the real joining edge and either one- or two-edge arcs on both different triangles. No physical vertex is identified for the actual cycle lift.

Every parallel pair incident with a single or paired T gives a square or octagon. Two weak turns allow four. A weak turn against a strong one or two strong turns allow eight. Every non-T menu contains 5 or 6 against a weak turn, and a value from 2 through 4 against a strong one. The only remaining possible parallel pairs are the non-T doubles of [the six-type proof](six_types.md#2-the-only-dangerous-simple-cycles). Delete one arbitrary seam of each such pair. This costs at most two at X, at most one at R2 or R6 and none at R4 or R5. For R6 use the explicit sixteen-cycle from [the two-double exclusion](six_types.md#3-detours-left-available-in-the-host).

One can now remove more edges, retaining at least three incidences per site before subtracting its original share of missing ports. Thus a matched pair can sacrifice one seam, an unmatched T none. Use \(Q'\) for the simple surviving graph. It has order at most the number of original pieces. Its deficit below three is at most b, so a possible leaf can be pruned to leave the required degrees, as in [the comparison](six_types.md#5-the-comparison-closes).

## 2. Prices and a sufficient condition

The augmented menus at the non-T sites are those of [Vivian 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md), with their actual maxima. For a turn let g denote the maximum minus four. Every minimum is at most four, and all successive differences are at most three. We have
\[
        g=-1\text{ on weak turns},\quad g=2\text{ on strong turns},
        \qquad g\ge
           \begin{cases}
             1&\text{at R2},\\
             2&\text{at X},\\
             3&\text{at R4,R5,R6}.
           \end{cases}                                        \tag{1}
\]
At R2 only 24 and 35 have value one. If all turns of a dyadic cycle of length k in \(Q'\) are weak then its price can be \(2k\). In every other case it suffices that
\[
                              \sum g\ge0.                       \tag{2}
\]
In fact, if two or more weak turns or a strong turn occur, they provide an initial interval of width at least two. It absorbs all other turns by their gaps. The resulting interval contains \(4k\) by the minimum bound and (2).

Here is the detail when there is no strong turn and at most one weak one. With no weak turn the [six-type arithmetic](six_types.md#2-the-only-dangerous-simple-cycles) applies directly, since P is absent. With one weak turn seek total deviation one or two from four on the other sites. Each A or C menu in that proof offers \(1,2\) in deviations, and additionally either \(-2\) or \(-1\). Two can make zero or two, by taking one negative and its positive opposite or two positive units. With at least one such menu, use zero pairs, and leave a single or a pair to make one or two. All other menus offer zero. If there are no A or C menus, at least one of the remaining sites exists and each can give a positive deviation of one or two. The weak turn supplies the cancellation. All choices concern one actual simple visit per quotient vertex.

For a convenient incidence test call every turn other than a weak one an anchor. At each end of an anchor assign a nonnegative allowance, the two summing to at most g for that turn. It suffices that the number of weak turns between any consecutive anchors never exceeds the sum of their two facing allowances. For a cycle with just one anchor, use both of its ends. This implies (2) by addition. One can use the uniform allowances
\[
                  R2:\tfrac12,\quad X:1,\quad
                       R4,R5,R6:\tfrac32,\quad
                       \text{strong}:1.                         \tag{3}
\]
Individual physical turns can have higher allowances. Constraints only need to hold along realizable sequences, and any sufficient overestimate of possible sequences can be used.

## 3. Applying the condition

For the first assertion pair the two ends of each single H edge. On a four-site path pair the first two and the last two, and delete the central seam. It costs one at each matched pair. Now no two weak turns are consecutive. Thus (3) suffices.

For the second assertion match alternating edges on each path and even cycle, leaving an endpoint unmatched on an odd path. On an odd cycle leave one site unmatched and pair the others alternately. Do not delete any T seams here other than the matching contractions. The weak turns of a run in a projected cycle correspond to consecutive original T sites joined by uncontracted H edges. These sites are different, since they are in different quotient vertices. At a matched site having a weak turn, the other member of its pair is not visited. Every matched site has at most one incident H edge outside the matching. Thus a run of at least two consists of two sites, or three with the unmatched site of an odd cycle in the middle. No component has two adjacent unmatched sites.

Every matched end of such a run has degree two in H, and the seam at the outer side of its weak turn goes to a rich piece by hypothesis. This observation uses the physical endpoint of the unmatched edge rather than the other member of its contracted pair. A run of two therefore has one facing allowance \(3/2\) and the other at least \(1/2\). A run of three has \(3/2\) on both sides. A run of one always has sufficient payment. This proves the second assertion.

For the third assertion take a perfect matching of every nontrivial component of H, as above. Each uncontracted H edge now has two matched endpoints, each of H-degree two. After the contractions, the uncontracted edges on the pairs form paths and cycles. Orient each path in one direction and each cycle cyclically, assigning each edge to its head. No pair is charged twice. For an assigned edge consider the actual T site at its head. It has at most one seam leaving H, since it has two edges in H. Delete this exterior seam if present. The degree condition at the non-T end permits the loss, since at most one such seam ends there. The edge can no longer be used by two consecutive weak turns, since the actual head site has no remaining exterior incidence besides that edge. As in the first assertion (3) now suffices.

In each case \(Q'\) must be dyadic-free, proving the comparison. More generally one can mix the treatments in the same assembly. Use any matching, delete any set of additional seams within the degree budgets, then test the facing allowances. For example a nonmatching edge with two matched H-degree-two endpoints cannot be an unpaid weak pair if one has a rich exterior neighbor. If both exterior neighbors are X the same conclusion holds. Such edges need no deletion for their own payment.

The [finite arithmetic and matching controls](check_triangle_pairs.py) and [receipt](check_triangle_pairs.txt) test the local ingredients only. This reduction leaves arbitrary branching among T pieces and multiple unpayable two-site runs open.
