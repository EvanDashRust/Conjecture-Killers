# An exterior turn of comparable length after deleting any number of slots

**Finite written theorem, with earlier computer-assisted comparison inputs.** There is an absolute finite constant C with the following property. In a real [opened rigid atom](general_pole_geometry.md#physical-bodies-and-decomposition) of a dyadic-free body of order below the [one-defect minimum](terminal_comparison.md) N, select **any nonempty** set F of slots with available positive integer intervals
\[
               [l_e,u_e],\qquad u_e\ge2l_e+1.
\]
Delete their interiors and their connections, retaining their outside anchors. Keep all other slots in their actual physical form, obtaining the unit graph L. A light turn is a simple path of L between two incidences of deleted links in the same component. Its ends may be contacts of **different** links. At coincident sites only the trivial path is used. Let h be the largest length of such a turn, taking zero if none. Then
\[
                        \boxed{\min_{e\in F}(u_e-l_e)<Ch.}       \tag{1}
\]
The constant depends on neither the number of components of L, the number or relative prices of the selected links, the degrees, nor a proportional excess above doubling. It has not been evaluated. This removes the connectivity restriction from the existence of an exterior path of comparable length. [The connected result](connected_exterior.md) gives more about its endpoints and a much better constant when L is connected.

The path need not be an exterior return for a prescribed link, and the conclusion gives no simultaneous disjointness of several such paths. The hypothesis is a genuine independently routable interval. The result gives no upper bound on actual prices above the interval. It alone does not control a body with all edges bare.

## A sparse damage version

Let G be a finite simple graph with \(m=|F|>0\) links, L its unit remainder, Q the multigraph on the unit components, and \(W=\min_e (u_e-l_e)\) as in [band prices](band_prices.md). Require the independent circuit test there. Each component of L is dyadic-free of order below N. Take z marked sites covering every vertex of degree below three in G. Within each connected component, require every edge cut of size at most two separating link ends to have a mark on both shores.

We prove
\[
                        W\ge Ch\quad\Longrightarrow\quad m\le1192z . \tag{2}
\]
Moreover, for G 2-connected and \(z\le2\) the hypothesis on the left is impossible. This gives (1) by representing each selected slot by one link in G. Indeed G is simple and 2-connected and all stars are full except possibly the two marker ends, as in [the connected proof](connected_exterior.md). Mark both ends. After restoring the marker for the cut test, every cut separating link ends has at least three edges, since the crossing skeletal edges have edge-disjoint realizations. Thus a cut of size at most two before restoring it must separate the two marked ends. The physical order comparison is used only in the remainder, and each circuit calculation lifts independently through the original private slots.

## Simple shallow minors in the link projection

Use a constant K such that every simple graph with more than K times as many edges as sites contains a balanced subdivision of \(K_4\), with the same number of edges per branch. This follows from the fixed-clique case of [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2). Increase K to a positive integer.

For any fixed integer \(r\ge0\), if \(h>0\) and
\[
                           W\ge(20r+7)h,
\]
every simple depth-r minor of the underlying simple graph of Q has at most K times as many edges as vertices. Indeed a balanced subdivision with p edges per branch in such a minor lifts to a subdivision in Q whose branch lengths in links are between p and \((4r+1)p\). Inside each branch set use a tree of radius r with at most \(2r\) edges for a passage or a path to the median of three contacts. Each branch visits at most \(p+1\) branch sets. At coincident contacts take the median there when two agree. Different minor vertices use disjoint sets. The required subgraph does not need any loops or parallel entries of Q.

Lift again to G, now using a tree inside each light component to join the two or three incident contacts of the subdivision. All such paths between contacts have length at most h. With three contacts each arm to the median is part of such a path or is trivial. This gives a genuine subdivision, so all seven of its circuits are simple. For any of its six branches the signed cost (unit edges minus total excess) is bounded above by \(B=(4r+2)ph\).

Contain the branch in one of the four triangles of the subdivision. The sum of excesses around that triangle is at most its number of unit edges by the independent circuit test, hence at most \(3(4r+1)ph\) since the triangle visits each logical component at most once. As \(l_e=(u_e-l_e)-(u_e-2l_e)\), the lower length of the branch is at least
\[
                        pW-3(4r+1)ph\ge2B.
\]
This contradicts [the seven-interval argument](disjoint_rails_loss.md#seven-intervals). If \(h=0\), no projected circuit exists by (4) of [band prices](band_prices.md), so the density bound holds as well.

## Deletion, prices and charge

Set \(\epsilon=1/2400\) and fix \(r,d\) by [the weighted shallow deletion lemma](shallow_deletion.md) at K and this loss fraction. Set \(b=2^d\) and fix
\[
                            C=\max\{20r+7,C_b\}
\]
using [the bounded quotient path lemma](short_quotient.md). Assume \(W\ge Ch\).

Weight each edge of the simple projection by the number of corresponding links. The shallow minor conclusion permits deletion of \(j\le m/2400\) links, counting all parallel occurrences and keeping loops, so that every surviving simple quotient path has at most b vertices. Delete those links also in G. The unit graph L does not change. Mark the two ends of each newly deleted link, obtaining at most \(z+2j\) marks.

Every surviving component has the two marked-site properties of (2). If a shore separating surviving link ends had no mark and at most two boundary edges, no deleted link could have an end there. Its cut in the original component would have the same size, still separating link ends. The degree claim follows from the same marking rule. No cost is assigned to edges of a virtual completion.

On each remaining component with links use the bounded quotient path lemma. It gives one set of additive powers, even for a circuit returning to a component of L several times. By (4) of [band prices](band_prices.md), subtracting the respective lower prices gives offsets with
* strictly positive signed circuit cost on every simple circuit using links,
* the upper-end inequality on every longest lift of a simple quotient circuit.

Thus the [damaged cut and detour argument](damaged_offsets.md) applies in every connected component. That proof uses the [undamaged dual calculation](component_offsets.md), including the nonbridge turn estimate. Summing its connected conclusion gives
\[
               m-j\le596(z+2j),\qquad
               m\le596z+1193j\le596z+(1193/2400)m .
\]
This proves (2). When \(z\le2\), it yields \(m\le2384\), so \(j=0\). In a 2-connected G the two-mark exclusion in [the connected block reduction](damaged_offsets.md#connected-regions) therefore applies to G itself. This is the final contradiction needed for (1).

## Logical scope and controls

This is a finite exclusion of concentration of **widths compared to exterior turns**. A single fixed body at the one-defect comparison order may be studied by this result if the strict order hypothesis on each light component is actually met. No growing sequence of minima enters the proof. The successive bounds use existence constants and finite combinatorial arguments. No numerical ceiling or graph census is claimed.

Run the [rounding tests](check_band_prices.py) and [deletion controls](check_shallow.py) with Python and assertions enabled. Compare the same-stem text receipts. These are finite checks, separate from the general proof and the earlier computer-assisted comparison theorems. There is no new Lean verification.
