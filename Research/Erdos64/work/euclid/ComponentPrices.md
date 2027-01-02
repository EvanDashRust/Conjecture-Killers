# Paying for a third label with two prices

2 January 2027 UTC. We give an elementary extension of Vivian's terminal price calculation, then two distinct ways to apply maximum-price volume bounds to [CoreProduct](CoreProduct.md). The first payment depends on the number of labels. The second depends on a global label-incidence theorem.

## 1. The endpoint identity

Take a component C off a real site set S in a simple 2-connected one-defect vertex minimum H of order N, with at least two contacts \(L=N_H(C)\subseteq S\). Use all edges meeting C. For distinct true labels x,y write \(A_{xy}\) for the prices of proper paths with nonempty interior in C, and \(k_{xy}=|A_{xy}|\). These are numbers of distinct lengths. The open set may contain the original bivalent.

Take any proper a,b path \(P=(p_0,\ldots,p_M)\). For each \(c\in L-\{a,b\}\) count the internal coordinates i from which c is reachable by a path otherwise off P with open part in C. Denote this set by \(I_c\). Chords to c are allowed. If such an approach costs r, then
\[
                      i+r\in A_{ac},\qquad M-i+r\in A_{bc}.
\]
These are **two separate** paths, each using only the indicated P flank. Their price difference is \(2i-M\). Thus
\[
           |I_c|\le |A_{ac}-A_{bc}|\le k_{ac}k_{bc}.              \tag{1}
\]
Choose just one approach at each coordinate. No independence between approaches is needed. The difference set rather than the product can be preferable for nearly aligned menus.

## 2. A bound on the maximum with a charge for every additional label

Take P to be longest at the indicated pair a,b. Write \(r=k_{ab}-1\). Then
\[
 M\ \le\ (12r^2+1)(r+2)+2
                 +\sum_{c\in L-\{a,b\}} |A_{ac}-A_{bc}|.        \tag{2}
\]
More precisely the sum can be replaced by \(|\bigcup I_c|\). The additional term is **not** multiplied by the number of powered ears or by \(r+2\). A price at another pair need not occur with the same contacts or turns.

Here is the finite argument, spelling out the use of [Vivian 833](https://github.com/EvanDashRust/Conjecture-Killers/blob/a6354acc1a720dfe6d444aa6a77fdf3d1a7019e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-833.md). For every component Z of \(C-V(P)\) with some incidence to a different label c, **all** its P contacts at internal positions belong to \(I_c\). The direct incidences from P to those extra labels have the same payment. Each remaining Z has all exterior neighbors on P, at least two. A tree in Z with one leaf edge per such contact shows that there are at most \(r+2\) contacts. Indeed for tips \(i<j<k\) in P order the savings \(\sigma(i,j)=j-i-d_{\rm tree}(i,j)\) are nonnegative by longestness. They are actual savings in \(M-A_{ab}\), and \(\sigma(i,k)\ge\sigma(i,j)+\sigma(j,k)+2\) by strict pendancy of j. The first tip thus gives strictly increasing savings.

Every such Z except possibly one containing the original defect supplies one powered passage of price at least two between different contacts. If a site sees two contacts use the two incident edges. Otherwise identify all the contacts at a single new site. Every ordinary site in Z keeps its degree, the new site has at least two neighbors, the graph is simple, and the order is strictly below N since there were at least two contacts. Some dyadic cycle must occur, going through the new site. Its two actual contacts were different, or it lifts to the original graph, impossible. This proves the assertion. The identification is used only in this comparison.

Choose one such passage per paying Z and also every chord of P in the proper test. **Omit a direct edge between a and b** even if present in H. Every selected span has positive saving. A powered passage at equality with its span would close to twice its price. Each chord has positive saving by simplicity. The open supports in the family are disjoint. Hence the interval count in Vivian 833 §§2–3 applies, giving at most \(12r^2\) members. In that proof the reference path plus any subfamily has only admissible a,b prices, since a direct edge between the poles was excluded. The two-contact count and the cut induction refer to one physical family, independent of (1).

Every internal P site except possibly the original defect has a third edge. Unless paid by (1), its third edge is a chord or goes to one of the remaining components. Counting at most \(r+2\) sites for each member and the possible exceptional component, and at most one low internal site, proves (2). The proof works when \(r=0\).

In particular, for \(t=|L|\) and \(k=\max_{x\ne y} k_{xy}\ge1\), the maximum M over the entire component satisfies
\[
                             M\le 40 k^3+t k^2.                 \tag{3}
\]
At a prescribed pair one may instead take k over just the pairs meeting a or b. This supplies a witness of price diversity adjacent to either of two given labels, without assuming that the diverse pair is the longest pair. In particular if M is large then
\[
                 k\ge \min\big((M/80)^{1/3},\sqrt{M/(2t)}\big).
\]
The t term cannot be deleted by the difference argument alone. A tree with pendant labels at the internal sites of a long path gives singleton proper pair menus and linear maximum in t. One can add two labels at each path end to keep all ordinary sites full. This is a component test only.

## 3. Summed maximum-price obstruction in a vertex minimum

We use Mabel's [radial_return §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/radial_return.md) here, independently of any conclusion about Broken Chain. For \(s=|S|\ge2\), the total order of components whose **minimum over genuine nontrivial label cuts of their maximum transverse price** is at most J, plus s, is at most \(4^{J-1}s\), for integer \(J\ge2\). To recall the proof, collapse the two color classes within each such component to two separate sites, simplify duplicate edges and add their closing edge. The result is 2-connected by first return to a surviving label after any ordinary deletion. Every through price is at most J in this test and the two-terminal ancestor-tree construction gives height at most \(J-1\) vertices on the open part. Reuse the deletion cost in the **original** H for these forests together, paying S once. No order comparison is made on the folded graph.

Consequently the total size of components satisfying \(t\le t_0\) and having all their pair cardinalities at most k is at most
\[
                              4^{40k^3+t_0k^2}\,s .              \tag{4}
\]
This holds without a regularity or rank assumption at S. With \(s=O(n^{1-\sigma})\), n the physical minimum order and \(\sigma>0\) fixed, all but \(o(n)\) sites off S belong to components where **each** transverse maximum exceeds \(c_\sigma\ln n\) for any fixed \(0<c_\sigma<\sigma/\ln 4\). For \(t=O((\ln n)^{1/3})\) this forces some pair with \(\Omega((\ln n)^{1/3})\) distinct prices. Constants here can depend on the fixed arity coefficient.

If such bounded-arity components have linear mass outside the K of CoreProduct §5, one can assign one high-cardinality pair **per component**, weighing that record by its order. The product construction preserves all options at that pair. It gives common p,q on K with at least this many different prices in each of their two compatible menus, since adding fixed tails is a translation. This does not count the full component order as markers on that particular chosen pair.

## 4. A distinct all-arity estimate for marker pairs

For a stronger conclusion about the **same** pairs as the markers use the additional all-boundary-name input
\[
                      \sum_C |L_C|\le C_0 n^{1-\sigma'}          \tag{5}
\]
for some fixed \(\sigma'>0\) at the selected K. This is the guarded application of [Astra all_boundary_names §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_boundary_names.md) for a power-small deletion. It has the path, fragmentation and other guards there. It is stronger than charging K once, and counts a name anew at every component.

Use [Archimedes SaturatedPairGeometry §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/SaturatedPairGeometry.md) on the actual W of each component. The number of its sites lying on any proper path at a pair with maximum at most J is at most \(100(J+2)4^{4J+6}|L_C|\). In this local application W has the complete set of its true labels. The other components off the original S do not enter the construction. Taking \(J=\lfloor c\ln n\rfloor,\ 0<c<\sigma'/(4\ln4)\), summing and using (5) shows that all such sites together have order \(o(n)\).

Discard these sites **before** fixing a proper request at each marker. At both endpoint families in CoreProduct §5 we now have a linear number of markers such that **every** pair of labels in their own component serving that marker has maximum above J. Give the selected pair its entire proper menu with the same two K tails as the marker passage. This yields the high maximum and the marker at the **same pair**, in possibly different paths. A large price through the marker itself would require more. The per-pair lower bound on the number of prices in §2 can still pay on a different incident pair, or be absorbed by high arity. Neither (4) nor (5) supplies a polynomial lower bound on a single passage.

## 5. Cancellation in a single family of ordered extensions

There is a stronger conclusion for the **total** menu at fixed, possibly remote endpoints. It controls every label arity when the whole contact list can be routed inside one support.

Let K be a physical subgraph of H, with poles \(p,q\in V(K)\), such that completing K by pq gives a 2-connected graph. Use a bipolar ordering from p to q as in [TwoLists §3](TwoLists.md#3-a-prefix-and-an-opposite-entry). For each site x fix an increasing p-to-x path of length \(f_x\) and an increasing x-to-q path of length \(g_x\), using the actual K edges needed for interior sites. Take \(f_p=g_q=0\); \(g_p,f_q\) will not be needed. For any \(x<y\) the two corresponding tails are disjoint by order.

Take a connected open C with **all** its true labels in K and disjoint from K itself. Suppose the total price set
\[
                        B_C=\bigcup_{\substack{x,y\in L_C\\ x<y}}
                                    (f_x+A_{xy}+g_y)
\]
has size at most k. Every one of these prices is a simple p,q path using one excursion and both fixed tails. Fix two **consecutive** labels a,b of C in the K order, and take a longest proper a,b path of length M. For any new label c with coordinate i in (1), both prices now occur with shifts.

* If \(c<a<b\), use \(f_c+i+r+g_a\) and \(f_c+M-i+r+g_b\). Their difference is \(2i-M+g_a-g_b\).
* If \(a<b<c\), use \(f_a+i+r+g_c\) and \(f_b+M-i+r+g_c\). Their difference is \(2i-M+f_a-f_b\).

Thus **all** third-label coordinates together number at most \(2|B_C-B_C|\le2k^2\). The variable charge at the extra label cancels, even though another price with an incompatible route was used to form the difference. Consecutiveness is essential to this two-case argument. By (2), with \(r=k_{ab}-1\le k-1\),
\[
                      \max A_{ab}\le
              (12r^2+1)(r+2)+2+2k^2\ \le\ 40k^3.             \tag{6}
\]
This uses only the written one-defect comparisons and the physical degree guards of §1. No external tail is required to avoid the other **labels** inside K, since these are p,q paths and their only open excursion lies inside C.

For every ordinary site v of C, the partition of its true labels into through-site classes has at least two classes by 2-connectivity. Some consecutive labels are in different classes. Equivalently, if no consecutive pair admitted a passage through v, the relation of failure of a two-fan would connect all labels in a single class. Here is a direct check of transitivity. In the graph on C with the labels used only as sinks, failure at x,y forces a single ordinary site other than v to separate v from both labels, by Menger. A separating label alone would leave the other reachable. For failures at x,y and y,z both separators dominate every v-to-y approach. In their order along such an approach, the earlier one also separates v from the later one, since otherwise one could reach y by its remaining suffix. Thus the earlier one separates v from all three labels. This proves the class assertion. The same argument works at a neighbor of v and when some labels have many approaches.

Applying the through-site estimate in §4 with \(J=40k^3\) now gives the **finite implication**
\[
                  |C|\le 100(40k^3+2)\,4^{160k^3+6}\,|L_C|.    \tag{7}
\]
A many-label loss of a factor t inside the exponential has disappeared. Equivalently, for some absolute \(c_0>0\),
\[
                             |B_C|\ \ge\
                    c_0\big(\ln(2+|C|/|L_C|)\big)^{1/3}.
\]
This is a bound for the size of the union **after** physical extension. It need not hold for the cheapest unshifted pair. In the case of two ordinary labels the shift is constant and no new endpoint case arises.

## 6. Uniformity over the choice of support

For an actual deletion S with (5), the components with \(|C|/|L_C|\le n^{\sigma'/2}\) account together for at most \(C_0 n^{1-\sigma'/2}\) vertices. At every other component, **for every** completed support in H missing C and containing all its exterior sites, and every pole pair and ordered choice of tails therein, the direct price menu has at least \(c_{\sigma'}(\ln n)^{1/3}\) elements. The size screen precedes every choice of support. An aggregate bound on the number of fixed-label pairs has not been used as a simultaneous density claim.

In particular consider the whole-label alternative in [CoreProduct §3](CoreProduct.md#3-low-crossing-load), with K satisfying (5). Drop the exceptional components before assigning weights on a linear marker list. The two selected sides can each be completed by pq, contain all labels of their own components, and are disjoint off p and q. On each side extend the menu of each selected C by these increasing tails inside the full side. Every new left price is compatible with every new right price, and with the original right marker requests, and conversely. Thus the two supports simultaneously give a quadratic marker product and a logarithmic-power lower bound on the number of different **actual prices** per selected component on either side. The ordered tails need not give the original exact p,q price used for a marker, and those different-component menu sizes cannot be added.

For the split-component alternative in CoreProduct §4 the other labels might not be on the required side. Inequality (7) still holds in the whole K for each C and every pair of poles, but using it there could intersect the opposing support. This is the precise simultaneous-use issue left by the result.

## 7. The linear-count input improves the exponent

One can apply [Astra's linear price count §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) on an actual smaller edge set. This imports its ordinary power, tripod, tree and narrow-decoration comparisons separately. Assume the stated \(m\le C_*(k_{\rm excess}+z+1)\) with an absolute coefficient at simple dyadic-free orders at most N, for two connected prescribed vertices and z sites below degree three. No marked-slot or scale comparison beyond the scope of that statement is inferred here.

In §2 retain P, all its eligible chords, and all the components of \(C-P\) with **no** incidence to a label other than a or b, including every edge from those components to P. Drop the other exterior labels and the direct edge ab if present. This is a genuine simple subgraph of H of order at most N. Every a,b path in it is proper and M is still the maximum. All vertices in retained off-path components keep their full original stars. On P the two poles, the original possible bivalent and the positions in \(\bigcup I_c\) cover all potential low sites. Therefore
\[
                   M\le C_*(k_{ab}+3+|\bigcup I_c|).
\]
For consecutive a,b in §5 the same \(2k^2\) upper bound on the union applies. In (6) one can now use \(J=\lceil 6C_* k^2\rceil\), increasing \(C_*\) to at least one. Consequently the replacement for (7) is
\[
                          |C|\le100(J+2)4^{4J+6}|L_C| .
\]
Every lower bound with the cube root of the logarithm in §§5–6 becomes one with the **square root** under this additional premise. This does not replace a growing arity term in a bound on an isolated, independently chosen pair. The cancellation used both extended prices of the same extra approach.
