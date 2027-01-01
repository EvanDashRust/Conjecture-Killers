# Strict serial descent by lengthening some blocks and deleting others

1 January 2027 UTC. This is a smaller-witness test for the [delayed chains](radial_uniform_activation.md) and for any other genuine two-contact chain. The previous [join reallocation](../../astra63/reallocated_joins.md) handles free identifications. The [finite string trade](../../astra63/string_trade.md) compares frequent types through a fixed order. Here the bound is **linear in the largest actual price on an arbitrary selected sublist**, without a bound on block orders or any frequency hypothesis. In particular the constituent changes may all be different. A local consequence forces cycles of length one or two below a power of two at the ports of almost every block carrying a thin-ball geodesic in the regime below.

## 1. Whose minimality is used

Take a finite simple dyadic-free H attaining either the ordinary minimum n or the one-defect minimum N. In the second case require the possible defect outside the chain's open sites. We use only order minimality in the indicated class, never an edge tie-break. In both cases \(|H|\le2N\), by the two-copy construction when needed. Use a genuine two-terminal chain of private blocks in H. The only outside incidences are at its two ends, all open sites have degree at least three, and each individual nonbridge block has order **strictly less than N**. This last condition holds for the genuine clean chains in [the all-order terminal forest](radial_uniform_all.md#7-true-layouts-and-universal-consequences). It is not inferred from \(|H|\le2N\).

There are no consecutive bridges since their joint would have degree two. Keep any outer bridge leads unchanged. Each nonbridge block has bivalent ports in the block, by strict comparison and fullness elsewhere. Let the k nonbridge blocks have individual minima \(d_i\), maxima \(p_i\), orders \(v_i\) and menus \(L_i\). Within the string of these blocks there are \(k-1\) joins, each an ordinary bridge edge or an identification. Let z count identifications. For \(k\ge1\) use adjusted integers
\[
           a_i=d_i+1,\qquad b_i=p_i+1,\qquad c_i=v_i.
\]
The passage menu of this part of the chain is \(-1-z+\sum_i(1+L_i)\), and its order is \(\sum_i c_i-z\). Every adjusted choice is real. The chains may meet other regions of H at the two ends only. We leave the rest of H intact.

As in the previous deletion rule,
\[
                              z\le\min_i d_i.                  \tag{1}
\]
Indeed if \(z\ge d_i+1\), remove that body and rebuild with \(z-d_i-1\) identifications. At least two bodies remain, since \(k-1\ge z\ge2\). The through menu is obtained by fixing its old transit at \(d_i\). Order drops by \(v_i-d_i-1>0\). Each unchanged contact still receives two incidences, and every internal port becomes full. Cycles inside a block are old, and any crossing cycle uses the string once at a price liftable with the identical outside portion. The new graph is in the same minimum class, a contradiction. This argument works at the ordinary minimum even if H contains no defect.

## 2. A linear bound on all admissible increases

For an index i suppose there is a replacement by a connected simple dyadic-free two-pole graph, its poles of degree at least two and every other site full, with parameters satisfying
\[
   d_i'\ge d_i+g_i,\qquad p_i'\le p_i+2g_i,\qquad
                  v_i'\le v_i+2g_i,\quad 1\le g_i\le a_i         \tag{2}
\]
for an integer \(g_i\). Its price menu may differ completely from that of i. It need not occur in H. Only one witness per i is needed. For each \(U\ge1\), let I be any list of such indices with \(p_i\le U\). Then
\[
                   \boxed{\displaystyle\sum_{i\in I} g_i\le K U} .    \tag{3}
\]
The absolute coefficient K uses the [uniform ordinary slope](shared_margin.md#7-connected-poles-and-charged-prices), the unit and linear-cardinality tests and elementary uneven interpolation. The assertion counts even indices appearing just once.

Here is an explicit choice in terms of those constants. Decrease \(0<\nu\le1\) so that \(c_i\ge b_i\ge(2+\nu)a_i\), using \(p_i-2d_i\ge2+\nu(p_i+1)\). By [the chain interpolation proof](radial_uniform_all.md#2-a-chain-interval-with-one-block-of-error) the following entire integer interval is contained in the sum over I of the adjusted menus
\[
                     [\sum_I a_i+CU,\ \sum_I b_i-CU].
\]
Take integer \(C\ge 2+12/\beta\) for the excess cardinality constant \(\beta\) there. In using this fact one can arrange the chosen blocks in their old order with all other choices fixed. No consecutive occurrence in the string is needed.

Set \(\sigma=\nu/(2(2+\nu))\) and \(K=100(C+2)/\sigma\). Suppose \(\Gamma=\sum_I g_i>KU\). Take a sublist P of I whose gain G lies in \([\Gamma/3,\Gamma/2]\), stopping at the first crossing of \(\Gamma/3\), possible since \(g_i\le U+1\le2U\). There are at least two entries of P. On the remaining indices of I the sum of \(a_i\) is at least \(\Gamma-G\ge G\). Select a sublist D of them stopping when
\[
        (1-\sigma)G\le A_D=\sum_D a_i\le (1-\sigma)G+2U .
\]
Then
\[
 \begin{split}
           G-A_D&\ge \sigma G-2U> CU,\\
           \sum_D b_i-2G&\ge(2+\nu)(1-\sigma)G-2G
                               =\nu G/2>(C+1)U .
 \end{split}
\]
Delete the blocks in D and apply (2) at every block in P. Reassemble all remaining blocks by ordinary bridge joins, with the same two outer contacts and any outer bridge leads unchanged. No two rebuilt internal vertices from different blocks coincide. No edge between the two outer contacts is introduced because at least two blocks survive. The required outside degrees are preserved or increased, including at an old possible defect. All internal poles have degree at least three.

The order change is at most \(2G-\sum_D c_i+z<0\), since \(z\le U\) by (1). For any new through choice keep the same old choices off I. The resulting adjusted price from the surviving indices of I, **plus z**, belongs to the old sum on I. Indeed its lower bound is \(\sum_I a_i+G-A_D+z\) and its upper bound is \(\sum_I b_i+2G-\sum_D b_i+z\), so interpolation applies. The added z is exactly the change from \(-1-z\) to \(-1\) in the string rule. Thus every crossing cycle lifts to one old simple cycle of equal price. The matching of adjusted prices is made separately for each crossing traversal. A cycle within the new string is contained in one constituent since all joins are bridges. This gives a strictly smaller witness in the actual comparison class, proving (3). No numerical availability of an unlimited family of smaller witnesses has been assumed.

## 3. Two elementary changes giving unit gain

These criteria for (2) are independent for different blocks. They use only compression of genuine simple paths and cycles.

**Triangle substitution.** In a nonbridge block take either port or any cubic interior vertex lying on every shortest path between the ports. Suppose this vertex lies on no cycle of length \(D-1\) or \(D-2\) for any power of two \(D\ge4\). Replace it by a triangle, distributing its old incident edges to distinct corners. For a port use the remaining corner as the new port. The result has two more vertices. Apart from the triangle itself every cycle using it enters and leaves once, since there are at most three exterior edges. On contraction it becomes one old simple cycle with its cost decreased by one or two. Thus the result is dyadic-free. A port traversal likewise visits the triangle at most once. For a terminal triangle, reaching its new corner after leaving it once already would require a third exterior incidence, impossible. All shortest old traversals must visit the selected vertex. Hence the new minimum rises by at least one and the maximum by at most two. All required degrees are present. This proves (2) at gain one.

**Arbitrary simultaneous substitutions in one block.** Let M consist of the two ports and all cubic sites on every shortest terminal path. For any \(S\subseteq M\) substitute a separate triangle at each member. The replacement passes the internal dyadic test if and only if for every old simple cycle C,
\[
   [\,|C|+j_C,\ |C|+2j_C\,]\cap\{4,8,16,\ldots\}
                    =\varnothing,\qquad j_C=|V(C)\cap S| .       \tag{5}
\]
Indeed the substituted triangles are private and their two prices at each traversal are independent. Conversely a simple cycle using one of the triangles but not confined to it must traverse it only once. This remains true for two adjacent substituted sites. The resulting minimum is the least \(|P|+|V(P)\cap S|\) over old simple port paths P, not necessarily \(d_i+|S|\). To obtain gain \(g_i=|S|\) impose additionally
\[
                |P|-d_i\ge |S\setminus V(P)|
                     \qquad\text{for every such }P.              \tag{6}
\]
Here \(|P|\) counts edges. This check is needed only for paths shorter than \(d_i+|S|\). The maximum and order increase by at most \(2|S|\), and \(|S|\le d_i+1\). Hence this is (2). One may maximize \(|S|\) subject to the finite tests (5),(6) separately at each i, counting empty optima as zero. Inequality (3) bounds the sum of those maxima on the indicated price-restricted sublist. A block failing every such modification must supply an obstructing cycle in (5) for each nonempty S satisfying (6), possibly a different cycle for each S.

The check (6) is essential before using the gain \(|S|\). For instance take a theta graph with branch vertices x,y and internally disjoint paths of lengths \(8,9,13\). Take the two ports at distance one from x and y on the 13 branch. The unique shortest price is 10, using both x,y. Simultaneous triangle expansion at x,y preserves dyadic avoidance since the old cycles have lengths \(17,21,22\), and the nonlocal cycles gain at most four. But the untouched port path of length 11 prevents a gain of two. This is a counterexample to the geometric shortcut on a graph with additional bivalents, not a full ordinary body.

**Attach a new port to a neighbor.** Let t be one port, s the other. If t is on no cycle of price \(D-1\), and has a neighbor x that is not penultimate on any shortest \(s,t\) path, add a new port q adjacent to t and x. The old t is now full. A new cycle is the triangle or an old cycle through \(tx\) extended by one. For a path ending at q, arriving via t adds one to an old price. Arriving via x without using t earlier has the price of the old path via \(xt\), strictly greater than the old minimum by the assumption. If t appeared earlier it was immediately before x because it had only two old neighbors, one being x. This adds two to an old price. Thus (2) again holds at gain one, with just one new vertex.

Consequently, except on the blocks counted by (3), both ports and **every cubic vertex compulsory on shortest paths** lie on actual cycles of length \(D-1\) or \(D-2\) inside their own block. Moreover at a port lacking a \(D-1\) cycle both its neighbors occur on shortest paths from the opposite end. In particular in a bipartite block such a port must have a \(D-2\) cycle and two shortest final choices. This is a necessary condition on general blocks with no bipartite premise.

## 4. A power saving on the total travel at modifiable blocks

Here take the additional [finite all-scale bound](radial_uniform_all.md#1-statement-and-order-convention) with exponent \(0<\delta<1/2\). Put
\[
       p=\frac{\delta}{1-\delta},\qquad
       r=\frac1{2+p}=\frac{1-\delta}{2-\delta},\qquad
                      \mu=1-2r=\frac{\delta}{2-\delta}.
\]
Let W be the order of one such chain, including the two contacts. It has at most two low sites even when viewed separately, and \(W/N\le2\). For the blocks admitting (2), even just with gain one, there are
\[
                 O(W^r)\ \text{blocks},\qquad
                       \sum_{\text{such blocks}}p_i\ll W^{1-\mu}.     \tag{4}
\]
In particular \(r<1/2\). For \(p_i\le U\) use (3), giving \(O(U)\) indices and \(O(U^2)\) total price. Above U take one maximizing path per block, dropping both ends. These paths in blocks are disjoint. If S is the sum of the original maxima and \(U\ge4\), their count is at most \(S/U\) and their retained order sum is at least \(S/2\). Apply the all-scale bound directly to this family in the chain itself, obtaining
\[
                 S\ll W(W^{-1}+S/(UW))^\delta
                      \quad\Longrightarrow\quad
                 S\ll W(W^{-\delta}+U^{-p}).
\]
Take \(U=\lceil W^r\rceil+4\). Then \(W^{-\delta}\le W^{-rp}\) and \(1-rp=2r\), so this costs \(O(W^{2r})\) and at most \(O(W^r)\) further indices. This proves (4). All these estimates refer to the indicated true maximum path in each constituent separately. They impose no circular ordering on the maximizers.

## 5. Application to one thin ball

Take the [thin-ball hypotheses](radial_uniform_activation.md#2-delay-at-one-arbitrary-root) at a 2-connected order minimum H of either class, now with \(0\le s<\mu\). The positive delayed chains there carry \(\Omega(R)\) total **minimum** travel. To check this particular version, the chains discarded for nonpositive reserve have true maximum at most \(O(U_R)\) each by (2) of [the chain calculation](radial_uniform_all.md#2-a-chain-interval-with-one-block-of-error), hence cost \(o(R)\) collectively in that proof. The other losses to active chains, single-block terms and special blocks were already \(o(R)\). On each retained chain, at least half its minimum travel up to an additive constant comes from its nonbridge terms, since there are no successive bridges.

The \(O_A(R^s)\) delayed chains have order sum \(O_A(R^{1+s})\) and all nonbridge terms individually below N. By (4) and concavity the total maxima of all blocks admitting (2) there cost \(O_A(R^{1+s-\mu})=o(R)\). Thus \(\Omega(R)\) of the geodesic travel remains on nonbridge terms satisfying **both** necessary conditions of §3. This is a statement about actual cycles at the indicated sites in their own blocks, not about joint insertion of those cycles on one route.

At \(s=0\) there are even \(\Omega_A(R)\) such terms of bounded order. Indeed the estimate for S above on the bounded number of chains first discards \(p_i>U\) at arbitrarily small relative cost by choosing U sufficiently large in terms of A alone. Since each other term costs at most U, a linear number remain. Discard also the terms above a sufficiently large order cap using the total order sum. A chain containing any remaining block has at most U identifications by (1). Apart from \(O_A(1)\) further terms, both neighboring joins are consequently paid bridges. Taking one of the certified internal cycles in each retained term gives \(\Omega_A(R)\) disjoint actual bounded cycles of lengths one or two below powers of two, with **a port on each cycle**, along this one serial system. No outside contact has been charged once per incident edge.

This still allows the two near-power alternatives to occur together on many consecutive ordinary constituents. The remaining case of a sequence meeting those conditions is open. The argument eliminates the cases admitting enough of the explicitly stated order-improving changes.

## Controls

Run `python -B radial_uniform_serial_check.py` with NetworkX. [The geometric check](radial_uniform_serial_check.py) compares actual prices and cycle sets before and after simultaneous substitutions, tests the fixed-neighbor option, and checks the removal inequalities. [Receipt](radial_uniform_serial_check.txt). These are finite controls, allowing other low sites in the fixtures. No example of a full order-minimal counterexample is supplied.
