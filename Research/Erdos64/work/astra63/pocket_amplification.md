# A cubic alternative at the two-shore tests

This note proves a finite transfer for [bounded regions behind two vertices](cubic_pockets.md). The initial alternative uses **only bridgeless simple cubic graphs**, with no assumption about one-defect comparisons. The geometric consequence retains its cited written dependencies. No conclusion is asserted for every finite order.

Let H be connected, simple, bridgeless, cubic and dyadic-free. Fix \(B\ge1\), put \(M=3B+2\), and suppose \(|H|>M\). Two finite tests suffice for the geometry.

* For every induced 2-connected two-edge shore K with \(|K|\le M\), the maximum b and minimum d of simple paths between its two internal ports satisfy \(b\ge2d+1\).
* For every connected two-edge shore K with \(|K|\le B\), let \(A_K\) be the set of lengths of simple paths between its two ports, **plus two**. Require that \(A_K+A_K\) contain a dyadic, allowing two instances of the same price.

These are entirely physical tests. A connected two-edge shore is a connected vertex set with exactly two crossing edges, using all its internal edges. Since H is bridgeless and cubic, the other side is connected, the two ports on either side are distinct, and the ports have internal degree two. For a repeated endpoint on one side, either that side is a singleton, impossible by cubicity, or deleting the repeated endpoint disconnects H. A cutvertex of a cubic graph would give a bridge.

## The strict cubic decrease

The ring construction uses the bad-charge comparison in [chain returns](chain_returns.md#the-interval-and-available-charges), here also keeping the cubic and bridgeless requirements. If the first test fails at K, take the least dyadic D strictly above \((d+1)(2d+1)\), and let
\[
                      r=\left\lfloor D/(d+1)\right\rfloor+1 .
\]
More generally take *any* dyadic \(D>(d+1)(2d+1)\) with this same definition of r. The interval
\[
                  \left(\frac{D}{d+1},\frac{2D}{2d+1}\right)
\]
has width strictly greater than one. Thus \(r\ge3\) belongs to it. Take r disjoint copies of K and cyclically join the second port of each to the first port of the next by one edge. All vertices are now cubic, all edges are simple, and the graph is connected and bridgeless. Internal edges lie on cycles by 2-connectivity of K, and every joining edge lies on a circuit of the ring. A simple cycle either lies inside one copy or traverses precisely one terminal path in each copy and every joining edge. Its length in the latter case lies in
\[
                       [r(d+1),r(b+1)]\subset(D,2D).
\]
Thus the graph is dyadic-free. For the least admissible D,
\[
         r\le4d+3,\qquad r|K|\le(4|K|-1)|K|\le(4M-1)M.        \tag{1}
\]

There is also an exact consequence for core growth. Let D tend to infinity in this construction and take \(s=\lceil2452/|K|\rceil\). For \(r>s\), s consecutive copies have exactly two crossing edges, hence truncated defect two. Their order is at least 2452 and less than \(2452+|K|\), so they qualify for the minimum-core test of [Vivian 250](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md). No knowledge about smaller sets is needed. The minimum qualifying order of these arbitrarily large **bridgeless cubic** graphs is bounded by \(s|K|\). This is a conditional obstruction to a general growth assertion. No such failed K is known here.

If the second test fails at K, take three disjoint copies of K and two new vertices x,y. Join x by one edge to the first port in each copy, and y by one edge to the second port in each. This is simple, connected, and cubic. Any bridge inside K has one port on each side, since otherwise it would be a bridge of H. Thus every such bridge occurs on a simple port-to-port path and lies on a cycle in the construction by closing via another copy. The other internal edges lie on internal cycles. Every external edge also lies on a crossing cycle. A simple cycle using x or y must use both and exactly two of the three copies in distinct single transits. Its length is therefore in \(A_K+A_K\). Again the resulting graph is dyadic-free and bridgeless, of order \(3|K|+2\le3B+2\).

Consequently either failure produces a bridgeless cubic counterexample of order at most \((4M-1)M\) by an explicit construction. If H has larger order, this is a strict decrease in order and also in connected cycle rank, which is \(|H|/2+1\) for cubic H. This works at a least counterexample in the **bridgeless cubic class** using only that class. No increasing sequence of minima or global one-defect equivalence is invoked. The smaller one-defect comparisons in the companion note give better thresholds if that class is allowed.

## Why a sum of two prices suffices for a rung

Here is the only new ingredient needed for the second test. Take disjoint unit rails \(x_0,\ldots,x_{n-1}\) and \(y_0,\ldots,y_{n-1}\). At each index i there is a set \(A_i\subseteq\{1,3,4,5,\ldots\}\) of lengths of passages from \(x_i\) to \(y_i\) missing the rails internally, with private supports at distinct indices. **All offered nonunit prices are at least three.** Either a unit edge is available, or \(A_i+A_i\) contains a dyadic. Let T be a power of two at least eight and strictly greater than twice every price. Assume the graph has no dyadic. Then
\[
                                 n\le 15T+6 .                 \tag{2}
\]
In particular these rails cannot have unbounded length with bounded rung prices.

Use just the unit price when it is available. Otherwise keep every price a with a companion \(a'\in A_i\) such that \(a+a'\) is dyadic. When kept, its companion is also kept. For each kept price make both images
\[
                             2i+a,\qquad 2i-a+T .
\]
All images are distinct. At one index this follows from \(2\max A_i<T\). At indices \(i<j\), equal positive-sign images for a,b give \(a=2(j-i)+b\). The larger a cannot be a unit. Use its **companion** at i, along with b at j, to make the cycle
\[
                            a'+2(j-i)+b=a'+a .
\]
The two rails and the two private passages are disjoint except at the required endpoints. Negative-sign equality is symmetric using the companion at j. A mixed collision gives \(a+2(j-i)+b=T\) or is impossible by the size bound. In particular a and its companion never need simultaneous use in one rung.

The image range lies in \([1,2(n-1)+T-1]\). There is at least one kept price at each index. Hence fewer than \(T/2\) indices can offer two or more kept prices. At every remaining index the only kept price is one or a power at least four, since its sole possible companion is itself. Discard the fewer than \(T/2\) exceptional indices and apply the [aligned count with no B columns](mixed_aligned.md#counting-lemma), using \(S=T\) and \(h<T/2\) missing positions. This gives \(n\le14h+8T+6\), proving (2).

At a rung in a cubic two-track band the physical turn is a direct edge or a connected two-edge shore with one edge to each rail and at most B interior vertices, by the bounded-boundary condition. The two tips inside the nonbare rung are distinct, since a shared tip would have only one edge left into the interior, making a bridge. In a limiting cubic band the same event would put the remaining finite interior behind just one neighbor. Thus its set of passage prices is \(A_K\) with the two attaching edges counted once each, and its minimum is at least three. This proves the applicability of (2) wherever the [two-ended proof](pocket_limits.md) uses the opening hypothesis.

## Consequence

For fixed B and every sufficiently large bridgeless cubic host H with no dyadic, at least one of the following holds.

1. The two finite constructions directly give a smaller bridgeless cubic counterexample of order at most \((4M-1)M\), from one of the bounded two-edge shores of H.
2. H has linearly many disjoint two-edge shores in a fixed bounded order interval \((B,D_B]\), by [the cubic transfer](cubic_pockets.md#reduction-on-physical-edge-cuts).

Here the first option means one of the constructions applies. In the second option H may have arbitrarily large two-edge shores as well. In particular this handles the case of an upper bound on the smaller side of every two-edge cut up to an unevaluated host threshold or a strictly smaller cubic obstruction. At \(B=2451\) the second option provides linearly many disjoint subsets each qualifying for the truncated-degree threshold. There is no implication that all such sets have minimum cardinality.

If the host order is bounded, the asymptotic conclusion of the second option is unavailable. The two explicit failure constructions and the rung bound remain valid at every order subject to their own hypotheses.

## Why a host-order growth principle needs more hypotheses

There is a direct obstruction if the class admits cutvertices and the degree bound can exceed three. Suppose *any* unrestricted counterexample exists. Take one of least order J. It has no bridge. Otherwise a smaller side at a bridge has minimum degree at least two and at most one bivalent. Use that side directly if it has none, or identify the bivalents in two copies to obtain a minimum-degree-three obstruction on fewer than \(|J|\) vertices. A crossing between the copies cannot be a simple cycle.

For every odd \(m\ge3\), take a cycle of length m and attach a separate copy of J at each cycle vertex by identifying that vertex with a fixed vertex of the copy. The resulting graph is connected, bridgeless, simple, of minimum degree three and maximum degree at most \(\Delta(J)+2\), a constant. All its simple cycles are internal to one copy or the base cycle, since a cycle cannot leave and revisit an articulation. Each copy already has truncated defect zero. Thus the new hosts have unbounded order and minimum core order at most \(|J|\).

Under a failure of the two-price opening above the maximum degree in a related construction is only **four**. Take K with one fresh bivalent z adjacent to its two ports. This is dyadic-free because a power in \(A_K\) would already give a doubled power in \(A_K+A_K\). It is bridgeless because any internal bridge separates the ports and the new route through z crosses back. Attach these pieces by their z sites at the vertices of the odd cycle. The attachment sites have degree four, all others degree three. Two adjacent pieces with the base edge between them already have minimum degree three, bounding the minimum core order by \(2(|K|+1)\).

In particular a statement that every sequence of connected bridgeless dyadic-free minimum-degree-three graphs of **any fixed maximum degree bound** and unbounded order must have growing minimum cores, universally over those degree bounds, would itself imply Erdős 64. This observation is conditional on existence of the starting obstruction and says nothing about global minimality of the enlarged hosts. The earlier failed-detour ring keeps the stronger cubic restriction.

## Local verification

The [finite checker](check_pocket_amplification.py) compares actual cycle multiplicities against the ring and three-copy formulae on explicit controls, and tests both signs of the companion-price count. The controls contain short dyadics. They check realization and arithmetic only, as recorded in the [receipt](check_pocket_amplification.txt).
