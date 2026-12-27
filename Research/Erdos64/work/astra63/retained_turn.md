# Two entry turns retaining a linear part of a prescribed optimum

This is a strengthening for sufficiently large three-socket blocks under the fixed true-slot hypotheses. It uses the written weighted stationary-line and folded packing proofs. The order-combinatorics part is finite.

## Result

Let B be the 2-connected logical part of a successful terminal block, with three distinct boundary sites and a completion by one fresh site r adjacent to those three, one incident edge of r virtual. Work in the actual physical expansion of B only, omitting r and its incident slots. Use the fixed true-slot data \(J,\delta\) and the full-body comparison below N as in [binary transits](binary_transits.md). Prescribe any two of the three boundary sites as s,t. Let M be the maximum ordinary physical price of a simple s,t traversal in this expansion.

Fix a positive interval fraction \(\xi\) and a finite lower requirement R on the coalesced maximum of a child. For all sufficiently large B there is \(\eta>0\), uniform at the fixed parameters and R, with this property. There are at least \(\eta M\) **alternative placements**, each using two distinct children at a common actual label pair. Their closed logical blocks avoid the three parent sites. Their coalesced maxima exceed R and their coalesced spectra have no interval of excess \(\xi\) times their maximum or more. In each placement there is a simple s,t traversal, with a free turn inside each of the two child blocks. Both turns join the child's entry to an inward exit site, one via each of the two labels. Write \(L_i,L_j\) for their full ordinary physical turn spectra. There is a fixed connector price a with
\[
  a+L_i+L_j\subseteq L_B(s,t),\qquad
  \eta M\le a,\qquad a+\max L_i+\max L_j\le M .
\]
Indeed the routing retains at least \(\eta M\) **logical edges** of a common path, so the lower bound still holds when actual slot choices in its exterior are changed. The choices inside the two child blocks are arbitrary and simultaneous.

No child used as a free block or an auxiliary record in one placement is needed as a record in another. The placements still use overlapping parts of the same reference path and can share labels. There is no assertion that the different placements can be used together. The chosen children can depend on the prescribed pair s,t. Only the two turns *in a single placement* are independent. The lower bound concerns the realized whole transit and even its exterior. It is not a lower bound of order M on the sum of the two free menu widths.

## A path carrying enough original sites

Let \(\ell\) be the maximum logical s,t length in B. For any simple logical s,t path Q,
\[
                   \sum_{e\in Q}p_e\le 3L\ell ,
\]
where \(p_e\) is the real slot maximum and L is the mean circuit bound. Here one cannot directly replace \(\ell\) by the order of any one selected path in a general longest-path estimate.

For the proof use the components outside Q with their contacts to Q, and also its chords. Every Q edge is covered by the span of the extreme contacts of some such piece because it is not a bridge. In an inclusion-minimal interval cover, no interval contains another and no three share a vertex, since the outer two would cover every edge of the middle one. Alternate two colors in left-end order. Each piece supplies one passage between its extreme contacts. For a fixed color, simultaneously replace the closed spans by the chosen passages. Their total length is at most \(\ell\), as they belong to one simple **s,t** path. The union of Q and both colors has at most \(3\ell\) edges and all Q edges are nonbridges there. Uniform even-set averaging proves the estimate. In particular \(M\le3L\ell\).

Give one favored end of each logical edge the incidence bonus \(c=\lceil6L\rceil\) as in [packing interval](packing_interval.md), so a whole slot transit of ordinary length p weighs \(p+c\). Write \(K=1+c\). Choose a weight-maximal s,t path P, always taking complete slot maxima. Its physical order is m and its number of logical steps is d. Comparing with a logical path of \(\ell\) steps gives
\[
       3L\ell+cd\ \ge\ (1+c)\ell,\qquad
       d\ge\ell/2,\qquad M\le6Ld,\qquad d+1\le m\le M+1.
\]
Growth of B forces \(\ell\to\infty\). Otherwise its circumference is bounded by \(2\ell\) using two links to a longest cycle. The folded completion then has bounded maximum by the cycle-price estimate in [binary transits](binary_transits.md), hence bounded order by the depth-first bound.

## Why the fixed-end folded argument applies

This uses a hybrid of the two documented applications. The path is fixed-end as in [folded rank cut](folded_rank_cut.md). The objective is weighted as in [packing interval](packing_interval.md). The following checks avoid assuming that the path is globally longest over free endpoints.

* Use the 3-connected logical completion for connectivity only. The omitted sites and edges consist of r with its incident edges. Mark all three boundary sites in the initial cut. This is constant damage. Every incidence of every other logical site is present, and the mean circuit and true-slot bounds use only actual slots. The original physical order comparison is available in the previously completed body. No path through r is paid as a physical input to this argument.
* The displayed estimates give the anchor proportion. Every true ear has ordinary price at most K times its physical span, since its replacement preserves s,t. A traversal with nonlogical local replacement endpoints still restores to a path with logical outer ends. The clipping, weighted local optimality, physical localization and 3-fan test are therefore those of the weighted transfer. A fan in the logical completion is stopped at the first exit before encountering any absent incidence. The weighted stationary-line result supplies the structural contradiction exactly as before.
* There is one real path. The positive-part charge on private on-path ears is immediate from the path plus even-set argument. No estimate on the maximum order of an arbitrary disjoint path off P is needed. At off-path points discard singleton targets once. Two arms to the same target give an ear, so each remaining price is at most \(Km\). At carriers receiving at least three arrivals every pair gives an ear with price at least half the larger size. Hence each size is at most \(2Km\) and all the bounded-support turn prices are \(O(m)\). All other used main scales come from ears. Thus the bin budget \(O(m/D)\) is valid throughout, after the constant refinement for K.
* The large bins in the outside-bin ladder count require \(m=\Omega_K(kD)\) for k retained rungs at scale D. Here use the middle-target argument of [r1](r1.md) and [two path targets](two_path_targets.md), not replacement by an unrelated weave. That argument retains the old prefix and suffix in each ordering and uses \(\Omega(kD)\) ordinary rung edges. Weight maximality gives the required estimate. All reversals and the six-port switch retain s,t. The pressure and dispersion computations are in ordinary edges, and the disjoint small hull replacements cost only K times their spans. The label projection and active-arm median arguments use real path coordinates. The remaining rank, spacing and marked-law steps use no optimum over other endpoint pairs.
* In the prescribed-pair multiplicity argument at the start of [folded density](folded_density.md), \(F+M_i\le Km\) for each record, using the access and either actual exit as an ear. The exit-slot cap follows from the child's own successful completion by closing between its two inward sites through the fresh r. In particular the removal and orientation count for small pair classes goes through at these scales. There is no use here of \(h=t_{\rm packing}+1\) or of the later passage from path order to whole skeleton order.

Consequently on a subsequence of any growing family, there are at least \(\alpha m\) private records for some fixed \(\alpha>0\), with distinct source sites on P, both labels on P, and entry approaches internally off P. Their closed blocks meet P only possibly at their own entries. Those entries then equal their own sources. The folded maxima tend uniformly to infinity. Keep only groups with at least six records per actual label pair by the path-scale multiplicity argument. Discard any record whose closed block meets one of the three parent boundary sites. At most three records are lost and the remaining groups have at least two members. Reduce \(\alpha\) by a fixed factor as necessary. The labels can still equal the parent boundary sites, including either end of P.

## A finite ordered-path construction

Parameterize P by its logical edge indices \(0,\ldots,d\). Each record has a source a and ordered labels \(y<z\). A source-to-label arm uses the private access to the entry, a free child turn from there to the corresponding inward contact, and the actual exit slot. It avoids the other label and meets P only at its two specified sites. All such arms in different records are disjoint except for shared labels. A source can itself be the child's entry. Each record will be used at most once per routing.

In each child choose a preferred label that realizes its folded maximum, breaking a tie arbitrarily. Within an actual label pair choose two sources preferring the same label. We can ensure a linear stock of records in groups with at least two such members. Indeed the total number of distinct actual label pairs is \(o(m)\). For every fixed j, records in pair classes of multiplicity below j, even at their own scale, are \(o(m)\) by the preceding thinning estimate. The number of remaining pairs is at most \(m/j\). Let j grow after taking the limsup. Thus requiring the same preferred label, or dropping a bounded number per actual pair, incurs no serious loss. One may also first keep a most frequent class in any partition with a bounded number of classes. Within each actual pair keep a majority preference, and group by actual pair with no scale index. Decrease the density constant \(\alpha>0\) accordingly.

Take \(\lambda>0\) so small that \(500\lambda d\) is at most the current number of records, with \(\lambda<1/500\). Keep sources in \([4\lambda d,d-4\lambda d]\), and remove groups now having only a single member. The loss is at most \(16\lambda d+4\), since such a singleton originally had a partner outside the interval. For large d more than \(400\lambda d\) sources remain.

Try to retain \(\lambda d\) logical P edges on a route using two free turns from one group, one via each label. For two sources \(a<b\) of a group with labels \(y<z\), the following are direct.

1. If \(y<z<a<b\), take the prefix to y, use the first arm to a, reverse P to z, use the second arm to b and keep the suffix. The suffix alone suffices. Use reflection for \(a<b<y<z\).
2. Otherwise the two intervals with end pairs \(\{a,y\}\) and \(\{b,z\}\) are disjoint. Replace both by the indicated arms. When one or both labels are between the two sources, the full prefix to a or suffix from b is retained, giving the target.
3. In the remaining order \(y<a<b<z\), the second rule retains \(y+(b-a)+(d-z)\) edges.

If none of these achieves the target, each group lies in a source interval of diameter less than \(\lambda d\), with its left label below \(\lambda d\) and its right label above \(d-\lambda d\). Select seventeen groups whose source intervals in order are separated by gaps of at least \(\lambda d\). This is possible by taking the group with leftmost remaining source, then skipping groups whose first source is within \(3\lambda d\) of that one. Each step removes at most \(4\lambda d+1\) possible source positions. Use \(a_i<b_i\) in each such group. The label pairs \((y_i,z_i)\) are distinct because groups were defined by the actual pair.

One of the two label coordinates has at least five distinct values. Reverse the entire physical line and reindex the groups if necessary so this is the right coordinate. Among five distinct values in source order some triple \(i<j<l\) has strictly increasing or strictly decreasing \(z_i,z_j,z_l\). Otherwise the pair of lengths of the longest increasing and decreasing subsequences ending at a site takes only four possibilities, whereas these five pairs must be different.

Use group j for the two free turns, with one auxiliary arm from each of i and l. Below \(\leadsto\) denotes the P segment in the indicated direction, and straight arrows are arms. For increasing z use
\[
  0\leadsto y_j\longrightarrow a_j\leadsto a_i\longrightarrow z_i
      \leadsto z_j\longrightarrow b_j\leadsto a_l\longrightarrow z_l\leadsto d .
\]
For decreasing z use
\[
  0\leadsto y_j\longrightarrow b_j\leadsto a_l\longrightarrow z_l
       \leadsto z_j\longrightarrow a_j\leadsto a_i\longrightarrow z_i\leadsto d .
\]
The five retained pieces are disjoint in either ordering. From left to right on the original P they are the prefix ending at \(y_j\), the two separated intervals \([a_i,a_j]\) and \([b_j,a_l]\), the interval from the least right label to the middle one, and the suffix starting at the largest. The two central intervals individually suffice for the length requirement. A used label may equal the appropriate global endpoint and give a trivial outer segment. Equalities among unused labels have no effect. All fixed and variable choices lift with private slot interiors. In each case the designated children use different labels and both use entry turns. Each unused third socket lies outside all connectors of that route.

One can repeat the construction while at least half the original stock remains, using \(\lambda\le\alpha/1200\). Count the central trimming only locally in each repetition. Permanently discard just the at most four records used by a route and any singleton groups created by that discard, losing at most eight records per repetition. This proves a linear supply of alternatives with distinct record sets. The retained logical step count is at least \(\lambda d\ge\lambda M/(6L)\). The true exterior price is at least that large for every choice of its slot transits.

For each fixed R the uniform statement follows by contradiction. If either the best common fraction of M for the connector or the simultaneous number of alternative placements measured in units of M could not have a joint positive lower bound, take growing parents failing the statement at \(\eta=1/i\). The preceding extraction on a subsequence gives both lower bounds by one fixed positive constant and all child coalesced maxima eventually above R. This is impossible.

## Preference and partial scale comparison

At least one of the two children uses its preferred exit. If its entry-to-inward-contact maximum is m' and its folded maximum is \(M_i\), the exit costs at most \(L(c_i+2)\) by the child's own completed circuit, where \(c_i\) is its logical circumference. Since \(m'\ge c_i/2\) and \(c_i\ge4\), this yields \(m'\ge M_i/(1+3L)\).

For every fixed \(\epsilon>0\) one can additionally require the two child folded maxima to agree within a factor \(M^\epsilon\). The same comparison can be imposed simultaneously on the two values \(1+F_i\) for access maxima, on the two circumferences, and separately on their corresponding left and right turn maxima. Indeed each price including access is at most \(K m\) by the fixed-end ear test, and \(m\le M+1\). All these positive quantities lie in \([1,O_K(M)]\). Partition each into ranges \([M^{j\epsilon},M^{(j+1)\epsilon})\) and keep one most populous box before grouping by actual labels. The number of boxes is bounded at fixed \(\epsilon\) so the previous proof works with new constants. Reversing P swaps the two turn coordinates everywhere. One may include the sum of access maximum and folded maximum as another coordinate.

This argument gives no factor two when retaining a fixed positive part of P. A single actual pair could occur at many different dyadic scales with each scale occupying only a short source interval. For the finite seventeen-group step one must count **distinct actual label pairs**, not distinct pairs of labels and scales.

## Iteration and its limitation

At a node requesting a particular pair, an arbitrary lower-level construction for its two prescribed entry turns can be substituted. The exterior lower bound at that node is retained simultaneously, since the substitutions are wholly inside the two free blocks. For a fixed depth choose the lower thresholds from the bottom upward. To keep the original leaf bound independent of height, use the [two child routes](two_child_routes.md) and [folded density](folded_density.md) bounded-leaf construction at the last split. Use the present long construction at higher splits, requiring folded maxima sufficient for the next fixed threshold. Use the original outer bounded containment step to obtain positive density on the n scale. The connections are then comparable to their own prescribed optima at every such higher split, with constants fixed at the respective demands. The two siblings need not be the same for the three hypothetical parent requests. Select each actual placement only after its requested pair has been determined.

No positive lower bound for \(\inf_R\eta_R\) follows by this argument. Nor is there a comparison of the two individual child maxima with the parent maximum from below. The statement about many alternatives does not sum their physical sizes because they may share line portions and labels. The argument assumes fixed real-slot constants and the same growing-order licenses as the folded result.


## Fixed dyadic agreement with a logarithmic loss

One can retain a fixed factor-two comparison of \(F_i+M_i\) by replacing the linear retained-length lower bound with \(\Omega(M/\log(2M))\). First drop classes of bounded multiplicity at each dyadic scale using the path-scale estimate. Keep a majority preference in each such class, starting from multiplicity at least six. In each greedy step take the most populous dyadic cohort among the remaining records. There are \(O(\log(2M))\) cohorts since \(F_i+M_i\le Km\). As long as the whole stock is linear the chosen cohort has at least a fixed multiple of \(M/\log(2M)\) members. Apply the ordered argument just to that cohort, with \(\lambda\) a small constant divided by \(\log(2M)\). This time its actual pairs *are* distinct between groups since the scale is fixed. As \(\lambda d\to\infty\), every rounding and group-selection step remains valid. Permanently discard only the used records and stranded singletons of that cohort. This gives linearly many alternative placements. It does not restore a fixed positive fraction in the connector-length lower bound.

## Local controls

Run `python -B check_retained_turn.py`. The test checks the direct orderings on a finite line, all strictly monotone triples in the indicated separated five-group layouts including reflected and repeated-label cases, the five-value monotonicity implication, and both independent choices of each of two free triangles. Its output in [check retained turn receipt](check_retained_turn.txt) records 143,260 tested arrangements, including 16,200 of each strict ordering and 573,040 independent substitutions. These are finite ordering controls, not tests of the extraction assumptions.
