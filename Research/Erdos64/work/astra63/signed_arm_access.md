# Signed cost forces the expensive repeated approaches to be sparse

This is a finite comparison for the repeated-label alternative in [recursive access](recursive_access.md). It applies to sparse hubs **on or off** the chosen rim. Use the [power-connector packing](signed_connector_packing.md), including its constant K. All numbers measure actual prices.

## Physical data

Take vertex-disjoint simple path arcs at integer coordinates along their physical edges. Let the total number of available positions be V, including both ends of each arc, and let the number of arcs be q. A set Z of h labels misses these arcs. Consider a family of approaches, each from its own distinct position to a label, possibly reused at many approaches. The supports are private off the labels, meet the arcs only at their own starts and have no other label. Each offers a true positive interval \([l_i,u_i]\) with signed cost \(\sigma_i=2l_i-u_i\). A singleton is allowed.

In a logical application the arcs may be disjoint parts of one rim realized at fixed true prices. An approach must avoid the interiors of all rim slots used by the test. This follows for paths off the logical rim using other private slots. Break the rim at all label sites before using the assertion.

For integers \(Z_0\ge6,\ 1\le t\le Z_0\), the number F of these approaches satisfying
\[
                    \sigma_i\le t,\qquad l_i\ge4Z_0
\]
obeys
\[
         F\le(5t+\lceil Z_0/t\rceil)(V/Z_0+q)+3Kh Z_0.         \tag{1}
\]
In particular a positive fraction of m positions cannot support independent intervals of bounded signed cost and uniformly diverging lower price on arcs with \(V=O(m),\ q+h=o(m)\). No condition on how far the supports go from the rim is imposed.

## Four positions in a window

Partition each arc into consecutive windows of \(Z_0\) positions, the last possibly shorter. Partition each window into bins of t consecutive positions, allowing a shorter last bin. A bin with at least two counted positions is rich. Unless a window has two rich bins at index separation at least five, it contributes at most \(5t+\lceil Z_0/t\rceil\). This accounts for the first term.

In each remaining window choose positions 1,2 from the earlier rich bin and 3,4 from the later, in increasing order along the path. Let successive position differences be \(a,g,b\). Then
\[
               a,b\le t,\quad g\ge4t,\quad a+g+b< Z_0 .
\]
Use the four pairs \(12,34,13,24\), one at a time. With \(d_{ij}\) their physical distance along the arc, the interval has lower price \(l_i+l_j+d_{ij}\) and signed cost \(\sigma_i+\sigma_j+d_{ij}\le2t+Z_0\). We claim some pair supplies a dyadic **in this interval**.

Otherwise put \(r_{ij}=l_i+l_j+d_{ij}-P_{ij}\) with \(P_{ij}\) the preceding power. Then
\[
  1\le r_{ij}< t+d_{ij}/2,\qquad P_{ij}> 6Z_0 .
\]
The difference
\[
    P_{13}+P_{24}-P_{12}-P_{34}
                   =2g-r_{13}-r_{24}+r_{12}+r_{34}
\]
is positive since \(r_{13}+r_{24}<2t+g+(a+b)/2\le g+3t\). It is at most \(2g+3t<6Z_0\), impossible as it is divisible by the smallest of the four powers. The proof uses only one connection per pair and never adds incompatible path realizations to form a cycle.

Keep one successful pair per such window. If its labels are the same this is a physical dyadic cycle. Otherwise these are private connectors between labels. They have signed cost at most \(B=2t+Z_0\) and lower price at least \(8Z_0\ge2B\). [The high-price count](signed_connector_packing.md#interval-connectors) bounds their number by \(3Kh\). This gives (1).

## Escaping arms must pay for actual bare length

For a useful scale form take a sequence with \(V=O(m)\) and \(q+h=o(m)\). Let \(L_i\to\infty\) here denote one common lower price bound at index i, and let \(t_i\ge1\) be a common upper signed bound. If
\[
                t_i=o(L_i),\qquad t_i(q_i+h_i)=o(m_i),           \tag{2}
\]
there are only \(o(m_i)\) such arms. Indeed choose the window size tending to infinity, much larger than \(t_i\) but smaller than \(L_i/4\) and \(o(m_i/(1+q_i+h_i))\). In (1) take t the larger of \(t_i\) and the ceiling of the square root of the window size. In the nonempty case \(q_i+h_i\ge1\). Condition (2) refers to a **common** scale. Separate small ratios on individually chosen arms need not supply it.

For a path of bare edges and nonbare true slots, one may choose all their weak intervals and put \(\sigma_i\) equal to the bare count minus the total of the chosen nonbare excesses. Thus on positive-density repeated approaches with bounded such difference, lower prices are tight by number. Given a fixed small error choose t large compared with the signed bound and then the window large compared with t. All except the prescribed fraction have bounded actual chosen lower prices and therefore bounded logical length. This does **not** bound their true maximum prices.

In particular if a positive-density family has **logical lengths** tending uniformly to infinity, then for every fixed t all but \(o(m)\) of its approaches have more than t additional bare units over their total chosen nonbare excess. A divergent **score** on one logical edge alone would not imply this. On the other hand any positive-density subfamily with bounded logical lengths admits a further positive-density subfamily with fixed bounded chosen prices. This gives the bounded arm input of [Vivian 365](https://github.com/EvanDashRust/Conjecture-Killers/blob/c65e60af7fc7f06efedf3fa3562c8aefe73bb845/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-365.md) whenever the rest of that stationary setup is present. The premise of bounded signed costs can include paths with arbitrarily many independent nonbare choices.

The required arcs exist for the [bounded-gap first failure](bounded_gap_singleton.md) on any growing simple logical rim of length m with a fixed gap bound R throughout its derivation. Drop the \(O_R(\log(2m))\) exceptional edges in the independent-sum test and break also at the sparse labels and once to open a remaining circuit. Realize the rest at actual prices. Their sum is \(O_\gamma(m)\) by the licensed charged margin. One has \(q=O_R(1+h+\log(2m))\). No ratio of the logical circumference here to a global host order or derivation maximum is needed. With uniformly bounded qualifying widths one may instead use the low realizations and break only at labels and the opening. In either application the test concerns disjoint physical approaches to these very arcs.

The other alternatives, especially approaches with large uncompensated bare cost, a lone large maximum over a cheap low interval, or linearly many distinct high targets, are not excluded.
