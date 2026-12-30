# Positive-offset comparisons on the residual chain

30 December 2026 UTC. The first section is a physical comparison. The rest is a numerical obstruction. In particular the comparison does not imply that any bipartite graph with the stated deficits exists.

## 1. A fixed positive even comparison

In an unbounded denial sequence of [the chain reduction](half_linear_prices.md), the one-defect order N is infinite. Alternatively use just those comparisons below that fit strictly below N. A nonunit plain cap has menu \(A_i\) including its two leads. Its interior has distinct bivalent terminals, all other sites full. Copies may be used when the order license permits.

At any three such caps, the following tests hold:

* For some two of the three, \(A_i+A_j+\delta\) contains a dyadic with \(\delta\in\{1,2\}\).
* With a possibly different pair the same is true with \(\delta\in\{2,3,4\}\).

For the first test join a hub to the three sites of a triangle by the three full caps. For the second join corresponding sites of two disjoint triangles in the same way. All degrees are full. Any dyadic uses exactly two full caps because neither a cap nor a triangle contains a dyadic, and a simple cycle crosses the cut in an even number of the three cap passages. The other portions cost one or two on each triangle.

If there is a forced odd step then one can require **positive even** offsets in a fixed finite set. Indeed take the bipartite subgraph W with four bivalents from the [parity condition](half_linear_prices.md#6-the-only-possible-parity-change). While two bivalents are adjacent, remove them. Their other neighbors are distinct by bipartiteness. Each such neighbor is cubic, for otherwise the remaining deficit is too small or the result contains a leaf by [the shore calculation](capacity_shores.md). There are still at least two edges, since the original high sites guaranteed on both sides by [the rainbow bound](capacity_rainbow.md) persist. Thus the final subgraph \(W_0\) still has four bivalents, now independent.

Choose three of these sockets. Join them to one fresh hub by the three full caps. If there is a lone socket among these three of its color, replace the lead at that socket by identifying the corresponding cap terminal with it. This graph is simple and all sites are full apart from the fourth bivalent. The only possible dyadic traverses exactly two caps and a simple socket path in \(W_0\). The added offset above \(A_i+A_j\) is that path's length minus one at a mixed-color pair, and that path's length at a same-color pair. These numbers are even and strictly positive by independence. This tests all assignments of three caps, with the same fixed \(W_0\). The hub and sockets are genuine contacts, each used once in a cycle.

In fact each socket pair in \(W_0\) has at least two path lengths. Here is a proof using only the four-deficit inequality. The graph is connected, since each component requires at least four units of deficit. If there is a cut vertex v, split its components into two nonempty groups and restore v on each side. The resulting bipartite subgraphs have at least two edges each by the minimum degree away from v. Their total deficit is at most \(4+2+2=8\), so both must be tight. Tightness would require degree one at v in both, impossible. Thus \(W_0\) is 2-connected. If all paths between the specified pair have length a, take two internally disjoint such paths. A chord, or any outside path meeting both at equal distance from the first end, violates the common length (a chord shortens one path). More generally there can be no cross path of positive length h between their internal positions p,q, missing the two paths internally, since the two crossed traversals have lengths \(a+h\pm(p-q)\).

To finish the argument in this bipartite graph, the two rails split it into separate sides. Each off-rail component can have internal contacts on at most one rail by the crossed test. A component touching only the two ends cannot occur since both terminal degrees are exhausted. Every side starts and ends with exactly one edge. If \(a\ge3\), remove those two edges and their exterior ends from either side. The remaining graph has two distinct tips, with all but possibly the tips and some of the original nonterminal bivalents full. Each side separately contains a bipartite graph with an edge after the removal and hence needs at least four deficit units. The two tips can account for two new losses on that side, so at least two of the original nonterminal bivalents must have been there. The sides are disjoint off the terminals and only two nonterminal bivalents exist. If \(a=2\), the original two rails give a square. Thus the path lengths do vary in the bipartite graph needed here.

## 2. The extended numerical test

We modify the [checksum example and its large-menu extension](checksum_alignment.md). The following conditions can all hold as \(m\to\infty\) on the same plain arithmetic sequence with \(o(n)\) deleted sites:

1. Every actual forward test, for all choices of interruption prices 1 or 3, avoids powers. Prices have maximum \(o(n)\), cardinality at least a fixed positive fraction of the maximum, and largest gap \(o(\max A_i)\) including the gap from zero. The four reverse offsets, a power \(P\), a price \(Q_i+1\) and a unit change are present.
2. For every price menu \(A_i\) and \(1\le t\le m\), some \(D-t\) belongs to \(A_i\), D a dyadic depending on the test.
3. For **any** two sites, including repetitions, \(A_i+A_j+t\) contains a dyadic for all but at most one of \(1\le t\le m\). For any three sites and any **fixed** such t, some pair attains this t. Consequently all three physical tests in Section 1 are passed once m exceeds the fixed offsets.

These are abstract sets of prices. No template with an arbitrary number of caps or with unbounded offsets is asserted to work.

## 3. Tags and two bands

Use exactly the 16-cell construction at the end of [the earlier example](checksum_alignment.md#extension-with-large-menus). Thus \(n=mP\), \(u_i=2b_iP+2y_i\), \(0\le y_i<P\), \(x_i=u_i+3d_i\). Number the absolute cells \(c_i=0,\ldots,8m-1\) before taking residues. The switch count \(d_i\) is constant on each cell. For \(i<j\) write \(k=d_j-d_i\), and retain all forward displacements \(x_j-x_i-2l,\ 0\le l\le k\). The large power P is chosen last.

We use two disjoint ranges of binary bit positions called bands, the first below the second. In band a pick a power \(T_a\); \(T_1\) is the least power above \(m^2\). Use bit positions above \(\log_2 T_a\) and strictly below a ceiling \(R_a\) in that band. After the first construction choose \(T_2>2^{R_1+10}\). After the second choose \(P>m^2 2^{R_2+10}\). These choices involve no circularity. Tags in one band depend on \(T_a\), m and the cell index, never on its own \(R_a\) or on P.

Variable offers will have the form \(2q+\eta\) at i, with \(q=2^s\) at a designated position s in the band and
\[
       \eta\in\{-m,\ldots,-1,1,2,3\}.
\]
Give the offer a label \(L=(c_i,y_i\bmod T_a,\eta,\ell)\) with an optional role \(\ell=0,1\) to distinguish copies. In that band declare two labels incompatible if their records can be in order \(i,j\), and for some reduction l
\[
           2(r_j-r_i)+3k-2l+\eta_i+\eta_j
                                    \equiv0\bmod 2T_a,          \tag{1}
\]
where r denotes the low residue. At a common cell allow both orders and \(k=l=0\). **In the first band only**, perform this incompatibility test just at common cells. No label is incompatible with itself since \(0<|\eta|<T_a\). The resulting graph of labels is finite before choosing the band's ceiling.

## 4. Binary checks

The following checks are designed independently in each band. Index coordinates by all labels and all incompatible edges. At each coordinate use the additive group \(E=\mathbb F_2^h\), with one specified nonzero element e. Choose h large enough that
\[
       |E|\ge m^{10}(1+\#\text{coordinates})^3 .
\]
Each label prescribes zero on its own private coordinate. At an edge coordinate let its two incident labels prescribe respectively zero and e. Thus two distinct compatible labels constrain disjoint coordinates. A vector v in the product group is allowed when it never has value e on an edge coordinate. Such vectors span the product group, since a single coordinate excluding e still contains a spanning set.

At separated bit positions s place every allowed vector v many times. Write
\[
                  f(y)=\sum_s\operatorname{bit}_s(y)v_s .
\]
This checksum is uniform in the whole product group on a uniform complete bit range, by the spanning property. At the first band only, each v is repeated in both versions \(b_s=0,1\), and use one extra bit check
\[
             g(y)=\sum_s\big(b_s\operatorname{bit}_s(y)
                                      +\operatorname{bit}_{s+1}(y)\big)
                                                          \pmod2 .
\]
Make the repetition counts sufficiently large that for all but a \(1/m\) fraction of words, every first-band version occurs somewhere with the bits \(s,s+1\) equal to \(1,0\) in that order. This follows by the union bound with failure \((3/4)^r\) at r repetitions. The weighted positions are separated by gaps of at least three. After fixing the list sizes make all these gaps, and the gap after the last position through \(R_a-1\), sufficiently long that except on a fraction \(1/m\) no gap is all ones or all zeros. Include just the unweighted positions of f when testing a gap. Each such interval has probability \(2^{1-\text{length}}\) of failure. We can and do leave the bits through \(1+\log_2 T_a\) below the first weighted bit.

In every cell discard the preceding exceptions, and discard the following:

* \(f(y)\) has value zero or e in any edge coordinate. The probability is bounded by twice the number of edges divided by \(|E|\).
* \(y\bmod T_a\) lies within \(30m\) of either end of its residue interval.
* The unshifted position lies within \(100\,2^{R_2}\) of a cell boundary.

The cost is \(o(n)\) since the cell size is a multiple of the entire bit range and P is sufficiently large. We can enlarge P to ensure \(2^{R_2}/P=o(1)\). No surviving word overflows or underflows its band under addition or subtraction of a designated q. On the second band,
\[
                    f(y+q)=f(y-q)=f(y)+v_s .
\]
Only the bit at s among weighted positions can change, since a carry or borrow stops in the intervening gap. On the first band use **only** positions with the indicated \(1,0\) pattern and with \(b_s=g(y)\). The same formula then holds, with \(g(y-q)=0,\ g(y+q)=1\).

Offer every variable price for which the new f value meets its label prescriptions, subject to those first-band rules. One label at one site can be met by prescribing \(v_s\) on its constrained coordinates, since no required edge value of \(v_s\) can be e after the discard. For any two distinct compatible labels at any two sites in the second band, one v simultaneously meets both sets of prescriptions. No bit pattern is required there. In the first band the same statement holds if both words agree on all the first-band weighted bits and their immediately following bits. Use the common required value of \(b_s\) and the guaranteed pattern. One-site negative offsets follow immediately, as do \(Q_i+1\) and the unit step using the compatible labels at offsets 1 and 2 with a common q.

## 5. Forward exclusions

Suppose two variable prices in the same band give a power. Then
\[
 y_j+q_j=y_i-q_i+D-(b_j-b_i)P-t,\qquad
 t=(3k+\eta_i+\eta_j)/2-l,\quad |t|\le20m,
\]
where D is half the cycle price. It is a power divisible by \(T_a\) because both q values exceed \(2T_a\). Thus (1) holds. The subtraction of t changes no weighted bits nor any of the bits in the high gaps, by the low-residue discard. If these are first-band offers at **different** cells, then D exceeds \(2^{R_1}\) by the physical boundary trim. The equality would give the same first-band g on its two sides, whereas the two values are 1 and 0.

In all other cases the labels are incompatible. At their edge coordinate the two f values differ by e. But adding D modulo P changes the first f value by zero or a single allowed vector. Indeed after subtracting \(q_i\), no gap above a weighted position has become all ones. If a borrow was necessary its stopping one was in the gap immediately above that position and has become zero. A carry from adding D therefore cannot cross two weighted positions. These observations also apply when D reaches or exceeds P, in which case no change occurs modulo P. This rules out every same-band forward hit.

For the different-band case, in band a let \(Z_a\) consist of words modulo \(2^{R_a}\) whose f value is zero on **any** private label coordinate. Its fraction is at most the number of labels divided by \(|E|\), hence at most \(m^{-10}\). Both \(y_i\pm q_i\) of every offer in band a belong to \(Z_a\) modulo \(2^{R_a}\). At any hit between bands the larger q and D would be divisible by \(2^{R_1}\). Therefore the y coordinate of the second-band site must be within \(20m\) of \(Z_1\) modulo \(2^{R_1}\), in either order. Discard all sites at these residues at cost \(o(n)\), retaining the advances as usual.

Now include the same four fixed prices and the large-menu extension of the earlier example. The cell buffers and the positive-density count there still hold. The two sparse sign lists \(x_i\pm(2q_i+\eta_i)\) together have size \(O(nm^2/m^{10})\), by the two \(Z_a\) bounds, \(O(m)\) values of the coordinate drift and \(O(m)\) offsets. The endpoint buffers prevent any overrun in y. Possible hits with fixed prices require only \(O(m\log m)\) translations of these lists, so deleting all such fixed-price sites costs \(o(n)\). At each site possible hits with added bulk prices require the same number of translations and hence cost \(o(P)\) prices, since \(n=mP\). All forward exclusions and the cardinality and gap assertions follow.

## 6. Reverse hits

Take any \(1\le t\le m\) and choose two allowed offsets summing to \(-t\). For \(t=1\) use \(1,-2\), and otherwise split \(-t\) into two negative terms as equally as possible. Use different role indices. If the two second-band labels are compatible, the common q from Section 4 gives summed price \(4q-t\) as wanted.

For distinct cells, incompatibility in the second band means the two y residues differ by at most \(20m\) in circular distance modulo \(T_2\), by (1). The first-band low-residue discard then implies agreement in **every** first-band weighted position and its following bit. Indeed the displacement of at most \(20m\) cannot cross a multiple of \(T_1\). The first-band labels at distinct cells are always compatible, so a common q works there.

For a common cell, incompatibility in the second band requires
\[
                      2(y_j-y_i)\equiv\pm t\bmod 2T_2.
\]
At most one \(t\in[1,m]\) can satisfy this at a fixed pair. For any fixed t, three residues cannot satisfy it pairwise, since summing the three signed differences gives an odd multiple of t of magnitude at most \(3m<2T_2\). This also covers repeated sites. Thus every triple has the asserted pair hit, and each pair admits a hit for at least one offset from any two distinct fixed choices.

All area estimates count integer sites, and all repeated choices within one test use a single offered price at each occurrence. The argument is written and does not claim a physical realization or a formal verification.
