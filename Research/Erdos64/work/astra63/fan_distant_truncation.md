# Clipping a cut fan component by distance to its assignment

31 December 2026 UTC. This gives an unrestricted-degree conclusion about the large local prices in [shared fan components](shared_fan_diameter.md). The cut may meet arbitrarily many exterior incidences. We reinstate nearby cut sites as individual labels or damaged internal sites in each comparison. On an ordered list the reinstated sites used internally are genuinely private.

## 1. Data

Use the genuine [minimum-total logical three-fan](three_rail_diameter.md) with arms X,Y,Z from C to v in \(G=R-e\) below N, with the usual independent slots. Let w bound consecutive physical width at the marker, L the longest logical path, and B the individual slot maxima. Assume
\[
    n\to\infty,\quad 0<\epsilon<1/4,\quad
    L\le n^{2-\epsilon},\quad \log(2+B)=n^{o(1)},\quad
               w\log^3(2n)\log(2+nLB)=o(n).
\]
Set
\[
 T_0=\lceil n^{1-\epsilon/8}\rceil,\qquad
 H=\lceil\max(n^{1-\epsilon/32},w)\rceil,\qquad
 T=\lceil H\log^3(2n)\rceil .
\]
Thus \(T_0=o(H)\), \(T=o(n)\), and \(n/T\gg\log(2+nLB)\) with quotient tending to infinity.

Take an integer 1-Lipschitz height f in G and delete an arbitrary set S of \(O(T_0)\) further logical sites off the fan and C. Let W range over components outside C, the three arms and S. Restore every contact incidence of W including its true slot, but no edge between contacts, giving the connected graph \(B_W\). Assume that each component used has at most \(O(T_0)\) **different** contacts. They may repeat arbitrarily across components.

Assign n ordinary X sites x at different heights separated from all C and v heights by at least \(c n\), for fixed \(c>0\). Each assignment has a proper passage through its component W to an ordinary site y on another arm, at logical cost at most \(T_0\). Different assignments may use the same W, provided all the assigned heights there lie in an interval of length at most T. Their y ends need not be distinct. No disjointness of the initial passages in one W is required.

## 2. Conclusion

Use \(f_x(z)=\operatorname{dist}_{B_W}(x,z)\) on its component with contacts. For each assignment keep the following sites of \(B_W\).

* Keep all of the original open W.
* Include all S contacts at \(f_x\le T\) as **internal** sites, marking them for arbitrary lost stars.
* Include all other contacts at \(f_x\le T\) as the allowed terminals A. They are on the open arms since \(T=o(n)\). Both x and y are among them.

Use all edges of \(B_W\) on this retained graph. A proper A passage can use the reinstated internal sites, but meets A just at its different ends. Let p be the maximum **physical** price of such a passage. Then
\[
       \#\{\text{assignments with }p\ge 8H\log^2(2H)\}=o(n).   \tag{1}
\]

The conclusion is about actual proper prices after truncation. No estimate on prices via farther labels outside that comparison or on the number of original incidences to S is asserted.

## 3. Mixed pressure and an interval in each comparison

Suppose (1) fails on a linear sublist. There is a mixed proper passage between different arms of length at least \(p/4\) with one end x or y. To see this, reach a longest proper passage from x in the open part up to the first meeting. If x is already an end, use that whole passage. Otherwise use the longer portion from the hit. If the resulting endpoints are on the same arm, repeat from y. When the two arms are already different use x as the initial end. In every case the initial end has \(f_x\le T_0\).

Apply [mixed pressure](mixed_distant_pressure.md) with scale H, its exponent \(\epsilon/8\), and height \(f_x\). The set of dropped contacts is included in the exterior labels there, all at \(f_x>T\). Thus their distance in height from the initial end exceeds \(H\log^2(2H)\). The set has size
\[
                         O(T_0)\le H^{1-\epsilon/24}
\]
eventually. The possible internal damage in the enlarged open part is \(O(T_0)=o(H)\), all at reinstated S contacts. The full stars at original open W sites are available on restoring the omitted labels. We have \(L\le H^{2-\epsilon/8}\), \(w\le H\) and the required logarithmic bound. Consequently for every translation per ordered choice of entrance and exit axis, a signed set \(4(K-K)\) of the corresponding corner prices has \(\Omega(H)\) different entries in one translated H-window. These estimates are uniform by taking a contrary sequence of individual assignments. Also one admissible passage has a consecutive run of diverging width by [the separate reserve](mixed_distant_pressure.md#5-obtaining-an-independent-run).

## 4. Selecting disjoint real supports

Fix the set of two or three participating axes at constant loss. Select disjoint closed intervals of radius \(3T\) centered at the assigned f-values greedily. There are \(\Omega(n/T)\) since each retained center excludes at most \(12T+1\) different integral heights. All selected components are different by the assigned-height condition. No reinstated S site can be shared, since its actual f-distance to the assignment is at most T.

Use the [dual order](fan_height_dual.md#2-the-dual-intervals). Every A contact can be connected to x by a path of at most T steps in \(B_W\) after truncation, since all intermediate contacts of a shortest path from x have \(f_x\le T\). A single step in this assertion can be a direct bare slot, but the whole connection need not be proper. Split at the successive A visits. The proper pieces are all internally off the fan and C, with dual distance between the corresponding intervals at most the respective lengths. Hence for each assignment the union of the dual contact intervals enlarged by T in either direction is connected.

On any one axis different winners' contacts have actual f gaps greater than \(4T\), thus also rail gaps greater than \(4T\). The enlarged dual intervals there are disjoint between winners. Consequently the connected unions have overlap at most three, giving a sublist of \(\Omega(n/T)\) disjoint unions in one order. In this order the true A hulls are disjoint and in the same order on every participating axis.

## 5. Guarded interpolation

Take successive triples, with one guard before and after each working box, as in [the mixed installation](three_arm_boxes.md#3-ordered-boxes-and-independent-guards). In each working box any price option of K is compatible with one other straight rail. The guards can switch to the required occupied pair and back to a fixed common pair, using any needed proper A passage. These are possible since W is connected and sees all the requested contacts. When only two rails participate the third remains straight throughout. The guard costs, portions between boxes, and cost of the straight rail depend only on the selected ordered pair of axes once we fix a choice for that pair. Thus they are exactly translations permitted in §3.

The two forward paths are disjoint until v. Join them by the C arc through e and omit e. There is no conflict caused by an S-site visit since all internally used labels belong to the disjoint supports from §4. One triple is used just for its independent consecutive run. The rest have a total diameter \(O(nLB)\), since their actual portions occur on simple terminal paths with true slots.

By [the high-frequency estimate](high_frequency_reserve.md#1-statement), signed order four, we get a progression of bounded positive step and width at least
\[
             c' H \sqrt{\frac{n/T}{\log(2+nLB)}}=\omega(H).
\]
This is a sum taking just one genuine option in each triple. The reserved run fills the step, impossible since \(w\le H\). This proves (1).

## 6. One regime supplying the contact assumptions

If every arm has length at most \(n^{1+\epsilon/32}\), one can enforce the required contact and height conditions on a given private list as follows. Use the [nonadjacent-position cuts](shared_fan_diameter.md#2-two-short-position-cuts) with block length \(T_0\) on **all three arms**. On C use the one path omitting e and partition into the same size blocks when C is that short and geodesic in G. Otherwise this step assumes that C has at most \(O(T_0)\) sites. Include v and C starts in the cut. A pair of nonadjacent blocks on an arm costs \(O(n^{1-\epsilon/2})\) cut sites by the two-order traversal and relative arm geodesicity. The number of such pairs is \(O(n^{5\epsilon/16})\), so the sum is \(O(n^{1-3\epsilon/16})\).

Use the off-rail part of the cut as S, keeping the selected cut sites on the rails as ordinary or dropped contacts by their actual distances in §2. Each surviving open component has at most \(2T_0\) noncut contact sites on each arm since those contacts lie in at most two adjacent blocks. Its noncut X sites have f-span at most \(2T_0\). Add the cut contacts for the \(O(T_0)\) total. A list of originally vertex-disjoint X,Y crossings of logical length at most \(T_0\) with distinct assigned heights loses \(o(n)\) members to the cut. Each remaining non-direct crossing uses an open component satisfying the required conditions. This observation does not establish that a linear list with all these properties must exist.
