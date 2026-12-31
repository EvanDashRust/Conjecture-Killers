# A unique macroscopic destination costs more than quadratic degree

31 December 2026 UTC. This concerns the width failure in [the lowest macroscopic opening](long_marked_linkage.md) and the actual high receiver of [distant price receivers](distant_price_receiver.md). It uses [the second price test](second_price_service.md), the [projection and local count](distant_price_receiver.md#2-many-tagged-prices-at-each-assigned-entrance) and [the service comparison](long_private_service.md). The degree here counts actual different logical neighbors of one vertex.

## 1. Statement

Use a linear list of W, with different fresh starts x on one flank of the marked linkage, and one common **occupied** destination y in H. Use \(b=b_W\) and \(p(x,v)\) for the full proper maximum and each entrance maximum as in [degree or cycle](receiver_degree_or_cycle.md). Suppose
\[
                   b\ge\delta M,\qquad p(x,y)\ge\alpha b
\]
with positive fixed \(\delta,\alpha\). If
\[
                  a=\max_{v\ne x,y}p(x,v)=o(M)                    \tag{1}
\]
uniformly on this list, then
\[
                           \deg_R(y)=\omega(M^2).
\]
More precisely, after discarding \(o(M)\) of the W, each has \(\omega(M)\) different neighbors of y inside it. In each such W there are \(\Omega(M)\) different connected open pieces, each with a station on a single x,y passage and with a diverging number of distinct logical y adjacencies. Their maximum proper prices **even between stations and without y** tend uniformly to infinity.

Equivalently, a quadratic degree bound in this branch would force a second actual destination of order-M maximum on a linear sublist. The statement gives no absolute degree cap. We work by subsequences on any linear sublist satisfying the hypotheses, never on an arbitrary unsampled single W without the uniform price bounds below.

## 2. A terminal passage and an independent slot at its far end

By [component arm access](arm_access_consequences.md#1-uniformly-small-nonbare-bills), outside \(o(M)\) W the summed nonbare maximum on any one proper passage is \(o(M)\), uniformly over all choices. This also bounds every individual slot in W and every contact slot. Each edge belongs to a proper passage by 3-connectivity, or by the auxiliary-vertex argument in [rank alignment §4](linkage_rank_alignment.md#4-a-different-reserve-rules-out-reversal). Keep these W.

In one such W choose a longest proper x,y passage R' at price \(t=p(x,y)\), with its whole logical route. Thus \(t=\Theta(M)\), by the arbitrary logical length bound and the nonbare estimate. Every proper x,y passage extends to a genuine terminal route. When y is on x's flank replace that section by the passage. Otherwise use the two appropriate prefixes on the original rails, omitting the old reserve. No other original contact is visited. Write positions on R' in physical length from x. Its slot lengths sum to its logical length plus \(o(M)\).

In the open graph with x and without the other contacts, every physical cycle has length at most \(2a\), by [the temporary sink argument](receiver_degree_or_cycle.md#3-short-reaches-to-the-bases-and-a-circumference-bound). In particular any chord or other return to R' avoiding y and the contacts has span at most \(2a\). An approach from R' to a contact different from x and y whose interior misses R' must leave from position at most a: otherwise the actual prefix contradicts (1). Both assertions apply to whole off-rail logical components, using any incident contact and any touched site of R' other than y for the second test.

Take a logical site u of R' at position \(3t/4+o(M)\). Keep the remaining suffix to y, with its chords and all components off R' touching the open suffix and having no incidence at an earlier R' site, with their true contacts to this suffix and y. Here we use only W and its real incidences. No other external contact can be met, by the preceding approach test. The only possible logical losses of stars are at y, at u and within \(2a+o(M)\) steps of u. Indeed an incidence to a component touching an earlier site would give a return to R' whose union with the intervening span has at least that span in length, and likewise a chord to an earlier site. This uses the cycle containing the old span, regardless of the length of the return.

Every retained edge is on a u,y passage. For an off-rail edge, a component of the retained graph hanging at one joint off the u,y through core would avoid all suffix sites since the suffix itself is in that core. It would therefore keep its entire stars except at the joint, impossible in the original 3-connected skeleton. Equivalently the terminal blocks and bridges exhaust the retained logical graph. By [marked slot loss](marked_slot_loss.md), some retained slot h has maximum tending to infinity. Otherwise the \(\Theta(M)\) logical suffix with only \(o(M)\) marked sites contradicts that theorem at a fixed threshold. Use a u,y passage through h and fix it except for a consecutive run of diverging width at h, by [linear consecutive prices](linear_consecutive.md).

This supplies a real independent reserve for changes well before u. It works even when y is the end of the original reserve in the opposite flank: no traversal of that original reserve is required.

## 3. Measuring the middle only

On the R' portion between positions \(t/4\) and \(t/2\), use disjoint successive bins of \(B=\lceil M/k\rceil\) logical vertices for a sufficiently large fixed k, allowing a final shorter bin. Hold unused portions of R' fixed up to u and use the new suffix. In each bin keep the old segment, all its chords and all logical components off R' touching its sites whose R' contacts **apart from y** are entirely there. Restore all their slot expansions with those contacts, omitting y and its incidences for now. No component included here can touch another original boundary site of W by §2. The open components have genuine physical stars after y is restored. Tests in distinct bins use distinct components and miss the reserved suffix.

Each original segment is longest for these ends, since a longer choice on it would extend to an improved x,y passage using the **original** suffix. The bin tests can also use the **changed** suffix independently, so their price menus cannot sum to a linear-width progression of any fixed bounded step. Thus the [free-step interpolation argument](sparse_linkage_bins.md#2-constructing-the-systems) yields, taking k tending to infinity sufficiently slowly,
\[
                 \sum_j k_j=o(M),\qquad
                 \sum_j t_j=\Theta(M),\qquad
                 \max_j t_j=o(M).                                 \tag{2}
\]
Here \(k_j\) counts ordinary prices minus one and \(t_j\) is the old physical length. For fixed k each diameter is at most \(2B\) for large instances since the nonbare excess on R' is \(o(M)\). Choose k slowly enough that the \(O(k)\) boundary strips of \(2a+2\) logical sites cost \(o(M)\) sites in total.

## 4. Measuring the second generation before restoring y

Assign every logical site of this middle portion outside the boundary strips having the two adjacent R' edges bare. The omitted sites number \(o(M)\). All incidences needed are available in the corresponding bin, apart from edges to y. Use a direct slot to y whenever possible. Direct chords of R' have only \(o(M)\) distinct ends in total: apply [the unit chord bound](power_ear_count.md) and [the dense-ear bound](one_deletion_fan.md#2-two-counting-tools) for nonbare chords in each bin and use (2). Drop these sites if necessary. Assign the remaining sites to off-R' components U in the bins.

Each U has at least two different rail contacts, since its only possible further contact is y and the original skeleton is 3-connected. Use \(\beta_U\) for its maximum proper price **between different rail contacts with y absent**. In all these comparisons the maximum per pair is bounded by its physical gap on R'. The distinct assigned station count in any h of these U is at most \(4h+o(M)\) by [the tree charge](tree_normalization.md#an-ordinary-terminal-count) summed using (2), with no degree hypothesis on U needed for that estimate. In fact assignments to components receiving at least five assignments apiece cost \(o(M)\) altogether. Also, after adding \(o(M)\) rail sites to a set E by the [greedy five-contact test](sparse_linkage_bins.md#3-paying-contacts), each U has at most four different rail contacts outside E. Keep all contacts, including E, on a tested U. No cut inside U has been made.

We first pay the direct assignments together with all U assignments with \(\beta_U\le B_0\), for **any fixed** \(B_0\). Apart from \(o(M)\) of these U, every pair of rail contacts there is exact. To see this choose a distinct representative x' per assigned U. Each nonexact x'-to-rail price costs by [bounded changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) in (2). Thus all its rail contacts are now within \(B_0\) of x'. Each possible additional foot occurs in at most \(O_{B_0}(1)\) of these U, so the same bounded-change test in boundedly many lists gives the assertion for every pair of its contacts.

Such a U has exactly two rail contacts, by the three-leaf strict triangle test, and sees y. Since y is the sole extra label, [the exact-pair service argument](long_private_service.md#3-service-at-an-exact-fresh-pair) applies directly with no fold. Its maximum price to y is uniformly \(o(M)\): the auxiliary two-contact graph without y bounds every internal path by \(O_{B_0}(1)\) and only a single final y slot is added. This last estimate follows from [second price service §3](second_price_service.md#3-any-large-price-sits-on-one-last-slot) with these two rail contacts. The y slot is in W and has maximum \(o(M)\) by §2 of this proof.

Use the two power images as in [service §5](long_private_service.md#5-two-signs-when-a-support-may-be-used-in-two-tests) on the original **whole middle portion**, at its true prices on R', with a common shift \(o(M)\) above four times every chosen power and every bounded pair gap. No inter-owner collision is possible, since all the genuine arms lead to the **same y** outside that portion. This includes offers from different U at the same starting site. Two choices on one U can lose at most one image together. Thus at least three images per two assignments, and two per direct or single assignment, fit in an integer range with at most the middle length plus \(o(M)\) positions. The number of logical sites in the middle differs from that length by \(o(M)\). At least a third of the assignments remain outside these classes, up to negligible loss. By the tree charge and then a diagonal choice, we have \(\Omega(M)\) different U at distinct assigned stations with \(\beta_U\to\infty\) uniformly.

## 5. Every missing star counts at the same receiver

Write d for the number of actual logical incidences from U to y. We prove that the retained U cannot have bounded average d. In fact one can retain a linear list with \(d\gtrsim\beta_U\).

Otherwise on a linear list one can pass to \(d=o(\beta_U)\). Write \(\beta=\beta_U\). In that U delete all slots to y including their interiors. This costs at most d damaged sites in the physical interior. Every passage between rail contacts in this test is still a proper passage against the original R'. Choose one assigned start v per U, omitting the \(o(M)\) starts in E. Apply [the prescribed entrance estimate](proper_terminal_count.md#2-counting-all-the-extra-powers) and [its aggregate projection](originating_rail.md#2-an-aggregate-projection-bound) with all the other rail contacts of U. Their **common universe inside this one W** has \(O(M)\) sites, and the \(\beta\) tend uniformly to infinity. Thus
\[
                            \sum_{z\ne v}|A_{vz}|\gtrsim\beta      \tag{3}
\]
outside \(o(M)\) of these U. Indeed the extra \(O(d)\) cost is negligible, and the exceptional families at dyadic price scale D still cost \(O(M\log(2D))\) choices in total for \(D\le\beta<2D\). A deleted y slot need never be used. No entrance cost at y enters (3).

All the prices in (3) end in the **same bin** as v. Apply [the local-absorption contradiction](distant_price_receiver.md#4-selecting-two-usable-contacts) with (2), using E as sparse set. We give the checks.

* Individual \(|A_{vz}|=o(\beta)\) by the dense one-rail test and (2). There are at most four labels outside E, paying negligible total. All the changes in these arguments are on the original measured bins, with y omitted. Every price is at most its own span by longestness.
* As in that proof, forbidden lists of \(o(M)\) signatures cover \(o(\beta)\) of the tagged offers outside negligible losses. Candidate selection keeps all but \(o(\beta)\) of the sum in (3) and produces two usable contacts in each represented direction. No nonlocal destination has to be removed, since U has only the rail contacts after deletion of y.
* The same large and small hull width tests use one deletion at a longest v-to-chosen-contact path of U. All original damaged sites at y are counted again, increasing the error by \(O(d)=o(\beta)\). The exceptional power charge is unchanged, since the new test is in the same system of private U with contacts confined to R'. Thus the proportional width conclusion still holds.
* Use maximal simultaneous sign selection and [guarded wide returns](guarded_wide_returns.md#1-records-and-bound) in every bin. The charged count is at most a constant times
\[
                  \sum_j\sqrt{(1+2t_j)(1+k_j)}=o(M)
\]
by (2) and Cauchy–Schwarz. This contradicts the linear sublist in (3).

We conclude that in the one W there are linearly many U with \(d\gtrsim\beta_U\to\infty\). Each of their incidences at y uses a different neighbor because U are disjoint and the skeleton is simple. Thus \(|N_R(y)\cap W|=\omega(M)\). Apply this proof on any sequence selected from the W with the uniform initial estimates of §§1–2, taking a violating record per graph if necessary. The conclusion is uniform there. The W too are disjoint, so adding over the original linear list gives the claim.

The use of (2) is local to the chosen long entrance into y. One need not have a terminal traversal containing two different such entrances through y, nor are the powers of the bounded service used twice in a simple cycle.
