# Fixed-label prices with one extra boundary site

30 December 2026 UTC. Written local test for the separated regions of [the common first cut](common_prefix_cut.md#4-simultaneous-wings-at-every-remote-component). It applies on the actual side of a successful H fold. It isolates the difficulty in transferring a price at the merged terminal to one actual receiving site when the bare through part is large.

## 1. Setup and data

Use a connected open region U off the rail and the cut H. Its outside neighbors off H are exactly \(x,v\). Use the actual complete slots meeting U, in the original domain, retaining all boundary incidences but no edges between boundary sites. Assume that every simple x,v passage through the open region is bare and their prices do not have a difference one or two. Suppose identifying the H ends to a single site z gives a simple dyadic-free graph below the one-defect minimum N. Let q be the number of **physical** incidences at z. Assume \(q\ge2\). The cases with one incidence have their own [stub test](first_bare_rung.md#6-removing-the-single-extra-unit-by-a-second-rank-test).

Write F for the union of the bare x,v passages, with those two contacts but without H. Write s for their greatest length. Every component of the open region outside F hangs at just one joint of F, before adding H. No such component hangs at x or v: every incidence from either into the connected U lies on a through path. Every logical edge of F is bare by hypothesis. Every edge joining sites of F belongs to F, by the block-chain description of a terminal core. The endpoints x and v are not attachment sites to H in the retained region.

At an internal bivalent of F call an available direct logical slot to an actual \(h\in H\) a direct restoration at h. It may be nonbare. Write
\[
        k_h=\#\{\text{internal bivalents of F without a direct
                         restoration at }h\}.
\]
In particular \(k_h\) counts **sites** only. It can be much smaller than the number of physical edges leading to other H labels.

A menu at h means the actual lengths from x to the specified h inside U, possibly visiting v but no other outside site. The variant omitting v will be identified explicitly. We call an estimate at its maximum p useful here if it supplies, for some absolute constants,
\[
       |A|-1\ge p/C,\qquad
       p-2\min A\ge\gamma p,\qquad
                      1\in A-A .                                \tag{1}
\]
Submenus will be indicated. In the application to a power of price Q, a submenu at maximum at least a fixed positive fraction of Q can be used for cost tests, while the original power remains a separate choice on the same support.

## 2. The last attachment is an actual small-boundary piece

Every passage from x to H consists of a simple prefix inside F to an internal site r, then a direct slot or a hanging component entered at r with its actual final H incidence. Indeed no other open excursion from F can end back in F without revisiting its joint. If v is present on the passage, it is on that prefix. The prefix length is at most
\[
                              C_0 s^2 .                           \tag{2}
\]
This follows by the block chain of F. A block with through maximum b has circumference at most \(2b\), by two disjoint approaches from the two block contacts to a cycle and use of the longer arc. Its longest simple path is \(O(b^2)\) by [the vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits). Bridges obey the same estimate and the through maxima sum to s. The chosen r also lies on an actual simple x,v passage, so an x,r approach missing v costs at most s.

A logical hanging component has at least two different actual H labels by the three-neighbor property in the original completion. It has **exactly** two, one physical incidence to each, and at most two physical incidences to r. Indeed retain the component with both end sites, r and the merged z, in the successful fold. At either end three or more physical incidences would give a one-defect comparison, pruning the other end if it were a leaf. No interior vertices are deficient before this possible pruning. Consequently at a prescribed one of the two labels the hanging passage menu, with the other final incidence deleted, has (1) whenever its maximum p is larger than an absolute constant. Apply the [linear ordinary count](linear_terminal_unbounded.md#1-statement), [fixed damage unit step](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [damaged margin](damaged_margin.md) with at most one further deficient site. A direct nonbare slot at a specified label has the same conclusion by [ordinary slot prices](rigid_width_exit.md#2-a-bounded-number-of-real-splits).

In particular choose **any** power Q to z from [the individual comparison](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label), unfold its last label h and write \(Q=l+a\), with prefix length l and chosen last price a. Write p for the true maximum of that last attachment at h. If \(p\ge C_1(1+l)\) for a sufficiently large absolute constant, keeping the **same prefix** gives (1) after adding l and reducing \(\gamma\). This menu contains Q. With \(p\ge C_1(1+s)\) we can instead use the short approach of length at most s, omit v and still obtain (1) at maximum at least p. That second menu need not contain Q.

Consequently
\[
                 Q\ge C_2(1+s^2)
\]
gives both the first menu and the second, with the latter maximum at least \(Q/2\). This needs no bound on q or on the number of labels, and no variation is being transferred from a different label. For example at the scales \(V_j\) of [two power prefixes](two_power_prefixes.md), if \(s\le V_j\), then for large m each supplied power is either at most \(V_{j-1}\) or has these same-label menus. The true through maximum s is essential, not just the original chosen prefix length.

## 3. Counting only lost bivalent sites

Let \(p_h\) be the greatest length of any passage to h permitting v in its prefix. If
\[
                          p_h\ge C_3(1+k_h),                     \tag{3}
\]
the full menu at h satisfies (1). This includes any power there. The same criterion applies to the variant omitting v, using its own maximum \(p_h^-\).

To prove this take a maximizing passage to h. Keep all of F, every direct slot from F to h, and, only if needed by that passage, the hanging component of its last attachment with the one other final incidence deleted. This is one actual graph with all internal degrees full except possibly at the \(k_h\) bivalents, v, and the one site near a deleted final incidence. In particular a direct slot to h at a bivalent restores that site. No edges to a different H label need be used in this argument. The maximum between x,h is exactly the prescribed \(p_h\), since the chosen passage is kept and every x,h passage here was legal.

For the version avoiding v, if \(q\ge3\), v has at most two incident edges in F. Otherwise the successful fold with z full has only x possibly deficient, and it can be retained with x if not a leaf and with x pruned if a leaf. The same applies to x by symmetry. Thus deletion of v costs at most two further deficient sites. The remaining F is connected since all its sites were on simple x,v passages. If \(q=2\), the [two-spare test](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label) makes F a path of length at most three, since the assumed change is absent. Again the deletion costs at most two sites.

The unit test, linear count and margin cited in §2 therefore give (1) in either case after enlarging \(C_3\). The total deficit in the connected-graph margin is at most three per indicated site, including the terminals. The tested menu is contained in the appropriate full menu, and since it attains the same maximum, enlarging preserves all three conclusions. In particular a single actual receiving label covering almost all internal bivalents by direct slots has a stronger test than deletion of all but one physical incidence to that label.

For the version avoiding v one may also compare \(p_h^-\) to a price Q via v. Indeed suppose a passage of price Q visits v and its final label is h. In U join the open interiors of the two parts, x to v and v to h, by a shortest connector. They are nonempty since there is no boundary edge between the relevant sites. Use it to bypass v. At most s is lost from the first part. The omitted initial portion of the second part also has length at most s, because appending that portion in reverse to the retained x prefix and the connector gives a proper x,v passage. Thus
\[
                           p_h^-\ge Q-2s .                        \tag{4}
\]
If \(Q\ge4s\) and \(Q\ge2C_3(1+k_h)\), this proves a useful fixed-label menu of maximum at least \(Q/2\) without v. The same argument is available when an internal v is cut later and can no longer be used.

## 4. The price calculation in the individual fold

Inside the single fold the x,z menu satisfies (1) with **absolute** threshold even without (3). This holds also after v is deleted, at the appropriate maximum. All remaining interior sites were full, with at most two new low sites on that deletion. This observation alone does not supply (3) at the endpoint of any real power. It makes clear why the budget in §3 concerns damaged sites in the bare core itself.

For instance, if s is not known to be small and a large power at h fails the same-label test (1) even allowing v, then necessarily
\[
                s\gtrsim\sqrt Q,\qquad k_h\gtrsim Q,
                \qquad p_{\rm last}=O(1+l) .
\]
Moreover, if \(k_h\gtrsim Q\) many of these bare bivalents do occur on a single passage only under a separate path-count assumption. The inequality as stated is on their number in the **entire** F. The sum of maxima over several labels is likewise a separate charge. No upper bound on that sum is obtained just by a per-record alternative.

## 5. One can restart the comparison at an earlier pole

The cutoff s in §2 can be localized before choosing the power. Suppose a subpiece of F with poles x,c has a connected open interior, uses only interior sites of U off the old poles, every edge belongs to a simple x,c passage and all open-site through incidences of F are retained. Take its full incident attachments at those open sites. Include no attachment at either new pole. Require at least two physical incidences to H in total. All these supports are subgraphs of the original successful fold when the H ends are merged. Suppose also that the passage lengths of this subpiece have no difference one or two. This last condition follows whenever an unchanged outer route extends all the piece's x,c choices to old x,v passages.

The power comparison uses just this subpiece. If c is a physical leaf, prune it. Otherwise it can be the sole low site. Identify x with the folded label, or use the price-two test first through a common neighbor. The two restored incidences give the required degree at the merged vertex. Pruning a leaf can affect just one interior site. Thus a power is obtained as in the original fold. It is private within the smaller piece and has at most the new visit c as additional pole. An internal c different from v in this test is private to U and produces no old v visit. If c coincides with v, the original convention on possible extra visits applies. The bounds of §§2–4 now hold with the true x,c maximum of this **subpiece**.

This applies, for example, at the second successive bivalent after x in an initial simple through path. Both internal bivalents have at least one incidence to H or a complete hanging component meeting H. There is also a two-edge prefix test if its first inner bivalent supplies at least two such incidences. More generally a series prefix with connected open part and the two incidences suffices. At a parallel split at x one may take a **single** alternative with those properties, retaining every incidence at its interior. These are sufficient tests, without an assertion that a bounded earlier pole always exists.
