# A gate for the entire initial tree of failed blocks

This is a reduction in the growing fixed-slot setting. It uses the [true-slot gate](true_slot_gate.md), its [quantitative partner](true_slot_partner.md), [mixed-entry inputs](true_slot_mixed_entry.md), [pressure at fixed thresholds](failed_area.md), [the arbitrary fixed-difference estimates](fixed_gate_restriction.md), [the clean exact theorem](exact_two_sites.md), [the finite root alternative](centered_root.md) and [pooled growth](pooled_slot_growth.md). In particular the use of [failed area](failed_area.md) is a patch-supply hypothesis with its own upstream comparisons. No inference of an effective result at an arbitrary finite one-defect minimum is intended.

## Setting and conclusion

Use the logical side, true slots in the actual expansion, fixed-end longest physical path, sparse cut C, and private records of [failed area](failed_area.md). Denote the path by A, of physical order m tending to infinity, and the distinct record sources by a, logical sites of A outside C. The initial approaches have bounded **logical** length, including possible length zero. A hanging side begins at its joint x and is otherwise off A and C, with its actual C incidences. Supports are private off C. The rooted logical block tree includes bridges. At a block retain its whole descendant side, excluding label incidences at its entrance. Call it failed when identifying C contacts there gives a duplicate or a dyadic. Take an individually failing original side in each record. Failed blocks form a nonempty initial tree. Let T be their union, including x. The remaining subtrees are maximal successful children, each attached just at its base in T. Direct contacts to C at sites of T are counted separately. At x only the specified side is included.

Use the [leaf terminology](failed_depth_projection.md#classification-at-a-leaf). A rigid end uses either a D or the price-two choice through R. An adjustable end has a unit difference to its specified actual label, including a nonbare direct slot and the nonbare exit of R. W denotes a successful side with unit changes to either label, leaving R as the other possibility. Here D denotes a direct bare edge, V any direct nonbare slot, and R a successful single-site child reached by one bare edge, with one bare exit and one nonbare exit. A terminal failed block means a leaf of the failed block tree. It has no failed child, regardless of the numbers of successful children.

**Conclusion.** After omitting \(o(m)\) original records, throughout the remaining trees:

* Every initial approach and every failed edge is bare. Every terminal failed block is a bridge.
* A failed nonbridge has bounded circumference. Any further failed blocks descending from it begin at one and the same site t other than its entrance u. All simple u,t paths in that block have exactly the same length.
* This nonbridge is a clean exact parallel part. Each internal bivalent has just a direct D or a genuine two-lead V of bounded maximum. No internal branching site has a further direct or successful decoration. At t there is no extra direct or successful contact besides the continuing failed directions.

The conclusion allows multiple failed children at t. It does not assert that the number of failed blocks is bounded. The transfer first eliminates an entire moderate-price regime and then proves the structure in the other regime.

## Two scales on a tree

Work on a proposed positive family, selecting subsequences whenever a bounded or diverging alternative is used. The true-slot gate excludes nonbare slots on the initial approach or in any failed block. Write s for the actual initial length, now bounded. At a failed block B write u for its entrance and \(c_B\) for its bare circumference, with value one for a bridge. Put \(a_B\) equal to s plus the sum of maximum turns along its strict ancestor chain, from the respective entrance to the next block. Define
\[
          P=\max_B(a_B+c_B),\qquad
          Q=\max(2,\text{all successful-child exit maxima at }T-x).
\]
These are per-record scales, not the order of A. In Q include both full actual arms from each base including its lead and final slots. The bounded one-site R cases may be included. Direct C slots at T sites are not part of Q.

The maximum turn from u to any other site of B is between \(c_B/2\) and \(O(c_B^2)\) by two disjoint links to a longest cycle and the vine bound. A bridge costs one. Turns across successive blocks can be chosen independently. Every block has a terminal descendant, and an immediate child B' satisfies
\[
                    a_{B'}\ge a_B+c_B/2 .
\]
Consequently for some terminal block \(a_B+c_B\ge P/2\). On any chain, the sum of circumferences up through its last block is at most \(2P\). Any one root access to a prescribed site can be chosen at cost \(O(P)\), by using the fixed ancestor turns and a short arc in the last block. Its maximum over *all* choices can be as large as \(O(P^2)\). An arbitrary simple path in T meets a subset of two such chains and has length \(O(P^2)\). The sum of circumferences, not just a bound on one block, is important here. A bounded P would give a bounded witness to failure by [the bounded-enlargement test](true_slot_patterns.md#including-pieces-with-failed-descendants). Thus P can be taken to diverge.

Use the following section for each record. Keep the original failed side including **all** successful subtrees but omit the exterior label vertices and their incident slots, keeping them as exterior contacts. The logical path bound is \(O(P^2+Q^2)\). Each path can enter off-T components only at its ends. In a successful side the true-slot central-block description bounds the logical central circumference by \(2Q\), with one possible logical lead and the singleton exception. Its path lengths are \(O(1+Q^2)\). Every logical star is present in the section or counted to C, except possibly the entry x. These sections are disjoint across records.

Take a terminal t in \(T-x\) for this section, not the external label used by an opening. Its x,t spectrum is exactly the sum of the bare turn spectra on the chain to t. Entering a hanging subtree would repeat a joint. In particular the full spread of the source-to-t prices, even across all ancestors, is the actual section width. Apply [pooled growth](pooled_slot_growth.md) to these sections with any such chosen terminals, charging only \(O(1)\) marks per record and C as the one exterior set. No marking of the other failed children is necessary.

## Which openings will be tested

Fix a bound K on positive differences. In each record choose **one** of these opening tests.

1. In a terminal failed block, choose an opening between two different terminal decorations based off the entrance, with arbitrary intervening simple bare path in that block. A terminal failure always has such an opening. A single decoration already succeeds. At each end offer all choices from a along the initial approach and the block chain to the relevant base, including all u-to-base paths in B, followed by the corresponding final choice to its specified label. At R keep the literal choice of exit.
2. Use a bounded bare subgraph in any failed block, with a W and a rigid D or R price opening through it. Its connector may have any fixed bound, independently of the order of B. Again include all actual turns from a to the respective base in B and all earlier turns. Both bases are off the block entrance. They may coincide. This includes a W at a nonentrance joint having further failed children, provided the selected decorations are private from the intervening bare support.

For either test suppose both source-to-selected-label menus have positive differences at most K, possibly different. Menus on W include all its terminal choices at the stated exit, not a step borrowed from another label. The second test needs a change on the rigid end only, since W supplies its own. Within one record the turns are alternatives. They need not be simultaneously traversable.

Call the opening price \(P_0\), including two for a duplicate. Orient across records at each power by the sparse-projection argument of the gate, one edge per record. Bounded powers cost \(o(m)\). Assume \(P_0\to\infty\). The oriented tail label y has at most a fixed number of occurrences at its \(P_0\), after a constant thinning. The following reductions apply to any positive family of these tests.

* In test 1, if both final branches are adjustable, discard by the two-menu form in the proof of [the true-slot gate](true_slot_gate.md#result). It explicitly applies at a terminal failed block to a chosen opening, using all earlier turns. Otherwise one end has price one or two.
* An oriented tail through a W whose specified arm diverges is negligible. Use that W main arm and its **other** label for the three-tip count, as in the first range of the true-slot gate. The original partner outside this W is rigid and need not itself have an adjustable final edge. If the main maximum is p, \(c_B=O(p)\), \(P_0=O(p^2)\), and the other W arm has span from a at least a constant times \(\sqrt p\) by the common approach and the two-exit bound. Both W labels lie on A after the off-path unit test. The first-hit construction inside the central block uses its short arc and the actual exit slot, so costs \(O(p)\) even when the other exit maximum is greater. The common singleton and the full physical lead are as in [true slot partner](true_slot_partner.md). The main change is a unit. These are the oriented count hypotheses with \(O(\log p)\) multiplicity per dyadic p scale. This argument also removes y coinciding with a label of a divergent W used as the third-tip supplier below. For that use, transfer the main path to the indicated W arm at y. When the opening price is \(O(c_B^2+Q_B)\) with \(Q_B\) the chosen W maximum at B, the other-arm square-root comparison still gives \(P_0=O(p^2)\) on the replacement.
* A chosen direct nonbare exit of maximum q satisfies \(q=O(1+a_B+c_B)\) after negligible discards. If q diverges, use the off-path estimate to put its label on A. Take the actual direct slot and a route to it of at most \(a_B+c_B+1\) logical steps, using a short final arc. The positive-part circuit charge (1) of [true slot gate](true_slot_gate.md) bounds the number with \(q>2L_0(a_B+c_B+1)\) and q diverging by \(o(m)\). At bounded q no charge is needed. This is a selection bound, not a simultaneous estimate on all direct edges at all sites.

Thus the remaining oriented tail menu E consists of full turns to a specified base in \(B-u\) followed by an arm of bounded final price or a controlled direct slot. In test 2 the remaining tail is the rigid contact. Write p for the maximum before a reference. We have
\[
       p\gtrsim a_B+c_B,\qquad p=O(P^2),\qquad
       p=O(1+\text{maximum bare price to the base}).
\]
The prescribed pair of prices remains. Use all the costs in E. For an off-A y reserve a record of minimum offered price there, once over all scales. This sacrifices \(O(|C|)\) records. Append the reversed reserved route to all other arms at that y. This gives an actual on-A tip w and a translated menu \(E'\) with maximum \(p'\in[p,2p]\). For y already on A use it as w. One reference per label is sufficient since the comparisons are within matchings of different w tips. References avoid all retained record supports outside their own label. The w's occupy a sparse set of sites and avoid the retained sources. A bounded final W case can be kept here without treating it as a rigid branch.

For these selections \(P_0=O(P^2+Q)\) after the direct-slot discards. In either regime below there is no rate demand on the preliminary negligible losses.

## Very large maximum somewhere in the record

Write \(\lambda=\log_2(2P)\). Suppose
\[
                            \log_2(2Q)>\lambda^4 .              \tag{1}
\]
In this regime **no** chosen test above with both differences bounded can survive in a positive family.

Take the W attaining Q anywhere in this T. Fix an access to it from a at cost \(O(P)\). If y is one of its labels, use the other long target. Its maximum is at least a constant times \(\sqrt Q\), and its dyadic floor D including the fixed access has \(\log(2D)\asymp\log(2Q)\). Either choice satisfies the quantitative partner hypotheses with a power of slack. The chosen target is distinct from w also when w was obtained by a reference. The bound on \(P_0\) gives \(O(\log(2D))\) possible opening powers and hence this same multiplicity order at w. The price family \(E'\) has a fixed positive difference f after thinning. With \(L_D=\log_2(2D)\) its maximum satisfies
\[
                        p'\le 2^{O(L_D^{1/4})}.
\]

This is precisely the [very-different-scale use of a fixed difference](fixed_gate_restriction.md#the-high-price). Use the quantitative partner and both target counts at the **actual chosen** exit, not a comparison arm with an unspecified last label. A short tip in its target bin is excluded by the end-of-run test using the weakly decreasing order of long targets, also in a matching of repeated reference tips. The ordered-bin bill is \(O(mL_D/D)\) and the arm offers f consecutive prices. Its gaps including the first are \(O(D^{1-\xi})\) after the partner discard. Split at w into \(O(L_D)\) matchings. With \(\Lambda=2^{L_D^{2/5}}\) this is stronger than every required \(o(D/\Lambda^j)\), and the fixed-difference short price cap is at most \(\Lambda\). The first variant of [split prices](split_prices.md#fixed-difference-at-a-variable-price) with the substitution in that high-price proof gives a summable bill over D. In this substitution any fixed power of \(\Lambda\) remains \(D^{o(1)}\) and the power grouping costs only \(O(L_D)\). One can also use the very-different-scale window proof since the same-path shortfall is at least one whenever the offered costs differ. The short and long arms may overlap **in their own record**. Only the source-to-W access is used for the long arm here. No claim that the opposite short tip can reach this global W at cost \(O(p')\) is needed.

For fixed path ends use the single physical path throughout. The small-bin reversals and the four-ear switch preserve its two ends. The filtered six-terminal comparisons, the middle-target bound and the large-bin count are those of [the fixed-end audit](two_path_targets.md#a-fixed-end-version-of-the-private-pair-count). The near window constructions use partial paths and actual turns in a cycle. The remote and very-large-bin counts use [true slot partner](true_slot_partner.md) for the amplification and bin counts. A reference extension meets the packing only at its actual end, and only one extension per reference is used in a matching. The short tip can coincide with neither its own long target nor another retained source. These are the same host changes as in the high-price part of [true slot gate](true_slot_gate.md), using the fixed-difference arithmetic in place of gcd-one arithmetic.

## Moderate global maximum and a long approach in the block tree

Now suppose \(\log_2(2Q)\le\lambda^4\). In this regime no positive family of the tests above can have
\[
                         a_B+c_B\ge P^{1/8}.                   \tag{2}
\]
We explain separately the reduction to a nearly neutral arm and the contradiction by pooling.

### A local, possibly different, W

In test 1 take the maximum \(Q_B\) of successful sides based at sites of \(B-u\). If \(c_B\to\infty\), take the set of **all** block sites including u in (1) of [failed area](failed_area.md), at each fixed threshold. There is at most one site of this set with an edge in T to its complement because B is terminal. The pressure conclusion gives a diverging successful maximum on \(B-u\) after a diagonal choice. If \(c_B\) is bounded, a chosen opening involving only directs and bounded successful sides has bounded price after the direct-pair mean test whenever there are two direct contacts. In the one-direct case the other side has two true labels. If this side has bounded maximum, a fixed logical passage to one of its labels and the block connector give a bounded-length logical connector to the direct contact. The same expensive-path forest on C limits the direct price. Thus \(Q_B\to\infty\) is necessary here too. In test 2 simply take the successful W of that opening, which must diverge since the connector is bounded and the other contact is rigid. This defines \(Q_B\) for that test even if other failed children are present.

In either case \(P_0=O(c_B^2+Q_B)\), using the direct-contact controls above. In test 1 a direct slot with maximum \(O(a_B+c_B)\) might itself exceed \(c_B^2+Q_B\) if the initial access is very long. For this particular opening bound one uses the following sharper local charge. Opposite a rigid contact, a direct slot has a logical connection of length at most \(O(1+c_B^2)\) to that other label, taking the chosen block passage and at most two final bare edges. The mean-violating connections are a forest on C as before, even for varying logical lengths, when taking one per disjoint record. Thus the direct term in this opening is \(O(1+c_B^2)\). Equal endpoint labels could not have supplied the opening. This argument does not require a fixed projection logarithm. In the bounded \(c_B\) case with a bounded successful arm use a simple passage inside that arm of bounded logical length, and a distinct last label, in the identical charge.

The selected W is distinct from the surviving main terminal decoration, by the preceding W-tail argument. If y is a label of this W, transfer to its W arm as there. Both actual W labels are on A after negligible discards. Choose the larger exit, say z. From a there is a fixed access of cost \(O(p)\) to the W base. To link either main end to it, use the maximizing a,w path and a B arc from the W base to the main base avoiding u. Such an arc exists with length at most \(c_B\) by a cycle through the two bases, choosing the arc avoiding u. At equal bases take a trivial connector. Stop at first hit. The hit is internal since the bases are off A and the approach avoids u. This gives from both ends translations by \(O(p')\) of exactly the same W exit spectrum. The two maxima sum to at least \(p'\). For the separation of a from z one can independently pay at least \(c_B/2\) inside B, giving at least a constant times \(\sqrt{P_0}\) by the opening bound. This use of a **local** W is why an access to a large W on a different branch is not simply substituted throughout.

### Scale check

These are the sufficient data in [the main and transition tests](fixed_gate_restriction.md#the-main-and-transition-scales), including arbitrary long initial stems and off-path references. At the dyadic \(p'\) scale R use [side ladders](side_ladders.md) with the fixed difference f, both runs of f consecutive W prices and the endpoint placements just checked. In the transition range a prescribed W access of cost \(O(p')\) is below the \(0.6\) power of the W scale. The genuine partner gives polynomial ordinary gaps on that same spectrum, before both translations as well as after. For the inside-bin overlay use the sparse w sites and the source-side separation at \(P_0\). The fixed-end changes are as in the preceding section and the [accompanying checks](all_t_checks.md#private-terminals-and-scale-accounting). This excludes \(Q_B\le (p')^2\log^j(2p')\) for every fixed j after thinning. The reference and price bills are per role, and \(p'\gtrsim\sqrt{P_0}\) in the polynomial range up to fixed logarithmic losses.

Now apply [fixed-difference windows](fixed_difference_windows.md) at the large scale of the chosen local W exactly as in [the high-price restriction](fixed_gate_restriction.md#the-high-price). If \(Q_B>(p')^3\) there is polynomial slack. Otherwise use the preceding exclusion with a fixed j sufficiently large for the chosen window exponents. The \(O(\log D)\) matching cost at the actual arm scale D follows from \(P_0=O(Q_B)\) in this range. Very different scales can equivalently be removed by the first variant above. This leaves only
\[
                    \max E'-\min E'\le
                  \operatorname{span}_A(a,w)-\min E'
                     \le O(p'/\log^{1000}(2p')).                \tag{3}
\]
There is no assertion that the maximizing path must take the particular two prices witnessing f. The choice to include the full menu before applying the test is essential.

### Pooling across the original sides

Let t now denote the actual main base in B. The maximum \(d_*\) of the x,t passages in the section is comparable to \(p'\). This follows from (2), the bounded initial length, the at-most-doubling reference convention and the charge on a direct final slot. A bounded successful end also changes this by at most a constant. The entire x,t width is at most the spread in (3), since every passage can independently use the same last contact and reference. Hence at the dyadic scale R of \(p'\) the section minimum is \(\gtrsim R\), and its width is \(O(R/\log^{1000}(2R))\).

Most importantly \(\log(2P)=O(\log(2R))\) by (2), so the **global** section cap satisfies \(\log M=O(\log^4(2R))\) by the bound on Q and the path estimate. At R, with h records, [pooled growth](pooled_slot_growth.md) gives, writing \(L_R=\log_2(2R)\),
\[
         hR=O\left((h+|C|+hR/L_R^{1000})L_R^{812}\right).
\]
For large R absorb both terms containing h to obtain \(h=O(|C|L_R^{812}/R)\). This sums over the diverging dyadic tail. No logarithm of the cardinality of C or of the order of the entire host has been substituted for the stated price logarithm. This proves the assertion under (2).

## Applying the two restrictions to a block

Choose H at least the uniform clean exact bound of [exact two sites](exact_two_sites.md). Take \(Z\ge6H\), increasing H first to at least five. Use the preceding two restrictions with fixed difference allowance at least \(Z\) and at least the vine bound on all simple path lengths in a block of circumference at most Z. Denote that latter integer bound by J. The tests involving an exact obstruction have logical footprint bounded by \(4^{3H}+1\) sites, with room for the one extra step in R. These constants are fixed **before** taking any negligible discards.

Call a block under test eligible in regime (1) without further condition. In the moderate regime test it when (2) holds. The following deductions are simultaneous for all eligible blocks, since any violating record permits the selection of just one offending block, site, descendant or opening.

1. Suppose a site \(v\ne u\) has a failed child and has a positive u,v change within the allowance. Take any terminal failed block reached through this child and any one opening there. The change carries through the same later turns to **both** ends, using different options on the ancestor B. In the moderate case require \(a_B+c_B\ge2P^{1/8}\) for this assertion about B, since then the terminal descendant has \(a_{\rm leaf}\ge P^{1/8}\). Thus the first test precludes such a site. A change in one branch of the descendant is not needed.
2. If a block has \(c_B>Z\) and is in regime (1) or has \(a_B+c_B\ge2P^{1/8}\) in the moderate regime, apply [the finite root alternative](centered_root.md) to u and any site t off u not offering a change at most \(6H\). The small constant alternative is impossible by circumference. In the bounded exact obstruction E, every internal bivalent is bivalent in B and has the indicated bounded positive change. It cannot have a failed child by step 1. Thus it has a direct slot or successful decoration by the full logical star. Select one at each. The bounded direct pairs and the pairs having two adjustable final arms are covered by the true-slot mixed-entry tests. In a remaining possible failure one end uses W, the other a rigid D or R with a bounded root change. This is exactly test 2 of this note. Thus the selected fold on E is clean. The contradiction to its length proves that every site other than u has the change.
3. In the same large block a failed child is now impossible by step 1. Hence it is terminal. Any failed opening at it has a bounded change at both ends, contrary to test 1. Therefore all blocks in the stated range have circumference at most Z. Moreover at such a block **every** turn continuing to a failed child is exact, since a nonconstant turn would have a positive difference at most J and step 1 applies.

There is no assumption that all failed children were excluded before applying the root lemma. In particular the more delicate joint-gcd argument for an isolated completed block is unnecessary here.

## Elimination of the moderate regime

Take a terminal block B with \(a_B+c_B\ge P/2\). Along this chain call a block late if \(a+c\ge2P^{1/8}\). It need not be the case that every block after the first late one is late. By the last section every late block has circumference at most Z, and each of its turns to the next block is exact.

The last nonlate block, if any, has arrival maximum below \(2P^{1/8}\) and circumference below \(2P^{1/8}\). Its maximum onward turn is \(O(P^{1/4})\). Thus all earlier turns together with its turn have total maximum \(O(P^{1/4})\). After that every continuing turn is constant. Take any t in the final block other than its entrance. Its last turn has cost at most J. The x,t maximum is at least \(P/2-Z-s\), and the whole width is \(O(P^{1/4})\). Again apply pooled growth to the entire sections at dyadic P scale R with \(\log M=O(\log^4(2R))\). The same summation now gives
\[
 hR=O((h+|C|+hR^{1/4})L_R^{812}),
\]
a contradiction. This step requires no positive difference at the last terminal itself.

## What can remain in the very large regime

All blocks now have circumference at most Z. In a failed nonbridge with a continuing site t, all u,t paths have equal length. In a terminal nonbridge an opening would contradict test 1 unless at least one of its base sites t has all u,t paths of equal length. Thus either kind of nonbridge has such a t, with \(t\ne u\).

Because B is 2-connected all its edges are on u,t paths, and in its [exact decomposition](exact_line.md#parallel-parts-and-the-unused-branch) the top node is parallel. Every site v other than u,t lies internally on one alternative. Reach it directly, or traverse another entire alternative and reverse the suffix to v. The lengths differ by twice the positive remaining distance to t. Thus t is the **unique** site other than u with a constant root menu. Step 1 forbids any other continuing site.

Keep all direct and successful decorations based at \(B-\{u,t\}\). Every prescribed pair is clean by the bounded-connector tests and test 2, since every rigid interior occurrence has a positive root change. This is true even at higher-degree sites and with multiple choices at one site. The number of possible tests need not be bounded, because the argument selects just one failure per record. At all internal bivalents these decorations exist by the full-star condition. Consequently the clean exact theorem applies. No W of either lead, including an R treated as a one-lead pole, can occur there. Every internal branching site is a pole of some parallel part and cannot carry a contact. An internal bivalent cannot have two direct contacts either. Their successful joint fold would be an ordinary zero-lead pole by the degree test, again forbidden there. Thus every internal bivalent has exactly one D or two-lead V, with the uniform price bound of the clean theorem.

At t any single additional direct contact, R or W would also fold successfully with the retained interior. For a W at t the only remaining possible opening is against a changing internal rigid end, excluded by test 2. All other pairs are direct or adjustable. The interior already supplies at least four incidences at the common apex by the two alternatives. The added decoration therefore repairs t, leaving at most u bivalent, impossible. Hence there is no such decoration at t.

If B were terminal, t would have no further failed child. It has degree exactly two in B by the parallel-pole comparison. Its undamaged logical host star off u requires a further contact, just excluded. Every terminal failure is thus a bridge, and every surviving nonbridge has the structure stated at the start.

A [separate geometry check and metric control](all_t_checks.md) includes a direct obstruction to using only the global module for both jobs. This is a conditional reduction under the inputs above. In particular it requires the **global** price choice only for the very-different-scale test and for the logarithmic cap on the pooled sections. Using a global W in the transition-scale overlay without verifying its two access placements and target separation would leave a gap. The existence of arbitrarily large trees after the reduction remains a separate question.
