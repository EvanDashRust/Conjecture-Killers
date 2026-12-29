# The surviving pool on adaptively chosen logical routes

29 December 2026 UTC. This gives the low-scale part of the owner calculation using [the uncapped logical-distance theorem](uncapped_logical.md). The estimate is uniform even when selected shortcuts replace portions of the original spines, so the sum of the **original** spine lengths need not be bounded by the final physical budget. We retain the true unit logical geodesic within each owner. We never use a geodesic assertion after taking a shortcut.

## Data

Let \(p\to\infty\) be the total price budget. Set
\[
                      M=p^{.1},\qquad H_*=p^{.99}.
\]
Use at most \((\log(2p))^{O(1)}\) owners. Each owner G is a connected logical subgraph of a finite simple 3-connected host with at most four damaged logical sites, with the genuine private-slot expansion below the one-defect minimum N. A bounded number of damaged sites instead is allowed. Write P for a simple shortest **logical** path in G between the two owner terminals, \(f(x)\) for logical distance in G from the first terminal, and use the actual physical maximum between its terminals, at most p. Different owners can be embedded in larger ones. All estimates involving labels at any scale below are first made using the actual identities in that owner.

Independently in each owner run the [uncapped moving split](uncapped_logical.md#2-one-more-test-on-a-child) to its nominal scale in \([M,kM)\), with k a sufficiently large fixed factor. Spines of length below \(p^{.999}\) may be omitted, at total cost \(o(p)\). Here and below a logarithm in a power bound may be replaced by any fixed power of it. We use the same splitting choices down to a fixed sufficiently large bottom cutoff whenever the split is continued.

Consider a final simultaneous route using some portions of P, in either orientation, and possibly shortcuts from high active sections of the split. We make the required geometric conditions explicit.

* The selected ordinary P portions are disjoint intervals in each owner. Their total logical length, counting both orientations together, is \(O(p)\). The total number of run endpoints, frozen steps, and separately occupied exterior labels that must be avoided in these owners is \(O(p/H_*+\log^{O(1)}(2p))\). Count both endpoints of a frozen step. For a separately occupied off-P label use its coordinate f.
* The initial assembly is one simple physical terminal passage, with a bound p for every legitimate simultaneous replacement in it. In an owner the selected shortcuts are from active sections removed from the split before the last surviving sections. Their interiors are private to those active sections except for their stated outside endpoints. Nested owner work is internal to a retained frozen slot or to a shortcut arm. The individual owner routes are simple, and the protected junctions of the assembly are among the run ends, frozen endpoints, owner terminals and any separately occupied labels above.
* In particular for the owner types of [halving owners](halving_owners.md) the hypotheses are used only on the actual visited geometry. An unvisited child consumes no independent budget. If one of the two sides of a cut is used, it is disjoint from the other side and from the open series on the crossing. When an active W becomes an owner, it is the true three-contact subgraph, with the old labels and entrance leads outside it. A shared pole of a series is a single prescribed join. These conventions allow simultaneous substitutions whenever the retained parts avoid the protected contacts of the assembly. The logical bound on ordinary length is automatic when all but the counted frozen positions pay an actual unit or more in the selected route.

**Conclusion.** The total length used from the last surviving spine intervals of this first split is \(o(p)\). There is no assumption on the width of the original terminal menu. This does not charge any **high** active interval or show that the selected visits actually constitute a simultaneous assembly. The geometric conditions above must hold in that application.

## 1. Initial bills and buffers

The initial cap holds since after terminal-core trimming every retained slot occurs on a terminal path, and for each tested initial length d we have \(d^{1.005}\ge p\) eventually. In [the moving split](logical_geodesic_split.md#one-moving-split) and its [extra price test](uncapped_logical.md#3-the-extra-high-rank-discards) use p instead of d or b in all upper bills on this one owner. The spine length and terminal maximum are at most p. This substitution uses no bounded ratio between them.

For the retained owner spines the ordinary losses through the last first-stage scale are \(O_k(p M^{-.005})\) per owner, including the extra losses from the cap. Write \(L_p=\log_2(2p)\), and choose \(\tau=\log_k9<.005\). With an absolute fixed exponent c large enough to cover the owner count, the totals at the last first-stage scale satisfy
\[
 \begin{array}{ll}
  \text{off-P labels}& O_k(p L_p^c M^{-.52}),\\
  \text{P labels}& O_k(p L_p^c M^{-.08}),\\
  \text{internal marks}&
       O_k\big(p L_p^c M^{-.03}+ L_p^c (p/M)^\tau\big).
 \end{array}                                                        \tag{1}
\]
These follow by adding the individual bills. The initial mark term uses only a constant per owner. The last terminal-maximum discard is included. The global number of high active starts is not charged in (1).

In each original spine omit every last-scale section meeting the closed \(M^3\) neighborhoods of the owner ends, of any run end or frozen endpoint, or of the coordinate of any separately occupied label. This costs
\[
           O_k\big((p/H_*+L_p^c)(M^3+M)\big)=o(p) .
\]
Indeed the spine intervals of these sections are disjoint within each owner and have \(O_k(M)\) length. Restrict to the sections on the selected portions. All remaining visited sections lie wholly inside uninterrupted ordinary runs; call them the pool. Their number is \(O_k(p/M)\), since each has at least a fixed multiple of M spine sites. Their total physical terminal maximum is at most p by simultaneous substitution on those runs. Reversing a selected run makes no difference to this claim or to the proof below.

## 2. Why extensions in the pool are available

Within one owner the first-stage pool sections are in different components off the omitted labels and deleted pieces, except for the stated restoration of marked positions in their own intervals. They do not pass through the interior of any activated shortcut. All their internal choices between fixed section ends are private and avoid other P sites. If a marked P site was restored, it is regarded as part of its own section only. It may appear as an outside label of another section.

We will also use excursions through actual exterior labels, **not** their copies. All positions on P used in these excursions and all their spans are within \(O_k(M^{2.04})=o(M^3)\) of the corresponding pool intervals. For a used off-P label h its coordinate \(f(h)\) satisfies the same bound. Thus the excursions and extensions along P stay on the required uninterrupted runs and avoid all protected endpoints and occupied labels. For an off-P label, this conclusion is about its availability, not about a particular shortest path to it. All open portions outside the selected run lie in their own sections, in a chosen exit slot, or at the specified actual label. An off-P label removed earlier in a split is never restored in subsequent sections. A label on P encountered outside an interval can be met inside a different interval, which is why we insist on disjoint spans and the original specific turn tests when using different excursions together.

Across owners the earlier-removed active sections and the interiors of frozen slots are not reentered from the pool. A frozen slot interior has no contact with its exterior away from its two ends. An active shortcut uses only its dropped section, with its private exit slots and named labels. A later owner inside this support uses only this same geometry. An owner on a W arm can share its entrance x with a larger owner's spine, but this contact is on the shortcut and away from that larger owner's pool. It is a designated endpoint of the W traversal. If a pool section of a W owner reaches an original owner boundary at a damaged site, its path could only touch a separately occupied outside portion there. Such contacts are protected by the stated conditions. This shows simultaneity for the uses below. In particular the comparison permits replacement **inside** visited frozen positions by their own selected child assemblies, not an independent second transit through them.

## 3. Continue the split below M

Suppose the pool has total logical length \(\Omega(p)\). Use [the common pool estimates](logical_geodesic_split.md#one-common-pool-after-recursive-splitting) with [the uncapped adjustment](uncapped_logical.md#3-the-extra-high-rank-discards). Bin the lower nominal scales into \([D,kD)\) with ratio k. Each owner contributes at most one level per bin. The initial cutoffs lie in at most two adjacent bins. Constants below allow a fixed factor k for boundaries.
Here are details of the reset in the normalization.

1. At each such level the count of pool descendants is \(O_k(p/D)\), by nesting, the lower size bound, and the length actually selected. The total terminal maximum in their disjoint components is at most p. This gives the \(O_k(pD^{-.005})\) scale loss at the first threshold.
2. At the extended cycle test in each surviving child of size D, the logical distance from its interval to any adjacent outside label is \(O_k(D^{1.02})\) via the retained core and at most one hanging part. We use here the hanging radius invariant on already surviving sections. Tested cycle segments on P lie inside that enlargement by logical isometry in the original owner. A fixed label touches at most \(O_k(D^{.02})\) such sections of one owner. In \(O_k(D^{.02})\) colors their enlargements are disjoint in each owner. For one color use the same substitutions as in the original estimate, taking the longer arcs between the extreme P sites of the chosen test cycles. These arcs, even with additional P visits inside their spans, are physically disjoint by Section 2 and the separated enlargements. Thus all tested cycle maxima total \(O_k(p D^{.02})\) in **logical** length. The second threshold costs \(O_k(p D^{-.02})\).
3. Summing the new off-P bills \(O_k(D^{.48})\) per surviving section at this and greater scales, with (1), gives \(O_k(p D^{-.51})\) off-P labels. Here \(D\le kM\), and \(L_p^c=O(M^{.01})\). Their adjacent-section costs are \(O_k(p D^{-.49})\). Hence the total new P-label bill at this level is
\[
                 O_k(pD^{-.08}+pD^{-.76}+pD^{-.49}D^{.24}).
\]
The accumulated P labels are \(O_k(p D^{-.07})\), giving \(O_k(p D^{-.05})\) after the contact multiplicity. The old outside labels are counted once per adjacent section at this step, not by their degrees.
4. The first split at which an inherited edge might exceed its new price threshold uses its cap at the **parent** scale. Thus a failed fold still costs only the original \(O_k(\log(2D))\) prices per child-label projection, for a total \(O_k(pD^{-.04})\). The extra cap test still costs \(O_k(pD^{-.23})\) in discarded interval length. As in [the original extra test](uncapped_logical.md#3-the-extra-high-rank-discards), singleton off-P labels in a level of one owner together cost \(O_k(pD^{-.48})\) after summation over owners. Every other high-rank child can propose an arm to a P label or a pair of arms meeting the same off-P label. Both its spine span and its distance in the f coordinate to that label are \(O_k(D^{1.02})\) by the **logical** radius bound, so the simultaneous price budget applies to a disjoint selection, excluding a repeated off-P label. The selections are made in each owner separately. Over the whole scale bin at most \(O_k(p/D^{5/4})\) are selected, giving the claimed loss by the same interval charge. The disjointness and frozen conditions are used only for these selections at that scale.
5. The new internal mark bill is \(O_k(pD^{-.03})\) with multiplier at most nine on earlier marks. Even after multiplying the initial mark sum (1) by \(O_k(M^\tau)\) its contribution is \(o(p)\). Thus at every large fixed lower scale the mark count is \(O_k(pD^{-.03})+o(p)\). All losses above such a cutoff, except active intervals, are \(O_k(pD^{-.005})+o(p)\) by geometric summation.

## 4. Localization and the remaining active intervals

Each original pool section can now have a separate copy of each initial adjacent outside label, with its actual incidences **into the section**, for the physical localization proof only. These copies total \(o(p)\) by (1), the starting contact multiplicity \(O_k(M^{.02})\), and the power choice of M. Use disjoint copies of the sections and place the copied labels and initial marks in the deletion set. The extended section embeds separately in its original owner, so is dyadic-free and has the original fixed-order licenses.
Use the active-fraction diagonal split of [the common pool](logical_geodesic_split.md#one-common-pool-after-recursive-splitting) and [physical localization at fixed surviving cutoffs](uncapped_logical.md#4-physical-localization-at-every-fixed-surviving-cutoff). The normalization is p. At a fixed large lower cutoff the preceding losses and label bills give exactly the necessary small external boundary. The maximum price cap and the logical depth-first count give physical volume \(O_D(p)\) with fixed k. Clipping the designations uses the \(O(p)\) sum of actual price maxima at the **initial pooled sections**. The comparison path optimization is done in each of those sections before adjoining label copies, as in the cited argument. All such paths have total length at most p. In the local limit each component belongs to just one owner for purposes of the three-fan comparison and the designated logical geodesic. Thus the no-localization conclusion applies.

Consequently there must be disjoint active intervals at uniformly diverging scales \(D\le kM\) with combined length \(\Omega(p)\). Here a direct use of uncapped saturation suffices in place of integer interpolation. In any such record from a to a label h with inward contact j, let \(B_{uj}\) be the physical maximum of the indicated W pair. We have
\[
       B_{uj}\gtrsim D^{1.02},\qquad
       |a-f(h)|\le 2D^{1.005}+2+\operatorname{dist}_W(u,j).
\]
If that logical W distance grows then \(B_{uj}/\operatorname{dist}_W(u,j)\to\infty\) by [uncapped saturation](uncapped_logical.md) applied to W, with at most three damaged sites. The lower bound already suffices at bounded distances. By subselection, uniformly over all candidates,
\[
                           D+|a-f(h)|=o(B_{uj}).                  \tag{2}
\]
The logical paths to h use at most \(O_k(D^{2.04})=o(M^3)\) steps, including the short approaches. This is independent of the larger physical price bound.

Take one arm to an on-P label in each interval where possible. In the remaining intervals choose an off-P label per start and discard singleton occurrences at each scale in each owner. Intervals with no start left cost \(O_k(p D^{-.48})\) per scale bin by the off-P label count and the \(D^{.97}\) rank threshold. Since the scales here tend uniformly to infinity, the loss sums to \(o(p)\). For each other such interval choose one arm and a partner at its off-P label. This is a genuine candidate return. The two records meet only at that label.

Use as value the sum V of the one or two inner maxima \(B_{uj}\). Select by nonincreasing V, forbidding closed-span overlap and reuse of an off-P label within each owner. A selector accounts for its own source interval and all intervals it blocks in an interval of length \(o(V)\), uniformly. For overlap use (2) on both spans, and for a repeated label use (2) on both corresponding distances to f. All source-interval lengths are also \(o(V)\) by (2). The selected substitutions are simultaneous by Section 2. An on-P visit can conflict with another return only within its closed span, and a reused off-P contact has been excluded. The sum of selected V is therefore at most p. This charges all the remaining disjoint intervals at cost \(o(p)\), contrary to their positive combined mass.

This proves the pool claim. The argument uses the uncapped theorem on individual W's, not a uniform rate for its superlinear estimate nor a bound on the total volume of the original owner graphs. The high active intervals above M, including any partial visits and the number of nested owners they create, require their own account.
