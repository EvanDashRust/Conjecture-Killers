# Fast approaches to a large failed group

Use the growing fixed true-slot setting, including the full hypotheses for [all t gate](all_t_gate.md), [exact transition runs](exact_transition_runs.md), [exact cluster closure](exact_cluster_closure.md) and the two tripod exclusions. This is a relative form of the failure estimate for use with the rank choice in [priority separator](priority_separator.md). Write P for the physical fixed-end longest path, A for its logical sites, m for its physical order and C for a sparse logical cut containing the omission ends. A record has a logical source \(a\in A-C\), a simple approach in the return core to a joint x meeting A only at a, and the hanging components of that joint. Use disjoint approaches and distinct joints. All open supports are private outside C. The **logical** approach length s is unrestricted. Trivial access is allowed.

At x root each hanging component with x restored, keeping all its original slots to C. Failed blocks and terminal failed blocks have the meanings in [all t gate](all_t_gate.md). Write T for the union of **all** failed blocks at x together with x. Put \(q=|V(T)|-1\), in logical sites. Every nonempty failed part has a terminal failed block and a power opening between two different actual labels there, allowing price two. Choose any one such opening and write \(Q_0\) for its price. The choice may be fixed before the linkage is found.

For \(q>0\) call the joint exceptional if \(q>q_0\) or the following conclusions fail. All failed blocks are bare. Terminal failed blocks are bridges with the W and rigid D or R opening of [failed depth projection](failed_depth_projection.md). Every failed nonbridge is a bounded clean exact transition with all its failed children at the unique continuing site, as in [all t gate](all_t_gate.md). The constant \(q_0\) and all bounds in these properties will be fixed solely from the high-maximum argument below.

There are such a fixed \(q_0\) and a nondecreasing integer function \(\Phi(q)\to\infty\), depending only on the fixed data and earlier bounds, such that with
\[
              w=\max\{\log_2 Q_0,\Phi(q)\}
\]
the records satisfying
\[
             x\ \text{exceptional},\qquad w\longrightarrow\infty
             \ \text{uniformly},\qquad s\le w^3                 \tag{1}
\]
number \(o(m)\). The conclusion applies to every sequence of such selections. It gives no uniform bound on the failed order after an arbitrary long approach.

There is a separate, unweighted conclusion for these same joints with arbitrary s, also when \(q=0\). Except at \(o(m)\) linked joints, each site of T, **including x**, carries at most two individually successful children not included in T, and at most two direct contacts. Indeed select any violating site per record and approach it through T. At most one W with unit changes to both prescribed labels is possible by the offset comparison and [true slot mixed entry](true_slot_mixed_entry.md). At most one R is possible because two such rigid arms at x or at the same site have total cost four, excluded by the fixed-price test. These are all individually successful types by [failed depth projection](failed_depth_projection.md). Three direct slots are excluded by the bounded-pair test and the common-site comparison of [true slot contacts](true_slot_contacts.md). The pattern in the mixed test is the single site in question, reached via any simple access. If the site is x on P itself use [true slot patterns](true_slot_patterns.md) with the singleton instead. No bound for the number of failed children is used in this argument.

## Two tree scales

Assume a contrary positive family in (1). By [exact cluster closure](exact_cluster_closure.md) one can take \(s\to\infty\) uniformly, since bounded-access failures are negligible. Thus x is off P, including when several failed components are incident there. By [true slot gate](true_slot_gate.md) all approaches and failed edges are bare outside negligible losses. In particular s is also the actual stem price. Write
\[
         R=\max_{B\subset T}(a_B+c_B),\qquad
         Q=\max(2,\ \text{all successful exit maxima based in }T-x).
\]
Here the maximum over B is over failed blocks, \(c_B\) counts a bridge as one, and \(a_B\) is s plus the sum of the ancestor turn maxima. These are the scales called P and Q in [all t gate](all_t_gate.md), taken over all failed components at one joint. Successful components directly at x are unnecessary. Direct C slots do not enter Q.

As in that note any bare simple path within T costs \(O(R^2)\). Its block itinerary lies on at most two root chains, the sums of their circumferences are \(O(R)\) and the vine estimate bounds individual traversals quadratically. Adding the complete open successful children at \(T-x\), excluding all C contacts and their slots, gives a connected section with simple logical path length at most
\[
                         C_1(1+R^2+Q^2).                       \tag{2}
\]
Only end portions can use those children. Every section site other than x has its full logical star when the C slots are counted. The constant \(C_1\) is fixed by the preceding geometry.

Also, outside \(o(m)\) records,
\[
                           Q_0=O(1+R^2+Q^2).                   \tag{3}
\]
The opening projects to a simple logical path with at most two additional exit slots and middle in this section. Its distinct endpoints lie in C. One opening per record gives private interiors. The records for which the price exceeds \(L_0\) times the number of logical edges form a forest on C by the circuit mean, including the parallel-pair test. This proves (3) even when the final direct slot by itself has no uniform price bound.

## Moderate Q and a long failed part

Write \(\lambda=\log_2(2R)\). First assume
\[
                   \log_2(2Q)\le\lambda^4,\qquad R\ge s^{16}.
\]
Use the moderate proof of [all t gate](all_t_gate.md) on one component attaining R. Its own Q is at most this Q. Here are the changes to check with the longer prefix.

* In the test \(a_B+c_B\ge R^{1/8}\) one has \(s\le R^{1/16}=o(a_B+c_B)\). All main prices \(p'\) of that test satisfy \(p'\gtrsim a_B+c_B\). The entire stem is included in the main maximum, in the translated menus with a fixed change, and in the routes used for the actual positive-part charges. It is a bare path disjoint from the section except at x.
* The off-path, side-ladder and fixed-difference window tests there use the actual prices with a prefix up to \(O(p')\). The local W in those tests is still reached from both main ends as in the original proof. The prefix is needed from the source only. The shortfall bound applies to the full offered main menu. Removing the fixed bare prefix when passing to the x-to-base section loses \(o(p')\) from the price and nothing from its width. The actual terminal maximum there is still comparable to \(p'\), by the direct-charge bound and the bound on a surviving terminal price.
* For the final long chain choose a terminal block with \(a_B+c_B\ge R/2\) in the selected component. The last block, if any, before its final late run has onward price \(O(R^{1/4})\) as before. Removing the initial s still leaves a section maximum at least \(R/2-Z-s\), and width \(O(R^{1/4})\). In both pooling steps (2) gives the same logarithmic cap. The initial stem is never marked one site at a time in the pooled section. The only possible logical degree loss there is x in addition to the common exterior C.

Thus the two summations of [all t gate](all_t_gate.md) apply without change because the pooled growth exponent at the tested dyadic scales is \(4\cdot203=812<1000\), and \(R^{1/4}\log^{812}(2R)=o(R)\). This regime is negligible. The proof has not replaced a single record's first large turn by a paid constant access.

## Moderate Q and \(R<s^{16}\)

This is the regime for which the slowly growing part of the priority is needed. For integers \(t\ge1\) put
\[
 U_t=t^{48},\quad V_t=\left\lceil 2^{(\log_2(2U_t))^4}\right\rceil,\quad
 M_t=\left\lceil C_1(1+U_t^2+V_t^2)\right\rceil,\quad F_t=3^{M_t+2}.
\]
Define \(\Phi(q)\) to be the greatest t with \(q\ge t^2 F_t\), or zero if there is none. These are theoretical thresholds, not evaluated cutoffs.

At \(w=t\), (1) gives \(R\le U_t\), and \(Q\le V_t\). Thus (3) gives \(\log_2 Q_0=O(\log^4(2t))<t\) eventually. Hence \(q\ge t^2 F_t\).

Use the depth-first search count in [logical geodesic split](logical_geodesic_split.md), pooled over **all** sections at this t. Start a DFS at each x. Its depth is at most \(M_t\). At level k at least one, use as boundary all earlier levels in this forest and C. Distinct subtrees at that level have no edges between them, and every subtree site has full logical degree counting the boundary. The graph consisting of the retained subtrees and all their boundary incidences is logically 2-degenerate by the whole-slot comparison. Thus a boundary site has degree at most two while any subtree remains. Delete that site and every subtree seeing it. This deletes at most two subtrees and preserves full degrees at all remaining subtree sites. The size of the level is at most twice the boundary size. The number of sites through a level plus C therefore grows by a factor at most three.

There are at most m roots. We obtain at most \(F_t(m+|C|)\) sites in total, charging C just once per level, even if there are many sibling components attached to x. Each such record alone has at least \(t^2 F_t\) sites. Hence there are at most \((m+|C|)/t^2\) records at t. Summing over the uniformly diverging integer tail proves negligibility. This is the only use of the rate of increase of \(\Phi\).

## Very large Q, with one W anywhere

Suppose henceforth \(\log_2(2Q)>\lambda^4\). Use the very-large-maximum proof of [all t gate](all_t_gate.md) over the whole T. All its conclusions in this regime still hold. To see the precise extension, a tested offending block can occur in any selected component and the maximum W may lie in another.
 The bounded opening tests of that proof use the common approach with s already included in \(a_B\), with no bound on s below R. The chosen tail price after its reference is \(O(R^2)\) by the same W-tail and direct-price tests. The bound (3) suffices for the opening multiplicity, including for the bounded internal connector test. The long arm uses its own approach from a including s, through x to the maximizing W. It need not be reached from the other short tip. Inside its own record that arm may intersect the short passage. Within a matching all accesses to other records remain private. A maximizing W gives both exit maxima at least a constant times \(\sqrt Q\). Use the actual exit different from the short tip in the test. All partner gaps, runs and the very-different-scale use of [split prices](split_prices.md) at \(2^{(\log_2(2D))^{2/5}}\) still apply. Only this regime of the block gate uses a single global W. In particular it does not need the moderate pooling estimates when \(R<s^{16}\).

Consequently all failed nonbridges are bounded clean exact transitions with the unique continuing site, all terminal failures are bridges, and every leaf supplies the rigid D or R and successful W opening of [failed depth projection](failed_depth_projection.md). These structural assertions use the finite root test and full block comparisons of [all t gate](all_t_gate.md) after the preceding two opening tests. They apply to all the components together since one offending witness may be chosen per record. Use [exact transition runs](exact_transition_runs.md) to bound unary stretches by U. Let E bound the number of bare sites of each selected transition, counting both poles. The constants E and U are uniform at the fixed data.

### No high-leaf condition is needed in this regime

We detail the transfer of the cluster tests, since the W with the very large maximum can be far from every tested leaf. Use this one maximum W throughout. Write D for the dyadic floor of its main price including the chosen access from a, \(L=\log_2(2D)\). Both exit labels are on P by the unit-change test. Every bare connection used below from a to T or between T sites costs
\[
                   O(R^2)=2^{O(L^{1/4})}.                      \tag{4}
\]

Take any connected bounded bare cluster in T of the form used in [exact cluster closure](exact_cluster_closure.md), with all indicated decorations and at least one chosen terminal leaf. It can include x, since \(s\to\infty\) and each approach meets P only at a. In the statements about a bounded cluster, its bound is fixed in terms of the fixed data **before** any discards. It is not necessary to include the remote W or its path to the cluster in the partial fold.

1. **Promotion.** Use [retained labels](retained_labels.md). Direct V prices are bounded by testing against the chosen rigid leaf incidence at bounded distance. The opening price in each round is \(O(Q+1)=O(D)\), including retained internal labels. Thus every round uses only logarithmic-power multiplicity per scale, via the same conflict coloring and orientations. For a controlled label with an adjustable approach, its price p diverges since its prescribed source path includes the bare s. If \(p\ge D^{1/4}\), the final W has access of (4), so the specified-exit target count still applies at its own comparable logarithmic scale. It also excludes equality of a controlled label with either exit of the global W. In the remaining range \(p<D^{1/4}\) apply the constant-target removal and two-exit test with that global W. In the very different range \(L>\log_2^3(2p)\) the earlier proof is unchanged. Otherwise \(p\ge 2^{L^{1/3}}/2\), so (4) is negligible against p and the damaged margin again gives the large shortfall. Hence the partial fold succeeds with only rigid labels retained. Each selected leaf's d must be retained even though its chosen opening need not be very large. The opening to its **own** W remains a failure at the common apex until d is retained.

2. **Rigidity of distances.** The fixed positive path differences in [retained distances](retained_distances.md), including the reversed suffix test inside an exact nonbridge, have both prices bounded by (4) up to a fixed factor. For off-P reference extensions take the cheapest across all scales, giving the same bound.
 Use [split prices](split_prices.md) variant 1 with \(\Lambda=2^{L^{2/5}}\) in the very-different-scale form verified in [fixed gate restriction](fixed_gate_restriction.md). The short cap is \(o(\Lambda)\), and the partner gap is \(o(D/\Lambda^j)\) for each fixed j. The conclusion needed after matching is only an arbitrary fixed inverse power of L. The global W supplies every fixed required run. A source at a retained d on P can approach the global W by the rigid leg and a bare path of (4), possibly via x. This approach avoids all other labels and all other P sites. Its new long floor differs by at most a factor two. The central circumference b of that W is \(\gtrsim\sqrt D\) after a single global negligible loss. Indeed use the positive-part bound along the original approaches and short central arcs as in [all scale cleaning](all_scale_cleaning.md). The excessive leading slots are charged once, and \(D=O(R^2+b^2)\) for all others. Thus both auxiliary separations at a new on-P source are still \(\gtrsim\sqrt D\). The fine-bin count on both sides yields the same per-class arbitrary logarithmic losses. In particular no unbounded source length is treated as a change between two prices.

3. **Three on-P labels.** In [cluster labels](cluster_labels.md) take the global W as the long body. Its labels are distinct from the three chosen ones by the control and coincidence test in step 1, also if this W is outside the bounded footprint.
   For terminal-leaf labels one may take multiplicity \(O(L)\) per D. Indeed orient the chosen terminal openings separately for each of the finitely many leaf roles, before any other promotion. The tail selection per role is controlled at D because all opening prices are \(O(D)\). A W tail is impossible by step 1, even at a small leaf price. Thus each selected d is used \(O(L)\) times at D. This argument uses the orientation of the actual leaf opening irrespective of its price relative to the leaf depth. The original exponent choices of [cluster labels](cluster_labels.md) now apply. The three pair distances are bounded because the three leaves are in a bounded cluster. Only the approaches to the long W changed, as covered by step 2.

4. **Three off-P labels.** Use the bare tree of the three leaves and their routes from a. The [all scale cleaning](all_scale_cleaning.md) argument changes as follows. Permit a short witness to start with one of the owner's three source routes, followed by a path of cost at most \(L^K\) using records of scales at most D. K is any fixed exponent as large as the partition requires. Each path must be simple and miss P after a. The initial route costs at most (4), but belongs entirely to one record. Thus the two witnesses touch only \(1+2L^K\) records, including their owner. The references, chosen once by increasing actual route price before the maximal disjoint tests, cost at most \(2^{O(L^{1/4})}\) at every retained occurrence since the terminal label occurs in a record of scale at most D.

   Apply variant 1 with the same \(\Lambda\) as in step 2, for each fixed difference through \(2B\) where B bounds the tripod diameter. The constant-run ends and the disjoint-class count again have arbitrary inverse powers of L. Clearing all lower-scale records touched through support indices or labels costs only a fixed power of L per witness, exactly as in [all scale cleaning](all_scale_cleaning.md). This excludes all such witnesses simultaneously. In particular the repeated pair test still works through a second record. In [tripod partition](tripod_partition.md) the shortest-tree witness uses **one** owner route and a continuation of cost at most \(B(T'+1)\), with \(T'\) the asserted shadow diameter. Thus its local scale inequality now reads simply
   \[
                            L^K < B(T'+1).
   \]
   The partition and [tripod expander](tripod_expander.md) apply unchanged. The arm from the exterior contact of the global W to each chosen leaf has the required fixed run translated by its own bare connector. Its cost is \(O(D+R^2)=O(D)\). These longer connectors stay inside their own records, off P except at the exterior tip, and touch no other label. They do not have to be used simultaneously within one record.

In steps 2–4 no matching or reference test is required to use the far W twice. It is always either one long arm or a separate alternative within its own record. The preceding arguments give the on-path and off-path exclusions for selected terminal incidences, as well as the distance conclusions for **all** retained occurrences. In particular a retained rigid D cannot lie internally in any restored nonbridge because it has two source prices at a bounded positive difference.

### A finite tree choice without attenuation

Form the reduced tree on the forward sites of the failed blocks with root x as in [exact cluster closure](exact_cluster_closure.md), now allowing any number of first blocks at x. If there are at least nine failed leaves, take a deepest vertex with at least nine below it. Each child has at most eight. Take children until at least nine leaves have been obtained, and keep the whole descendant tree through each of those children. There are between nine and sixteen leaves.

The number of branching sites is at most fifteen. The unary bound U and the bounded transition orders give a bounded footprint. Restore its nonbridges, their internal bivalent contacts, one decoration at each unary bridge-to-bridge junction and the specified W and rigid D/R at each terminal site. Keep no extra decoration at branching sites. Apply steps 1–4. For measuring distances take one actual path through each nonbridge. As in [exact cluster closure](exact_cluster_closure.md) it suffices that none of its hidden interior incidences is retained.

Suppose d occurs at three or more failed leaves. In this last bare tree take the last common ancestor v of **all** such leaves. Each direction at v containing a d leaf has no other retained label. Indeed if an e occurrence were there, the d occurrence in this direction and a d occurrence in another direction would have different distances to it, by equal source depths. This argument works at arbitrary arity because it tests only each direction containing d. Keep v and only those whole directions, restoring their selected nonbridges and all the chosen decorations in them. The partial fold supplies a simple dyadic-free graph. The root v has at least two incidences from the chosen directions. Every other site has full degree, including d from its at least three leaves and the folded apex from their W exits. This is impossible by the one-defect comparison. Thus at least five distinct d occur. Three are on P or three off P, contradicting step 3 or step 4.

Finally a reduced tree with at most eight leaves has at most seven branching sites, counting x if it branches. Each maximal unary stretch away from x preceding a leaf or branch has at most U sites. Thus \(q_0=16E(U+2)\) suffices. The structural tests in the definition of exceptional were already obtained in the same regime. All constants were chosen from the fixed data, independently of s, of any later fractional cut, and of the length of a reference list. This proves (1).
