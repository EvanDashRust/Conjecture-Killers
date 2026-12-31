# A bounded number of isolated opposite pairs

31 December 2026 UTC. This tests a terminal path in a rigid opening of an ordinary derivation strictly below the one-defect minimum N. Costs in the geometric hypotheses count **logical** edges. All width and power comparisons are physical. No bound on logical degrees or on contact multiplicities is used. The paired intervals need not share a common open component. Conversely distinct intervals are not assumed to have disjoint private supports before the cuts.

## 1. Finite-scale consequence

Let M denote the maximum opened marker-free logical circumference and w the longest consecutive width in the starting physical terminal menu, increased to at least one. In a sequence with \(M\to\infty\), take fixed \(0<\epsilon<1/8\),
\[
             w\le M^{1-\epsilon},\qquad
       \delta=\epsilon/10^4,\qquad N_*=M^{1-\delta},\qquad
                       r=M^{1-10\delta}.
\]
Use a rigid opening \(G=R-e\), e the marker, and any simple logical path P between the ends of e. Suppose there are disjoint closed subpaths A,B, with A read in P order and B in reverse P order, or the two orders simultaneously reflected, subject to these two tests:

* Any proper P-ear with its ends on one of the two rails has length at least their rail separation.
* For proper rungs between the two rails with strictly inverted tip orders, the sum of their two rail gaps is at most the combined length of the two rungs.

Here a proper P-ear has no other P visits and no edge of P. The second test is required even if the open interiors meet; in that case it follows by joining the two pairs of tips at a meeting point and using the first test. Both tests hold if P cannot be shortened while dropping fewer than g of its own edges and the combined lengths of A,B are below g, by [the two local comparisons](small_edit_descent.md#1-contacts-and-the-two-local-tests).

Suppose a proper P-ear E with both tips outside A,B gives, by replacing its span, a simple terminal path that contains A and omits B. The names of the two rails can be interchanged. Take k pairs of closed subintervals \((A_j,B_j)\), disjoint and in the same order on the two oriented rails, with both lengths at least \(N_*\). Assume the following isolation:

> Except at \(o(N_*)\) sites anywhere on the two subintervals of each pair, every path from either rail subinterval to P outside this pair or to the open interior of E, internally missing P and E and leaving on an edge outside those paths, has length at least r.

Thus a statement available for proper P-ears alone suffices if E is much shorter than the exterior threshold and meeting E would give a prohibited proper P-ear by continuing to a tip. One may decrease r or \(N_*\) by fixed positive factors without changing the result.

**Conclusion.** Here k is bounded by an absolute constant for large instances. More precisely some fixed absolute k cannot occur throughout any such sequence. The constant depends only on the linear terminal count and the independent list estimate. In particular it does not depend on \(\epsilon\), and the external E may vary. No initial transverse contact is needed inside the individual subintervals.


## 2. Cutting hidden access to the exterior

Let F consist of P and the open interior of E. This is a union of at most two disjoint paths. In G every simple logical path has length \(L=O(M)\); slot maxima are at most \(B_*=M^{O(1)}\). Also
\[
              D=C(1+w\log^3(2+M)+M^{2/3})=o(r)
\]
bounds diameter by [the fan theorem](unbounded_fan_diameter.md), taking an appropriate constant.

We first bound vertex-disjoint stems in G from different F sites to arbitrary vertices off F, with no further F visit. Minimize the combined logical length with the prescribed starts, ends and pairing. There can be at most
\[
                   O((1+M/r)^3\log(2M))                      \tag{1}
\]
stems of length at least \(r/20\).

Indeed repeat [the several-base cut](logical_small_edits.md#2-a-short-access-cut-with-several-base-paths), marking those stems at depth \(\lfloor r/100\rfloor\). For detail, any packing of vertex-disjoint F-ears of length at least this depth has size \(O((1+M/r)^3)\). Between the two rails, a monotone sublist of s such ears gives a single alternating logical path of length at least \(s\lfloor r/100\rfloor\), hence a quadratic bound by Erdős–Szekeres. On one base first stab all spans at \(O(1+M/r)\) positions since disjoint ones install together on the base. At one stab the same quadratic bound uses the two sides after dropping one possible tip there. By the [first-foreign-rail calculation](long_access_cut.md#a-large-packing-meeting-s) a disjoint packing of F paths through the marks yields that many long F-ears up to an absolute factor. The prefix comparison uses all minimizing stems as obstacles. The marked-path transversal gives a cut Q of size \(O((1+M/r)^3)\).

As there, consider the core on \(F-Q\) in \(G-Q\). Each long stem avoiding Q leaves the core through a last joint u before the mark, into a part V with exterior contacts only u and Q. The joints and parts are different. Discard parts hit by other stems, at most \(2|Q|\), and any joint at a base end. Fold the Q contacts in each remaining part at one vertex with u kept. Any power-opening failures, with two included for a duplicate, are private off Q. Each power projection is simple and dyadic-free by doubling and lifting, of size at most \(2|Q|\) by the one-defect order comparison. There are \(O(\log(2M))\) powers by the logical path and slot bounds. This gives exactly the order of (1).

At success the usual [one-joint test](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons) gives two actual Q labels, each with a single incidence. The joint u has two neighbors outside V, on a core passage or its own base, and so does each label. Thus [the exterior linkage test](mixed_distant_pressure.md#2-the-ordinary-terminal-test-from-a-hanging-part) bounds the u-to-either-label distance through V by \(o(r)\). For this use \(w=o(r),\ L=O(M)\le r^{2-1/4}\) eventually. The marker ends are on P and not inside V. The entire terminal menu of each such test extends using the two disjoint exterior approaches.

The prescribed target inside V also lies within \(o(r)\) of some one of the three contacts by following a shortest ambient route to P and stopping on exiting V, since \(D=o(r)\). Concatenation and loop removal now connect u to that target in \(o(r)\) steps with no Q vertex. A Q label has a single incidence to V, so could not be internal to this resulting path. This would shorten the original stem after its last core joint, respecting every constraint since the part misses all other stems. This proves (1).


For each j let \(T_j\) be the nonexceptional sites of its two intervals. To every site off F assign distance from \(T_j\) by paths otherwise missing F. Use Menger, with the source and terminal sites themselves allowed in the cut, to separate \(T_j\) from the sites of distance at least \(r/10\). Use only the vertices off F with the incidences from \(T_j\) restored. A disjoint packing trims at last source hits to stems of length at least \(r/10\) with these starting and ending sites. Their minimum combined rerouting with the same pairing still has that lower bound on each. Thus the cut costs (1).

Keep all the off-F components after the cut incident with an uncut source, restoring every edge from them to the cut. Include their incidences to sites of their two rail subintervals, and both subintervals in full. All off-F sites so retained are within \(r/10+1\) of \(T_j\) by routes otherwise off F. Thus no retained off-F site can see another F site outside its pair, except possibly at a cut site, by the isolation premise. Off-F retained sites of different pairs cannot coincide: joining their approaches would give a forbidden short path between nonexceptional sites. The two rail paths have full stars at their uncut nonexceptional interior positions, since any nonrail edge from such a position to F outside its pair is also prohibited. Include all chords within a pair. Other than the two rail paths no rail edge is needed.

This gives graphs \(G_j\) disjoint from one another and from the open E, sharing P only at the specified intervals. Each has \(o(N_*)\) damaged logical sites; among its **open** sites off P only the \(O((1+M/r)^3\log(2M))\) cut sites can be damaged. All kept edges have their genuine full slots. These latter two properties are distinct. A large number of exceptional source sites on P is not charged as new off-rail losses.

## 3. Densely matched pairs

Call j dense if \(G_j\) has \(\Omega(N_*)\) vertex-disjoint paths between the two rail subintervals; otherwise pass to a subsequence with matching \(o(N_*)\). Work with a fixed number of pairs so this subselection is simultaneous. If four pairs are dense, name them in order as the tested pair and three further pairs. We claim that in the tested pair one can find \(\Omega(N_*)\) vertex-disjoint proper crossings of **bounded** logical length. The bounds can depend on the sequence.

Use the following geometry throughout this proof. The first rail A is free for substitutions between its ends using the P route with E inserted. The B rail is unoccupied, so one can also traverse ordered boxes alternately from A to B and from B to A inside this route, starting and ending on A. Extra switches to obtain the desired entering and leaving rails cost at most one box before and one after. All open supports in the same \(G_j\) are disjoint from the fixed part of this template. Moreover any individual proper return to P can be tested separately on the **original P**, even if it crosses to B.


Trim the matching to proper crossings, and suppose that we have a linear-in-\(N_*\) list of uniformly diverging lengths and no linear bounded sublist. Use a list of size \(\Theta(N_*)\). For any \(Q_0=M^{3\delta}\), crossings longer than \(Q_0\) cost only \(O(M/\sqrt{Q_0})=o(N_*)\). This is [the logical matching estimate](guided_activations.md#a-matching-at-one-price-scale): both order tests hold, and disjoint substitutions using the free second rail have summed logical length at most \(O(M)\). For clarity, at lengths from s to \(2s\) take alternate A blocks of length \(4s+1\). Their B tips are strictly ordered between blocks. In each block take a monotone sublist of at least the square root of the number of crossings there, and pair its members successively for disjoint detours on A. Thus the sum of these square roots is \(O(M/s)\), including the one possible leftover per block. Each block has \(O(s)\) tips. Summing \(O(M/\sqrt{s})\) geometrically proves the bound.

Set
\[
       \gamma=\epsilon/100,\qquad
       T_0=\lceil M^{1-\gamma}\rceil,\qquad
       H_0=\lceil M^{1-\gamma/2}\rceil,\qquad
       T=\lceil H_0\log^3(2M)\rceil .
\]
Delete the damaged open sites as an off-rail cut. On each rail subinterval divide the sites into consecutive \(T_0\)-blocks with one shorter remainder allowed. Cut between nonadjacent blocks of the same rail using only the open graph and those terminal incidences. Each pair costs \(O((M/T_0)^2)\) sites by Menger and the monotone sublist bound at logical length \(T_0\), without prescribing any ends after reassembly. All cuts together, including the old open marks, have size
\[
            O\big((M/T_0)^4+(1+M/r)^3\log(2M)\big)
                                =O(M^{5\gamma}).
\]
Take the off-rail sites of this cut as S. Discard original crossings meeting any cut site. For each remaining crossing assign its A site x to the open component W it uses after S is removed. Write y for its B site. Every W has at most \(O(T_0)\) contacts including S and all cut rail sites. Indeed uncut contacts on each rail belong to at most two adjacent blocks. All open W sites retain every original incidence on restoring these contacts. The assigned passages of length at most \(Q_0\) can share W but have distinct x and distinct y and are disjoint.


## 4. Clipping, and ordering without an ambient height

Use [the local clipping](fan_distant_truncation.md#2-conclusion) with distance g' from x **inside W with all contacts and all contact incidences**, keeping no edges between contacts. Keep W and all contacts of g'-height at most T with their incidences, retaining S sites therein as internal damaged sites. Denote this graph by \(W^+\). The retained rail contacts are its terminals. Both x and y are among them. Write p for the largest true proper price between two different terminals.

Only \(o(N_*)\) assignments have \(p\ge 8H_0\log^2(2H_0)\). Suppose otherwise. For each such assignment the [mixed pressure conclusion](mixed_distant_pressure.md#1-setting-and-conclusion) supplies \(\Omega(H_0)\) distinct values of the fourfold signed differences of the actual mode union in a translated \(H_0\)-window. To check this, approach a longest proper passage at first hit from x, taking its longer side. If both ends are on A, repeat from y. Thus some mixed proper passage from x or y has price at least \(p/4\), and that start has g'-height at most \(Q_0\). All omitted contacts have g'-height above T. We have \(L=O(M)\le H_0^{2-1/4}\), \(w=O(H_0)\) and \(O(M^{5\gamma})\) damaged internal sites. The omitted contacts number \(O(T_0)\le H_0^{1-\gamma/4}\) eventually, so one can take exponent \(\gamma/2\) in that test. The separate [internal reserve](mixed_distant_pressure.md#5-obtaining-an-independent-run) also applies, since all contacts together number \(o(H_0)\) and the rail contacts are reachable on P. Both arguments there are for ordered rail portions and real marker lifts, without any requirement that the rails be fan arms.

Here is the ordering for simultaneous placement. Use as a rank on each rail the number of surviving assigned tips on that rail up to the specified site. For **any** proper rung of logical length q, the two endpoint ranks differ by at most \(q+Q_0+2\). Indeed if the A rank is larger, at least the difference in that many assigned crossings start at or before the A tip and end beyond the B tip. Except possibly at the tip itself, each has A gap at most \(q+Q_0\) by inversion. Count distinct A coordinates. Interchange the axes for the other direction. A same-rail turn changes rank by at most its length. These tests apply to the actual passages even if they meet some reference supports.

Every kept contact is within \(O(T)\) ranks of the assigned x. A shortest g'-access has at most \(O(T_0)\) intermediate contacts. Split at successive rail visits. Its rank change is at most \(T+O((Q_0+1)T_0)=O(T)\). Similarly if two \(W^+\)'s have a cut site in common, concatenate the two accesses to that site and erase loops. The rank gap between assigned starts is then \(O(T)\), using \(O(T_0)\) rail visits on the two accesses in total. All assignments to one original W have rank diameter at most \(2T_0\) by the position cut.


Taking separated A ranks therefore yields \(\Omega(N_*/T)\) distinct boxes with disjoint supports and ordered disjoint hulls on both rails. This number is at least \(M^{\gamma/2-\delta-o(1)}\). The mixed choices can be realized on the template of §3. Use triples with a guard box on each side of a working box. A guard stays on the same rail or changes to the other via its assigned crossing, with fixed outer rail portions. Thus a triple starting and ending on A can use any one of the four ordered modes, including a same-axis passage. Only one through path is being built. The additive price of its guards and fixed portions is constant for each mode, exactly the translations allowed in the mixed test.

Use one triple for its diverging interval. On the others [high-frequency interpolation](high_frequency_reserve.md) gives, since combined price diameters are polynomial in M, a bounded-step progression of width at least
\[
                  c H_0\sqrt{N_*/(T\log(2M))}=\omega(H_0).
\]
The reserve fills the step. This is impossible at \(w=O(H_0)\), proving the claim at the start of §4.

## 5. The small boxes

Now \(p<8H_0\log^2(2H_0)=o(T)\) but p tends uniformly to infinity by the assigned logical lengths. Use the following adaptations of [the shared cut-site argument](shared_height_local.md). The ambient upper bound on the width is \(o(N_*)\) and \(\max p=o(N_*/\log M)\).

1. As in §2 there all original rail contacts of W occur in \(W^+\). Otherwise take the through core J on the retained terminals and a hanging part touching a missing rail contact b. Its joint has g'-height at most p, while b has height above T. The approach from x inside J followed by a passage to b substitutes on the **original P**. All other omitted contacts, damaged cut sites and the two endpoints number \(O(T_0)\). Thus the exterior thinness proof there gives the same contradiction: its geodesic off the prescribed approaches has an intermediate site at distance \(\gtrsim T\) from those approaches and its ends. No disjointness from E is necessary for that individual route.
2. Take one assignment per original W. Select disjoint intervals of radii \(10p_i\) in A coordinates about these starts greedily in decreasing \(p_i\). They have \(\sum p_i=\Omega(N_*)\): all assigned A positions of any such W differ by at most its \(p_i\) by geodesicity and full restoration. To ensure disjoint hulls also on B, one may use the two-axis greedy selection directly with those same radii about the two assigned tips. Each rejected W then has all its original assignments within \(21p_i\) on at least one axis about the winner, and both assigned lists have distinct sites. Use this latter selection. The orders agree by inversion. Every core site is reachable off both rails from its A start within \(p_i\) steps. The selected cores are disjoint, since otherwise connecting the two approaches up to the first meeting gives an impermissibly short A return.


3. Write \(z_i\) for the number of damaged open sites in each J. By [shared localization §§4–5](shared_height_local.md#4-reducing-the-damaged-joints-to-two-label-comparisons),
\(\sum\min(z_i,p_i)=o(N_*)\).
All the distance and overlap tests here use A in place of the source fan arm: each repeated off-rail label with short accesses from different starts gives a proper A return. In detail, cut sites in the cores or immediately at their joints charge \(O(|S|)\), since \(p_i+1<T\) and the corresponding short approaches cannot meet across the selected intervals. The other losses are single-joint parts of the original W with exits in S. Fold failures cost \(O(|S|\log(2M))=o(N_*)\). The two labels at every success are reachable individually within \(o(H_0)\) by [the exterior linkage test](mixed_distant_pressure.md#2-the-ordinary-terminal-test-from-a-hanging-part). Thus both were reinstated and cannot be reused at different such joints within a box. Distances up to \(4p_i\) charge S once more by the separated A coordinates. For the other distances \(4p_i<r_i=o(H_0)\), pair with an earlier anchor at the same S site in increasing radius order, losing one joint per label. If the claimed clipped loss were not negligible, the decreasing-radius selection in §5 there gives disjoint A returns with \(\sum r_i\gtrsim N_*\). The charge uses only the disjoint \(10p_i\)-intervals on A and the actual short approaches. The joint menus on these returns add on P itself, contradicting the list bound since \(w=o(N_*)\) and \(\max r_i=o(N_*)\).
4. We therefore retain \(\Omega(N_*)\) total p with \(z_i=o(p_i)\). Omit exceptional slots and trim uplift to \(o(p_i)\) on the two hulls at negligible loss by [the list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) on P, since \(w=o(N_*)\). If each core has a uniformly diverging slot on a sublist carrying \(\Omega(N_*)\) summed p, apply [the ordinary two-mode count](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component) with the small damage correction of [shared localization §6](shared_height_local.md#6-interior-slots-unbounded). It yields two normalized alternatives with \(\Omega(p_i)\) differences and diameter \(O(p_i)\), or an ordinary dense menu. Use triples with the A-to-A guards of §4. Take an initial triple for the run, and for active boxes one position modulo three retaining \(\Omega(N_*)\) weight. [Incompatible-mode interpolation](mode_reserve.md) gives a bounded step across width \(\Omega(N_*)\), since \(\max p_i\log M=o(N_*)\). Attach the guards for the chosen modes and add the run, impossible.



5. Otherwise retain \(\Omega(N_*)\) total p with all slots in J uniformly bounded. [Marked slot loss](marked_slot_loss.md) on each J implies order \(O(p_i)\) and \(\Omega(p_i)\) different contacts, exactly as in [shared localization §7](shared_height_local.md#7-bounded-interior-slots-and-a-reserve-outside-the-chosen-supports). On a common one of A,B, tree choices with these contacts as leaves have true menu diameter \(O(p_i)\) and \(\Omega(p_i)\) entries in its threefold signed differences by [geodesic tree rank](geodesic_tree_rank.md). Take one of every three boxes, retaining \(\Omega(N_*)\) weight with preceding and following guards when a switch to B is required. The common bounded gcd and [signed addition](signed_reserve_growth.md) give a bounded-step progression of width \(\Omega(N_*)\). The guards leave the tested pair by A. We fill this step by the separate reserve of the next section.

All these operations use the chosen core in each box, not every restored S site of \(W^+\). The carriers on A with E are actual terminal routes. In particular the approach of §4 is not an assertion about physical branches turned into a common graded edge.

## 6. An independent run and the bounded rungs

In the middle of the three further dense pairs, take the return core of its \(G_j\) with all sites of the two subintervals as base terminals. Every discarded hanging part costs a damaged site since it has just one core joint and R was 3-connected. Thus the core has only \(o(N_*)\) sites missing any original incidence. It is connected by the existence of crossings and has order at least \(N_*\). By [marked slot loss](marked_slot_loss.md) it has a slot of diverging maximum. It is on one rail or on a passage between different rail sites meeting neither rail internally. To see the latter, take a core path through the slot and split at successive base visits.

Use one crossing in each of the two neighboring dense pairs as an optional switch. We can enter the reserve by either axis and leave by either axis, starting and ending on A outside the three pairs. In its own pair a same-rail turn substitutes directly. A cross turn takes the prefix on its entry side and suffix on its exit side. Every option thus extends with the full slot run by [fixed consecutive prices](cheap_consecutive_prices.md). All the contributing graphs are disjoint by §2, and this run remains independent of the tested pair. This finishes the last case of §5.


We have proved the bounded-length claim, since otherwise a choice of disjoint crossings of size \(\gtrsim N_*\) could have been made with lengths tending uniformly to infinity. Keep a bounded-length matching and thin at constant cost so that successive A gaps exceed twice the length bound. By inversion the B tips are in the same order. If a linear-in-\(N_*\) number of rungs have nonbare slots, pair them successively for simultaneous A detours on the E template. Their independent unit changes contradict w. Otherwise keep \(\Omega(N_*)\) bare rungs of common fixed price p.

Use successive triples. Only \(O(w)=o(N_*)\) have a nonbare slot in either closed rail hull since both rails are on P. The hulls are disjoint and the summed logical lengths are \(O(M)\), so outside \(o(N_*)\) further triples every hull has length at most \(M^{2\delta}\). In a remaining triple let \(g_{ab}\), \(1\le a<b\le3\), denote the change replacing the A portion by the two indicated rungs and the B portion. These are genuine choices in the tested interval, and
\[
              g_{12}+g_{23}-g_{13}=2p .
\]
There are \(O(M^{2\delta})=o(N_*)\) possible values of either of the first two changes. While possible, take a pivot with at least three occurrences of each of its first two values in the remaining list. Take one other triple for the first, and a different third triple for the second. Remove these three triples and repeat. At termination only \(o(N_*)\) triples remain by counting classes of size at most two. In each packet use the pivot's \(g_{13}\) alone, or the first two changes on their respective other triples. Their difference is \(2p\). Thus an independent grid of fixed step and width \(\Omega(N_*)\) is available. The same reserve fills it, a contradiction. Four dense pairs cannot occur.

## 7. The other pairs

In a nondense pair take a cut of \(o(N_*)\) sites in \(G_j\) separating the two subintervals, allowing terminal sites by Menger. Restore every component meeting a surviving A site with its incidences to the cut, and include the entire subinterval of A and its rail edges. Retain its connected component. Beyond the original damage the only new damage is at the cut, so \(o(N_*)\) sites in all. Restored cut sites can be on B, which is free on the E template.

Between the A endpoints the maximum real price is at least \(N_*\) by the original rail. Hence [ordinary counting](linear_terminal_unbounded.md) and [the unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) give menus with a fixed positive density at their maxima and a unit pair. All these menus independently replace their A sections on the genuine E route. By [the list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) only an absolute number of these maxima can exceed \(4w\). They all do. With at most three dense pairs this proves §1.

The use of E is solely for a free opposite rail in the terminal comparisons. Its price does not enter the estimate. A transverse contact for each of the smaller pairs separately is unnecessary.


[Finite controls](check_opposite_strip_exclusion.py) and [receipt](check_opposite_strip_exclusion.txt) check 60,000 rank inequalities, 14,551 independent three-triple switches and 36 guarded reserve layouts. These are local tests only. For the qualitative specialization at scale M, see [small logical edits](logical_small_edits.md#4-too-many-disjoint-trims-are-impossible).

## 8. A varying-ratio version

Replace \(\epsilon,\delta\) and the fixed powers in §1 by any real sequence with
\[
   \rho\to\infty,\qquad \rho\le M^{1/1000},\qquad
                w\,\rho^{10}\log^3(2+M)=o(M).
\]
The same conclusion holds with
\[
                   N_*=M/\rho,\qquad r=M/\rho^{10}.
\]
Here is the scale check to avoid assuming uniform constants as a fixed exponent tends to zero. Use
\[
  Q_0=\rho^3,\qquad
  H_0=\left\lceil\frac M{\rho^2\log^3(2+M)}\right\rceil,\qquad
  T_0=\lceil H_0/\rho^5\rceil,\qquad
  T=\lceil1000 H_0\log^2(2H_0)\rceil.
\]
These definitions give
\[
  w=o(H_0),\quad Q_0 T_0=o(H_0),\quad
  T\log(2M)=o(N_*),\quad
  (N_*/T)/\log(2M)\to\infty.
\]
The strict little-oh in the width hypothesis is used for the diameter separation.

* The long-stem cost (1) is \(O(\rho^{30}\log(2M))\), negligible even compared with \(T_0\). The diameter is \(o(r)\) under the stated little-oh qualification, and the exterior linkage estimate uses the same fixed exponent since \(r\ge M^{.99}\). The simple matching bound of §3 gives \(O(M/\sqrt{Q_0})=o(N_*)\) for longer crossings.
* The two position cuts cost \(O(\rho^{28}\log^{12}(2M))\), in addition to the preceding stem cost. Thus the resulting S has size \(O(H_0^{.9})\). Both packing estimates used monotone subsequences only. The contacts per open component are \(O(T_0)=o(H_0)\).
* In §4 apply [the arbitrary-rail-label version of mixed pressure](mixed_distant_pressure.md#6-arbitrarily-many-distant-contacts-on-rails) at fixed exponent \(1/5\). Indeed \(L=O(M)\le H_0^{2-1/5}\); omitted contacts on either rail miss the open part of the tested proper passage, and the off-rail labels fit the \(H_0^{1-1/15}\) allowance. Terminal sites can be removed from the source range. The internal reserve still works since **all** contacts and marks together number \(o(H_0)\). The rank calculation and Fourier bound use the four estimates above.
* In §5 we have \(p<T/100\), which suffices for every test requiring separation from the omitted labels: all relevant joint heights are at most p and the short accesses at most \(p+o(H_0)\). Individual tests use the same fixed path exponent and \(o(H_0)\) marks. The power losses \(O(|S|\log(2M))\) are negligible, and \(T\log(2M)=o(N_*)\) suffices for the positive sumsets. In §6 use \(M^{2\delta}\) replaced by \(\rho^2\), so the number of discarded long hulls is \(O(M/\rho^2)=o(N_*)\).

All other constants in §§2–7 can be kept independent of the speed of growth of \(\rho\). In particular the required k is unchanged.
