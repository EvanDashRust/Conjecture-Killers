# The narrow spread bound with several actual exterior vertices

2 January 2027 UTC. In [the free-split argument](path_spread.md#5-a-second-proof-with-an-absolute-excess-threshold-and-no-upper-bound-on-h), different restoring arms can use different true exterior vertices. An exterior vertex having only one or two restored incidences might itself be deficient in a strict comparison. We pay the splits with this problem on a single fair descent. A second count finds two same-label caps far apart on a nested list without requiring that the intervening choices use their label.

## 1. Statement

Take a simple two-terminal through graph F, the union of the paths between its two different poles. Let b denote the maximum and \(b-h\) the minimum of their true lengths. At all but k internal bivalents require private open parts with full internal stars. Each such part meets F only at its own base and has all its other contacts in a set Y of r sites off F. The parts are disjoint off Y and their bases are different. Require that the whole graph with these restorations be simple, dyadic-free and strictly below the one-defect comparison cutoff N. Additional ambient edges not used here are irrelevant.

At each of these good sites require one assigned actual label in Y at which the proper menu from the base has an interval of signed excess at least \(E>0\). Its paths avoid all other Y sites. It need not be the only contact of that part. Use the physical splitting and comparison inputs of [the narrow spread result](path_spread.md#1-finite-scale-statement), including [the bounded private test](finite_private.md#1-local-lemma).

For any fixed \(0<\rho<1/2\) there are constants \(C_\rho,E_\rho\) such that
\[
    E\ge E_\rho,\qquad r\le \min(b,E)^{1/2-\rho}
                 \quad\Longrightarrow\quad
                        \boxed{b\le C_\rho(1+h+k).}             \tag{1}
\]
In particular for a bounded number of exterior sites it suffices to take a large fixed threshold depending only on that bound. Bounded b can be absorbed into the coefficient. There is no upper price requirement on the arms or an upper bound relating h to E.

Suppose both the coefficient and threshold could be violated successively with both tending to infinity. Then \(b,E\to\infty\) and \(h+k=o(b)\). Write \(D_*=\min(b,E)\). This order of choices proves uniform constants if a contradiction follows.

## 2. Separating even sites of different colors

Any two good sites with the same assigned label have F-distance greater than \(2E\), by closing their two arms with one connector. Consider a pair of **different** labels y,z. There is at most one pair of good sites assigned respectively to these labels at distance at most \(D_*/5\). Indeed two vertex-disjoint such connecting paths give a true simple cycle using both connectors and the four variable arms, with positive signed excess. If two chosen shortest connecting paths intersect, the two sites assigned to y have distance at most \(2D_*/5\), so they coincide. The same is true at z.

Make exceptional both ends of each such short pair, costing \(O(r^2)=o(b)\). Keep the **entire** original restoring part at every remaining good site, with all its actual label incidences. We have not identified y and z. The remaining good sites have pairwise F-distance greater than \(D_*/5\).

## 3. Paying a split with a rare label

Use the [fair choice proof](path_spread.md#2-a-linear-number-of-free-decisions-on-one-path) from the actual two-rail split. Carry the exceptions of §2 and all earlier losses and mark every newly exposed interior. At a nonbridge block U use \(b_U,h_U,k_U\) for its local maximum, spread and internal mark count, and weight \(12h_U+k_U\). Internal unmarked bivalents are original good sites. This weight cannot vanish. Otherwise [clean strands](../../astra63/clean_strands.md) applies by the separation, forcing an exact clean block to be a path. Stop if \(b_U\) is at most 100 times the weight. At every other nonbridge block split on the two compatible rails, choose a side fairly and follow its entire series chain. The numerical proof that the **expected** number of paid splits, paid joints and total weight at stops is \(o(b)\) uses solely the bare graphs and losses, so applies without any restoration choices.

At a free split there are no marks or rungs and both sides have maximum \(b_U>1200h_U\), with \(h_U\ge1\). By [the auxiliary count](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) each side contains at least two internal good bivalents. Any two of them can be joined through their prefixes from a common pole at cost at most \(2b_U\). Hence \(b_U>D_*/10\). Every resulting traversal inside U costs at least \(b_U-h_U>0.99 b_U\).

Call such a free split rare at y if exactly one or two of the good internal sites of U have restoring parts incident with y, counting also **unassigned** incidences there. We bound the expected number of free splits rare at any y. For one y, consider only the first rare free nodes encountered down the selected tree, including along the different blocks followed in series. They are mutually incomparable. On the one final path their intervals are edge-disjoint of length at least \(0.09D_*\) each, so there are \(O(b/D_*)\) of these first nodes, in **every** outcome. This count uses no strict nesting of free endpoints yet.

Conditioned on reaching one such first node, any later free node below it rare at y must still contain, as an internal good site, one of its at most two listed bases. An internal site of a descendant cannot be a former boundary joint or a pole of its ancestor. An unmarked bivalent there was a bivalent also at the first free node, since new losses are marked and inherited. Follow a listed site. At each further free split containing it, the site can continue internally only on the one side containing it, chosen with probability at most one half. In series it can occur internally in at most one child, and at a paid split its chance of continuation is at most one. The same half bound holds at the starting node. Thus the conditional expected number of further occurrences per listed base is bounded by the geometric sum. An alternative description is to expose the process down to each first rare free node, then bound the expectation in its remaining subtree separately. This gives \(O(b/D_*)\) in expectation for y, and \(O(rb/D_*)=o(b)\) after summation over labels.

Take a realization with the original paid costs and all such rare nodes costing \(o(b)\) together. At every other free split, restore the actual parts at its internal bivalents. Each label present has at least three incidences. All restored open sites are full. Both poles of the nonbridge block have degree at least two, and by strict comparison neither can have degree above two. Each side therefore has just one edge at either pole. The first and last edges there are compulsory. We will use only these regular free nodes in the next step.

As in the [single-label count](path_spread.md#2-a-linear-number-of-free-decisions-on-one-path), discard positions at stops, terminals, paid splits, charged joints and now also the ends of all rare nodes. The number of remaining good positions on the path is at most \(1+5b/D_*=o(b)\). Therefore the selected tree has \(\gtrsim b\) regular free nodes. The intervals of these nodes on the path are nested or edge-disjoint. Under strict descent from one such node to another both endpoints move strictly inwards because of the compulsory leads at the earlier split. Rare nodes between the two need no terminal-degree assertion.

## 4. Same-label caps with a growing number of colors

Group the regular free splits in dyadic bands of their maxima \([L,2L)\). We have \(L>D_*/20\). There are \(O(b/L)\) nested chains in a band, since the maximal intervals are disjoint on edges and two incomparable descendants inside one interval would already use maximum at least \(2L\) on a simultaneous substitution. Thus by [the band selection](path_spread.md#3-gain-size-and-the-width-of-an-initial-interval), with exponent \(1-\rho/4\), one chain has at least \(L^{1-\rho/4}\) members. Otherwise the total is bounded by a constant times \(b\sum_{L>D_*/20} L^{-\rho/4}=o(b)\) over dyadic L.

At every member choose one good site in its unused side and its assigned label. A single label occurs at least \(L^{1-\rho/4}/r\) times. Take the first and last occurrences of this label as the two extremal members. Their index separation is at least \(L^{1/2+\rho/2}\) for large L, using \(r\le D_*^{1/2-\rho}\). We keep **all** members between these two, irrespective of color. Take the two true arm intervals at the extremes with their actual common label. Use prefixes on their unused sides and the left part of the selected rail between them. They give an initial interval of simple cycle lengths with signed excess at least \(-6L\), exactly as in [the two-prefix calculation](path_spread.md#3-gain-size-and-the-width-of-an-initial-interval). The other exterior contact names of the restoring parts do not occur on these two choices.

Pair the intermediate members consecutively, obtaining N' pairs, with \(N'\gtrsim L^{1/2+\rho/2}\). At each pair one can either keep the straight route or make the [two-side switch](../../astra63/narrow_decorations.md#5-actual-gains-and-closing-a-power), with all selections simultaneous in this single physical cycle. At their maxima the gains are different integers in \([L,6L]\). In detail for outer-to-inner members i,j of a pair they are
\[
                        2(y_i-x_j)+r_i+r_j ,
\]
with \(x_i,y_i\) the two rail coordinates and \(r_i\) the difference between that member's maximum and the selected length there. We have \(r_i\ge r_j\) by using the full maximum at j inside the selected portion at i. Strict movement of both ends now gives strict decrease of gains. Every unused alternative of a regular free split has low fraction tending uniformly to zero: the good internal bivalents are separated by \(D_*/5\), so intrinsic balls of radius \(\lfloor D_*/20\rfloor\) about them are disjoint and every such ball reaches full radius using another good site on that side. The only other possible low sites are its two terminals. Thus the [bounded private test](finite_private.md#1-local-lemma) gives a genuine unit pair on the through side as in [the constant-threshold proof](path_spread.md#5-a-second-proof-with-an-absolute-excess-threshold-and-no-upper-bound-on-h).

On \(\lceil\sqrt L\rceil\) pairs require the switch, using just the actual unit pair on the first unused side and the maximum on the other. This creates an interval of width at least \(\sqrt L\) with signed excess at least \(-O(L^{3/2})\). The gains in this step need not be positive since they were not kept at maxima. All that matters is that their absolute sizes are \(O(L)\).

## 5. Widening efficiently above the square root

Let n' count the remaining maximum-gain pairs, so \(n'\gtrsim L^{1/2+\rho/2}\). Starting with the interval of width at least \(\sqrt L\), we can attain width \(6L\) using \(o(n')\) further pairs. At each step with integer width \(w<6L\), partition \([L,6L]\) into \(O(L/w)\) integer intervals of diameter at most w. Suppose at least \(n'/2\) gains remain. Pair extremes inward in each interval. The sum of the differences within an interval containing t gains is at least \(\lfloor t^2/4\rfloor\) by distinctness. Thus the sum over this step is
\[
                   \gtrsim (n')^2 w/L \gg w\ln^2(2L),
\]
using Cauchy–Schwarz and \(\sqrt L\le w<6L\); singleton rounding costs at most \(O(L/w)=o((n')^2w/L)\). The largest \(\lceil n'/\ln^2(2L)\rceil\) such differences, or all if fewer, total at least w. For each selected difference impose **one** of its two switches, a choice between two positive maximum gains. Their difference through w extends the current interval by that difference. Its signed excess drops by at most \(6L\) for each imposed choice.

This at least doubles the width per step. After \(O(\ln(2L))\) steps only \(o(n')\) gains were used, justifying the assumed remainder, and the excess is at least \(-O(L^{3/2})-o(n'L)\). Now using each remaining gain or zero raises the excess by their whole sum, \(\gtrsim n'L\). The final interval consists of actual cycle lengths and has positive excess, impossible. This proves (1).

## 6. A charged bound at arbitrary relative price

Use the same setup with actual good-arm excess at least \(\lambda D\), fixed \(\lambda,K_0,\rho>0\), \(D\to\infty\). Suppose
\[
       h\le K_0D,\qquad b\ge D/3,\qquad
       b\le(2+\delta_*/2)(b-h),\qquad r\le D^{1/2-\rho},
\]
where \(\delta_*>0\) is from [the strict damaged margin](shared_margin_damage.md#1-statement). Assume \(0<\rho<1/2\). Then
\[
                                k\gtrsim_{\lambda,K_0,\rho} b .  \tag{2}
\]
This is [the core cost](path_star.md#1-a-two-terminal-core-with-restorations) with many different labels.

If \(k=o(b)\), (1) with the slightly reduced power margin \(\rho/2\) gives \(b=O(D)\). There must be \(\Omega(b)\) internal bivalents by the damaged margin, since each such site in a through graph spends one deficit unit and the two ends cost at most two units. Thus the good sites number more than r. The circumference of F is at most \(2b\) by taking two disjoint approaches from its poles to any cycle in the 2-connected completion, stopping at first hits and going on either arc. Hence [the colored separating estimate](shared_pair_graph.md#4-a-consequence-with-different-exterior-vertices) applies to the good sites with at most \(k+2\) other low sites. Its conclusion \(1+r+k\gtrsim D\) contradicts \(r=o(D)\) and \(k=o(b)\). This proves (2).

[Checks](shared_colored_spread_check.py) and [receipt](shared_colored_spread_check.txt) test the paying rare occurrences, close-pair exclusion and the interval widening. The [application to covered label pairs](shared_covered_star.md) keeps all colors as real vertices throughout.
