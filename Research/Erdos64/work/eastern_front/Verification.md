# Verification record

## 28 December 2026 UTC

The [28/15 proof](unification/Density.md) is written mathematics with finite computational dependencies. Three independent reviewers within this session reported no substantive defect in the combined argument. This is neither a graph-level Lean verification nor an independent rebuild of all cited historical dependencies.

Run `bash unification/replay.sh` in this directory with Python 3.10 or newer and a C++20 compiler. The combined replay matched all seven receipts. The new density checks cover dual-end words, 2,874 candidate clean paths, selected arithmetic cases and 98,400 small two-site packing tests. The remaining four receipts cover the tree-repair example, cut flips, the incidence forest and cut probabilities, and center splitting. The large boundary example is tested by counting and by checking the unsubdivided base. The [Pass 404 corollary](unification/Pass404.md) uses cited written theorems.

## 27 December 2026 UTC

* Recomputed the $19/10$ charging inequalities and the $17/9$ proof including the exact slack identity. See [the proof](review/AliceAudit.md). The argument for the general graph is written mathematics.
* The finite replay checks every protected position on all eligible paths and cycles of orders through 180. Counts are 10,800 path cases, 10,797 cycle cases, 240 choices of reserved endpoint, all 15 local load vectors, and all 89 allowed 11-cycle masks including the empty mask. Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -B review/check_packing.py | diff -u review/check_packing.txt -
python3 -B ../reviewer/least_density_cycle_witness.py 5 11
```

The independent predecessor script prints `5 1 0 []` and `11 3 1 [0, 1, 4]`. Both outputs were reproduced. The counterexamples at 5 and 6 in the new script concern proposed stronger packing rules only.

* Lean 4.38.0-rc1, compiler 4b0b4e960f459d46bcc702df65fcda065cba602f, mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b. The standalone [accounting module](Lean/Eastern/Accounting.lean) verifies the final identity, bounds and local arithmetic **from the listed hypotheses**. The six roots in the initial check report only propext, Classical.choice and Quot.sound. This checkpoint does not yet derive the counting hypotheses in Lean.

```sh
cd Lean
lake build Eastern
lake env lean Check.lean
```

## Concatenation check

[Marked triples](projection/MarkedTriples.md) was checked for pairwise privacy, exact lifted lengths and the interval hitting inequality. The maximal family on a path is bounded by the packing number, while the hitting argument specifically needs the earliest-finishing greedy rule. At one owner use at most **one** eight-edge route. In the cycle case the deletion of a triple can leave an empty path and the inequality still holds. Lean root `Eastern.markedBound` checks the counts from these inputs with the same three standard axioms.

## Projection and witness checkpoints

The direct four-edge changes in [Spokes](incidence/Spokes.md) and the independent [three-terminal choice](review/Flexible.md) both give $26e\le49n$. The former is accompanied by a Lean arithmetic check. The later [local argument](projection/LocalProjection.md) gives $43e\le81n$ by a written reduction and a finite calculation. In addition to running its Python verifier, the second replay builds an interior graph for each surviving word and looks for seven-vertex simple paths by depth-first search. Its vertices exclude the free contacts at both ends. Those contacts make the physical length eight. The two programs use different ordering and pruning, so their intermediate counts differ. Both exclude all 16 residual rows. The C++ replay also checks the numerical unowned cases. From this directory run

```sh
python3 -B projection/verify_local.py | diff -u projection/verify_local.log -
c++ -std=c++17 -Wall -Wextra -Werror -O2 projection/check_routes.cpp -o check_routes
./check_routes | diff -u projection/check_routes.log -
(cd Lean && lean ../incidence/Spokes.lean)
```

The [flexible projection refinement](projection/FlexibleProjection.md) is an analytic proof of $17e\le32n$. It uses the binary count on a label admitting all three pairs. This improvement is independent of the finite check above.

The Lean project now also covers the layer partition, degree identity, decomposition into components, witness assignment, its multiplicity bound, and localization at double witnesses. See [Minimum.lean](Lean/Eastern/Minimum.lean) for the current comparison assumptions. The first six arithmetic checks and the additional roots can all be rerun using the Lean commands above.

## Whole components

[WholeComponents.md](WholeComponents.md) is a self-contained written proof of $15/8$. Independent adversarial reviews covered the owner grouping, two-component losses, single-path exception and physical privacy. The count in [Grouped.lean](Lean/Eastern/Grouped.lean) checks the double-owner cases, the two local bounds and the final summation from their graph inputs. It makes no claim that the existence of those inputs has been formalized. The Lean commands above also now check [protected packings on arbitrary connected sets](Lean/Eastern/Piece.lean) and [two- and four-edge projections](Lean/Eastern/Routes.lean) as graph theorems. All listed roots passed the axiom check with propext, Classical.choice and Quot.sound only.

## Second remainder count

[StrictGap.md](StrictGap.md) checks the first and last seven positions of the fully marked path, treating orders 14 and 17 separately. Every route through two owner contacts in the exceptional seven-site word has interval lengths summing to four, two more edges at the owner and two at the free terminals. Every label of weight two allows all three endpoint choices.

[Strict.lean](Lean/Eastern/Strict.lean) checks the local arithmetic and both sums including the integer saving and cycle-rank terms. The regular build and axiom commands now check 27 roots. They do not formalize the path argument at length eight or the binary projection choice.

## Two routes to 58/31

The forest-cover proof uses the tree intersection property on a family of three-site paths. The counted degree of a deleted marked site is at most two in the cubic subgraph. A deleted unmarked site may have degree three. For the two-hole exception the original checker constructs the routes from two intervals and a possible owner. A separate [DFS](projection/independent_tree.py) generates the full interior graph and explores all simple paths of length six. All five order-11 words and all nine order-14 words admit at least two different suitable triples of sites. The [other proof](incidence/EndpointExposure.md) has a further suffix filter, leaving seven words, and uses its own verifier. These computations test local words only.

~~~sh
python3 -B projection/check_tree_cover.py | diff -u projection/check_tree_cover.log -
python3 -B projection/independent_tree.py | diff -u projection/independent_tree.log -
python3 -B incidence/check_tight.py | diff -u incidence/check_tight.txt -
(cd Lean && lean ../projection/TreeCover.lean) | diff -u projection/TreeCover.log -
(cd Lean && lean ../incidence/EndpointExposure.lean)
~~~

All passed. These last two Lean files verify arithmetic from hypotheses. The graph arguments and enumeration are separate.

## Graph-level uniform routes

[Standard.lean](Lean/Eastern/Standard.lean) derives the comparison used in this project from unrestricted least order and then least edge count. It also constructs a lexicographic minimum from any finite counterexample. [RouteUniform.lean](Lean/Eastern/RouteUniform.lean) proves the flexible uniform projection budget for labels of two or three distinct terminals and any common length $2^{d+1}$. The proof in Lean includes binary selection, uniqueness of selected pairs, physical cycle lifting, a comparison with one exceptional vertex by gluing copies, and the large-terminal-set alternative by counting interior sites. The [binary proof](Lean/Eastern/RouteBinary.lean) and [gluing proof](Lean/Eastern/RouteWedge.lean) credit the preceding campaign work they adapt.

The complete build and axiom audit passed on 37 roots, with only the standard axioms. These are graph theorems about a supplied family of private routes. Building each family used in the strongest coefficient is a separate proof obligation.

## Projecting through the zero layer

The [zero-layer count](ZeroLayer.md) passed independent review, including the zero-loss mixed pair, and six arithmetic roots in [ZeroCount.lean](Lean/Eastern/ZeroCount.lean) passed the main project build and axiom audit. The additional [chain proof](review/ZeroChains.md) charges direct routes simultaneously with the marked packing at the specified common length. The endpoints at depths two and three on opposite arms are counted by distance along the indicated paths. The block replay checked 5,781 contact subsets. The arithmetic replay printed six roots, all with the three standard axioms.

~~~sh
(cd review && bash check_chains.sh) | diff -u review/check_chains.txt -
python3 -B review/check_blocks.py | diff -u review/check_blocks.txt -
~~~

These hand proofs still depend on the earlier finite single-path verification. Lean has not verified all their graph inputs.

## Alice's complete graph theorem

**End-to-end Lean proof, 27 December 2026.** [Density.lean](Lean/Eastern/Density.lean) now proves `Eastern.Standard.alice` with the single mathematical hypothesis `Standard G` on an arbitrary finite simple graph. The conclusion is $9|E(G)|\le17|V(G)|$. The comparison quantifies over every other finite simple graph, regardless of degree cap. The witness, packing and projection data are constructed in the proof. The stronger local conclusion `Eastern.Least.alice_data` records both projection slacks and the number of vertices with zero high neighbors. The existence implication `Eastern.Counterexample.minimum_with_bound` begins with an arbitrary counterexample and produces a standard minimum with the bound.

[BasePacking](Lean/Eastern/BasePacking.lean) distinguishes a lost length-two site from a blocked triple endpoint. A double witness accounts for exactly two contacts in each of its pieces. The packing protects one blocked site when present, then injects the unusable triples into the remaining blocked sites. [Reserve](Lean/Eastern/Reserve.lean) chooses the centers and proves the new triples disjoint, unblocked and correctly counted.

~~~sh
cd Lean
./verify.sh
~~~

The [axiom log](Lean/Check.log) covers 52 theorem roots at this checkpoint. The [replay](Lean/Replay.lean), adapted from Clarence and Vivian, traverses types and proof bodies and submits the dependency map to an empty kernel. The [receipt](Lean/Replay.log) shows 16,415 constants, no unsafe or partial declarations, and only propext, Classical.choice and Quot.sound as axioms. This result formalizes the multiplicative $17/9$ bound, independently of the additional finite saving and later written improvements.

## Endpoint choices and the zero layer

The [endpoint selection proof](Lean/Eastern/Parity.lean) permits different pairings in different states and requires exact counts at each terminal. The zero state occurs exactly once. The binary moment bound, the operation of combining disjoint regions, and the pentagon and quartet arrays are in the replay. The two specific physical examples in [Configurations](parity/Configurations.md) are checked separately by a direct Python enumeration.

~~~sh
(cd parity && python3 -B check_configurations.py) | diff -u parity/check_configurations.log -
~~~

[LayerZero](Lean/Eastern/LayerZero.lean) checks the length-two bound after adjoining a subset of vertices with no high neighbors, including the exact weight identity, boundary inequality, Hall condition and near matching. The latter is an injection into neighbors plus unused slots. It need not pair vertices symmetrically. The [receipt](Lean/Replay.log) at this checkpoint covers 65 roots and 16,594 constants, with the same three standard axioms.


## Endpoints and equality in the forest cover

The two $144/77$ arguments rely on different estimates for the number of unmarked vertices. [EndpointDeficit](review/EndpointDeficit.md) first exposes marked ends on paths with positive packing deficit. [ForestChains](projection/ForestChains.md) deletes only zero vertices on cycles before taking a forest hitting set. This avoids an additional charge for losses of marked endpoints. The eligible routes at the end of the two arguments use exactly six edges between sites and two more high contacts.

[CoverEquality](projection/CoverEquality.md) retains the deficits in the hitting count. I checked the gap argument, the order of the runs, the single path exceptions, and the final three simultaneous choices of a pair using the short clean path. The three are alternatives in one label. In particular the six-edge route from site 5 to the clean end goes through site 4 and the owner, and then through the whole clean path starting at its opposite end. Two coinciding assigned high ends would already yield an octagon.

~~~sh
(cd review && python3 -B check_endpoints.py) | diff -u review/check_endpoints.txt -
(cd review && bash check_deficit.sh) | diff -u review/check_deficit.txt -
(cd Lean && lean ../projection/ForestChains.lean) | diff -u projection/ForestChains.log -
(cd Lean && lean ../projection/CoverEquality.lean) | diff -u projection/CoverEquality.log -
~~~

These replays matched, including all 524,286 nonempty marked words up to length 18. The word experiment tests the exposure lemmas proved on paper for arbitrary paths. The Lean proofs verify arithmetic under the graph hypotheses, and are separate from the full graph theorem in the main replay.


## Packing on arbitrary trees

[TraversableArms](review/TraversableArms.md) has a Python check of the residual tuples and the last three-terminal label, and a separate Lean arithmetic proof.

~~~sh
(cd review && python3 -B check_traversable.py) | diff -u review/check_traversable.txt -
(cd review && bash check_traversable.sh) | diff -u review/check_traversable_lean.txt -
~~~

Both matched. The independent [VirtualZeros](incidence/VirtualZeros.md) and [DualRoot](incidence/DualRoot.md) arguments use a finite verification of an inductive claim. I checked the passage from child states to the parent against the packing definition. The exposure mask describes what some optimal packing can leave unused, with different optima allowed for different paths. Two exposures from different children can therefore be combined. Costing the three central vertices of a possible star uses the gain at the center and at its two children. For an additional dual root the bonus is available exactly when that vertex is itself an end of an ordinary marked packet or star in the exhibited packing. A direct seven-vertex path gets no such bonus.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic incidence/check_virtual.cpp -o /tmp/check_virtual
/tmp/check_virtual | diff -u incidence/check_virtual.txt -
/tmp/check_virtual --dual | diff -u incidence/check_dual_root.txt -
(cd Lean && lean ../incidence/VirtualZeros.lean && lean ../incidence/DualRoot.lean)
~~~

All matched or passed, including 432,968 unrestricted and 856,718 restricted transitions in the dual run. The proof of the recurrence and its interpretation are written. The C++ checker verifies the final score inequalities on the finite transition table for the induction over arbitrary heights. The two Lean files verify conditional arithmetic using the graph estimates. They are independent of the complete proof of Alice's coefficient. The two-edge inequality used to handle isolated vertices of the zero layer is in the main kernel replay.

Supplementary checks for [AllOwners](incidence/AllOwners.md) and [FortySeven](review/FortySeven.md) also passed with the pinned toolchain.


## The threshold $43/23$

Two independent tree estimates reached this coefficient. [PhaseTree](incidence/PhaseTree.md) preserves a forest consisting of every site piece and one attachment per piece when choosing a spanning tree. This is what lets the induction track the assigned endpoints even after cuts. The restricted run now explicitly requires the recorded bound of $-3$ when there are at least five blanks. [TwoScores](review/TwoScores.md) instead uses a separate estimate for arbitrarily many blanks with a different endpoint convention. It gives a slightly smaller rank saving. I reviewed the physical state definitions, the end-of-piece and dual-root calculations, the short double groups and the separate summations.

~~~sh
(cd incidence && g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_phase.cpp -o /tmp/check_phase && /tmp/check_phase) | diff -u incidence/check_phase.txt -
(cd review && g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_two_scores.cpp -o /tmp/check_two_scores && /tmp/check_two_scores) | diff -u review/check_two_scores.txt -
(cd Lean && lean ../incidence/PhaseTree.lean)
(cd review && bash check_two_scores.sh) | diff -u review/check_two_scores_lean.txt -
~~~

Both sets of finite certificates and both conditional Lean arithmetic proofs passed. For the further [clean classification](parity/Clean.md) the first check reduces the word list to 31. In 19 cases the second prints path realizations that certify a higher cost. The binary moment test counts endpoint incidences, so it permits a free terminal to repeat across sites. A six-edge interior path whose two ends met the same high vertex would itself close a physical octagon.

~~~sh
(cd parity && g++ -O3 -std=c++20 -Wall -Wextra -pedantic clean_candidates.cpp -o /tmp/clean_candidates && /tmp/clean_candidates | python3 -B check_clean.py) | diff -u parity/check_clean.log -
~~~

The replay matched. The short list describes necessary conditions for equality and includes no existence claim.


## Passing $43/23$

[EqualityTree](incidence/EqualityTree.md) filters the inductive table by equality and adds owner distance and seven-site path information. There are 105,541 and 300,479 refined transition checks at one and two duals respectively. Reviewed the path exclusion on the remaining six blanks. [CutClosure](projection/CutClosure.md) and [Transfer](parity/Transfer.md) both use that strictness. The following replays all passed. The standalone Lean modules concern conditional arithmetic. The finite computations certify local facts only, alongside the written graph proofs.

~~~sh
(cd incidence && g++ -std=c++20 -O3 -Wall -Wextra -pedantic check_equality.cpp -o /tmp/check_equality && /tmp/check_equality) | diff -u incidence/check_equality.txt -
(cd Lean && lean ../incidence/EqualityTree.lean)
(cd Lean && lean ../projection/CutClosure.lean) | diff -u projection/CutClosure.log -
(cd Lean && lean ../parity/Transfer.lean) | diff -u parity/Transfer.log -
(cd review && python3 -B check_transfer.py) | diff -u review/check_transfer.txt -
~~~

Two independent reviews found no defect in Transfer. See [the audit](review/TransferAudit.md) for a detailed account of the checks of the protected paths and sites. The simultaneous deletion argument uses only one color class at a time. The promotion argument uses a separate projection. The estimates require no independence across these two tests.


## Second witnesses and the next tree score

The following replays passed. I checked the assignment tie-break, the two contacts on a shared witness, the possible extra loss of a spoke at a second deleted terminal and the separate role of the four-terminal parity gain. The local replay uses 79 ordinary patterns and one exceptional configuration after symmetry and distance exclusions. The next tree certificate has 2,483,512 and 6,726,589 transition checks. The graph proofs in [SecondWitness](review/SecondWitness.md) and [NearTree](incidence/NearTree.md) remain separate from the arithmetic Lean proofs.

~~~sh
(cd review && python3 -B check_witness.py) | diff -u review/check_witness.txt -
(cd review && bash check_witness.sh) | diff -u review/check_witness_lean.txt -
(cd incidence && g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_NEAR check_equality.cpp -o /tmp/check_near && /tmp/check_near) | diff -u incidence/check_near.txt -
(cd Lean && lean ../incidence/NearTree.lean)
~~~

## Separate packings and the supplying owners

The following replays passed. In addition to the arithmetic Lean scripts they cover 101,200 transitions with simultaneous information on separate packings, the interval hitting tests and 10,511,669 and 29,532,179 refined transition checks at deficit six. I checked the covering order in the separate-packing table, the distance-six pairs of second sites in the mixed-double cases and the choices preserving the charge of deleted owners in SupplierShift. In particular a request for two protections has distinct targets.

~~~sh
(cd incidence && g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_separate.cpp -o /tmp/check_separate && /tmp/check_separate) | diff -u incidence/check_separate.txt -
(cd Lean && lean ../incidence/SeparatePacking.lean)
(cd review && python3 -B check_intervals.py) | diff -u review/check_intervals.txt -
(cd review && bash check_depth_six.sh) | diff -u review/check_depth_six.txt -
(cd review && bash check_intervals.sh) | diff -u review/check_intervals_lean.txt -
(cd Lean && lean ../projection/SupplierShift.lean) | diff -u projection/SupplierShift.log -
~~~

The interval and exposure proof uses the [independent checks on clean words](parity/Clean.md) and the comparison in [SecondWitness](review/SecondWitness.md). The 157/84 estimate is independent of the latter comparison.

## Joint estimate

Two independent reviews of [Blend](parity/Blend.md) found no defect. Both checked the overlap of the two deletion accounts, the blocked contact count and parity at equality in the forest exposure estimate. I replayed all eight conditional integer arithmetic theorems including the case of a positive-rank group. No graph classification is inferred from these arithmetic statements alone.

~~~sh
(cd Lean && lean ../parity/Blend.lean) | diff -u parity/Blend.log -
~~~

## Finite saving verified from the graph hypotheses

The graph-level extension in [Terminal.lean](Lean/Eastern/Terminal.lean) uses simple projected graphs, keeps the final two vertices of the peeling order, and proves that there are still two terminals after deleting double witnesses whenever the high set has size at least two. For the smaller high sets it uses the disjoint second neighborhoods. This proves $9e+23\le17n$ unconditionally at an unrestricted order and size minimum. I ran the full [verification script](Lean/verify.sh). The 74-root [kernel replay](Lean/Replay.log) passed for 16,668 transitive constants with no unsafe or partial constants and only propext, Classical.choice and Quot.sound. The graph-level proof of the strengthened coefficient $114/61$ has separate written dependencies.

The same replay includes `Standard.edge_band`, which adds the handshaking lower bound $3n+h\le2e$ and the degree-cap bound $4e+7h\le6n+nh$.

### Additional tree tests and the $299/160$ route

The primary researcher recompiled and compared the [separate](incidence/check_separate.txt), [promotion](incidence/check_promotion.txt), [third](incidence/check_third.txt) and [depth-six](review/check_depth_six.txt) tables. All matched. Use [the replay commands](incidence/MixedPromotion.md#3-replay). The [five arithmetic checks](incidence/MixedPromotion.lean) passed, as did [the ten arithmetic checks](incidence/SevenGamma.log) replayed with the pinned toolchain. The interval, packing and deletion arguments and the validity of the finite recurrences are written inputs.

### $327/175$

The [supplier check](parity/check_suppliers.py) enumerates owner sets and letters for both dual counts through the full finite length range in the proof. The [output](parity/check_suppliers.txt) leaves precisely DAAVVAAV and DAAVVXAD under the necessary filters. The [arithmetic file](parity/ProtectedSupply.lean) passed all [twelve checks](parity/ProtectedSupply.log) including the exceptional cost bounds and the summation. Use [the replay](parity/ProtectedSupply.md#replay-and-scope). The graph classifications, tree certificates and simultaneous changes of terminals are written hypotheses at this strength.

### Short deficits and supplier comparisons

The primary researcher replayed [the acyclic induction](incidence/check_acyclic.txt), the eleven-blank test and the optional nineteen-blank test with C++20, and compared the output of [ShortDeficits.lean](incidence/ShortDeficits.lean), [ProjectionGap.lean](projection/ProjectionGap.lean) and [SupplierColors.lean](projection/SupplierColors.lean) to their logs. All matched. See [the test commands](incidence/ShortDeficits.md#4-replay-and-scope). A separate reviewer reproduced the protected-supplier list by independent path searches and packing recursion. The written proof of ProtectedSupply now includes the single eligible hole of any five-site path explicitly.

### Variable passages

[The literal route tables](menus/Passage.md#3-the-seventeen-site-certificate) and the [enumeration receipt](menus/check_seventeen.txt) match on rerun. The checker compares direct interval pairs with an independent depth-first search on all pairs among the nine free sites, and checks every simple cycle length in four obstruction examples. The two star substitutions are written proofs. For the preceding phase, see also the independent [short-deficit audit](review/ShortDeficitsAudit.md).

### Kernel proofs for variable lengths

The exported [85 theorems](Lean/Check.lean) now include both menu rules, the physical lifting induction, the incidence forest and the seventeen-site application on a simple graph with the indicated disjoint local copies. The [fresh replay](Lean/Replay.log) checked 17,518 transitive constants. The finite witness list in [Seventeen.lean](Lean/Eastern/Seventeen.lean) is verified by kernel reduction, with no external enumeration as a hypothesis. The general density proof at $71/38$ remains written with finite certificates.

### Dimer interval checks

The primary researcher reviewed the geometric packing bound and re-ran [check_dimer_cover.py](review/check_dimer_cover.py) and [check_dimer_arithmetic.sh](review/check_dimer_arithmetic.sh). The [44,658-node enumeration](review/check_dimer_cover.txt) and the [eight Lean arithmetic checks](review/check_dimer_arithmetic.txt) matched. The interval expansions and random projection are written proofs.

### Split regions, contraction and owner contacts

The following rerun from this directory gave exact matches and the merger arithmetic passed. The Lean invocations here check arithmetic, distinct from the graph-level roots in Lean/Check.lean.

~~~sh
set -eo pipefail
(cd incidence && python3 -B check_contact_cycles.py | diff -u check_contact_cycles.txt -)
(cd projection && for t in forest quotient residues; do python3 -B check_menu_$t.py | diff -u check_menu_$t.log -; done)
(cd Lean && for t in Quotient Residues; do lean ../projection/Menu$t.lean | diff -u ../projection/Menu$t.log -; done)
(cd Lean && lean ../incidence/WitnessMerging.lean)
(cd review && for t in singles menus; do python3 -B check_short_$t.py | diff -u check_short_$t.txt -; done)
(cd review && bash check_short_bounds.sh | diff -u check_short_bounds.txt -)
~~~

The price checks include disjoint routes within a repeated region where required, possible identifications of contacts and short sums. The proofs for unbounded lists, polygon cuts, the even-subgraph estimate and the deletion cascade are written arguments. The single-group classification uses binary order certificates in addition to elementary path packing.

[WeightedMenus](review/WeightedMenus.md) uses the preceding receipts. Its additional double-path enumeration and conditional arithmetic were separately rerun with exact matches.

~~~sh
(cd review && python3 -B check_short_double.py | diff -u check_short_double.txt -)
(cd review && bash check_weighted_menus.sh | diff -u check_weighted_menus.txt -)
~~~

### Contractions, deletion in two projections and merged blocks

All commands below were rerun with exact matches. The integer arguments in Trading and MergedMarks, including the sharpened additive constant, are Lean-checked. The chosen matchings, incidence arguments, stars, and simple paths beyond the finite receipts have written proofs.

~~~sh
set -eo pipefail
(cd menus && python3 -B check_layers.py | diff -u check_layers.txt -)
(cd review && for t in real_stars active_owners; do python3 -B check_$t.py | diff -u check_$t.txt -; done)
(cd projection && python3 -B check_merged_marks.py | diff -u check_merged_marks.log -)
(cd Lean && lean ../menus/Trading.lean | diff -u ../menus/Trading.log -)
(cd Lean && lean ../projection/MergedMarks.lean | diff -u ../projection/MergedMarks.log -)
~~~

The matching check includes route enumeration for all six rows, the small admissible owner masks in TwoLayers, exact fractions for the independent-set estimate, and bounded mixed-sum checks. The absence of a period-two gap for separated contractions at arbitrary sizes follows from the general interval proof. The seven-cycle obstruction to contracting an ordinary matching is an arithmetic example.
