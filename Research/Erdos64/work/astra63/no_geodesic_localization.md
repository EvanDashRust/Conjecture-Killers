# No localization on a positive fraction of a comparable geodesic

Use the comparison inputs of [stationary price rates](stationary_price_rates.md), [geodesic sections](geodesic_scales.md) and [the first line](line_first.md). Let G be a finite simple connected dyadic-free subgraph of a finite simple 3-connected graph H, of order at most the one-defect minimum N. Let s,t be distinct with distance d and maximum simple path length b in G, and P a geodesic. Count vertices losing any incidence from H as z.

**Claim.** Along a sequence with \(d\to\infty,\ b\le Cd,\ z=o(d)\), there is no choice of A consisting of \(o(d)\) disjoint P intervals covering at least \(\epsilon d\) vertices for a fixed \(\epsilon>0\), with the following property. For each fixed tolerance \(\eta>0\) there are sets U satisfying
\[
           |A-U|+|\partial_G U|\le\eta d+o(d),\qquad
           |U|=O_\eta(d).
\]
The boundary counts actual outside sites. In particular the (L) case of the comparable geodesic problem is impossible for **any** C. This also applies to the union of surviving intervals in the moving-threshold argument of [geodesic weak pieces](geodesic_weak.md#Separating-the-scales-that-escape), whenever those splitting hypotheses hold.

## Proof

Here are the inputs needed from the section argument. Root uniformly on A. Apply [the tightness transfer](line_tight.md) and [the flag construction](fragment_n.md), normalizing by \(|A|\). This is exactly the relative-to-A use in [strong sections on A](geodesic_weak.md#Strong-sections-on-A). The number of endpoints is negligible. In any fixed ball around the surviving root the original P is confined to a fixed window about it, by isometry. Thus the visible P line is unique. The law is locally finite, unmarked, with at most two ends, minimum degree at least three and no finite side behind two vertices by full-star transfer. The assumption on orders in an unbounded sequence implies every fixed finite order test.

In those same graphs choose Q among simple s,t paths maximizing length with edge weights \(1+R\) on P and one elsewhere, at fixed \(R>2C/\epsilon\). Comparison with P costs at most \((C-1)d/R\) lost P edges. In particular with positive probability the visible Q system has a common edge with the P line. On this invariant event use the change of root by intensity to Q in [the geodesic section argument](geodesic_scales.md#A-stationary-law-with-additional-visible-lines). Its intensity is positive and at most \(C/\epsilon\) in the unconditioned normalization. The two levels of flags apply on rerooting, by the added-flag and transport argument there. There is no assertion that the whole Q was tight in the original sequence.

Apply [the weighted comparison line argument](geodesic_scales.md#A-locally-optimal-comparison-line) on that event. It uses only the preceding transfer, the weighted optimum, the bound on intensity, and the graph and order tests above. It excludes two ends by the two-ended line theorem with the bounded price factor on guard comparisons. In one end it gives one oriented Q line and finiteness of **each** exterior component, by the weighted sparse-feet and off-line tripod arguments. These are the steps before any owner assignment, isolation or interpolation in the earlier proof.

A strict improvement to any finite section of that line by a path avoiding Q elsewhere would transfer, by the marked neighborhood recording those finitely many edges and all Q memberships on the path. It would increase the chosen weighted length. In particular \(B(i,j)\le (1+R)(j-i)\) in the notation of [stationary price rates](stationary_price_rates.md). That theorem contradicts this law.

This proof uses the linear bound on b to see a comparison line. It does not assert a positive fraction of localized sites a priori. One cannot use a different order bound for each tolerance and then assume a single fixed-order bound at tolerance zero. The statement is a written consequence, with no new Lean replay.
