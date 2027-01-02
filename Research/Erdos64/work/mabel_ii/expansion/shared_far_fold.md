# Far excursions through a common deleted set reduce to thin ordinary branches

2 January 2027 UTC. This concerns the residual outside the union of paths between retained terminals after deleting a transversal. In the part with different attachment sites, merging all the deleted labels is legitimate on almost every **individual** group. The conclusion will keep the distinctions between their true labels when making comparisons across groups. A subsequent [depth calculation](shared_far_depth.md) addresses long private excursions even with both end prices cheap.

## 1. Actual groups

Take K simple, 2-connected, dyadic-free, of order \(n\le 2N\) with the strict one-defect comparison below N. Suppose \(n=h^{O(1)}\), with \(h\to\infty\), and there are z sites below degree three in K. Let A be a set of order \(\Theta(h)\) of terminals. Use a deleted set Q and a connected subgraph C of \(K-Q\). Consider distinct pairwise disjoint nonempty connected open groups \(U_i\) off C and Q. Assume every exterior neighbor of \(U_i\) is its own vertex \(a_i\in C\) or belongs to Q, with \(a_i\) an actual neighbor. Use the induced subgraph in each open group. Take **distinct** \(a_i\). The set \(Q_i\) of its actual Q neighbors is nonempty by 2-connectivity, provided the complement of \(U_i\cup\{a_i\}\) is nonempty, as assumed.

Use
\[
     z=o(h),\qquad |Q|\ln(2n)=o(h),\qquad
     p=\operatorname{circ}(K)\le h^{1.05}.
\]
The first reduction costs \(O(1+z+|Q|\ln(2n))\) groups. For the small-price assertion also use the [fixed-power rank inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on K.

For all but the indicated number of groups, merging \(Q_i\) to one site y in the graph of **only** the edges meeting \(U_i\) gives a connected simple dyadic-free graph B of strict order, full off \(a_i,y\), with degree one or two at each of \(a_i,y\). In particular \(|Q_i|\le2\).

First omit groups containing a K-low site and groups with \(|U_i|+3\ge N\). The latter cost a bounded number since \(n\le2N\), with bounded n harmless. A new parallel edge in the fold gives a two-edge passage between two different Q labels. A new dyadic cycle there must meet y and gives a passage of that power between two different Q labels, as return at the identical label was already forbidden. These passages can use \(a_i\) internally. At every power the chosen passages project to a simple dyadic-free graph on Q. Equal pairs would double, and a dyadic circuit would lift with the common power multiplier. All open parts are disjoint and miss Q, using the different \(a_i\). Since \(|Q|<N\) at large h, at most \(2|Q|\) such edges occur at a power by 2-degeneracy. Sum over powers through n, counting two as well. In a successful fold one end cannot have degree at least three, since then either the opposite end is already adequate for the one-defect comparison, or pruning that opposite leaf gives the contradiction. No incidences at \(a_i\) from inside C, or between it and Q, entered this comparison.

## 2. The cheap prices retain their own physical labels

On the actual labels \(\{a_i\}\cup Q_i\) make the graph of proper passages through \(U_i\) of length at most s. Write \(\tau_s(K)\) for the codimension of the short cycle span. Then at most
\[
                              |Q|+\tau_s(K)                     \tag{1}
\]
groups have a disconnected graph of these short pairs. This count needs neither a successful fold nor an incidence cap.

Indeed for each such failure take a short-pair component missing \(a_i\), choose one \(q_i\) there, and use the parity of the incidences from \(U_i\) to that component. This vanishes on every short generator by splitting at successive label visits. Take a proper path from \(a_i\) to \(q_i\), with no cost constraint. For two choices with the same \(q_i\), these paths and a connection in C between the two attachment sites form one simple cycle. Its parity vector on the failed groups has ones at exactly these two coordinates. Thus those vectors span dimension at least the number of failed groups minus \(|Q|\), proving (1).

Take \(s=\lceil h^{1/20}\rceil\), for instance. The fixed-power rank bound at high fixed exponent makes \(\tau_s=o(h)\) since \(n=h^{O(1)}\), with any fixed logarithmic losses in its low-site term absorbed by s. Discard these failures too. On a remaining group, for **every** \(q\in Q_i\) there is a proper passage from \(a_i\) to q of price at most \(2s\). Indeed in the two-label list \(Q_i\) both labels have just one incidence. If a short-pair route uses an intermediate Q label, its two incidences there use the same foot, so remove the backtrack and erase loops in U. Keep the true end incidences, giving the desired proper passage.

Also \(K-U_i\) is connected on the remaining groups, since every component of that complement needs at least two of the at most three contact vertices by 2-connectivity. Thus the true maximum \(p_{iq}\) of the proper prices at \(a_i,q\) is at most p by closing externally. All prices of the folded B between its poles occur at one or the other of these **actual** pairs. Write \(A_{iq}\) for the proper menu at a single pair, not their union. The graph giving \(A_{iq}\) keeps all sites in \(U_i\) and just the two end labels with their incidences. It is connected, and has at most three sites below degree three, since at most one other incidence was dropped.

Consequently the [block bisection calculation](cell_turns.md#2-the-hypotheses-on-the-physical-cells) and [two-thirds gap estimate](expander_metric_optimal.md#1-result) give the uniform bound
\[
                    \max\operatorname{gap}(A_{iq})
                                 \le h^{0.70+o(1)} .             \tag{2}
\]
For clarity use the ordinary pair test in this connected graph, with bisection at \(h^{o(1)}\) by applying [the damage result](metric_damage.md#4-application-to-damage) separately on each nonbridge block with its own low count.
 A newly low joint costs a separate hanging component with an original low site by strict comparison, so every block has bounded low count. Both paths in a bisection use the same chain of blocks. There is no need to use the paths in a physical graph in which the distinct Q contacts have actually been identified.

## 3. The high-contact case at compact attachment sites

Suppose now the number of original groups is \(\Omega(h)\), with \(a_i\) all within \(h^{0.74}\) of A in K and
\[
                          d_C(a_i,a_j)\le h^{0.74}
\]
for every pair. Assume each \(U_i\) contains a site \(v_i\) at K-distance at least \(D=h^{0.8}\) from A. One may use smaller powers with room in the exponents below. On every remaining group
\[
                      d_B(v_i,\{a_i,y\})\ge D-h^{0.74}-2s .
                                                                    \tag{3}
\]
Indeed each actual Q neighbor of that group is near A by §2. Up to reaching a first end the path from \(v_i\) is a real K path to that end or one of its actual labels.

Put \(w=\lceil h^{0.76}\rceil\). Apart from at most \(|Q|\) further groups,
\[
                     \boxed{\operatorname{width}(A_{iq})<w
                              \quad(q\in Q_i).}                 \tag{4}
\]
Width is the difference of the end prices of a consecutive integer interval, at one fixed actual q.

To see this, if two groups at the same label q support such intervals order them so that \(p_{iq}\le p_{jq}\). Use an interval \([l,u]\) of width at least w in the first. Add the **entire** menu of the second, whose gaps are below w by (2). With a fixed simple path of price \(e\le h^{0.74}\) in C between the two different bases, all prices in
\[
                   [l+\min A_{jq}+e,\ u+p_{jq}+e]_{\mathbb Z}
\]
occur on simple cycles through q. The interiors of the three pieces are disjoint.
 The upper price minus twice lower is at least \(2w-4s-e>0\), by \(p_{jq}\ge u\). This forces a dyadic. Assigning one offending label to each failing group therefore proves (4).

Compactness can also be required just on each list with a common q, with the short joining paths avoiding the open groups in use and q. The entire reduction from §1 to §3 still works for a sequence with a different exponent \(\lambda\in(0.70,0.8)\) in place of \(0.76\), provided the distance and connector bounds are \(o(h^\lambda)\) and the other margins remain valid.

## 4. An available way to get compactness

Consider the [robust terminals and actual induced support](width_support.md#1-a-small-induced-support-for-the-new-terminals) with \(p\le h^{1.05}\). Thus the support has order at most \(h^{1.575+o(1)}\) and its A terminals have the stated retention at cost \(O(\log^3(2h))\) per deletion. Suppose \(|Q|=O(h^{1-\epsilon})\) for some fixed \(\epsilon>0\). In \(K-Q\) take C to be the through core of the surviving A in its majority component, including every site on any simple path between different such terminals. Take as \(U_i\) the distinct components off C there with just one C joint each. The compactness in §3 follows after discarding \(o(h)\) groups if there are \(\Omega(h)\) disjoint paths of length at most \(h^{0.72}\) in C from their different joints to different surviving terminals, and one restricts to these linked groups. The shorter paths here are an additional condition.

Here is the diameter check. In the support minus Q delete \(o(h/\ln^3(2h))\) further sites so that each remaining component has intrinsic diameter below \(3h^{0.70}\). In any current component center consecutive distance layers at an arbitrary site. For some radius below \(h^{0.70}\), the next layer has order at most \(4\ln(2n)/h^{0.70}\) times the closed ball.
 Otherwise the ball would outgrow n by multiplication, as \(n=h^{O(1)}\). Keep this ball separately, delete the next layer and continue elsewhere. All the balls are disjoint, of internal diameter at most \(2h^{0.70}\). The total deleted within this step is at most \(h^{0.875+o(1)}\). By retention, all but \(o(h)\) A terminals lie in one of the balls. Between two of them take a shortest path inside it. Being an A-return in \(K-Q\), it lies in C. The two short assigned links to these terminals give the desired distance bound on their joints after erasing loops. Distinct terminal endpoints suffice to account for every omitted assignment.

The analysis does not equate arbitrary joints with these linked compact ones. Nor does (4) restrict the width of the **union** of the two lists at a folded terminal. All subsequent width arguments must preserve the correct end label. [Finite checks](shared_far_fold_check.py) and [receipt](shared_far_fold_check.txt) verify the label projection, the short join, and the price overlap.
