# Paying for exact interpolation by the sum of menu sizes

This note concerns actual integer sets, then independently usable physical passages. It gives a bound with no logarithm and a simultaneous residue obstruction. It uses the same idea as [Lev's sumset increment and box argument](https://arxiv.org/pdf/0806.4580#page=4). For the variable sizes it is convenient to give the proof from [Kneser's addition theorem](https://arxiv.org/abs/1303.3539) directly. No new formal verification.

## An uneven sumset test

Let \(A_i\) be finite sets of integers with minimum zero and positive widths \(w_i=\max A_i\le H\), each of gcd one. Put
\[
                 W=\sum_i w_i,\qquad K=\sum_i(|A_i|-1).
\]
Every integer in the closed real interval
\[
                 [\,12HW/K,\quad W-12HW/K\,]                 \tag{1}
\]
is in the sum. One can first group arbitrary disjoint packets, using each **whole sumset** as a menu, if the new widths still fit and the gcd condition holds.

For clarity, reserve means a subcollection to be used only once, on its own side of a two-part sum. Its choices need not agree across different tests.

**Residue test.** For a sum of sets indexed by I to surject modulo g, it suffices that for every divisor \(q>1\) of g,
\[
             \sum_{i\in I}(|A_i\bmod q|-1)\ge q-1.            \tag{2}
\]
Indeed divide the cyclic group by the stabilizer of the sum. In a nontrivial quotient of order q the projected sum has trivial stabilizer, as does every partial sum since each period persists. Repeated Kneser gives size at least one plus the left side, forcing the whole quotient and contradicting trivial stabilizer. Modulus one requires no test.

In particular if \(H\le g\le2H\), any reserve of K-mass at least \(4H\) works. With \(r=|A_i\bmod q|\ge2\) there are at most \(r g/q+1\) points in \([0,g]\) in those classes, so \(r-1\ge (|A_i|-1)q/(2g)\).

**Filling.** Assume \(K\ge24H\), as the interval is otherwise empty. Take sets in decreasing order of \((|A_i|-1)/w_i\), forming two successive reserves by stopping each time the new reserve reaches K-mass \(4H\). Together these use at most \(10H\) of K and at most \(10HW/K\) of width by the prefix average. Put one on each side. Assign the remaining menus one at a time to the side currently shorter in total width, so final widths \(L_1,L_2\) differ by at most H. Indeed neither initial width exceeds \(W/2\).

On each side group the nonreserved menus into packets of width \(g\in[H,2H]\) by stopping once width H is reached, with a possible leftover shorter than H. Suppose S is the sum on that side so far, starting from its reserve. Adding a packet of width g increases cardinality by at least g. The sum S still occupies every residue modulo g and the largest representative of each residue, translated up by g, gives a different new element. Both zero and g are available in the packet. Thus the final two sums together have at most
\[
            10HW/K+2H\le 12HW/K
\]
holes in their respective integer hulls, charging the full reserves and leftovers. Call the actual total h. In \([0,L_1]+[0,L_2]\) every integer from h to \(W-h\) has at least \(h+1\) representations if \(h\le\min L_i\), so one survives.

Here \(h\le\min L_i\) even near the threshold \(K=24H\). In fact instead of charging the whole reserve width, subtract its K-mass by the elementary sumset inequality \(|S+T|\ge |S|+|T|-1\) in the integers. This saves at least \(8H\), so \(h\le 12HW/K-8H\le W/2-8H\) and the box test applies in all cases.

## A residue obstruction with arbitrary reserves

Suppose \(W\to\infty,\ H=o(W)\), every chosen full sum of prices plus a fixed base gives a simple cycle, and after translating the minima to the base its length is B. Suppose
\[
            B\to\infty,\qquad W-B\ge \gamma W
\]
for some fixed \(\gamma>0\). If every such cycle misses the dyadics, (1) forces \(K\le(40/\gamma)H\) for large W. Indeed a loss at each end strictly below \(\gamma W/3\) would leave a right endpoint greater than twice the left.

Now consider **any two disjoint reserves** each of width at most \(\gamma W/12\). At least one of them must have a modulus \(2\le q\le 2H\) with
\[
                 \sum_{i\in I} (|A_i\bmod q|-1) < q-1.       \tag{3}
\]
Otherwise the filling proof works, paying the two widths plus \(2H\). The packet widths can even be the actual menu widths without grouping, so if \(H\ge2\) we may demand \(q\le H\). All sets in the affected reserve together must have this low residue count at the **same** q. For a reserve of n unit-bearing sets this forces \(q\ge n+2\). In particular all but at most one of any disjoint list of such reserves must have an obstruction, though their moduli can differ.

## Application to the extremal mesh

If \(\lambda\) of [the threefold comparison](geodesic_threefold.md) is finite, choose the pair v,w with the extra dyadic-free two-edge return and apply [the simultaneous mesh](extremal_mesh.md) to that sequence. Charge the fixed connectors, leads and the return to B along with the minimum choice in each piece. We have
\[
       B=d+o(d),\qquad W=(\lambda-1+o(1))d,\qquad
       H_*=\max_i w_i=o(d).
\]
Take \(\gamma=1/3\) eventually. Each menu is a true terminal spectrum with a consecutive pair. Thus the sum of **all** excess cardinalities is at most \(120H_*=o(d)\), regardless of the relative sizes of the pieces. For every partition into packets of total individual widths at most \(H=o(d)\), the analogous sum of excess cardinalities of their **sumsets** is at most \(120H\). In particular an asymptotically full fraction of the selected span lies on arms whose own terminal spectrum has vanishing relative cardinality. This is much stronger than the existence of an isolated hole. Each such arm still has a dense mesh at the macroscopic scale, by applying [the same extraction](extremal_mesh.md) to its extremizing terminal pair. There is no assumption that positive mesh density implies positive density of integers.

This application does not treat a sumset as an independently traversable graph. It uses only the simultaneous passages on a single path in the folded graph. The same argument works for any alternative route decomposition with the stated independence, total spread and unit hypotheses.
