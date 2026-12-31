# A long corridor after dropping a high label must be served throughout

31 December 2026 UTC. This strengthens the incidence conclusion of [macroscopic receiver degree](macro_receiver_degree.md). The large degree cannot be supplied by branches at boundedly many joints or at just one end. The argument uses only the given width, the original path and the low-contact core.

## 1. Local statement

Use the core T and physical section R of [the receiver test §§2–3](macro_receiver_degree.md#2-reducing-to-boundedly-many-high-labels). R runs from x to v, followed by a fixed final passage to y. It extends to a true terminal path in the original opening and to the initial menu. Every x-to-low proper maximum is at most d. The physical circumference inside the open T core after omission of the low contacts is at most \(2d\), and every retained physical site is accessible from x at cost at most d, by the core property. We use no artificial sink in a price test.

At a site of this core record an exit if it has a direct logical slot to a high label of Y, or if it is the joint of a hanging component D reaching Y. All exits are real logical vertices. For a physical subinterval I of R of length L there are at least
\[
                     cL-C(d+w+1)                                  \tag{1}
\]
vertex-disjoint paths from different sites of I to distinct exits. They meet R only at their starts, stay in the core off all labels other than the initial x, and can each be extended to a label of Y by restoring the corresponding direct slot or a proper passage of a corresponding D. A trivial path at an exit is allowed. The open extensions are private; only their high ends may coincide. In particular one may use just one member of any W test at a time without requiring simultaneous visits of y in a cycle.

For clarity, when choosing the paths their open interiors will miss **all of R**, including R outside I. They can be chosen avoiding the terminal sites x,v other than when one is a start. At a surviving off-R activation there cannot be a first exit through a slot whose other pole is a blocked R position. An exit is always the last original site on the chosen path before entering a direct contact slot or a hanging D, not a position on the interior of such a slot.


## 2. Price proof of the rank

In the open physical core take the subgraph on I with all chords there, and keep each component off R having all its R contacts on I and no incidence to a low-contact slot. Omit the rest. The only core sites whose full R incidences may be missing, apart from the exits, are the endpoints x,v if present, sites in the first or last \(2d+2\) positions of I and sites within d of x on R. Indeed contact spans of off-R components are at most \(2d\) by the cycle bound. A lost direction toward an omitted low contact supplies an off-R approach to it. The R prefix and this approach have total price at most d. This accounting uses the earlier physical core convention: a pole of an omitted low-contact slot is marked as meeting that low contact, and the whole omitted slot is never used as a chord. A cut endpoint of I inside a slot also counts as a possible lost site.

Separate I from its exits in this subgraph by a minimum set S of physical vertices, endpoints permitted in the cut. Retain all components after deletion which meet \(I-S\); restore S and its incidences into the retained set, and restore the whole original I. This costs at most \(|S|+O(d+1)\) low sites. No exit not in S is in one of those components. A site of I that was also an exit must itself have been cut. The remaining graph has circumference at most \(2d\), and its I-end maximum is at least L.

Every simple I-end price extends using the fixed parts of R and the original final passage, even if the interval ends were taken inside a slot. Indeed the retained support avoids every exterior R site, and the final passage leaves the open core at v. Thus [linear omission](linear_omission.md#1-statement) gives
\[
                            w\ge c_1 L-C_1(d+|S|+1).
\]
Here one takes the connected component of I. This proves the lower bound on \(|S|\) equivalent to (1). Apply vertex Menger and trim at the last I hits. The paths then meet R only initially. Each nontrivial one begins and ends at logical sites. Otherwise an open path from a used rail-slot interior could reach a logical site only by returning to the rail at one of its two poles. Such paths therefore use whole slots. Drop the possible starts at x and v, a bounded allowance, to preserve the original last passage's open part if desired. Distinct exits have distinct hanging components and direct slots. This proves the asserted extensions.


## 3. Simultaneous price control at one high label

In the single-high case assume \(d=o(M)\), \(B=o(M)\) for the largest y-slot, and the uniform single-W price controls of [macro receiver degree §1](macro_receiver_degree.md#1-setting). All exits now use actual slots to y. For any interval I of length \(\Omega(M)\), the paths in §1 may be chosen so that after \(o(M)\) losses **each** of their resulting arms to y costs \(o(M)\), even at the true maxima of all its slots.

Work in the logical open core with R as base. For brevity this is the x-side through core stripped of the low-contact slots and their exterior endpoints. Minimize the summed number of logical steps among the approaches to the same exits from the same starts with the same pairing, keeping them disjoint and meeting R only initially. We may allow the entire open core. The base after suppressing the physical steps in each of its slots is a simple logical path, and every simple path in this core has \(O(M)\) logical steps. Thus [the deep stem cut](deep_stem_cut.md#statement) applies.

Fix \(\epsilon>0\) and suppose a linear number have more than \(3\epsilon M\) logical steps. Apart from boundedly many of them a bounded set of vertices H leaves the target of each at distance at least \(2\epsilon M-O(1)\) from the surviving base in the core minus H. For each affected nontrivial approach consider its open component off the logical R base (the one containing its target). Its contacts with R all have physical span at most \(2d\) by the core cycle bound. A site of H on R could touch many components. Discard all approaches whose starting sites are within \(2d+2\) logical steps of any H site on R. Also discard the approaches in any component meeting H off R. This costs \(O_\epsilon(d+1)\) positions because all starts in any one such component lie within \(2d\) logical steps of one another.

Every remaining target has an approach within this component to a surviving R site costing at most d logical steps. Indeed take its core path back to x and stop at the first R hit. The component misses H, and that R contact cannot have been deleted because of the discarded starting sites. This contradicts the distance bound. Let \(\epsilon\) decrease sufficiently slowly. The resulting logical paths of \(o(M)\) steps have total true maximum \(o(M)\) **each** since all nonbare maxima on one path sum to \(o(M)\) here. Appending the last slot into y preserves that bound.

For several high labels the approach estimate to the exits holds in the same way when \(d=o(M)\), but the statement about appended true maxima would require a separate bound on turns in the hanging D's. This is not inferred solely from a bound on individual slots.
