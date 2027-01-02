# A square-root gap with logarithmic ambient bisection

2 January 2027 UTC. The [metric shortening theorem](metric_price_power.md) uses only ambient bisection. This hypothesis allows a genuine gap of order at least the square root of the tested price, **even on the price itself**. The example can be simple, 2-connected and dyadic-free. It has many bivalent vertices. Thus it does not test the main low-damage hypothesis of Operation Vise.

## 1. A cyclic arrangement of hubs

Take an odd positive integer r and \(k=3^r\). In the set \(0,\ldots,k-1\), use
\[
                             \pi(i)=4i+1\bmod k .
\]
This is one permutation cycle. Indeed \(\pi^j(0)\) is the residue of \((4^j-1)/3\). If \(3\nmid d\), then \(4^d\equiv1+3d\bmod9\), so \(4^d-1\) is divisible by 3 exactly once. Cubing a number \(u\equiv1\bmod3\) increases the exponent of 3 in \(u-1\) by exactly one, by factoring and using \(u^2+u+1\equiv3\bmod9\). Hence the first positive return of 0 is at \(j=k\).

Lay out \(k(2k+1)\) distinct marked sites in order, in k successive blocks of \(2k+1\) marks each. Number the blocks from 0 to \(k-1\). Write \(h_i\) for the central mark of block i. Let x and y be the very first and last marks. Fix an integer \(L\ge2\).

* Between every two consecutive marks use a private path of length \(3L\). This gives the path P of price \(m=3L(k(2k+1)-1)\).
* For **every** mark of block i, including \(h_i\), use a private link of length three to \(h_{\pi(i)}\). Call these chords.
* Complete a cycle using a return from y to x of length \(3L\). Every added path is otherwise disjoint from all the others and from the marks.

The resulting graph X is simple and 2-connected by starting with the cycle and adding ears with distinct ends. All cycles have lengths divisible by three, since each constituent path has bivalent open sites. In particular X is dyadic-free. There is a single cycle of chords alone, the cycle of central marks, since every other mark has only one chord. The girth is therefore at least \(3\min(k,L)\).

The diameter of X is \(O(L\ln k)\). We give the calculation in units of three edges between marks. From \(h_i\) to \(h_{i+1}\), \(0\le i<k-1\), use at most \(L+4\) units. Go to \(h_{\pi(i)}\), take its chord to the last mark of block i, cross the old gap to the next block, and use the corresponding two chords on the other side. A walk suffices. To reach \(h_j\) from \(h_0\), build j by its base-four digits from left to right. From a prefix t use the chord to \(h_{\pi(t)}\), then at most two moves between consecutive indices for the next digit. There is no wrap to handle, since \(4t\le k-1\) and \(k-1\equiv2\bmod4\) imply \(4t+1\le k-1\). The number of digits is \(O(\ln k)\). Every other vertex reaches a central mark in \(O(L)\) steps. The diameter itself suffices for bisection.

## 2. Price loss on every different terminal path

Apart from the short return, any simple x,y path Q must follow whole paths between marks. It cannot make a partial use of the return either, since all its open sites are bivalent. Compress these full visits for counting. Let s be the number of **omitted** original gaps between consecutive marks and c the number of used chords. The compressed path uses at most the number of marks minus one edges, so \(c\le s\). Without any chord it has to equal P.

Suppose \(c>0,\ s<k\). Give every used chord its original arrow toward its target central mark, regardless of traversal direction. The arrows are unambiguous since \(\pi\) has no two-cycle. Take a mark \(h_i\) receiving a used chord.

At least one incident old gap there was omitted, by the path degree. Follow consecutive omitted gaps in this direction up to the first mark w incident to the next **retained** gap. This occurs strictly before the boundary of that same block because \(s<k\). The mark w is not central and is not a terminal. It has just one used old incidence, so its only chord is used. This chord has target \(h_{\pi(i)}\).

Consequently every central mark receives a used chord by cycling \(\pi\). This implies \(c\ge k\), contradicting \(c\le s<k\). Thus \(s\ge k\), and the actual price loss is
\[
                   m-|E(Q)|=3(Ls-c)\ge 3(L-1)k .
\]
The short return also has at least that loss. There are shorter paths even after removing the return, for example by replacing the stretch between two consecutive orbit centers by their chord. Hence P is longest and the immediately preceding price differs by at least \(3(L-1)k\).

For cycles through **one specified edge** of the return, every such cycle uses all of the return and a terminal path otherwise off it. Thus the top gap is again at least \(3(L-1)k\). The same gap holds for paths between the specified edge's ends avoiding that edge.

With fixed L the bisection cost is \(O(\ln m)\), and the gap is \(\Omega(\sqrt m)\). One may instead take \(L=\lceil\ln k\rceil+1\) for unbounded girth and bisection \(O(\ln^2 m)\). In particular no bound \(m^{1/2-\epsilon}\) times a fixed power of the bisection parameter holds in this metric setting. We make no claim about gaps for the union of all cycle lengths in this construction or about graphs satisfying the global minimum-degree assumption.

[Finite checks](shared_power_obstruction_check.py) and [receipt](shared_power_obstruction_check.txt) test the orbit, the compressed counting argument and the physical graph.
