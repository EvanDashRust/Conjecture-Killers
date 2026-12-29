# Exact two-contact returns provide two separate power arms

29 December 2026 UTC. Written finite argument using [site deficit](site_deficit.md) and the one-defect order comparison. The maximum two-track application uses [contact pricing](contact_prices.md) and the [cross-rail transversal](monotone_track_bands.md). The two arms through one resource need not coexist.

## 1. One track with old labels

Let F be a finite simple dyadic-free graph of order strictly below the one-defect minimum N. Take two disjoint physical paths P,Q. Every internal site of the paths and every off-path site has degree at least three in F. Declare a set Z of s old vertices among their sites, including the four ends. The other path sites are fresh. A resource means a component W off both paths with its contacts on them, or one direct edge between path sites outside the two chosen paths. A proper passage in W uses distinct contacts with nonempty interior entirely in W. Write \(D\ge2\) for an integer.

Assume every resource with a fresh contact satisfies the following:

* It has at least one old contact. All its fresh contacts are on one of the paths and there are at most two.
* Every proper passage has length at most D. If there are two fresh contacts, **every** proper passage between them has length their rail separation. A direct edge at a fresh site is to an old site.
* Two resources with two fresh contacts each on the same rail cannot have strictly interlacing pairs. This condition follows from maximality for maximum tracks. Indeed at sites \(a<b<c<d\) the exact \(a,c\) and \(b,d\) returns permit reversal of \(b,c\), gaining twice the positive overlap.

Let L bound the number of powers from two through \(10000D^2\), including two. Then
\[
                   |V(P)|+|V(Q)|=O\big(D(1+s+s^2 L)\big).       \tag{1}
\]
Use either rail for the proof. All edges here are physical.

## 2. Folding in disjoint windows

In each stretch of fresh sites take disjoint consecutive windows of \(100D\) sites, leaving at most \(100D-1\) unused on that stretch. Keep the internal path edges of a window, and each resource with a nonempty set of fresh contacts **entirely in the window**. In particular whenever a component is kept, keep it and every contact edge. Restore the actual old contacts but no edges between them, and identify all old contacts to one site y for this window. The order does not exceed the original one.

If this makes a duplicate, take in F the two-edge path through the common neighbor of the two different old labels. If it makes a dyadic, the cycle must use y. Open it there to a path between **distinct** old labels. If its two incident edges belonged to the same old label, this cycle was already present. The length is at most \(10000 D^2\), since between consecutive window visits and the two ends each portion is a single edge or a proper passage in one resource of cost at most D. A path entirely within one component and its two old incidences obeys the same bound.

These failing paths from different windows have disjoint interiors, since different windows retain different resources. They avoid all old vertices internally. No two with the same pair of old labels can have the same power price, or together they give a dyadic in F. Thus there are at most \(s^2L\) failed windows. This argument uses the actual old labels for the failure charge. We show that no simple dyadic-free folded window is possible.

## 3. The endpoint count in one window

For every site in the middle \(90D\) positions choose one incident resource, possible by degree. Every fresh contact of such a resource is in the window, since its two fresh contacts, if present, are within D steps. Consider one of these resources.

A direct edge already has power price one to y. In a component W with only one fresh contact x, keep W and its edges to x and y. These are its only contacts in the folded graph, and its internal stars are full. Identifying x with y gives a two-edge passage if there is a duplicate. Otherwise the merger has degree at least two and every other site is full, so a forced dyadic opens to an x,y passage. It cannot use only edges of one original contact since the folded graph was dyadic-free.

Now suppose the fresh contacts are \(x,z\), in this order, at separation d. We have \(3\le d\le D\), since a proper return costs at least two and a two-edge span would give a square. We claim

1. W has at least two incidences to y.
2. W has exactly one incidence to x and one to z.

For the first assertion keep W with x,z and all its edges except those to y. It is connected and all its x,z lengths are exactly d. If at most one incidence was lost at y, the terminal deficit is at most three. At deficit at most two, [site deficit](site_deficit.md) gives \(d\ge2d-2\), impossible. At deficit three both terminals are leaves and there is at most one deficient unit elsewhere. The same [block accounting](site_deficit.md#the-block-chain) gives \(d-2d\ge-2\). In detail the two leaf ends are charged separately, so in \(1-e-\sum_j\lfloor3j/2\rfloor\) we have \(e\ge2,\ e+\sum_j j\le3\), with j denoting the individual internal block charges. This too is a contradiction.

For the second assertion keep the whole rail interval \([x,z]\), this W, and **every** resource touching any interior site of this interval. Include their edges to y. Such resources were all retained in the window, since even those interior sites are at least D steps from either window end. Each resource has all its fresh contacts in \([x,z]\). A second fresh contact strictly outside that interval would strictly interlace W. Therefore every site other than x,z and y retains its full star. There is an interior rail site and some incident resource different from W at it. That resource has an old contact, so y has at least three incidences using the first assertion. Both x and z have degree at least two, by the rail and W. If either had degree at least three this retained graph would itself contradict the one-defect minimum. Thus **both have degree two here**. In particular each sees W only once.

Now take just W with x and y, deleting all z incidences. Merge x with y. A duplicate again gives a path of length two from x to y in the folded window. With no duplicate the merger has degree at least three. Only the former unique neighbor of z can be deficient, losing one edge. This gives a one-defect comparison and a power x,y path through W, avoiding z. Similarly W gives a power z,y path avoiding x. Each such path before the merger uses just one actual old label at its end on unfolding. Its price is at most D by the proper-passage bound. The two tests are separate.

## 4. Three images per pair

Choose one available arm price \(p_i\) at each of the \(90D\) assigned sites i, and take S the first power strictly greater than \(3D\). Use the two integer images
\[
                             i+p_i,\qquad i-p_i+S .
\]
Two sites assigned to **different** resources cannot collide. Equal first images or equal second images would give a genuine cycle in the folded graph through y of length twice the larger price. The larger price is at least two in such a collision. A mixed collision gives a cycle of length S, since S exceeds the two prices together. Each arm misses the rest of the rail, the interiors in different resources are disjoint and the folded graph is dyadic-free. The test is made inside that graph only after the failure comparison in Section 2.

At two distinct sites assigned to the same resource a mixed collision is impossible because their distance is at most D. Equal first images and equal second images cannot both occur, by adding the two equalities. Thus a pair has at least three distinct images **even if its two arms intersect**. A singly used resource gives two. There must be at least \(135D\) distinct images in an interval of at most \(90D+S\le96D\) integer sites, impossible. This proves (1).

## 5. Maximum linkage application

Use the disjoint-mark physical problem of [contact prices](contact_prices.md#3-application-to-the-maximum-two-track-problem), with maximum total t, \(k=|V|\) and \(L_0=\lceil\log_2(16t)\rceil\). Apply [the exact-contact mark bound](contact_prices.md#4-restriction-to-exact-contacts). It marks all contacts of one-rail components and same-rail chords, the exceptional mixed component if present, and enough sites to make every remaining proper same-rail test exact, with at most two fresh contacts per rail in each component. The price bound on each remaining component is \(D=O(k^8 L_0^2)\).

In addition use the [cross-rail transversal](monotone_track_bands.md) of order \(O(k^2)\). Mark its rail sites and all rail contacts of components it meets away from the rails. This costs \(O(k^3)\) marks because each component has at most \(2k+2\) contacts. Here one can take a logical transversal. A component with contacts on both physical rails cannot be part of an unused portion of a slot traversed by a rail. All physical rungs project to logical rungs, so the logical transversal at the original logical sites also works physically.

Include all four ends. Now no component has fresh vertices on both rails, since otherwise a proper passage between such sites would evade the transversal. No direct edge joins fresh contacts either. Every resource with a fresh contact has an old contact, as required: a surviving component meets both rails and a direct edge has its other endpoint marked. All hypotheses of Section 1 hold. The total number of old sites is \(s=O(k^{13}L_0^2)\), and \(L=O(L_0)\) since \(k\le t+1\). Thus (1) yields
\[
                               t=O(k^{34}L_0^7).
\]
This is an ordinary cardinality estimate on the linkage menu. It does not by itself give a near-linear signed count.

[Finite controls](check_exact_contact_images.py) test the two-image count and enumerate labelled two-leaf-end folded models through five interior sites. The [receipt](check_exact_contact_images.txt) does not test the order comparisons or imply absence of larger models.
