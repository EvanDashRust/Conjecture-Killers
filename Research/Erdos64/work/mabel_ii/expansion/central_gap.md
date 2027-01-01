# The middle of a long upper path sees at most one short window of crossing contacts

1 January 2027 UTC. This strengthens [Vivian 830](https://github.com/EvanDashRust/Conjecture-Killers/blob/8eeb46b1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-830.md) and [831](https://github.com/EvanDashRust/Conjecture-Killers/blob/8eeb46b1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-831.md). Use a **longest** physical terminal path itself, with no preliminary choice of exchange. A single tree in a single component controls two intermediate contacts. For different components a reversal of one real segment does the job. In particular the lower price a is charged only linearly, without a logarithm or a factor growing with the upper price tail W.

## 1. A purely geometric statement

Use any finite connected simple graph G with distinct terminals, two consecutive attained simple path lengths \(a<b\), and maximum terminal length P. Write
\[
                        g=b-a,\qquad W=P-b,\qquad H=P-a=g+W.
\]
Take a longest terminal path Q of P edges, ordered from 0 to P. Every chord or proper Q-ear, between positions \(i<j\) and otherwise off Q, has price \(r\le j-i\) and
\[
       (j-i)-r\in [0,W]\quad\text{or}\quad (j-i)-r\ge H .       \tag{1}
\]
This follows by direct substitution with the remaining Q edges fixed. In the second case call it crossing. Its endpoints satisfy
\[
                      i+(P-j)+r\le a .
\]
Call a component of \(G-V(Q)\) crossing if **some** proper ear through it crosses. A contact of a component is any Q vertex adjacent to it.

Suppose \(H>2W\) and \(P\ge2a\). Call \(a\le u\le P-a\) the middle, including the two endpoints of this integer range. For any middle u all Q spans from u are at most H, so by (1) every ear incident with u has price between its span minus W and its span. No crossing chord or crossing ear ends there. We claim
\[
       \boxed{\text{All middle contacts of all crossing components
                    lie in a window of span at most W.}}          \tag{2}
\]

First take middle contacts \(u<v\) receiving two **different** crossing components. In the component at v take any clean path from a left crossing endpoint i to v. In the component at u take one from u to a right crossing endpoint j. Then \(i<u<v<j\). Use Q through i, the first ear to v, Q backwards to u, the second ear to j, and Q to its end. This is one simple path since the ear interiors are in different components. Its price exceeds or equals
\[
                 P-(j-i)+(v-i-W)+(v-u)+(j-u-W)
                                =P+2(v-u)-2W.
\]
Thus \(v-u\le W\).

Next suppose the same crossing component serves u and v. Take a crossing ear from i to j through it. Extend that ear to a tree by attaching u and v, one at a time, along paths through this component stopped at first tree contact. Each is attached to the open part in the component. All four labels \(i,u,v,j\) are leaves. Every pair distance in this tree is a genuine clean ear price, so (1) applies. Writing \(\Delta=v-u\), these distances obey
\[
 \begin{aligned}
 d(i,v)+d(u,j)&\ge j-i+\Delta-2W,\\
 d(i,u)+d(v,j)&\le j-i-\Delta,\\
 d(i,j)+d(u,v)&\le j-i-H+\Delta.
 \end{aligned}
\]
At \(\Delta>W,\ H>2W\) the first sum is strictly greater than both others. This contradicts the tree four-point identity. Indeed each pendant branch contributes equally to the three sums and the middle segment of the reduced four-leaf tree contributes twice its length to exactly two of them, allowing length zero. This proves (2). The proof permits arbitrary other contacts and unbounded incidences.

## 2. A top gap costs at most the lower price, up to one defect

Assume now that G is 2-connected, simple and dyadic-free, of order **strictly below N**. Apart from its two terminals, all sites have degree at least three except at most one additional bivalent. Write \(e=0\) or 1 for the number of these extra bivalents. These are the strict receiver conditions. No edge minimization or global size inequality is used.

At \(W=0\) every noncrossing ear has price exactly its span. There cannot be a noncrossing component with three contacts. Indeed take three contacts in order and join them by a tree through the component, each a leaf. The distance between the two extremes is strictly less than the sum of their distances to the middle leaf, contrary to equality with all three Q spans.

Each component has at least two contacts by 2-connectivity. At exactly two contacts, keep the component with the two contacts and its incident edges, omitting any direct edge of Q or chord between them. Every site lies on a through path. For example adding a single edge between the contacts gives a 2-connected completion because after deletion of an open site every remaining part still reaches a contact. The direct-edge case can instead be handled just by the two disjoint approaches from the contacts to an open site. Thus the blocks form a chain. Any nonbridge block has both through sites of degree at least two and at most one additional bivalent there, all other sites full. The [one-spare unit theorem](../../astra63/spare_unit.md) in this strict-order block gives two actual prices differing by one. They extend along the rest of the chain with fixed choices and cannot both equal the span. If there are only bridges, the chain is a path with its only possible internal site the additional bivalent, so the span and price would both be two. Their union gives a four-cycle. Hence **every** off-Q component is crossing at a top gap. A noncrossing chord would have span one, impossible by simplicity.

Every internal Q site except possibly the extra bivalent needs a chord or a component. The middle has no crossing chord endpoint. If \(P\ge2a\), it now has at most \(1+e\) sites by (2), and otherwise the following also holds:
\[
                         \boxed{P\le2a+e\qquad(W=0).}           \tag{3}
\]
This is a top-gap assertion only. A receiver with a single earlier missing range can have many prices above the gap.

## 3. Only linearly many contacts in each noncrossing component

For \(W>0\) keep Q longest. In any component with **no** crossing ear, write its contacts as \(x_1<\cdots<x_k\). Fix any clean path R from the first to the last. Join all intermediate contacts to R through the component by a forest grown outwards from all the open sites of R. Concretely use distance inside the component to its R sites, one decreasing parent at each other site, and one incident edge per intermediate contact, so the contacts are leaves of the appended forest. Different roots give disjoint branches. Set
\[
     z_i=\text{coordinate of the root on R},\qquad
       o_i=z_i-(x_i-x_1),
\]
measuring from \(x_1\), and take the two extreme contacts as their own roots at zero branch length. Then \(o_1=0,\ -W\le o_k\le0\).

For consecutive contacts with different roots, their two branches and the R segment between roots give one actual ear. Writing \(r_i\) for branch length we have
\[
   x_{i+1}-x_i\ge r_i+r_{i+1}+|z_{i+1}-z_i|
                 \ge r_i+r_{i+1}+z_{i+1}-z_i .
\]
Hence \(o_i-o_{i+1}\ge r_i+r_{i+1}\), regardless of root order. At equal roots the drop is exactly \(x_{i+1}-x_i\ge2\), since **some** clean passage exists, of length at least two, and cannot lengthen Q. The first and last drops are at least one when \(k\ge3\). Every drop strictly between them is at least two. Thus
\[
                   \boxed{\qquad k\le\lfloor W/2\rfloor+2.\qquad}   \tag{4}
\]
This argument also works on any sublist of contacts in one component for which all clean costs between the two extremes are at least their span minus W. It needs only one such cost for the chosen R. All other comparisons use longestness alone.

## 4. The whole span is paid by the saving of one ear

Retain the graph assumptions of §2. In any noncrossing component Z take its two extreme contacts x,y, in Q order. Put \(D=y-x\), let R be a **shortest clean** x-to-y passage through Z, and write \(p=|E(R)|,\ \sigma=D-p\). Thus \(0\le\sigma\le W\). Let \(e_Z\) equal one if Z contains the additional bivalent, zero otherwise. We show
\[
       \boxed{\quad 1\le\sigma,\qquad D\le4\sigma+e_Z .\quad}  \tag{5}
\]
The conclusion also holds locally for arbitrary Z with \(0\le\sigma\le W\), even if some other pair crosses.

First suppose \(\sigma=0\). The offset calculation of §3 with this R shows that there are only two contacts. Equivalently, a third contact with branch length r would give \(2r+p\le D\). All proper x,y transits equal D. This was excluded by the block-chain argument of §2, including the case of one additional bivalent. Thus \(\sigma\ge1\).

Write the open sites of R as \(v_1,\ldots,v_{p-1}\). In \(Z-V(R)\) flag each component having any incidence to an intermediate Q contact \(x<u<y\). Choose one such u for each flagged component. Make records \((u,j)\) for all the different open R sites \(v_j\) next to that component. Also make a record for **every** direct edge \(uv_j\) from an intermediate contact. Ignore duplicates. Each record has a route of length l from u to \(v_j\), with open part inside its assigned component or empty for a direct edge. Two records at different u have disjoint open parts, by using only the assigned contact of each component.

Every record satisfies
\[
                   l\ \le\ (u-x)-j\ \le\ \sigma-l               \tag{6}
\]
by joining to x and to y respectively along R and using longestness of Q. For two different labels \(u<u'\) the two routes joined along R have length \(l+l'+|j-j'|\le u'-u\), also when \(j=j'\). Consequently
\[
                 [(u'-x)-j']-[(u-x)-j]\ge l+l' .
\]
At the same label the values are different for different j. All records therefore have different integer values in \([1,\sigma-1]\). In particular at most \(\sigma-1\) **sites** of the open R have to be charged even if a single intermediate contact has unbounded degree.

Discard all flagged components. Use the remaining graph on Z with x,y and all their incidences to retained Z, omitting all other Q vertices and any direct edge between x,y. It is connected because Z was connected and every component off the open R attaches to that open portion. Every x,y passage still uses Z internally and R itself remains. The minimum stays \(D-\sigma\) and the maximum is at most D. Interior sites off R lose no neighbor unless discarded, and any affected open R site retains both its rail neighbors. The graph's total terminal deficit in the [finite site-deficit theorem](../../astra63/site_deficit.md) is at most
\[
                    2+(\sigma-1)+e_Z=\sigma+1+e_Z .
\]
Here the first two units permit one lost incidence at each terminal below degree two. This is a connected simple dyadic-free subgraph of order strictly below N. The cited additive comparison with its finite dependencies gives
\[
     D\ \ge\ 2(D-\sigma)+1-\lfloor3(\sigma+1+e_Z)/2\rfloor .
\]
Thus \(D\le2\sigma-1+\lfloor3(\sigma+1+e_Z)/2\rfloor\le4\sigma+e_Z\), proving (5). The erased components were charged jointly before using this smaller test. No order of a terminal path was inferred from the number of contacts alone.

## 5. A linear inequality in both prices

For **every** consecutive pair \(a<b\) under the hypotheses of §2,
\[
               \boxed{P\le2a+11(P-b)+e .}                     \tag{7}
\]
If \(g\le W\) or \(P<2a\) there is nothing to prove. Otherwise \(H>2W\), and the middle of Q has \(P-2a+1\) sites. By (2) at most \(W+1\) of them see crossing components.

For each remaining component take the closed interval between its two extreme contacts with the shortest clean passage of §4. For each noncrossing chord take its interval too, with \(\sigma=D-1\ge1\). Each interval has saving \(1\le\sigma\le W\) and contains \(D+1\le5\sigma+e_Z\) sites, taking \(e_Z=0\) for chords. For every subfamily of **vertex-disjoint** intervals the summed saving is at most W. Indeed if it first passes W then the total so far lies between \(W+1\) and \(2W<H\). The selected replacements have disjoint intervals and private open parts in different components, or no open part for a chord. They give one simple terminal path strictly inside the gap.

Choose a minimal subcover of the union of the intervals. Its depth is at most two. Otherwise among three intervals meeting one point the leftmost and rightmost in order of left ends cover the middle one, since no interval contains another. The list splits into two sublists of disjoint closed intervals by alternating in this order. The total number of covered sites is therefore at most \(10W+\sum e_Z\). Each internal Q site needing a third incidence either sees a component or has a chord. Crossing chord ends are outside the middle. The possible original additional bivalent is on Q or in just one component. We obtain
\[
                    P-2a+1\le W+1+10W+e,
\]
as claimed. This implies (3) as a special case. The numerical coefficient here uses the finite site-deficit inequality, not a multiplicative margin, an all-scale exponent, a cap on maximum degree or an estimate on the order of the receiver.

## 6. Scope and checks

Apply (7) inside each **actual 2-connected** maximal series-ring block below N, retaining the possible interior bivalent. It bounds the maximum price using the predecessor and the upper tail at any one gap in that same block. For a last unsupported gap in the [bank comparison](ring_receivers.md) of size larger than the bank width w, (7) gives \(w<g\le a+10W+e\). The exponent on W is one even when w and the gap occur far out in the menu. This does not bound a, W, or the number of physical blocks when one enormous receiver is permitted.

The [Python checks](central_gap_check.py) enumerate the clean passages at a longest path and test offset injection, the induced deficits after discarding components, the single-window bound and the disjoint interval cover. [Receipt](central_gap_check.txt). Fixtures include graphs with short dyadic cycles and additional low sites. The arithmetic condition in the width calculation is tested separately from the site-deficit hypothesis. The script does not reprove the comparison theorem.
