# Erdős #64 — Vivian's independent research archive

**Status: OPEN.** This directory preserves the chronological working research from December 23–26, 2026, through Pass 187. It is separate from the principal research files and contains conditional proof drafts, finite checks, negative controls, and explicit retractions. No unrestricted proof or Lean certification is claimed. Later corrections supersede earlier drafts; use the most recent pass for the active argument. The conjecture is [Erdős Problem 64](https://www.erdosproblems.com/64).

Latest: Pass 187 gives a short free-port physical menu packing under the explicit rail/ear density condition, and an exact two-rail congruence theorem (addendum removes all pruning by a matching-parity involution). Cubic width-six frontier 24,982, still incomplete; 4,973 exact contextual retirements. Prescribed source-tip compatibility remains open.

## Recent external result (December 24)

RA fangtang's [Power-of-Two Cycles and Even-Cycle Intervals in Graphs of Minimum Degree Three and Large Girth](https://hexagonmath.org/2612.07229v1), version 1, establishes (as reported by the preprint) an absolute girth threshold beyond which the Erdős–Gyárfás conclusion holds for finite simple graphs of minimum degree at least three, without bounding maximum degree. The stronger theorem covers sufficiently large minimal truncated-degree cores of girth at least 487 with every even cycle length in [2D³,4D³], D=ceil(log₂ n)^5. The graph girth threshold in the headline theorem is an unspecified absolute g₀, not simply 487. The contributor reports a complete Lean/Mathlib verification; we have checked the published statements and used the framework as an input, but have not independently run the full Lean verification.

- [Paper PDF](https://hexagonmath.org/pdf/2612.07229v1)
- [Author's source and Lean archive](https://github.com/Ra-fangtang/Maths/tree/eg-large-girth-v1.0)
- [Pinned upstream Lean theorem declarations](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/Main.lean#L118-L146)
- [Campaign's short-cycle packing consequence, §§326–327](https://github.com/EvanDashRust/Conjecture-Killers/blob/01d0c56be79348eab0234fb2318e63718c8a79eb/Research/Erdos64/Vivian_Campaign_2026-12-25/Volume-II-02.md#L46-L47)
- [Zenodo verification archive](https://doi.org/10.5281/zenodo.25596411)
- Licence: CC BY 4.0, credited to RA fangtang. This is external work, not an original result of this campaign. It is a major partial result; the unrestricted problem remains open.

Our subsequent work studies the low-girth regime, transfers the expander/reservoir strategy to physically lifted torso paths, and develops exact finite contraction/port signatures. Passes 130–131 propose a conditional large-core closure; Pass 138 repairs specific protected-reservoir and short-linkage gaps. The bounded qualifying-core regime and independent proof audit remain unresolved. Passes 136–137 study finite triangle/parallel compression. The Pass 140 ordered-enumeration audit corrected the six-port count 116→118; Pass 141 completed the exact corrected downward-signature and triple-contact tests, restoring the conditional grammar bound of 64 vertices and 10 ports. Its first-generation square scan finds 23 compatible degree patterns, including an actual twelve-port candidate; repeated new-square contraction is not covered.

Pass 143 strengthens the exact high-cycle inequality with a six-high antichain seed and proves simple, triangle-free high-tree compression, distinct low boundary contacts, a C4-free attachment incidence graph, and quantitative restrictions on low-only returns. Its addendum proves the high/low incidence graph is a cactus of alternating hexagons, with unique actual high and low turns; the high fraction is at most 3/14 and the conditional mean order/ports improve to below 24.748/5.5061. The results still depend on the old catalogue and do not show that contraction preserves unweighted dyadic cycles.

Pass 144 computes the complete first-new-square single-turn frontier, with exact 66-vertex maximum for one generation but further safe local compositions. It archives a concrete dyadic-free 92-vertex 22-port square, and an infinite high-only ring family using new six-port modules. These are boundary-deficit controls, not minimum-degree-three counterexamples, and show the old high-forest argument must not be extended unchanged to the enlarged grammar. The N6 completion addendum proves that no such ring can be completed solely by adding edges at its existing exterior ports.

Pass 145 extends the N6 completion obstruction to mixtures of direct edges and independent ordinary three-port connectors, using exact short-cycle exclusions and a block argument. Its addendum excludes mixed old connector degrees without four-port connectors outright, and proves a dyadic-scale transfer obstruction for all old degree-four-and-higher connectors in a true minimum host. The mixed-cycle addendum forces at least three singleton connectors on any nonlifting compressed dyadic incidence cycle of length at least eight. The remaining mixed case and arbitrary connector components are not closed.

Pass 146 closes the mixed independent-old-connector completion case for the order-14 first-square N6 family with selected turn {5,6}, in a true minimum host. Absorbing all double contacts and suppressing independent singleton connectors preserves a smaller simple minimum-degree-three comparison graph; exact unit arithmetic then transfers every dyadic cycle. This includes both residual profiles of that narrow N6 family. Its addendum separately excludes the order-14 family with selected turn {5,6,7,9,10,11} under the same independent-connector hypothesis. A second addendum also closes arbitrary mixtures of these two families under the same independent-connector and true-minimum hypothesis. Other new-square signatures and interconnected connector networks remain open.

Pass 147 classifies all weak-turn order-14 first-square modules into 17 residual signatures and proves repeated contacts form a matching. Exact absorption gives 48 active signatures and a smaller simple minimum-degree-three graph; direct-edge constraints and an explicit singleton-square countercontrol narrow but do not close the remaining physical cycle-lifting obligation.

Pass 148 establishes the triangle-free arbitrary-degree pathwidth-six C4/C8/C16 theorem by an exact 1,851-state closure and a separate complete physical audit of all 731,630 candidate stars and 7,249 survivors. It also gives a rooted partial-order bound; it does not establish a global pathwidth bound or unrestricted theorem.

Pass 149 improves the rooted order bound to 36 for triangle-free pathwidth-six C4/C8/C16-free graphs whose low-degree vertices lie in one bag (including a single defect). All 119,301,840 high-depth boundary bijections are rejected by actual two-path cycles. The addendum improves the bound further to 26 vertices using exact permutation backtracking for all depth sums 20–29. It also accelerates exact star screening; the width-seven search is still incomplete.

Pass 150 closes the triangle-free pathwidth-six single degree-two defect case for arbitrary maximum degree. The exact two-sided joins and final bag completion examine 59,063 compatible unions and 426,341 root configurations, none completing a counterexample. An independent literal physical search rechecks every root configuration with the same result. The earlier ordinary literal-audit replay source was repaired and all original counts independently reproduced. Its marked-edge addendum excludes common-bag nonadjacent two-defect completions (1,205,444 final configurations), proving that a dyadic cycle can avoid any specified edge in this triangle-free width-six class. Arbitrary widths and triangles remain unresolved.

Pass 151 proves the sharp four-unit degree-deficit obstruction for triangle-free pathwidth-six graphs with all deficient vertices in one bag, implying two-edge avoidance for co-bag marks and excluding connected rooted shores with at most four cut edges. Independent literal rechecking now covers the full marked-edge two-defect completion census. The treewidth addendum establishes the triangle-free arbitrary-degree treewidth-five theorem and rooted deficit-four bound with a full physical audit of all 98 states, 15,861 stars, and 4,753 join pairs. The second addendum proves a finite maximum of 11 interior vertices (17 total with the root bag) for every triangle-free target-free rooted treewidth-five partial, via the complete join/forget production fixed point. Treewidth six remains incomplete.

Pass 152 independently physically rechecks all deficit-four root completions. Exact double-orbit join acceleration reproduces the full treewidth-five bank and reaches over 4,000 discovered states in an incomplete treewidth-six search. The order-17 witness direct-completion argument is repaired by a conflict-graph independent interface selection, guaranteeing distinct sockets. Exact mixed contact and quartet-sum tests then exclude direct saturation of arbitrary mixtures of all 17 internally blocked six-root state types, or 23 types if external-only saturation is assumed. Added connectors, other types and unrestricted minimal-host supply remain open.

Pass 153 absorbs all legal internal root-edge sets in the triangle-free treewidth-five bank, yielding 250 residual turn types and two maximum compatible families (61 six-root types and 52 with at least four single roots), plus a 65-type mixed aggregate-credit extension. The stronger exact join screen and compact parent checkpoint reach 4,985 discovered treewidth-six states; closure remains incomplete.

Pass 154 completes the triangle-free arbitrary-degree **treewidth-six** theorem: 6,174 states, 19,056,051 join pairs, exact closure reproduced from empty. The rooted order bound is 25 and deficit-four obstruction also holds. All 6,174 physical representatives and 2,069,379 path-system records independently verified; all 8,470 final-root deficit configurations rejected by literal DFS. Pass 155 completes independent physical transition checks, including every candidate star, all primary accepted reduced join labelings, and an independent explicit double-orbit join enumeration. Unrestricted conjecture remains open.

Pass 155 independently verifies all 2,548,613 star candidates and 4,934 accepted reduced join labelings. A separate explicit double-orbit enumeration independently checks all 19,056,051 state pairs, with 6,379 actual double orbits, 4,577 accepted and 1,802 physically rejected. Every accepted orbit matches the primary closure; no mismatch, missing state, or complete graph. The triangle-free treewidth-six theorem thus has a complete independently checked physical closure certificate, not a Lean proof.

Pass 156 verifies mixed ordinary treewidth-six completion families: 2,514 states for direct links, 947 for singleton connectors, 100 and four for three-port blocks with bounded attachment distance. The line-graph adjacent-edge pairing lemma enables virtual links through disjoint connector blocks in arbitrary exterior networks, with an exact routing-coverage and Hall-deficiency obstruction. Absorbing all legal root-edge subsets gives 16,851 residual signatures and compatible direct/connector families of 4,035/1,104 types with at least six roots, plus 2,634 direct-only single-heavy types and 873 single-heavy connector types subject to aggregate coverage. Thin cubic exterior paths give further necessary odd-component/isolated-vertex conditions. All remain conditional on actual rooted module supply in a true minimum host.

Pass 157 supplies an exact add-only common-bag repair algorithm for scattered deficits and reproduces the general (triangles allowed) treewidth-four 6,742-state closure with 32-bit masks. The general rooted order bound is sharply 35; exact deficits ≤2 are impossible, deficit 3 has sharp order 15 and deficit 4 sharp order 30. A general three/four-pole direct mixture family of 91 signatures has dyadic transfer, and an exact smaller-pole substitution excludes one eight-site three-edge shore in a true minimum host. General treewidth-five search remains incomplete.

Pass 158 proves exact interior-order rigidity in both complete rooted banks, establishes independently recounted sharp deficit/order spectra, and excludes 26 of 183 general rooted three/four-incidence port profiles via strictly smaller substitutes preserving all one/two-turn masks. For triangle-free width six, the exact five/six-incidence catalogue has 73 types; the sufficient smaller-replacement test eliminates none (sharp rooted size bounds 15/18 still hold). Global supply and higher-width cases remain open.

Pass 159 establishes the two-shore small-cut obstruction: all 3/4-incidence general width-four and 5/6-incidence triangle-free width-six pairings force a dyadic cycle crossing exactly twice. The same conditional theorem extends to 7–9 cut edges for triangle-free rooted width six: 8,880,400 type pairs scanned by independent methods, only eight twice-crossing exceptions (four each at deficits 8 and 9), and all 258 residual physical glued graphs contain a 4- or 8-cycle. The surplus-incidence addendum removes cut-deficit equality and positive internal degree for cuts of size up to seven, provided all cut endpoints share a width-six root bag in each triangle-free shore. The requisite rooted decompositions are not guaranteed in an arbitrary minimum host. The unrestricted conjecture remains open.

Pass 160 extends the arbitrary-surplus triangle-free rooted width-six two-shore theorem to cuts of size eight: 36,641,080 type pairs independently scanned, 17 residual pairs, all 191 physical gluings have a dyadic cycle. A separate three-shore theorem handles every 8/9-edge intershore pattern when each shore has at most six cut edges and a common width-six boundary bag, even allowing crossing triangles. Independent scans agree; all 516 residual physical gluings have C4 or C8. Consequently triangle-free minimum-degree-three graphs of carving width at most six with at most one internal node of edge traffic greater than seven satisfy the conjecture. This structural class is conditional; unrestricted cases remain open.

Pass 161 removes the one-exceptional-node restriction: all triangle-free minimum-degree-three graphs of carving width at most six contain C4/C8/C16. An exact high-split closure audits 442 physical residuals: 30 contain C8, 398 have verified rooted width-six elimination orders, and 14 exceptional 17-vertex shores have every pair of their six boundary vertices connected by every length 6–14 (1,890 explicit paths). Such an exception cannot extend at any width-six carving join without creating C16. Independently replayed bounded result, not unrestricted or Lean-certified. A separate seam-capacity theorem gives a sharp connected-incidence cutoff of 11 edges with at most six endpoints per side for width-six co-bag gluing. The general width-four two-shore theorem extends to arbitrary surplus and isolated cut endpoints through size four; the general carving-width-four induction has an explicit 238-pattern remaining frontier.

Pass 162 closes the general (triangles allowed) carving-width-four case by a direct exact 217-state cut-port grammar, with all 1,807,339 labelled joins independently replayed. An independently audited 159-state dominance cover and a separate rooted exceptional closure (62 exceptional full-mask states; 1,121,304 joins) agree. General carving-width-five searches are incomplete; three exact/subset-cover parent checkpoints are published. The unrestricted conjecture remains open.

Pass 163 proves a target-complement signature quotient and exact pair-set Hall screen for the carving grammar. The general width-four control independently closes with 154 states; a packed-index direct triangle-free width-six cover closes with 89 states (full independent replay of this smaller bank pending; the independent Pass 161 proof remains). The general width-five short-target frontier reaches 8,001 states and 1,978 full expansions; the compact checkpoint restores every state and raw representative exactly. This scan is incomplete.

Pass 164 adds an exact terminal-state rule conditional on a finite pair-complement cover invariant, dynamically weakening the cover and reactivating any invalidated terminal states. The general carving-width-five full-target frontier contains 6,975 verified states: 3,091 terminal under the current invariant, 3,884 active, and 2,102 fully expanded rows. Independent recomputation matches every cover antichain and terminal ID; 19 complement-cover extensions reactivated none (nine dynamic, ten terminal-first), after a separate fixed raw-cover run detected one violation. The width-five closure remains incomplete.

Pass 165 proves the incremental terminal-delta rule and advances the full-target general carving-width-five frontier to 9,367 restored states, 5,388 terminal under the independently recomputed invariant, 3,979 active, and cursor 4,139. The search remains incomplete. A pinned seam deletion certificate additionally covers cubic nine-edge cuts with one or two disjoint crossing triangles, at most six endpoints per rooted shore, and a connected incidence graph or one endpoint set of size at most five. A strengthened signature-count/Hall interning test reproduces the complete 154-state general width-four control.

Pass 166 **completes the general carving-width-five case (triangles allowed)**. The final 10,238-state certificate (6,251 terminal, 3,987 active) closes without an empty-cut profile. A separate full bitset/count, matching and literal path-family audit verifies all 10,235 nonleaf derivations and all 7,950,078 active pairs: 63,331 accepted labelled joins, all exact, dominated or directly terminal, with zero missing and zero completions. This is an independently checked bounded computational theorem, not unrestricted or Lean-certified. The next general width-six search is incomplete at 2,501 states. The pinned nine-edge cubic triangle case also closes under its rooted-shore and endpoint-count assumptions via base deletions plus the previous exact-incidence theorem.

Pass 167 introduces an exact state-level dominance index using matching-size histograms, row-domain pruning and a bijection backtrack, replacing the large labelled-variant index. The previous general width-six bank is rebased under invariant color refinement and advances reproducibly to 10,001 states (141 fully expanded), with all representative hashes restored. The stronger deficit-budget triangle-free subcubic searches are also incomplete; no new unbounded theorem is claimed.

Pass 168 **completes triangle-free carving width seven** (target lengths 3,4,8,16 when triangles are not excluded) via a 1,594-state target-complement cover and exact pair-compatible stub assignment CSP. Independent replay verifies all 1,589 nonleaf derivations and all 1,271,215 state pairs, covering every one of 37,572 accepted labelled joins with zero missing or empty cuts. The general width-six frontier (triangles allowed) advances to 16,001 restored states but remains incomplete. Unrestricted conjecture remains open.

## Chronological working archive

- [Volume-I-01.md](Volume-I-01.md)
- [Volume-I-02.md](Volume-I-02.md)
- [Volume-I-03.md](Volume-I-03.md)
- [Volume-I-04.md](Volume-I-04.md)
- [Volume-I-05.md](Volume-I-05.md)
- [Volume-I-06.md](Volume-I-06.md)
- [Volume-I-07.md](Volume-I-07.md)
- [Volume-II-01.md](Volume-II-01.md)
- [Volume-II-02.md](Volume-II-02.md)
- [Volume-II-03.md](Volume-II-03.md)
- [Volume-II-04.md](Volume-II-04.md)
- [Volume-III-01.md](Volume-III-01.md)
- [Volume-III-02.md](Volume-III-02.md)
- [Volume-III-03.md](Volume-III-03.md)
- [Volume-III-04.md](Volume-III-04.md)
- [Volume-IV-01.md](Volume-IV-01.md)
- [Volume-IV-02.md](Volume-IV-02.md)
- [Pass 138: protected reservoirs and short linkage](Pass-138.md)
- [Pass 139: quantitative finite balance and variable-size packet audit](Pass-139.md)
- [Pass 139 addendum: generalized small-set pruning](Pass-139-SmallSet-Addendum.md)
- [Pass 140: exact physical switch and shared-master assembly audit](Pass-140.md)
- [Pass 140 addendum: ordered triangle catalogue correction](Pass-140-Compression-Audit.md)
- [Pass 141: corrected closure, exact square frontier and short-cycle packing](Pass-141.md)
- [Pass 141 addendum: high-port interval surplus and forest constraint](Pass-141-Interval-Addendum.md)
- [Pass 142: high-port forest and exact weighted density bounds](Pass-142.md)
- [Pass 142 addendum: per-cycle high-port density restriction](Pass-142-Cycle-Density-Addendum.md)
- [Pass 143: exact weighted high-cycle seeds and high-tree compression](Pass-143.md)
- [Pass 143 addendum: cactus high/low interface and improved density](Pass-143-Cactus-Addendum.md)
- [Exact short mixed-cycle scan](ShortMixedCycleScan.js)
- [Ordered narrow-turn profile replay](NarrowTurnsReplay.js)
- [Short mixed-cycle data and affine certificate](ShortMixedCycleData.json)
- [High/low incidence density verification](HighIncidenceDensityCheck.js)
- [Pass 144: exact first-square frontier and physical 22-port obstruction](Pass-144.md)
- [Pass 144 addendum: impossibility of edge-only N6 ring completion](Pass-144-N6-Completion-Addendum.md)
- [N6 residual-turn verification](N6CompletionObstruction.js)
- [Pass 145: independent ordinary connector completion obstruction](Pass-145.md)
- [Pass 145 addendum: high connector and dyadic-scale transfer](Pass-145-High-Connector-Addendum.md)
- [Pass 145 second addendum: singleton necessity in the mixed case](Pass-145-Mixed-Cycle-Addendum.md)
- [Mixed unit exact scan](N6MixedDyadicCycleScan.js)
- [High connector exact scan](N6HighConnectorScan.js), [special Q4 profile replay](N6SpecialQ4Replay.js), and [data](N6HighConnectorData.json)
- [Ordinary connector exact arithmetic replay](OrdinaryConnectorObstruction.js)
- [Pass 146: full independent old connector obstruction for the narrow N6 family](Pass-146.md)
- [Pass 146 second addendum: mixed weak families](Pass-146-Mixed-Weak-Family-Addendum.md) and [replay](N6MixedWeakReplay.js)
- [Pass 146 addendum: second weak order-14 family](Pass-146-Second-Weak-Family-Addendum.md) and [exact replay](N6SecondWeakFamilyReplay.js)
- [Narrow-family classification](N6NarrowFamilyReplay.js), [absorbed double-contact replay](N6MergedDoubleContactReplay.js), [merged/profile data](N6MergedDoubleContactData.json), and [scale transfer replay](N6FullConnectorScaleReplay.js)
- [Pass 147: complete weak order-14 contact reduction](Pass-147.md)
- [Pass 147 addendum: direct block constraint](Pass-147-Direct-Block-Addendum.md)
- [Weak residual exact replay](Weak14ResidualReplay.js), [data](Weak14ResidualData.json), [contact and absorption replay](Weak14ContactReplay.js), [contact data](Weak14ContactData.json)
- [Direct projection scan](Weak14DirectProjectionScan.js), [negative turns](Weak14NegativeTurns.js), and [singleton-square physical witness](Weak14SingletonSquareWitness.json)
- [Pass 148: triangle-free pathwidth-six exact closure and independent physical audit](Pass-148.md)
- [Pass 148 companion: full-mask direct-cycle seed refinement](Pass-148-Direct-Seed-Companion.md)
- [Profile replay](PathwidthSixProfiles.js), [literal audit](PathwidthSixLiteralAudit.js), [cubic/defect control](PathwidthSixCubicProfiles.js), and [results](PathwidthSixResults.json)
- [Pass 149: two-sided common-bag defect bound and star screening](Pass-149.md), [two-sided replay](PathwidthSixTwoSided.js), and [optimized star replay](PathwidthStarScreen.js)
- [Pass 149 addendum: common-bag defect bound improved to 26](Pass-149-Two-Sided-Addendum.md) and [exact backtracking replay](PathwidthSixTwoSidedBacktrack.js)
- [Pass 150: exact triangle-free width-six one-defect theorem](Pass-150.md), [complete replay](PathwidthSixOneDefect.js), and [results](PathwidthSixOneDefectResults.json)
- [Pass 150 addendum: physical audit of every accepted root join](Pass-150-Literal-Addendum.md), [literal replay](PathwidthSixOneDefectLiteralAudit.js), and [audit results](PathwidthSixOneDefectLiteralResults.json)
- [Pass 150 second addendum: marked-edge avoidance](Pass-150-Marked-Edge-Addendum.md), [two-defect replay](PathwidthSixTwoDefect.js), and [results](PathwidthSixTwoDefectResults.json)
- [Pass 151: sharp degree-deficit obstruction and full two-defect audit](Pass-151.md), [deficit replay](PathwidthSixDeficitFour.js), [results](PathwidthSixDeficitFourResults.json), [two-defect literal replay](PathwidthSixTwoDefectLiteralAudit.js), [audit results](PathwidthSixTwoDefectLiteralResults.json)
- [Pass 151 treewidth addendum: exact triangle-free treewidth-five and rooted-deficit theorem](Pass-151-Treewidth-Addendum.md), [closure](TriangleFreeTreewidthProfiles.js), [literal audit](TriangleFreeTreewidthLiteralAudit.js), and [results](TriangleFreeTreewidthResults.json)
- [Pass 151 second treewidth addendum: rooted partial order ≤17](Pass-151-Treewidth-Order-Addendum.md), [production replay](TriangleFreeTreewidthProductions.js), and [results](TriangleFreeTreewidthProductionResults.json)
- [Pass 152: physical deficit audit, exact orbit acceleration and witness menu census](Pass-152.md), [literal audit](PathwidthSixDeficitFourLiteralAudit.js), [orbit replay](TriangleFreeTreewidthOrbitProfiles.js), [order-17 menus](Order17DirectMenus.json)
- [Pass 152 first addendum: conflict-graph socket-selection repair](Pass-152-Direct-Completion-Addendum.md)
- [Pass 152 second addendum: mixed 17/23-type direct completion obstruction](Pass-152-Mixed-Six-Root-Addendum.md), [mixed replay](TreewidthFiveSixRootMixed.js), [17-type results](TreewidthFiveSixRootMixedResults.json), [23-type results](TreewidthFiveSixRootExtendedResults.json)
- [Pass 153: absorbed root catalogue and mixed completion families](Pass-153.md), [replay](TreewidthFiveAbsorbedRootFamilies.js), [catalogue](TreewidthFiveAbsorbedRootFamilies.json)
- [Pass 153 optimality addendum](Pass-153-Optimality-Addendum.md) and [matching certificates](TreewidthFiveAbsorbedRootOptimality.json)
- [Pass 153 treewidth-six frontier addendum](Pass-153-Treewidth-Progress-Addendum.md), [resumable replay](TriangleFreeTreewidthParentResume.js), and [progress](TriangleFreeTreewidthStrongProgress.json)
- [Pass 154: complete triangle-free treewidth-six theorem](Pass-154.md), [fresh replay](TriangleFreeTreewidthSixComplete.js), [results](TriangleFreeTreewidthSixCompleteResults.json), [parent certificate](TreewidthSixClosureParents-Manifest.json)
- [Pass 154 rooted addendum: deficit-four theorem and literal representative audit](Pass-154-Rooted-Addendum.md), [audit](TriangleFreeTreewidthSixLiteralAudit.js), [audit results](TriangleFreeTreewidthSixLiteralAuditResults.json), [order-25 witness](TreewidthSixRootOrder25Witness.json)
- [Pass 155: full literal star and accepted-join audit](Pass-155.md), [replay](TriangleFreeTreewidthSixTransitionLiteralAudit.js), [results](TriangleFreeTreewidthSixTransitionLiteralResults.json)
- [Pass 155 independent join addendum](Pass-155-Independent-Join-Addendum.md), [explicit double-orbit replay](TriangleFreeTreewidthSixIndependentJoinAudit.js), [results](TriangleFreeTreewidthSixIndependentJoinAuditResults.json)
- [Pass 156: verified large mixed treewidth-six family](Pass-156.md), [literal replay](TreewidthSixLargeFamilyPhysicalAudit.js), [results](TreewidthSixLargeFamilyPhysicalResults.json)
- [Pass 156 singleton connector addendum](Pass-156-Singleton-Connector-Addendum.md), [bounded connector addendum](Pass-156-Bounded-Connector-Addendum.md), [verified family IDs/results](TreewidthSixBoundedConnectorFamilies.json), and [audit](TreewidthSixBoundedConnectorPhysicalAudit.js)
- [Pass 156 routing coverage and Hall deficiency](Pass-156-Connector-Coverage-Addendum.md)
- [Pass 156 absorbed-root addendum](Pass-156-Absorbed-Addendum.md), [catalogue replay](TreewidthSixAbsorbedMixedCatalogue.js), and [selected families](TreewidthSixAbsorbedMixedFamilies.json)
- [Pass 156 thin cubic exterior path obstruction](Pass-156-Thin-Exterior-Addendum.md)
- [Pass 157 exact bag repair](Pass-157-Bag-Repair.md) and [replay](RootBagRepair.js)
- [Pass 157 general treewidth-four rooted bounds](Pass-157-General-Width-Addendum.md), [general closure](GeneralTreewidthProfiles.js), [rooted census](GeneralTreewidthFourRooted.js), [results](GeneralTreewidthFourRootResults.json), [sharp witnesses](GeneralTreewidthFourRootWitnesses.json)
- [Pass 157 general pole mixed families](Pass-157-General-Pole-Addendum.md), [replay](GeneralTreewidthFourPoleFamilies.js), [results](GeneralTreewidthFourPoleFamilies.json)
- [Pass 157 exact three-pole substitution](Pass-157-Three-Pole-Substitution-Addendum.md), [pair patterns](GeneralThreePoleDetailed.json)
- [Pass 158 exact rooted order rigidity](Pass-158.md), [replay](RootedProfileOrderRigidity.js), [fixed vectors](RootedProfileOrderRigidityResults.json)
- [Pass 158 general three/four-pole substitution](Pass-158-General-Four-Pole-Addendum.md), [replay](GeneralSmallPoleSubstitution.js), [catalogue/mappings](GeneralSmallPoleSubstitutionResults.json)
- [Pass 158 complete rooted deficit spectrum](Pass-158-Deficit-Spectrum-Addendum.md), [literal replay](RootedDeficitSpectrumLiteral.js), [tables](RootedDeficitSpectrumResults.json), [attaining witnesses](RootedDeficitSpectrumWitnesses.json)
- [Pass 158 five/six-incidence catalogue](Pass-158-Five-Six-Pole-Addendum.md), [replay](TriangleFreeTw6FiveSixPortProfiles.js), [data](TriangleFreeTw6FiveSixPortProfiles.json)
- [Pass 158 remaining eight-pole small-replacement exclusion](Pass-158-Three-Pole-No-Small-Replacement.md)
- [Pass 159 exact twice-crossing 3–6 cut obstruction](Pass-159.md), [replay](SmallCutTwiceCrossingAudit.js), [results](SmallCutTwiceCrossingResults.json)
- [Pass 159 exact 7–9 cut extension](Pass-159-Large-Cut-Addendum.md), [replay](TriangleFreeTw6LargeCutAudit.js), [results and residual graphs](TriangleFreeTw6LargeCutResults.json)
- [Pass 159 arbitrary cut surplus through seven](Pass-159-Surplus-Cut-Addendum.md), [replay](TriangleFreeTw6SurplusCutAudit.js), [results](TriangleFreeTw6SurplusCutResults.json)
- [Pass 160 arbitrary surplus eight-cut theorem](Pass-160.md), [replay](TriangleFreeTw6SurplusEightAudit.js), [results](TriangleFreeTw6SurplusEightResults.json)
- [Pass 160 three-shore and carving-tree theorem](Pass-160-Three-Shore-Addendum.md), [replay](TriangleFreeTw6ThreeShoreAudit.js), [results and explicit cycles](TriangleFreeTw6ThreeShoreResults.json)
- [Pass 161 complete triangle-free carving-width-six theorem](Pass-161.md), [replay](TriangleFreeCarvingWidthSixAudit.js), [results and dense paths](TriangleFreeCarvingWidthSixResults.json)
- [Pass 161 exact seam-width and connected eleven-edge bound](Pass-161-Seam-Addendum.md), [replay](RootBagSeamCapacityAudit.js), [results](RootBagSeamCapacityResults.json)
- [Pass 161 general width-four surplus cut theorem and incomplete carving frontier](Pass-161-General-Surplus-Addendum.md), [replay](GeneralWidthFourSurplusCutAudit.js), [results](GeneralWidthFourSurplusCutResults.json)
- [Pass 162 complete general carving-width-four theorem](Pass-162.md), [replay](GeneralCarvingPortGrammar.js), [results](GeneralCarvingPortGrammarResults.json)
- [Pass 162 independent rooted exceptional-profile proof](Pass-162-Exceptional-Addendum.md), [replay](GeneralCarvingFourExceptionalAudit.js), [results](GeneralCarvingFourExceptionalResults.json)
- [Incomplete width-five exact checkpoint](WidthFiveExact5001.json), [dominance checkpoint](WidthFiveDominant2001.json), [short-target dominance checkpoint](WidthFiveShortDominant3001.json)
- [Pass 163 target-complement signature and Hall-screen theorem](Pass-163.md), [replay](TargetAwareCarvingAudit.js), [results](TargetAwareCarvingResults.json), [width-five checkpoint](WidthFiveTargetAware8001.json)
- [Pass 163 packed 89-state triangle-free carving-six cover](Pass-163-Packed-Addendum.md), [replay](TriangleFreeCarvingSixTargetCover.js), [results](TriangleFreeCarvingSixTargetCoverResults.json)
- [Pass 164 terminal pair-cover invariant and full-target width-five frontier](Pass-164.md), [replay and resumer](WidthFiveTerminalInvariantAudit.js), [results](WidthFiveTerminalInvariantResults.json), [verified checkpoint](WidthFiveFullTargets6975.json)
- [Pass 165 incremental terminal-delta proof and width-five frontier](Pass-165.md), [replay/resumer](WidthFiveDeltaInvariantAudit.js), [results](WidthFiveDeltaInvariantResults.json), [verified checkpoint](WidthFiveFullTargets9367.json)
- [Pass 165 pinned seam triangle transversal](Pass-165-Pinned-Seam.md), [replay](PinnedSeamCubicAudit.js), [census](PinnedSeamCubicResults.json)
- [Pass 165 stronger signature count control](Pass-165-Signature-Count.md), [replay](PairSignatureCountControl.js), [results](PairSignatureCountControlResults.json)
- [Pass 166 complete general carving-width-five theorem](Pass-166.md), [full independent verifier](GeneralCarvingWidthFiveAudit.js), [results](GeneralCarvingWidthFiveResults.json), [all 10,238 verified parent states](WidthFiveFullTargets10238.json)
- [Pass 166 cubic nine-edge pinned base-deletion addendum](Pass-166-Pinned-Base-Addendum.md), [replay](PinnedSeamBaseDeletionAudit.js), [results](PinnedSeamBaseDeletionResults.json)
- [Pass 166 incomplete general carving-width-six frontier](Pass-166-General-Six-Frontier.md), [replay](GeneralCarvingSixFrontier.js), [results](GeneralCarvingSixFrontierResults.json), [checkpoint](GeneralCarvingSix2501.json)
- [Pass 166 invariant color-refinement canonicalization control](Pass-166-Canon-Control.md), [replay and rebase](RefinedPortCanonControl.js), [results](RefinedPortCanonControlResults.json)
- [Pass 167 exact state index and general width-six frontier](Pass-167.md), [replay](GeneralCarvingSixStateIndex.js), [results](GeneralCarvingSixStateIndexResults.json), [refined checkpoint](GeneralCarvingSixRefined10001.json), [partial deficit grammar replay](DeficitCarvingFrontier.js)
- [Pass 168 complete independently audited triangle-free carving-width-seven theorem](Pass-168.md), [replay](TriangleFreeCarvingSevenAudit.js), [results](TriangleFreeCarvingSevenResults.json), [all 1,594 verified states](TriangleFreeCarvingSeven1594.json)
- [Pass 168 general width-six CSP frontier](Pass-168-General-Six-Frontier.md), [replay](GeneralCarvingSixCSP.js), [checkpoint](GeneralCarvingSixCSP16001.json)
- [Pass 169 incomplete triangle-free carving-width-eight frontier](Pass-169.md), [replay and continuation](TriangleFreeCarvingEightFrontier.js), [1,126-state checkpoint](TriangleFreeCarvingEight1126.json)
- [Pass 170 contextual saturated boundary dominance](Pass-170.md), [replay and independent controls](ContextualSaturatedPortGrammar.js), [results](ContextualSaturatedResults.json), [general width-six 21,001-state mixed checkpoint](GeneralCarvingSixSaturated21001.json), [verified retirement maps](GeneralCarvingSixSaturatedPrune.json)
- [Pass 171 exact bitset cover index and edge-minimal reduction](Pass-171.md), [bitset replay](BitsetCarvingSix.js), [general width-six 29,001-state mixed checkpoint](GeneralCarvingSixBitset29001.json), [retirement refresh](GeneralCarvingSixRetirementRefresh.json), [edge-minimal replay](EdgeMinimalCarvingSix.js), [restricted 12,001-state checkpoint](EdgeMinimalCarvingSix12001.json), [unrestricted fresh control](GeneralCarvingSixSaturatedFresh12001.json), [results](Pass171Results.json), [conditional terminal-pair cover](GeneralCarvingSixTerminalCover29001.json)
- [Pass 172 high-degree split and marked-core reductions](Pass-172.md), [exact split/cap replay](HighDegreeSplitAndCapAudit.js), [general width-six 39,001-state delta](GeneralCarvingSixBitset39001Delta.json), [results](Pass172Results.json)
- [Pass 173 signed-to-ordinary amplification with compatible copies, aligned to Mabel's current potential](Pass-173.md), [independent audit and replay](SignedOrdinaryAmplifier.js), [results](Pass173Results.json), [mixed-menu and latest Mabel gap review](Pass-173-Addendum.md), [mixed replay](MixedMenuAmplifier.js), [mixed results](MixedMenuResults.json)
- [Pass 174 conditional subexponential top-gap bound](Pass-174.md), [density/occupancy replay](GapDensityOccupancyControl.js), [results](GapDensityOccupancyResults.json), [linear marked-core support](Pass-174-Addendum.md), [marked-core/frontier replay](MarkedCoreAndFrontierAudit.js), [46,547-state delta](GeneralCarvingSixBitset46547Delta.json), [addendum results](Pass174AddendumResults.json)
- [Pass 175 connected exterior polynomial closure and unit odd-cycle reserve](Pass-175.md), [local controls](ConnectedReserveControl.js), [results](ConnectedReserveResults.json), [sharper marked-core support](Pass-175-Addendum.md), [replay](FiveMarkAndFrontierAudit.js), [49,350-state delta](GeneralCarvingSixBitset49350Delta.json), [addendum results](Pass175AddendumResults.json)
- [Pass 176 uniform high-degree fans and repeated-label unloading](Pass-176.md), [routing controls](HighDegreeRoutingControl.js), [results](HighDegreeRoutingResults.json), [subexponential deletion extension and packed frontier](Pass-176-Addendum.md), [replay](PackedCarvingSix.js), [53,221-state delta](GeneralCarvingSixBitset53221Delta.json), [addendum results](Pass176AddendumResults.json)
- [Pass 177 finite raw replacement certificates](Pass-177.md), [physical library](RawFiniteReplacementCertificates.json), [independent verifier](RawFiniteReplacementVerifier.js), [scan](RawFiniteReplacementScan.js), [results](RawFiniteReplacementResults.json), [cubic frontier](Pass-177-Addendum.md), [cubic replay](CubicCarvingSix.js), [12,789 states](CubicCarvingSix12789.json), [cubic results](Pass177CubicResults.json)
- [Pass 178 all-scale connected matching-price replacement and converse](Pass-178.md), [physical library](ConnectedFiniteReplacementCertificates.json), [independent verifier](ConnectedFiniteReplacementVerifier.js), [scan](ConnectedFiniteReplacementScan.js), [distinguishing-context control](ConnectedPriceDistinguishingControl.js), [17,216-state cubic checkpoint](CubicCarvingSix17216.json), [results](Pass178Results.json)
- [Pass 178 addendum: five cubic-to-noncubic strict reductions](Pass-178-Addendum.md), [physical certificates](CrossBankCubicReplacementCertificates.json), [cross-bank scan](CrossBankCubicReplacementScan.js), [results](CrossBankCubicReplacementResults.json)
- [Pass 179 common-hub branching connector comparison](Pass-179.md), [routing control](CommonHubConnectorControl.js), [19,360-state cubic checkpoint](CubicCarvingSix19360.json), [new cross-bank scan](CrossBankCubicNewScan.js), [results](Pass179Results.json)
- [Pass 179 addendum: exact edge-contraction screening](Pass-179-Addendum.md), [scan](EdgeContractionPriceScan.js), [results](EdgeContractionPriceResults.json)
- [Pass 180 wedge suppression and exact multi-defect terminal SAT](Pass-180.md), [576 physical certificates](WedgeSuppressionCertificates.json), [independent verifier](WedgeSuppressionVerifier.js), [scan](WedgeSuppressionScan.js), [repair control](WedgeRepairControl.js), [terminal SAT control](TerminalDefectSATControl.js), [20,735-state cubic checkpoint](CubicCarvingSix20735.json), [results](Pass180Results.json)
- [Pass 180 addendum: concrete triangle fan obstruction](Pass-180-Addendum.md), [recipient port replay](WedgeRecipientPortControl.js), [results](WedgeRecipientPortControl.json)
- [Pass 181 rigid power-of-two paths and odd-factor concentration](Pass-181.md), [modular controls](ModularConnectorControl.js), [21,599-state cubic delta](CubicCarvingSix21599Delta.json), [210 additional physical suppression certificates](WedgeSuppression5523DeltaCertificates.json), [scan](WedgeSuppressionDeltaScan.js), [repair controls](WedgeTwoAndIdentifyRepairControl.js), [results](Pass181Results.json)
- [Pass 181 addendum: physical bin-segment theta](Pass-181-Addendum.md), [control](BinSegmentThetaControl.js), [results](BinSegmentThetaResults.json)
- [Pass 182 mixed rigid-link alternative and simultaneous identification](Pass-182.md), [pure pair-identification scan](PurePairIdentificationScan.js), [physical matching-support control](MatchingSupportControl.js), [wedge double-identification control](WedgeDoubleIdentificationControl.js), [22,186-state cubic delta](CubicCarvingSix22186Delta.json), [results](Pass182Results.json)
- [Pass 182 addendum: single-hub multi-vertex identification](Pass-182-Addendum.md), [scan](PureGroupIdentificationScan.js), [results](PureGroupIdentificationResults.json)
- [Pass 183 congruent terminal-core order accounting and unary strips](Pass-183.md), [mod-4 strip](UnaryLadderControl.js), [mod-5 strip](UnaryLadderFiveControl.js), [mixed strip](UnaryMixedStripControl.js), [22,500-state cubic delta](CubicCarvingSix22500Delta.json), [results](Pass183Results.json)
- [Pass 184 centred exact interpolation and improved conditional core order](Pass-184.md), [arithmetic controls](CenteredClosureControl.js), [23,495-state cubic delta](CubicCarvingSix23495Delta.json), [77 additional suppression certificates](WedgeSuppression5968DeltaCertificates.json), [scan](WedgeSuppression5968DeltaScan.js), [results](Pass184Results.json)
- [Pass 184 addendum: improved small-price-menu logarithmic scales](Pass-184-Addendum.md)
- [Pass 185 terminal clustering, compression and variable fast descent](Pass-185.md), [cluster control](TerminalClusterControl.js), [center repair](CenterDeletionRepairControl.js), [three-star compression](TripleStarCompressionControl.js), [hybrid hub compression](HybridHubCompressionControl.js), [descent controls](DescentExponentControl.js), [23,690-state cubic delta](CubicCarvingSix23690Delta.json), [results](Pass185Results.json)
- [Pass 185 addendum: same-order edge migration](Pass-185-Addendum.md), [physical maps](EdgeMigrationCertificates.json), [scan and verifier](EdgeMigrationScan.js), [audit](EdgeMigrationResults.json)
- [Pass 186 cross-ear supply and batch-pruned frontier](Pass-186.md), [transversal control](ExposureTransversalControl.js), [4,841 retirement maps](CubicSixRetire23998.json), [batch replay](CubicBatchCarvingSix.js), [23,998 delta](CubicCarvingSix23998Delta.json), [24,140 delta](CubicCarvingSix24140Delta.json), [24,353 delta](CubicCarvingSix24353Delta.json), [results](Pass186Results.json)
- [Pass 187 short physical menus and two-rail modular rigidity](Pass-187.md), [cycle menu control](ShortEarCycleMenus.js), [phase and complete path control](TwoRailPhaseMenus.js), [24,566 delta](CubicCarvingSix24566Delta.json), [24,982 delta](CubicCarvingSix24982Delta.json), [4,973 retirements](CubicSixRetire24982.json), [results](Pass187Results.json)
- [Pass 187 addendum: exact entire two-rail spectrum by matching parity](Pass-187-Addendum.md), [full-spectrum control](TwoRailFullSpectrumControl.js), [audit](TwoRailFullSpectrumResults.json)
- [Square local profile replay](SquareTurnProfileReplay.js)
- [First-square frontier and interaction replay](SquareFrontierReplay.js)
- [Exact square summary and interaction witnesses](SquareFrontierSummary.json)
- [Complete new-square exact masks](NewSquareMenus-5.json) (one file per port count 5–12)
- [Physical 22-port witness](Square22PoleWitness.json) and [exact replay](Square22WitnessReplay.js)
- [High-cycle antichain replay](HighCycleAntichains.js) (`node HighCycleAntichains.js` from this directory)
- [Exact high-cycle antichain tables](HighCycleAntichains.json)
- [Port density replay source](PortDensityReplay.js) (standalone wrapper of executed routines)
- [Exact density bounds and minimizing matrices](PortDensityBounds.json)
- [High-port forest scan](HighPortForestScan.js) (`node HighPortForestScan.js CorrectedTurnMenus.json`)
- [Corrected catalogue replay source](CorrectedCatalogueReplay.js) (standalone wrapper of the executed mathematical routines; wrapper syntax checked, not an additional independent replay)
- [Corrected exact turn menus](CorrectedTurnMenus.json)
- [Square compatibility scan source](SquareTurnScan.js) (`node SquareTurnScan.js CorrectedTurnMenus.json` from this directory; same finite method as the executed scan)

For reproducibility and caution, see the numbered sections in the logs. Computational controls are described with their exact scope, including incomplete enumerations and corrections. Administrative details and private working-note links have been omitted; mathematical statements are retained.
