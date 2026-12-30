# Adjustable projections at unrestricted true prices

29 December 2026 UTC. This extends [weak bins](weak_bins.md) using [donor trimming](donor_trim.md), [standalone positive intervals](logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess) and [adjustable projection](adjustable_projection.md). No W or V predicate is used. The statement applies to an arbitrary opening in an ordinary derivation below N, including the root.

## Physical data

Let t mutually vertex-disjoint logical paths be bins of at most B logical edges apiece, \(B\ge2\). Use a simple projected graph on them. For each projected edge prescribe a proper logical path of length at most B between its two bins. The internal vertices of these paths avoid all bins. The paths, including their tips, are mutually disjoint. Edges of a logical path carry their whole private slots with all actual leads and identifications.

Every path must use at least one nonbare slot. Alternatively one may give a family of actual options at the same tips with a translated menu \(p+T\) from [a fixed finite list](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate), containing zero in T and with \(\gcd T\) one or two. In the second case let the prescribed logical path be one along which price p is attained. Require the physical option supports private from one another and missing the physical bin paths except at the designated tips. In particular bare patches off the bins are allowed.

Let \(L\ge2\) bound the logarithm of twice every slot maximum, so \(L=O(\log(2M))\) suffices by [polynomial pricing](polynomial_logical_prices.md). Then the edge count is
\[
                O\!\left(t L^2 B^{7/9}\log^{14/3}(2B)\right).   \tag{1}
\]
The constant may depend on the finite menu list. We also obtain a bound just on the preparation for (1): after dropping \(O(t L^2)\) edges and forming \(O(t L^2)\) subbins, **all retained prescribed paths and all subbins have full summed slot maxima \(O(B)\)**. This preparation needs no adjustment on the edges at all.

## 1. Removing high-ratio costs

Use the [H and P classes](logical_heavy_order.md#1-two-classes-of-true-slots). Write H cost or P cost for the sum of the full maxima on just that class of slots. In every simple logical circuit of j steps all but \(C_0 L^2\) H slots have H cost at most \(C_0 j\) in total. Every P slot separately has an integer interval of positive excess at least \(\beta\) times its maximum. All steps outside the two classes have bounded true maximum. Increase \(C_0\) to be at least two.

First consider just prescribed paths of H cost at least \(16 C_0 B\). Any simple r-cycle in the graph of their bin pairs lifts by the prescribed paths, with one turn in each bin, to a simple logical circuit of at most \(2rB\) edges. If \(r>2 C_0 L^2\), over half its r paths avoid all exceptional slots on this particular circuit, exceeding the H budget. Thus this graph has circumference at most \(2 C_0 L^2\) and hence \(O(tL^2)\) edges, by a longest-path endpoint in each subgraph. Drop these edges.

On each bin take any set of remaining tips pairwise separated along it by H cost at least \(16 C_0 B\). In total there are \(O(tL^2)\) such tips. To see this, color bins red or blue independently and keep a tip when its own bin is red and its other bin blue. Each is kept with probability one quarter, and at most one can survive on each edge. In a simple r-cycle of surviving edges every one of its \(r/2\) red bin turns has the indicated H cost. If \(r>4 C_0 L^2\), more than \(r/4\) such turns avoid all exceptions and again exceed the budget. The same edge bound proves the tip count.

Start at the first remaining tip of a bin, grouping all tips up to but excluding the first reaching the separation threshold from this start, and repeat from that next tip. The starts satisfy the preceding bound since the costs are nonnegative and additive. Keep just the closed subpaths from first through last tip in each group. The new bins have H cost below \(16 C_0 B\) and their number is \(O(tL^2)\). The projected edge system stays simple after refinement, since two edges on one new pair would have been on one old pair.

## 2. Positive intervals and the projection

Any simple projected r-cycle in the remaining system lifts to a logical circuit on which the total maximum **outside** P is at most \(C_1 r B\), by the just proved bounds on both paths and turns. Choose those outside prices and activate every P slot at its interval. By dyadic exclusion the summed P cost is at most \(C_1 r B/\beta\).

Thus prescribed paths of P cost above \(4 C_1 B/\beta\) form a forest in the projection and number \(O(tL^2)\). Discard them. Repeat the tip separation test on the refined bins using P cost and this threshold. Again there is no projected cycle in the selected bipartite graph because each of the red turns would pay that P cost. Hence another \(O(tL^2)\) subbins suffice. All retained paths and subbins now have total maximum \(O(B)\). Only the first phase paid a logarithmic multiplier.

Lift each subbin once at any real prices. On each path of the nonbare type there are two choices at distance one by a unit change in any raw body on one of its nonbare slots, keeping all other selections fixed. All choices are below the price cap just proved. An alternative finite-menu option need only have its baseline p within the cap, so its bounded shifts do not affect the estimate. Thus [the physical graph of adjustable links](adjustable_projection.md) and [its finite-list version](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate) give (1). A logical subdivision edge originally contained in a whole slot is never cut apart to justify a degree or price comparison. All the preparatory competitions were on original logical simple circuits with full physical options.

If \(\log(2B)=O(L)\), one can write (1) as \(O(t B^{7/9}L^{20/3})\). This is a sparse-pair bound. In a family with bounded pair multiplicity one can choose one representative per pair at the corresponding factor loss. A large family sharing one or several bin pairs requires a separate argument.
