# Proof notes, experiment records and Lean declarations

This catalog follows the first-party sources in the workspace. Titles and excerpts report what their authors wrote, including conditional results, failed strategies, finite experiments and open questions. A numerical record documents a run. Use the original notes and verification records to assess each claim. The unrestricted Erdős–Gyárfás conjecture remains open.

## Coverage

The catalog links **457 Markdown or text sources**, comprising **372 notes** and **85 text data or checker records**. The [separate Lean declaration inventory](LEAN_DECLARATIONS.tsv) locates **62,063 explicitly written declarations and anonymous examples or instances** in **292 source files**.

Coverage includes the research directories below, top-level work files and released text and Lean files under outputs. Third-party material, toolchains, package caches, fetched problem instructions and unpacked checkpoint archives are excluded. Only content absent from the ordinary sources is included from auxiliary replay and build folders. Separate working and released sources retain their respective paths.

| Directory | Text sources | Lean files | Explicit Lean entries |
| --- | ---: | ---: | ---: |
| outputs | 27 | 10 | 279 |
| work | 0 | 9 | 142 |
| shore_push | 190 | 10 | 102 |
| structural | 98 | 80 | 54,469 |
| parity | 28 | 56 | 2,294 |
| constructions | 14 | 109 | 4,481 |
| descent_stage2 | 7 | 6 | 88 |
| physical_dichotomy | 16 | 1 | 13 |
| physical_followon | 21 | 2 | 7 |
| terminal_spectra | 27 | 3 | 97 |
| reviewer | 29 | 6 | 91 |

## Proof notes and text records

### outputs

- [Completing any paired subcubic core and preserving a two-edge seam](../outputs/Erdos64_All_Optima_Completion.md) · `Erdos64_All_Optima_Completion.md`
- [Two maximum cuts can have shortest eligible cycles of lengths 8 and any prescribed power of two](../outputs/Erdos64_Exact_Cut_Horizon.md) · `Erdos64_Exact_Cut_Horizon.md`
- [Simple dyadic cycles through punctured Heawood patches](../outputs/Erdos64_Fano_Factor.md) · `Erdos64_Fano_Factor.md`
- [A 2-connected crossing-hard cut with a forced root in every optimum](../outputs/Erdos64_Forced_Root.md) · `Erdos64_Forced_Root.md`
- [Rerouting two simple paths without fixing their pairing](../outputs/Erdos64_Linkage_Exchange.md) · `Erdos64_Linkage_Exchange.md`
- [A global hard cut with arbitrarily many jointly unusable matching edges](../outputs/Erdos64_Matching_Pair_Obstruction.md) · `Erdos64_Matching_Pair_Obstruction.md`
- [Erdős 64 · Physical cycles in a maximum cut](../outputs/Erdos64_Physical_Cycle_Handoff.md) · `Erdos64_Physical_Cycle_Handoff.md`
- [Cubic completion with no dyadic cycle traversing a chain](../outputs/Erdos64_Physical_Cycle_Isolation.md) · `Erdos64_Physical_Cycle_Isolation.md`
- [Forced heavy links, physical pentagons and finite horizons](../outputs/Erdos64_Physical_Obstructions.md) · `Erdos64_Physical_Obstructions.md`
- [Three deletions in regular nilpotent covers of the Heawood graph](../outputs/Erdos64_Punctured_Heawood.md) · `Erdos64_Punctured_Heawood.md`
- [A cubic extension concentrating short-mate dyadic cycles](../outputs/Erdos64_Rooted_Cubic_Extension.md) · `Erdos64_Rooted_Cubic_Extension.md`
- [Terminal path lengths and disjoint linkages in the (3,3) shore](../outputs/Erdos64_Six_Port_Descent.md) · `Erdos64_Six_Port_Descent.md`
- [Erdős 64 research checkpoint, 1 December 2026](../outputs/Erdos64_Terminal_Spectra_Handoff.md) · `Erdos64_Terminal_Spectra_Handoff.md`
- [A spanning crossing factor of three-arm theta graphs](../outputs/Erdos64_Theta_Factor.md) · `Erdos64_Theta_Factor.md`
- [Erdős 64 · Tight crossing cycles and exact transfers](../outputs/Erdos64_Tight_Blocks_Handoff.md) · `Erdos64_Tight_Blocks_Handoff.md`
- [A dyadic winding theorem without a degree upper bound or a cut](../outputs/Erdos64_Unrestricted_Rings.md) · `Erdos64_Unrestricted_Rings.md`
- [Erdős #64 · Weighted descent checkpoint](../outputs/Erdos64_Weighted_Descent_Handoff.md) · `Erdos64_Weighted_Descent_Handoff.md`
- [Exact routes after the reviewed checkpoint](../outputs/Erdos64_Weighted_Descent_Proofs.md) · `Erdos64_Weighted_Descent_Proofs.md`
- [Feedback vertex sets and exact dyadic cycles, 2026-11-29](../outputs/FeedbackVertexSets.txt) · `FeedbackVertexSets.txt`
- [A dyadic-multiple lemma for finite nilpotent covers, and all mixed networks](../outputs/NilpotentNetworks.txt) · `NilpotentNetworks.txt`
- [Erdős #64 for a Hamiltonian cubic triangle expansion with one missing triangle](../outputs/OneMissingTriangle.txt) · `OneMissingTriangle.txt`
- [Reproduction instructions](../outputs/REPRODUCE.md) · `REPRODUCE.md`
- [Erdős Problem #64 research handoff](../outputs/RESEARCH_HANDOFF.md) · `RESEARCH_HANDOFF.md`
- [Erdős Problem 64 | research log | resumed 2026-11-28](../outputs/ResearchLog.txt) · `ResearchLog.txt`
- [Dyadic cycles with a positive fraction of arbitrary triangle omissions](../outputs/SparseTriangleOmissions.txt) · `SparseTriangleOmissions.txt`
- [Hamiltonian quotients and the Erdős–Gyárfás question](../outputs/TriangleExpansionProof.txt) · `TriangleExpansionProof.txt`
- [Verification status at handoff](../outputs/VERIFICATION.md) · `VERIFICATION.md`

### shore_push

- [The active projection with both physical mates](../work/shore_push/ActiveMateCuts.md) · `ActiveMateCuts.md` — Use the minimum uniformly dyadically embedded two-mate pole in a globally least unrestricted counterexample, on the cubic branch, with the reciprocal exceptional labels and the two failed repairs in each orientation of SingletonAndMateRepair.md.
- [Rooted cyclic three-cuts in the simple active projection](../work/shore_push/ActiveRootedCuts.md) · `ActiveRootedCuts.md` — In the simple 3-connected orientation of L, take a proper cyclic three-cut through f.
- [Two-cut audit for the active projection](../work/shore_push/ActiveTwoCutAudit.md) · `ActiveTwoCutAudit.md` — Assume the reciprocal exceptional minimum-order uniformly embedded two-mate pole.
- [Nine reciprocal physical sectors can avoid dyadics simultaneously](../work/shore_push/AllNineSectors.md) · `AllNineSectors.md` — For every integer L there is a finite genuine reciprocal six-port pole B with its two physical mates, with girth greater than L, in which all nine physical sectors avoid every simple power-of-two cycle, at every length.
- [A physical power-of-two cycle in a bipartite graph with a spanning hexagon factor](../work/shore_push/AlternatingHexagonTurns.md) · `AlternatingHexagonTurns.md` — Let G be finite, nonempty, simple, bipartite, and of minimum degree at least three.
- [Rejoining the two same-color paths at their compulsory scale](../work/shore_push/AnchoredRailExchange.md) · `AnchoredRailExchange.md` — In an opposite-pair fusion test a possible wrong witness consists of two
- [Robust phase obstruction for the reciprocal directed projection](../work/shore_push/AperiodicRouting.md) · `AperiodicRouting.md` — Use the directed transition graph D and the bipartite graph J on eligible Y middles in ReciprocalPhases.md.
- [Pairing the four spokes at a secondary high vertex](../work/shore_push/ApexFourSpokes.md) · `ApexFourSpokes.md` — Use the notation of ApexTransversals.md with just one secondary high site y.
- [The top polynomial coefficient when other high vertices are on one side](../work/shore_push/ApexTransversals.md) · `ApexTransversals.md` — Let G be a globally least unrestricted dyadic-free counterexample, chosen edge-minimal at that order.
- [Contact comparisons without a tree assumption](../work/shore_push/ArbitraryRimComponents.md) · `ArbitraryRimComponents.md` — Let K be a connected union of neutral rings and their intervening α links in the uniform active projection.
- [Projective transfer across a balanced cyclic shore of a cubic signed graph](../work/shore_push/BalancedShoreTransfer.md) · `BalancedShoreTransfer.md` — Let R be a finite simple 2-connected cubic-interior graph with four degree-two sites.
- [Closed stars, local turns and seam lengths](../work/shore_push/BallSeamAudit.md) · `BallSeamAudit.md` — Let G be a globally minimum-order simple dyadic-free graph of minimum degree at least three.
- [Consecutive lengths in both shores of a physical two-edge cut](../work/shore_push/BothSeamShoresConsecutive.md) · `BothSeamShoresConsecutive.md` — Let $G$ be a minimum-order finite simple graph of minimum degree at least three without a cycle of power-of-two length.
- [Consecutive path lengths on both sides of a physical two-edge cut](../work/shore_push/BothShoreUnitSteps.md) · `BothShoreUnitSteps.md` — Suppose G has minimum order globally among finite nonempty simple graphs
- [Two levels of side rings suffice for the length comparisons](../work/shore_push/BranchRingRouting.md) · `BranchRingRouting.md` — Use the active projection and its neutral βγ rings from MarkedRingPacking.md.
- [Bridge-minimal maximum cuts and cubic torsos](../work/shore_push/BridgeOptimal.md) · `BridgeOptimal.md` — Assume G is an unrestricted globally least dyadic-free counterexample which happens to be cubic.
- [bundle grammar](../work/shore_push/bundle_grammar.txt) · `bundle_grammar.txt` · experiment data or checker record
- [Commuting matchings on the two retained row groups](../work/shore_push/CommutingPortAudit.md) · `CommutingPortAudit.md` — Retain X rows from A and C in a regular reciprocal smoothing.
- [Matchings that close through both physical mates](../work/shore_push/ConformalLinkages.md) · `ConformalLinkages.md` — Let B be the proper bipartite two-mate crossing shore of a globally least unrestricted counterexample that is cubic, with m vertices in each class.
- [Leaf rings occupying single complete runs of a hub rim](../work/shore_push/ContiguousHubRuns.md) · `ContiguousHubRuns.md` — Let a finite simple graph contain a hub cycle and pairwise disjoint leaf cycles, all disjoint from the hub.
- [Simultaneous contractions in an unrestricted least counterexample](../work/shore_push/ContractionCube.md) · `ContractionCube.md` — Let G be globally least by vertex count among counterexamples of minimum degree at least three, and M any matching consisting of edges on no triangle.
- [Simultaneous matchings contracted in a least counterexample](../work/shore_push/ContractionCubeAudit.md) · `ContractionCubeAudit.md` — Let M consist of pairwise vertex-disjoint triangle-free edges of a globally least-order dyadic-free graph G of minimum degree at least three.
- [Eliminating an entire second scale of rims](../work/shore_push/CorridorElimination.md) · `CorridorElimination.md` — Let a cubic graph have a spanning cycle factor.
- [A cycle through the four marked objects of the physical shore](../work/shore_push/CyclablePorts.md) · `CyclablePorts.md` — Under the hypotheses of `BridgeOptimal.md`, the physical shore P contains a simple cycle through both exposed vertices x,y and both monochromatic mate edges.
- [Small cuts in the exact six-deficiency crossing shore](../work/shore_push/CyclicCuts.md) · `CyclicCuts.md` — Let G be a globally least counterexample of minimum degree three which happens to be cubic.
- [Independent checks of the detour and marked-diameter arguments](../work/shore_push/DetourDiameterAudit.md) · `DetourDiameterAudit.md` — I found no graph-theoretic gap in `NineDetourIdentity.md` or `ShortMarkedDiameter.md` under their stated hard-shore hypotheses.
- [What perfect matchings detect about the two actual mates](../work/shore_push/DimerMatePaths.md) · `DimerMatePaths.md` — Let B have balanced parts X,Y of size m, with mates joining two marked X sites and two marked Y sites.
- [Reducing to six pairwise nonadjacent ports](../work/shore_push/DimerReduction.md) · `DimerReduction.md` — Assume the least finite counterexample is cubic.
- [A terminal path disjoint from a cycle on either side of a physical seam](../work/shore_push/DisjointPathInEitherShore.md) · `DisjointPathInEitherShore.md` — Let H be any finite connected simple graph with distinct designated
- [Two genuine cubic crossing end blocks with no physical dyadic across their seam](../work/shore_push/DisjointScaleShoreModel.md) · `DisjointScaleShoreModel.md` — There is a finite simple 2-connected cubic graph with a global maximum cut and a physical two-edge cut, one edge crossing and the other monochromatic, for which neither seam edge lies on any physical dyadic cycle.
- [The total length of two disjoint routes in a cubic section](../work/shore_push/DisjointSectionSwitch.md) · `DisjointSectionSwitch.md` — Let K be a finite simple 3-connected cubic graph with designated edge
- [The large single-run obstruction](../work/shore_push/DominantRunTests.md) · `DominantRunTests.md` — A full q-run has a path on q hub vertices, a leaf q-cycle, and a bijective matching between them.
- [Removing triple links and the structure of the doubled links](../work/shore_push/DoubleForest.md) · `DoubleForest.md` — In the forest-footprint reduction let J denote the compressed bipartite multigraph.
- [Width of recursively assembled proper shores in a least counterexample](../work/shore_push/EmbeddedForkSeries.md) · `EmbeddedForkSeries.md` — Let G be globally least by order among unrestricted dyadic-free simple graphs of minimum degree three or more.
- [A parity consequence for an exact short/long decoder](../work/shore_push/EvenMarkedCycles.md) · `EvenMarkedCycles.md` — Every finite connected bridgeless loopless cubic multigraph has a
- [Removing one βγ ring from the α quotient](../work/shore_push/FactorQuotientAudit.md) · `FactorQuotientAudit.md` — Use the simple cubic active projection of `ActiveMateCuts.md`.
- [Simultaneous finite cap obstructions and an actual-exterior converse](../work/shore_push/FiniteCapFamilyAudit.md) · `FiniteCapFamilyAudit.md` — The six native ports each have two distinguishable exterior sockets.
- [Two actual poles on a five-edge connection](../work/shore_push/FiveJoinPhase.md) · `FiveJoinPhase.md` — Let G be globally least by order among all finite simple nonempty dyadic-free graphs of minimum degree at least three.
- [Exact five-join data and the one-copy terminal-template obstruction](../work/shore_push/FiveJoinSingleUseBarrier.md) · `FiveJoinSingleUseBarrier.md` — Write `S_P,S_Q` for the sets of simple terminal path lengths of two physical dyadic-free ordinary poles.
- [A forest normal form for the independent six-port core](../work/shore_push/ForestFootprints.md) · `ForestFootprints.md` — Let B be the surviving six-port crossing graph in the least-counterexample reduction, after adjacent port removals.
- [Pair or triple every nonisolated port within twice its search radius](../work/shore_push/ForestPortMetric.md) · `ForestPortMetric.md` — Let T be a finite tree with k≥2 leaves, called ports, and maximum degree at most three.
- [A 3-connected capped two-pole of distance four forces a longer path or a short dyadic](../work/shore_push/FourDistancePole.md) · `FourDistancePole.md` — Let H be a finite simple graph with terminals s,t of degree two and all other vertices of degree at least three.
- [Four uncolored hexagonal faces and a toroidal six-deficiency classification](../work/shore_push/FourHexSurface.md) · `FourHexSurface.md` — Let B be a finite connected simple bipartite graph with degrees two or three, cellularly embedded in a closed orientable surface of genus g.
- [Removing the terminals of a minimum unrestricted two-pole](../work/shore_push/FourPortFusions.md) · `FourPortFusions.md` — Suppose a finite, connected, simple graph H with no cycle of length in D = {4,8,16,...} has precisely two degree-two vertices s,t and all other degrees at least three.
- [full bundle catalog](../work/shore_push/full_bundle_catalog.txt) · `full_bundle_catalog.txt` · experiment data or checker record
- [Dyadic path avoidance at a high geodesic bottleneck](../work/shore_push/GeodesicBottleneckAudit.md) · `GeodesicBottleneckAudit.md` — In a minimum pole $H$ as in `UnrestrictedPoleCuts.md`, suppose the two
- [What one and two geodesic buckets can force](../work/shore_push/GeodesicBucketAudit.md) · `GeodesicBucketAudit.md` — Let R be an isometric path in a simple square-free graph, with no triangle incident to its edges.
- [Shortest and second-shortest terminal routes in a cubic two-pole](../work/shore_push/GeodesicContacts.md) · `GeodesicContacts.md` — Let H be a finite connected simple graph with distinct degree-two sites s,t, cubic elsewhere, and no dyadic simple cycle.
- [From physical girth to an unrestricted-degree factor theorem](../work/shore_push/GirthFactorAndForest.md) · `GirthFactorAndForest.md` — Let G be a finite nonempty simple graph of minimum degree at least three and girth g≥8.
- [A shortest hexagon with all fifteen dyadic exterior ears](../work/shore_push/HexagonEarHorizon.md) · `HexagonEarHorizon.md` — Fix any power of two D ≥ 8 and any finite L ≥ D.
- [Directed orders give an exact descent through hexagons](../work/shore_push/HexagonOrderDescent.md) · `HexagonOrderDescent.md` — Let a finite physical graph contain vertex-disjoint six-cycles.
- [Exact mate count does not alone force a dyadic through both mates](../work/shore_push/HexSeamLengths.md) · `HexSeamLengths.md` — Take t disjoint hexagons in a line, each with alternate input and output triples.
- [Every colored image of the honeycomb theta has a short circuit](../work/shore_push/HexThetaKernel.md) · `HexThetaKernel.md` — The boundary of the four unit faces at (0,0), (1,0), (0,1), and (0,2) is a 16-cycle.
- [A logarithmic girth threshold for rings of one size](../work/shore_push/HomogeneousLogTurnSchedule.md) · `HomogeneousLogTurnSchedule.md` — Let a finite simple cubic graph have a spanning factor of cycles of a common length h≥5.
- [Physical terminal paths from interlaced rim switches](../work/shore_push/InterlacedRimMenus.md) · `InterlacedRimMenus.md` — Let `P` be a simple terminal path from `s` to `t`, and let `R` be the cycle obtained by adjoining the marked edge `e=ts`.
- [A two-path identity on a neutral rim with arbitrary chords](../work/shore_push/InterleavedRimChordIdentity.md) · `InterleavedRimChordIdentity.md` — Let a neutral projected ring have circumference h.
- [An entire rim of isolated ports even at arbitrarily large physical girth](../work/shore_push/IsolatedPortConcentration.md) · `IsolatedPortConcentration.md` — For q≥5 and any threshold D, take q copies of a rooted full binary tree gadget, with one extra incoming port at its root and 2^d downward port leaves all at distance d+1 from the incoming port, where d>D.
- [A same-order barrier for substitutions of decoded two-poles](../work/shore_push/JointRingBarrier.md) · `JointRingBarrier.md` — The sum-of-orders slack from three equal-label supports does not alone synchronize the two opposite shores.
- [Exact physical lifts in a family of labelled hexagons](../work/shore_push/LabeledHexagonLift.md) · `LabeledHexagonLift.md` — Use n>0 vertex-disjoint physical hexagons, each in the cyclic order XA,YB,XC,YA,XB,YC.
- [Large rings with few links to each neighbor](../work/shore_push/LargeRingSchedule.md) · `LargeRingSchedule.md` — Let a finite simple graph contain nonempty, vertex-disjoint rings of lengths in [l,h].
- [Exact rerouting of the marked cycles](../work/shore_push/LengthTransfers.md) · `LengthTransfers.md` — Assume the hypotheses of `BridgeOptimal.md` and use `CyclablePorts.md` for the cubic smoothing lemma.
- [A proper large six-port subgraph cannot occur in the mutual exceptional pole](../work/shore_push/LiteralSixPortInheritance.md) · `LiteralSixPortInheritance.md` — Let B be the crossing part of a minimum-order two-mate pole uniformly dyadically embedded in a globally least counterexample, with the mutual exceptional labels and six independent original ports of `SingletonAndMateRepair.md`.
- [Forests outside a longest terminal path](../work/shore_push/LongestPathForest.md) · `LongestPathForest.md` — Let $H$ be a finite simple square-free graph.
- [Independent check of the marked-cap example at arbitrary girth](../work/shore_push/MarkedCapCounterAudit.md) · `MarkedCapCounterAudit.md` — The checker `marked_cap_counter_audit.py` stores the fourteen-site cap by its explicit edge list.
- [A physical route through the second mate outside a three-lane chart](../work/shore_push/MarkedChartEar.md) · `MarkedChartEar.md` — In a triangle-free marked-edge chart let the branch vertices be s,t,v,y, with root mate st.
- [Integer differences for cycles through the two mate edges](../work/shore_push/MarkedGcdAudit.md) · `MarkedGcdAudit.md` — Fix one socket at each physical mate end in the simple orientation of `ActiveMateCuts.md`.
- [Physical three-lane paths in the exact two-mate shore](../work/shore_push/MarkedLaneShore.md) · `MarkedLaneShore.md` — Use the hypotheses of BridgeOptimal.md and CyclablePorts.md.
- [The complement of two nontriangular mates is connected](../work/shore_push/MarkedMiddleConnectivity.md) · `MarkedMiddleConnectivity.md` — Let T be the cubic 3-connected graph obtained by suppressing the two exposed vertices of an exact physical two-mate shore.
- [Three spanning trees after contracting the βγ rings](../work/shore_push/MarkedRingPacking.md) · `MarkedRingPacking.md` — Assume the minimum-pole, global leastness and reciprocal exceptional hypotheses of ActiveMateCuts.md.
- [Marked physical length tests](../work/shore_push/MarkedSocketTests.md) · `MarkedSocketTests.md` — In the fixed 16-by-16 reciprocal type table, the 13 independent binary socket permutations in `socket_table_full.json` give 8192 labeled configurations.
- [Matched geodesic rails of bandwidth two](../work/shore_push/MatchedGeodesicRails.md) · `MatchedGeodesicRails.md` — Let two internally vertex-disjoint s–t rails have d edges each.
- [Matching contractions, physical chords, and common periods](../work/shore_push/MatchingPeriods.md) · `MatchingPeriods.md` — Let J be a finite simple matching-covered bipartite graph with parts X,Y.
- [The outside vertices at a single cyclic block](../work/shore_push/MateDeletedBlockAudit.md) · `MateDeletedBlockAudit.md` — Use the two nontriangular nonadjacent mate hypotheses of MateDeletedBlocks.md, in the actual physical six-port shore.
- [The two cyclic blocks after deleting the four mate ends](../work/shore_push/MateDeletedBlocks.md) · `MateDeletedBlocks.md` — Assume the actual least-unrestricted, cubic, bridge-minimal maximum-cut six-port hypotheses of BridgeOptimal.md.
- [Six bipartite ports permit disjoint paths in each requested pairing](../work/shore_push/MateSwitches.md) · `MateSwitches.md` — Let B be the crossing graph of the exact (3,3) shore and let P add the two actual disjoint same-class mates.
- [The root torso of a least narrow cubic pole](../work/shore_push/MinimalNarrowTorsoAudit.md) · `MinimalNarrowTorsoAudit.md` — This audit assumes a finite simple, dyadic-free ordinary cubic pole `H` of least order among the poles with 2-connected cap and `b≤2d`.
- [Compatible closures of a minimum two-row support](../work/shore_push/MinimumSupportChain.md) · `MinimumSupportChain.md` — Use the hypotheses and physical incidences of `SyndromeTwoPoles.md`.
- [An absent row label gives a uniformly embedded smaller two-mate pole](../work/shore_push/MissingFanoPoint.md) · `MissingFanoPoint.md` — Take a bipartite six-deficiency graph B with m≥12 vertices per class, one pair of within-class mates on two of each side's three ports.
- [A missing Fano point produces a uniformly smaller two-mate pole](../work/shore_push/MissingPointAudit.md) · `MissingPointAudit.md` — Assume that the balanced crossing graph B with three ports on each side and its two actual mates occur as a uniform dyadic subdivision inside a globally least cubic counterexample.
- [Unequal children in a tree of physical forks](../work/shore_push/MixedForkEntropy.md) · `MixedForkEntropy.md` — Take a finite rooted full binary tree.
- [Entropy bound with increments from the leaf poles](../work/shore_push/MixedForkEntropyAudit.md) · `MixedForkEntropyAudit.md` — Consider a clean heterogeneous tree of same-sided binary forks with 3-connected capped leaf poles as in MixedForkEntropy.md.
- [Unequal-child fork tests](../work/shore_push/MixedForkStates.md) · `MixedForkStates.md` — Here a leaf is an internally dyadic-free ordinary cubic two-pole whose simple cap by the terminal edge is 3-connected.
- [Simultaneous choices on the two active sides](../work/shore_push/MixedLayerPhase.md) · `MixedLayerPhase.md` — In the reciprocal pole of SingletonAndMateRepair.md the induced crossing graph on all active X and all active Y sites is a union of even rims.
- [Complete parity-preserving contacts avoiding every two-link dyadic](../work/shore_push/ModularRailContacts.md) · `ModularRailContacts.md` — Take two disjoint rings of odd length p+1, each consisting of a rail indexed 0,...,p and its closing mate.
- [The global maximum-cut conditions do not force a marked chart in either direction](../work/shore_push/MutualChartCapObstruction.md) · `MutualChartCapObstruction.md` — For every integer g there is a finite simple cubic graph of girth at least g with a global maximum cut minimizing the number of crossing bridges.
- [The full terminal interval does not force a longer path without the degree hypotheses](../work/shore_push/NarrowPolePathData.md) · `NarrowPolePathData.md` — For each d=2^k≥64 there is a finite simple 2-connected dyadic-free graph with distinct degree-two terminals s,t and cubic neighbors of both, with distance d, longest simple terminal-path length exactly 2d, and every integer in [d,2d] attained for *each* …
- [Width of a cubic two-pole with a 3-connected cap](../work/shore_push/NarrowThreeConnectedExclusion.md) · `NarrowThreeConnectedExclusion.md` — Let H be finite, connected and simple, with two distinct nonadjacent vertices s,t of degree two and all other vertices of degree three.
- [Two disjoint odd cycles need not admit a common marked-edge route](../work/shore_push/NestedOddRims.md) · `NestedOddRims.md` — Take four disjoint concentric rim cycles of lengths 5, 9, 9, 5.
- [Up to two internal chords per neutral ring](../work/shore_push/NeutralRingChords.md) · `NeutralRingChords.md` — In the strip of `NeutralRingStrip.md`, allow each neutral ring at most two internal α chords.
- [A crossing dyadic forced by a long strip of neutral rings](../work/shore_push/NeutralRingStrip.md) · `NeutralRingStrip.md` — Work in the simple direction of MarkedRingPacking.md under its least-counterexample hypotheses.
- [A polynomial diameter bound for a tree of bounded neutral rings](../work/shore_push/NeutralTreeTransferAudit.md) · `NeutralTreeTransferAudit.md` — Use the active cubic model of `MarkedRingPacking.md` in its simple direction.
- [nine start](../work/shore_push/nine_start.txt) · `nine_start.txt` · experiment data or checker record
- [An integral two-unit identity for the actual mate path totals](../work/shore_push/NineDetourIdentity.md) · `NineDetourIdentity.md` — Fix a genuine (3,3) hard shore and any physical two-mate cycle R that
- [A nine-edge path in a dyadic-free ordinary pole with a 2-connected cap](../work/shore_push/NineEdgeTerminalPath.md) · `NineEdgeTerminalPath.md` — Let `H` be a finite connected simple graph with distinct nonadjacent vertices `s,t` of degree exactly two.
- [Nine physical sectors of a reciprocal donor](../work/shore_push/NineSectorAudit.md) · `NineSectorAudit.md` — Use A={1,2}, B={5,6} and C={4,7}.
- [Simultaneous square orbits in the regular core](../work/shore_push/NineSquareVoltage.md) · `NineSquareVoltage.md` — In an arbitrary permutation cover of K₃,₃ with s sheets, the binary signs of its nine square holonomies have even sum in each row and column, indexing by the omitted pair of base groups.
- [Two matched rails for which every hole gives the same two nondyadic periods](../work/shore_push/OddBlockMatchedHoles.md) · `OddBlockMatchedHoles.md` — Take `k≥2`, `g=4k−1` and any odd integer `t≥3`.
- [A unit change at a specified deleted edge](../work/shore_push/OddPeripheralRoot.md) · `OddPeripheralRoot.md` — Let F be finite, simple, cubic and 3-connected, with edge e=st.
- [Consecutive terminal lengths in a 3-connected completion](../work/shore_push/OddPeripheralTerminalLengths.md) · `OddPeripheralTerminalLengths.md` — Let $F$ be a finite simple 3-connected graph, let $e=st$ be an edge, and write $H=F-e$.
- [A simultaneous four-path terminal spectrum](../work/shore_push/OddSwitches.md) · `OddSwitches.md` — Let G be a finite simple 3-connected cubic graph, e=st an edge, and C,D vertex-disjoint simple cycles avoiding s and t.
- [Cycles outside a physical two-mate routing](../work/shore_push/OffRailResidues.md) · `OffRailResidues.md` — Assume the exact hard (3,3) shore of `SixPortNonrigidity.md`.
- [One-copy peripheral-cycle detour and an interface-tree bound](../work/shore_push/OneCopyPeripheralAudit.md) · `OneCopyPeripheralAudit.md` — Let R be a genuine two-mate rim visiting s≥1 spare sites, with crossing rails P,Q in the exact hard six-port crossing graph B.
- [A two-pole with three same-side links](../work/shore_push/OneSidedTwoPole.md) · `OneSidedTwoPole.md` — Consider a simple ordinary two-pole R, with distinct degree-two terminals and otherwise degree three, uniformly dyadically represented in a globally least unrestricted cubic counterexample.
- [Two disjoint paths with one prescribed joint arithmetic condition](../work/shore_push/OppositePortFusions.md) · `OppositePortFusions.md` — Suppose a globally least unrestricted counterexample has order N and contains
- [A nearly half-full balanced bundle with no physical dyadic](../work/shore_push/OrderedRingBundle.md) · `OrderedRingBundle.md` — For every D=2^j≥32 let H=D+4 and t=D/2−4.
- [Matchings and physical routes after deleting the six ports](../work/shore_push/OrdinarySocketMatchings.md) · `OrdinarySocketMatchings.md` — Assume the reciprocal exceptional case with the two failed single-odd repairs on each side of SingletonAndMateRepair.md.
- [Commuting permutations excluded in a physical two-row projection](../work/shore_push/PartialMonodromy.md) · `PartialMonodromy.md` — Consider any of the regular smoothings in ReciprocalSmoothing.md, with K sheets.
- [A physical step of two from a peripheral cycle off the rails](../work/shore_push/PeripheralMateStep.md) · `PeripheralMateStep.md` — Let B be an exact hard (3,3) shore as in `OffRailResidues.md`.
- [Applying the exact one-shore increment to a genuine chain of three-cuts](../work/shore_push/PeripheralThreeCutChains.md) · `PeripheralThreeCutChains.md` — Use the full cyclic three-cut chain of a hard (3,3) crossing graph B
- [Two marked vertices in a cubic Pfaffian completion](../work/shore_push/PfaffianPunctureAudit.md) · `PfaffianPunctureAudit.md` — Let Q be finite, simple, cubic, 3-connected, bipartite and Pfaffian.
- [Two arbitrary vertex deletions in a cubic bipartite Pfaffian graph](../work/shore_push/PfaffianTwoHoles.md) · `PfaffianTwoHoles.md` — Let K be finite, simple, cubic, bipartite, 3-connected and Pfaffian.
- [The physical two-mate trees and the common rims](../work/shore_push/PhysicalRims.md) · `PhysicalRims.md` — Use the reciprocal exceptional pole with both failed corrections as in SingletonAndMateRepair.md.
- [Planar bipartite graphs of total cubic deficiency six](../work/shore_push/PlanarSix.md) · `PlanarSix.md` — Let B be finite, simple, planar and bipartite, with every degree two or three and exactly six degree-two vertices.
- [Matching extensions in a proper balanced six-deficiency graph](../work/shore_push/PortMatchings.md) · `PortMatchings.md` — Let G be a globally least dyadic-free finite simple graph of minimum degree three, and suppose G is cubic.
- [A prescribed dyadic path can fail the two mate switches](../work/shore_push/PrescribedMateAnchor.md) · `PrescribedMateAnchor.md` — Start with the Heawood graph on 0 through 13.
- [Primitive cubic root torsos with substituted edges](../work/shore_push/PrimitiveStemSubstitutions.md) · `PrimitiveStemSubstitutions.md` — Consider a primitive simple 3-connected cubic root torso with nontrivial ordinary cubic two-pole edge replacements that are strictly wide, as holds for proper replacements in a least narrow pole.
- [The marked triangular prism occurs in a genuine six-port crossing end block](../work/shore_push/PrismDonor.md) · `PrismDonor.md` — There is a simple triangle-free, square-free cubic graph on 50 vertices whose exhibited bridge-minimal maximum cut has a 34-vertex six-port crossing end block.
- [Physical restrictions outside the parity-obstructing prism](../work/shore_push/PrismExterior.md) · `PrismExterior.md` — Use the prism of TwoMarkedDecoder.md.
- [Both protected lengths at one scale can miss the physical mate cycle](../work/shore_push/ProtectedLengthsAtOneScale.md) · `ProtectedLengthsAtOneScale.md` — For every power of two D≥16 and every finite L≥D+2 there is a finite
- [Two exact lengths for a protected pair in a six-port shore](../work/shore_push/ProtectedPairDescent.md) · `ProtectedPairDescent.md` — Suppose a graph of globally minimum counterexample order N is cubic.
- [Testing both ends of a physical two-edge cut](../work/shore_push/PuncturedShoreMatching.md) · `PuncturedShoreMatching.md` — Let a least-order unrestricted counterexample split across two edges with distinct nonadjacent terminals on each side.
- [A short multiple-of-four cycle for physical terminal paths](../work/shore_push/PuncturedTerminalRims.md) · `PuncturedTerminalRims.md` — Let H be finite and simple with two distinct nonadjacent degree-two terminals s,t, every other degree at least three, and F=H+st 3-connected.
- [Local obstructions and the exceptional six-port profile](../work/shore_push/ReciprocalGrowth.md) · `ReciprocalGrowth.md` — The two reciprocal singular boundary minors and all four failed marked repairs in SingletonAndMateRepair.md are jointly realizable in a square-free graph.
- [Reciprocal physical paths and directed phases](../work/shore_push/ReciprocalPhases.md) · `ReciprocalPhases.md` — Use the reciprocal exceptional form in `SingletonAndMateRepair.md` and `OneSidedTwoPole.md`.
- [The 24 regular smoothings of a reciprocal pole](../work/shore_push/ReciprocalSmoothing.md) · `ReciprocalSmoothing.md` — Use a reciprocal exceptional donor as characterized in `SingletonAndMateRepair.md`: each shore has groups A={1,2}, B={5,6}, C={4,7} of sizes K,K+2,K, and two rare sites labeled 3 with the actual same-shore mate between them.
- [Large physical ring systems with a positive density of missing contacts](../work/shore_push/ReflectedRingPackets.md) · `ReflectedRingPackets.md` — Let finitely many nonempty, pairwise vertex-disjoint simple rims have integer lengths in [l,h], with l≥10000.
- [Independent audit of the repeated-fork exclusion](../work/shore_push/RepeatedForkAudit.md) · `RepeatedForkAudit.md` — I checked the all-orders reduction in SerialWidthMargin.md and RepeatedForkExclusion.md against the hypotheses of an ordinary cubic two-pole with distinct nonadjacent terminals and 3-connected cap.
- [Repeating the same-sided fork cannot turn a 3-connected cap into a narrow clean pole](../work/shore_push/RepeatedForkExclusion.md) · `RepeatedForkExclusion.md` — Let P be finite, simple and connected, with two nonadjacent degree-two terminals s,t and all other vertices cubic.
- [Exact length ranges for physical rim routings](../work/shore_push/RimTransitionAudit.md) · `RimTransitionAudit.md` — In the reciprocal capped crossing graph, select bit-4 sites on both shores.
- [Deciding all rings of identical two-terminal poles](../work/shore_push/ring_spectrum.md) · `ring_spectrum.md` — Let P be a finite connected simple graph with two distinct terminals of degree at least two and all its other vertices of degree at least three.
- [Deleting a virtual edge preserves an entire charged terminal spectrum](../work/shore_push/RootedDecoder.md) · `RootedDecoder.md` — For a graph P with distinct terminals u,v, write A(P) for the lengths of its simple u–v paths plus one.
- [Component splitting with a single virtual cap](../work/shore_push/RootedFlagClosure.md) · `RootedFlagClosure.md` — Write P for a genuine reciprocal pole, B for its crossing incidence matrix and H=P−E₄₄, where E₄₄ comprises all actual edges with both Fano labels 4.
- [A five-identity obstruction at the distinguished G40 root](../work/shore_push/RootedOffsetAudit.md) · `RootedOffsetAudit.md` — Let Q be the archived cubic graph with edge 20–23 deleted.
- [A prescribed edge and a disjoint cycle](../work/shore_push/RopeSquareAudit.md) · `RopeSquareAudit.md` — Let $F$ be a finite simple 3-connected graph, $st$ a specified edge and $H=F-st$.
- [Three offsets at the same physical two-edge cut](../work/shore_push/SeamContractionOffsets.md) · `SeamContractionOffsets.md` — In a globally least counterexample consider a two-edge cut ac,bd with
- [Cycles through endpoints of a two-edge cut](../work/shore_push/SeamLocalCycles.md) · `SeamLocalCycles.md` — Let $G$ be a globally minimum-order finite simple graph of minimum degree at least three having no simple cycle of power-of-two length.
- [Synchronization on a three-edge cut](../work/shore_push/SeamPairDescent.md) · `SeamPairDescent.md` — Assume a globally least unrestricted counterexample contains the crossing graph B of a proper uniformly dyadically embedded two-mate pole.
- [Simultaneous cycle switches at a separating rim](../work/shore_push/SeparatingRimSwitch.md) · `SeparatingRimSwitch.md` — Let G be a finite simple cubic 3-connected graph, let e=st be a marked edge, and let C,D be vertex-disjoint cycles avoiding s,t.
- [Size of a genuine least-host shore at bounded terminal circumference](../work/shore_push/SeparatorToughness.md) · `SeparatorToughness.md` — Suppose G has minimum order among counterexamples to the unrestricted minimum-degree-three statement.
- [Two disjoint geodesics in a minimum narrow cubic pole](../work/shore_push/SerialGeodesicCycle.md) · `SerialGeodesicCycle.md` — Among all finite simple connected dyadic-free cubic-interior two-poles with a 2-connected cap and longest terminal path b≤2d, where d is terminal distance, choose H of minimum order, if one exists.
- [Serial cubic lane bounds and substitutions](../work/shore_push/SerialLaneAudit.md) · `SerialLaneAudit.md` — In a cubic 3-connected cap orient every proper cyclic three-edge cut through the marked edge towards its first terminal.
- [A uniform terminal width margin for dyadic-free cubic poles](../work/shore_push/SerialWidthMargin.md) · `SerialWidthMargin.md` — Let H be a finite connected simple dyadic-free two-pole with precisely two degree-two vertices s,t, both nonadjacent, and with all other vertices cubic.
- [Transformations of an ordinary two-pole at arbitrary order](../work/shore_push/SeriesParallelPoles.md) · `SeriesParallelPoles.md` — Let H be connected, simple and internally free of dyadic cycles, with distinct terminals of degree two and every other vertex of degree at least three.
- [Every saturated six-tip shell of order at most seven forces a dyadic](../work/shore_push/SevenJunctionBarrier.md) · `SevenJunctionBarrier.md` — Puncture one terminal of each of the two distinct collared donors.
- [One high vertex can obstruct prescribed odd-cycle switches](../work/shore_push/SharedHighSwitch.md) · `SharedHighSwitch.md` — Take an 11-cycle C in the order t,L,a1,a2,a3,a4,b1,b2,b3,b4,R and add LR.
- [A diameter bound for three marked edges and for residue-rigid shores](../work/shore_push/ShortMarkedDiameter.md) · `ShortMarkedDiameter.md` — Routing estimate.
- [Independent checks on the simultaneous protected paths](../work/shore_push/SimultaneousProtectedScaleAudit.md) · `SimultaneousProtectedScaleAudit.md` — Let D be a power of two at least 32, L≥D+2, and g>100(L+D+10).
- [Toggling a specified mate with a unit change in physical length](../work/shore_push/SingleMateUnitSwitch.md) · `SingleMateUnitSwitch.md` — Use the exact hard (3,3) crossing shore B of CyclicCuts.md, in a
- [Both mates on one passage through a chain of βγ rings](../work/shore_push/SinglePassRingChain.md) · `SinglePassRingChain.md` — Use two distinct marked factor rings U,V as in `UnboundedRingExcursions.md`.
- [Singleton port labels and the exceptional two-mate syndrome](../work/shore_push/SingletonAndMateRepair.md) · `SingletonAndMateRepair.md` — Work in a two-mate pole of minimum order among those occurring as uniform dyadic subdivisions in a globally least cubic host.
- [Six-deficit bipartite subgraphs and odd cycle transversals of a minimum two-pole](../work/shore_push/SixDeficitTransversal.md) · `SixDeficitTransversal.md` — Let H be a minimum-order connected dyadic-free graph with exactly two degree-two terminals and cubic interior.
- [The exact two-mate shore cannot have a single disjoint length sum](../work/shore_push/SixPortNonrigidity.md) · `SixPortNonrigidity.md` — Assume the original globally least unrestricted counterexample is
- [An exact two-mate repair of the affine two-link obstruction](../work/shore_push/SixSpokeExchange.md) · `SixSpokeExchange.md` — Use the matched rails of ModularRailContacts.md.
- [All six protected pairs can hit the same two lengths and still miss the target](../work/shore_push/SixSynchronizedPaths.md) · `SixSynchronizedPaths.md` — Fix a dyadic D≥32 and a finite horizon L≥D+2.
- [Congruences in a solid ring with an arbitrary internal matching](../work/shore_push/SolidRimGaps.md) · `SolidRimGaps.md` — Use a neutral, uniformly doubled, bipartite h-cycle with additional unit chords at all its hidden sites, forming a matching.
- [Ducoffe–Dumitru and two-terminal counterexample searches](../work/shore_push/sources.md) · `sources.md` — Ducoffe and Dumitru minimize (vertex count, edge count) lexicographically within the specified class.
- [Residues from a spanning pair of physical rails](../work/shore_push/SpanningMateResidues.md) · `SpanningMateResidues.md` — Let B be the exact bipartite (3,3) six-port shore of `SixPortNonrigidity.md`.
- [Shortening a specified near-power rim](../work/shore_push/SpecifiedRimShortening.md) · `SpecifiedRimShortening.md` — Assume the smaller-shore hypotheses of SeamLocalCycles.md.
- [A marked edge in a tree of three-edge splices](../work/shore_push/SpliceSpectra.md) · `SpliceSpectra.md` — Use a bare vertex with three named sockets (zero internal length for every turn).
- [Forcing an exact dyadic from independent disjoint-route increments](../work/shore_push/StripDifferenceBound.md) · `StripDifferenceBound.md` — Consider a chain of physical cubic sections as in
- [Two exceptional incidence rows give ordinary two-terminal poles](../work/shore_push/SyndromeTwoPoles.md) · `SyndromeTwoPoles.md` — Let G be a globally least unrestricted counterexample of order N, cubic on this branch.
- [Two vertex-disjoint odd cycles or a balancing vertex](../work/shore_push/TangledDescent.md) · `TangledDescent.md` — Let G be a least-order counterexample to the unrestricted Erdős–Gyárfás question.
- [Length consequences of independent cycle switches](../work/shore_push/TerminalMetricSwitches.md) · `TerminalMetricSwitches.md` — Let H=G−st for a simple cubic 3-connected graph G, with terminal distance d and longest simple terminal-path length b.
- [A narrow cubic two-pole cannot have an almost spanning terminal path](../work/shore_push/TerminalWidth.md) · `TerminalWidth.md` — Let H be finite, connected, simple, with two distinct degree-two terminals s,t and all other degrees three.
- [A dyadic cycle with a spanning factor of length-three thetas](../work/shore_push/ThetaFactorPoles.md) · `ThetaFactorPoles.md` — Let H consist of disjoint copies of θ(3,3,3), together with a matching on their middle vertices that leaves at most two of those sites unmatched.
- [Physical path intervals in unions of length-three thetas](../work/shore_push/ThetaTrees.md) · `ThetaTrees.md` — Assume B is a finite simple bipartite graph of maximum degree three with no dyadic cycle.
- [A thin high-girth quotient forces a physical dyadic cycle](../work/shore_push/ThinRingTurns.md) · `ThinRingTurns.md` — In the reciprocal active projection let W be the ring graph of βγ, retaining α links.
- [Three lanes through the ends of a cubic pole](../work/shore_push/ThreeLaneSpacing.md) · `ThreeLaneSpacing.md` — Let `F` be a finite simple 3-connected cubic graph, `st` an edge, and `H=F−st`.
- [A cyclic three-edge cut in a narrow cubic pole](../work/shore_push/ThreeLongChannels.md) · `ThreeLongChannels.md` — Let H be a finite simple cubic-interior pole with two nonadjacent degree-two vertices s,t.
- [All six completed X-smoothing tests can return the same spurious dyadic](../work/shore_push/ThreeMatchingSurgery.md) · `ThreeMatchingSurgery.md` — Let B be a crossing bipartite six-port shore.
- [One-cap comparison on a homogeneous three-edge seam](../work/shore_push/ThreePoleContainmentAudit.md) · `ThreePoleContainmentAudit.md` — Assume both caps are in the independent, no-cross-neighbor residual case of `SeamPairDescent.md`.
- [Three simultaneous rim links bound actual terminal-path spread](../work/shore_push/ThreeRimFeet.md) · `ThreeRimFeet.md` — Let P be a simple s–t path of length L and Z a disjoint simple cycle
- [Exact doubling across a uniform three-edge seam](../work/shore_push/ThreeSeamAudit.md) · `ThreeSeamAudit.md` — Suppose a cyclic three-edge cut of the six-port crossing graph separates the three old X ports from the three old Y ports.
- [Independent check of the reciprocal girth construction](../work/shore_push/ThreeSwitchAudit.md) · `ThreeSwitchAudit.md` — The construction in `ThreeSwitchGirth.md` gives a finite genuine reciprocal two-mate pole of girth exceeding any prescribed finite L.
- [Three switches preserve the reciprocal pole at arbitrarily large girth](../work/shore_push/ThreeSwitchGirth.md) · `ThreeSwitchGirth.md` — Start with a reciprocal six-deficiency crossing pole B.
- [Rooting physical fragments in a width-three completion](../work/shore_push/ThreeTreeFragments.md) · `ThreeTreeFragments.md` — For a simple connected graph with minimum degree at least two and at most
- [Finite completion of the actual tracker without adding monochromatic edges](../work/shore_push/TrackerWithoutNewMates.md) · `TrackerWithoutNewMates.md` — For every finite L≥8,385,632 the repaired six-port tracker embeds as
- [Why a uniform local replacement must use information from the exterior](../work/shore_push/TwelveSocketCapObstruction.md) · `TwelveSocketCapObstruction.md` — Remove six pairwise independent crossing ports from the (3,3) shore.
- [A physical unit switch for either specified mate](../work/shore_push/TwoHolePhysicalMateSwitch.md) · `TwoHolePhysicalMateSwitch.md` — Assume the hard exact $(3,3)$ shore hypotheses of CyclicCuts.md.
- [A short link and a long link whose errors cancel exactly](../work/shore_push/TwoMarkedDecoder.md) · `TwoMarkedDecoder.md` — Let B be a proper balanced six-port graph uniformly embedded with its two actual mates in a globally least unrestricted counterexample.
- [Smaller-graph substitutions at the two terminals](../work/shore_push/TwoPortPadding.md) · `TwoPortPadding.md` — Let a globally least counterexample have a two-edge cut with disjoint shores of orders p and q and distinct boundary vertices on each side.
- [Distance between actual mate contacts in the βγ ring quotient](../work/shore_push/UnboundedRingExcursions.md) · `UnboundedRingExcursions.md` — Fix positive integers k and g.
- [A physical dyadic when no single full hub run dominates](../work/shore_push/UnequalHubRuns.md) · `UnequalHubRuns.md` — Consider disjoint simple leaf cycles and one hub cycle whose cyclic order consists of one consecutive full run per leaf.
- [Equal-order cut shores and bounded terminal padding](../work/shore_push/UniformPaddingBarrier.md) · `UniformPaddingBarrier.md` — Let a dyadic length mean a power of two at least four.
- [Exact dyadic routing through a fixed six-port cap](../work/shore_push/UniversalCapAudit.md) · `UniversalCapAudit.md` — There are two exterior sockets per native site, each exterior neighbor distinct.
- [A terminal spectrum bound without an upper degree assumption](../work/shore_push/UnrestrictedPeripheralSpectrum.md) · `UnrestrictedPeripheralSpectrum.md` — Let H be finite simple with two distinct nonadjacent degree-two
- [Separators of a minimum ordinary two-pole](../work/shore_push/UnrestrictedPoleCuts.md) · `UnrestrictedPoleCuts.md` — Assume that there exists a finite nonempty simple connected dyadic-free
- [A unique virtual dyadic that cannot be normalized by a rim switch](../work/shore_push/VirtualDyadicNormalizationBarrier.md) · `VirtualDyadicNormalizationBarrier.md` — Fix a power of two $D\ge16$ and an arbitrary finite horizon $L>D+4$.
- [Weighted cycles constrain real terminal paths and both mate edges](../work/shore_push/WeightedTerminalRails.md) · `WeightedTerminalRails.md` — Let F be a finite simple 3-connected cubic graph.
- [Keeping whole components while preserving a 3-connected cap](../work/shore_push/WholeComponentSparsification.md) · `WholeComponentSparsification.md` — Let F be a finite simple 3-connected graph and W a set of k≥3 marked sites.

### structural

- [A normal abelian subgroup in a cubic graph given by three matchings](../work/structural/2026-11-28_abelian_normal_actions.md) · `2026-11-28_abelian_normal_actions.md`
- [Cubic bipartite Hamiltonian graphs with an affine third matching](../work/structural/2026-11-28_affine_matching.md) · `2026-11-28_affine_matching.md`
- [2026-11-28 Affine Match check](../work/structural/2026-11-28_AffineMatch_check.txt) · `2026-11-28_AffineMatch_check.txt` · experiment data or checker record
- [2026-11-28 biclique check](../work/structural/2026-11-28_biclique_check.txt) · `2026-11-28_biclique_check.txt` · experiment data or checker record
- [2026-11-28 biclique color cert](../work/structural/2026-11-28_biclique_color_cert.txt) · `2026-11-28_biclique_color_cert.txt` · experiment data or checker record
- [2026-11-28 biclique color full12](../work/structural/2026-11-28_biclique_color_full12.txt) · `2026-11-28_biclique_color_full12.txt` · experiment data or checker record
- [2026-11-28 biclique color refine](../work/structural/2026-11-28_biclique_color_refine.txt) · `2026-11-28_biclique_color_refine.txt` · experiment data or checker record
- [2026-11-28 biclique color refine12](../work/structural/2026-11-28_biclique_color_refine12.txt) · `2026-11-28_biclique_color_refine12.txt` · experiment data or checker record
- [2026-11-28 biclique color refine2](../work/structural/2026-11-28_biclique_color_refine2.txt) · `2026-11-28_biclique_color_refine2.txt` · experiment data or checker record
- [2026-11-28 biclique final check](../work/structural/2026-11-28_biclique_final_check.txt) · `2026-11-28_biclique_final_check.txt` · experiment data or checker record
- [2026-11-28 biclique resolution](../work/structural/2026-11-28_biclique_resolution.txt) · `2026-11-28_biclique_resolution.txt` · experiment data or checker record
- [2026-11-28 biclique rup full12](../work/structural/2026-11-28_biclique_rup_full12.txt) · `2026-11-28_biclique_rup_full12.txt` · experiment data or checker record
- [2026-11-28 biclique rup short](../work/structural/2026-11-28_biclique_rup_short.txt) · `2026-11-28_biclique_rup_short.txt` · experiment data or checker record
- [2026-11-28 biclique sat 3](../work/structural/2026-11-28_biclique_sat_3.txt) · `2026-11-28_biclique_sat_3.txt` · experiment data or checker record
- [2026-11-28 biclique sat 4](../work/structural/2026-11-28_biclique_sat_4.txt) · `2026-11-28_biclique_sat_4.txt` · experiment data or checker record
- [2026-11-28 biclique short12](../work/structural/2026-11-28_biclique_short12.txt) · `2026-11-28_biclique_short12.txt` · experiment data or checker record
- [2026-11-28 biclique short relations](../work/structural/2026-11-28_biclique_short_relations.txt) · `2026-11-28_biclique_short_relations.txt` · experiment data or checker record
- [Branching a graph over selected vertices cannot first produce a two-pole](../work/structural/2026-11-28_branched_poles.md) · `2026-11-28_branched_poles.md`
- [2026-11-28 Class Two Cycles check](../work/structural/2026-11-28_ClassTwoCycles_check.txt) · `2026-11-28_ClassTwoCycles_check.txt` · experiment data or checker record
- [2026-11-28 Class Two Graph check](../work/structural/2026-11-28_ClassTwoGraph_check.txt) · `2026-11-28_ClassTwoGraph_check.txt` · experiment data or checker record
- [A 16-cycle in every nonabelian class-two three-shift Haar graph](../work/structural/2026-11-28_commuting_conjugate.md) · `2026-11-28_commuting_conjugate.md`
- [2026-11-28 Conjugate Words check](../work/structural/2026-11-28_ConjugateWords_check.txt) · `2026-11-28_ConjugateWords_check.txt` · experiment data or checker record
- [2026-11-28 cubic density check](../work/structural/2026-11-28_cubic_density_check.txt) · `2026-11-28_cubic_density_check.txt` · experiment data or checker record
- [Every finite cubic graph has an even cycle of length 2 or 4 modulo 6](../work/structural/2026-11-28_cubic_even_mod_three.md) · `2026-11-28_cubic_even_mod_three.md`
- [2026-11-28 ear profiles4](../work/structural/2026-11-28_ear_profiles4.txt) · `2026-11-28_ear_profiles4.txt` · experiment data or checker record
- [2026-11-28 ear profiles5](../work/structural/2026-11-28_ear_profiles5.txt) · `2026-11-28_ear_profiles5.txt` · experiment data or checker record
- [The gcd of the even cycle lengths of a finite simple graph of minimum degree three is 2 or 4](../work/structural/2026-11-28_even_cycle_gcd.md) · `2026-11-28_even_cycle_gcd.md`
- [2026-11-28 even density census](../work/structural/2026-11-28_even_density_census.txt) · `2026-11-28_even_density_census.txt` · experiment data or checker record
- [Even cycle lengths modulo three in subdivisions of a clique](../work/structural/2026-11-28_even_mod_clique.md) · `2026-11-28_even_mod_clique.md`
- [2026-11-28 even mod skeleton](../work/structural/2026-11-28_even_mod_skeleton.txt) · `2026-11-28_even_mod_skeleton.txt` · experiment data or checker record
- [A girth-sensitive circumference obstruction for triangle expansions](../work/structural/2026-11-28_girth_expansion.md) · `2026-11-28_girth_expansion.md`
- [Triangle expansions of cubic graphs with circumference at least half the order](../work/structural/2026-11-28_half_circumference.md) · `2026-11-28_half_circumference.md`
- [2026-11-28 hexagonal cycles](../work/structural/2026-11-28_hexagonal_cycles.txt) · `2026-11-28_hexagonal_cycles.txt` · experiment data or checker record
- [Independent sets and small bipartite edge cuts in a least cubic counterexample](../work/structural/2026-11-28_independent_expansion.md) · `2026-11-28_independent_expansion.md`
- [Diameter obstruction for a triangle expansion with omissions](../work/structural/2026-11-28_mixed_diameter.md) · `2026-11-28_mixed_diameter.md`
- [2026-11-28 mixed diameter check](../work/structural/2026-11-28_mixed_diameter_check.txt) · `2026-11-28_mixed_diameter_check.txt` · experiment data or checker record
- [2026-11-28 mixed large check](../work/structural/2026-11-28_mixed_large_check.txt) · `2026-11-28_mixed_large_check.txt` · experiment data or checker record
- [2026-11-28 mixed small check](../work/structural/2026-11-28_mixed_small_check.txt) · `2026-11-28_mixed_small_check.txt` · experiment data or checker record
- [General minimum-degree form of the orbit plateau theorem](../work/structural/2026-11-28_orbit_general_degree.md) · `2026-11-28_orbit_general_degree.md`
- [2026-11-28 orbit phase check](../work/structural/2026-11-28_orbit_phase_check.txt) · `2026-11-28_orbit_phase_check.txt` · experiment data or checker record
- [2026-11-28 orbit plateaus](../work/structural/2026-11-28_orbit_plateaus.txt) · `2026-11-28_orbit_plateaus.txt` · experiment data or checker record
- [2026-11-28 orbit profile check](../work/structural/2026-11-28_orbit_profile_check.txt) · `2026-11-28_orbit_profile_check.txt` · experiment data or checker record
- [2026-11-28 orbit ring](../work/structural/2026-11-28_orbit_ring.txt) · `2026-11-28_orbit_ring.txt` · experiment data or checker record
- [2026-11-28 orbit ring 64](../work/structural/2026-11-28_orbit_ring_64.txt) · `2026-11-28_orbit_ring_64.txt` · experiment data or checker record
- [Cubic graphs with a tree as the orbit quotient of a finite 2-group](../work/structural/2026-11-28_orbit_tree.md) · `2026-11-28_orbit_tree.md`
- [Cubic graphs with at most one cycle in a 2-group orbit quotient](../work/structural/2026-11-28_orbit_unicyclic.md) · `2026-11-28_orbit_unicyclic.md`
- [2026-11-28 orbit words](../work/structural/2026-11-28_orbit_words.txt) · `2026-11-28_orbit_words.txt` · experiment data or checker record
- [2026-11-28 orbit words extended](../work/structural/2026-11-28_orbit_words_extended.txt) · `2026-11-28_orbit_words_extended.txt` · experiment data or checker record
- [replay](../work/structural/2026-11-28_pinned_replay/replay.txt) · `2026-11-28_pinned_replay/replay.txt` · experiment data or checker record
- [Even cycles modulo six in planar graphs and in graphs of minimum degree four](../work/structural/2026-11-28_planar_even_mod_three.md) · `2026-11-28_planar_even_mod_three.md`
- [Two layers around a minimum cycle above a power](../work/structural/2026-11-28_proper_ear_layers.md) · `2026-11-28_proper_ear_layers.md`
- [2026-11-28 root base](../work/structural/2026-11-28_root_base.txt) · `2026-11-28_root_base.txt` · experiment data or checker record
- [2026-11-28 root controls](../work/structural/2026-11-28_root_controls.txt) · `2026-11-28_root_controls.txt` · experiment data or checker record
- [2026-11-28 root gadget run](../work/structural/2026-11-28_root_gadget_run.txt) · `2026-11-28_root_gadget_run.txt` · experiment data or checker record
- [2026-11-28 root min48 classes](../work/structural/2026-11-28_root_min48_classes.txt) · `2026-11-28_root_min48_classes.txt` · experiment data or checker record
- [2026-11-28 root minimum reproduced](../work/structural/2026-11-28_root_minimum_reproduced.txt) · `2026-11-28_root_minimum_reproduced.txt` · experiment data or checker record
- [2026-11-28 root nauty](../work/structural/2026-11-28_root_nauty.txt) · `2026-11-28_root_nauty.txt` · experiment data or checker record
- [2026-11-28 root path controls](../work/structural/2026-11-28_root_path_controls.txt) · `2026-11-28_root_path_controls.txt` · experiment data or checker record
- [Series classes and the cost of large-treewidth seeds](../work/structural/2026-11-28_series_budget.md) · `2026-11-28_series_budget.md`
- [Erdős–Gyárfás structural work, 2026-11-28](../work/structural/2026-11-28_structural_notes.md) · `2026-11-28_structural_notes.md`
- [2026-11-28 Three Rows check](../work/structural/2026-11-28_ThreeRows_check.txt) · `2026-11-28_ThreeRows_check.txt` · experiment data or checker record
- [2026-11-28 two apex endblocks](../work/structural/2026-11-28_two_apex_endblocks.txt) · `2026-11-28_two_apex_endblocks.txt` · experiment data or checker record
- [2026-11-28 two group orbits](../work/structural/2026-11-28_two_group_orbits.txt) · `2026-11-28_two_group_orbits.txt` · experiment data or checker record
- [2026-11-28 two group orbits extended](../work/structural/2026-11-28_two_group_orbits_extended.txt) · `2026-11-28_two_group_orbits_extended.txt` · experiment data or checker record
- [Two-prime cycle coverings and exact dyadic consequences](../work/structural/2026-11-28_two_prime_and_apices.md) · `2026-11-28_two_prime_and_apices.md`
- [2026-11-28 wheel check](../work/structural/2026-11-28_wheel_check.txt) · `2026-11-28_wheel_check.txt` · experiment data or checker record
- [2026-11-28 whitney family check](../work/structural/2026-11-28_whitney_family_check.txt) · `2026-11-28_whitney_family_check.txt` · experiment data or checker record
- [Two-spoke dyadic cycles for algebraically described matchings](../work/structural/2026-11-29_algebraic_two_rims.md) · `2026-11-29_algebraic_two_rims.md`
- [2026-11-29 cube three check](../work/structural/2026-11-29_cube_three_check.txt) · `2026-11-29_cube_three_check.txt` · experiment data or checker record
- [2026-11-29 hexagon repair check](../work/structural/2026-11-29_hexagon_repair_check.txt) · `2026-11-29_hexagon_repair_check.txt` · experiment data or checker record
- [2026-11-29 hexagon routing check](../work/structural/2026-11-29_hexagon_routing_check.txt) · `2026-11-29_hexagon_routing_check.txt` · experiment data or checker record
- [An even cycle avoiding any fixed set of odd primes](../work/structural/2026-11-29_many_prime_bicliques.md) · `2026-11-29_many_prime_bicliques.md`
- [Nilpotent local holonomy and its regular-cover hypothesis](../work/structural/2026-11-29_nilpotent_local_audit.md) · `2026-11-29_nilpotent_local_audit.md`
- [Arbitrary class-two sheet actions on the certified theta graphs](../work/structural/2026-11-29_nonregular_class2_audit.md) · `2026-11-29_nonregular_class2_audit.md`
- [Overlap in parity routes on cubic graphs](../work/structural/2026-11-29_overlap_junctions.md) · `2026-11-29_overlap_junctions.md`
- [2026-11-29 overlap results](../work/structural/2026-11-29_overlap_results.txt) · `2026-11-29_overlap_results.txt` · experiment data or checker record
- [Two cyclic rails and a matching](../work/structural/2026-11-29_periodic_two_rims.md) · `2026-11-29_periodic_two_rims.md`
- [A least cubic counterexample requires at least four bipartizing edges](../work/structural/2026-11-29_three_bipartizing_edges.md) · `2026-11-29_three_bipartizing_edges.md`
- [check00](../work/structural/biclique_colors/check00.txt) · `biclique_colors/check00.txt` · experiment data or checker record
- [check01](../work/structural/biclique_colors/check01.txt) · `biclique_colors/check01.txt` · experiment data or checker record
- [check02](../work/structural/biclique_colors/check02.txt) · `biclique_colors/check02.txt` · experiment data or checker record
- [check03](../work/structural/biclique_colors/check03.txt) · `biclique_colors/check03.txt` · experiment data or checker record
- [check04](../work/structural/biclique_colors/check04.txt) · `biclique_colors/check04.txt` · experiment data or checker record
- [check05](../work/structural/biclique_colors/check05.txt) · `biclique_colors/check05.txt` · experiment data or checker record
- [check06](../work/structural/biclique_colors/check06.txt) · `biclique_colors/check06.txt` · experiment data or checker record
- [check07](../work/structural/biclique_colors/check07.txt) · `biclique_colors/check07.txt` · experiment data or checker record
- [check08](../work/structural/biclique_colors/check08.txt) · `biclique_colors/check08.txt` · experiment data or checker record
- [check09](../work/structural/biclique_colors/check09.txt) · `biclique_colors/check09.txt` · experiment data or checker record
- [check10](../work/structural/biclique_colors/check10.txt) · `biclique_colors/check10.txt` · experiment data or checker record
- [check11](../work/structural/biclique_colors/check11.txt) · `biclique_colors/check11.txt` · experiment data or checker record
- [check13](../work/structural/biclique_colors/check13.txt) · `biclique_colors/check13.txt` · experiment data or checker record
- [check14](../work/structural/biclique_colors/check14.txt) · `biclique_colors/check14.txt` · experiment data or checker record
- [check15](../work/structural/biclique_colors/check15.txt) · `biclique_colors/check15.txt` · experiment data or checker record
- [check16](../work/structural/biclique_colors/check16.txt) · `biclique_colors/check16.txt` · experiment data or checker record
- [check17](../work/structural/biclique_colors/check17.txt) · `biclique_colors/check17.txt` · experiment data or checker record
- [check18](../work/structural/biclique_colors/check18.txt) · `biclique_colors/check18.txt` · experiment data or checker record
- [Color10](../work/structural/biclique_colors/Color10.txt) · `biclique_colors/Color10.txt` · experiment data or checker record
- [two rim cegar first](../work/structural/two_rim_cegar_first.txt) · `two_rim_cegar_first.txt` · experiment data or checker record

### parity

- [Every finite regular abelian cover of Exoo's 78-vertex graph has a simple dyadic cycle](../work/parity/AbelianG78.txt) · `AbelianG78.txt`
- [Erdős 64. All finite locally abelian covers of a network of fifteen-vertex poles.](../work/parity/AbelianH15.txt) · `AbelianH15.txt`
- [Arbitrary H7A networks and their finite abelian covers](../work/parity/AllH7Networks.txt) · `AllH7Networks.txt`
- [All mixed H7A/H15 networks over arbitrary finite simple cubic quotients](../work/parity/AllMixedNetworks.txt) · `AllMixedNetworks.txt`
- [Finite 2-group orbit quotients with two cycles](../work/parity/BicyclicOrbitQuotients.txt) · `BicyclicOrbitQuotients.txt`
- [A doubled kernel in every bipartite graph of minimum degree at least three](../work/parity/BipartitePolynomialDescent.txt) · `BipartitePolynomialDescent.txt`
- [Regular nilpotence-class-two covers of all mixed large-pole networks](../work/parity/ClassTwoNetworks.txt) · `ClassTwoNetworks.txt`
- [Feedback vertex sets and exact dyadic cycles, 2026-11-29](../work/parity/FeedbackVertexSets.txt) · `FeedbackVertexSets.txt`
- [g450 l4 checked](../work/parity/g450_l4_checked.txt) · `g450_l4_checked.txt` · experiment data or checker record
- [g78 l2 checked](../work/parity/g78_l2_checked.txt) · `g78_l2_checked.txt` · experiment data or checker record
- [Three sheets over the 78-vertex Exoo graph](../work/parity/G78Threefold.txt) · `G78Threefold.txt`
- [Grid Repair check](../work/parity/GridRepair_check.txt) · `GridRepair_check.txt` · experiment data or checker record
- [Grid Repair host check](../work/parity/GridRepair_host_check.txt) · `GridRepair_host_check.txt` · experiment data or checker record
- [Abelian voltage rigidity for the H15 graph](../work/parity/h15_kernel/README.md) · `h15_kernel/README.md`
- [replay](../work/parity/h15_kernel/replay.txt) · `h15_kernel/replay.txt` · experiment data or checker record
- [ungrounded replay](../work/parity/h15_kernel/ungrounded_replay.txt) · `h15_kernel/ungrounded_replay.txt` · experiment data or checker record
- [replay](../work/parity/h7_kernel/replay.txt) · `h7_kernel/replay.txt` · experiment data or checker record
- [Fixed-point-free involutions in a smallest unrestricted counterexample](../work/parity/InvolutionReduction.txt) · `InvolutionReduction.txt`
- [Regular abelian covers of mixed seven- and fifteen-vertex networks](../work/parity/MixedAbelianNetworks.txt) · `MixedAbelianNetworks.txt`
- [Mixed Triangle Arithmetic check](../work/parity/MixedTriangleArithmetic_check.txt) · `MixedTriangleArithmetic_check.txt` · experiment data or checker record
- [A dyadic-multiple lemma for finite nilpotent covers, and all mixed networks](../work/parity/NilpotentNetworks.txt) · `NilpotentNetworks.txt`
- [Odd polygon selectors, colorable low-degree components and reductions](../work/parity/OddPolygonSelectors.txt) · `OddPolygonSelectors.txt`
- [One odd-cycle apex, one high vertex: a boundary transfer reduction](../work/parity/OneApexTransfer.txt) · `OneApexTransfer.txt`
- [No finite abelian p-group cover of Exoo's 78-vertex graph is a counterexample](../work/parity/PrimePowerCovers.txt) · `PrimePowerCovers.txt`
- [The triangle-pentagon quotient of a cubic graph](../work/parity/ShortCycleQuotient.txt) · `ShortCycleQuotient.txt`
- [Small covers of a ring of six seven-vertex poles](../work/parity/SixPoleRing.txt) · `SixPoleRing.txt`
- [Small Gap Arithmetic check](../work/parity/SmallGapArithmetic_check.txt) · `SmallGapArithmetic_check.txt` · experiment data or checker record
- [Optimizing deficient vertices without changing a single cycle length](../work/parity/WhitneyDefects.txt) · `WhitneyDefects.txt`

### constructions

- [Dyadic cycles in alternating networks of pentagons and bare vertices](../work/constructions/alternating_pentagons.md) · `alternating_pentagons.md`
- [Fixed edge deficit and feedback in dyadic-free graphs](../work/constructions/apex_fixed_deficit_structural.txt) · `apex_fixed_deficit_structural.txt`
- [Eligible length-two-path packing in forests](../work/constructions/apex_forest_packing_hand.txt) · `apex_forest_packing_hand.txt`
- [The proof uses Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.](../work/constructions/b7_abelian_kernel/README.txt) · `b7_abelian_kernel/README.txt`
- [replay](../work/constructions/b7_abelian_kernel/replay.txt) · `b7_abelian_kernel/replay.txt` · experiment data or checker record
- [Class-two theta words and integer exterior-coordinate certificates](../work/constructions/class2_kernel_readme.txt) · `class2_kernel_readme.txt`
- [A common-power obstruction for bounded cubic vertex replacements](../work/constructions/four_pole_barrier.md) · `four_pole_barrier.md`
- [Short quotient rings in an abelian cover of an H7A network](../work/constructions/h7_local_rings.md) · `h7_local_rings.md`
- [The short-ring reductions for mixed H7A/H15 networks](../work/constructions/mixed_local_rings.md) · `mixed_local_rings.md`
- [Two exceptional Gallai components in the odd-polygon selector theorem](../work/constructions/mixed_selector_two_exceptional.txt) · `mixed_selector_two_exceptional.txt`
- [H7B joins the H7A/H15 finite nilpotent cover theorem](../work/constructions/MixedB7Nilpotent.txt) · `MixedB7Nilpotent.txt`
- [Audit of the bridge and two-primary reductions](../work/constructions/odd_winding_bridges_audit.md) · `odd_winding_bridges_audit.md`
- [Odd-order winding separation](../work/constructions/odd_winding_geometry.md) · `odd_winding_geometry.md`
- [Two circuits joined by a path in a voltage cover](../work/constructions/voltage_barbell.md) · `voltage_barbell.md`

### descent_stage2

- [Independent review of the marked K4 maximum cuts](../work/descent_stage2/barrier_review.md) · `barrier_review.md`
- [Erdős #64 · Weighted descent checkpoint](../work/descent_stage2/CHECKPOINT.md) · `CHECKPOINT.md`
- [Maximum-cut crossing kernel audit](../work/descent_stage2/cross_audit/Review.md) · `cross_audit/Review.md`
- [Arbitrary-cut descent for a second kernel](../work/descent_stage2/cut_audit/Audit.txt) · `cut_audit/Audit.txt`
- [Two results retained from the reviewed archive](../work/descent_stage2/PRESERVED_RESULTS.md) · `PRESERVED_RESULTS.md`
- [Exact routes after the reviewed checkpoint](../work/descent_stage2/PROOFS.md) · `PROOFS.md`
- [Reproducing this stage](../work/descent_stage2/REPLAY.md) · `REPLAY.md`

### physical_dichotomy

- [A least-order test for exact doubling in the crossing graph](../work/physical_dichotomy/BranchCompression.md) · `BranchCompression.md`
- [Two maximum cuts can have shortest eligible cycles of lengths 8 and any prescribed power of two](../work/physical_dichotomy/ExactCutHorizon.md) · `ExactCutHorizon.md`
- [Erdős 64 · Physical cycles in a maximum cut](../work/physical_dichotomy/HANDOFF.md) · `HANDOFF.md`
- [Rerouting two simple paths without fixing their pairing](../work/physical_dichotomy/LinkageExchange.md) · `LinkageExchange.md`
- [Forced heavy links, physical pentagons and finite horizons](../work/physical_dichotomy/PhysicalObstructions.md) · `PhysicalObstructions.md`
- [Replaying the physical-cycle checkpoint](../work/physical_dichotomy/REPLAY.md) · `REPLAY.md`
- [Matching capacity with a fixed monochromatic edge](../work/physical_dichotomy/review/AnchorCapacity.md) · `review/AnchorCapacity.md`
- [Prescribed even cycle in a maximum cut](../work/physical_dichotomy/review/CycleExchange.md) · `review/CycleExchange.md`
- [Dihedral dumbbell and hard-substrate cover audit](../work/physical_dichotomy/review/DihedralCover.md) · `review/DihedralCover.md`
- [Consecutive weight-three links](../work/physical_dichotomy/review/HeavyLinks.md) · `review/HeavyLinks.md`
- [A crossing dyadic on a connector indexed by group translations](../work/physical_dichotomy/review/IndexConnector.md) · `review/IndexConnector.md`
- [GCD of the crossing-cycle lengths](../work/physical_dichotomy/review/KernelCycleGCD.md) · `review/KernelCycleGCD.md`
- [Matching-capacity audit for the mixed minimal atom](../work/physical_dichotomy/review/MixedAtom.md) · `review/MixedAtom.md`
- [Extending a finite patch to a cubic maximum cut](../work/physical_dichotomy/review/PatchExtension.md) · `review/PatchExtension.md`
- [Components formed by pentagons](../work/physical_dichotomy/review/PentagonComponents.md) · `review/PentagonComponents.md`
- [Independent replay of the local prism exclusions](../work/physical_dichotomy/review/StripEliminations.md) · `review/StripEliminations.md`

### physical_followon

- [Where a pair of matching edges can contribute to the dichotomy](../work/physical_followon/BoundaryAndBridgeReduction.md) · `BoundaryAndBridgeReduction.md`
- [Joining mates on a ring of optimal caps](../work/physical_followon/BridgeRingCapAudit.md) · `BridgeRingCapAudit.md`
- [Fano patch assembly and the bridge-tree reduction](../work/physical_followon/FanoAssemblyBridgeAudit.md) · `FanoAssemblyBridgeAudit.md`
- [Six single-link closures of the two-point-deleted Fano patch](../work/physical_followon/FanoCapSeedAudit.md) · `FanoCapSeedAudit.md`
- [Simple dyadic cycles through punctured Heawood patches](../work/physical_followon/FanoFactor.md) · `FanoFactor.md`
- [Signed exclusions for the Heawood graph minus two points](../work/physical_followon/FanoFringeAudit.md) · `FanoFringeAudit.md`
- [Fixed-cut verification for the Heawood kernel and its two punctures](../work/physical_followon/HeawoodMatchingAudit.md) · `HeawoodMatchingAudit.md`
- [Three triangle neighbors and the induced pseudoforest](../work/physical_followon/HexStarAudit.md) · `HexStarAudit.md`
- [A kernel K₂,₃ forces two unit exits](../work/physical_followon/K23Exits.md) · `K23Exits.md`
- [A multiple of four in every bipartite subdivision of a minimum-degree-three kernel](../work/physical_followon/K4Residues.md) · `K4Residues.md`
- [Distances to the remaining kernel configurations](../work/physical_followon/LocationOfObstructions.md) · `LocationOfObstructions.md`
- [Mixed stars and square-rich kernels](../work/physical_followon/MixedStarsAndSquaresAudit.md) · `MixedStarsAndSquaresAudit.md`
- [Reproducing the tight-block and physical-cycle supplement](../work/physical_followon/REPLAY.md) · `REPLAY.md`
- [Erdős 64 · Tight crossing cycles and exact transfers](../work/physical_followon/RESEARCH_HANDOFF.md) · `RESEARCH_HANDOFF.md`
- [A global hard cut with arbitrarily many jointly unusable matching edges](../work/physical_followon/SelectingTheMatchingPair.md) · `SelectingTheMatchingPair.md`
- [Separated weight-three pairs on a kernel cycle](../work/physical_followon/SeparatedHeavyPairs.md) · `SeparatedHeavyPairs.md`
- [Extending prescribed crossing and monochromatic incidences](../work/physical_followon/SignedPortAudit.md) · `SignedPortAudit.md`
- [Minimum cuts on cubic assemblies of three-terminal pieces](../work/physical_followon/ThreePoleOrientationAudit.md) · `ThreePoleOrientationAudit.md`
- [Incidences between kernel triangles in a fixed cubic maximum cut](../work/physical_followon/TriangleJoins.md) · `TriangleJoins.md`
- [Uniform lifting around disjoint triangle rings](../work/physical_followon/UniformTriangleLiftAudit.md) · `UniformTriangleLiftAudit.md`
- [A dyadic winding theorem without a degree upper bound or a cut](../work/physical_followon/UnrestrictedCapRings.md) · `UnrestrictedCapRings.md`

### terminal_spectra

- [Independent replay of the abelian Heawood-cover certificate](../work/terminal_spectra/AbelianHeawoodAudit.md) · `AbelianHeawoodAudit.md`
- [Cubic completion with no dyadic cycle traversing a chain](../work/terminal_spectra/AbsoluteChainIsolation.md) · `AbsoluteChainIsolation.md`
- [Four-terminal path lengths on the archived crossing graph](../work/terminal_spectra/AffinePairAudit.md) · `AffinePairAudit.md`
- [A forced monochromatic edge with unbounded rooted dyadic cost](../work/terminal_spectra/AllOptimaRootAudit.md) · `AllOptimaRootAudit.md`
- [Bilinear selectors on cyclic lifts of the 56-vertex incidence graph](../work/terminal_spectra/CyclicCoherenceAudit.md) · `CyclicCoherenceAudit.md`
- [The balanced six-deficiency shore, and the bridge to covers](../work/terminal_spectra/DescentAndCovers.md) · `DescentAndCovers.md`
- [A cyclic family realizing the seven-label obstruction in a maximum-cut shore](../work/terminal_spectra/FanoPaletteAudit.md) · `FanoPaletteAudit.md`
- [A 2-connected crossing-hard cut with a forced root in every optimum](../work/terminal_spectra/ForcedRootChainAudit.md) · `ForcedRootChainAudit.md`
- [Completing any paired subcubic core and preserving a two-edge seam](../work/terminal_spectra/GeneralChainCompletion.md) · `GeneralChainCompletion.md`
- [Every optimum on a cyclic assembly of the 40-vertex caps](../work/terminal_spectra/HardRingAudit.md) · `HardRingAudit.md`
- [A three-circuit identity proves survival after three vertex deletions](../work/terminal_spectra/PuncturedHeawoodAudit.md) · `PuncturedHeawoodAudit.md`
- [Three deletions in regular nilpotent covers of the Heawood graph](../work/terminal_spectra/PuncturedNilpotentAudit.md) · `PuncturedNilpotentAudit.md`
- [Reproducing this supplement](../work/terminal_spectra/REPLAY.md) · `REPLAY.md`
- [Erdős 64 research checkpoint, 1 December 2026](../work/terminal_spectra/RESEARCH_HANDOFF.md) · `RESEARCH_HANDOFF.md`
- [Using one internal mate and the boundary mate](../work/terminal_spectra/SeamPathSums.md) · `SeamPathSums.md`
- [Exact rooted repairs through an odd chain of equal-terminal caps](../work/terminal_spectra/SeamTransferAudit.md) · `SeamTransferAudit.md`
- [Two-terminal shores in a globally least counterexample](../work/terminal_spectra/ShoreDescent.md) · `ShoreDescent.md`
- [The six-terminal subcubic obstruction](../work/terminal_spectra/SixPortBarrierAudit.md) · `SixPortBarrierAudit.md`
- [A two-connected six-port test that separates simultaneous routing from exact length](../work/terminal_spectra/SixPortCountermodel.md) · `SixPortCountermodel.md`
- [Terminal path lengths and disjoint linkages in the (3,3) shore](../work/terminal_spectra/SixPortPathAudit.md) · `SixPortPathAudit.md`
- [Exterior trees at forty-vertex patches](../work/terminal_spectra/T40ExteriorPacking.md) · `T40ExteriorPacking.md`
- [Forty vertices are necessary for the local replacement](../work/terminal_spectra/T40MinimumEmulator.md) · `T40MinimumEmulator.md`
- [Port cycles and crossing edges leaving copies of the archived crossing graph](../work/terminal_spectra/T40PortCycleAudit.md) · `T40PortCycleAudit.md`
- [A crossing dyadic in every optimal patch-preserving cut of a rim assembly](../work/terminal_spectra/T40RimAssembly.md) · `T40RimAssembly.md`
- [A spanning crossing factor of three-arm theta graphs](../work/terminal_spectra/ThetaFactorAudit.md) · `ThetaFactorAudit.md`
- [Reversals on a prescribed cycle in a triangle expansion](../work/terminal_spectra/TriangleOrientability.md) · `TriangleOrientability.md`
- [A cubic extension concentrating short-mate dyadic cycles](../work/terminal_spectra/UniversalCubicExtension.md) · `UniversalCubicExtension.md`

### reviewer

- [Cubic graphs without a balanced dyadic subdivision of K4](../work/reviewer/balanced_obstructions.md) · `balanced_obstructions.md`
- [Balanced bipartite order bounds and parity under trimming](../work/reviewer/balanced_parity_bounds.md) · `balanced_parity_bounds.md`
- [Reproduce the order-81 bipartite computation](../work/reviewer/balanced_reproduce.md) · `balanced_reproduce.md`
- [Bipartite descent for Erdős problem 64](../work/reviewer/bipartite_kernel/README.md) · `bipartite_kernel/README.md`
- [Locally maximal cactus orbit layers](../work/reviewer/cactus_notes.md) · `cactus_notes.md`
- [Winding between active poles and around a quotient triangle](../work/reviewer/class2_winding_audit.md) · `class2_winding_audit.md`
- [Cubic graphs whose dyadic cycles can all be directed](../work/reviewer/directed_prism_blocks.md) · `directed_prism_blocks.md`
- [Markings of the order-1332 affine bases](../work/reviewer/f6_affine37.md) · `f6_affine37.md`
- [Finite power-of-two avoidance by marked cubic vertex replacements](../work/reviewer/f6_bounds.md) · `f6_bounds.md`
- [Independent review of Erdős 64](../work/reviewer/findings.md) · `findings.md`
- [Five-site bags with triple adhesions](../work/reviewer/five_bag_audit.md) · `five_bag_audit.md`
- [Odd Frobenius groups and weighted dumbbells](../work/reviewer/frobenius_weighted.md) · `frobenius_weighted.md`
- [Exterior of a three-edge subdivision of a complete bipartite graph](../work/reviewer/grid_expansion.md) · `grid_expansion.md`
- [Bridge ends in abelian covers of all-H7A networks](../work/reviewer/h7_bridge_ends.md) · `h7_bridge_ends.md`
- [Independent-set reductions in a smallest unrestricted counterexample](../work/reviewer/independent_expansion_audit.md) · `independent_expansion_audit.md`
- [Edge density in a least counterexample](../work/reviewer/least_density.md) · `least_density.md`
- [Low-degree interfaces in unrestricted graphs](../work/reviewer/mixed_poles.md) · `mixed_poles.md`
- [Odd divisors among the lengths divisible by four](../work/reviewer/mod4_odd_obstructions.md) · `mod4_odd_obstructions.md`
- [The gcd of even cycle lengths](../work/reviewer/modular_audit.md) · `modular_audit.md`
- [Nilpotent dumbbells and separation of active poles](../work/reviewer/nilpotent_dumbbells.md) · `nilpotent_dumbbells.md`
- [Independent audit of two-group orbit arguments](../work/reviewer/orbit_audit.md) · `orbit_audit.md`
- [Phase anchoring on branched two-group orbit plateaus](../work/reviewer/orbit_junction.md) · `orbit_junction.md`
- [Independent two-neighbor growth in dyadic-free graphs](../work/reviewer/seed_closure.md) · `seed_closure.md`
- [Inverse Hamming bounds and nearly disjoint mates](../work/reviewer/signed_mates.md) · `signed_mates.md`
- [The tree of two-edge cuts in a minimum syndrome support](../work/reviewer/syndrome_chain_audit.md) · `syndrome_chain_audit.md`
- [Three-port comparison and interval lifting in cubic networks](../work/reviewer/three_pole_networks.md) · `three_pole_networks.md`
- [Two disjoint through paths cannot have rigid total length](../work/reviewer/through_pair_rigidity_audit.md) · `through_pair_rigidity_audit.md`
- [Triangle expansion, short ears, and the role of pentagons](../work/reviewer/triangle_audit.md) · `triangle_audit.md`
- [Two prescribed edges and the bridge cases of the four-port decoder](../work/reviewer/two_marked_bridge_chain.md) · `two_marked_bridge_chain.md`

## Lean declaration inventory

The [complete TSV](LEAN_DECLARATIONS.tsv) has a row for each explicitly written declaration, with relative source path, line, declaration kind, name as written and explicit visibility. File and line distinguish local and repeated names. Generated certificate clauses are included. Constructor and projection names synthesized by Lean, as well as tactic-local definitions, are outside this source index. An empty count identifies a file with no matched declaration. Literal proof placeholders are flagged where found. Their absence alone does not establish successful compilation.

### outputs · Lean

- [BipartiteDescent.lean](../outputs/BipartiteDescent.lean) · 1 abbrev, 14 def, 2 structure, 52 theorem
- [EarArithmetic.lean](../outputs/EarArithmetic.lean) · 4 theorem
- [Erdos64_FourStepRoutes.lean](../outputs/Erdos64_FourStepRoutes.lean) · 1 theorem
- [Erdos64_PortBudget.lean](../outputs/Erdos64_PortBudget.lean) · 4 theorem
- [Erdos64_TriangleTransfer.lean](../outputs/Erdos64_TriangleTransfer.lean) · 3 theorem
- [GridRepair.lean](../outputs/GridRepair.lean) · 1 abbrev, 45 def, 1 instance, 43 theorem
- [HeptagonCycles.lean](../outputs/HeptagonCycles.lean) · 19 def, 3 instance, 2 structure, 24 theorem
- [MixedTriangleArithmetic.lean](../outputs/MixedTriangleArithmetic.lean) · 4 def, 7 theorem
- [ParityDescent.lean](../outputs/ParityDescent.lean) · 9 def, 1 structure, 26 theorem
- [PolygonLifts.lean](../outputs/PolygonLifts.lean) · 2 def, 1 inductive, 10 theorem

### work · Lean

- [HeptagonCyclesAudit.lean](../work/HeptagonCyclesAudit.lean) · 19 def, 3 instance, 2 structure, 24 theorem
- [HeptagonFan.lean](../work/HeptagonFan.lean) · 12 def, 1 instance, 1 structure, 10 theorem
- [HeptagonSix.lean](../work/HeptagonSix.lean) · 3 def, 6 theorem
- [HeptagonWalk.lean](../work/HeptagonWalk.lean) · 4 def, 2 instance, 4 theorem
- [PolygonLiftsAudit.lean](../work/PolygonLiftsAudit.lean) · 2 def, 1 inductive, 10 theorem
- [PolygonNegative.lean](../work/PolygonNegative.lean) · 2 def, 3 theorem
- [PolygonPositive.lean](../work/PolygonPositive.lean) · 2 def, 1 inductive, 6 theorem
- [SevenCycleLift.lean](../work/SevenCycleLift.lean) · 5 def, 4 instance, 10 theorem
- [WalkAdapter.lean](../work/WalkAdapter.lean) · 1 structure, 4 theorem

### shore_push · Lean

- [FourDistanceForest.lean](../work/shore_push/FourDistanceForest.lean) · 1 abbrev, 14 def, 1 structure, 5 theorem
- [HexagonTurnSchedule.lean](../work/shore_push/HexagonTurnSchedule.lean) · 4 theorem
- [HexThetaImage.lean](../work/shore_push/HexThetaImage.lean) · 2 abbrev, 3 def, 1 inductive, 2 structure, 35 theorem
- [OrdinaryHall.lean](../work/shore_push/OrdinaryHall.lean) · 1 theorem
- [PeripheralMateStep.lean](../work/shore_push/PeripheralMateStep.lean) · 2 theorem
- [PolygonBlockWinding.lean](../work/shore_push/PolygonBlockWinding.lean) · 2 def, 1 structure, 2 theorem
- [RootedMidpoint.lean](../work/shore_push/RootedMidpoint.lean) · 7 theorem
- [RootedSynchronization.lean](../work/shore_push/RootedSynchronization.lean) · 1 def, 6 theorem
- [RootedTwoJoin.lean](../work/shore_push/RootedTwoJoin.lean) · 4 theorem
- [SingletonPort.lean](../work/shore_push/SingletonPort.lean) · 4 def, 1 structure, 3 theorem

### structural · Lean

- [2026-11-28_AffineMatch.lean](../work/structural/2026-11-28_AffineMatch.lean) · 9 def, 1 structure, 5 theorem
- [2026-11-28_ClassTwoCycles.lean](../work/structural/2026-11-28_ClassTwoCycles.lean) · 11 def, 1 instance, 1 structure, 5 theorem
- [2026-11-28_ClassTwoGraph.lean](../work/structural/2026-11-28_ClassTwoGraph.lean) · 20 def, 4 instance, 2 structure, 26 theorem
- [2026-11-28_ConjugateWords.lean](../work/structural/2026-11-28_ConjugateWords.lean) · 11 def, 1 instance, 1 structure, 4 theorem
- [2026-11-28_CubicDensity.lean](../work/structural/2026-11-28_CubicDensity.lean) · 6 theorem
- [2026-11-28_EarContacts.lean](../work/structural/2026-11-28_EarContacts.lean) · 8 def, 1 inductive, 1 structure, 3 theorem
- [2026-11-28_EvenCliqueSix.lean](../work/structural/2026-11-28_EvenCliqueSix.lean) · 12 def, 1 structure, 2 theorem
- [2026-11-28_ExpansionArithmetic.lean](../work/structural/2026-11-28_ExpansionArithmetic.lean) · 5 theorem
- [2026-11-28_MixedDiameter.lean](../work/structural/2026-11-28_MixedDiameter.lean) · 4 def, 5 theorem
- [2026-11-28_MixedLargeGap.lean](../work/structural/2026-11-28_MixedLargeGap.lean) · 2 theorem
- [2026-11-28_MixedSmallGap.lean](../work/structural/2026-11-28_MixedSmallGap.lean) · 4 def, 5 theorem
- [2026-11-28_OrbitCycle.lean](../work/structural/2026-11-28_OrbitCycle.lean) · 3 theorem
- [2026-11-28_OrbitProfile.lean](../work/structural/2026-11-28_OrbitProfile.lean) · 7 def, 1 inductive, 20 theorem
- [2026-11-28_OrbitRingPhase.lean](../work/structural/2026-11-28_OrbitRingPhase.lean) · 22 def, 2 structure, 4 theorem
- [2026-11-28_pinned_replay/EarContacts.lean](../work/structural/2026-11-28_pinned_replay/EarContacts.lean) · 8 def, 1 inductive, 1 structure, 3 theorem
- [2026-11-28_pinned_replay/ExpansionArithmetic.lean](../work/structural/2026-11-28_pinned_replay/ExpansionArithmetic.lean) · 5 theorem
- [2026-11-28_pinned_replay/HeptagonFan.lean](../work/structural/2026-11-28_pinned_replay/HeptagonFan.lean) · 12 def, 1 instance, 1 structure, 10 theorem
- [2026-11-28_pinned_replay/HeptagonSix.lean](../work/structural/2026-11-28_pinned_replay/HeptagonSix.lean) · 3 def, 6 theorem
- [2026-11-28_pinned_replay/HeptagonWalk.lean](../work/structural/2026-11-28_pinned_replay/HeptagonWalk.lean) · 4 def, 2 instance, 4 theorem
- [2026-11-28_ThreeRows.lean](../work/structural/2026-11-28_ThreeRows.lean) · 6 def, 1 structure, 1 theorem
- [2026-11-28_ThreeSpokeBiclique.lean](../work/structural/2026-11-28_ThreeSpokeBiclique.lean) · 3 def, 1 theorem
- [2026-11-28_WheelModSix.lean](../work/structural/2026-11-28_WheelModSix.lean) · 3 def, 3 theorem
- [2026-11-29_RingOverlap.lean](../work/structural/2026-11-29_RingOverlap.lean) · 7 def, 3 theorem
- [biclique_colors/Color10.lean](../work/structural/biclique_colors/Color10.lean) · 113 def, 3 theorem
- [biclique_colors/Direct12S000.lean](../work/structural/biclique_colors/Direct12S000.lean) · 180 theorem
- [biclique_colors/DirectStep.lean](../work/structural/biclique_colors/DirectStep.lean) · 1 theorem
- [biclique_colors/Packed00Roots.lean](../work/structural/biclique_colors/Packed00Roots.lean) · 4 def
- [biclique_colors/Packed00S000.lean](../work/structural/biclique_colors/Packed00S000.lean) · 102 theorem
- [biclique_colors/Packed12Roots.lean](../work/structural/biclique_colors/Packed12Roots.lean) · 176 def
- [biclique_colors/Packed12S000.lean](../work/structural/biclique_colors/Packed12S000.lean) · 180 theorem
- [biclique_colors/Packed12S001.lean](../work/structural/biclique_colors/Packed12S001.lean) · 180 theorem
- [biclique_colors/Packed12S002.lean](../work/structural/biclique_colors/Packed12S002.lean) · 180 theorem
- [biclique_colors/Packed12S003.lean](../work/structural/biclique_colors/Packed12S003.lean) · 180 theorem
- [biclique_colors/Packed12S004.lean](../work/structural/biclique_colors/Packed12S004.lean) · 180 theorem
- [biclique_colors/Packed12S005.lean](../work/structural/biclique_colors/Packed12S005.lean) · 180 theorem
- [biclique_colors/Packed12S006.lean](../work/structural/biclique_colors/Packed12S006.lean) · 180 theorem
- [biclique_colors/Packed12S007.lean](../work/structural/biclique_colors/Packed12S007.lean) · 180 theorem
- [biclique_colors/Packed12S008.lean](../work/structural/biclique_colors/Packed12S008.lean) · 180 theorem
- [biclique_colors/Packed12S009.lean](../work/structural/biclique_colors/Packed12S009.lean) · 180 theorem
- [biclique_colors/Packed12S010.lean](../work/structural/biclique_colors/Packed12S010.lean) · 180 theorem
- [biclique_colors/Packed12S011.lean](../work/structural/biclique_colors/Packed12S011.lean) · 180 theorem
- [biclique_colors/Packed12S012.lean](../work/structural/biclique_colors/Packed12S012.lean) · 180 theorem
- [biclique_colors/Packed12S013.lean](../work/structural/biclique_colors/Packed12S013.lean) · 180 theorem
- [biclique_colors/Packed12S014.lean](../work/structural/biclique_colors/Packed12S014.lean) · 180 theorem
- [biclique_colors/Packed12S015.lean](../work/structural/biclique_colors/Packed12S015.lean) · 180 theorem
- [biclique_colors/Packed12S016.lean](../work/structural/biclique_colors/Packed12S016.lean) · 180 theorem
- [biclique_colors/Packed12S017.lean](../work/structural/biclique_colors/Packed12S017.lean) · 180 theorem
- [biclique_colors/Packed12S018.lean](../work/structural/biclique_colors/Packed12S018.lean) · 180 theorem
- [biclique_colors/Packed12S019.lean](../work/structural/biclique_colors/Packed12S019.lean) · 180 theorem
- [biclique_colors/Packed12S020.lean](../work/structural/biclique_colors/Packed12S020.lean) · 180 theorem
- [biclique_colors/Packed12S021.lean](../work/structural/biclique_colors/Packed12S021.lean) · 180 theorem
- [biclique_colors/Packed12S022.lean](../work/structural/biclique_colors/Packed12S022.lean) · 180 theorem
- [biclique_colors/Packed12S023.lean](../work/structural/biclique_colors/Packed12S023.lean) · 180 theorem
- [biclique_colors/Packed12S024.lean](../work/structural/biclique_colors/Packed12S024.lean) · 180 theorem
- [biclique_colors/Packed12S025.lean](../work/structural/biclique_colors/Packed12S025.lean) · 180 theorem
- [biclique_colors/Packed12S026.lean](../work/structural/biclique_colors/Packed12S026.lean) · 180 theorem
- [biclique_colors/Packed12S027.lean](../work/structural/biclique_colors/Packed12S027.lean) · 158 theorem
- [biclique_colors/PackedUnit.lean](../work/structural/biclique_colors/PackedUnit.lean) · 2 abbrev, 4 def, 1 structure, 6 theorem
- [biclique_colors/Resolution.lean](../work/structural/biclique_colors/Resolution.lean) · 3 abbrev, 4 def, 1 structure, 3 theorem
- [biclique_colors/Resolve00.lean](../work/structural/biclique_colors/Resolve00.lean) · 2 def, 2 theorem
- [biclique_colors/RupCase00.lean](../work/structural/biclique_colors/RupCase00.lean) · 215 def, 215 theorem
- [biclique_colors/RupCase01.lean](../work/structural/biclique_colors/RupCase01.lean) · 215 def, 215 theorem
- [biclique_colors/RupCase02.lean](../work/structural/biclique_colors/RupCase02.lean) · 245 def, 245 theorem
- [biclique_colors/RupCase03.lean](../work/structural/biclique_colors/RupCase03.lean) · 250 def, 250 theorem
- [biclique_colors/RupCase04.lean](../work/structural/biclique_colors/RupCase04.lean) · 282 def, 282 theorem
- [biclique_colors/RupCase05.lean](../work/structural/biclique_colors/RupCase05.lean) · 411 def, 411 theorem
- [biclique_colors/RupCase06.lean](../work/structural/biclique_colors/RupCase06.lean) · 262 def, 262 theorem
- [biclique_colors/RupCase07.lean](../work/structural/biclique_colors/RupCase07.lean) · 285 def, 285 theorem
- [biclique_colors/RupCase08.lean](../work/structural/biclique_colors/RupCase08.lean) · 261 def, 261 theorem
- [biclique_colors/RupCase09.lean](../work/structural/biclique_colors/RupCase09.lean) · 1,578 def, 1,578 theorem
- [biclique_colors/RupCase10.lean](../work/structural/biclique_colors/RupCase10.lean) · 404 def, 404 theorem
- [biclique_colors/RupCase11.lean](../work/structural/biclique_colors/RupCase11.lean) · 1,009 def, 1,009 theorem
- [biclique_colors/RupCase12.lean](../work/structural/biclique_colors/RupCase12.lean) · 13,393 def, 13,393 theorem
- [biclique_colors/RupCase13.lean](../work/structural/biclique_colors/RupCase13.lean) · 733 def, 733 theorem
- [biclique_colors/RupCase14.lean](../work/structural/biclique_colors/RupCase14.lean) · 200 def, 200 theorem
- [biclique_colors/RupCase15.lean](../work/structural/biclique_colors/RupCase15.lean) · 497 def, 497 theorem
- [biclique_colors/RupCase16.lean](../work/structural/biclique_colors/RupCase16.lean) · 743 def, 743 theorem
- [biclique_colors/RupCase17.lean](../work/structural/biclique_colors/RupCase17.lean) · 2,311 def, 2,311 theorem
- [biclique_colors/RupCase18.lean](../work/structural/biclique_colors/RupCase18.lean) · 970 def, 970 theorem
- [biclique_colors/UnitProof.lean](../work/structural/biclique_colors/UnitProof.lean) · 1 abbrev, 2 def, 4 theorem

### parity · Lean

- [AbelianG78Checks.lean](../work/parity/AbelianG78Checks.lean) · 1 abbrev, 18 def, 1 structure, 4 theorem
- [AbelianVoltageWalk.lean](../work/parity/AbelianVoltageWalk.lean) · 2 abbrev, 9 def, 1 instance, 5 theorem
- [BipartiteWrapper.lean](../work/parity/BipartiteWrapper.lean) · 2 theorem
- [BridgeDouble.lean](../work/parity/BridgeDouble.lean) · 4 def, 2 theorem
- [CheckedParity.lean](../work/parity/CheckedParity.lean) · 9 def, 1 structure, 26 theorem
- [Combined.lean](../work/parity/Combined.lean) · 9 def, 1 structure, 26 theorem
- [DoubleCycle.lean](../work/parity/DoubleCycle.lean) · 1 def, 1 structure, 7 theorem
- [EarArithmetic.lean](../work/parity/EarArithmetic.lean) · 4 theorem
- [FinishDescent.lean](../work/parity/FinishDescent.lean) · 1 def, 5 theorem
- [GridRepair.lean](../work/parity/GridRepair.lean) · 1 abbrev, 45 def, 1 instance, 43 theorem
- [h15_kernel/AbelianVoltageWalk.lean](../work/parity/h15_kernel/AbelianVoltageWalk.lean) · 2 abbrev, 9 def, 1 instance, 5 theorem
- [h15_kernel/H15Data.lean](../work/parity/h15_kernel/H15Data.lean) · 588 def, 1 theorem
- [h15_kernel/H15FactorMethods.lean](../work/parity/h15_kernel/H15FactorMethods.lean) · 6 def, 1 instance, 1 theorem
- [h15_kernel/H15Gauge.lean](../work/parity/h15_kernel/H15Gauge.lean) · 3 def, 4 theorem
- [h15_kernel/H15Matrices00.lean](../work/parity/h15_kernel/H15Matrices00.lean) · 95 theorem
- [h15_kernel/H15Matrices01.lean](../work/parity/h15_kernel/H15Matrices01.lean) · 58 theorem
- [h15_kernel/H15Matrices02.lean](../work/parity/h15_kernel/H15Matrices02.lean) · 63 theorem
- [h15_kernel/H15Matrices03.lean](../work/parity/h15_kernel/H15Matrices03.lean) · 81 theorem
- [h15_kernel/H15Matrices04.lean](../work/parity/h15_kernel/H15Matrices04.lean) · 66 theorem
- [h15_kernel/H15Matrices05.lean](../work/parity/h15_kernel/H15Matrices05.lean) · 58 theorem
- [h15_kernel/H15Matrices06.lean](../work/parity/h15_kernel/H15Matrices06.lean) · 57 theorem
- [h15_kernel/H15Matrices07.lean](../work/parity/h15_kernel/H15Matrices07.lean) · 77 theorem
- [h15_kernel/H15Matrices08.lean](../work/parity/h15_kernel/H15Matrices08.lean) · 98 theorem
- [h15_kernel/H15Matrices09.lean](../work/parity/h15_kernel/H15Matrices09.lean) · 79 theorem
- [h15_kernel/H15Matrices10.lean](../work/parity/h15_kernel/H15Matrices10.lean) · 49 theorem
- [h15_kernel/H15Matrices11.lean](../work/parity/h15_kernel/H15Matrices11.lean) · 108 theorem
- [h15_kernel/H15Methods.lean](../work/parity/h15_kernel/H15Methods.lean) · 1 abbrev, 11 def, 1 structure, 6 theorem
- [h15_kernel/H15Rigidity.lean](../work/parity/h15_kernel/H15Rigidity.lean) · 231 theorem
- [h15_kernel/H15Ungrounded.lean](../work/parity/h15_kernel/H15Ungrounded.lean) · 2 abbrev, 11 def, 7 theorem
- [h15_kernel/H15Walks00.lean](../work/parity/h15_kernel/H15Walks00.lean) · 6 theorem
- [h15_kernel/H15Walks01.lean](../work/parity/h15_kernel/H15Walks01.lean) · 6 theorem
- [h15_kernel/H15Walks02.lean](../work/parity/h15_kernel/H15Walks02.lean) · 6 theorem
- [h15_kernel/H15Walks03.lean](../work/parity/h15_kernel/H15Walks03.lean) · 6 theorem
- [h15_kernel/H15Walks04.lean](../work/parity/h15_kernel/H15Walks04.lean) · 6 theorem
- [h15_kernel/H15Walks05.lean](../work/parity/h15_kernel/H15Walks05.lean) · 6 theorem
- [h15_kernel/H15Walks06.lean](../work/parity/h15_kernel/H15Walks06.lean) · 6 theorem
- [h15_kernel/H15Walks07.lean](../work/parity/h15_kernel/H15Walks07.lean) · 6 theorem
- [h15_kernel/H15Walks08.lean](../work/parity/h15_kernel/H15Walks08.lean) · 6 theorem
- [h15_kernel/H15Walks09.lean](../work/parity/h15_kernel/H15Walks09.lean) · 6 theorem
- [h15_kernel/H15Walks10.lean](../work/parity/h15_kernel/H15Walks10.lean) · 6 theorem
- [h15_kernel/H15Walks11.lean](../work/parity/h15_kernel/H15Walks11.lean) · 6 theorem
- [h7_kernel/AbelianVoltageWalk.lean](../work/parity/h7_kernel/AbelianVoltageWalk.lean) · 2 abbrev, 9 def, 1 instance, 5 theorem
- [h7_kernel/H7AData.lean](../work/parity/h7_kernel/H7AData.lean) · 41 def, 1 theorem
- [h7_kernel/H7AFactorMethods.lean](../work/parity/h7_kernel/H7AFactorMethods.lean) · 6 def, 1 instance, 1 theorem
- [h7_kernel/H7AGauge.lean](../work/parity/h7_kernel/H7AGauge.lean) · 3 def, 4 theorem
- [h7_kernel/H7AMatrices00.lean](../work/parity/h7_kernel/H7AMatrices00.lean) · 29 theorem
- [h7_kernel/H7AMethods.lean](../work/parity/h7_kernel/H7AMethods.lean) · 1 abbrev, 11 def, 1 structure, 6 theorem
- [h7_kernel/H7ARigidity.lean](../work/parity/h7_kernel/H7ARigidity.lean) · 15 theorem
- [h7_kernel/H7AUngrounded.lean](../work/parity/h7_kernel/H7AUngrounded.lean) · 2 abbrev, 11 def, 7 theorem
- [h7_kernel/H7AWalks00.lean](../work/parity/h7_kernel/H7AWalks00.lean) · 5 theorem
- [IncidenceDescent.lean](../work/parity/IncidenceDescent.lean) · 4 theorem
- [PairGraph.lean](../work/parity/PairGraph.lean) · 3 def, 3 theorem
- [ParityDescent.lean](../work/parity/ParityDescent.lean) · 3 theorem
- [PolynomialRouting.lean](../work/parity/PolynomialRouting.lean) · 1 abbrev, 4 def, 1 structure, 13 theorem
- [SmallGapArithmetic.lean](../work/parity/SmallGapArithmetic.lean) · 1 def, 3 theorem
- [TwistSpacing.lean](../work/parity/TwistSpacing.lean) · 11 def, 3 theorem

### constructions · Lean

- [b7_abelian_kernel/AbelianVoltageWalk.lean](../work/constructions/b7_abelian_kernel/AbelianVoltageWalk.lean) · 2 abbrev, 9 def, 1 instance, 5 theorem
- [b7_abelian_kernel/H7BData.lean](../work/constructions/b7_abelian_kernel/H7BData.lean) · 42 def, 1 theorem
- [b7_abelian_kernel/H7BFactorMethods.lean](../work/constructions/b7_abelian_kernel/H7BFactorMethods.lean) · 6 def, 1 instance, 1 theorem
- [b7_abelian_kernel/H7BGauge.lean](../work/constructions/b7_abelian_kernel/H7BGauge.lean) · 3 def, 4 theorem
- [b7_abelian_kernel/H7BMatrices00.lean](../work/constructions/b7_abelian_kernel/H7BMatrices00.lean) · 25 theorem
- [b7_abelian_kernel/H7BMethods.lean](../work/constructions/b7_abelian_kernel/H7BMethods.lean) · 1 abbrev, 11 def, 1 structure, 6 theorem
- [b7_abelian_kernel/H7BRigidity.lean](../work/constructions/b7_abelian_kernel/H7BRigidity.lean) · 14 theorem
- [b7_abelian_kernel/H7BUngrounded.lean](../work/constructions/b7_abelian_kernel/H7BUngrounded.lean) · 2 abbrev, 11 def, 7 theorem
- [b7_abelian_kernel/H7BWalks00.lean](../work/constructions/b7_abelian_kernel/H7BWalks00.lean) · 4 theorem
- [ClassTwoA7Checks0.lean](../work/constructions/ClassTwoA7Checks0.lean) · 4 theorem
- [ClassTwoA7Cycles.lean](../work/constructions/ClassTwoA7Cycles.lean) · 3 theorem
- [ClassTwoA7Data.lean](../work/constructions/ClassTwoA7Data.lean) · 12 def, 6 theorem
- [ClassTwoA7Lattice.lean](../work/constructions/ClassTwoA7Lattice.lean) · 3 def, 6 theorem
- [ClassTwoH15Checks0.lean](../work/constructions/ClassTwoH15Checks0.lean) · 10 theorem
- [ClassTwoH15Checks1.lean](../work/constructions/ClassTwoH15Checks1.lean) · 10 theorem
- [ClassTwoH15Checks2.lean](../work/constructions/ClassTwoH15Checks2.lean) · 10 theorem
- [ClassTwoH15Checks3.lean](../work/constructions/ClassTwoH15Checks3.lean) · 10 theorem
- [ClassTwoH15Checks4.lean](../work/constructions/ClassTwoH15Checks4.lean) · 10 theorem
- [ClassTwoH15Checks5.lean](../work/constructions/ClassTwoH15Checks5.lean) · 8 theorem
- [ClassTwoH15Cycles.lean](../work/constructions/ClassTwoH15Cycles.lean) · 3 theorem
- [ClassTwoH15Data.lean](../work/constructions/ClassTwoH15Data.lean) · 120 def, 60 theorem
- [ClassTwoH15Lattice.lean](../work/constructions/ClassTwoH15Lattice.lean) · 21 def, 24 theorem
- [ClassTwoLattice.lean](../work/constructions/ClassTwoLattice.lean) · 1 abbrev, 4 def, 1 theorem
- [ClassTwoSeparation.lean](../work/constructions/ClassTwoSeparation.lean) · 4 def, 2 structure, 14 theorem
- [ClassTwoTheta.lean](../work/constructions/ClassTwoTheta.lean) · 2 abbrev, 19 def, 1 instance, 4 structure, 2 theorem
- [H7LocalRings.lean](../work/constructions/H7LocalRings.lean) · 3 abbrev, 23 def, 3 theorem
- [H7MixedLocalRings.lean](../work/constructions/H7MixedLocalRings.lean) · 1 abbrev, 42 def, 5 structure, 111 theorem
- [NilpotentBarbell.lean](../work/constructions/NilpotentBarbell.lean) · 2 def, 8 theorem
- [odd_import_probe.lean](../work/constructions/odd_import_probe.lean) · 0 written declarations
- [OddWindingChecks.lean](../work/constructions/OddWindingChecks.lean) · 2 abbrev, 27 def, 1 inductive, 5 structure, 87 theorem
- [OddWindingGeometry.lean](../work/constructions/OddWindingGeometry.lean) · 6 def, 1 inductive, 2 structure, 1 theorem
- [OddWindingGroup.lean](../work/constructions/OddWindingGroup.lean) · 2 def, 8 theorem
- [OddWindingProbes.lean](../work/constructions/OddWindingProbes.lean) · 2 abbrev, 27 def, 1 inductive, 5 structure, 5 theorem · literal proof placeholder at line(s) 1937, 1986, 1995, 2022, 2024
- [OddWindingShort.lean](../work/constructions/OddWindingShort.lean) · 2 abbrev, 15 def, 5 structure, 4 theorem
- [PentagonOneTurn.lean](../work/constructions/PentagonOneTurn.lean) · 2 inductive, 8 theorem
- [VoltageBarbell.lean](../work/constructions/VoltageBarbell.lean) · 3 abbrev, 14 def, 1 inductive, 2 structure, 20 theorem
- [VoltageTheta.lean](../work/constructions/VoltageTheta.lean) · 2 def, 1 structure, 4 theorem
- [Width11Bits.lean](../work/constructions/Width11Bits.lean) · 3 def, 1 theorem
- [width_kernel/Scratch.tmp.lean](../work/constructions/width_kernel/Scratch.tmp.lean) · 0 written declarations
- [width_kernel/WidthAxioms.lean](../work/constructions/width_kernel/WidthAxioms.lean) · 0 written declarations
- [width_kernel/WidthConclusion.lean](../work/constructions/width_kernel/WidthConclusion.lean) · 26 theorem
- [width_kernel/WidthLayout.lean](../work/constructions/width_kernel/WidthLayout.lean) · 7 def, 14 theorem
- [width_kernel/WidthPrelude.lean](../work/constructions/width_kernel/WidthPrelude.lean) · 468 def, 1 inductive, 1 structure, 2 theorem
- [width_kernel/WidthRows000.lean](../work/constructions/width_kernel/WidthRows000.lean) · 8 theorem
- [width_kernel/WidthRows008.lean](../work/constructions/width_kernel/WidthRows008.lean) · 8 theorem
- [width_kernel/WidthRows016.lean](../work/constructions/width_kernel/WidthRows016.lean) · 8 theorem
- [width_kernel/WidthRows024.lean](../work/constructions/width_kernel/WidthRows024.lean) · 8 theorem
- [width_kernel/WidthRows032.lean](../work/constructions/width_kernel/WidthRows032.lean) · 8 theorem
- [width_kernel/WidthRows040.lean](../work/constructions/width_kernel/WidthRows040.lean) · 8 theorem
- [width_kernel/WidthRows048.lean](../work/constructions/width_kernel/WidthRows048.lean) · 8 theorem
- [width_kernel/WidthRows056.lean](../work/constructions/width_kernel/WidthRows056.lean) · 8 theorem
- [width_kernel/WidthRows064.lean](../work/constructions/width_kernel/WidthRows064.lean) · 8 theorem
- [width_kernel/WidthRows072.lean](../work/constructions/width_kernel/WidthRows072.lean) · 8 theorem
- [width_kernel/WidthRows080.lean](../work/constructions/width_kernel/WidthRows080.lean) · 8 theorem
- [width_kernel/WidthRows088.lean](../work/constructions/width_kernel/WidthRows088.lean) · 8 theorem
- [width_kernel/WidthRows096.lean](../work/constructions/width_kernel/WidthRows096.lean) · 8 theorem
- [width_kernel/WidthRows104.lean](../work/constructions/width_kernel/WidthRows104.lean) · 8 theorem
- [width_kernel/WidthRows112.lean](../work/constructions/width_kernel/WidthRows112.lean) · 8 theorem
- [width_kernel/WidthRows120.lean](../work/constructions/width_kernel/WidthRows120.lean) · 8 theorem
- [width_kernel/WidthRows128.lean](../work/constructions/width_kernel/WidthRows128.lean) · 8 theorem
- [width_kernel/WidthRows136.lean](../work/constructions/width_kernel/WidthRows136.lean) · 8 theorem
- [width_kernel/WidthRows144.lean](../work/constructions/width_kernel/WidthRows144.lean) · 8 theorem
- [width_kernel/WidthRows152.lean](../work/constructions/width_kernel/WidthRows152.lean) · 8 theorem
- [width_kernel/WidthRows160.lean](../work/constructions/width_kernel/WidthRows160.lean) · 8 theorem
- [width_kernel/WidthRows168.lean](../work/constructions/width_kernel/WidthRows168.lean) · 8 theorem
- [width_kernel/WidthRows176.lean](../work/constructions/width_kernel/WidthRows176.lean) · 8 theorem
- [width_kernel/WidthRows184.lean](../work/constructions/width_kernel/WidthRows184.lean) · 8 theorem
- [width_kernel/WidthRows192.lean](../work/constructions/width_kernel/WidthRows192.lean) · 8 theorem
- [width_kernel/WidthRows200.lean](../work/constructions/width_kernel/WidthRows200.lean) · 8 theorem
- [width_kernel/WidthRows208.lean](../work/constructions/width_kernel/WidthRows208.lean) · 8 theorem
- [width_kernel/WidthRows216.lean](../work/constructions/width_kernel/WidthRows216.lean) · 8 theorem
- [width_kernel/WidthRows224.lean](../work/constructions/width_kernel/WidthRows224.lean) · 8 theorem
- [width_kernel/WidthRows232.lean](../work/constructions/width_kernel/WidthRows232.lean) · 8 theorem
- [width_kernel/WidthRows240.lean](../work/constructions/width_kernel/WidthRows240.lean) · 8 theorem
- [width_kernel/WidthRows248.lean](../work/constructions/width_kernel/WidthRows248.lean) · 8 theorem
- [width_kernel/WidthRows256.lean](../work/constructions/width_kernel/WidthRows256.lean) · 8 theorem
- [width_kernel/WidthRows264.lean](../work/constructions/width_kernel/WidthRows264.lean) · 8 theorem
- [width_kernel/WidthRows272.lean](../work/constructions/width_kernel/WidthRows272.lean) · 8 theorem
- [width_kernel/WidthRows280.lean](../work/constructions/width_kernel/WidthRows280.lean) · 8 theorem
- [width_kernel/WidthRows288.lean](../work/constructions/width_kernel/WidthRows288.lean) · 8 theorem
- [width_kernel/WidthRows296.lean](../work/constructions/width_kernel/WidthRows296.lean) · 8 theorem
- [width_kernel/WidthRows304.lean](../work/constructions/width_kernel/WidthRows304.lean) · 8 theorem
- [width_kernel/WidthRows312.lean](../work/constructions/width_kernel/WidthRows312.lean) · 8 theorem
- [width_kernel/WidthRows320.lean](../work/constructions/width_kernel/WidthRows320.lean) · 8 theorem
- [width_kernel/WidthRows328.lean](../work/constructions/width_kernel/WidthRows328.lean) · 8 theorem
- [width_kernel/WidthRows336.lean](../work/constructions/width_kernel/WidthRows336.lean) · 8 theorem
- [width_kernel/WidthRows344.lean](../work/constructions/width_kernel/WidthRows344.lean) · 8 theorem
- [width_kernel/WidthRows352.lean](../work/constructions/width_kernel/WidthRows352.lean) · 8 theorem
- [width_kernel/WidthRows360.lean](../work/constructions/width_kernel/WidthRows360.lean) · 8 theorem
- [width_kernel/WidthRows368.lean](../work/constructions/width_kernel/WidthRows368.lean) · 8 theorem
- [width_kernel/WidthRows376.lean](../work/constructions/width_kernel/WidthRows376.lean) · 8 theorem
- [width_kernel/WidthRows384.lean](../work/constructions/width_kernel/WidthRows384.lean) · 8 theorem
- [width_kernel/WidthRows392.lean](../work/constructions/width_kernel/WidthRows392.lean) · 8 theorem
- [width_kernel/WidthRows400.lean](../work/constructions/width_kernel/WidthRows400.lean) · 8 theorem
- [width_kernel/WidthRows408.lean](../work/constructions/width_kernel/WidthRows408.lean) · 8 theorem
- [width_kernel/WidthRows416.lean](../work/constructions/width_kernel/WidthRows416.lean) · 8 theorem
- [width_kernel/WidthRows424.lean](../work/constructions/width_kernel/WidthRows424.lean) · 8 theorem
- [width_kernel/WidthRows432.lean](../work/constructions/width_kernel/WidthRows432.lean) · 8 theorem
- [width_kernel/WidthRows440.lean](../work/constructions/width_kernel/WidthRows440.lean) · 8 theorem
- [width_kernel/WidthRows448.lean](../work/constructions/width_kernel/WidthRows448.lean) · 8 theorem
- [width_kernel/WidthRows456.lean](../work/constructions/width_kernel/WidthRows456.lean) · 4 theorem
- [WidthThree.lean](../work/constructions/WidthThree.lean) · 7 def, 1 inductive, 1 structure, 6 theorem
- [WidthThreeCBV.lean](../work/constructions/WidthThreeCBV.lean) · 7 def, 1 inductive, 1 structure, 6 theorem
- [WidthThreeChecked.lean](../work/constructions/WidthThreeChecked.lean) · 467 def, 1 inductive, 1 structure, 488 theorem
- [WidthThreeDraftCheck.lean](../work/constructions/WidthThreeDraftCheck.lean) · 7 def, 1 inductive, 1 structure, 6 theorem · literal proof placeholder at line(s) 86, 91
- [WidthThreeFastCheck.lean](../work/constructions/WidthThreeFastCheck.lean) · 467 def, 1 inductive, 1 structure, 44 theorem
- [WidthThreeLookup.lean](../work/constructions/WidthThreeLookup.lean) · 8 def, 1 inductive, 1 structure, 6 theorem
- [WidthThreeLookupMicro.lean](../work/constructions/WidthThreeLookupMicro.lean) · 468 def, 1 inductive, 1 structure, 488 theorem
- [WidthThreeNative.lean](../work/constructions/WidthThreeNative.lean) · 7 def, 1 inductive, 1 structure, 6 theorem

### descent_stage2 · Lean

- [CellInverse.lean](../work/descent_stage2/CellInverse.lean) · 5 def, 2 structure, 10 theorem
- [cross_audit/CrossAudit.lean](../work/descent_stage2/cross_audit/CrossAudit.lean) · 11 def, 8 theorem
- [cut_audit/CutAudit.lean](../work/descent_stage2/cut_audit/CutAudit.lean) · 1 def, 2 theorem
- [cut_audit/MixedRows.lean](../work/descent_stage2/cut_audit/MixedRows.lean) · 1 abbrev, 2 def, 4 theorem
- [cut_audit/PhysicalCut.lean](../work/descent_stage2/cut_audit/PhysicalCut.lean) · 2 def, 4 theorem
- [cut_audit/standalone_replay/SharedParity.lean](../work/descent_stage2/cut_audit/standalone_replay/SharedParity.lean) · 9 def, 1 structure, 26 theorem

### physical_dichotomy · Lean

- [CutReplacement.lean](../work/physical_dichotomy/CutReplacement.lean) · 3 def, 10 theorem

### physical_followon · Lean

- [PortBudget.lean](../work/physical_followon/PortBudget.lean) · 4 theorem
- [TriangleTransfer.lean](../work/physical_followon/TriangleTransfer.lean) · 3 theorem

### terminal_spectra · Lean

- [RoutingReplay.lean](../work/terminal_spectra/RoutingReplay.lean) · 1 abbrev, 14 def, 2 structure, 52 theorem
- [SixHexagons.lean](../work/terminal_spectra/SixHexagons.lean) · 1 abbrev, 11 def, 4 theorem
- [TerminalArithmetic.lean](../work/terminal_spectra/TerminalArithmetic.lean) · 12 theorem

### reviewer · Lean

- [bipartite_kernel/BipartiteDescent.lean](../work/reviewer/bipartite_kernel/BipartiteDescent.lean) · 1 abbrev, 14 def, 2 structure, 52 theorem
- [bipartite_kernel/GeneralDescent.lean](../work/reviewer/bipartite_kernel/GeneralDescent.lean) · 3 theorem
- [bipartite_kernel/GraphWrapper.lean](../work/reviewer/bipartite_kernel/GraphWrapper.lean) · 3 theorem
- [bipartite_kernel/Reduction.lean](../work/reviewer/bipartite_kernel/Reduction.lean) · 1 theorem
- [bipartite_kernel/RoutedPairs.lean](../work/reviewer/bipartite_kernel/RoutedPairs.lean) · 1 def, 6 theorem
- [FourHexImmersion.lean](../work/reviewer/FourHexImmersion.lean) · 1 abbrev, 1 def, 6 theorem
