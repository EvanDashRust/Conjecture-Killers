# A polynomial bound on movement outside one large link

2 January 2027 UTC. Use the clean test of [CleanPrices](CleanPrices.md), without blocked poles or other exceptions in this note. We give two bounds on a rigid node with parent edge e in R. All paths and orders in a child use the physical expansion of that child, with no formal edge. Let k be the number of actual through prices at the node. Write
\[
             K=k+10,\qquad P_k=10^{80}K^{60}.
\]

## 1. An additive charge on a maximum route

Choose a longest x,y path Q of length m. Let W be the sum of the maxima of **nonconstant** links traversed by Q. Then
\[
                         m-W\le m/K^5 + P_k .                    \tag{1}
\]
We give the count since keeping coefficient one at W matters.

Use [RigidFans §2](RigidFans.md#2-paying-for-physical-path-sites) without omitting a link, and set \(r=\lfloor m/(10^6K^{10})\rfloor\) instead. If \(r\le3\) the conclusion is immediate. The number of bad positions in [RigidPrices §3](RigidPrices.md#3-short-positive-savings) is still at most \(50r K^5\). The maximal long matching now has size at most \(L=10^{30}K^{40}\), by \(m/r\le2\cdot10^6K^{10}\) in the same calculation. Thus all long contacts are paid for at cost
\[
                       L(k+1)+2L(1+100K^4(2k+4)).
\]
The only other required charges outside the nonconstant traversals are the two terminals. The good-anchor argument shows that outside all those payments every triple of consecutive physical sites contains an interior site of a nonconstant traversal. Indeed all remaining unpaid sites would otherwise be bivalent or ends of exact three-step chords, excluded as in RigidPrices §6.

Remove **only the open sites** of the nonconstant traversals before counting triples. There are at most W removed sites, and at most k remaining runs by the sum of cardinality excesses. Thus
\[
          m+1\le W+2k+3\{50rK^5+L(k+1)+2L(1+100K^4(2k+4))+2\}.
\]
This implies (1). Taking minima in exactly the same skeleton route costs at most the right side of (1) plus the sum of the minima of its nonconstant links. Those simultaneous options in one route are all private.

## 2. One saturated link

Suppose \(k\ge2\) and f is a child realizing k distinct prices. By CleanPrices §3 it is unique. Every path through f has the same outside length w. All other nonconstant links are incompatible with f, meaning no cycle of R uses that link together with e and f. We prove
\[
 \boxed{w\le P_k,\qquad
 d_{\rm node}\le P_k+\max\{d_g:g\ne f
                          \text{ a nonconstant child}\},}       \tag{2}
\]
using zero for an empty maximum. Here each d denotes a least physical through price.

### Incident parent and child

Suppose \(e=xy,\ f=xu\). In \(R-x\), every y,u path has the same physical price w. Every link of that 2-connected graph lies on such a path and therefore has a constant expansion. It is a clean path of at most three edges. Write T for the actual expansion of \(R-x\); it is 2-connected by subdivision. Fix a y,u path Q in T. Together with a largest expansion of f it gives a longest route in the full opening.

In T keep Q and every off-Q component not containing a neighbor anchor of x in R. Keep all edges between those retained sites. After completing by yu this test is 2-connected, since removing one site in any retained part still leaves its pieces joined to Q as in T. If Q is a single edge and nothing is added, use that case directly. Its price is constant. A possible newly bivalent interior site must be on Q and either adjacent in R to x or touching a dropped component. Each such site is an anchor: the traversed expansions of \(R-x\) are simple paths without other exits. Each gives a P link to x off the longest route, using the chord or the dropped part and one expanded incident edge. Here P links are as defined in RigidPrices, with P denoting the whole longest route. No link uses e or f. All these positions are counted at the single hub x by [RigidFans §1](RigidFans.md#1-the-hub-bound), using at most \(k+1\) donors per support by the pendant count. There are at most \(100K^4(k+1)\) of them. All other internal bivalents are clean.

The constant-price lemma gives \(w\le3000(100K^4(k+1)+1)\). For a bypass take any other neighbor z of x besides u,y, available by 3-connectivity. Reach z from y along a y,u path through z in \(R-x\) and use the minimum of xz. A constant xz costs at most three; otherwise use its own minimum as in (2).

### Disjoint parent and child, with another variable link

By the same three-edge test as in CleanPrices §3 every other nonconstant g completes an independent three-edge cut with e,f. There is at most one. For example two different such cuts would have symmetric difference consisting of just the two third edges, a nonempty cut of size two. As proved there, each shore is 2-connected. Its internal links are constant clean paths. For the two poles on each shore given by e and f the price is constant, since that passage can be combined with a fixed one on the other shore, then with every f choice. Only the g end may be a newly bivalent internal site. Hence the expanded order plus size of each shore is at most 6000 by clean strands. This bounds w; using g instead and any simple access in each shore proves the minimum assertion.

### All other links constant

Temporarily count f as **one step** in the skeleton, with no assertion on dyadic cycles involving this modified step. Every route avoiding f keeps its old price, and every route using f has the one nominal price \(w+1\). The new count is at most \(k+1\).

Apply the proof of (1) at that count with W zero. We spell out what can change. The new object has the same simple 3-connected skeleton, and all other links are actual paths of at most three edges. Thus the weighted path estimate, short positive cover, long matching and hub tests are ordinary length calculations on this single weighted skeleton. None needs a forbidden cycle. Only the final classification of unpaid sites uses those exclusions. If f is off the chosen path as an exact chord, its unit length cannot equal a span of at least two. If a three-step chord is real but its reference span includes the modified step, pay for anchors within three steps of either end of that step, at most fourteen sites. Do the same for two-step chords and for the six-edge test. At all other positions an asserted square or a forbidden clean-to-clean path uses only original edges. The replacement leaves the degrees at both ends of f unchanged. So at most fourteen extra charges suffice. This gives nominal maximum below \(P_k-3\), since the polynomial term in the proof of (1) at \(K+1\) is below \(10^{42}(K+1)^{46}\), and the \(m/(K+1)^5\) term absorbs.

In particular \(w+1\) is bounded accordingly. A bypass exists in R after deleting e and f, by 3-edge-connectivity. It is a true route of at most that nominal maximum. This proves (2) in the remaining case.

For the numerical estimates the prices of unused slots are unrestricted. No marked-slot estimate or price comparison on the modified skeleton was used.
