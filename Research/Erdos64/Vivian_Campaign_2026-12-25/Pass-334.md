# Pass 334 — Small comparison templates and an exact budget for exceptional slots

28 December 2026 UTC. **Written finite certificate strengthening, independently enumerated small template basis and physical controls.** Pass 333 used cyclic reassembly of actual child bodies to reject some strings of abstract terminal spectra and to limit exceptional slots. A ring is not the only legitimate smaller graph. A triangle cap, a pentagon with two private alternatives, or a triangle with three branches to a common hub can reject menus that survive *every* repeated ring test. Here we generalize to arbitrary finite comparison templates, enumerate a compact exact basis for up to four anchors and three bodies, and replace the loose rare-menu budget by a finite state packing certificate. The actual global catalogue and regional empty round remain unevaluated; the unrestricted vertex ceiling remains open.

## 1. A physical comparison template

Continue the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/terminal_comparison.md), N. A full two-port body has two distinct bivalent ports, all other vertices of degree at least three, no dyadic cycle, and exact uncharged simple port spectrum L. Use actual bodies smaller than N. They are drawn from the real private-slot decomposition.

A template has a finite set of a named anchors, no loops, a simple set of bare unit edges, and h distinguished body-links joining distinct anchors (parallel links permitted). Take disjoint copies of h chosen real bodies. On a body-link identify each port to its assigned anchor or connect it by one ordinary edge. The latter choice adds one to its through-price and leaves the port with degree three. Let u count all ordinary leads (0<=u<=2h). Optionally subdivide exactly one of the actual ordinary lead edges or bare edges, creating one extra bivalent, and put σ=1 in that case; otherwise σ=0.

At each anchor the actual incident degree is the sum of 1 per ordinary lead, 2 per identified bivalent port, and 1 per incident bare edge. Require each anchor degree at least two, and at most one anchor of degree two, with none if σ=1. Nonport vertices keep all their original edges. If an ordinary lead is subdivided its two endpoints keep their previous degrees.

Require simplicity. Distinct copies have disjoint interiors, and ports of a body are assigned to distinct anchors. The only possible repeated physical edge is an unsubdivided bare edge or direct terminal edge of a zero-lead body duplicated by another such edge on the same anchor pair. Precisely, a zero-lead body has a direct terminal edge iff 1 belongs to its L. Thus the simplicity check consists of forbidding those unit-menu choices on conflicting links. A subdivided bare edge is no longer a direct edge. A body with an ordinary lead cannot duplicate a direct anchor edge. There is no identification of two ports of the same body.

The new graph has exact order

    n_cmp = sum_i(n_i−2) + A,   A=a+u+σ.             (1)

Here A is the template overhead. In a physical simple cycle not wholly inside a copied body, consecutive visits to anchors delimit full body passages or bare edges. A cycle cannot enter a slot interior and return to the same anchor without closing there; in that case it would be internal to that body. Otherwise its anchor visits are distinct and it uses each participating link once. Hence it projects to an actual simple logical circuit, allowing two distinct parallel links as a circuit of length two. Conversely each independent choice of one terminal path per used body lifts to a simple physical cycle; the single simplicity exception above precludes a spurious two-unit cycle. This remains true for a cycle that consists of only bare edges. Internal cycles are unchanged and safe.

For each such circuit let I be its subset of body-link labels, and c the sum of all bare prices and actual lead lengths on the circuit, including the subdivision when present. Its complete cycle menu is

    c + sum_(i in I) L_i.                            (2)

Store the pair (I,c) as one term of the **cycle signature** of the template. Empty I is permitted. To say that a template misses the dyadics means that every literal sum in every term of its signature misses all powers of two >=4. If the resulting graph has order <N and passes the simplicity and degree tests, this is impossible, by the exact physical reconstruction (1)–(2). Every such template is therefore a forbidden multiset certificate.

This includes the previous physical ring: use one anchor at each join interface and, for an ordinary join, identify one port and use one lead from the other. One extra subdivision gives the ring cost h+1. The duplicate-unit exception is exactly the h=2 c=0 case of Pass 333. No virtual marker is added to any cycle test.

## 2. Order license, including independent comparisons across a parent

In an actual rigid parent atom with a_parent logical anchors, all the selected children's nonports are disjoint and outside the anchor set, even when the children share a port at an identification. Thus

    a_parent + sum_(all children)(n_i−2) <= |P| < N.

If a_parent>=A, then any template of overhead A made from a selected group of distinct child occurrences has n_cmp<=|P|<N. This requires no bound on their sizes and no disjointness at their old exterior ports. For a catalogue of templates with at most A_0 anchors and K bodies, a_parent>=A_0+2K+1 suffices uniformly. We can instead use the maximum actual overhead of the templates retained in a certified finite comparison basis.

There is a corresponding local test inside one real serial slot. With k actual children and u_0 ordinary internal joins, as in Pass 333, the bare chain has order

    n_chain=1+sum_i(n_i−1)+u_0 <= N−3.

Apply a template to some selected submultiset I of children. Its order is <=n_chain+2<N whenever

    A <= k+u_0+3+sum_(i notin I)(max L_i−1).         (3)

Indeed the omitted nonport count is at least the sum on the right, because each longest path visits at most n_i vertices. This generalizes the smaller ring test without guessing the actual sizes of numerical menus. One can also copy a selected small body repeatedly if the physical size is paid by other children at least as large, using the same comparison-order arithmetic. These tests may be used to prune a candidate serial string before deduplicating by its final menu; a different generating string could be valid.

## 3. Three useful standalone comparisons

The two-socket triangle comparisons in [terminal_comparison.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/terminal_comparison.md) and the [serial ring comparisons](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/serial_alignment.md) motivate these elementary cap and reassembly tests. The extension here is their systematic use in a finite invariant-catalogue and global occurrence budget.

* **Triangle cap.** Three new vertices form a triangle. Join the two body ports to different triangle sites with two ordinary edges. The only new low site is the third triangle vertex. Overhead A=5, order n_i+3. The new cycle menu is {3} union (L+3) union (L+4). Thus in any actual atom with at least five anchors, every child L hits a dyadic after shift 3 or 4.
* **Opposite sides of a pentagon.** Use four original anchors on a square, subdivide one bare edge. Place two bodies with two ordinary leads each across the two opposite, unsubdivided bare edges. All four original anchors have degree three, the subdivision is the only low site. Overhead A=9. The exact signature consists of bare 5, L_i+3 and L_i+6 for each of the two bodies, and L_1+L_2+7. For any parent with at least nine anchors, among any two children whose lone menus miss dyadics at both shifts 3 and 6, their sum must hit at shift 7.
* **Triangle-star bank.** Three outer sites form a bare triangle; connect each to one body, and each body to the same fourth anchor, using two ordinary leads per body. All anchors have degree three. Overhead A=10. Cycles are the bare triangle and, for each pair i,j, L_i+L_j+5 and L_i+L_j+6 (the two arcs of the triangle). In an actual parent with at least ten anchors, **every triple of distinct child occurrences has a pair whose sum hits at shift 5 or 6**. This holds without any finite menu catalogue or maximum-order assumption on the children.

In particular for any bank of m children in such an atom, form a simple compatibility graph on their occurrences with an edge if their two-menu sum hits at either 5 or 6. Its complement has no triangle. The complement therefore has at most floor(m²/4) edges: at every complement edge xy, deg x+deg y<=m (otherwise a common neighbor makes a triangle). Sum these inequalities over edges, then use Cauchy–Schwarz on the degree squares to obtain the bound. Hence at least binom(m,2)−floor(m²/4) pairs **must** be compatible on these actual shifted prices. An identical geometric argument with three parallel bodies joined to two common hubs forces a pair hit at shift 4 for every triple. The triangle-star test is new relative to ring-only compatibility on individual menu types. No conclusion that any particular compatible pair closes a cycle in the original parent follows: these are smaller-graph comparisons, not free paths in the original graph.

## 4. A complete small template signature basis

For fixed finite A_0,K the template grammar is finite. Enumerate the anchor pairs, the simple bare edge set, the multiset of h<=K body-link pairs and the four exterior join choices per body, and all optional subdivisions of one existing ordinary edge. Filter only by the exact anchor degree and unit simplicity conditions. One can retain connected logical templates; if a candidate graph has several components, any component gives the same smaller one-defect contradiction, and the useful component can be enumerated on its own. Enumerate every logical simple circuit including two parallel links. Discard any template with an unconditional dyadic among pure bare circuits. The unit conditions are symbolic, because whether a zero-lead slot contains a unit edge depends on its assigned menu.

An exact numerical template key consists of h, its cycle signature, a bitmask forbidding any unit menu on a body parallel to an unsubdivided bare edge, and the set of unordered body pairs which cannot *both* have unit menus (two zero-lead parallel links). Deduplicate equal keys by retaining a witness with smallest overhead. Canonicalize further by arbitrary permutations of the body labels, retaining the map back to the actual template. To evaluate against a multiset of supplied menus try all injective assignments to its labels.

There is a stronger, sound dominance. A template X on <=h labels dominates Y on h labels if there is an injection from X's body labels into Y's for which:

1. every term of the mapped X signature is a term of Y;
2. whenever Y's unit simplicity conditions are satisfied, so are X's (every forbidden singleton of X is forbidden by Y; each forbidden pair of X either contains a Y-forbidden singleton or is itself forbidden by Y);
3. X overhead is no larger than Y overhead.

Then a menu assignment witnessing failure for Y also witnesses failure for X on the selected subset. The reconstruction is smaller or equal in order, since omitted nonport counts are nonnegative and the overhead does not grow. This is literal subset inclusion of labelled sumset tests, not scalar density. One-pass retention against earlier retained signatures is sufficient for an exact covering list: every discarded key has an explicit retained dominator and injection. The list need not be the absolutely smallest possible basis.

I enumerated all connected templates in this grammar with 2<=a<=4, 1<=h<=3. This includes rings of sizes two and three with every licensed shift. The exact enumeration and dominance receipts reduce 190,836 base assignments, 104,295 connected anchor-degree-valid bases (with 305,271 eligible subdivision variations), to 5,913 labelled signatures after unconditional bare-cycle rejection and deduplication. Canonical relabelling gives 1,554 signatures. The retained coverage basis has **50** templates (3 one-body, 14 two-body, 33 three-body); 1,504 canonical keys have an explicit retained dominator. The maximum overhead of the retained basis is 11. This is a complete finite numerical comparison basis **within the stated template grammar**, not a classification of real full body graphs or of all possible smaller comparison graphs.

The source [Pass334Control.js](Pass334Control.js) reproduces the enumeration, verifies each dominance receipt, and emits the exact [50-template basis](Pass334TemplateBasis.json) with --basis. The [results](Pass334Control.json) include direct physical tests and the numerical controls below. No collaborator code was executed.

## 5. A true relaxation of the failed ring-only test

Fix finite C and K>=2, and a finite comparison basis covering rings of h<=K (for the grammar above take K=3). Call a multiset of at most K menus forbidden if an eligible template misses every dyadic. The predicate uses exact cycle signatures, including bare-only terms and actual lead costs, and is checked with every relevant assignment. A F subset of C is template-compatible if no multiset from F is forbidden. This is downward closed and implies K-ring compatibility. In an actual atom whose a_parent pays the maximum template overhead, every collection of child occurrences is free of these forbidden multisets. In particular types appearing at least K times form a template-compatible family.

The triangle cap excludes the Pass 333 repeat-safe bad singleton L={6,7,8,14,15,16}, since neither L+3 nor L+4 contains a dyadic. All repeated rings of this L pass (from h=4 the h-fold sum is the full [6h,16h]); nevertheless two copies make a bad zero-join string at J=18, δ=1/10. There is no need to increase the ring cutoff. This is a *synthetic* example of a strictly stronger necessary test: we have not exhibited an actual body with that menu.

The new tests cannot be reduced to just adding the triangle cap. For instance
    L={6,7,8,10,15,22,28,33,34,38,39,40,41}
passes the triangle cap, every repeated ring (from h=3 the h-fold sum is full [6h,41h]), and every one- and two-body test of the small basis. But the triangle-star bank using three copies avoids every dyadic: neither 2L+5 nor 2L+6 hits. In two copies the zero-join menu has maximum 82 and best interval excess −6, so arbitrary-string closure fails at J=43, δ=1/10. At most two such occurrences can appear in an actual parent with at least ten anchors.

A different two-copy example is
    L={15,16,21,25,28,30,38,46,49,50,52,56,57}.
All repeated ring tests pass, with the full interval from the fifth repetition, and the triangle cap hits. But no element of L+3, L+6 or 2L+7 is dyadic; the opposite-sides pentagon therefore excludes any two copies in a sufficiently large parent. At J=59, δ=1/10 the zero-join two-copy menu has maximum 114 and excess −28. Another exact test menu in the receipt is {14,15,19,20,28,32,33,34,35}, for which both the triangle-star and the pentagon forbid repetition. These examples are not physical counterexamples.

## 6. A finite packing budget, not just a count of rare types

Use the same J,δ and global finite C of Pass 333, with γ_C>δ and bad-slot price cap W from [Pass 332](Pass-332.md#a-quadratic-cutoff-for-the-second-closure-test). Enumerate every bad serial slot type of maximum <=W, including all real joins. Keep its truncated count vector v=(min(K,k_L): L in C), where k_L counts occurrences of each child menu. Use a state including this count vector as well as its exact price set and the left-join flag in the serial sumset DP. Distinct generators with the same final menu may have different count vectors; retain the relevant alternatives. One can optionally apply only the independently proved local pruning predicates, with (3), before discarding invalid strings.

Call the resulting finite list of nonzero vectors V. Also compute all forbidden multiset vectors q with 1<=sum q<=K by the chosen comparison signature basis. A count state x in [0,K]^C is allowed if no q is componentwise <=x. This is the exact finite absence-of-forbidden-submultiset predicate; the truncation is safe because q has at most K tokens in total.

Construct a directed graph on allowed states reachable from the all-zero vector, putting an arc for each v in V:

    x -> min(K,x+v) componentwise, if the target is allowed.

These states count only children in chosen bad slots, not all children in the atom. In an actual parent paying the chosen template overhead, add the bad slots in any order. The resulting path stays within allowed states because every count is bounded by the actual total and no forbidden submultiset can occur. All count coordinates are nondecreasing. A directed cycle can only be a self-loop. Therefore if no reachable self-loop exists, let T be the longest path length from zero (compute in increasing coordinate sum). Then **at most T bad slots** can occur in any such parent. T is finite and at most K|C|; it is often much smaller than the older rare-type bound |C|(K−1). If a self-loop exists this particular sufficient certificate fails. It does not show a physically realizable infinite sequence.

The Pass 333 compatible-family criterion implies absence of self-loops because support of a bad vector at a self-loop lies entirely in the saturated (count K) coordinates, a template-compatible family. This DP can use finer actual local tests and gives the best allowable exceptional-slot count for the finite count-vector model. It can also exploit forbidden patterns in bad strings themselves, so no exception need be paid if every bad vector already contains a forbidden multiset.

For the synthetic singleton examples in Section 5, any bad string has at least two children (one body plus both leads costs at most J). All counts above the quadratic cutoff or the exact full-interval repetition tail are good. For the triangle-cap or two-copy pentagon examples the first bad string already contains a forbidden multiset: T=0. For the 41-maximum triangle-star-only example state 0 can reach count 2, but a second bad slot must supply at least four occurrences and already contains the forbidden triple. The packing bound is T=1, versus the old generic |C|(K−1)=2. The comparison catalogue and exact single-catalogue packing rows are in the receipt.

## 7. Insert the improved budget into the same finite ceiling certificate

Use an actual verified regional empty round at s and the **original** fixed J,δ, not a changed value after seeing the packing estimate. The argument of [Pass 333](Pass-333.md#5-apply-the-regional-certificate-after-removing-exceptional-slots) removes the bad physical slots, marking their endpoints and those of the missing marker, and pads to three marks. All unmarked logical and physical stars remain full, and all retained true slot data satisfy the interval test. With at most T bad slots, d<=3+2T. If A_basis is the maximum overhead among the retained actual comparison templates (11 for the enumerated basis), the skeleton order is bounded by

    B=max(4,A_basis,20s^5(3+2T)).

Small rigid atoms and parallel nodes are directly included without assuming the comparison license. Set Q=max(ceil J,W); every full original slot of price >Q is admissible by the quadratic cap, regardless of which slots were removed. The full original circuit mean bound Q(1+1/δ) therefore still holds, giving P_max=ceil(Q(1+1/δ)B) and longest terminal price <=R=(B−1)P_max. This change of Q is made only after the regional bound, exactly as in Pass 333.

Finally verify the same finite invariant test of Pass 333: enumerate true numerical atom transitions at skeleton sizes <=B and slot maxima <=P_max using the proposed child menu catalogue C, **including** bad slots, respecting the actual contact flags and exact circuit tests, and require every strict-child output to lie in C. Then induction over the actual private-slot decomposition gives those same bounds for all bodies and their top blocks, with the correct exception to the strict-child D−2 condition at order N−1. Use U(R) from Pass 325 and the serial closure bound of Pass 332; J_0=max(6,U(R)) gives conditional N<=1+3J_0³ in the genuine-defect branch, with N<=3A_* retained in the no-defect branch. The resulting sufficient finite certificate for unrestricted m<=2max(3A_*,1+3J_0³)−1 is still **unevaluated**. This pass supplies better finite tests and an exact exception budget; neither a successful invariant C nor an independently verified regional empty round has been obtained.

## 8. Checks and the next obstruction

The independent controls directly instantiate 498 physical comparison graphs from synthetic private bodies, compare their full actual cycle spectra with (2) (24,322 simple cycles enumerated), and verify their anchor degrees, private nonport degrees and exact orders. 152 invalid duplicate-unit assignments are excluded. The test pieces have ports of degree two, but may not be full or dyadic-free; they are geometry controls only. The reduced and full template catalogues agreed on 240 differently generated numerical input multisets (including potential unit menus), with 192 producing an exact forbidden signature. The 1,504 individual dominance witnesses are separately replayed. None establishes a physical counterexample.

A residual synthetic menu is L={8,9,12,13,18,19,22,30,31}. It passes all ring tests, with full repetition interval from h=8; at J=33, δ=1/10 two copies still make a bad string of maximum 62 and excess −14. It survives every template in the 50-template basis. An independent exact deficient-anchor search also excludes every candidate comparison template **witness for this L** with at most five anchors and four copies in the specified grammar (2,570 bare candidates, 533,814 body-search nodes, 5,647,115 cycle-pruned additions); it permits one subdivision and every appropriate port contact. The search is exhaustive because a not-yet-full anchor must have an incident still-unused body-link in any completion, and a cycle already created is never removed by adding links. It permits a disconnected comparison when all degrees are finally paid, which only strengthens the search. No physical body realizing this L is claimed. The finite count model accordingly has a reachable self-loop for this residual singleton. Enlarging the numerical comparison grammar or finding new actual structural constraints is still required. No claim of a universal closure theorem follows from the small template exclusions.

All collaborator heads checked at start and during the pass remained Mabel [45d4a0d](https://github.com/EvanDashRust/Conjecture-Killers/commit/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1), Eastern [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), main 1353a115 at start. No new Lean certification.
