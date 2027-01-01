# Long links on arbitrary pentagon sockets, including odd rings and holes

1 January 2027 UTC. These finite results complement [diagonal chains](../astra63/diagonal_chains.md), [nonisolated chains](../astra63/nonisolated_chains.md) and [mixed chains](../astra63/mixed_chains.md). We allow any order of the long sockets on a pentagon. We charge the **number and parity of holes**. The earlier results allow additional short or direct connections under their stated conditions. Here there is no graph-order or degree assumption on the ambient simple graph.

## 1. The configurations

Take \(p>0\) disjoint pentagons. Their individual vertices are the sockets. Use one or more of the following provisions on disjoint sets of sockets, leaving X sockets unused.

* A pair of sockets has real simple connecting paths of all three lengths 5, 6 and 7. They may overlap within the pair.
* A cyclic list of at least three distinct sockets has a separate triangle at each socket, with a seam edge from the socket to the triangle. Successive triangles are joined by a seam, also across the closing gap, with all three incident seams of each triangle using different corners.

All specified supports are private off the pentagons and avoid all pentagons except at their sockets. Extra edges do not matter. If there is no simple dyadic cycle then
\[
                         \boxed{1034X>259p+2475 .}                 \tag{1}
\]
In particular \(X\le p/4\) suffices for a dyadic. The provision by disjoint pairs alone has a stronger test in §2.

In a cubic graph with a spanning triangle–pentagon factor, suppose each pentagon corner is joined to a triangle and every triangle has exactly one pentagon contact. The triangle graph is 2-regular and its components give the cyclic lists, so \(X=0\) is impossible. This holds with arbitrarily many odd components and with repetitions of a pentagon name on a list. More generally one may keep all cycle components on triangles with exactly one pentagon contact, then use disjoint pairs supplied by any unused adjacent triangles with a pentagon socket each. Ignore all other seams and test (1).

## 2. A stronger test for pairs

For a collection of disjoint pairs with these prices let \(b_i\) be the number of free sockets on the ith pentagon, \(b=\sum b_i\), and o the number of odd \(b_i\). Form a graph J on the p pentagons with one edge per pair. Under dyadic avoidance this graph is simple. A loop closes with a pentagon arc to length eight, since adjacent sockets admit the one-edge arc and diagonal sockets the two-edge arc. Two parallel pairs can use both pentagons independently and make sixteen.

Indeed any circuit visiting j different pentagons, allowing two in the parallel case, supplies
\[
                                 [7j,10j] .                       \tag{2}
\]
If f turns are diagonal the true interval is \([6j+f,11j-f]\). The pairs give \([5j,7j]\), with width at least two, absorbing even the three-edge gap between the two adjacent arc choices. Each visited pentagon uses just one arc. Thus J itself avoids dyadics and every circuit length j is strictly less than four fifths of its next power D. Otherwise (2) contains \(8D\).

Let c count components of J including isolates. Its rank and capacity are
\[
             r=3p/2-b/2+c,\qquad
             M=\sum_v\lfloor d_J(v)/2\rfloor=2p-(b-o)/2 .
\]
By [upper window §1](../astra63/upper_window.md#1-finite-inequality-and-strict-endpoint), \(5r<3M\) when the rank is positive. It follows that
\[
                             2b+3o>3p+10c .                        \tag{3}
\]
For rank zero the same strict inequality holds if \(M>0\). If \(M=0\), each \(b_i\ge4\). We will use (3) only under a bound \(b<4p\) which rules out this case.

For example every perfect assignment of these pairs gives a physical dyadic, regardless of how many other possible paths were ignored. Even \(b\le3p/5+2c\) suffices except when \(M=0\), by \(o\le b\). One can always use \(b\le3p/5\) without exceptions.

## 3. Restrictions on odd cyclic lists

Every two consecutive triangles of a list give the required pair of prices 5,6,7 between their sockets by choosing their two triangle arcs. Disjoint consecutive pairs use disjoint triangles. The list of r triangles itself supplies \([2r,3r]\). Consequently an odd list under dyadic avoidance has length five or at least nine. In particular consecutive sockets never belong to the same pentagon by §2.

On an odd list of length at least nine, at least three different pentagon names occur by oddness. In fact at least **five** occur. Consider its closed cyclic word of pentagon names. Two disjoint steps cannot use the same unordered name pair by the parallel test in §2. Thus each unordered pair is used once, twice in an immediate reversal, or never. There is no triple use since on a cycle of length at least five three different edges cannot pairwise meet. The simple graph of singly used pairs is even and has an odd number of edges, hence has at least three. With at most four names the length is therefore at most \(2\binom42-3=9\). At equality the singles form a triangle and every other pair is used twice. An immediate reversal must be an excursion from a site of that triangle. To see this, the doubled steps come in disjoint consecutive pairs of steps. Erasing the excursions leaves the cyclic sequence of single steps with unchanged junction names. Thus the fourth name occurs three times, as the inserted middle sites of the three excursions at the other three names. Their cyclic gaps are three. This is impossible since two equal names three steps apart give a passage through four triangles back to one pentagon. It supplies every length from 9 to 13 before the pentagon turn and hence sixteen for either socket relation, using a three- or four-edge arc.

On a list of length five all five names must be different. A repeated name at distance two gives three triangles on one route, supplying 7 through 10, and four on the other, supplying 9 through 13. If the pentagon sockets are adjacent close the short route with a unit to eight. Otherwise close the other route with a three-edge arc to sixteen. In these tests interior triangles are used as triangles only. Their unused seams do not visit any further pentagon.

## 4. Charging the five-lists by a second quotient

Write a for the number of five-lists. Take the simple bipartite incidence graph I between these lists and the p pentagons, including isolated vertices. A cycle with j lists and j pentagons has \(j\ge2\). In each visited list use a route through either two or five triangles for consecutive positions, or through either three or four for nonconsecutive ones. For fixed choices with x triangle visits in total and f diagonal pentagon turns, the available prices are exactly, on these routes,
\[
                          [2j+2x+f,\ 5j+3x-f].
\]
The independent triangle choices have width \(x\ge2j\), so every integer is present. Starting with all shorter routes and changing the lists one at a time, the lower endpoint jumps by at most six, and the current width \(3j+x-2f\) is at least six. The intervals overlap. The initial x is at most \(3j\) and the last x at least \(4j\), so all prices in \([9j,16j]\) occur. Only one path in any one list and only one turn on any visited pentagon are used. In particular I has no dyadic. For a cycle of order \(2j\) in I with next power D, we have \(16j>4D\), so \(9j>4D\). Thus
\[
                               8D/9<2j<D .
\]

Let r be the cycle rank of I. If \(r>0\), [rounded slack](../astra63/dyadic_slack_rank.md#1-a-necessary-score-near-powers-of-two) supplies edge-disjoint simple circuits with summed slack at least r. Remove all leaves and isolates iteratively. This preserves r and the circuits. Let k count surviving list vertices and \(c'\) the number of remaining components. The total number of list visits is at most
\[
        \sum_{\text{lists}}\lfloor d(v)/2\rfloor
                   \le k+\frac12\sum_{\text{all sites}}(d(v)-2)
                   = k+r-c' .
\]
Here every term in the degree sum is nonnegative. The total length is twice the number of list visits. Each slack \(D-2j\) is strictly below \(2j/8\), so \(r<(k+r-c')/4\). In particular \(r\le a/3\), also when \(r=0\). The original rank is \(4a-p+\kappa(I)\), which proves
\[
                                  a\le3p/11 .                     \tag{4}
\]

## 5. Concentrating unused sockets

On each even list match consecutive pairs around the list. On any odd list every one socket can serve as the unmatched one. Count the X original holes as singleton choices of their pentagon names. Each odd list is another choice, with at least five possible names by §3. Pair these objects maximally whenever they share a possible name. For each pair realize that name on both sides, using disjoint consecutive pairs on the rest of each odd list. This is a choice on original sockets, never an identification of different vertices. Among the remaining unpaired objects the possible name sets are disjoint. If u remain then \(5u-4X\le p\). Realize any permitted name for each. In (3) we have \(o\le u\), since the matched objects gave even contributions at a common pentagon.

The number b of remaining holes counting X and one per odd list satisfies
\[
             b\le X+a+(5p-X-5a)/9=(5p+8X+4a)/9 .
\]
If (1) fails then \(X\le(259p+2475)/1034\). Using \(X\le5p\) and \(a\le3p/11\) gives \(b<4p\) for \(p\ge2\) under the first bound, and for \(p=1\) the integer \(X\le2\) gives the same. Thus (3) applies. Inserting (4) now gives
\[
       3p+10\le 3p+10c<2b+3o
          \le (967/495)p+(188/45)X.
\]
This is (1), a contradiction. There is no assertion that an arbitrary cubic counterexample admits the indicated family. No lower bound at a prescribed order was used.

## 6. A mixture of short and long pairs

Now allow a complete pairing of the pentagon sockets by short links with prices \(3,4\) and long links with prices \(5,6,7\), with the same privacy. Suppose that on each simple circuit of the pentagon multigraph the number f of diagonal turns is at most three times its number a of long links. Include parallel digons and loops in this numerical hypothesis. Then there is a physical dyadic. In particular the condition holds if on each pentagon the short sockets number at most two and are adjacent when there are two. Indeed every diagonal turn then uses at least one long incidence and \(f\le2a\).

For a circuit with \(j\ge2\) the actual prices fill
\[
                        [4j+2a+f,\ 8j+3a-f] .
\]
The links give consecutive increments through \(j+a\ge2\), enough for all pentagon gaps. This includes \([7j,8j]\) under the hypothesis. A short loop must have an adjacent turn by the condition on f and then supplies four. A long loop supplies eight. A digon supplies sixteen. Thus the quotient under denial is a simple 5-regular graph, and it too avoids dyadics.

Its capacity is twice its order and its rank exceeds three quarters of that capacity. By [rounded slack](../astra63/dyadic_slack_rank.md#1-a-necessary-score-near-powers-of-two), some cycle of length j and next power D has \(D-j>3j/4\), so \(j<4D/7\). Also \(j>D/2\). Hence \(4D\in[7j,8j]\), a contradiction. A degree test at each short socket is only a sufficient way to get the summed condition. The proof does not require the cycles in the packing to lift simultaneously.

[Checks](check_mixed_ports.py) and [receipt](check_mixed_ports.txt) cover the rank threshold arithmetic, possible repetitions on short odd lists, and 12,432 literal cycle lengths on rings built with both sorts of pentagon turn and both sorts of five-list transit. They also check the numerical split bounds used by [narrow bands](narrow_bands.md).
