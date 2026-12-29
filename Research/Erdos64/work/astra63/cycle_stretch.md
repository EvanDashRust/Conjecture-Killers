# A cycle comparable with the circumference must admit large shortcuts

29 December 2026 UTC. Written argument using [the general signed estimate](general_signed_distance.md), [the rail split](geodesic_slots.md), the [one-mark accounting](sparse_logical_detour.md), and the previous localized stationary-line proofs. Only physical unit edges are used in the split.

A later [shorter proof](gap_isolation.md#4-a-one-sided-stretch-consequence) uses a bounded separator at just one macroscopic scale and gives a stronger one-arc result. We retain the proof here because it gives the localization and support estimates directly. [Short generators](short_generators.md) gives a cycle-space consequence even after sparse edge deletions.

## Statement

Let G be finite, simple, 2-connected and dyadic-free with order at most N, the [one-defect minimum](terminal_comparison.md). Let c be its circumference and z the number of bivalent vertices. Fix \(K\ge1\). Suppose a physical cycle C, with m edges, satisfies
\[
                      d_C(a,b)\le K d_G(a,b)                    \tag{1}
\]
for all its vertices, where \(d_C\) counts the shorter arc. As \(c\to\infty\) with \(z=o(c)\), necessarily \(m=o(c)\). Equivalently, for every \(\epsilon>0\),
\[
                          m\le\epsilon c+O_{\epsilon,K}(z+1).
\]
This applies to isometric cycles (\(K=1\)). We can even impose (1) only on **proper ears**, paths through the ambient graph with both tips on C and open interior outside C, since splitting a shortest path at its C visits and using the triangle inequality recovers (1).

Suppose instead on a sequence that \(m\to\infty,\ c=O(m),\ z=o(m)\). We prove:

1. For every fixed \(\alpha>0\) there is a set of at most \(O_{\alpha,K}(m)\) vertices containing all but at most \(\alpha m\) sites of C, with at most \(\alpha m\) outside neighbors, eventually. Constants throughout the proof can depend also on the bound for \(c/m\).
2. Such localization is impossible. A positive fraction of C must survive the compression to actual two-pole slots. But the localized line limit near those sites forces a finite region with at most two exits, incompatible with their survival.

We give details of the first step since neither a 3-connected completion of G itself nor a bound on the numbers of incidences at deleted labels is available.

## 1. Sections and two rails

Use the sections and numerical exponents from [the moving split](logical_geodesic_split.md#one-moving-split). A parent of nominal scale D has an arc I of between \(D/2\) and D sites (allowing harmless rounding), and a connected F meeting C just in I, containing all its path edges. All original incidences are present at unmarked sites of F, except possibly to the recorded exterior labels S. Internal marks are in the terminal core T, the chain of all simple paths between the ends of I. Outside T each component has just one joint. Trimming such a component bearing a mark charges one mark at its joint. Children of different parents are disjoint in their full vertex sets. Off-C labels are never restored.

Split each parent into a large fixed number k of intervals, using gaps of \(L=\lceil D^{.92}\rceil\) omitted sites. Use \(k\ge10\) fixed, sufficiently large for the previous split estimates. Nominal scales start at m and decrease by factors k, distributing surviving lengths evenly up to rounding. The total fractional length lost to gaps along a line of descent is \(O_k(\sum D^{-.08})\) at scales above a sufficiently large fixed bottom cutoff. At the very first split take k intervals around the **circle** with k gaps. The parent graph then is G, with every deficient site marked. No exterior label is present.

At each ordinary split use the whole prefix and suffix on the two sides of each gap as rails. At the circular first step use each pair of whole child arcs as the two rails. Each rail is contained in a semicircle. Distinct rails are at physical distance at least \(L/K\), by (1). Thus there is no direct rail-to-rail edge for large D. For an interval parent, one component off the two rails contains the gap. At the first step at most two such components contain any intervening part of C. Treat these as ordinary throughout.

Let B bound the lengths of [the extended test cycles](geodesic_slots.md#physical-setup). For the first step use \(B=c\). Later take the two classes of exterior C labels along the complement of I to be its two halves starting from the respective ends of I. Each allowed interval between two labels in a class stays on that half. Off C, the extra test uses only one external label and its incident edges. We keep \(B\le D^{1.04}\) before splitting by the test in Section 3 below.

Fix a small constant \(\xi>0\), in particular \(10K\xi<1\); decrease it as needed below. Apart from the intervening components just noted, call a crossing component W ordinary when it supplies a proper return to a single rail of price at least \(\xi L\) with open interior in W. All others are components of \(F-I\) (of \(G-C\) at the circular split). We use these two parts of [the original separation](geodesic_slots.md#one-gap):

* The ordinary components admit a cut of \(O_{K,\xi}((1+B/L)^4)\) sites in total on or off the rails. The monotone rung proof there uses a lower length of \(L/K\), so a spanning additional path can cross at most \(O_K(1+B/L)\) indices. Its disjoint local returns now each use at least \(\xi L\) steps, with at most two exceptional intervening components at the first step. More explicitly, in a monotone list longer than the index bound a second rung in the same component gives a first connection between rungs, yielding two same-rail paths of combined length at least \(2L/K\); with just one rung the ordinary definition gives the required long same-rail return, except at those two components. The original disjoint index selection and cycle bound now give \(O_{K,\xi}((1+B/L)^2)\) monotone rungs. Erdős–Szekeres and Menger give the displayed cut.
* For nonordinary W touching an exterior label use [the same exterior-label proof](geodesic_slots.md#outside-labels), with one class for each adjacent off-C label and two classes on C as above. The charge in rail cuts and internal boundary sites is \(O_K((1+A)(1+B/L)^2)\), where A counts adjacent off-C labels. The common-label connections in that proof are still available, since the exterior C intervals avoid I. There are no such W at the circular split.

Constants may depend on k when taking the common union over the finitely many tests at a parent. It remains to handle the other W. This is where the absence of the three-neighbor condition matters.

## 2. Single-contact costs and nearly closed regions

Take a nonordinary crossing component W with no neighbor in S. Apply [the two-core construction](geodesic_slots.md#components-where-neither-rail-has-a-long-return) with return threshold \(\xi L\). Each contact hull on its rail has length at most \(K\xi L\) by (1). The two cores have every vertex within \(\xi L\) steps of their own rails, so they are disjoint with no edge between them. For two nonsingleton contact sets all crossings use the same pair of core attachments. For a singleton side one takes that sole site as the attachment and uses one bridging component at a time. Use the open bridging set U and its two contacts x,y, as in [the one-mark split](sparse_logical_detour.md#the-one-change-at-a-gap).

If for some crossing such a U has at most one mark, keep one such witness for W. The physical graph on U with x,y and the edges touching U has at most three sites of degree below three, even when one of its contacts is a leaf. It is connected. Join x,y back to their rails by disjoint approaches of lengths at most \(\xi L\) in the contact cores. If the resulting C tips have shorter arc r then \(r\ge L\) and the x,y minimum d satisfies
\[
                       d\ge r/K-2\xi L\ge r/(2K).
\]
Write p for the x,y maximum. Whenever \(p/d\) is bounded the [connected estimate](general_signed_distance.md) gives an actual interval of surplus at least \(a d/2\), for a fixed absolute a and sufficiently large d. We may therefore classify witnesses as follows, uniformly as the lower cutoff tends to infinity.

* The high-ratio ones have \(r=o(p)\).
* Every other witness offers a true rail-to-rail interval of surplus at least \(\sigma r\), with fixed \(\sigma>0\). Indeed take \(2\xi<a/(8K)\) for the extra approaches. If this conclusion fails then \(p/d\to\infty\) by the estimate just cited, so one is in the first class.

We use the second condition first whenever it holds. Classifications for different gap tests are on the original parent before deletion.

For a high-ratio W delete it whole, marking only its C contacts. All contacts are within \(K\xi L\) of one of the chosen tips. Across **all** levels the deleted W's have disjoint open interiors, by the same reasoning as in [the one-mark calculation](sparse_logical_detour.md#a-single-mark). Greedily select disjoint closed shorter arcs by decreasing r. They close simultaneously on the circle by replacing these arcs, and leave a simple cycle. The sum of their maximizing prices is at most c. Arcs assigned to each chosen arc have all contacts within a constant multiple of its length. Thus the total number of distinct new C marks through levels down to \(D_*\) is \(o_{D_*\to\infty}(c)\), uniformly at growing orders. These marks stay on the circle, and never act as marks inside a later open bridging region.

For a W giving the second condition divide each of the two rails into bins of \(\lfloor\sigma L/4\rfloor\) sites, with a possible short last bin. Two such W cannot have the same bin pair. Both paths with the short within-bin connectors would give an interval of positive surplus on simple cycles, impossible. Zero-length connectors when tips agree are permitted, since the two W are disjoint and the rails are different. Thus for a given pair of rails there are \(O_{K}((1+D/L)^2)\) such W. As usual when there are two nonsingleton sides cut the common bridge region at cost two inside marks, and with a singleton side just cut its one tip as a rail label. One may also cut one of the two common attachments if it is internal, as an off-C label. The bound is within the ordinary scale budgets.

For every remaining crossing of this kind the relevant U has at least two marks. Use [the common deletion](sparse_logical_detour.md#two-or-more-marks) of maximal off-I sets in T, requiring at least two marks there, paying at most two in return. At the first circular step use T equal to G and sets off C. The lower bound of two outside neighbors then follows from 2-connectivity of G. One union suffices for all the tests in that parent, with no increase in the moving mark count.

## 3. Bills and trimming

Complete the split as in [the restoration check](geodesic_slots_review.md). Delete the indicated rail and off-rail cut sites and the gaps, then restore interval sites in the cuts with their interval edges and marks. They cannot supply a new path between two children through their interval edges. Within each resulting child retain the original edges between surviving sites. Every contact outside it is now a previously recorded label, a new cut or gap site, or paid by an internal mark. Trim marked hanging components, transferring a mark to the single joint. Old internal marks not spent in Section 2 are retained at most once, and each contact in a deleted gap already enters the C label list. Unmarked sites have full stars when incidences to exterior labels are counted.

Here we detail the cost estimates to justify use of the moving split without a 3-connected host. Before the hanging test drop any child at its scale D with maximum terminal price exceeding \(D^{1.005}\). The affected length is \(O_k(cD^{-.005})\), by simultaneous substitution into C. After the hanging test, a surviving child's components hanging off T have radius at most \(D^{1.02}\) from the joint and maximum simple internal path at most \(D^{2.04}\). All simple paths in T have length \(O(D^{2.01})\), by [the vine bound](vine_triples.md) on its blocks and the sum of their through maxima. Thus any path in F costs \(O(D^{2.04})\) by adding at most two hanging ends. At the first split use \(O(c^2)\) on G instead.

Before splitting a surviving parent charge and discard it if its extended B exceeds \(D^{1.04}\). Each adjacent label is within \(O(D^{1.02})\) physical steps of the current interval by the radius and terminal bounds. Two such enlarged arc neighborhoods of radius \(O_K(D^{1.02})\) disjoint on C cannot share an adjacent label by (1). Each C visit on a tested cycle is also within this enlarged arc. Indeed any C interval added between two exterior contacts stays on one half of the complement, so cannot run round the opposite portion when its two endpoints are close to I.

There is a coloring by \(O_{k,K}(D^{.02})\) colors so that the enlarged arcs of any one color are disjoint (use the degree bound of their overlap graph). Within one color and for each tested cycle use the longer path on it between the extreme C visits, replacing the intervening C segment. All C visits are inside the replaced segment, and the selected paths are disjoint. This gives at least half the total tested length on one cycle. If an enlargement covers C, use the direct bound B at most c for the one member of its color. Consequently the discarded length costs \(O_{k,K}(cD^{-.02})\). The same overlap bound gives at most \(O_{k,K}(D^{.02})\) adjacent intervals for any one label in this level.

Thus the bills of [the sparse mark account](sparse_logical_detour.md#the-cumulative-account) apply with m as normalization. In detail:
* The ordinary cut has \(O_{k,K}(D^{.48})\) sites per parent since \(1+B/L=O(D^{.12})\). Section 2 contributes \(O_{k,K}(D^{.16})\) further fresh costs besides the permanent marks and the neutral exchange of old marks. Gap costs are \(O_k(D^{.92})\). The first circular split also satisfies these bounds.
* At this level and coarser levels the accumulated off-C labels are \(O_{k,K}(mD^{-.52})\), since a level has at most \(O_k(m/D)\) intervals. Their total adjacent-section counts are \(O_{k,K}(mD^{-.50})\). The new external C labels and fresh internal marks from separation have the additional charge \(O_{k,K}((1+A)D^{.24})\) per section, with A its adjacent off-C count. Thus the accumulated C-label count is \(O_{k,K}(mD^{-.08})\) and the adjacent total \(O_{k,K}(mD^{-.06})\). In these estimates originally low sites do not create extra labels unless themselves included as deleted sites.

## 4. Testing a hanging component

The first terminal test is performed in the actual child graph, before any new hanging violation is charged. At an unmarked joint x with a component U violating either hanging bound take one such U. It contains no internal mark. At a marked joint drop offending hanging components directly. In a violation there is at least one exit to a label, by 2-connectivity of G and retained stars. Retain U with its edges to x and the labels, identifying all its label ends to one new vertex h. A duplicate or dyadic yields a genuine opening between different labels of power price at least two. Its interior is private to U and possibly x in this child. Equal old label ends on a dyadic would already close a true forbidden cycle. At most \(O_k(\log(2D))\) prices occur by the preceding parent path bound, with any exponent at most logarithmic in D. The projection onto actual labels is simple and 2-degenerate at each price by [the power argument](two_direction.md#two-local-comparisons). Thus the new marks at failed joints cost \(O_{k,K}(mD^{-.05})\) across the level. Each is sufficient for dropping all violations there.

In a success we have a finite simple dyadic-free graph between x and h, strictly below N since all but x of the interval were omitted. Its internal sites are full. There are at most two edges into either terminal. A larger degree at one would leave only the other potentially low, allowing a possible leaf pruning. Every vertex belongs to the terminal core, since a side behind a single joint with no terminal again violates the strict order test. Write P for the maximum x,h length in this fold. Its nonbridge block circumferences are at most twice their passage maxima, so the longest arbitrary path in the core has length at most \(4P^2\). Each site is also within distance P of x in \(U+x\), by a passage prefix. A hanging violation gives
\[
                                P\ge D^{1.02}/2.
\]

Choose the last incidence of a maximizing passage, and delete the other h edge if present. This fixes a **specific original label** y for the whole remaining through menu. The graph is connected by connectedness of U. It has at most three deficient sites (x,h and one neighbor of h). Its maximum remains P. Write d for its minimum. By (1) of [the connected estimate](general_signed_distance.md), either it has an interval of excess at least \(a d/2\), or \(d/P\to0\) uniformly at growing D. Use the first case only if also \(d\ge P^{.995}\); the other case then still satisfies \(d=o(P)\). Thus we are not assuming that a successful fold with two different exits has a common menu at both of them.

Test the rank of successful violating joints by disjoint linkage inside T to the interval, counting distinct starts. At rank at most \(D^{.97}\) use the [old separator operation](logical_geodesic_split.md#rank-accumulated-costs-and-the-escaping-sections). Remove the separator, keep all components of T meeting the remaining interval, restore the separator with marks and keep the interval component. Retain the earlier permitted attachments at surviving vertices, removing violations at marked joints. No unmarked retained joint still bearing a violation could have lost all its routes to the interval without crossing the separator. Trimming marked hanging components again costs no extra mark. Any newly formed hanging component containing an old core site has a mark, since otherwise those sites would have had no other exit to the old core either. This uses the structure of the terminal core only. Hence in continuing sections both required hanging bounds hold. The additional mark cost is \(O_k(mD^{-.03})\).

At higher rank stop the entire section as active, keeping at least \(D^{.97}\) starts on the interval with private links of lengths at most \(2D^{1.005}\) to the successful joints. Use [shortening disjoint approaches](geodesic_weak.md#shortening-disjoint-approaches) after trimming at first interval hits. The hypotheses here are the terminal core and upper bound on its through lengths. We append the specified arms at their distinct joints. All internal sites of these paths miss C and all other used open records.

## 5. Active sections occupy negligible length

Call the arms in the interval case rich. At a fixed scale cut each active interval at all C labels recorded to that level, and discard rich starts at such sites. In each remaining run pair consecutive rich starts, leaving at most one unpaired. Concatenating their two arms, approaches, and the C segment between the starts gives a path menu of positive surplus, since
\[
                    P^{.995}\gtrsim D^{1.0149}
                    \gg 2D^{1.005}+D .
\]
The concatenation closes a true forbidden cycle if its two labels coincide. Otherwise it gives a power path between labels, private off the global label set. Its open part avoids all C labels at this stage by the cuts just made. There are only \(O_k(\log(2D))\) possible exponents by the old parent path bound. Fixed-power projection thus bounds the number of these pairs by \(O_{k,K}(mD^{-.08}\log(2D))\). The same bound covers the unpaired and discarded starts by the label and interval counts.

Use any remaining nonrich arm to a C label, or a pair of nonrich arms at an off-C label. For the latter match within the same level, discarding singleton off-C labels. Their total number is \(O_{k,K}(mD^{-.52})\). Thus active intervals without a candidate cost \(O_{k,K}(mD^{-.05}\log(2D))\) in length, since losing one whole interval requires charging \(D^{.97}\) starts.

From each other active interval take one of these candidates, using a partner when needed. Call V the sum of the one or two P maxima used, excluding the initial approaches. In the one-arm case the C distance from its start to its label is \(o(V)\) by (1), using the **minimum** passage to that same label. In the two-arm case the same conclusion holds for the start-to-start distance. The distance through the shared label, taking short choices, is \(o(V)\). The used sections are of length \(o(V)\). Neither estimate requires that the paths of maximum length be short.

Select across levels greedily by decreasing V, forbidding intersection of the closed shorter C arcs and reuse of an off-C label. A selector accounts for source intervals of total length \(o(V)\). For the intersection test this follows by the short arcs. For a shared off-C label, join the source starts by their short approaches to that label and use (1) again. The bound is uniform as the lower scale tends to infinity. Different levels' recorded interiors are disjoint because the active sections were stopped, and no off-C label was restored. Selected returns using their full maxima replace their arcs simultaneously on C. An unintended C visit would contradict the section support condition. Thus \(\sum V\le c\), as required. Together with geometric summation over scales this makes the whole active loss arbitrarily small relative to m at a sufficiently large fixed final cutoff.

## 6. Localization

At any fixed lower scale \(D_*\) sufficiently large, the terminal mark bill is at most
\[
                      z+O_{k,K}(mD_*^{-.03})+o_{D_*\to\infty}(c).
\]
All series of new charges are geometric apart from the once-only charge in Section 2. The remaining sections at that cutoff have a combined order \(O_{D_*,k,K}(m)\). Here are details on controlling order despite arbitrary degrees. All their simple paths have bounded length by the surviving path bound. Take the union of their depth-first trees. Mark the interior exceptions and all global exterior labels available at these stages, including any C label still present in a different section.

Relative to this set, every remaining open component in these sections has all its incidences to itself and to marked sites. At each step their number is at most twice the number of current marked sites, using the [component count](cut_path_bound.md#from-paths-to-order). Retain all open sites and edges incident with them. Every open vertex is full, so 2-degeneracy removes a marked vertex seeing at most two open components, which are charged to it and removed whole. Here all finite orders pass the strict test along the growing denial sequence.

For the depth-first count one may take the forests after first removing the marks. Add each next depth to the marked list. Distinct new roots are in different remaining components since there are no edges between incomparable branches, and the count just proved applies at each depth. There are no unrecorded inter-section incidences between open sites by the split. Thus each layer costs at most twice the current list and there are boundedly many layers.

Keep the final sections minus all these initial marks and labels (before adding their depth-first levels). Their outside neighbors are among the removed marks and labels. The retained sets now satisfy the localization assertion at the start, since \(z=o(m)\), \(c=O(m)\) and \(D_*\) can be fixed sufficiently large at each tolerance. No actual edge of C except its possible opening will be lost in the ambient graph used in the next step.

## 7. Many surviving sites with three exits

Mark all the original bivalents and a bounded number of equally spaced C sites, so every gap on C has length at most \(m/4\). Apply [the maximal two-contact compression](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) to G with these marks. Each compressed piece is a genuine ordinary series slot. The remaining sites form a simple logical graph completed by making the marked sites a clique. Call surviving sites anchors.

The cycle C visits at least four anchors. Between consecutive anchors it uses a true passage on the corresponding slot. Indeed a simple cycle cannot visit the inside of that slot in separate segments since it has other anchors to reach. This gives a simple projected cycle. Write j for its number of steps, d and p for the sums of slot minima and maxima on it. Independent choices give \(p\le c\). By (1), applied to the short original C passages between successive anchors, \(d\ge m/K\). Now [the signed circuit inequality](short_route_agreement.md#1-the-cost-of-a-circuit-union) gives
\[
                      \gamma m/K\le\eta c+C_\eta j
\]
for fixed \(\gamma>0\) and each \(\eta>0\). Hence \(j=\Omega(m)\). Only \(o(m)\) of these sites were marked. This use of the compression does not alter the physical graph of the preceding split.

## 8. Contradiction on the localized line

Open C at an edge e between kept sites if one is available, and otherwise at any edge incident to a kept site. Use the physical path \(P=C-e\) in \(G-e\). Include both ends of e in the low list for all local-limit tests. The localization estimates still hold, and the one-defect comparisons through any bounded order are available. Keep the original anchor tags and the originally marked sites in the decorations, adding the latter to the common negligible deletion. In particular at a full-star witness in the limit all original G incidences of its finitely many sites are available in the approximation.

Use exactly the [physical localized-line argument](logical_geodesic_split.md#no-localization-on-positive-logical-mass), as follows. Give every edge of P weight \(1+R\) and others weight one. Take a maximum-weight path Q between the ends of P in \(G-e\). Its ordinary length is at most c, by closing with e. Thus
\[
                          |E(P)-E(Q)|\le c/R.
\]
Fix R sufficiently large so a positive fraction of C consists of anchors having their forward P edge on Q. Apply [line tightness](line_tight.md), [fragmentation](fragment_n.md) and the [additional visible line transfer](geodesic_scales.md#a-stationary-law-with-additional-visible-lines) at the uniform P root, retaining Q, weights, the anchor data and all auxiliary flags. The hypotheses are the fixed-tolerance regions just proved, full degree except at \(o(m)\) sites, negligible ends of the paths, and the fixed-order tests. In this transfer no metric assertion about Q is used. The intensity of Q is bounded by \(c/m\), and positive with a positive intensity of anchors by the overlap. Reroot at Q as in the cited transfer, including the second-level flags for the clear components missing P. Any finite weight improvement avoiding the rest of the Q lines would transfer to a genuine simple improvement in \(G-e\).

By [the weighted stationary-line theorem](weighted_stationary_line.md) the resulting graph is a chain of finite slabs. Every anchor it sees belongs to a finite set behind at most two exterior sites. Such a witness cannot transfer. In the approximating graph the whole finite set has full stars, lies off the original marks and contains a surviving anchor. But any unmarked set with at most two outside neighbors was included in some maximal set of Section 7. No surviving anchor can be in it. This contradiction proves the assertion.

This uses the cited mathematical dependencies and does not give a rate of shortcut growth. A cycle can have many far-apart sites connected by cheap passages through the same hub. The result does not assert disjointness of those particular shortcuts or rule out arbitrarily large circumference with highly nonisometric longest cycles.
