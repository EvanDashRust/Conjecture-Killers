# A necessary nearly complete ladder of one-sided powers

31 December 2026 UTC. This gives a replacement for the *assumed* two-pole trichotomy of [maximum passages](pure_bin_maximum.md#1-data-and-one-local-hypothesis). Only the one- and two-spare comparisons and the already stated matching, geometric and mixed inputs are used. The conclusion is structural. The resulting ladder has to be excluded separately.

## 1. Sequence and parameters

Suppose a sequence of finite simple dyadic-free graphs \(G\) of order \(n\le2N\), N the least one-defect order including infinity, has \(O(n^{1-\epsilon})\) sites below degree three with \(\epsilon>0\) fixed, and cycles of length \(n^{1-o(1)}\). Use [the reserve and exact reduction](small_star_circumference.md#2-getting-the-reserve-and-exact-setting), **without** either high-degree hypothesis. Include in H the labeled sites there but do not include all sites of degree four or greater. We may take \(g=e/\gcd(e,4)\to\infty\). Indeed use the fixed-width exterior result for each desired width, letting the width increase to infinity sufficiently slowly that the bounded order for that width stays below U of the [residue construction](simultaneous_changes.md#2-physical-setup). All simultaneous-change bounds are uniform for this volume. Alternatively take a diagonal subsequence of the individual fixed-width arguments. For a damaged setting it suffices instead to be given such exact data with the actual comparisons and incidence setup already licensed.

Use \(P_X\) and t of [whole-bin passages](pure_bin_maximum.md#2-forming-the-maximum-routes). We will obtain a vertex-disjoint matching of pole pairs covering \(t-o(t)\) of the \(t+o(t)\) sites of these paths. Each such pair belongs to a single path. In each path the pairs are laminar, meaning closed spans are nested or disjoint. Their spans have length at least g. Apart from \(o(t)\) more losses these pairs consist of runs with one pair directly inside the next, advancing **one physical edge on each flank** at every step. In these runs each individual pair connects to a private interior through one incidence at its low pole and two at its high pole. The terms low and high here describe incidences in the *auxiliary alternative*; the low pole need not have degree exactly three in the full graph. The high pole has degree at least four in G.

## 2. Paying one power in place of two

Follow [maximum passages §§2–5](pure_bin_maximum.md#2-forming-the-maximum-routes) through the choice of assignments and the successful local H folds, without yet invoking the local hypothesis. Include all bin ends in J, costing only a small term. The nonbivalent demands at a remaining decision are a nonempty subset of its two poles a,b. Each demand position was assigned at most once. Its chosen alternative U and all its hanging parts have disjoint open supports away from the path relative to other assigned alternatives. The actual alternative misses the old bin internally. The two-pole service hypothesis would have been invoked only where **both** poles are outside J.

Use the following list at a successful H fold with both poles unmarked. The single folded vertex is y. Count as proper only paths between two of a,b,y that miss the third. In particular each proper power from a or b to y lifts to an actual H end. The order is strictly below N.

* If a proper a,b price is a power or has a complementary proper a,b price summing to a dyadic, its poles were already paid by [the laminar charge](pure_bin_maximum.md#4-laminar-price-charge).
* Whenever there are powers to y from both poles, or two different powers at one pole, use the normal service, choosing one if just one demand is present. This includes **every constant** through price by [the two exact offers](apex_positive_ladders.md#two-offers-in-the-exact-case). The actual open part of U is connected, all open vertices are full, and the proper constant through price would be at least three, as required there.
* In the remaining case there is at least one proper power to y. Indeed identify a,b,y together, retaining only their incidences to the open part. A duplicate gives two, otherwise the merger is full and the one-defect test gives a dyadic. It opens between different preimages by the successful fold. A power between a,b is excluded. Thus exactly **one price at one pole** remains, allowing multiple routes of that price. Use it. If only one site has a demand, it has paid one site, even when the actual pole furnishing it is the other one. When both have demands call this a deficient pair. We give it only one offer and charge two demand sites.

The other U assignments, direct incidences, hanging parts and eligible mixed positions are as in [maximum passages §§5–6](pure_bin_maximum.md#5-folding-locally-only-with-repeated-poles) and [mixed service](mixed_maximum_service.md). Adding the last type does not increase multiplicity at any origin beyond the earlier bound of \(2K\) proper arrivals, since it contributed at most two even under the original rule. All such arrivals are proper to an original H site. Equal powers at one pole from two different U therefore still cost \(O(K |H|\log(2n))\) offers after thinning by the possible competing use of either U at one other pole. The other service steps still contribute at most \(O(\log(2n))\) per origin, with the same privacy. In particular a shifted offer from another U, or a mixed star with this very pole as center, can be present. No assumption of unique origin across roles is made.

Each deficient pair consumes **two** differently assigned sites. These pairs consequently have distinct endpoints even before thinning away lost offers. They are a submatching of the laminar decisions on the maximum passages, and their proper through prices vary by at least g. Their selected spans are at least this long by maximality.

## 3. Tightness and bounded test lengths

The argument of [mixed service §§1–5](mixed_maximum_service.md#1-hypotheses-and-demands) applies with one modification in the thresholds. We give the details to make the loss \(o(t)\). Choose \(\alpha>0\) small as there so \(|H|+\#\mathrm{bins}=O(n^{1-\alpha})\), \(|J|=O(n^{1-\alpha/20})\) and \(K=\lceil n^{\alpha/20}\rceil\) at the preliminary pole cut. All powers of n in these bounds can be fixed independently of the growing g. Choose \(s=s(n)\to\infty\) sufficiently slowly that
\[
                 Q_0=\left\lceil n^{\alpha/(1000s)}\right\rceil
                       \gg (n/t)\log^{10}(2n)
\]
with diverging ratio. This is possible since \(t=n^{1-o(1)}\). Use \(j=1,\ldots,s\) in the group gap selection, with
\[
                K_1=n^{j\alpha/(100s)},\qquad
                K_2=n^{(j+1)\alpha/(100s)} .
\]
Thus the lost intermediate groups cost \(O(t/s)=o(t)\). Enlarging J by the selected high centers and joints gives \(|Z|=O(n/K_2)\). Here \(K_2\le n^{\alpha/50}\), and \(K_2/K_1\gg Q_0^{10}\). Every preliminary loss still vanishes relative to t. In particular \(K_1 |H|\log(2n)=o(t)\).

Use any dyadic \(4Q_0<D\le8Q_0\). All long-offer and image collision losses of the cited argument are
\[
 O\left(\frac n{Q_0}+Q_0^2(1+K_1+\log(2n))|Z|\log^2(2n)\right)
                             =o(t).
\]
Offers lost in these filters may lose up to two demand credits each. Powers based at a common site in different roles are included in all the filters. After filtering there are no coincidences between different groups. Two offers in a normal pure group can lose at most one image. A deficient pair, being a single offer, always earns two images. The distinction between *one* genuine mixed movement repeated inside a star and two powers of a pure group is unchanged.

Let R be the number of deficient pairs before these losses. The remaining \(t-2R\) demands, up to \(o(t)\) sites, earn at least \(4/3\) images per demand in total. These demands are assigned at their nominal sites before any move of the actual origin. In particular a star pays at most \(a+1\) nominal sites with a offers when \(a\ge2\). If its center is also a site assigned elsewhere, the star pays at most a and its credit does not decrease. The image bound is therefore
\[
                 2R+\frac43(t-2R)-o(t)
                       \le t+O((D+1)\#\mathrm{bins})=t+o(t).
\]
It follows that \(2R=t-o(t)\). Remove every deficient pair lost in the filters. In particular both endpoints can be required outside Z after removal of \(O(|Z|)=o(t)\) pairs. The power on the retained pairs is at most \(Q_0\). Its two images
\[
                             i+p,\quad i-p+D
\]
at its actual pole i are mutually distinct over the retained pairs on a given path. Over all paths these images alone miss only \(o(t)\) slots in the disjoint image axes of respective lengths \(t_X+D\), including all endpoint roundings. This is a conclusion for a specified D. Repeating the comparison for any fixed number of different shifts with \(4Q_0<D\le C Q_0\), C fixed, removes only \(o(t)\) more pairs. Equivalently for several shifts use all the same off-path privacy tests, trimming the allowed margins to the largest shift.

## 4. The pole degrees and alignment

For a retained deficient U the through core of the open body with a and b (without y) has a nonbridge block, since the proper prices are not constant. It has at least three internal bivalents. Otherwise a nonbridge block on its terminal chain has at most two apart from its two chain contacts and gives a change of one or two by [the two-spare theorem](fixed_two_spare_step.md) and extension through the other terms. These three internal bivalents need restorations at y, direct or in different hanging parts. A hanging part without y would violate the one-defect comparison. Hence y has degree at least three in the actual successful fold.

Each pole has degree one or two in U. If one had higher degree, at most the other would be deficient, pruning it if it were a leaf, impossible below N. If one pole has degree one, prune it and merge y with the other pole. The merger is full unless a duplicate gives two, and at most the neighbor of the pruned pole is bivalent. We thus obtain a **proper** power at the other pole. In particular a retained deficient pair has type \(1+2\) or \(2+2\), with its unique powered pole of degree two in the first case. The actual y edges to the open part fully account for every degree here. No artificial arm at an unaccounted bivalent was used.

On each path use the containment forest of the retained spans, with edges joining a pair to its maximal proper subspans. Leaves are disjoint and have length at least g, so there are at most \(t/g=o(t)\) in total. The number of branching nodes and the sum of their child counts cost \(O(t/g)\). At a unary parent, all sites strictly between corresponding endpoints of parent and only child are unmatched. Indeed a matched pair there would violate containment, maximality of the child or disjointness of endpoints. Such open margins are disjoint across the unary nodes. They therefore cost \(o(t)\) sites altogether. After breaking at these exceptions we have \(o(t)\) runs. Every successive pair in one run is nested with consecutive endpoints on each of its two sides.

## 5. Joint folds along the runs

For any fixed positive integer l take any l consecutive pairs on a run, including their l distinct U bodies with all incident H edges and the two strings of \(\ell-1\) actual maximum-path edges connecting corresponding poles. The bodies meet the paths only at their poles. They have no shared open sites and do not contain any other selected pole. Fold **only** the H ends at one common vertex y. All other vertices remain separate. This test lies in one original bin and its pure attachments except for the restored terminal y, so it has order below N. A duplicate or a new dyadic opens to a power between different actual H sites. Every collection of position-disjoint windows has private opening interiors, since poles in the matching are distinct and the intervening edges have no further internal sites. A maximal disjoint list of failed windows therefore has size \(O(|H|\log(2n))\). Remove all pairs in such windows. Their removal makes every remaining contiguous window of that length safe, where the runs are split at removed sites. The cost for lengths up to any fixed bound L is \(O(L^2 |H|\log(2n))=o(t)\). The same works for L growing sufficiently slowly. All shorter simultaneous tests using subsets of these actual edges and the same fold are then licensed.

In a safe two-pair window each pole receives exactly one extra edge on its side of the strip. If either pair had type \(2+2\), every site would be full except at most the other pair's single low pole which has degree two. This contradicts N. Thus, omitting singleton runs which cost \(o(t)\) sites, we have only \(1+2\) pairs. We retain \(t-o(t)\) matched sites in \(o(t)\) runs. The two added edges need not have been in the old bin route X. They were real edges of the selected path \(P_X\) in G.

The high pole of each such pair is internal to \(P_X\), with two distinct unused U incidences as well as its two path neighbors. Consequently **if G has no adjacent sites of degree at least four**, successive high poles along every run must be on alternating sides. This applies to edge-minimal graphs for the degree requirement. Without this extra assumption no alternating conclusion is used here. Trimming a high-high edge on a long cycle is not automatically a preservation of circumference.

## 6. Shifted single-site tests

For the high pole i there is also a proper route to y of length \(q-1\) for some power \(q\ge4\). Add one edge from i to y in the successful single U and omit the low leaf. No original edge between these terminals was retained. The high pole becomes full, y was already full, and only the neighbor of the low leaf can be bivalent. A forced dyadic uses the new edge since the original fold was successful. Removing it gives the stated price, which opens to a real H vertex on unfolding.

This route can share internal vertices with the first proper power p at i but still has no other path visit. Both types at distinct pairs are independent up to the actual exterior end labels. The sums of their actual lengths cost \(O(n)\). Thus \(q\le Q_0\) can be required as well after dropping \(o(t)\) pairs. None of these comparisons is a claim that p and \(q-1\) can be used together in one body.

The exact-regime output is the aligned matching, the locally successful simultaneous folds and the actual high-pole power and shifted price. Divisibility of all internal U prices concerns the routes avoiding the exterior vertex y. It does not imply a congruence for their separate arms to y.
