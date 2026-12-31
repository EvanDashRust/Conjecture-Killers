# Long disjoint paths based on an ordinary shortest route

31 December 2026 UTC. This tests the width at **the shortest terminal distance**, which can be much smaller than the maximum price or the logical circumference. The new point is that one can cut at a sublinear number of vertices even when those vertices have arbitrarily many neighbors. One need not spend all of their incident edges. The conclusion involves paths of macroscopic length on **one shortest route**. Endpoints away from that route are allowed in part of the result.

## 1. Physical statement

Let G be a finite simple connected dyadic-free graph strictly below the one-defect minimum N. Use the set A of all simple path lengths between specified distinct s,t, and write
\[
  d=\min A,\quad p=\max A,\quad
  w=\max\{b-a:[a,b]_{\mathbb Z}\subseteq A\},\quad
  E=\max\{b-2a:[a,b]_{\mathbb Z}\subseteq A\}.
\]
Let L be the maximum length of **any** simple path of G. Write z for the number of vertices of degree below three. Assume \(d\to\infty,\ z=o(d),\ w=O(d)\). There is an absolute \(\delta>0\) such that if
\[
                             E\le\delta d,                      \tag{1}
\]
the following hold. This includes the case \(w\le(1+\delta)d\), since \(E\le w-d\), as well as failures of V or W with \(w=O(d)\). Take **any** shortest path P between the prescribed ends. Use the coordinate \(f(v)=\operatorname{dist}_G(s,v)\), so its values along P are \(0,1,\ldots,d\) and it changes by at most one on an edge.

* There are \(\Omega(d)\) **vertex-disjoint** paths starting at different vertices x of P, disjoint from P after their first vertex except possibly for their final vertex y, such that
\[
                              |f(y)-f(x)|\gtrsim d.              \tag{2}
\]
In particular \(|G|=\Omega(d^2)\). Either a linear subfamily ends on P, or one can keep a linear subfamily ending outside P. The latter are long actual paths without a claimed return.
* There are also \(\Omega(d)\) **edge-disjoint** ears with both ends on P in two separated subintervals of P, each with end separation \(\Omega(d)\). They may share vertices. These need not be the paths of the first assertion.
* For every fixed \(\epsilon>0\), if \(L\le d^{2-\epsilon}\), all but \(o(d)\) of the disjoint paths in the first assertion must end outside P. In this regime the long ears of the second assertion require a cut of \(O_\epsilon(d^{1-\epsilon/2})\) vertices carrying \(\Omega(d)\) incidences, for \(0<\epsilon<1\). In particular at bounded degree \(L\ge d^{2-o(1)}\) under (1).

The asymptotic constants in the path assertions may depend on the upper bound for \(w/d\). All statements can instead be used as alternatives along subsequences. There is a logical version in §5.

## 2. An independent-section argument

We record exactly the contradiction that will be used twice. Fix a sufficiently small constant \(\gamma>0\) from [the damaged margin](damaged_margin.md) so that maximum is at least \( (2+\gamma)\) times minimum less a constant times the total positive degree deficit. Use \(0<\delta<\gamma\), for example \(\delta=\min(\gamma/4,1/4)\). Suppose for every fixed sufficiently large integer k we have the following, on a sequence, allowing further subsequences with the same bounds on \(w/d\) and (1).

1. There are k vertex-disjoint connected subgraphs \(F_i\), each containing a subpath of P of length \(d_i=(1-o(1))d/k\). Their intersections with P are exactly the indicated sections, and the subgraphs may be used independently between the respective section ends. Each has \(o(d)\) vertices of degree below three, measured **in the subgraph**.
2. The s,t paths are obtained by replacing those sections on P and keeping all remaining edges. Thus the intervening fixed part has price \(d-\sum_i d_i\).

Write \(A_i\) for the menu in \(F_i\) and \(p_i=\max A_i\). The minimum is \(d_i\) by geodesicity. For fixed k each \(p_i\ge d_i\) dominates the damage. By the [linear ordinary count](linear_terminal_unbounded.md) and [the through-core unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), eventually
\[
 |A_i|-1\ge c p_i,\qquad A_i\text{ has a unit pair},\qquad
 p_i\ge (2+\gamma)d_i-o(d)
\]
for an absolute c. In the last bound the total positive deficit is at most three times the low-site count. All tests are on genuine subgraphs strictly below N.

The [independent list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) gives \(\sum_i\min(p_i,w)\le Cw\), and only a bounded number of \(p_i>4w\). Here \(w\ge1\) eventually by the unit pairs. Thus for fixed \(0<\eta<1\), the number with \(p_i>\eta d\) is \(O(1+w/(\eta d))=O_\eta(1)\), independently of k. Hold these sections at their minima. Of the remaining sections let
\[
                 W=\sum(p_i-d_i),\qquad K=\sum(|A_i|-1).
\]
They satisfy \(K\ge cW\) and \(W\ge (1+\gamma)(1-O_\eta(1)/k)d-o(d)\). Applying [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) with height \(\lceil\eta d\rceil\) after subtracting the minima gives an interval in A from at most \(d+C'\eta d+O(1)\) to at least \(d+W-C'\eta d-O(1)\), with absolute \(C'\). First take \(\eta\) sufficiently small, then k sufficiently large, to obtain \(E>\delta d\). Rounding changes only bounded amounts. No interval location on the whole menu of a discarded section was used.

## 3. Vertex-disjoint escapes without a degree assumption

Suppose for each fixed \(\rho>0\) there are only \(o(d)\) disjoint paths as in (2) at threshold \(\rho d\). This is the relevant negation after diagonal subselection if no uniform positive coefficient works. Divide the P coordinates into k successive disjoint bands \([a,b]\), with lengths differing by at most one. For each choose as source the middle P interval
\[
                           a+\lambda d\le f\le b-\lambda d
\]
and as target the set of **all** G vertices with \(f\le a\) or \(f\ge b\), including those on P. Here \(0<\lambda<1/(4k)\) is fixed at first.

The maximum number of disjoint source-to-target paths is \(o(d)\). Otherwise take at least \(c_1d\) such paths. Since the total number of P visits is at most \(d+1\), at least half have boundedly many visits. Split each such path at **every** visit to P. One piece changes f by at least a fixed positive fraction of d by the triangle inequality, and it is one of the paths in (2). Choosing one per path contradicts the assumption. Thus a vertex cut S of size \(o(d)\) exists by Menger, allowing cut vertices at either end.

Take every component of \(G-S\) containing a surviving source site. Include all its vertices, and **restore each of its outside neighbors in S** with all edges into the selected components. Those neighbors are in \([a,b]\) since f is integer and 1-Lipschitz and every selected component lies strictly between a and b. Include the entire P section from a through b. The union is connected, lies in that band, and each site outside S and the two P margins has its full G star. Consequently the number of low sites is at most
\[
                             z+|S|+2\lambda d+O(1).
\]
No site in S has been charged according to its degree. The selected graphs for different bands are disjoint even if the cuts originally overlapped elsewhere. Let \(\lambda\) decrease sufficiently slowly for each fixed k, giving exactly the subgraphs of §2. This proves the first assertion.

## 4. Ear cuts and true rung combinations

Suppose for every fixed \(\rho>0\) that only \(o(d)\) edge-disjoint P-ears can run between two P intervals separated by \(\rho d\). This assumption may be taken uniformly over the positions of those intervals. For any fixed integer l partition P into l disjoint consecutive intervals. For every pair of nonadjacent intervals take an edge cut of size \(o(d)\) hitting all P-ears between the two. Indeed use all vertices off P, permit just the incidences from these vertices to the two intervals and any direct edges between the intervals, contract each interval to its own endpoint **without merging parallel edges**, and apply the edge form of Menger. An ordinary simple terminal path there opens as an ear. Delete the union of the cuts. No P edge need be deleted, since all tested intervals are separated.

Now every connected off-P component still incident with P attaches within at most two neighboring intervals. Otherwise it would give a surviving ear. Its span is at most \(2(d+1)/l+2\). Keep the cuts \(o(d)\) in total while letting l grow sufficiently slowly, so the maximum span is \(o(d)\). A chord would itself be a shortcut on P, so none exists. For the k equal sections of §3 keep the P sections and all components with nonempty attachments confined to a single such section, with all their surviving incidences. Components crossing section boundaries cost only \(o(d)\) sites of each P section since they meet P only near its ends. All other new losses are at endpoints of deleted edges. These connected graphs contradict §2. This proves the second assertion.

For the last assertion consider r **vertex-disjoint** P-ears going between two fixed intervals separated by \(\rho d\), now with no cuts made. They are rungs on two disjoint rails. [The two-order traversal](almost_linear_rungs.md) gives a simple path between the ends of the first rail using \(r^{1-o(1)}\) whole rungs as r grows. Thus
\[
                             L\ge \rho d\,r^{1-o(1)}.
\]
This is a statement about **an arbitrary path**. Its ends are not necessarily s,t. For example in a nested ordinary ladder with both prescribed ends at the same end of the ladder, a long zigzag along the ladder need not extend to a simple path with the prescribed ends.

If \(L\le d^{2-\epsilon}\), \(0<\epsilon<1\), we have \(r=O_{\epsilon,\rho}(d^{1-\epsilon/2})\). Every disjoint family of ears satisfying (2) can be split into a bounded number of such lists by a fixed fine subdivision of the P coordinates. For the two intervals giving the edge-disjoint family take a vertex cut by Menger, this time allowing P vertices in the intervals themselves, using the graph off P with those terminal incidences and without contracting the terminals. It meets every ear between the intervals, so its total degree is at least the size of the edge-disjoint family. At bounded degree this is impossible, proving §1. In fact one only needs the sum of degrees of every such small vertex set to be \(o(d)\).

## 5. Logical version without the signed test

Work in **any** opened rigid atom below N with marker omitted, or a connected subgraph of it with \(z=o(d)\) logical sites missing an incidence of the full 3-connected skeleton. Each retained edge has its actual slot. Here d is the unweighted logical distance between distinct specified terminals s,t, \(d\to\infty\). Use P and f in the logical metric and take w to be the consecutive width of the menu of **true physical** s,t passages. One may use any larger upper bound for w, for instance a root width if all the passages lift up to translation. Suppose \(w=O(d)\).

Both the vertex-disjoint escape and the edge-disjoint ear assertions hold **without** (1). The small-length and cut conclusions hold with L the longest logical path and the degrees measured logically. Moreover, if the whole opening width \(w_0\) satisfies \(w_0=O(M+d)\) at maximum opened logical circumference M, then at bounded logical degree
\[
                                d\le M^{1/2+o(1)}.              \tag{3}
\]
This applies in particular when s,t are the marker ends and the whole opening is tested. The estimate concerns d comparable to or larger than w up to a fixed factor. We do not assume the physical terminals realize any particular minimal length along P.

Indeed the same two cutting arguments give k independent logical sections with \(d_i\sim d/k\) and only \(o(d)\) sites losing full logical stars, for each fixed k, if the corresponding assertion fails. Their terminal distances are \(d_i\) in the logical metric since the geodesic itself is retained. By [sparse logical detour](sparse_logical_detour.md), each section has physical maximum \(p_i\) with \(p_i/d_i\to\infty\). This application uses a connected subgraph of the original simple 3-connected skeleton with complete private slots on every retained edge. Vertices of the expansion with degree below three are among the damaged anchors. The ordinary count and through-core unit test of §2 therefore again give \(|A_i|-1\ge c p_i\) and a unit pair, lifting independently. But \(p_i>4w\) eventually on every one of the k sections. The list estimate bounds k by an **absolute** constant, a contradiction.

Finally each simple logical path has length \(O(M+w_0+1)\) by [the unqualified path bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw), applied to this opening as a root. At bounded degree the result of §4 requires \(L\ge d^{2-o(1)}\). The extra \(O(d)\) term is absorbable, giving (3).

The remaining problem is to use escaping paths even when many returns concentrate at very few vertices. For a physical application there is a separate case \(w/d\to\infty\) with small E, where a wide interval could start high in the price range. No bound on that ratio follows from a failed signed interval test.
