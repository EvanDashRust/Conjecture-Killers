# A long geodesic rail cannot be far from its return

31 December 2026 UTC. A consequence of [near-quadratic distance](distance_nearly_quadratic.md) and its activation inputs. This is a local metric assertion with actual lifts into one fixed marker route. It does not by itself bound the diameter.

## 1. Statement

Take the ordinary logical setting of [the fan test](three_rail_diameter.md) with genuine private slots in a simple dyadic-free expansion strictly below the one-defect minimum N. Use \(G=R-e\), where R is the simple 3-connected skeleton and e its marker. Let w bound the width of the longest consecutive run of **physical** terminal lengths, L the maximum length of any simple **logical** path in G, and B the maximum price in any individual slot. Use a fixed simple terminal path Q in G, with subpath X. Mark as exterior a set F disjoint from X covering the rest of Q. Require F to be the union of boundedly many logical paths disjoint from X, allowing singletons. The paths covering F need not be part of Q.

Require X to be geodesic in \(G-F\). Let d be the logical distance in G of a site h of X to
\[
                    F\cup\{\text{the two ends of X}\}.
\]
There is no sequence with, for fixed \(\epsilon>0\),
\[
 d\to\infty,\quad w=O(d),\quad
 L\le d^{2-\epsilon},\quad \log(2+B)=d^{o(1)}.                 \tag{1}
\]
No bound on the degree, on the length of Q relative to d or on the number of contacts of a single F site is needed. One may also allow the cover of F to have \(d^{o(1)}\) members.

For example, in an ordinary derivation with starting width w and maximum opened logical circumference M, at **every** opening,
\[
     \max_{h\in X}\operatorname{dist}_G(h,F\cup\partial X)
                        =O_\eta(w+M^{1/2+\eta})                 \tag{2}
\]
for every \(\eta>0\) and bounded cover size. Here \(\partial X\) denotes its two ends. Use [the unqualified path bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw) and [the slot bound](nearly_linear_prices.md) exactly as in the distance theorem. In particular each arm of a minimum-total fan of three paths or of just two paths from a simple cycle C through e to a common outside vertex lies within (2) of C and the other arms. As usual the three or two starts on C are distinct. Take Q to be the two chosen arms with the arc of C through e, omitting e. For X the tested arm, the other arms and C, apart from the ends of X, give the required cover. A shorter path avoiding these sites would shorten the fan.

## 2. A short portion and an exterior cut

Suppose (1), decreasing \(\epsilon\) below \(1/4\). Write \(n=\lfloor d/100\rfloor\) and orient X in its Q order, using logical positions starting at zero at h. Take \(P=X[0,n]\). Set \(A=V(X)\cup F\). An open ear has distinct ends in A and is internally off A. Every X-to-X open ear has length at least the X gap. On X within \(20n\) of h, distances are unchanged even in G, since reaching F alone would cost at least \(80n\). The G distance of every X site further out to h is at least \(20n\), by considering whether the route hits F.

Set \(h_0=n^{1-\epsilon/50}\). There exists a set \(S_0\) of size at most \(n^{1-2\epsilon/3}\) with this property. Each component off \(A\cup S_0\) with a neighbor on \(P-S_0\) has all its A contacts outside \(S_0\) on X in an interval of length at most \(h_0\).

Indeed cut all open ears between P and each path covering F, each of length at least \(98n\). Cut also between each small X bin meeting P and any nonadjacent bin, using bins of width about \(h_0/8\) between \(-n\) and \(2n\), and one large tail at either end. For these cuts each possible ear has length \(\gtrsim h_0\) by geodesicity off F. In each case apply vertex Menger allowing both tips in the cut, with the graph off A and only the indicated terminal incidences, including any direct links. A path between the tested terminal sets includes one open ear by splitting at A visits. At growing matching size r the [two-order traversal](almost_linear_rungs.md) yields \(L\gtrsim h_0 r^{1-o(1)}\), so all the cuts together cost
\[
      O((n/h_0)^2+n^{o(1)})(L/h_0)^{1+o(1)}
                     \le n^{1-2\epsilon/3}.
\]
Any two different A contacts of a surviving component can be connected through it. This proves the property. All extra cuts below are individual sites, never all their neighbors.

## 3. Escapes in the true metric

A linear-sized vertex-disjoint family starts at distinct sites of P, leaves A immediately and stays off A, reaching distance at least \(c n\) in G from its own start for some fixed \(c>0\). To see this we can first allow a final return to A. Such a returning escape of displacement at least \(cn\) hits \(S_0\), by §2, with the same argument for direct links. Thus these cost \(o(n)\) in a disjoint list.

If the assertion with a possible last return fails at all fixed c, use [the independent-section argument](shortest_route_escapes.md#5-logical-version-without-the-signed-test). Here is the localization needed because Q may be much longer than P. Partition P into a fixed large number k of successive disjoint intervals, nearly equal in size. Take the middle after omitting \(\lambda n\) sites at either end of each, with fixed \(0<\lambda<1/(4k)\). For one such middle H take as targets all G sites at G distance at least \(\lambda n/2\) from H.

There can be only \(o(n)\) disjoint H-to-target paths. Truncate at first target. Every A visit on such paths belongs to that X interval by the distance estimates of §2. Thus in a linear-sized family at least half would have only boundedly many A visits. Split there and take a piece changing G distance by a fixed positive fraction of n from its own start, by the triangle inequality. For this step a piece can start in the margins or at the last site of the interval, but it is still on P. This is the forbidden linear family.

Use a cut of size \(o(n)\) and restore all incidences of the open components meeting uncut H to this cut. These parts are within \(\lambda n/2+1\) of H. Include the whole X interval as well. All A sites are in the interval, and at most the cut and the two X margins need be marked for missing stars. This uses every incidence to the cut, even to a repeated boundary site. For fixed k decrease \(\lambda\) sufficiently slowly to give \(o(n)\) damage. The k subgraphs are disjoint by the X distances in §2. On each the tested ends are at distance \(\sim n/k\), and their full menu lifts by replacing its interval on Q. In fact already **one** such subgraph contradicts [distance with sparse stars](nearly_quadratic_sparse_stars.md). This proves the escape assertion.

## 4. Single distant turns and long ears

We will use a direct version of the [single-joint test](width_distance_power.md#4-both-real-exit-choices). Let a piece have exterior neighbors just u and two different labels in a cut S, one physical incidence at each of these labels and all full internal stars. Keep a private route from x on P to u, possibly trivial, missing A and S except for x. Its open support outside x and that of the piece are private to the record. Delete one label and its slot, retaining the whole open piece and the two remaining contacts. Then at most three logical sites have missing stars. If the retained label y is at distance \(\gtrsim n\) from u in G this test cannot lift to Q, by [the distance theorem](distance_nearly_quadratic.md) and (1).

* If y is on Q the test lifts by replacing the segment between x and y and fixing the approach.
* If y is off Q and available from another record, the path via y between the two starts, with the second record fixed, works. This includes an actual label in \(F-V(Q)\).

Thus in a private list we may drop at most \(|S|\) records with a uniquely occurring off-Q choice. On all others both joint-to-label distances are \(o(n)\) uniformly. More generally, with several options per record, omit the sole owner of any label not shared across records. This leaves every remaining option with its original anchor when needed. No simultaneous use of two untested distant turns is required.

Discard the original escapes hitting \(S_0\). Use only the open components of §2 with a surviving ordinary P contact. Call their X contacts outside \(S_0\) ordinary. We claim there are \(n^{1-o(1)}\) disjoint open ears through these components, with two ordinary tips and each having an interior site at G distance \(\gtrsim n\) from its first tip. Here the first tips are allowed within \(h_0\) of P, and we use this slightly larger range from now on.

If the claim fails, apply the [excursion cut](width_distance_power.md#2-the-cut-for-long-excursions) inside these open components with the ordinary contacts restored, keeping the incidences into the components only. More explicitly, divide the start range into \(O(k)\) intervals of length about \(n/k\), for fixed k. Test each pair of neighboring intervals together as terminal set, since all ordinary contacts of a component fit in such a pair. Mark an edge when one of its sites is at G distance greater than \(n/k\) from this set, using independent binary coordinates. Every nonzero terminal path contains an open ear with that displacement after splitting at its terminal visits. The cited nonzero-path theorem therefore cuts them all for \(O_k(n^{1-\delta_k})\) sites at some positive \(\delta_k\), else the claim follows by subselection. Use the test graph only with those terminal incidences, so an intermediate chain through other A sites is not needed.

Increase k sufficiently slowly so that \(S=S_0\) together with these additional cuts satisfies \(|S|\log(2+LB)=o(n)\). Every remaining ordinary ear then has G diameter \(o(n)\). In each surviving open component with an ordinary contact still available, take the core on those contacts as in [the one-joint proof §3](width_distance_power.md#3-finding-private-pieces-with-two-low-cost-omissions). It consists of the ordinary contacts and all internal sites on passages between different ones. Every core site is within \(o(n)\) of each such contact since the ordinary positions span at most \(h_0=o(n)\).

Each uncut escape therefore enters a side D off the core at a single joint u, and reaches its far site within that side. The prefix to u stays in the core. The disjoint escapes give different joints and different open sides. Each has all its outside neighbors in \(\{u\}\cup S\), at least two in S by 3-connectivity. Restore all slots at each side individually and merge the S ends as in the cited proof. Failure gives a power passage between different S labels, possibly through u. The fixed-power projection costs \(O(|S|\log(2+LB))=o(n)\) records since these passages are private off S. Success leaves exactly two S labels with one physical incidence apiece and at most two incidences at u. All sites on the open side lie on some proper u-to-either-label path after the other label is omitted by [the single-joint argument](width_distance_power.md#4-both-real-exit-choices).

Keep a linear number. The labels are at G distance \(o(n)\) from the joints by the lifting test just given, hence also from their respective starts. A label on Q is consequently on X within \(o(n)\) of its start by §2. Records using one common off-Q label have starts within \(o(n)\) of each other on X for the same reason. Each individual joint menu has a unit pair, linear excess cardinality and maximum \(\gtrsim n\) by the far site, with only three missing stars on deletion of the unused end.

Choose one label per record. Use on-Q labels directly and for off-Q labels make disjoint consecutive pairs within a label, fixing the menu of one member. At most \(|S|\) records are lost to odd counts. All detours are on intervals of X of length \(o(n)\). We can install arbitrarily many independent ones. For off-Q labels ensure that one label is used only once as follows. After selecting one pair, all other starts at that label lie within \(o(n)\) of it. Thus choosing further pairs with intervals outside a sufficiently large uniform \(o(n)\) neighborhood never reuses a label and still costs only \(o(n)\) candidates at each fixed step, by distinct starts. The on-Q case uses the same spacing. This contradicts [the list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) since \(w=O(n)\), proving the claim.

## 5. Isolation and the radial height

Keep such a list with a fixed displacement threshold \(\rho n\), \(0<\rho<1/4\). Localize the starts at a fixed loss to an X interval of length at most \(\rho n/1000\) with leftmost start p. Set
\[
                        f(u)=\operatorname{dist}_G(p,u).
\]
This one actual height is 1-Lipschitz even on all restored incidences. On the nearby X portion it is **the absolute value** of the logical coordinate relative to p. Any site of A with height at most \(3n\) is on that portion of X by §2. In particular there are just two monotone branches for such occupied labels. Every ear has an internal witness at height at least \(0.99\rho n\). All ordinary contacts in its component are below \(0.01\rho n\).

Apply [forest isolation §§1–2](far_ear_isolation.md) with ordinary tips on X, using only the indicated open components away from A and the cuts. The three-tip test uses the entire X as supporting rail and its path bound is L. With exponent \(1-\epsilon/4\), both the number lost and the new cut size are \(O(n^{1-\epsilon/2})\).

More explicitly, use the branch-site cut to leave individual components. Sites of height at least \(3\rho n/4\) in their ordinary core are tested for a third arm to unused ordinary tips. Greedily take the disjoint fans, cut their tips and omit their components and all touched ears, using the same bound. Take the maximal two-neighbor sides of the remaining core and restore all hanging parts at their open sites. This leaves the two-entrance region D containing the witness, with ordinary contacts a,b of heights less than \(3\rho n/4\). A contact of such a region is called ordinary here even when internal to the original ear, as opposed to a contact in the cut. Its only other neighbors are in S, now denoting \(S_0\) and the forest and fan cuts. The temporary excursion cut of §4 is not used. In particular
\[
                      |S|\le n^{1-\epsilon/3}.
\]
This accounts for *all* edges into F by §2. Each start x has an access to a followed by a through passage to b via the witness and an exit to the other ear tip. These open supports are private, lie off A and avoid S. Only the actual ends are allowed on X.

Continue [the distance proof §§2–3](distance_nearly_quadratic.md#2-isolated-two-entrance-regions) with n for its scale. For clarity the following are the tests that transfer.

1. Merge the S ends individually with a,b retained. Failures cost \(O(|S|\log(2+LB))\) by power projection with the full opened slots. The disjoint ears still form \(O(n^{1-\epsilon/2})\) classes of disjoint closed X intervals by cutting at any point of maximum overlap and using the two-order traversal. The price test on a class is on Q by direct substitution. Thus merged degree at most two and x-to-a accesses with nonbare maxima totaling above n are negligible as in that proof. To bound the source costs trim around the bounded number of slots above n on Q and use the list bound for the rest. We can take the remaining \(n^{1-o(1)}\) starts on one unbroken portion of physical cost \(O(n)\).

2. The whole a,b menu K in the real D with S omitted satisfies
\[
        \sup_t |4(K-K)\cap[t,t+H]|=o(H),\qquad
                      H=\lfloor n^{1-\epsilon/200}\rfloor
\]
uniformly on \(n^{1-o(1)}\) records. Indeed the entire comparison with at most \(2+|S|\) contacts marked has a slot of diverging maximum by [marked slot loss](marked_slot_loss.md) since D contains the high visit. It lies on a proper passage from a by the formal-vertex argument in the cited distance proof. The resulting run reserve reaches the other ear tip or a real S label. If that is on Q, use a jump from the median start, keeping starts on its unskipped side. If it is off Q, use an earlier anchor at the same label and keep later starts. A first occurrence per label costs only \(|S|\). This includes labels in F, classified solely by whether Q visits them. On the retained side, after discarding the \(O(h_0)\) starts near the jump ends, any positive density in the display on \(n^{1-o(1)}\) records would leave \(n^{\epsilon/2-o(1)}\) in a disjoint class for [high-frequency interpolation](high_frequency_reserve.md). Their ordinary a,b choices all lift on that edited Q. The reserve turns the resulting bounded-step progression of width \(\omega(n)\) into a contradiction.
3. Inside each remaining D take a longest actual a,b passage avoiding S subject to visiting the witness. Its nonbare length is \(o(H)\) as in the cited proof, so its physical length is polynomial in n. It traverses the common height strip
\[
                       J=[0.82\rho n,0.90\rho n].
\]
Apply the height averaging and [interior activation](interior_activation_windows.md) exactly as in [the distance proof §4](distance_nearly_quadratic.md#4-regular-heights-with-respect-to-the-time-spent-on-q). They require only the 1-Lipschitz heights on the actual comparison and the traversed strip with a,b and the prescribed visit separated from it. There is no monotonicity condition on the heights along the passage.

## 6. The two height branches

The resulting alternatives are those of [the distance proof §§4–5](distance_nearly_quadratic.md#4-regular-heights-with-respect-to-the-time-spent-on-q). At \(\Omega(\log n)\) dyadic scales T in its range, each of \(\Omega(n/T)\) disjoint cells of length T under consideration in a record gives one of two supplies.

* At an interior joint in that cell up to \(O(H)\), a single-joint piece reaches two labels in S, each at f-distance at least \(T/5\) from the joint. All incidence and degree conditions of §4 hold, with an actual approach from x through the open side.
* There are \(\Omega(T)\) different prices from x in a translated interval of width \(O(T)\), tagged with actual S labels in that cell. They are polynomially bounded in n or all have the same tag, by the fixed access bound and the terminal price alternative in the cited proof.

All the approaches avoid A and S internally. For the first alternative the approach can stop at the first joint visit, missing the joint's piece. Choices inside a single record can intersect.

Suppose \(n^{1-o(1)}\) records have a scale with the first alternative at a positive fraction of their cells. Retain a common scale. Apply the direct test of §4 to every available label of these records, omitting sole owners as indicated there. Thus every such joint reaches its nearer label h with
\[
       r=|f(h)-f(u)|\ge T/5,\qquad r=o(n).
\]
Use a new h for each option here, unrelated to the initial site. In particular the label has height in J up to \(o(n)\). It is either off Q, on the positive branch of X relative to p, or on the negative branch of X. Retain a constant fraction of the cells and records with one common type.

Run [cross-window exits §§3–4](cross_window_exits.md#3-exposing-a-common-direction-of-labels). For either occupied type, orient Q so the selected labels are after the starts and monotone in f. The negative branch requires reversing Q. This permits the same guard from the last start to a farther label, freeing the retained nearer groups and keeping earlier starts. The decreasing-radius matching is unchanged since it uses only distances from centers and the selected label heights. It gives independent disjoint-bin replacements via a common label at two starts per bin, with distinct labels in different bins and \(\sum r\gtrsim n\). The genuine joint maxima are \(\omega(r)\) uniformly by [sparse detour](sparse_logical_detour.md). Discarding a bounded number of exceptions above the width cap removes only \(o(n)\) from the radius sum. This contradicts the list bound on an actual path, exactly as there. Notice this proof did not require excluding eligible centers near a different choice of height reference. The already proved distance theorem at a single liftable turn replaces that exclusion.

In the remaining case the second alternative supplies \(\Omega(n/T)\) designations on \(\Omega(\log n)\) scales in each of \(n^{1-o(1)}\) records. Separate the same three types of tags, keeping a most frequent type within each designation and a common type by weight and records. This is a constant loss. Use [many height scales](many_height_scales.md). For clarity its total-order base is now Q, with n the scale. The only places where its coordinate condition matters are separation of occupied working labels from the starts, their order in J, and polynomial cost along the portion containing the starts.

For an occupied type reverse Q for the negative branch, so the selected working labels are later than the starts and in order of height. The common cuts in J and the freeing jump thus have their exact required order. A reserve to a Q site uses only that site's **order**, regardless of its height or whether the site lies on X. A reserve ending off Q can use two occurrences at the same label. These meet [the reserve and guard layouts](many_height_scales.md#2-keeping-one-reserve-while-freeing-the-labels). Only the working portion of unchanged Q needs polynomial cost, since every later cell edit starts and ends inside it and the reserve, guard and unused tails are held fixed. The disjoint-bin allocation, tag identity and interpolation in §§3–4 there now give width \(\omega(n)\) in the actual terminal menu. This last contradiction proves (1).

All path uses in this argument were on G, with actual independent physical choices in its slots. The folds are individual order comparisons only. The proof uses no assumption that an arbitrary route through an occupied label can coexist with a second visit there. It is a written implication under the cited inputs.

## 7. Scope

Thinness need not preclude two parallel long rails. At the purely metric level the two ends of a long ordinary ladder can be separated by a large distance even though both rails are always within one step of each other. Such a ladder does not meet the full ordinary hypotheses. The remaining issue is the number, price and support overlap of routes that keep the rails close.

## 8. Sparse damage and auxiliary terminals

The same result holds in a connected logical subgraph G of \(R-e\) with \(z=o(d)\) logical sites missing any incidence of R. Here use a path Q between any two distinct specified sites of G and let w be an upper bound on consecutive width between those two sites **within G**. In applications the whole menu of G at those sites will lift via two fixed exterior approaches. The actual length L need only bound paths in G. Distances, geodesicity and F in §§1–7 are all interpreted in G.

In §3 add z to the damage count. In §4 the no-long-ear case has a linear number of disjoint hanging parts. Drop all with a damaged interior before folding, a loss \(o(n)\). A damaged joint or contact does not affect the individual comparison. The resulting piece has no additional internal damage, so the direct bounded-damage test applies. No stars are used in the cuts giving the long-ear alternative.

In §5 do the forest and two-entrance cuts without dropping whole damaged components. The argument only uses paths there. Now use [the sparse-star proof §§2–4](nearly_quadratic_sparse_stars.md#2-keep-the-sides-with-sparse-losses) on the selected sides. Here are the checks.

* Thin to sides with \(n^{o(1)}\) internal damage each. The S-fold failure estimate and the access truncation still apply, but **omit the merged-degree claim**. The real through core from a to the other contacts contains the high visit, retains all actual terminal incidences and has \(o(n)\) marked sites after marking the attachment joints of omitted parts. Indeed every omitted single-joint part has an internal damaged site by original 3-connectivity. Hence a large slot occurs on a genuine passage giving the required reserve.
* Use the whole real a,b menu avoiding S as before. In the height bins skip the damaged starts and the representatives of damaged components, with the uniform tree-count charge in the cited proof. All actual one-joint pieces still used have intact interiors, so even the test lifting a whole menu in §4 of this note has only its original three possible damaged sites. The orientation and assembly make no further degree comparisons.

This establishes the extension. An a,b passage reaching one high site still exists by its original ear, whether or not the side has any S exits.

### Uncharged losses at exterior sites

In §8 there is **no need to count damage in F or at the two ends of X**. Indeed these sites are at distance at least d from h. None occurs in the test graphs of §3. Once the first cuts have been taken they are ordinary contacts of no component under study, by §2. Their only possible appearance in a retained resource is as a label in \(S_0\), thus as a marked contact, never an internal vertex. The sparse-damage accounting in §8 therefore applies unchanged to all remaining sites. Any route used along F itself uses edges present in G. This allows additional exterior paths not part of Q to be kept with just their path edges and the actual incidences being tested. They still count toward the size of the path cover of F.
