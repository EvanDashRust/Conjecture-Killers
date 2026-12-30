# Simultaneous forks from the occupied rim

30 December 2026 UTC. This extends Vivian [Pass 564 §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/d6485688/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-564.md) from one group to the entire bank. The loss is a constant fraction and the additional outcome is a set of repeated **off-rim** vertices. Distances are now relative to each individual score. The new routing can sacrifice donors. It uses no numerical arms or copies of a repeated vertex in an actual cycle.

## 1. Statement

Use the top opening of [mixed rim access](mixed_rim_access.md#1-the-escape), the maximum-score circuit C with [cutoff M](local_switch_arms.md#1-statement), and the [compulsory occupied bank](marked_rim_access.md#8-consequence-with-the-marked-ladder-forest). Write A for the sites of C, Y for its \(o(M)\) receivers. From each record choose a proper logical arm \(P_i\) from its distinct start \(x_i\in A-Y\) to \(y_i\in Y\), attaining its largest offered **score** \(w_i\). Their interiors are mutually disjoint off C. The minimum H of the scores tends to infinity. All path comparisons take place in the actual opening, omitting the virtual marker. Use its 3-connected completion only for separations.

Fix \(0<\theta<1/2\). Apart from \(O_\theta(M/H^\theta)\) records, set aside all arms whose score **before the last step** is at most
\[
                         (6w_i^\theta+2)^2.                         \tag{1}
\]
On any positive linear subfamily of the remainder, along a subsequence, one of the following holds for \(\Omega(M)\) records.

1. The **entire** designated paths survive with a third leg from an internal vertex \(t_i\) of each \(P_i\) to a site \(z_i\in A-\{x_i,y_i\}\). These forks are simultaneously disjoint except for repeated y ends or repeated z ends. The three roles on C can be taken disjoint. The new sites obey
\[
                      d_C(x_i,z_i)\ge 2^{-\theta}w_i^\theta,        \tag{2}
\]
where \(d_C\) is shorter score distance. Either new pair may be used as an ear, and at least one has score at least \(w_i/2\).
2. The same simultaneous forks exist with third ends \(h_i\) in a set Z of \(o(M)\) actual sites **outside** C. Every used h receives uniformly diverging multiplicity. For records at one h,
\[
                 d_C(x_i,x_j)\ge 2^{-\theta}
                                      \max(w_i,w_j)^\theta.         \tag{3}
\]
Every h is the only shared vertex on its third legs. The new \(x_i,h_i\) paths can all be taken **entirely bare**. In particular all nonbare steps of each retained \(P_i\) are on its \(t_i,y_i\) portion.

All legs are genuine logical paths with all options of their whole slots. No third leg uses C internally. A different offered route for the original adjustable pair might conflict with the new leg. Only the designated route is protected. The proof does not simultaneously install the forks on a cycle.

For the set-aside class (1), the last slot carries \(w_i-o(w_i)\) score. As each step has score at least one, the logical length is \(o(\min(p_i,M))\) for true maximum \(p_i\) of the designated path, using \(w_i\le(b+1)p_i\), \(w_i=O(M)\). These arms meet [the no-rate price hypothesis](no_rate_switches.md#1-a-physical-switched-line-and-the-geometric-precondition). The switch hypothesis is separate. In particular if the off-rim logical degrees are bounded, the only alternative to these short prefixes on a linear scale is a linear system of simultaneous **rim** forks.

## 2. A barrier at each individual start

For each dyadic \(D\le w_i<2D\), lay out C by score and partition its origins into half-open bins of width \(R=D^\theta\), shortening the last bin. Enlarge each bin by R at either end around C and let I run from the first to the last included site in this arc. Thus I has score at most \(3R\), and a site outside I is at distance at least R from every start of the bin. This is well defined since \(w_i=O(M)\), \(w(C)=\Theta(M)\), and H grows. The one-ear comparison puts \(y_i\) outside I.

In the graph F on the off-C sites and the sites of I, with all edges between sites on I omitted, take K to be the sites of I together with the union of proper paths between different such sites. By Pass 564 §2, any simple path in K visiting at most one site of I has score at most \((6R+2)^2\), every F edge within its vertices belongs to K, and each component of \(F-V(K)\) has at most one K neighbor. Thus each arm violating (1) enters a component \(U_i\) through a single gate \(v_i\) of K, and stays in it up to the final edge to \(y_i\). For arms of one bin these components are different even if their receivers are different. They would otherwise need the same gate on disjoint prefinal paths.

Discard components containing either marker pole, at cost at most two records per bin. There are \(O(M/D^\theta)\) occupied bins per class, giving the asserted geometric sum. By 3-connectivity \(U_i\) has a neighbor on C different from \(y_i\) outside I. Otherwise deleting \(v_i,y_i\) disconnects it even in the completion. Take a connector from such a neighbor through \(U_i\) to the first hit \(t_i\) of \(P_i\). Thus \(t_i\) is interior to \(P_i\) and belongs to \(U_i\).

The following property survives **rerouting**. Any walk from \(t_i\) to C, internally off C and avoiding the rest of \(P_i\) throughout, must first meet C outside I. Indeed its only possible earlier escape from \(U_i\) in F is through \(v_i\in P_i\). In particular the outside contact may be another start. Also, if two private third legs meet just at a free off-C end, following one to that end and the other backwards, then following the other path to its start, proves (3) in both directions. This property needs no common choice of I.

## 3. Route in two stages

Fix the selected subfamily of n survivors. Delete A and the open vertices of **all n** old paths temporarily. Call the remaining components free. Read each connector forward from \(t_i\) just to its first subsequent visit to A or any old path. If this is by one edge, store that incidence. Otherwise its interior is in one free component and the first edge gives one arrival there. Count arrivals by donors, allowing equal points of arrival.

Use the following special case of [tree turns](source_activation.md#2-turning-arrivals-in-an-actual-tree) on a connected receiver. In a spanning tree process children first. At each vertex gather direct arrivals and at most one unfinished route from each child. One route passes up. Two pair there and pass nothing. Three or more all stop there with this vertex as their common end, and pass nothing. At the root drop any singleton for now. Tree portions of different outputs are disjoint. Indeed each child either sends a single still-free path, disjoint from every finished output in that subtree, or sends nothing. Only a singleton at the root is lost.

* Use this rule in each free component with at least two arrivals. A pair from i,j provides one fork by keeping i, continuing its leg through the pair to \(t_j\), then using \(P_j\) back to \(x_j\). Sacrifice j. A group of three or more provides as many off-C forks at its common end. A component with a arrivals gives at least \((a-1)/2\ge a/4\) records.
* For a free component with just one arrival retain its entire stored segment to its next hit. Treat these segments and the stored direct edges together. They have disjoint interiors outside the old paths. If the hit is on C, the endpoint is the original additional contact and all such records give rim forks. To separate roles in this case color the actual C sites independently with three colors. Retain triples with their three prescribed colors, for an expected fraction \(1/27\). No distinction among multiple occurrences of a site is made.
* The other hits are in the open part of a **different** \(P_j\). Color the old records independently red or blue with equal probability and retain only red donors hitting blue paths. Some coloring keeps at least a quarter. On each blue path with two or more retained arrivals use the tree rule on its **open** part. The segments bring the red donors to their arrival sites. The same pair and group constructions work, again giving at least a quarter of these arrivals as records. For a blue path with just one retained arrival, continue to its start \(x_j\) on the blue path. This is a rim fork and uses no other blue path. These blue paths with one arrival are separate from all blue paths used in the tree rule.

Use just one of the three bullet classes, choosing a largest input class. This avoids any interactions between them. In the pair construction the sacrificed old start is distinct from every retained start and outside Y. All new third legs meet their own old paths just at \(t_i\). The blue paths are never kept as donor paths. Thus (2) and (3) follow from the barrier, also for the new endpoints reached via pairing. In the rim case the two scores from \(t_i\) to \(x_i,y_i\) sum to \(w_i\), giving the stated pair bound.

We obtain at least \(n/81\) forks in total, possibly of both kinds. Take a larger kind. If a positive linear number end on C we are done. If a positive linear number of **different** off-C ends are used, turn one pair at each such end into a rim fork as above. Otherwise on a subsequence the number of used off-C ends is \(o(M)\). Discard multiplicities below a sufficiently slowly increasing threshold, losing \(o(M)\) records. Now the paths from starts to these ends are private off the ends. Whenever such a path has a nonbare step, it supports the true maximum and a unit change. Apply [the off-rim estimate §5](off_rim_price_tail.md#5-consequence-for-ordinary-arms) with [the same cutoff M throughout](local_switch_arms.md#1-statement). Thus all but \(o(M)\) of these nonbare paths have true maximum below any chosen uniformly diverging threshold.

In fact **all but \(o(M)\) paths to Z are bare**. Choose B integral tending to infinity slowly, with \(B=o(H^\theta)\) and \(B|Z|\le M\). Apply the last estimate at B. For the remaining nonbare paths make each h a singleton passive bin. Split C into \(O(M/B)\) active bins by cutting first at the bounded number of exceptional steps from [clipping](clipped_routes.md#1-scope), then greedily limiting score inside each bin to \(B/2\), skipping edges that cause overflow. The count follows by charging each filled bin and its next skipped edge together. Realize the bins at true maxima, giving at most B physical sites each since the remaining steps can be taken to have price at most M. By (3) there is at most one occurrence per bin-h pair. All shorter prices are at most B, the active contacts are distinct and any coincident passive contacts are allowed in [repeated passive projection](repeated_passive_changes.md#1-uniform-saving). Thus these paths number \(O((M/B+|Z|) B^{1-10^{-9}})=o(M)\). In particular the argument also excludes privately supplied bounded-price unit changes on a positive fraction of those same spaced pairs, even via other physically private paths with the required avoidance. This proves outcome 2.

## 4. Consequences and limits

At a common off-C end h, starts of score at least D are separated by \(2^{-\theta}D^\theta\). Conversely, within this same subfamily almost every start has arbitrarily many companions with the **same y** and at least its score in a neighborhood of radius \(c\log^{401}(2+w_i)\), by [close origins](close_origin_projection.md#1-close-companions). They must therefore have **different h**. For the companion count restore the original offered menus alone, without any new third legs. For the spacing use the simultaneous designated paths alone. This gives the two conclusions on the same indices.

There is also a necessary price condition for the two sparse sets Y,Z. The paths \(y_i,t_i,h_i\) are private off those sets. For any **fixed** bound B, only \(O_B(|Y|+|Z|)\) can offer a physical dyadic at most B by [equal-power projection](many_hub_fans.md#charging-witnesses-on-different-hubs), also for price one or two by simplicity and the same lifting argument. One cannot infer the existence of such a choice just from the length of the old arm.

This leaves the cost of a route between two sparse sets, or of a bare approach, uncontrolled. For the rim outcome even an expensive new pair can be unadjustable. If many third sites coincide they are occupied, so they are unavailable as free turning vertices of a circuit already using them. The result gives no finite or unconditional circumference ceiling.

[Checks](check_global_fork_routing.py) and [receipt](check_global_fork_routing.txt) test the tree construction and selected end-to-end routings. These are finite controls, separate from the written proof.
