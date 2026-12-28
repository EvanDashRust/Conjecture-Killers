# One missing integer can obstruct every positive-excess replacement

This is a countermodel to a **menu-only** implication, and to allowing interior degree losses in a physical version. It does not give a full body. Both terminals of each displayed graph are bivalent and the graphs are simple, 2-connected and dyadic-free. There are many additional bivalents. All graph lengths count edges.

Fix a power of two \(K\ge16\). Put
\[
 \begin{split}
 L&=[28K,40K]\ \cup\ [40K+2,58K],\\
 E&=[4K-1,6K-3]\ \cup\ \{24K-3,48K\}\ \cup\ [126K,176K].
 \end{split}
\]
Use all integer points. The slot A offers \(2+L\) and its return offers E. Thus L has just **one missing integer** in its entire hull. Its maximum is more than twice its minimum by \(2K\), but \(2+L\) fails even the unit-surplus test. E also has a large detour, and every ratio of successive positive prices in E is less than five. Both have a unit step and both meet every dyadic-complement test of bounded additive shift as K increases.

## Actual compatibility and full obstruction

The four parts of E give the following sums with \(2+L\). The last two rows display containing intervals.
\[
\begin{array}{c|l}
[4K-1,6K-3]&[32K+1,64K-1]\\
24K-3&[52K-1,82K-1]\setminus\{64K\}\\
48K&[76K+2,106K+2]\\
[126K,176K]&[154K+2,234K+2].
\end{array}
\]
All avoid powers. The missing price \(40K+1\) in L is essential.

Nevertheless **no** full interval \([a,2a+1]\) of positive prices can be used on the slot against this return. There is no restriction here on the interval's position or on a replacement's size. If the sum with the low portion of E avoids dyadics, its lower band power D satisfies
\[
                        D-4K+2\le a\le D-3K .
\]
In particular \(D\ge4K\). Exhaust the powers as follows.

* At \(D=4K\) we have \(a\le K\), so \(128K-a\) belongs to the high portion of E.
* At \(D=8K\), add \(24K-3\). The sum covers \(32K\).
* At \(D=16K\), add \(48K\). The sum covers \(64K\).
* At \(D\ge32K\), add \(24K-3\). The sum covers \(2D\).

A bare-unit replacement also fails because \(1+E\) contains \(4K\). In particular abandoning the requirement of menu containment does not help here. No choice of two-terminal construction with a private interval of positive excess can work if this exterior is kept.

## All ring tests, apart from the distinguished mixed closing

For any nonnegative integers p,q with \(p+q\ge1\) use p independent copies of L and q copies of E. For every integer \(0\le t\le\max(2K,p+q+1)\) the sum
\[
                             pL+qE+t
\]
contains a dyadic **except exactly at** \((p,q,t)=(1,1,2)\). Here pL is the p-fold sumset. This includes all repeated single-letter ring tests at every multiplicity, and both cheaper interface costs 0 and 1 on the distinguished mixed pair.

* The singleton L hits \(32K\) throughout its shift range. For \(p\ge2\), \(pL=[28pK,58pK]\) by overlapping translates, already seen for \(p=2\). Its excess \(2pK\) dominates the required shifts.
* For q copies of E alone, at \(q=1,2\) use just the high intervals to hit \(128qK\). At \(q=3\) use the low intervals to hit \(16K\). For \(q\ge4\) let b be the largest power of two at most q. Take \(3b/4\) high intervals and use low ones for the rest. Their summed lower end, with the stated shifts, is below \(128bK\) since \(q<2b\) and \(126(3b/4)+4(2b)<103b\). The high terms alone reach \(132bK\). All intermediate prices are present.
* With \(p\ge2,\ q\ge1\), vary the q terms between the low interval and the single \(24K-3\). Successive translates overlap by the width \(30pK\) of pL. This produces an interval of excess \(2pK+(16K-1)q\) before translation.
* With \(p=1,\ q\ge2\), reserve one low interval to fill the single hole of L. Vary the other q−1 terms in the same way. The resulting interval has endpoints \(28K+(4K-1)q\) and \(58K+(6K-3)+(q-1)(24K-3)\), of excess \((16K-1)q-16K\). Again this suffices.
* At \(p=q=1\) use the low interval. Before shifting it gives \([32K-1,64K-3]\), hitting \(32K\) for \(t=0,1\) and \(64K\) for every indicated \(t\ge3\). At two use the avoidance table.

## Literal realization

Write \(C(m,w)\) for a path of length m with a fresh vertex adjacent to both ends of each of edges \(2,4,\ldots,2w\) in path order, where \(2w\le m-1\). Every transit has length in \([m,m+w]\), and all are realized. Each internal cycle is a triangle. In disjoint parallel chains between the same poles, any other simple cycle uses exactly two chains. Joining two 2-terminal networks in parallel makes a 2-connected graph provided every vertex is on a terminal path. Indeed after one deletion every nonempty portion still reaches at least one surviving pole; the intact opposite network connects the poles if both remain.

Realize L by two such alternatives between its terminals:
\[
             C(28K,12K),\qquad C(40K+2,18K-2).
\]
All nontriangle cycles have lengths between \(68K+2\) and \(98K\). This graph has \(98K\) vertices, \(38K+4\) of them bivalent.

Realize E by one alternative \(C(4K-1,2K-2)\) and another consisting of two unit leads surrounding three parallel chains between two new interior poles:
\[
            C(24K-5,0),\qquad C(48K-2,0),\qquad C(126K-2,50K).
\]
Inside the latter bundle, cycles between alternatives have lengths \(72K-7\), or lie in \([150K-7,200K-7]\) or \([174K-4,224K-4]\). At the outer parallel joint the three ranges are \([28K-4,30K-6]\), \([52K-1,54K-3]\), and \([130K-1,182K-3]\). None contains a power. This graph has \(254K-12\) vertices, \(150K-10\) of them bivalent. The two inner poles have degree four. The rest have degree two or three.

Join the two graphs by one ordinary edge at each corresponding pair of terminals. They form a simple 2-connected graph. Its crossing cycles are exactly the first table. It still has \(188K-10\) bivalents. This is **not** an example in the admissible class of [the physical grammar](realized_grammar.md). The unit step, detour, all individual ring closures, small-gap condition and even the full physical cycle calculation without the degree requirement cannot imply an exterior-compatible weak replacement.


## Independent controls

The [checker](check_one_hole.py) builds the literal graphs at \(K=16\), tests vertex connectivity, recognizes and removes the private triangle tips and compresses degree-two chains to weighted edges. It then enumerates every passage and simple circuit of the reduced graphs with the full integer interval on each weighted edge. At 27 powers of two it verifies all ring count vectors through ten copies of each letter over the full shift range stated above. It also checks that the dyadic exclusions from E cover every possible interval start up to \(4096K\). The all-order arguments are the interval calculations above. See the [receipt](check_one_hole.txt).
