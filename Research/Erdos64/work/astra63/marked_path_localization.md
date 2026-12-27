# Paths between true marks when the interiors of strings are not charged

This is a conditional ingredient of [the finite coverage theorem](anchored_application.md). A patch hypothesis is isolated below and proved in [the marked geometry](anchored_geometry.md#the-patches-with-two-bounded-arms). We use the earlier written fan, separator and line results.

## Why mark-to-mark paths

If a long chain of bounded pieces lies behind two sites, it need not cost much in outside vertices. It can support a long path regardless of where the branching sites are. In this lemma only the distinguished sites, called anchors, count in the lower expansion estimate. Optimize disjoint paths with **both ends at actual marks**. Closing a single one at the common apex controls its whole order by the anchor count on it. The price of this choice is that a long path off the packing need not itself be eligible. We will check the replacement for that comparison using one separator with allowance one.

## Setting

Take an infinite locally finite 2-connected graph B of maximum degree three. At each site x there is a finite connected private group \(E_x\) including x, possibly the singleton. Let L consist of B and these groups with no other edges. Different groups are disjoint. There are actual marks M in L such that joining all of them to a fresh common z gives a simple dyadic-free graph \(L^+\). Every physical vertex has degree three counting a mark as one extra incidence. Assume every finite one-defect witness is excluded after at most one vertex deletion for an embedding in L. Each nontrivial group contains a mark off its base. No graph includes z for a degree or mass transport assertion about L itself.

Let J be the marked bases, those x with a mark in \(E_x\). Each such base has degree two in B, and the other B vertices degree three. For \(x\in J\) let \(q_x\) be the maximum length from x to z within its group and its mark edges, the last edge included. Assume an anchor set \(A_0\subseteq V(B)\) containing J. Assume a finite constant K with these properties.

* For each finite \(U\subseteq V(B)-J\), \(|U\cap A_0|\le K|\partial_B U|\).
* Every path in L between two distinct marks, counting anchors only in \(A_0\), has order at most \(K(1+\#\text{anchors on the path})\). Also \(|E_x|\le K(1+q_x)\) for \(x\in J\). In particular for different \(x,y\in J\),
\[
                  q_x+q_y\le (2K+1)(1+d_B(x,y)).                 \tag{1}
\]
Indeed use the two maximizing arms with a shortest B path. They are private on the two ends. The marked path has order \(q_x+q_y+d_B(x,y)-1\) and at most \(d_B(x,y)+1\) bare anchors.
* For every finite \(V\subset B\) one can keep a set \(V'\subseteq V\) containing all its anchors, of order at most \(K(|A_0\cap V|+|\partial_B V|)\), with at most \(K|\partial_B V|\) edges to its complement in B. We call this the volume assumption. It will be proved using even edge sets in the application. It does not assert that V itself is small.
* **Patch hypothesis.** In any sequence of finite \(V\subset B\) with \(s=|V\cap A_0|\to\infty,\ |\partial_B V|=o(s)\), assume the following. Use one fixed finite list of translated menus as in [patches](patch_menus.md#the-patch-input-needed-by-the-rank-cuts). There is a fixed order bound H such that for each fixed r, eventually V contains an induced 2-connected patch J' of order at most H with the all-pairs menu property and two distinct marked bases. Their prices are bounded by \(L_0=(2K+1)H\) by (1). This same patch lies in some 2-connected envelope in V of circumference at least r. The eventual threshold may depend on r. We require uniform H and list across the sequences under test.

Under these conditions there is no sequence of finite \(V\subset B\) with \(s\to\infty\) and \(|\partial_B V|=o(s)\).

## Optimal systems

Assume such a sequence. Fix the finite induced B graph on V, attaching the entire \(E_x\) for all its sites, always without z. Use \(h=1+|\partial_B V|\). Among systems of at most h vertex-disjoint paths with distinct endpoints in M on each path, maximize the total number m of vertices. There is no parity requirement. Then \(h=o(m)\). Indeed otherwise on some subsequence a maximal packing of paths of any sufficiently large fixed order *or longer* may be considered as follows. If \(m\le Ch\), a maximum system of any at most h paths each of order greater than \(2C\) uses fewer than h paths and covers \(O(h)\) sites. Delete its base sites. A path not touching B uses just one group, so also exclude that group's base. This deletes \(O(h)\) sites in B, adding \(O(h)\) outside neighbors. The patch hypothesis with a sufficiently large fixed circumference gives a 2-connected envelope there with two marked bases. They link disjointly to a longest cycle of that region and through its longer arc, giving a path longer than \(2C\). Extend to the two actual marks in their intact groups, a contradiction.

Each chosen path either lies in one group or uses a B interval with a possible group portion at each end. Let A be the set of B vertices used. The second hypothesis gives
\[
                         |A\cap A_0|\ge m/K-h.
\]
In particular \(|A|=\Theta(m)\). Include among initially forbidden B vertices the sites with a missing B neighbor, the B ends of all these intervals and the bases of any other groups visited. Their total is \(O(h)\). For the last instruction it suffices to exclude bases of paths confined to one group. A path moving between different groups can use only its end groups off B.

Deleting the other paths leaves each original physical path longest among all paths between any two distinct surviving marks, since a better path would replace it. In particular it is longest between its own ends. We make no joins between different paths.

Put \(M_0=m/h\to\infty\). Any mark-to-mark path wholly off the system has order at most \(M_0\) by adding it or replacing a shortest path. We record two further consequences.

1. A 2-connected block of the remaining base graph with two available marked bases has circumference at most \(2M_0\), by the longer-arc comparison just used. Both bases must have their groups available. In every use they avoid A and the initial exclusions.
2. In disjoint private approaches from distinct system tips to new marked endpoints, with interiors off the system, at most \(O(h)\) approaches have price greater than \(4M_0\). Indeed if \(h=1\) just one such approach joined to a side of the old path gives a longer marked path. If there is room for an extra path, or \(h\ge2\) paths are in use with no room left, two such tips within \(M_0\) along the same original path are impossible. Split that path, following its prefix to the first tip and taking the first arm, and using the second arm with the suffix from the second tip. These two marked paths gain more than \(7M_0\) in total order, allowing deletion of a shortest *other* old path if necessary, of order at most \(m/(h-1)\le2M_0\). Thus the tips cost at most h plus the total order divided by \(M_0\).

No upper bound on the maximum length of a completely unmarked off-system path has been used.

## Two-start bound

In \(B[V]\) delete the initial exclusions to get F. Test patches as in the hypothesis, with fixed order bound H and both patch and envelope in \(F-A\), as the envelope circumference requirement \(R\to\infty\). There are only \(o(m)\) disjoint test patches **jointly linked by two starts each** in F to \(A\cap F\). The starts may be any two distinct sites in each patch. The links are vertex-disjoint including ends. Envelopes may overlap.

We adapt [the carrier argument](r2.md#three-exits-with-possibly-overlapping-envelopes). Two starts suffice because each carrying block supplies a private route to a genuine mark. First consider supports with two distinct tips on the original system, a simple ear of length b and adjustable ears of lengths \(p+T\) with \(p+\max T\le b\) for T from the fixed list. Ears miss z. Each support meets the system only at its tips. Distinct supports are disjoint apart from the optional z.

* With both tips on one original path, require also a route from one tip to z within the support costing \(O(b)\) and missing every other site of the system. Apply [the positive common-hub estimate](one_hub_fans.md#positive-criterion-at-a-common-hub) on that path with the other system paths deleted, by the marked-end optimality above. It gives \(o(m)\) supports for diverging minimum b, summing over original paths. At \(D/c\le b\le cD\) for fixed c its proof [at each scale](one_hub_fans.md#counting-by-long-price) gives \(O(m/\log^2 D)\), summable over dyadic D. Within one support the z route and the ears need not be realized together.
* For tips on different paths with \(D/c\le b\le cD,\ D=O(M_0)\), cut each physical path into bins of \(\lfloor D/(128c)\rfloor\) sites with a possibly shorter last bin. There are \(O(m/D)\) bins since \(h=O(m/D)\). Two supports cannot join the same two bins. Otherwise remove the short gap between tips on each of the two original paths. Use each of the two ears to join corresponding exposed ends, giving two marked paths. This works for either order of tips. The paths are simple and disjoint, retaining all four old marked ends, and total order increases. Thus [finite-menu projection](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate) on the simple bin graph, with prices \(O(D)\), gives \(O(mD^{-2/9}\log^{14/3}(2D))\) at this scale, again summable on dyadic D.

### Long approaches

Trim each link to its first system hit towards the system and its last patch hit before that tip. The conflicts made when a link meets another patch have at most H incoming conflicts per patch, using disjointness of links. In every subfamily keep at least a \(1/(2H+1)\) fraction without conflicts by the average degree bound in each induced conflict graph. A link can then be extended through its own patch to a marked base and thence to an actual mark. Taking one long link per such pair, consequence 2 bounds the number of original pairs having a link longer than \(4M_0\) by \(O_H(h)=o(m)\).

For any diverging T, only \(o(m)\) pairs have a link of length at least T. Otherwise keep a positive fraction without conflicts after the preceding discard. The two links and a longest passage in the patch between their contacts give \(T\le b\le8M_0+H\), and the patch supplies the adjustable options. Either tip also reaches z at cost at most \(b+H+L_0\) by a private marked group. Apply the two support counts, grouping inter-path prices by dyadic floor. This proves the assertion.

Suppose for contradiction there are linearly many linked pairs. For a large fixed T a positive fraction remain with both links bounded by T. Otherwise a slowly diverging T contradicts the last paragraph.

### Reassigning bounded approaches

Each retained patch lies in a 2-connected block of \(F-A\) of circumference at least R since its envelope lies in that block. Use just the blocks carrying retained patches, called carriers. They are pairwise vertex-disjoint by maximum degree three. Each has circumference at most \(2M_0\) by consequence 1, and contains a marked base of price at most \(L_0\) in a designated patch. The groups used are available since we excluded bases of groups used by paths confined to those groups.

Work separately at each dyadic \(D\le\text{circumference}<2D\). For all pairs assigned to this scale stop each approach from its tip at the first hit of **any** carrier of this scale. Hits are distinct and approaches are disjoint and miss all such carriers internally. If there are n approaches at this scale, there were at most \(n/2\) carriers before reassignment. Hence at least \(n/2\) approaches end at carriers receiving at least two. Write t for the number received at a carrier.

Between any two hits in one carrier there is a simple route of length between \(D/2\) and \(O(D)\), adjustable options using its designated patch bounded by \(O(D)\), and a coherent tree route of length \(O(D)\). Use [the two-link construction](r2.md#distinct-carriers) to a longest cycle or to the patch with the [menu version](patch_menus.md#the-patch-input-needed-by-the-rank-cuts). Specifically two starts outside a target link to distinct first hits with total length at most twice the circumference. Put each on a cycle with a different assigned target vertex. In the union at least one assigned pair remains linked after any single deletion. Apply Menger there. For starts already in the target use trivial hits and route a possible other approach avoiding the first hit along a common cycle. The longer arc of a longest cycle gives the lower bound. For coherence use one breadth-first tree, since any two carrier sites share a cycle. Increase the long option to the largest menu price if necessary. Adding the two bounded approaches preserves comparability to D. One tip can reach z by its approach, a shortest path to the designated marked base in that carrier and its group, of total cost \(O(D)\). This applies even if the original approaches to that patch have been reassigned elsewhere. We use just one turn per carrier in any physical test.

### Counting all multiplicities

Use \(D/128\)-site bins on the individual original paths at this scale, allowing shorter final bins. Their number is \(O(m/D)\) since \(D\le2M_0\). A carrier has at most one tip in any bin by replacing a short path interval with its long ear. At distinct bins on one path, two carriers supplying that same bin pair have opposite tip orders there. Agreement would let us replace two short gaps by two ears, reversing the intervening interval and increasing order. On two different paths the bin pair cannot recur by the earlier swap. Hence no two carriers can share three bins. For three common bins on one path their two tip orders would have to reverse at every pair of bins.

* For \(2\le t<16\) choose two tips per carrier. The two support counts, with b comparable to D and with the z route just supplied, bound the total tips here by
\[
               O\big(m/\log^2 D+mD^{-2/9}\log^{14/3}(2D)\big).
\]
* For \(16\le t<D^8\) call a bin pair heavy if used by at least four carriers. It lies on a single physical path by the swap. The heavy graph is noncrossing on each path, by the [four-ear comparison](fan_scales.md#separating-close-tips). Indeed for two interlacing bin pairs take two carriers for each, all four different. By opposite orders the endpoints pair as 16,25,38,47 in order along that path. Traverse 1,6,7,4,5,2,3,8 between the old prefix and suffix, omitting just four short gaps, a strict gain. No parity test is needed. Thus among t occupied bins there are at most \(2t\) heavy pairs. For \(a\le t<2a\) dyadic a, sample each bin with probability \(1/(2a)\) independently. With probability bounded below at an absolute constant exactly two occupied bins of a given such carrier are sampled and their pair is light. Keep one carrier per such pair at loss at most three. Apply finite-menu projection to the sampled bins, using just one pair per kept carrier. Taking expectations gives \(O((m/(Da))D^{7/9}\log^{14/3}(2D))\) carriers in this range. Summing tips over \(O(\log D)\) classes costs \(O(mD^{-2/9}\log^{17/3}(2D))\).
* For \(t\ge D^8\) there are at most \(m/D^8\) carriers. In each bin meeting two or more of them take one pair. Keep one bin per pair, losing at most half by the three-common-bins exclusion. The passage along the bin with the two approaches makes an edge between carriers. Different such edges have disjoint interiors, avoid carriers internally and have distinct contacts there. The logical graph is simple. At a carrier each turn has the menu and the coherent tree price above, so the [menu turn projection](patch_menus.md#turns-from-finitely-many-menus) at price bound \(O(D)\) gives average degree \(O(D^4)\). Lifting uses one turn in each carrier on a logical simple cycle. Thus \(O(m/D^4)\) bins meet two or more such carriers. Even counting D tips per such bin and one per other bin, the total is \(O(m/D)\).

These bounds cover at least half the approaches at each scale. Their dyadic tails for \(D\ge R/2\) are \(o(m)\), contradicting the positive fraction. This proves the two-start bound.

## One separator

For every fixed tolerance \(\alpha>0\) we can find \(R'\subseteq V\) with
\[
       |A-R'|+|\partial_B R'|\le\alpha m,\qquad
              |A_0\cap R'|\le C_\alpha m .                         \tag{2}
\]
Suppose instead the minimum ratio of anchor count to m over the eligible sets tends to infinity. There are eligible sets since V itself qualifies eventually. In any such set remove A and the initial exclusions. The remainder has \(\omega(m)\) anchors with \(O(m)\) boundary in B. The patch assertion holds uniformly on these remainders for any fixed required envelope circumference, by selecting a failure sequence otherwise. Thus we may choose a single threshold R diverging sufficiently slowly to apply on every one of them. The patch order H stays fixed.

Choose a maximum family of disjoint test patches with two starts each jointly linked in F to the target \(A\cap F\), at threshold R. Their combined order is \(o(m)\). Let X be all chosen starts and \(d=|X|\). Any other test patch P disjoint from all chosen ones satisfies
\[
                    \lambda_F(X\cup P,A\cap F)\le d+1 .
\]
Indeed two more disjoint paths could be added while retaining saturation of X by the source augmentation argument of [the separator assembly](r2.md#assembling-the-two-cuts). In detail augment the integral linkage in a vertex-capacitated network with all sites of P also available as starts. Simple residual augmentations never enter the source and thus never release a used source edge. Flow decomposition after two augmentations would give the larger family.

Apply [the simultaneous separator](r2.md#the-return-core-and-a-separator-lemma) with allowance one and then delete the chosen patches. Including the initial exclusions this costs \(o(m)\) sites C. Each test patch still entirely present has at most one disjoint link to the surviving A. Take the return core in \(B[V]-C\), consisting of all surviving A sites and all sites on simple paths between distinct surviving A sites with interiors off A. Any two different sites of this core have two disjoint links in it to surviving A. After any single deletion a surviving start still has a path to a surviving target, so Menger applies. Consequently no test patch survives wholly in the core.

Each off-core component adjacent to the core has just one core neighbor by the same two links. Two neighbors would put a path through the component in the core. Each such component must have a B edge to C, since all missing incidences from V were excluded initially and B has no finite side behind one vertex. There are at most \(3|C|\) such joints. Remove the joints and keep the core sites remaining. This gives an \(R'\) missing \(o(m)\) A sites and with \(o(m)\) boundary in B. After removing A it must contain a test patch by the choice of R. This contradicts the core exclusion and proves (2).

## From anchors to a localized line law

Let \(A_* = A\cap A_0,\ C'=2K+1\). Use the volume assumption on \(R'\) from (2) to keep \(W\subseteq R'\) of order \(O_{\alpha,K}(m)\) with
\[
          |A_*-W|\le\alpha m,\qquad |\partial_B W|\le K\alpha m .
\]
There is no need for W to contain most of the unanchored A sites. Discard the sole marked base in each component of \(B[W]\) with exactly one marked base, at cost at most \(3|\partial_B W|\) sites. In a component with at least two marked bases, use (1) for the intrinsic balls of radii \(\lfloor q_x/(8C')\rfloor\) at marked bases with \(q_x\ge8C'\). These balls are disjoint since their radii sum to at most \((1+d_B(x,y))/8<d_B(x,y)\). Each contains at least its radius plus one sites by a path to another marked base. Thus the sum of the \(q_x\)'s in this component is \(O_K\) of its order. Adjoin all groups over the retained sites of W. The resulting physical set \(U_\alpha\) has order \(O_{\alpha,K}(m)\), boundary in L of order \(O_K(\alpha m)\), and misses only \(O_K(\alpha m)\) sites of \(A_*\).

Take uniform roots on A, retaining the bare paths and using the full physical graph on V with its groups. Degrees are at most three, and there are \(o(m)\) original damaged sites and endpoints. In a subsequential limit the paths give lines, with mass transport between line sites by double counting. All finite one-deletion comparisons, physical degrees counting original marks, and dyadic exclusion at the common apex transfer. Take joint limits of the sets \(U_\alpha\) at countably many fixed tolerances tending to zero.

Condition on the **invariant event** E that some \(A_*\) site occurs anywhere in the connected root component. This has probability at least \(1/K\) and preserves line-site transport. We do not condition on the root being an anchor. The [finite-volume transfer](line_intensity.md#basic-rules) gives finite intensity of each \(U_\alpha\) and boundary intensity \(O_K(\alpha)\), since conditioning costs at most a factor \(1/\Pr(E)\). Indeed for each fixed assignment radius, assigning sites to nearest line sites, the sums before conditioning are bounded by the corresponding total sizes divided by \(|A|\). Then increase that radius. For fixed j a root missing \(U_\alpha\) within j of an \(A_*\) site lies within j of either a missed such site or the outside boundary of \(U_\alpha\). This has probability \(O_{j,K}(\alpha)\) by bounded degree. Taking \(\alpha\downarrow0\) and then \(j\to\infty\) gives root inclusion with probability tending to one on E. Hence [localized marks](marked_localized.md) excludes actual marks anywhere on E. That theorem requires no optimality for the bare lines.

In the finite samples there are now \(o(m)\) marked bases with \(q_x\le T\) within bare distance j of \(A_*\) in V, for each fixed j,T. Each brings a physical mark within \(j+T\) of an \(A_*\) site, and degrees are bounded. For the others within distance j choose one nearest \(A_*\) site. By (1) assignments along any one original bare path have spacing at least \(T/C'-1-2j\), so for sufficiently large T their number is \(O_K(m/T)+h\). Take the limit in the sequence before increasing T. This gives \(o(m)\) marked bases within each fixed distance j of \(A_*\).

Start layers inside W from \(A_*\cap W\). Keep all sites up to just before a layer of order at most \(\alpha m\), which occurs within a fixed \(j=j(\alpha,K,C_\alpha)\) by the volume bound. Delete all remaining marked bases, costing \(o(m)\) by the last paragraph. The resulting finite U avoids J and satisfies
\[
              |U\cap A_0|\ge m/K-h-\alpha m-o(m),\qquad
                       |\partial_B U|=O_K(\alpha m)+o(m).
\]
The coefficient in the boundary term is independent of the volume and radius cutoffs. Choosing \(\alpha\) sufficiently small contradicts anchor expansion. This proves the localization statement.
