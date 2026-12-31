# A short crossing supply at distinct intermediate heights

31 December 2026 UTC. This removes the assumption of a pre-existing list of short crossings from [shared height localization](shared_height_local.md). It uses [one-arm pressure](x_only_pressure.md) for the cuts which initially see only their own rail. No maximum degree bound is made.

## 1. Statement

Take a minimum-total three-fan in the ordinary setting strictly below N. Use [the hypotheses and scales](fan_distant_truncation.md#1-data)
\[
 \begin{gathered}
   n\to\infty,\quad 0<\epsilon<1/4,\quad L\le n^{2-\epsilon},
       \quad\log(2+B)=n^{o(1)},\quad |C|=o(n),\\
   w\log^3(2n)\log(2+nLB)=o(n),\\
   T_0=\lceil n^{1-\epsilon/8}\rceil,\quad
   H=\lceil\max(n^{1-\epsilon/32},w)\rceil,\quad
   R_*=H\log^2(2H),\quad T=\lceil H\log^3(2n)\rceil .
 \end{gathered}
\]
In particular \(R_*=o(T)\), \(T=o(n)\), and \(n/T\) divided by \(\log(2+nLB)\) tends to infinity. Here G is R without the marker e, L is a bound on all simple logical paths in G, B bounds true slot maxima, w bounds the physical terminal interval width, C contains e and the arms X,Y,Z meet only at v off C.

On X take n ordinary sites of different integer heights f, with f 1-Lipschitz on G and the selected heights at least \(cn\) away from those of C and v. Assume a cut S of \(O(T_0)\) sites **off** C and the arms with these properties. For each component W off the arms, C and S meeting the selected sites by edges, the number of distinct contacts including those in S is \(O(T_0)\). The selected X sites incident to each such W have heights in a range of length at most T. One may exclude \(o(n)\) selected sites before these requirements.

Then there are \(\Omega(n)\) vertex-disjoint crossings of bounded logical length from X to one common other open arm. In particular, if each arm has such a selection with its own allowed cuts, the [two-pair test](three_rail_diameter.md#2-short-crossings-on-two-different-pairs-cannot-both-have-large-rank) gives a contradiction. Indeed the three arms cannot all be incident with one pair.

By [the nonadjacent-block cuts](fan_distant_truncation.md#6-one-regime-supplying-the-contact-assumptions), these cut hypotheses hold if all arms have \(O(n^{1+\epsilon/32})\) steps and C minus e is a shortest logical route. To spell this out, cut on each arm and C minus e between each two nonadjacent blocks of length \(T_0\), using all contact incidences to those two blocks and the open graph outside the fan and C. Every such crossing has logical length \(\ge T_0\) by relative geodesicity. Its packing number is \(O(n^{1-\epsilon/2})\) by [the two-order traversal](almost_linear_rungs.md#1-statement). The \(O(n^{5\epsilon/16})\) cuts together cost \(O(n^{1-3\epsilon/16})\). Set aside v and the starts. Keep the off-fan cut sites as S. Uncut contacts on any axis of a component W are in at most two adjacent blocks. All cut contacts count in the \(O(T_0)\) bound, but need not be assigned, so their positions do not affect the height span of the assigned sites.


## 2. Getting a local test at each site

A direct edge at one of the selected sites to another open arm is already a crossing of logical length one. A linear list gives the required matching by taking a common second arm and selected heights separated by more than two. A direct edge to C or v is impossible by height. A chord of X contradicts relative geodesicity. Each site of S is adjacent to at most three sites of X, since they can be no more than two X steps apart. Thus outside \(o(n)\) losses, unless already done, each selected site x has an extra edge to an open W, by minimum degree.

Assign x to one such W. Use the graph \(B_W\) on W and its contacts with all incidence slots and no edges between contacts. As in [the one-arm comparison](x_only_pressure.md#1-setup), put
\[
                         g=\operatorname{dist}_{B_W\cup X}(x,\cdot)
\]
for this assignment. Clip at g-distance T. Keep W and all contact incidences to retained contacts, the S sites therein as damaged internal vertices, all other retained contacts as terminals A. This is \(W^+\) in the local comparison. **Do not** add X edges to this comparison for the definition of a proper passage. The auxiliary X edges were only used for the height, and will be used again in specific physical tails. Every retained site measured within distance T has actual f-height within T of \(f(x)\). Thus A meets neither C nor v. Write p for the physical proper maximum between different A contacts, putting \(p=0\) at a singleton.

Discard assignments within \(2T\) X steps of a rail slot above w, a loss of \(O(T)=o(n)\), using [the independent list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) on X and a spare arm. The rest of X, split at those slots and with arbitrary fixed prices, has total uplift \(O(w)\). For future use note that varying the assignment in one W is harmless until we start using disjoint tests.

## 3. No large clipped prices

We can discard \(o(n)\) assignments and suppose \(p<8R_*\) throughout. Suppose a linear list violates this and fix its set of participating axes.

For two or three axes apply [the distant mixed test](mixed_distant_pressure.md) with the height g. A long mixed passage can still start near the center even without any initial short crossing. If every retained contact on another axis has g-height greater than \(T/4\), a proper passage from x to any of them has physical cost at least \(T/4\) by the height inequality. Otherwise take one such y with \(g(y)\le T/4\). Reach a longest proper passage from x by first hit and use the longer half. If the two resulting ends are on one axis, repeat this operation from y. When that axis is X this gives a mixed passage of length at least \(p/4\) incident with y. The other possibility already gave a mixed passage at x. Thus the chosen starting height is at most \(T/4\) and every omitted contact is beyond T. The proof of [the large-price test](fan_distant_truncation.md#3-mixed-pressure-and-an-interval-in-each-comparison) now gives \(\Omega(H)\) values in a translated H-window of \(4(K-K)\) for the ordinary mode union K, for arbitrary fixed translations per mode, and a separate reserve option.

The ordered placement there is unchanged with the following detail. At least \(\Omega(n/T)\) assignments have disjoint closed f-intervals of radius \(3T\), using the height condition per W to ensure different components. To form the [dual intervals](fan_height_dual.md#2-the-dual-intervals), include not just the A sites but also any X sites on chosen shortest g-accesses to A. All these sites still have f-heights within T of the center. Each access splits into true off-fan pieces between contacts and individual X edges. The former have dual gaps at most their lengths, and a forward or backward X step bridges gap one. The enlarged dual union of each assignment is therefore connected. The unions have overlap depth at most three by their f separation on each rail. As before a fixed fraction have disjoint unions, hence ordered disjoint hulls, with no shared restored S sites. The A passages for the actual guards are available through the connected open W, regardless of whether the auxiliary shorter access used any X edges. Thus [the guarded high-frequency argument](fan_distant_truncation.md#5-guarded-interpolation) applies verbatim.


For A on X only, use [one-arm pressure](x_only_pressure.md) with the same g. Each X hull lies within logical distance T of its assigned site by relative geodesicity. Select at least \(\Omega(n/T)\) assignments with disjoint closed f-intervals of radius \(3T\) as above. Their X hulls are disjoint because their centers have X gaps exceeding \(6T\). Their open supports are disjoint, including the restored S sites. Keep a separate box for its run and use the X-only price choices in all the others, on X with Y held. The [high-frequency bound](high_frequency_reserve.md#1-statement) with signed order four gives width
\[
                   \gtrsim H\sqrt{(n/T)/\log(2+nLB)}
                           =\omega(H)
\]
on a bounded step. The run fills that step, contradicting w. This finishes the large-price exclusion in every case.

## 4. What remains after clipping

Use [shared height localization §§2–5](shared_height_local.md#2-every-fan-contact-is-retained) in the following detail. The height g is 1-Lipschitz throughout \(B_W\). Every true path from x in that graph gives an upper bound on g at its last site. A g-ball also lies within the same f-radius from the center, since f is 1-Lipschitz on the additional X edges. These are the only distance properties needed now.

Let J be the core on the retained contacts in \(W^+\), taking \(J=\{x\}\) at a singleton. Then every core site has g-height at most p. If some original fan contact was omitted, it can only be reached in a part attached to J at one joint. Restoring all omitted labels incident to that part and taking the two exterior approaches exactly as in [§2 there](shared_height_local.md#2-every-fan-contact-is-retained) gives the same thinness contradiction. Indeed the lost labels are above T while the joint has height at most p. The geodesic in the restored part off the prescribed approaches crosses height \(T/2\). The only possible damage other than the exterior is at \(O(T_0)\) contacts or restored S sites. At a singleton the joint is x and the prefix to it is trivial. Hence A contains **every** original fan contact of W.

If a linear number of assignments have a second axis, the argument of [shared height localization §§3–7](shared_height_local.md#3-a-disjoint-list-with-large-total-price) gives a linear number with bounded p. Indeed its reduction for uniformly diverging p uses exactly \(p<8R_*\), the full restoration just proved, and the two distance properties above. Its proper core is connected off the terminals, so admitting a short initial crossing is unnecessary after this point. On the bounded-p list every assignment to a second axis gives a bounded proper crossing through the original W. Taking a common second arm and start heights separated by more than twice this bound gives the desired vertex-disjoint family. An internal site common to two paths would violate that separation by the ambient f inequality.

Suppose then that the one-axis case has a linear number of assignments. Pass to those. The next sections show this is impossible. They address the cases \(p=0\), bounded p and growing p on this list.


## 5. Singleton or damaged cores

At a singleton the original W meets only the assigned x and sites of S. There is at most one such assignment per W. Make the individual comparison merging its S contacts but keeping x. At a failure by duplication or new dyadic take the resulting power-priced passage between different S sites, possibly via x. These witnesses are private off S by distinct x, distinct open W and the choice of one per failure. At any one power the projection is simple by doubling and dyadic-free by lifting, so the number of failures is \(O(|S|\log(2+LB))=o(n)\). At success there are exactly two S labels with one incidence each and at most two incidences at x by [the one-joint argument](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons).

Choose one label h per such W and measure the logical distance r from x to h in the actual comparison deleting the other S label with its single slot. It is \(o(H)\) by [the exterior linkage test](mixed_distant_pressure.md#2-the-ordinary-terminal-test-from-a-hanging-part), since x has its two outside X neighbors and each S label has at least two outside neighbors. For any fixed K only \(O_K(|S|)\) assignments have \(r\le K\): two such paths to the same label give a proper X return of length at most \(2K\), so their distinct starts are within \(2K\) on X by minimum fan length. Discard these for K increasing slowly. At most \(|S|\) first occurrences are lost when every remaining assignment must have a second one at h with no larger r.

If linearly many remain, pair each with one of its earlier witnesses. In decreasing r order take disjoint X intervals of radius \(4r\) about their assigned sites. The summed winning radii are \(\Omega(n)\) by distinct starts. The actual paired returns fit in their intervals and their open supports do not touch: even an intersection at another occurrence of h would give a proper X return between the winning starts of logical length at most \(2r+2r'\), contrary to their spacing. An anchor cannot be shared because its X site lies within each using interval. Vary the comparison at the winning start and hold its anchor fixed. These genuine independent choices still meet only at h within that return. They supply the one-joint menus of maximum at least r with uniform density and a unit pair by [the one-joint count](width_distance_power.md#4-both-real-exit-choices). Thus the list bound gives \(\sum\min(w,r)=O(w)\), impossible since \(\max r=o(n)\). This proves that singletons cost \(o(n)\).


For the other one-axis cases take one assignment per used W. Choose disjoint f-windows of radius \(10p_i\) in decreasing \(p_i\), as in [shared localization §3](shared_height_local.md#3-a-disjoint-list-with-large-total-price). All original assignments in W are within \(p_i\) in height by full restoration, so the winners have
\[
                       \sum_i p_i=\Omega(n),\qquad
                       \max_i p_i=o(n/\log n).                 \tag{2}
\]
Their actual core supports are disjoint, and so are their X hulls. Any X site in a hull differs in X coordinate from the center by at most \(p_i\). Every core site has a route of that logical length or less to the center, off the fan except for the allowed ends.

For each \(J_i\) write \(z_i\) for its number of damaged open sites. By [the two-label reduction and repeated cut test](shared_height_local.md#4-reducing-the-damaged-joints-to-two-label-comparisons),
\[
                         \sum_i\min(z_i,p_i)=o(n).
\]
These arguments never require a second active rail, as all the relevant actual returns use two X starts and a common off-fan S site. The comparison gives the same two labels even in the one-axis core, since an unmarked joint still has two neighbors on a proper through path. For bounded \(p_i\) there is a minor extra detail. In the last step, after retaining radii \(r>4p_i\), those with \(r\le K\) for fixed K cost \(O_K(|S|)\). They are at different joints of any one box for different labels, and across boxes two prefixes and their short turns to the same label bound the X gaps by \(5K/2\). Hence r may again be taken uniformly divergent before the list estimate. The losses are charged at individual joints and do not require a bound on all incidences at a joint.

It follows that we retain (2) with \(z_i=o(p_i)\) uniformly, in particular \(z_i=0\) in the bounded case. We may also assume the X hulls have uplift \(o(p_i)\), by discarding any exceptional slots and using their summed ordinary uplift \(O(w)=o(n)\).


## 6. The signed X menus

For each retained box use the union of its core with its fixed lifted X hull. Write \(m_i\) for the greatest actual price between the two extreme X contacts in this graph. Every proper A passage giving \(p_i\) extends by the two outer X portions, so \(m_i\ge p_i\).

If \(m_i/p_i\to\infty\) uniformly on a sublist retaining (2), ordinary linear counting gives \(\Omega(m_i)\) prices in each of its boxes, since there are only \(O(p_i)\) possible low sites including the X portions. Moreover every such core has a proper passage using a slot of diverging maximum. Otherwise [marked slot loss](marked_slot_loss.md) at the fixed bound would imply logical order \(O(p_i)\), contradicting the size of \(m_i\) with the X portions included. These slots yield genuine runs in the corresponding X menus. Take one box for its run. The others contradict [the independent list calculation](all_fan_resources.md#3-placement-using-both-hulls), since \(\sum_i\min(w,p_i)/w\to\infty\).

Thus we may keep (2) with \(m_i=O(p_i)\) uniformly. Either the number \(h_i\) of X contacts is \(o(p_i)\) uniformly on a further such sublist or \(h_i\gtrsim p_i\) there. In the former case keep only the two tails prescribed by the longest proper passage. Their total physical length is \(O(p_i)\), while \(h_i+z_i=o(p_i)\). The [chain estimate](geodesic_tree_rank.md#1-a-bivalent-chain-costs-one-component-independently-of-its-length) gives \(\Omega(p_i)\) distinct prices and marked slot loss gives a diverging run as before. This is impossible.

In the latter case take a tree in the open core with the X contacts appended as leaves, one incidence per leaf. If \(p_i\to\infty\), the [signed tree test](geodesic_tree_rank.md#2-signed-rank-on-a-geodesic) gives
\[
             \operatorname{diam} A_i=O(p_i),\qquad
                        |3(A_i-A_i)|\gtrsim p_i                 \tag{3}
\]
for the actual X-only menu using the tree and the X hull. For bounded \(p_i\) we have no internal damage and zero uplift after the preceding trimming. Then \(h_i\ge3\) by original 3-connectivity and the presence of sites outside the box, since an open site is present and all its core stars are intact. Of any three leaves in order at least one adjacent pair gives strictly positive gain by the pendant inequality in the tree proof. This gives (3) including positive diameter with a constant depending on the fixed price bound. Take either bounded or uniformly growing prices on a sublist retaining (2).

For any sublist retaining (2), these menus sum to a progression of width \(\Omega(n)\) and bounded positive step. Indeed (3) implies a uniform bound on the difference gcd. Retain a single common gcd on a fixed fraction of the weight and invoke [signed interpolation](signed_reserve_growth.md) with order three, using \(\max p_i=o(n/\log n)\).

If the maximum slot size among all the retained cores tends to infinity we may take a box attaining it for a separate run, costing \(o(n)\) total weight. The proper passage containing that slot extends by the X tails. Thus only the case of uniformly bounded slot maxima within these cores remains. Here marked slot loss gives \(O(p_i)\) logical sites per core.


## 7. A separate actual run for the one-axis groups

Use five ordered groups, each with weight between \(\delta n\) and \(2\delta n\), separated by gaps carrying at least \(\delta n\) of additional unused weight. Here \(\delta>0\) is sufficiently small and fixed. This is possible by (2) in X order. The bounded step needed in §6 can be fixed independently of \(\delta\), since its bound depends only on the constants in (3).

In each gap choose two centers separated from one another and from the two groups by \(\Omega_\delta(n)\) in X coordinate. For instance use several successive portions of weight at least a fixed fraction of \(\delta n\), leaving such a portion between each of these locations. Any intervening portion of that weight has logical X span \(\Omega_\delta(n)\), since its disjoint f-windows have combined length of this order and individual lengths \(o(n)\), while f is 1-Lipschitz on X.

Each such center has a real link to Y or Z with X tip within \(o(n)\) logical steps and length \(o(n)\). Indeed X is geodesic off the other arms and C by minimum fan length. Use [thinness](fan_thinness.md) there with a genuine marker route on X and one other arm, and the remaining arms and C outside X as the bounded-path exterior. A failure would give a site at distance \(\Omega(n)\) from the exterior and both ends, impossible by the numerical hypotheses. The chosen center has f-gap \(\gtrsim n\) to both ends and C, so the short path must meet another open arm. Stop at its first such meeting and start at its last X site. The intervening shift of the starting point along X is \(o(n)\) by relative geodesicity.

These links have mutually disjoint interiors, also disjoint from the selected group cores. A meeting outside X would give an X return of length \(o(n)\) between X sites separated by \(\Omega_\delta(n)\), using the short core approaches of §5 when necessary. A final site on another arm may repeat but only one link will be needed.

Now use the framework construction of [shared height localization §7](shared_height_local.md#7-bounded-interior-slots-and-a-reserve-outside-the-chosen-supports), including these links as well as the chosen cores and the arms and C. Mark C, v, the link sites and the core sites, \(o(n)+O(\delta n)\) in total. At a fixed cutoff giving the required number of consecutive prices, marked slot loss gives a reserve provided \(\delta\) is small enough. Use the bare topology of [the one-arm reserve](fan_reserve.md#3-routes). In detail, the reserve can be taken as an arm slot or a passage between framework sites with one end unmarked on an arm. Extend its other end if necessary to an arm through a single core or link. That extension cannot arrive at the first end since all the contact sites of the core or link were marked. Only one selected core or link can be met internally. Drop the affected group if any and any groups meeting the two reserve ends. Between two of the remaining groups pick an available link, naming the other arm reached by this one link Y in the reserve layouts. Those layouts preserve one entire group and the chosen run. No second link is needed on the route.

The independent run fills the bounded step of that group, giving width \(\Omega(n)\), impossible. This excludes the one-axis case and proves the statement.
