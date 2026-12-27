# A scale alternative with enforced exterior gaps

This is a finite consequence at the one-defect minimum N with bivalent q. It combines the [full cubic regions](cubic_shore_scale.md), [effective strings](effective_strings.md), the [exact series comparisons](string_trade.md) and a [path exchange](metric_gap.md). It separates two obstacles that are easy to conflate. One can have a large two-terminal region without a large 2-connected block. In that case we can enforce a large **hole in the actual exterior spectrum**, and on contracting many such regions at once we can price the outside of **every** witnessing cycle. No single dyadic witness has yet been lifted through these gaps.

## The alternative

Fix a nonnegative Strahler rank r, using [the cubic series class convention](cut_branching.md#decomposition-and-connectivity), and an integer \(g\ge4\). There are computable \(C,D\) under the cited written and computer-assisted inputs. At H of order N, take k to count high vertices, of degree at least four. Let u be the largest count of disjoint ambient-cubic 2-connected two-port graphs of rank **exactly r** and order at most \(P_r\) from [the rank recursion](effective_strings.md#4-application-to-the-one-defect-minimum-at-bounded-strahler-rank). The rank is rooted at the added marker edge. The constants are not evaluated.

There is a collection of t disjoint **strings** described below such that
\[
                            N\le C(1+k+u+t).                       \tag{1}
\]
In the string alternative:

* Each W is a connected induced cubic-except-two-port graph of order at most D, with all vertices cubic in H. It attaches by two ordinary edges to distinct exterior sites x,y. All its blocks between bridges have order at most \(B=P_{r-1}\) and rank below r. At \(r=0\) the string alternative is empty.
* Let \(A_W\) be the prices of actual x,y passages through W including both attachments. It contains an entire interval of integers \([a_W,b_W]\) with \(b_W-2a_W\ge g\). The number of bounded blocks can be required arbitrarily large in advance. The [common linear test](string_trade.md) applies to their repeated types.
* There is no path from x to y of length at most g in \(H-W\), and the actual terminal price set there has a gap of at least \(b_W-a_W+2\). An exchange across that gap needs an induced cycle of order at least \(b_W-a_W+4\), isometric after the indicated two common path portions are removed. The different exterior cycles need not be disjoint.
* In the graph replacing each W by one marked edge xy, **every** simple cycle C containing j marked edges has more than gj other edges. All nonempty sets of these edges can be replaced by unit or zero connectors with the rest restored. This gives strict, simple one-defect comparisons. Every forced dyadic uses more than gj ordinary edges when its opened cycle uses j marked edges. A zero connector means identification.

Thus failure to obtain a high site count or large rank subgraphs forces disjoint adjustable regions and a simultaneous cost on their **real** returns. Here k counts sites, without an incidence multiplier. This differs from the unconditional incidence alternative at the end of the rank recursion.

## Extraction

Take N above the finite thresholds of [effective strings](effective_strings.md), absorbing smaller orders by the constant in (1). Use \(B=\max(4,P_{r-1})\), taking \(P_{-1}=4\). Choose
\[
         h\ge B+1,\qquad 2h-1-3B(B+1)\ge g,\qquad h\ge3 ,
\]
increased for any additional requested number of blocks. Apply the full cubic region theorem at the lower size cutoff \(hB\), with upper cutoff D. We may assume \(N>D+2\). Each region has two distinct exterior ends, since otherwise one vertex disconnects it from a nonempty remainder. There are no off-chain branches in W, since their only attachment would be a cutvertex of H. The two ports are bivalent inside W. The terminal blocks are nonbridge blocks, successive such blocks are joined by single edges by cubicity, and every nonbridge block is cubic except at its two ports. Indeed consecutive bridges would require a bivalent intermediate site with no available branch. There is at least one nonbridge block.

Complete each nonbridge block at its ports for the series-class decomposition. If one has rank at least r, a lowest node of rank at least r has rank exactly r. Its full physical subtree, omitting the parent marker, is 2-connected and cubic except for the two bivalents. It lies in W and has order at most \(P_r\) by the rank recursion. This works even if it is the root block itself. Charge this region to u, with distinct regions giving disjoint graphs. In all other cases we obtain the asserted string on more than h blocks. This proves (1).

For p blocks with minima \(d_i\) and maxima \(e_i\) the external prices include
\[
 \left[p+1+\sum_i d_i+B(B+1),\quad p+1+\sum_i e_i-B(B+1)\right].
\]
This is the bounded-menu interval from [unbounded strings](unbounded_strings.md#the-cost-of-a-long-part-of-a-string). Use the [third margin](third_margin.md) to get upper minus twice lower at least \(2p-1-3B(B+1)\). The result is an actual interval. A path connecting the two attachments outside W and costing at most g would already close a physical dyadic.

### Allowing common attachment sites while keeping all the selected interiors private

The initial family of W's could have a joining edge from one W directly to another W. Take the graph of those conflicts on the chosen strings. It has degree at most two, so a color class of at least one third of their number is independent. Retain just that class, increasing C by a factor of three. This makes all outer endpoints disjoint from **all** retained W sites. A common endpoint of different strings is still permitted. The unchosen sites remain physical in every argument.

## Why the exterior has a gap

For a single W put \(E=H-W\) and write \(l,u'\) for its shortest and longest x,y path lengths. E is connected since otherwise one of the two attachment edges would be a bridge. Adding xy makes E 2-connected by projecting excursions through W after a deletion in E. There is no direct edge by the short path exclusion. All nonterminal sites are full except possibly q, including when q is itself an endpoint. We claim
\[
                               u'\ge 2l-2 .                     \tag{2}
\]
Every block of E is on the x,y chain by the completion property. For a nonbridge block on this chain use its two chain ends as terminals. Away from them all sites have degree at least three there except possibly q. The [third margin](full_third.md) applies if there is no additional bivalent and the [one-spare inequality](spare_detour.md) otherwise. All these graphs are smaller than N. With j nonbridge blocks and no spare inside one, the number of bridges is at most \(j+2\), since q is the only possible meeting point of consecutive bridges. This gives \(u'-2l\ge3j-(j+2)\ge-2\). With a spare in a block interior, \(j\ge1\) and at most \(j+1\) bridges give \(u'-2l\ge3(j-1)-(j+1)\ge-2\). This proves (2), with no hypothesis on degrees above three.

By (2), \(u'+b_W\ge 2(l+a_W)\). Choose any dyadic D' between \(l+a_W\) and \(u'+b_W\). The entire interval
\[
                          [D'-b_W,D'-a_W]
\]
is absent from the exterior prices, since any such value would close a genuine cycle. Its endpoints must be strictly between l and \(u'\), as those extremes are attained. The surrounding consecutive actual prices thus differ by at least \(b_W-a_W+2\). The [shortest flip argument](metric_gap.md#what-survives-for-an-induced-cycle-or-a-restricted-metric) gives the stated induced cycle in E, also induced in H. It does not allow measuring distances through the deleted common tails.

## Simultaneous partial contractions

Keep the entire exterior of the selected strings, retaining their outer endpoints. For recording, put one marked edge from x to y per string. A simple cycle, provisionally including a parallel pair, with set I of marked edges and t ordinary edges lifts at every integer in
\[
                \left[t+\sum_{W\in I}a_W,\ t+\sum_{W\in I}b_W\right].
\]
Use the two-port paths independently since the interiors are disjoint. With I nonempty the lower endpoint is at least three, so
\[
                     t>\sum_{W\in I}(b_W-2a_W)\ge g|I|.         \tag{3}
\]
There are no parallel pairs, and in fact the marked edges form a forest.

Change any nonempty subset of marked strings, independently keeping a single ordinary edge or identifying its ends instead. All others remain physical. With unit replacements first, the degrees at exterior vertices are unchanged, since each terminal extension used one incidence. The result is simple by (3) and has smaller order. Contract any chosen zero edges. No other edge can become a loop and no two noncontracted edges can become parallel. Otherwise opening the connecting forest paths gives a cycle with a marked edge and at most two other edges, contrary to (3). More explicitly, an ordinary common neighbor in a collapse would give a forbidden two-edge shortcut, and new parallel edges between contracted classes give the two class paths and their two linking edges. There can be no conflict at internal sites of remaining strings, since each is private, and the two ends of each remaining string stay distinct. A merger of two sites at least cubic has degree at least four, and a merger involving q has degree at least three. The result therefore has at most one bivalent, and comparison at N forces a dyadic.

Such a dyadic is not internal to a retained string. At each contracted class it uses two definite preimages. Open that visit by the unique path in the zero forest, empty if the two preimages coincide. Each class is visited only once. Replace any retained string traversal by its recording edge. This produces one simple cycle, since the projection has no parallel edges or loops and all the relevant exterior and interior vertices are private except at the specified endpoints. It must use at least one changed string, or the cycle was already physical. Thus (3) applies with all the marked edges visited, including zero steps, while t counts genuine exterior edges. This proves the claim.

The converse direction would require that a shortest new connector has one of the old prices, or that some other physical choices compensate the change. Those are not consequences of (3). This argument makes the size of the missing exterior price interval explicit at a single finite minimum.
