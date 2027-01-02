# Independent unit changes surviving an entire sequence of cycle edits

2 January 2027 UTC. Here one marked **physical cycle** is enough. There is no assumption that we can reactivate any of the new circuits. The proof uses [the lower bound on each edit](expander_edit_ratio.md) to keep enough independent choices on the original arcs through the first dyadic crossing.

## 1. A sparse set of short active windows

Let X be simple and dyadic-free with bisection parameter \(T=n^{o(1)}\). Take fixed \(0<4\delta<\epsilon\) and a genuine simple cycle C of length \(M\ge 3n^\epsilon\). Call an interval of consecutive edges of C active if it contains a nonempty subpath which can be replaced, at the same two ends, by a path **one edge longer** internally off C. Require the chosen intervals to be edge-disjoint and the replacement interiors pairwise disjoint. Intervals can share tips. Use only intervals of length at most W, where \(1\le W=o(n^\delta)\). Write J for their total length and D for the largest dyadic at most M.

Then, uniformly at large n,
\[
 \boxed{\quad J\ \le\ M-D+O(WM n^{-\delta})
                         \le (1/2+o(1)) M .\quad}                \tag{1}
\]
In particular one cannot tile any such cycle by active windows, even if a fixed fraction less than half the total length is left uncovered. A polynomial minimum for the individual lengths or a count estimate for any single menu is unnecessary.

Use successive simple cycles from [the edit](expander_edit_ratio.md#6-stronger-ratio-via-the-short-interruption-lists) until first reaching length \(m\le D\). This is possible since \(D\ge M/2>n^\epsilon\) and the lengths decrease strictly. A dyadic cycle is already impossible, so \(m<D\), and
\[
       D-m\le M n^{-\delta},\qquad
       t=|E(C_{\rm last})-E(C)|\le M/(n^{\delta}-1).
\]
At most \(M-m+t\) edges of C were lost. Among the active windows that meet the surviving edges of C, at most \(2t\) are only partly retained, by cutting the last cycle at its new edges. Indeed the surviving arcs have at most \(2t\) boundary positions in the old cycle. A fully retained window occurs on this last cycle as an entire path, possibly reversed. At most t more windows can have their chosen alternate interiors hit by the last cycle, since each such vertex is outside C and those interiors are disjoint. These estimates include the case of one-edge windows.

Consequently at least
\[
                   \frac{J-(M-m+t)}{W}-3t
\]
windows are still usable. Every combination is physically legal. The last cycle uses their unchanged subpaths with no other incident cycle edges at interior sites. Each new interior is disjoint from that cycle and from all the other new interiors. Replacing any \(D-m\) of these paths would therefore be one simple dyadic cycle. The displayed quantity must be smaller than \(D-m\), proving (1).

## 2. Two variations

* If the prescribed changes decrease the price by one instead, stop on the **preceding** cycle of length above D. Its distance above D is at most \(M n^{-\delta}\), and its surviving arcs have the same bound. This gives (1). If some changes have one sign and some the other, one can also apply the argument using both signs, testing positive changes just below D and negative changes just above. The crossing edit destroys intervals of total length at most \(M n^{-\delta}+O(WM n^{-2\delta})\), beyond the previous losses. Indeed the crossing edit has at most \(M n^{-2\delta}\) inserted edges, giving the same partial-window count. Thus whichever sign has enough intact representatives gives a contradiction, at a changed absolute constant in (1).
* By grouping pieces, (1) applies to a cyclic list of genuine, disjointly realizable short **passages** of price at most \(n^{o(1)}\), with an independent unit change in every \(n^{o(1)}\) consecutive passages. In this description the alternative may replace an entire passage. Interior disjointness with C is required except for the original subpath being changed. If an alternative uses sites internal to that subpath, the same proof works verbatim as long as it is a simple path meeting C only on the subpath, and different alternatives do not use one another's interiors. On an intact window a current simple cycle must use all of that subpath, so no other part uses the internal sites. Any collision away from the subpath is still charged to the new edges. Group at most twice the indicated number of consecutive passages per window, using any one available activation there. Such a list has length \(n^{o(1)}\), since otherwise \(M\ge3n^\epsilon\) on a subsequence and the windows cover the whole cycle, contrary to (1).
