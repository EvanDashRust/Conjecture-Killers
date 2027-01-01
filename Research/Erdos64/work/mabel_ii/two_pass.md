# Two applications of the marked comparison

1 January 2027 UTC. A conditional ceiling with **no restriction on incidence multiplicities, including at a single star**. The extra test here concerns logical order relative to the circumference and the lowest unpaid price. No a priori comparison with the order of the physical expansion is made.

## 1. Statement

Work in a sequence of [qualified rigid openings](../astra63/clipped_routes.md#1-scope) of marker-free logical circumference at least \(c M\), \(c>0\) fixed, with \(M\to\infty\). Use the same actual menus, optional unit restrictions and fixed \(J,\gamma>0\) as in [the private-arm test](arms.md#1-data-and-conclusion). Let n denote the number of logical sites of the opening. Call an effective slot bad if \(p>J,\ E<\gamma p\). Disregard an arbitrary exceptional set of edges incident in total to \(o(M)\) sites. Assume all other bad slots have
\[
       p\ge H,\qquad H\longrightarrow\infty,\qquad
       |A\cap I|\ge |I|/2-o(p)\qquad(I\subseteq[1,p]) .          \tag{1}
\]
We call their set F. One may require the window estimate just in the narrower class of [arms §4](arms.md#4-which-moving-estimates-are-really-needed).

Then necessarily
\[
                             n/(MH)\ \longrightarrow\infty .     \tag{2}
\]
In particular a linear bound in MH **suffices for a ceiling**. For example with fixed \(C_*\) there are a fixed threshold and a sufficiently small fixed tolerance so the conclusion of bounded M holds if \(H\) exceeds that threshold, \(n\le C_* M H\), and the count loss on all windows is at most the tolerance times p. The number of exceptional sites may also be at most a sufficiently small fixed fraction of M. Otherwise take a denial with thresholds tending to infinity, tolerances tending to zero and M growing. This formulation still uses the fixed J and \(\gamma\) on all nonexceptional prices below H. One cannot absorb that part of the test by making J grow.

We will also obtain information on the *locations* of the price losses. We use [the optimized rim](../astra63/mixed_score_ladders.md#1-mixed-score-and-statement) C of \(\Theta(M)\) logical sites at the original cutoff \(T=\lceil M^{.95}\rceil\) and original prices, even when restricting some edges to units later. In particular the [exterior bound](../astra63/off_rim_price_tail.md#5-consequence-for-ordinary-arms) applies to **any** family of proper arms from distinct C sites to \(o(M)\) sites off C, private except at those receiving sites. There are only \(o(M)\) of them when each follows a fixed logical path with a nonbare slot and diverging true total maximum. The same conclusion for ears ending back on C holds by [the new estimate](arms.md) if their logical lengths are little-oh of their own summed effective maxima. All arms below are in the original opening with the marker absent.

## 2. A supply of paths through F from any large set

We first give the common extraction. Let B be any set of m sites with \(m\gtrsim M\). The following alternatives are exhaustive after taking subsequences.

1. There are \(\Omega(m)\) mutually vertex-disjoint paths between **distinct** sites of B, containing an F edge and having no intermediate B site.
2. There are \(o(m)\) labels S and \(\Omega(m)\) paths from distinct sites of \(B-S\) to S through an F edge. Their interiors miss \(B\cup S\), and they are disjoint except at possible coincident S ends.

In either case the paths may be required to miss all disregarded edges. First take all paths of type 1 in the graph omitting the disregarded edges. In the absence of a linear packing, [Thomas–Yoo](https://arxiv.org/pdf/2009.12230#page=3) as used in [the transversal proof](transversal.md#2-connecting-a-set-of-sites-to-itself) gives a set S of \(o(m)\) vertices hitting them. Add the marker ends and all sites incident to disregarded edges. Pad to three if needed. On deleting S take the return core U of \(B-S\), including isolated base sites. No edge of U is in F. Every component outside U in the deleted graph touches at most one U vertex. A component attached at x with its incidences to x and S is an arm at x, as is any direct edge from x to S. Call x active if some arm at x contains an F edge.

There are \(\Omega(m)\) disjoint paths in U from \(B-S\) to the active sites, allowing zero lengths. Indeed take a minimum vertex separator Z with endpoint deletions allowed. Keep the components of \(U-Z\) meeting \(B-(S\cup Z)\), together with all their genuine incidences to Z and S and all their hanging arms. Mark \(S\cup Z\), retaining just these marks as well if needed. No such component contains an active site. The retained edges are fixed, unmarked stars are complete and the three-neighbor property follows from the original completion. A unit restriction uses just the indicated actual edge, freeing its unused interior. By [marked slot loss](../astra63/marked_slot_loss.md),
\[
                         m-|S|-|Z|\le C_{J,\gamma}(1+|S|+|Z|).
\]
This gives the rank by Menger. Truncate at last visits to \(B-S\).

Extend each path at its distinct active x through an F edge to an actual S label. For a component W at x, merge S as one sink on W for the connectivity test and add an artificial edge from x to the sink. This is 2-connected after suppressing parallel incidences. Indeed W sees at least two sites of S, since the rest of the graph contains other base vertices and any separated W would contradict 3-connectivity. Deleting x or the sink leaves the graph connected. On deleting an interior vertex each remaining part reaches a terminal by the host connectivity. A cycle through the added edge and the chosen F edge gives the desired passage, restoring its actual final incidence. For a direct edge no test is needed. No disregarded edge occurs since each has both ends in S. Distinct extensions meet only at S and have no other B visit. This proves the alternatives.

## 3. A first bank returning to C

Apply §2 to \(B=V(C)\). On C itself only \(O(1+M/H)=o(M)\) edges belong to F by clipping. Discard single-step returns using them. In case 2 the arms ending off C cost \(o(M)\) by the exterior bound. We have obtained \(\Omega(M)\) proper C-ears through F, with distinct starts and with all other contacts confined to their final ends, which can repeat. In case 1 orient the disjoint pairs arbitrarily. The starts and final sites are disjoint sets. This first conclusion needs **no moving-window estimate**.

Let \(\ell_i,b_i\) be the step counts and effective price sums of these paths. By [arms §2](arms.md#2-two-reductions-on-the-price-of-one-path) we can take \(b_i=O(M)\) on a linear subfamily. Under (1), [arms (2)](arms.md) lets us retain a linear subfamily with
\[
                        \ell_i\ge c_1 b_i\ge c_1 H .             \tag{3}
\]
Otherwise a linear sublist has \(\ell_i/b_i\to0\) uniformly. In particular the disjoint interiors alone force \(n\gtrsim M H\).

Suppose now \(n=O(M H)\). Thinning once more by disjointness of interiors, we have a list of \(r=\Theta(M)\) such paths \(P_i\) with
\[
                c_1 H\le \ell_i\le b_i\le C_1 H .               \tag{4}
\]
Here (3) and \(\sum\ell_i\le n+r\) give the upper bound. In particular \(H=O(M)\), with no need for a strict separation from M. Fresh physical realizations of the \(P_i\) at minima therefore have length \(O(H)\) each. Each of the paths contains only boundedly many F edges. We use their **open** vertex sets as disjoint rails, with the two C contacts reserved for extension.

## 4. The second application and its price cap

Apply §2 to B consisting of all C sites and all open vertices of the \(P_i\). Thus \(m=\Theta(MH)=\Theta(n)\). We have \(\Omega(MH)\) records. Orient disjoint pairs arbitrarily. Drop those starting on C and those using an edge of C or of the \(P_i\). Such an edge could occur only on a one-step record in F, so this costs \(O(M)\) by (4) and clipping. By disjoint interiors retain a linear fraction of logical length at most some fixed A. Each such path Q starts at an interior site of one \(P_i\), has \(p(Q)\ge H\) and ends either on C, inside one \(P_j\) (possibly \(j=i\)), or in a set Y of \(o(MH)\) sites off B. That last case can occur only in alternative 2.

We may retain \(\Omega(MH)\) with \(p(Q)=O(H)\). Otherwise take a linear list with \(p(Q)/H\to\infty\) uniformly. A linear number **in M** of proper C-ears of \(O(H)\) steps each containing such a Q contradicts [arms (2)](arms.md#1-data-and-conclusion) if they are private with distinct starts. Common final C sites are allowed. A similar private family ending at \(o(M)\) sites outside C contradicts the exterior bound. Here are all the ways to get these violations. A linear type has \(\Omega(M)\) different source indices by (4).

* For a return to C, prepend the source prefix of \(P_i\). If Q ends at that very C start, use Q backwards from the start and continue along the remaining suffix of \(P_i\). For a return to the same open path substitute Q between its two tips. Take one per source index.
* For different source and receiving indices \(i\to j\) keep one proposal per source and separate indices into source and receiver classes randomly, retaining a linear number. A linear matching gives the desired ears by using both prefixes from the distinct C starts. Otherwise the endpoints of a maximal matching cover the proposals with \(o(M)\) indices. Drop covered sources. On the \(o(M)\) receiving paths, if only \(o(M)\) different sites are used, extend each Q by its source prefix and apply the exterior bound. Otherwise take one per different receiving site, pair consecutive hits along each receiving path and join by just the intervening interval. Lose at most one per receiving path. The two classes are disjoint, the paired intervals are disjoint and no interior C visit occurs.
* For Y, pair two Q's at one label to connect different source paths via their prefixes, or replace a section of a single path if both start there. Greedily select pairs, never using a label twice or a source index in two pairs. A linear number in M again gives the desired C-ears. Otherwise remove used indices at cost \(o(MH)\). If \(\Omega(MH)\) records still go to the \(o(M)\) used labels, take one per remaining source index and apply the exterior bound. All unused labels have at most one remaining record each by maximality.

These constructions use disjoint supports except at the stated endpoints. In a list where starts could also occur as final C sites of other ears one can separate the two roles by a random two-coloring, retaining a quarter in expectation. This proves the cap.

## 5. Localizing the remaining records

Write \(H\le p(Q)\le C_2 H\) with fixed \(C_2\). By thinning we need only treat a list of one type.

* Q offers an interval of signed excess at least \(\eta H\) for some fixed \(\eta>0\).
* Its best excess is at most \(o(H)\). By [the path calculation](arms.md#2-two-reductions-on-the-price-of-one-path) use one largest whole slot, fixing the rest of Q at total cost \(o(H)\). Its maximum is in \([H/A,C_2 H]\), and it is bad. Thus the translated menu has the moving half test with error \(o(H)\), a unit change, and minimum \(o(H)\).
* Under the narrower assumption we may also get a translated bad slot with width at least \(\eta H\), mesh \(o(H)\) and minimum \(o(H)\), as in [the broad test](arms.md#4-which-moving-estimates-are-really-needed).

Indeed either a fixed positive threshold captures a linear sublist or we may take the normalized positive excess to zero uniformly after thinning. Apply the same dichotomy to normalized width and use uniform windows if both width and internal scale are \(o(H)\).

Regard the open parts of \(P_i\) as disjoint rails realized at effective minima. Use C sites as a separate rail by opening C at one step and taking true minima. Cut all these rails into \(O_\epsilon(M)\) disjoint bins of diameter at most \(\epsilon H\) for small fixed \(\epsilon>0\), cutting just between logical sites and skipping oversized steps. This works by (4) and clipping on C. Each Y label is a separate site outside these bins.

For Q's between different bins or from a bin to Y keep one representative per occupied pair. The resulting simple graph has \(O(\#\text{bins}+|Y|)\) edges. Indeed every simple circuit lifts with one short turn in each visited bin and zero cost at Y. The open Q supports miss all turns. Coincident tips at a join require a single visit. In the positive class the sum of the intervals forces a dyadic. In the broad class use the cited two-broad estimate, absorbing all other terms and their short turns. In the moving class with k records the summed maxima are at least \(kH/A\), minima \(o(kH)\), and endpoint losses \(O(H)\) by uneven interpolation, so k is bounded. The constants are uniform for sufficiently small fixed \(\epsilon\). Apply the longest-path endpoint argument for bounded degeneracy.

Between two different rail bins there are \(o(H)\) records per occupied pair, even counting both orientations, by [two-rail sparsity](two_rails.md) in the moving case. In the other cases even a parallel pair is impossible by the same interval tests. By restricting the projection to these pairs only there are \(O_\epsilon(M)\) such pairs. This costs \(o(MH)\) records and includes repeated destinations on C. Further, at **one** Y label from any **one** open \(P_i\) there are \(o(H)\) starts uniformly, by [one-label sparsity](many_scales.md) in the moving class and the bounded number of bins otherwise.

Only \(O_\epsilon(M)+O(|Y|)=o(MH)\) bin-label pairs occur. Up to that many losses every start going to Y has a mate at its exact label from the same bin. Send \(\epsilon\) to zero sufficiently slowly. We have \(\Omega(MH)\) proposed changes in one of two forms after retaining a linear type.

1. A Q back to the same open path with tip distance \(o(H)\).
2. A Q to Y with a different mate at the same label, its start on the same open path at distance \(o(H)\).

The mate can come from the entire bounded-price class. Each start is assigned to one interval between tips or mates. The lengths are physical.

## 6. Many disjoint changes on each path

By (4) there are at least \(\alpha M\) paths with at least \(\beta H\) proposals apiece at some fixed \(\alpha,\beta>0\). Fix an integer k. On each path try to select k changes on disjoint closed spans. In type 2 allow a label just once **across the whole selection**, including different paths. Each interval chosen blocks \(o(H)\) starts on its rail by intersection, uniformly, since lengths are \(o(H)\) and the starts are distinct integer sites. Locally each chosen label costs \(o(H)\) further starts. Type 1 always succeeds for large H.

In type 2 process paths in any order, reserving only labels of fully successful paths. If \(\Omega(M)\) paths failed, each has at least \(\beta H/2\) starts going to the final set of \(O(kM)\) reserved labels. Indeed with that many free at its turn the local greedy selection would have succeeded. Thus each failed path sees a uniformly diverging number of **different** reserved labels. A subset of \(o(M)\) labels hits \(\Omega(M)\) failed paths. With minimum number t, for example, select each label with probability \(1/\sqrt t\) and use the expected size and miss probability at most \(\exp(-\sqrt t)\). Extend one Q from the C start of each hit path by its \(P_i\) prefix, using no other Q or label. These are private arms of diverging price to \(o(M)\) off-C sites, forbidden by the exterior bound.

Thus for each fixed k eventually at least \(\alpha M/2\) paths succeed. Take k tending to infinity sufficiently slowly with \(k\le H\). In each successful path substitute all k changes. Each type 2 change uses its label just once. All open Q supports are disjoint, no other B sites occur on the detours, and the closed spans are disjoint. This gives one simple C-ear per successful path with the original C contacts. Different ears remain private except possibly at their last C sites. Each has at most \(C_1H+2Ak=O(H)\) steps and effective price sum at least kH. This contradicts [arms (2)](arms.md) and proves (2) here.

No single cycle through different final ears is needed. Privacy permits the actual pair and projection tests proved separately in the arm theorem. A label on a retained rail was never used as a free external point.

## 7. Scope

No assumption that 3-connectivity survives a price deletion is used. In particular the labels off the second base need only be sublinear on the **larger** scale MH. The conclusion requires the least unpaid nonexceptional price to be \(o(n/M)\). It does not bound \(n/M\) unconditionally. This leaves a separate order problem even under the moving-window premise. The finite first failure and the physical order comparison are unaffected.
