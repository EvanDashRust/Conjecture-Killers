# Finite high separators at m and N

This is a gap-sensitive comparison for two and three **physical exterior vertices**, not a result about two or three cut edges. As in [terminal comparison](terminal_comparison.md#exact-reduction) use m for the minimum nonzero order in the dyadic-free class with minimum degree three, N for minimum degree two and at most one bivalent, and M for minimum degree two and at most two bivalents. All graphs are simple. Take either the unrestricted minimum G on m sites or the one-defect minimum H on N sites, minimizing edge count second. Statements about H below concern its genuine bivalent q. Assume these orders are finite.

A high site has degree at least four. No two high sites are adjacent, by the secondary minimization. In the results below every separator site has degree **at least five**, so the two sides cannot both receive only one or two incidences from that site. The proof uses the [effective-contact principle](https://github.com/EvanDashRust/Conjecture-Killers/blob/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/small_core_closures.md) and keeps the actual costs of the [lead normalization](https://github.com/EvanDashRust/Conjecture-Killers/blob/947e363c22834c26f54d146acd1336c4d720453b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-284.md).

## Complementary payments and the order gap

Let Z be a set of \(k\le3\) such sites, with its complement split into nonempty parts A,B without edges between them. Call a member of Z weak toward a part when it has one or two incidences into it. Keep the part with just those members of Z having at least two contacts there, including all edges to that part. A retained two-contact site is bivalent, a site with more contacts is full, and each single contact omitted can cost at most one unit at the other end. Thus the total truncated deficit is at most the number of weak contacts plus the cost of the old defect, if on this side. A nonempty graph of deficit at most two can be pruned to the corresponding minimum degree class. An isolated site is impossible and pruning a leaf loses at least one unit of deficit and cannot exhaust the graph.

At G at least one member of Z has three or more incidences into A. Otherwise deleting A leaves all surviving sites at degree at least three, impossible. Likewise for B. Hence there are at most two weak sites per side. Moreover the weak sets are disjoint, since Z is independent and every degree there is at least five. One side therefore has at most one weak site.

Consequently the two retained sides have orders at least M and N respectively, and their union has at most m sites. The only possible overlap is in Z. In particular
\[
                   m-N\ \ge\ M-|Z_{\rm both}|\ \ge\ M-k,       \tag{1}
\]
where \(Z_{\rm both}\) consists of the sites with at least two contacts on **both** sides. This assertion concerns every split off Z even when there are more than two components. Also the part opposite a side of at most one weak site has at most \(m-N\) vertices before paying its boundary.

In particular at \(m=N\) there is no such separator. With the [order-31 exclusion](clarence_m32.md) the same is true at \(m-N<29\). There is no use of an assumption that arbitrary one-defect graphs of order between N and m are forbidden.

## What separates at the genuine defect

At H put q on side B. Its neighbors are cubic, so none belongs to Z. The paid A must have at least two weak contacts and B at least one, because each paid part omits the opposite nonempty part. The weak sets are disjoint. Hence \(k=3\), and on naming Z as x,y,z we have the exact pattern
\[
 \begin{array}{c|ccc}
       &x&y&z\\ \hline
 A&1\text{ or }2&1\text{ or }2&\ge3\\
 B&\ge3&\ge3&1\text{ or }2.
 \end{array}                                                   \tag{2}
\]
There is only one component away from q. Indeed for any such component used as A the fixed heavy member z for the union of all those components must still be its heavy member, since x,y each see at most two sites in the entire union. It then uses at least \(d_H(z)-2>d_H(z)/2\) incidences of z. Two components cannot do this. Thus A,B are the two components.

Normalize each of the three connections as follows. At a weak double contact retain the boundary site as a bivalent in the weak side and keep a separate copy as a full site in the other. The old operation is identification. At a weak single contact omit the label from the weak side, keeping its inward site as the port. The old operation is one edge to the full side's label. Write r for the number of weak singles.

We now have disjoint connected graphs P on the A side and Q on the B side. Both are full two-poles. P has ports a,b for x,y, with z retained as an ordinary site. Q has ports c for z and the true q, retaining x,y as ordinary sites. Indeed a lower deficit on either side would contradict N, and a leaf on either side could be pruned to a contradiction. Thus the two losses on A give two distinct bivalents even when both are inward sites. The q port on Q is distinct from c because every neighbor of q is cubic. All descriptions of the original incidence counts are exact. In particular
\[
  |P|+|Q|=N+3-r,\qquad |E(P)|+|E(Q)|=|E(H)|-r .               \tag{3}
\]
Both orders are strictly below N. Every actual cycle in H either stays within a piece or uses two of the three connections. A cycle can switch only at a joining edge or a shared site, so at most three times and necessarily an even number. A pair of passages across two chosen interfaces lifts provided they do not both visit the omitted third interface when that one is an identification.

## Two alternative joins

Pick any two endpoints in P and any two in Q, covering both ports on one side and at least one port on the other. Match the endpoints by two leads, each either one ordinary edge or an identification. Let j count the unit leads. Whenever \(0\le j\le r-1\), their menus of simple paths U,V obey
\[
                         (U+V+j)\cap\mathcal D\ne\varnothing ,
                  \qquad\mathcal D=\{4,8,16,\ldots\}.             \tag{4}
\]
This applies to **every** other site in the opposite piece when one whole terminal pair is fixed.

Indeed the comparison has \(N+1-r+j\) vertices and at most \(|E(H)|-r+j\) edges. Even at equality of orders the edge count drops. At most one old bivalent remains. On two identifications a duplicated edge may be kept once. Each merger still has degree at least three, and a simple cycle using the common edge is old, since the complementary path cannot switch sides off its two ends. Thus a forced dyadic opens as claimed. If all four original ports are covered, the new minimum degree is at least three. In this case (4) also holds for \(0\le j\le2\) with \(N+1-r+j<m\), even if the order is above N.

## Three alternative joins, including when no lead was present

In P take \(a,b,u\) with **any** additional site u, and in Q take \(c,q,v\) with **any** additional site v. Use any bijection between the triples and choose any assignment of direct edges and identifications of total unit cost \(j\le r\). Each such assignment forces a physical dyadic in this comparison. At \(j=r\) the order is precisely N.

For the check there are \(N-r+j\) vertices and at most \(|E(H)|-r+j\) edges. Every port is repaired. Suppress all duplicates between identified pairs. With at most two identifications each merger loses at most one incidence, so has degree at least three. If all three joins are identifications, two duplicates at the same merger can make it bivalent only if it joins two degree-two sites, both adjacent to the two other chosen sites in their own pieces. This would in particular require the two original ports to be adjacent in both P and Q.

When \(j=0<r\), that last issue needs a separate check. To lose two incidences at **two** mergers, the three chosen sites would have to form a triangle in each piece. But a triangle containing both ports of a connected full two-pole leaves those two ports with no further incidence. Such a triangle is in fact impossible here. The third site has at least one other neighbor since it is full. The rest of the piece together with that site, after omitting the two ports, has only that site possibly low. Prune it if it has degree one in the remainder. This yields a nonempty smaller one-defect graph. Thus at most one merger can become bivalent and strict order is enough. The same triangle exclusion also follows from the port-chain test. When \(j=r=0\), both original ports are nonadjacent in each piece because a,b are the two original high sites and c is high while q has only cubic neighbors. Thus **no** merger can become bivalent in that case. More generally when \(j=r\) the graph has minimum degree three, and any duplicate makes the size drop strict.

If \(j=r\) and the edge count is unchanged, a high site remains. When there is an identification its degree is at least four. When \(j=r=3\), the original strong sides of x,y,z have degree at least four even before the new leads. Delete one edge incident to a high site and apply the same-order one-defect comparison with strictly fewer edges. Thus a dyadic is forced, and it can even avoid any prescribed single incidence at a high site in this case. For \(j>r\) the same three-join test holds if \(N-r+j<m\), by minimum degree three, with no incidence-avoidance assertion needed.

Every crossing cycle switches exactly twice. A retained duplicate can be assigned to one piece, and if the result stays in one piece it was old. Therefore for some two of the chosen leads with costs \(w_i,w_j\) there are actual terminal passages in the two pieces with
\[
                             L_P+L_Q+w_i+w_j=D .
\]
Here \(L_P,L_Q\) are the two particular lengths, not their maxima. If the third lead was an identification, at most one of the passages visits its site internally.

In particular **for every u,v** form a three-by-three array indexed by the omitted contact on each side. Mark a cell if the two passages can sum to a dyadic at zero added cost and satisfy the omitted-site restriction. The preceding argument with all three costs zero shows that every permutation must meet a marked cell. Equivalently the marked array contains a full row, a full column or a full two-by-two rectangle, by the elementary matching test on unmarked cells. The free choices of u and v and the comparison at \(r=0\) distinguish this assertion from the two-join test. The three-contact matching test at the two-defect minimum is separately in [directional seams](directional_seams.md#passing-demands-to-other-port-pairs).

## Remaining alignment

The forced price systems concern alternative assignments of the full and deficient contacts. The original assignment instead uses the triples \(a,b,z\) and \(x,y,c\), leaving q unused. Its switchable prices, with the stated shared-site restriction, are all forbidden. Nothing in the array criterion forces the omitted terminal to be the physical one, nor does it turn an auxiliary dyadic into an actual cycle in H without matching the prices and contacts.
