# Finite controls and reproduction

Run from this directory with CPython 3.14.7 and the versions in requirements.txt. Use an isolated environment. Assertions must be enabled.

```text
python -m pip install -r requirements.txt
python -B verify.py
python -B fold.py two_tips.json --family 7
python -B rup.py two_tips
python -B bank.py positive_bank.json
```

The verifier re-encodes the instance, compares DIMACS and its map, checks the stored five-step RUP derivation against 81 input clauses, then reproduces the adjacent check_*.txt receipts. The SAT program takes the documented graph JSON. Boundary-only edges are omitted. A selector makes each label active iff some selected child has an incidence. The cardinality encoding uses two exclusive color indicators per active label. Implications are guarded by the selected child or child pair. Fixed families are integer bitmasks, starting with the component having the smallest ordinary index. A saved solver trace is not certified until checked. The included standalone checker accepts only reverse-unit-propagation steps. A minimal core is by inclusion, relative to the quotas.

## Test domains

* [check_fold.py](check_fold.py) enumerates path Q=0,...,5 and three through six open sites, with every Q position used. Each open site has zero, one or two consecutive Q contacts. Sort the contact lists, discard repeated pairs sharing both ends by the forbidden square, and enumerate every ordinary edge subset preserving Q distance and dyadic avoidance. These two pruning tests are hereditary under adding edges. Equal-list sites can give duplicates, so counts are arrays, not isomorphism classes. For the folded census retain only components with at least two contacts each. Test every family reaching six labels and every quota coloring modulo complement against direct simple-cycle DFS. The SAT comparison samples every 73rd retained array and checks every extra deterministic fixture.
* The census has 11,446 arrays before the component filter and 2,639 after. It checks 30,830 colorings on 3,083 qualifying families. 25 arrays have a feasible selection. All retained arrays have at least two low open sites. Additional fixtures check shared ordinary subpaths, old and repeated labels, more than six children and quota-relative cores. See [receipt](check_fold.txt).
* [check_bank.py](check_bank.py) checks an exterior with lengths 12 and 13 on every pre-filter array. It enumerates all reachable substitution subsets and eligible prefix transitions. For every subset it directly restores each set of still-usable tips and checks every supplied closure. There were 111,285 prefix subsets and 605,552 closures. Additional cases include loss to a visited tip beyond the replaced interval, exact saturation and a deliberately bad 16-cycle. See [receipt](check_bank.txt).
* The separate 16-site test is Level 4. The actual three path-rule obstruction already appears on two tips. The full computed quotient remains distinct from the original graph.

## Imported controls

At V in [the pin list](DependencyMap.md), node v24.22.3 reproduced the outputs of check_pass866.js through check_pass873.js. The receipts through 872 contain additional prose. At M the Python runs of leviathan_high_check, leviathan_mixed_check, leviathan_turn_check, shared_leviathan_check and restart_check matched their receipts. At A the unmodified verify.py reproduced all checks. These runs check stated finite cases only. No effective signed constants, graph-independent census or Lean verification are inferred.

[Separator checks](check_separator.py) compare ordinary packing and hitting masks in 1,420 connected cases, then verify one-joint reduction and 7,157 genuine prefix lifts on the specified atlas and seeded multi-incidence graphs. For all simple support graphs on two through five projected vertices, the fundamental cycles are expanded with explicit interval choices and at most one bank. This checks 882 exterior and 551 interior cycle reconstructions. [Receipt](check_separator.txt). It neither samples the unknown uniform constants nor proves Mader's theorem. The V874–876 and A+ HighRatioDescent receipts reproduced.

[Rooted core tests](check_core.py) check 568 seeded atlas selections and six explicit multi-branch inputs, all 925 subsets of their gate groups, 936 real prefix extensions and 1,244 actual hub-to-hub lifts. [Receipt](check_core.txt). The smaller subgraphs are geometry controls, not minima. Archimedes' check_hub_descent.py reproduced its receipt at 74bf048e.

[Remote-site controls](check_metric.py) check 1,285 reconnections, including 71 with meeting tails off the exterior, 430 equal final contacts and 581 uses of the second exterior. They distinguish 281 short first-block instances from 1,004 cases where that block already spans the required distance. [Receipt](check_metric.txt).

[Passage controls](check_bill.py) check 289 chosen occurrence trees, including 111 branching block nodes, the metric triangle through restored labels, direction budgets, 15,414 segments through 426 panels, 645 cyclic spoke counts in 726 even sets and 147,776 panel groupings. A preliminary check reused number 100 for a block node and an ordinary vertex at height six. The checker now allocates block identifiers strictly above the largest ordinary index. [Receipt](check_bill.txt). The geometric fixtures range beyond the conjectural degree and dyadic exclusions. No estimate is inferred by extrapolating a numerical coefficient.

A's check_label_expenditure and check_spine_retention reproduced at 0468e13b. M's radial_cut_check, shared_leviathan_check and radial_joint_check reproduced at c0931256.

[Exterior controls](check_exterior.py) check 932 two-end hulls, 10,789 greedy span chains including 146 coincident joints, 32,768 repeated-name selections and 220 old-label assignments plus 21 families with five near names each. [Receipt](check_exterior.txt). The graph library calls the two-vertex edge biconnected. The cycle test excludes that convention and treats a bridge only under the explicit bridge rule. Seven local scripts passed in one replay.

[Relative parity controls](check_relative.py) compare direct parity enumeration to a fundamental-circuit basis on 833 systems, including loops and parallel edges. They check 30,484 selections, 41,010 residual paths and 5,003 edge marginals. The explicit 41-site example rejects closing two paths through the same old label to a 32-cycle. In 720 rooted network tests the numerical tours made 3,633 terminal transitions. [Receipt](check_relative.txt). Eight deterministic scripts and the stored RUP certificate passed a full replay.

[Injection controls](check_injection.py) tested 6,211 allocations, 603 switches and 2,016 actual crossing cycles, including 112 aligned intermediate turns. [Receipt](check_injection.txt).

[Scale controls](check_scales.py) include literal arm decomposition, 16,010 selections following shortest high passages, direct graph enumeration against degree-two suppression on 142 small inputs, and 3,604 scalar scale checks. [Receipt](check_scales.txt). The literal three-group host and quotient were also expanded separately by the commands in [ScaleModels §5](ScaleModels.md). Their generated edge files have SHA-256 digests E837A36F2353BBBA77248C0A17BB83A12457E592DEF7F2F5C6DDE83B9C76C7BD and C918CD18A3CD91430B496882B7D6FB499DFFA8F9EF47B4BF675275EA58AC771A respectively. The compact generators are committed. The host's full residual-cycle enumeration without the block-chain shortcut gave the same 14,112 lengths by count and the same maximum and empty dyadic list. Ten local scripts passed.

[General repair](check_repair.py) compared 1,233 complete cycle-length multisets on 640 graphs. [Series repair](check_series.py) checked 458,002 binary split systems, including 124 exact identities, across the 2-connected atlas and synthetic systems. The canonical lift check uses actual projected vertex sequences. Seven synthetic cases admitted a repair missed by the distinct-site matcher. The computations test scope and simultaneous repair, without a claim of minimum graphs. [First receipt](check_repair.txt) and [second receipt](check_series.txt). Twelve scripts passed.

[One-hub controls](check_offsets.py) check 1,398 actual graphs/terminal choices and 16,112 assignments against direct simple-cycle enumeration. [Four-site verification](check_four.py) enumerates every 18-bit array twice. It finds 28,717 qualifying arrays, 429 inclusion-minimal arrays and 30 orbits. Sorting edge masks numerically before testing bit inclusion was an incorrect preliminary shortcut (31 provisional patterns). The retained checker tries all permutations and verifies complement propagation independently. It also tests 10,872 physical paired closures. [Hub receipt](check_offsets.txt) and [four-site receipt](check_four.txt). All fourteen scripts passed together.

[Physical junctions](check_junction.py) enumerates all destination arrays for two through four hubs with a separate check by segment order and orientation. It samples 60 arrays for each of five through seven hubs. The placements, virtual exits and intersecting chains of actual ear interiors are seeded. It tests 369,476 assignments in 926 systems, constructing and independently verifying each of 2,928 spanning choices as a simple path, including 282 skipped-hub joins. [Receipt](check_junction.txt).

[Rail checks](check_rails.py) compare the ambient geodesic bound with exhaustive path enumeration on all 141 connected atlas graphs of orders three through six. They test the connected-exterior bound in 327 actual rail tests, 55 compressed walk systems for the barrier, 700 ordered contact lists with 731 small inversions and 1,000 physical four-jump rotations. [Receipt](check_rails.txt). The initial prose said that two retained arcs were reversed. Both reversed **contacts** run backward in cyclic tip order, all retained arcs run forward. The written order and the four rotations verify the correction. These experiments do not infer an asymptotic bound.

[Adaptive cuts](check_power_mesh.py) examine all words of length four over the six specified axial motions, nine endpoint star flags per word, 2,500 seeded additional lists and three dedicated fixtures. Of 14,167 cells, 1,072 lose provisional reservations, including 985 actually consumed sites. The first coverage check found that the motion family never exhausted a whole long pair without a first advance. Both one-axis fixtures now exercise that branch. There are also 176 explicit splice tests. [Receipt](check_power_mesh.txt).

[Capacity](check_capacity.py) checks all 3-by-3 absent/coarse/fine incidence arrays at capacities one and two. There were 39,366 systems and 76,603 comparisons of minimum covers with maximum assignments. A further 14,720 intervals check concentrating all occurrences on one physical point per box. [Receipt](check_capacity.txt).

[Physical activation](check_activation.py) uses 284 changed paths, planting true two-contact networks with three unit choices in the adjustable links. It tests 254 retained and 284 omitted opposite sections in 4,304 simple lifts with all eight choices. The partial-box example is intentionally invalid. [Receipt](check_activation.txt). The Mabel receipts activation_check, shared_anchor_check, shared_anchor_matching_check, shared_anchor_rank_check, shared_anchor_hub_check and shared_anchor_portal_check reproduced at f1e9df06, with the Astra directory on PYTHONPATH for the cross-branch import. These checks are finite. They do not replace the limiting selection argument.

[Tree tests](check_tree_product.py) checked 1,844 label cuts and 4,352 eligible new-label exits at shortest crossings on 80 seeded hosts. The 278 usable K cuts give 10,126 actual cycles from the full product, including 4,247 retaining a further label and 6,587 with a zero-length joining tail. [Receipt](check_tree_product.txt).

Run `python -B free_pair.py graph.json` on a JSON object with edges as pairs of integer names and optional weights as a map of site names to nonnegative integer masses. Omitted sites have zero weight if that map is supplied. Use `python -B two_lists.py graph.json` with red and blue weight maps instead, observing the vertex caps of the corresponding theorem. The programs report the selected ends and the open supports, trimmed to sites lying on an actual passage using a block test.

[Free-pair tests](check_free_pair.py) run 62 actual inputs, including reversed insertion choices and examples for all four proof cases, and construct 540 physical cycles via independent fans. Reusing the flow helper for multiple queries gave the same counts as the initial version. [Receipt](check_free_pair.txt). [Two-list tests](check_two_lists.py) include the full constructor and designated valid first supports. Twelve of sixteen fixtures use the new opposite-entry branch. Every output had a direct through-marker cycle, independent of the count via the added-edge block. [Receipt](check_two_lists.txt).

[Component prices](check_component_prices.py) examines 816 arrays, including all contact multisets on connected atlas interiors through three sites with two to four labels, 135 seeded examples on four to six ordinary sites and three full ordinary trees. For 15,599 paths it tests 62,676 exit prices. The small folding screen explicitly tests the necessary powered-arm conclusion in place of presuming minimality. [Receipt](check_component_prices.txt).

[Core product](check_core_product.py) checks 1,298 dependent component colorings, two-tree alignment, whole-label choices on a cycle with 32,768 separate components, and 5,678 individual tail cancellations. A real ordered countercontrol uses nonconsecutive labels and fails both attempted outside-label equations. [Receipt](check_core_product.txt).

[Damage tests](check_damage.py) use connected deletions of the 2-connected atlas through order six and random edge omissions on cycles with chords. There were 3,809 completed blocks, 700 newly exposed joints, 4,419 selected ears, 1,609 residual components checked in the original host and 3,484 exact path-site oracles. [Receipt](check_damage.txt). These checks do not certify the upstream asymptotic estimates.

[Fork checks](check_forks.py) exhaust every edge length 1–3 in full trees of heights one and two, and lengths 1–2 in height three. They test 17,122 assignments before the shifted-distance guard and 750 seeded taller trees. They verify the necessary ordered branch choices and both finite probability estimates on the surviving cases. Another 66,420 two-sided charge words have 896,796 shortest opposite-parity tests. [Receipt](check_forks.txt).

[Rigid fan checks](check_rigid_fans.py) examine 369 weighted skeleton systems from the 3-connected atlas, root/edge omissions and wheels. They trace 1,013 internal and 45 external switch paths, including 269 internal switches using the omitted edge, and 2,042 pairs excluded from cooccurrence in the prescribed test. These weights are also used outside the clean network hypotheses. [Receipt](check_rigid_fans.txt).

[Blocker checks](check_blockers.py) test a simultaneous maximal open packing in 691 graphs and compare with the literal one-apex collapse on the remainder. Nine inputs lose the distance exclusion on restoration of the paid sites. [Receipt](check_blockers.txt). No script licenses a new comparison at order N.

[Ages](check_ages.py) uses seeded openings and long private detours alongside a short root route, comparing every price by physical paths. The 1,062 hulls include 90 cross-component shortest routes, 140 compulsory edges and 30 uses of the two-incidence and same-pair rule. Vivian's check_pass915.js reproduced the previous receipt. [Age receipt](check_ages.txt).

[Access table](check_access.py) uses 60 positive-integer weighted exterior networks on four labels, comparing all disjoint approaches and induced hulls at the indicated attainable thresholds. At 1,032 charged hulls there were 21 strict rises. The first draft tested the maximum pair price but skipped the higher threshold required by each previous through-witness. The checker found 35 unlicensed failures and now keeps both thresholds separately. The four-label nonadditive example is checked at both unit and triple scale. [Access receipt](check_access.txt).

[Hanging arms](check_hanging.py) enumerates words on seven sites with zero or a choice of 2, 4, 8. It adds seeded longer lists, with literal realization through a common vertex in 11,701 split cycles. [Hanging receipt](check_hanging.txt). [Peeling tests](check_peel.py) check the contact bound on 6,960 inputs, including 2,558 applicable colorings. A dyadic-free input with three attachments of lengths 2,3,5 requires three colors for the selected pairs. Other sites of this fixture are not assumed full. [Peeling receipt](check_peel.txt).

[Sibling switches](check_switch_depth.py) realize 2,116 physical choices in literal ladders, including 70 even power hits in the violating models. [Receipt](check_switch_depth.txt). [Induction budgets](check_clean_budget.py) check the indicated margins in 820 rows, 22,956 convexity calculations and 980 weighted wheel substitutions, including two saturations. [Receipt](check_clean_budget.txt). [Second packing](check_second_packing.py) checks 875 nonempty first packings. In 323 of them a second packing was needed. It verifies the new forbidden-path rule and the status of second-round sites in the first test. [Receipt](check_second_packing.txt).

[Alphabet controls](check_alphabet.py) verify 3,928 two-difference identities, 40 four-arc identities and 90 weighted strips. [Receipt](check_alphabet.txt). [Weighted path controls](check_weighted.py) check 471 priced anchor paths, 309 with a negative saving available, with 353 component edge tests. Of 2,078 routes through the selected edge, 1,274 use a different contact pair. [Receipt](check_weighted.txt). The finite controls concern the individual inequalities and physical moves, not an exhaustive verification of the general graph claims.

[Shared-center inventory](check_switch_cores.py) checks 6,318 partial assignments at five through seven arms on both models, using all 15,331,734 physical cycles through the center and two different ports, plus the separate same-port pairs. For each spoke, contraction for enumeration is exact because its internal vertices have degree two. The 72 all-bank clauses across the six models are each individually needed. Also 14,416 tests of the private outside-join criterion and 24 alternating-price identities. [Receipt](check_switch_cores.txt).

[Arm packing and reconstructed graphs](check_arm_packing.py) uses 420 synthetic terminal graphs and 1,506 disjoint paths in the forest test. It checks physical degrees, squares and octagons in 54 ring choices and 18 comparisons on Petersen incidences. These are degree-deficient input fixtures. [Receipt](check_arm_packing.txt). [Diagonal menus](check_diagonal.py) tests 500 short options and the two-leg overlap arithmetic, including 40 hub approach checks after removal of the two arm sites. [Receipt](check_diagonal.txt).

[Finite loss budgets](check_puncture.py) tests 300 rows of the explicit estimates, 57,856 partial partitions, 3,150 mass traces and 2,465 separate-route computations at saturated splits. This checks the algebra on stated domains, without a finite completeness inference about the decomposition. [Receipt](check_puncture.txt).

[Full two-neighbor closures](base_closure.py) with [independent checker](check_base_closure.py) enumerate every ordered two-predecessor trace up to four steps, then all possible induced graphs. A second enumeration uses entire neighbor sets and a direct simple-cycle check. Both lists have the same 192 entries. The overall inventory has 477 simultaneous hub-menu types and 19 minimal pairs. [Receipt](check_base_closure.txt). The finite test covers the nonexceptional traces as proved in ClosedBases §§2–4.

[Foot costs](foot_costs.py) and [the independent route test](check_foot_costs.py) check 3,135 candidate arc lengths, 234 retained choices, 46 path bounds and 178 short sums for BeyondSixteen. [Receipt](check_foot_costs.txt). [Repair fixtures](check_repairs.py) use six or eight operated cells with three additional copies, for all eight indicated model types. Each new edge is tested at insertion on every simple return through fifteen. The [receipt](check_repairs.txt) records 565 returns and all four port-type controls. The open paths in these fixtures retain ordinary losses.

[Hereditary counts](check_hereditary.py) verify 36,526 assignment rows, 1,008 physical peeling and reconstruction orders and 200 oriented forest counts. The host fixtures test the order and degree bookkeeping only. Minimality is used in the proof and is never inferred from those fixtures. [Receipt](check_hereditary.txt).

[Private arm scales](rail_scales.py) generate the exact residues for each [checked row](check_rail_scales.py). The proof requires only the supplied single- or double-chain certificates and the separate projection test. The two exceptional rows at 39 in each diagonal table use ordered triple colors. Weighted cycle enumeration on the two five-branch examples checks 13,429 cycles. [Receipt](check_rail_scales.txt).

[Sharp hulls](check_sharp_hull.py) inspects terminal pairs of the connected graph atlas through seven vertices and ten edges, plus 22 equality inputs. In 14,923 hulls, 4,640 admit a first higher path. The 83,860 consecutive-hit steps and the forced equalities were checked. The 32 positive-surplus rows use the exact arithmetic of the block exterior. [Receipt](check_sharp_hull.txt). [Open fan](check_open_fan.py) checks 2,750 optimal pair orders, 19 actual reversals and 41 sharp weighted examples. [Receipt](check_open_fan.txt).

[Joint serial tests](check_joint_serial.py) retain 4,749 dyadic-avoiding products from 8,000 deterministic arithmetic trials, including 3,166 with nonadditivity in the first two rows and columns of the shift array. They check 29,174 clipped complementary intervals and 3,792 comparable-width cases. [Receipt](check_joint_serial.txt). These are arithmetic systems. Independence in actual graphs is proved separately in JointSerial.

[Variation checks](check_variation.py) verify the full increase bound on 366,117 simple paths, with 109,111 price-minimizing paths through at least one site and 55,419 multiple-excursion threshold cases. The unweighted part uses all connected graphs on three to seven vertices in the atlas and all terminal pairs. Weighted and series tests include zero ties and 1,291 recursive substitutions. [Receipt](check_variation.txt). The separate [exchange search](probe_exchange.py) runs on all orders of two through five edges with integer weights, two marked positions on the first path and private copies of corresponding edges. A direct crossing certificate is checked in each of its 283 orders with marked pairs, independently of the integer solver. This bounded search is called by [the cycle checker](check_cycle_variation.py), which also inspects 5,214 cycles, 289 lock charges and 5,646 threshold inequalities. [Receipt](check_cycle_variation.txt).

[The age tool](age_sweep.py) takes a JSON file with integer vertices, s, t and a list of edges with optional positive integer weights. Run `python -B age_sweep.py age_example.json` for a tie and a hanging vertex. [Independent checks](check_age_sweep.py) compare all 427 layers against actual simple paths on 192 graphs, with 1,290 joint access computations. [Receipt](check_age_sweep.txt).

[Rank checker](check_owner_rank.py) tests true network incidence matrices, including 643 qualifying nested rows and 15 with a nonempty correction. The disconnected test uses 193 global forest edges and 456 retained rows, with 696 actual two-sided price checks. [Receipt](check_owner_rank.txt). [The window checker](check_windows.py) enumerates the full interior and exterior products on 637 pairs over 477 windows at the larger threshold. The old strict ratio test does not certify any of these full windows. [Receipt](check_windows.txt).

[Access tree tests](check_access_tree.py) enumerate 36,870 pairs of actual disjoint approaches in 965 small weighted and unit tests, including 16,639 optima. They check 164,120 four-point comparisons, 4,620 local pendant formulas, 5,351 exact geodesic distances and the degree calculation at 227 layers. [Receipt](check_access_tree.txt). A separate preliminary unweighted scan compared the local identity on 36,510 site choices. A large unbounded random arm enumeration was stopped once the proof and the bounded tests above were available. Only the committed domains support the finite test claims.

[Private leaf controls](check_private_leaf.py) test 134 actual owners with varying terminal and branch prices, including 333 eligible two-contact regions and fixed extensions. [Receipt](check_private_leaf.txt). The fixtures test contact geometry, without asserting that the private regions have full degree.

[Spread checks](check_spread.py) exercise 4,164 five-leaf groups, including 3,610 far tips, six literal path-with-tree examples and 1,586 terminal pairs on small dyadic-free fixtures. The abstract groups check the order and stopping count only. [Receipt](check_spread.txt). [Band checks](check_moving_slabs.py) include 1,647 bands, 2,185 right exits, twelve first-hit reversals in an actual repeated-contact example and 996 numerical margin rows. The direct first-hit count supersedes an earlier two-exit ordering test. [Receipt](check_moving_slabs.txt).

[Packing controls](check_slab_packing.py) check 1,648 integer margin rows, then a physical three-rail network with one shared return per rail. Degree-two subdivisions are present. Weighted suppression for the cycle audit preserves all 3,486 cycles. Direct unit-edge enumeration gives 84 terminal paths. For 81 disjoint exits the tests include 4,212 same-rail and 8,748 different-rail distances between samples and four cover-to-tree calculations. [Receipt](check_slab_packing.txt). These are small-scale geometric controls. They do not instantiate the large numerical threshold or certify the finite input from Astra.

[Two-level controls](check_two_levels.py) enumerate the 2,322 allowed ordered pairs of link graphs on five rail names, 28 physical lists and 506 physical cut tests, including 6,687 first hits and 128 failures of an uncorrected direct bound. [Receipt](check_two_levels.txt). [Arm controls](check_star_spread.py) enumerate proper menus at 324 hub pairs on 108 artificial return cores, 1,301 fixed-arm combinations and 1,400 exact signed thresholds. [Receipt](check_star_spread.txt).

[Restoration controls](check_restored_star.py) include 2,525 avoidance tests, 55 positive changes of minimum, 1,201 true three-contact caps, 5,651 access-tree lists and 200 integer arm-scale checks. [Receipt](check_restored_star.txt). [Prescribed rows](check_prescribed_pair.py) include 281 rows, 432 true least crossings, 816 physical deletions with restored incidences and all 33,864 simple support graphs on three through six labels. [Receipt](check_prescribed_pair.txt). The topology checks include graphs with forbidden cycles and low sites. They audit the exact preconditions of the local comparisons, not the uniform signed inequalities themselves.

[Ladder tests](check_ladder_loss.py) include 118 greedy cycles, 120 synthetic ladders up to 175 rungs with 4,661 coincident tips, and 1,465 literal simple cycles after changes. Of these 566 use more than one change. There are 461 deep and 1,662 shallow replacements. The last family also checks 2,919 cycle prices in quadratic long-path examples with missing degrees. [Receipt](check_ladder_loss.txt).

[Returned-mark tests](check_returned_marks.py) include 960 paths, 1,282 side suppressions, 5,011 projected cycle bounds, 102 visits to the opposite contact within a final side and 55 real shortenings. The 2,000 chain arithmetic tests concern the block sum and excluded costs only. [Receipt](check_returned_marks.txt). These checks are at small physical sizes. The uniform price constants, dyadic-free comparison class and large-scale thresholds are separate hypotheses.

[Paired-rung controls](check_paired_rungs.py) check 31,200 simultaneous paths with 103 coincident tips, 144 real closures and 18,657 integer grid targets. [Receipt](check_paired_rungs.txt). [End-access controls](check_apex_sections.py) include 1,114 genuine one-edge bypasses, 240 paired returns, 52,000 offer-image pairs, 21 periodic spacing selections and 249 exact exponent margins. [Receipt](check_apex_sections.txt).

[Common puncture controls](check_punctured_circ.py) include 274 demands with 2,901 paths, 4,047 deletion sets, 3,848 failed folds, 1,594 opened dyadics and 540 incidence comparisons. [Receipt](check_punctured_circ.txt). An unordered neighborhood sample initially varied with Python hash randomization. The saved version orders its samples and the receipt was reproduced at hash seeds 1, 89 and 352. These tests concern topology, arithmetic and disjointness. They do not establish the uniform matching and activation inputs.

[Hub controls](check_hub_repair.py) compare all 2,592 three-state choices on six actual graphs to literal contractions and cycle enumeration. The search checks 816 seeded or unseeded least closures. In [one graph](hub_escape.json) no shortcut-only edit works but the three adjacent folds 1,2,3 do. In [another](hub_blocked.json) no mixed assignment passes. Its [134 rejection cases](hub_blocked_proof.json) are rebound to the actual graph in the checker. Both tests retain the stated control degree floor only. A separate explicit cross-path expansion has 262 through paths and 1,555 cycles. The exact interval tests cover 741,699 pairs of prices or intervals, 194 gate pairs and 1,202 unary tests. [Receipt](check_hub_repair.txt).

```text
python -B probe_hub.py
python -B hub_repair.py hub_blocked.json --control --certificate replay_hub.json
python -B hub_repair.py hub_escape.json --control
python -B saturated_repairs.py --cycle 9 --cap 13 --ratio 1000000
python -B check_hub_repair.py
```

The interval description records repeated positions compactly. The extreme cases are verified by endpoint arithmetic, without expanding a graph of quadratic order in the top price. The explicit smaller expansion is separate. The Python search for small cycles fixes seeds and is not an exhaustive search over cores.

[High-cut controls](check_high_cut.py) generate all 33,186 degree-five assigned equality tables through three nonroot components up to the single root-label swap. The two-sided screen retains 2,566. Separate near-equality samples give 381 further admitted tables. The fuller geometric tests on 723 instances include 18,124 cuts on the collapsed and split graphs together and 12,531 distinct-label spanning tree choices after two prohibitions. Also checked 21,099 arithmetic prefix bounds with enough available unit increases and 240 exact exponent rows. [Receipt](check_high_cut.txt). The tables are incidence models only. The clock test isolates the price arithmetic, with no postulate that a particular high-degree graph exists.

## Price access and reopening

Run `python -B check_price_access.py` for the 995 connected nontrivial atlas graphs through order seven at every terminal pair and price cut. Among 65,840 cuts there are 43,455 mixed generator splices and 22,385 fully covered cases. `python -B check_early_bank.py` integrates 500 adaptive depth-eight trees exactly, tests the reflected grid with actual interruptions on both sides of a dyadic, and checks 100,000 integer orientations including reverse and immediate exclusions. See [access](check_price_access.txt) and [bank](check_early_bank.txt) receipts. These finite controls test the counting and geometry separately from the unbounded uniform comparisons.

## Puncture and path geometry

Run `python -B check_boundary_ball.py` for 916 proper nonempty deletions, apex access and 29,000 radial separations. [Receipt](check_boundary_ball.txt). `python -B check_chord_orders.py` classifies every order on a complete four-bin instance and checks the three positive reconnections on 900 instances. [Receipt](check_chord_orders.txt). `python -B check_mesh_cover.py` checks separated ranks and the second deletion on 27,136 synthetic surviving links. [Receipt](check_mesh_cover.txt). The ordered lists implement the price and span comparisons only. None of these programs checks the entire unbounded angular transfer.

## Restoring rigid complements and terminal protection

Run `python -B check_rigid_reset.py` for 1,391 marker choices with a distinct selected link in the 52 eligible atlas skeletons through order seven. This checks the one-block, two-block and two-shore constructions, including a singleton shore, plus 4,000 arithmetic samples. [Receipt](check_rigid_reset.txt). Run `python -B check_puncture_linkage.py` for residual interval bounds, ranks, deletion certificates and whole supports on the connected atlas graphs of orders three through six and 24 additional deterministic graphs. Includes 250 rational exponent checks. [Receipt](check_puncture_linkage.txt). The tests do not assume any of the finite graphs are original minima.

## Block volume

Run `python -B check_fork_volume.py` for every cubic-ended marker on all eligible rigid skeletons of order through seven. For each of 277 incompatible pairs the program changes orientations, checks 2,256 choices of ends, leads and identifications and independently tests a depth and index encoding on 25,449 abstract nodes. [Receipt](check_fork_volume.txt). Run `python -B check_local_blocks.py` to test projected obstructions on 926 blocks in the connected dyadic-free order 4 through 7 atlas graphs with all cuts of one to three sites. It checks 6,448 folds away from the projected hitting sets and 16,384 transitions through the occupied-end constructions, with separate incidence-budget controls. [Receipt](check_local_blocks.txt). The last two controls use abstract counts or synthetic unit paths, with no minimum-degree assertion. No asymptotic or induction claim is inferred from their size.

## Incidences across blocks

Run `python -B check_joint_blocks.py` for 679 nonempty block lists on the connected atlas graphs of orders three to six and four families of windmills with up to 50 blocks at one site. The tests include 2,673 projections to distinct sites in their respective blocks and 2,113 realizations of the target closing, checking that no exterior component can serve two different selected blocks after the connected cuts. [Receipt](check_joint_blocks.txt). These are geometric tests only.

## Narrow forks and two translated menus

Run `python -B check_narrow_forks.py` for all 16,475 attainable height, leaf count and binary rank states counted across depth caps 1 through 11, all 4,097 nonempty ordered pairs of compatible price sets on 1 through 8, and 140,192 endpoint tests near powers and inside the price range. [Receipt](check_narrow_forks.txt). Run `python -B check_mixed_twins.py` to check 831 simple cycle reconstructions on 277 three-edge cuts at the eligible atlas markers through seven vertices. There are 378 with a nonzero common stem. For nested measured and restored sets on prices 2 through 6, the program checks all 1,970 ordered pairs allowing every one-use test. Of these 921 would be rejected by a spurious double use of the contact. All 1,409,375 length-eight reference lists with steps zero through two, no adjacent zeros and all allowed stem lengths satisfy the multiplicity bound. [Receipt](check_mixed_twins.txt). The arm substitutions use synthetic paths. These checks make no degree or order-minimality claim.

## Independent pairs of crossings

Run `python -B check_shared_crossings.py` for 1,000 lists with ties and skipped price levels, 97,320 simple cycles with variation on an end arm and 25,952 with variation on a crossing. The graph checks use both tracks, the shared center once, and all crossing pair choices on the sampled short chains. On 32 larger synthetic price instances at q equal to one million with 16,000 toggles each, the program reconstructs actual indices and the residual interval offset giving a cycle price of 2³¹. It recomputes that length from individual rival costs and track gaps. These instances use an adaptive gap width, with 496 separate exact rational checks of the coarser proof constants. [Receipt](check_shared_crossings.txt). The large instances are arithmetic, and no synthetic graph is offered as a strict full-degree test.

## Open stars and two disjoint passages

Run `python -B check_ordinary_volume.py` for connected atlas graphs of orders four through six with one to three chosen marks. This checks 1,403 clean sides, 8,896 sides with an exterior incidence, 649 eligible pairs with choices of open material and direct edge, and no eligible piece in 643 completed 3-connected hosts with three marks. It also checks 500 joins of paths through two synthetic bodies with zero through four joining edges. [Receipt](check_ordinary_volume.txt). The finite graphs need not be dyadic-free. These tests isolate geometry and accounting.

## Equality in the path payment

Run `python -B check_two_branch_length.py` for 21,844 ordered loss lists of lengths one through seven with each extra loss zero through three, 105 sampled runs around dyadic thresholds with 43,816 exact price reflections and 136 uncovered windows, and 722 stopping thresholds in 240 adaptive decision trees. Every lost window was near an interruption. [Receipt](check_two_branch_length.txt). These finite checks exercise the arithmetic and bit count only.

## Arm supports

Run `python -B check_common_arm_intervals.py` for eight synthetic three-level trees of private paths. It checks 5,824 individual common lengths by actual simple paths and 4,608 deletion sets on the trees, along with 23,437 successive exact integer sumsets for the interval bootstrap. [Receipt](check_common_arm_intervals.txt). These tests do not assert that the example arms are full ordinary bodies.

## Arbitrary targets

Run `python -B check_typical_pairs.py` for 1,952 centroid selections, 18,832 actual joins of paths at independently chosen attachment ports on small synthetic bodies, 25,600 occurrence records, and 56 exact storage inequalities above both size thresholds. [Receipt](check_typical_pairs.txt). At \(C_\alpha=20,\ K=4\), \(K^4/H\) alone can be arbitrarily small while the reserve exceeds \(H/4\) positions. The program retains four such controls. The proof explicitly requires \(K^3\ge8C_\alpha\) as well. The samples have no comparison or cycle-avoidance qualification.

## Cut distances

Run `python -B check_cut_balls.py` for all 1,023 nested pole pairs in a synthetic binary tree with real leads, 7,673 short mass lists, 560 skewed reference segments with 71,767 retained starts and 127 misses, and 101 nonempty integer windows under the uneven sumset test. [Receipt](check_cut_balls.txt). The binary example tests distances only.

## Physical price example

Run `python -B check_phase_tree.py` to generate the literal 98,512-vertex and 492,388-vertex instances, reduce each from its raw edges, and check equality of the entire terminal menu with the separate formulas. The verifier reports girth five, degree-two runs through two and no dyadic. For the larger instance the order splits into 328,124 bivalents and 164,264 trivalents, with 574,520 edges. The cycle maximum is 33,796 and the 695 terminal prices range from 48 to 16,898. Three larger parameters test only the integer recursion. The negative phase produces the rejected power 64. [Receipt](check_phase_tree.txt).

To keep the actual larger instance on disk, choose a fresh output path and run

```text
python -B phase_tree.py example.edges
python -B phase_verify.py example.edges
```

The plain LF edge stream has SHA-256 `36ea9347f5c121ec3afe83585bdee363b2845e6fe66f9f2853c26f1e66a74a57`. The verifier has no code dependency on the generator. Its result concerns only the supplied graph. An earlier design with triangles instead of five-cycles gave 492,336 vertices and a longest bivalent run of three. The saved design improves both girth and the low-site chain bound.

## Cycles in the whole graph

Run `python -B check_trapped_product.py` for every incompatible pair across the eligible 2-connected atlas bodies on four through six sites with two chosen ports. In 495 cases all 1,077 tested cycles stay in the original body after an exterior path is installed. Adding one missing interior incidence breaks the bound in all 495 controls. A separate 500 abstract trees with 46,430 nodes test the two-child order cutoff. [Receipt](check_trapped_product.txt). These are topological and counting checks only.

## A finite residue table for all-level service

Run `python -B check_full_phase.py` to verify the whole 128-symbol word, both 256-point sum covers, 12,420 ordered low-price center separations, 4,761 two-branch center tests, 32,631 opposite-color checks, 65 high targets and 262,144 rounding trials at the first grid size. [Receipt](check_full_phase.txt). The 179 equal-power controls use level distances through 30 and the proof extends that bound. This certificate is arithmetic. The large graph is specified recursively in FullPhase.

## Exterior repair of the all-level example

Run `python -B check_phase_repair.py` for 355 exact integer endpoint checks on 71 grid sizes, four full branching periods and 560 examples of the exterior distance and component bound. [Receipt](check_phase_repair.txt). This tests the arithmetic of (1) and (2) independently of graph generation.

The same repair control now tests 355 single-arm endpoint values and 40,005 pairs of original bags across five tree-ball radii for the decomposition in RepairLocality.

## Long edges inside selectors

Run `python -B check_long_repairs.py` to enumerate all 512 six-cycle chord sets, checking that the seven square-free augmentations all leave at least two internal sites at degree two. It also checks 2,000 interval packings with the actual coordinate savings and first overshoot bound. [Receipt](check_long_repairs.txt).

## Ordered lists of owners

Run `python -B check_owner_orders.py`. Of the 24 rectangle permutations exactly eight fail to reconnect. Only two have both rows increasing. Among 720 orders of a two-by-three array exactly 36 pass all the required exclusions, none in equal row order. The script also verifies six rectangle-free incidence sets. [Receipt](check_owner_orders.txt).

Run `python -B check_paired_rectangles.py` for all 4,480 interleavings and orientations of two individually failing rectangles on disjoint owners. Exactly 1,536 reconnect the entire route, and four interleavings succeed for all 64 internal orders. [Receipt](check_paired_rectangles.txt).

Run `python -B check_owner_cycles.py` to check the explicit 27-incidence SAT witness in OwnerOrders §5. Its 1,023 nonempty supports exhaust all admissible one-ear-per-owner switches since the underlying graph is cubic. The smallest of the 62 connected switches has ten occurrences. [Receipt](check_owner_cycles.txt).

Run `python -B check_owner_choices.py` for 6,485 positions with 8,639 matched pairs, 107 rectangles tested for four distinct original positions, and 200 exact subset-sampling identities. [Receipt](check_owner_choices.txt).
