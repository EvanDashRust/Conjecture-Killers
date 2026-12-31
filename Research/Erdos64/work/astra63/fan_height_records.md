# A repeated third-arm target with distinct initial heights

31 December 2026 UTC. This combines the [two](all_fan_resources.md) and [three](three_arm_boxes.md) arm estimates. Labels on the third rail may repeat arbitrarily, and contacts on the circuit or the last vertex are not excluded at the outset.

## 1. Statement

Keep the minimum-total three-fan, all genuine comparisons, the small circuit and asymptotic bounds of [the private resource theorem](all_fan_resources.md#1-the-conclusion). Let f take integer values and satisfy \(|f(a)-f(b)|\le1\) for each logical edge ab off the marker. In n **different** open components after deletion of the arms and C assign contacts \(x_i\) on the open X rail and \(y_i\) on the open Y rail. Require the \(y_i\) different, the \(f(x_i)\) different and
\[
             |f(x_i)-f(b)|\ge c n\quad(b\in C\cup\{v\})
\]
for fixed \(c>0\). The X order of the heights is arbitrary, and no condition is made on \(f(y_i)\). All further contacts are unrestricted. One can take f to be unweighted distance to C in the graph after omission of e.

For all but \(o(n)\) indices, no component touches C or v. Moreover for every fixed \(\eta>0\), some fixed K bounds the greatest proper physical price \(p_i\) of at least \((1-\eta)n\) components eventually.

The same conclusion holds when no Y assignment is required, but only in the following more restricted version. Require at least one contact on an open arm other than X, on C or at v per component. After a cut of \(O(n^{1-\epsilon/2})\) fan contacts, with the \(x_i\) still present except for \(o(n)\) indices, suppose all proper passages between different **uncut X contacts** of a component have logical length at most \(2T\), where \(T=\lceil n^{1-\epsilon/8}\rceil\). For example this holds immediately with just one X contact per component. This condition can also be relaxed to existence of one suitable spanning system as discussed in §4.

## 2. Separating long crossings

Use the open axes X,Y,Z and the path formed from C by omitting e. Put v and the three starts on C in a cut S from the outset. Include the extra cut in the restricted version. For each pair of **different** axes, take a maximal family of proper passages of logical length above T in different components, with endpoints on those axes and all endpoints different in that family. Add the selected tips to S and discard the used components. These selections may be made independently.

Each family has size \(O(n^{1-\epsilon/2})\) by [the two-order traversal](almost_linear_rungs.md#1-statement). Thus \(|S|=O(n^{1-\epsilon/2})\). Drop also the \(o(n)\) indices whose assignments are in S, retaining just the X assignment for the restricted version. Call all uncut contacts fresh. In the main version, every proper fresh-pair passage in a remaining component has logical length at most \(2T\). Indeed for different axes use maximality, and for two contacts on one axis approach the passage from the fresh assigned contact on another. The longer portion suffices. In the restricted version this proof still works whenever a fresh contact lies off X, and otherwise the additional hypothesis gives the assertion.


## 3. Short access from the assigned site to every contact

Take the core F of the proper fresh-pair passages with all the fresh contacts, or just \(x_i\) for a single fresh contact. Every open site of F has a logical approach of length at most \(2T\) from \(x_i\), and the other fresh contacts have proper approaches of the same bound. Off F each hanging component D has one joint u, possibly \(x_i\) in the singleton case. Use [the one-joint test](all_fan_resources.md#2-localizing-all-the-contacts-without-charging-their-degrees). The projection count \(O(|S|\log(2+(L+2)B))\) still loses \(o(n)\) indices: each offending joint is in the open component or is the assigned \(x_i\), different between the indices and not in S. There remain exactly two S labels on any such D and either can be kept after the other is deleted with its slot.

Every one-joint test from u to a kept label b has its whole width bounded by w. Use the \(x_i,u\) approach in F.

* For b on X including its ends use the resulting bypass with the other arm held.
* For b on another open arm take both prefixes from C, joining their ends by this passage.
* For \(b\in C\) different from the start of X take the X prefix followed by the passage to b.

In each case use the arc on C through e and omit e. These routes are simple, with b met only once. Thus the same near-quadratic argument proves that every such D has logical distance \(o(n)\) in each of its two reduced terminal tests.

Give each contact b other than \(x_i\) a proper path of length at most \(2T\) if fresh. For the remaining b use a fresh-core approach and one last incidence from F whenever possible. Otherwise fix a side D providing the contact and concatenate the approach and a shortest u,b passage in that side after removing the other label. For each i put \(r_i\) equal to the largest of these selected logical lengths. We have \(r_i=o(n)\) uniformly. Consequently neither C nor v can be a contact, by the assumed f gap. There are \(O(T)\) contacts in all by the bound on S and the logical geodesic comparison for the fresh contacts.

In fact \(r_i\le8T\) except at \(o(n)\) indices. Otherwise retain a linear sublist and fix the rail containing a witnessing b. It is reached in a side D with u,b logical distance at least \(r_i-2T\). Each of these individual tests has dense ordinary prices of maximum \(\Omega(r_i)\) and a diverging interval by [the quantitative localization](three_arm_boxes.md#1-localization-on-every-arm). Take disjoint height intervals
\[
                       [\,f(x_i)-2r_i,\ f(x_i)+2r_i\,]
\]
greedily in decreasing radius. The winning radii sum to \(\Omega(n)\) since a discarded center is within \(4r_i\) of its winner and all centers are different integers.

If b lies on X, the genuine replacements have disjoint X spans by the X-coordinate lower bound on the gaps between assigned sites. Otherwise these are switches from X to one other common rail. The landing sites there are different since each lies in its own height interval. Their order must agree with the X order: the selected logical crossings of costs \(r_i,r_j\) cannot invert when the X gap alone exceeds their combined cost. Thus one can take all switches alternately, moving forward, holding the third arm. All the physical choices then use these fixed landing sites. In both cases [the list bound](all_fan_resources.md#3-placement-using-both-hulls) contradicts the summed radii since the largest is \(o(n)\). This proves the improved access bound.


## 4. Ordered boxes from heights

If tightness of \(p_i\) fails, take a linear list with \(p_i\to\infty\) uniformly. Fix the set of rails touched, two or three, at constant loss. Put \(s_i=\min(p_i,8T)\). Every contact of i is accessible by its selected proper passage of logical length at most \(s_i\) from \(x_i\), regardless of the much larger prices we may subsequently choose.

As in §3, use decreasing order and disjoint height intervals of radius \(2s_i\) centered at \(f(x_i)\). On **every** linear sublist the winners have \(\sum s_i=\Omega(n)\). Their whole contact hulls are disjoint and in the same order on every participating rail. Indeed this follows on X from geodesicity and the assigned gaps. On each other axis contacts of different winners cannot coincide by height. Any two in the opposite order would give an inversion contradicting minimum fan length, using their selected short proper accesses from the two X starts. This uses actual distinct components.

Now use [the two-mode proof](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component) through its conclusion. We detail why the proof works also with two axes when the third rail has no contacts.

1. Near \(H=\lceil n^{1-\epsilon/32}\rceil\) and above, a linear list of prices at least H gives \(\Omega(n/T)\) ordered winners, since \(s_i=8T\) eventually. At prices below H the selection gives \(\sum p_i=\Omega(n)\) with maximum \(O(H)\). In the latter case the uplift trimming still uses disjoint actual rail hulls, without any f-order condition.
2. When only X,Y participate, the long proper witness between two different axes still exists. Every third contact z in the mixed comparison is on X or Y. Its two options in that proof use a same-rail substitution or a cross passage, leaving Z fixed in both. Both guards can therefore use just a crossing between X,Y or straight passages. The same applies to an independent interval from an unbounded slot on such a component. Thus the interpolation in §4 of that proof is unchanged for two participating axes.
3. In the bounded-slot case the marked-order estimate and the tree argument there use only \(h_i=O(T)\), \(h_i=O(p_i)\), the disjoint actual hulls and availability of a real pivot to a second axis. All were proved above. In particular no assignment of distinct tips on that axis was used before selecting the boxes by height.

This proves the stated conclusion. To obtain different final tips at bounded logical price K, keep just one contact on a common other arm per bounded component, after fixing that arm. Each repeated target has at most \(2K+1\) assigned starts because their heights are different and within K of its height. Thinning gives the claimed matching.

In the restricted version the extra X hypothesis only applies when there is no fresh contact outside X after the cuts. There it suffices that the core of the remaining X contacts has a proper access of logical length at most \(2T\) to every open site from \(x_i\), and a proper passage of that bound to each of the other fresh contacts. This bounds their number by \(4T+1\), as needed. No disjointness of these approaches within one component is assumed. One cannot simply concatenate many long same-axis nested ears by the two-order traversal: its prescribed-end path closes on one side and can block extension along the other.
