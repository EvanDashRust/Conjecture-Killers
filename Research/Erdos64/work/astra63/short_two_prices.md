# A short visit cannot carry two large independent raw prices

31 December 2026 UTC. This strengthens [the reflected-window result](costly_row_reflection.md). Its consequence here uses a **fixed-length** run with uncontrolled starting location. Neither a growing rate in the terminal-run theorem nor mesh control in an individual parity is assumed.

## 1. The obstruction inside exponentially many actual bodies

Work with the parallel hierarchy of [exponential pressure §1](exponential_plain_pressure.md#1-a-statement-independent-of-the-expanding-graph), of height \(h=\Theta(M)\), as obtained from a shortage of a cheap residue coset. Retain the good rays of [the simultaneous reflection test](costly_row_reflection.md#4-a-long-run-removes-an-entire-reflected-price-window-up-to-logarithmic-exceptions). Write \(A_v\) for the true raw menu at a depth \(i\ge h/2\) on one of these rays.

There are fixed constants \(J_*,C_*\) such that **no** independently realized family
\[
                         t+A+B\subseteq A_v                       \tag{1}
\]
of the following kind occurs for large M.

* A,B are true raw menus of proper occurrences of the same derivation, \(p=\max A>J_*,\,q=\max B\ge C_*\log^2(2M)\).
* The shift t is a nonnegative integer at most \(i/10\). It can include fixed choices made on other terms. The two contributions are usable together, including every pair of their values.

The numerical proof needs only inclusion (1). The independence check gives that inclusion for actual uses. In particular the assertion applies to exponentially many pairwise disjoint bottom occurrences simultaneously. An earlier outcome excluding an entire residue coset at small prices would not by itself forbid a short route through two expensive bodies. We use the restrictions at **all** prices.

## 2. A reflected interval and many opposite-parity choices

Fix m as in [the reflected-window bound (5)](costly_row_reflection.md#4-a-long-run-removes-an-entire-reflected-price-window-up-to-logarithmic-exceptions). Take \(J_*\) large enough that A contains a run
\[
                           a,a+2,\ldots,a+2m
\]
by [fixed terminal runs](terminal_runs.md). This is legitimate at the price threshold since order is at least maximum price plus one. The actual start a can be anywhere.

By [adjacent prices](adjacent_prices.md), B contains at least \(c q/\log(2q)\) different starting positions of adjacent pairs. Partition \([1,q]\) into consecutive integer intervals of length \(\lfloor i/10\rfloor\), with a possible shorter last interval. One of them, with first site b, contains at least
\[
                 c'\frac{\min(i,q)}{\log(2q)}                    \tag{2}
\]
such starts. The upper member of the last pair is allowed to lie just beyond the interval. The occupied cluster thus supplies at least the number in (2) of different prices **of each parity** in \([b,b+i/10+1]\). Indeed take the member of the desired parity at each start, losing at most a factor two by coincidences. Adjust the constant accordingly.

We now choose one B price to translate the fixed run, and one A price for the partner. The central requirement is to put the **entire** occupied cluster in the reflected window. Set \(w=2t+a+b\), and take the first dyadic D at least \(w+i\). We have
\[
          i\le D-w\le w+2i\le p+q+2.2i .
\]
Choose real numbers in \([0,q]\) and \([0,p]\) with sum \(\max(0,D-w-2.2i)\), possible by this bound. The [mesh and short minima](circumference_mesh.md#3-descent-and-scope) in the proper occurrences supply actual \(b'\in B,a'\in A\) within \(o(M)=o(i)\) of these two numbers. This works even if one maximum is sublinear, and it does not prescribe the parity of either approximation. It gives
\[
                   i-o(i)\le D-w-b'-a'\le 2.2i+o(i).
\]
The run in (1) now starts at \(u=t+a+b'\). Let the partner be \(v'=t+a'+y\), with y ranging over the whole occupied cluster. All these choices are real members of the node menu. For large i,
\[
                           2m+4\le D-u-v'\le4i .
\]
Use the cluster parity making \(v'\equiv u\pmod2\). The reflected-window bound limits the number of these partners to \(O(\log M)\), uniform over the choice of u. But \(q\le O(M\log^C(2M))\) by [the original price bound](shadow_prices.md#1-results-and-scope). For \(q\ge C_*\log^2(2M)\) the lower bound (2) exceeds that count for sufficiently large fixed \(C_*\). This contradiction proves §1.

## 3. Only a constant amount of other raw material

On an actual terminal template in such a v take **any** disjoint list of genuine independent proper raw traversals, with all other costs paid in one fixed t. For example expand an actual route through several nested levels and stop at incomparable occurrences. Suppose the other minima plus t cost at most \(i/10\), and one raw B has \(q\ge C_*\log^2(2M)\). Then the sum of the maxima of **all other raw occurrences on that template is bounded by a constant**.

Indeed the other raw minima can be used simultaneously with B. Each remaining individual raw, fixing all the rest at minimum, must have maximum at most \(J_*\) by §1. If there are at least \(2m\) remaining ones, take exactly \(2m\). Their independent unit changes give a step-two run of m steps at bounded cost. Give this summed menu the role of A in §2. It has bounded maximum and hence the needed \(o(M)\) approximation from any of its prices. The same contradiction follows. Thus fewer than \(2m\) other terms occur. The hypothesis is only on the fixed shift and other minima. No fixed upper bound on B is being substituted.

In particular in the rigid opening of v, take **any** simple logical terminal route of \(o(M)\) steps. [Short minimum pricing](shadow_prices.md#1-results-and-scope) makes the true minimum of the whole route \(o(M)\). Expose the individual raw constituents of all its slots, keeping the exact unit and identification costs. If one raw exceeds the indicated logarithmic threshold then the remaining raw mass is bounded, regardless of the number of genuine unit edges between them. This assertion also applies to routes in deeper openings accessible by a compatible prefix of total minimum \(o(M)\), by first fixing the prefix.

## 4. Finite controls and limit of the assertion

The [controls](check_short_two_prices.py) and [receipt](check_short_two_prices.txt) test the clamp, parity choice and shifted window containment. The proof needs the earlier written terminal-run, mesh, count and reflection results. No implication that every two large slots lie on a common cheap route has been used. In particular the two alternatives at a parallel split **cannot** be counted as two terms in (1) on the strength of that split alone.
