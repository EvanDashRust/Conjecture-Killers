# Constraint ledger

The [machine-readable record](constraints.json) is authoritative for individual specifications. Each row gives the import, status, exact object and statement, hypothesis and quantifier order, constants, ordinary incidences, selection rule, simultaneity and escape. Source IDs resolve through [DependencyMap](DependencyMap.md). A conditional classification includes written dependencies still awaiting independent end-to-end audit.

| Code | Meaning |
|---|---|
| U | Unconditional theorem with stated object hypotheses |
| C | Conditional theorem with named additional inputs |
| F | Exact finite implication |
| V | Computationally verified finite result |
| T | Candidate theorem |
| H | Heuristic observation |

| Key | Status | Source | Escape |
|---|---|---|---|
| Order | U | S terminal_comparison §Exact reduction | possible bivalent |
| Series | U | V816 §1 | large individual pieces |
| Bank | F | V816 §3 | no bounded bank or giant gap |
| Audit | F | V804 §§1–3 | unproven uniform constant |
| Ratio | C | V850 §3 and M radial_incidence | unbounded ratio |
| Saturation | F | V859 §3, V860 §1 | long span or price hole |
| Exposure | C | M leviathan_exposure §1 and V859 §§1–2 | one long owner |
| ClassTransfer | U | V869 §§1–3 | changed radial geometry |
| Fold | F | V866–867 | incompatible cores |
| Tips | F | V868 §§1–3 | unabsorbable gain |
| Inherit | F | M leviathan_all_contacts §§1–2 | new minimum may be small |
| High | C | M leviathan_high_band §§1–4 | unbounded high-band ratio |
| Carrier | C | V870 §§3–5, M restart_power, restart_unweighted | superpolynomial order |
| Product | F | A PairAllocation §§3–4 | many markers but few lengths |
| Ceiling | C | A CeilingImplication, M expander_half | neither strict estimate proved |
| Eastern | C | E+ unification/Density | density slack |
| Fixture | V | Euclid FoldCompression §2 | three low open sites |
| Packing | U | V876 §1, Mader S-path theorem | growing q |
| Moment | C | M radial_cut_power §8 | large transverse ratio |
| Joint | F | Euclid JointForest §§2–3 | debt too large |
| JointCount | C | Euclid JointForest §§4–5 | unbounded hub distances |
| RootedCount | C | A HubDescent §7 | unbounded price ratio in a branch |
| RootedMigration | C | Euclid RootedMigration §§2–6 | secondary hierarchy with cheap hub pairs |
| RemoteBlock | C | Euclid RemoteBlock §§1–4 | unbounded marked-to-root maxima |
| PassageBill | C | Euclid PassageBill §§1–7 | other labels or own large ratio |
| ExteriorBill | C | Euclid ExteriorBill §§1–7 | a new large ratio at a small minimum |
| ExteriorNames | C | Euclid ExteriorNames §§1–5 | high-ratio owner, many alternative paths |
| RelativeParity | F | Euclid RelativeBanks §§1–2 | no common traversal needed |
| RelativeBill | C | Euclid RelativeBanks §§3–5 | unbounded ratio or costly hierarchy |
| Injective | F | Euclid InjectiveClosures §§1–2 | overlapping price phases or too few bodies |
| ScaleExclusion | F | Euclid InjectiveClosures §3 | intermediate high options or repeated large transits |
| ScaleModel | V | Euclid ScaleModels §§1–5 | missing minimum degrees |
| ExactRepair | U | Euclid ExactRepair §§1–5 | real bridge chains with no splittable joints |
| CleanEnd | F | Euclid ExactRepair §8 with V884 | interconnected layers without the clean guard |
| HubOffsets | F | Euclid HubOffsets §1, V891 setup | local returns can hit all choices |
| FourMasks | V | Euclid HubOffsets §§2–3 | physical realizability of the shadow |
| TwoRails | U | Euclid TwoRails §§1–2 | disconnected exterior or large T |
| IsolatedCover | F | Euclid TwoRails §§3–4 | stars enter between the tips |
| LogMesh | U | Euclid LogMesh §§1–6 | metric threshold and smaller gaps |
| NarrowBank | F | Euclid LogMesh §8 | subthreshold bank or narrow pair |
| DamageMesh | C | M metric_damage §4 at 1bbfa550 and Euclid LogMesh §7 | subpolynomial prices or large damage |
| JunctionCheck | V | Euclid check_junction and check_rails | no census of extremal gaps |
| PowerMesh | U | Euclid PowerMesh §§1–6 | growing holes, high T |
| PowerBank | F | Euclid PowerMesh §7 | smaller bank or low price |
| PowerControls | V | Euclid check_power_mesh | no inference on unknown metric thresholds |
| ActiveRank | F | M shared_anchor_matching §§1–4 and shared_anchor_rank §§1–3 at f1e9df06 | common actual exit vertices |
| ActiveExit | F | Euclid ActiveExit §§3–5 | site used partially on the opposite box |
| SparseAccess | C | M shared_anchor_local §§1–3 and activation_parity §2, f1e9df06 | no physical lifting of access paths assumed |
| Activation | C | Euclid Activation §§1–9 | does not locate an exact integer or growing k |
| ActivationTests | V | Euclid check_capacity and check_activation | no position-access test of a minimum |
| CutFirst | U | Euclid CutActivation §1 | chosen pair may change |
| CutActivation | C | Euclid CutActivation §§2–4, Activation | unbounded reachable external sites |
| TreeProduct | U | Euclid TreeProduct §§1–3 | tree toll and V fragmented into many small excursions |
| TwoBands | C | Euclid TreeProduct §4 | no location at a prescribed integer |
| TreeControls | V | Euclid check_tree_product | no asymptotic inference |
| FreePair | U | Euclid FreePair §§1–5 | not prescribed endpoints or prices |
| TwoLists | U | Euclid TwoLists §§1–4 | endpoints may not be separator sites |
| FreePairControls | V | Euclid check_free_pair, check_two_lists | no minimum hypothesis tested |
| CoreProduct | U | Euclid CoreProduct §§1–4 | high incidence load at omitted labels |
| SmallCore | C | Euclid CoreProduct §5 and M radial_uniform_all §1 | many possible contact labels |
| ThirdLabel | F | Euclid ComponentPrices §§1–2, V833 | large arity or many trivial prices |
| CheapComponents | F | M radial_return §§1–3 at f1e9df06 | large maxima at many labels |
| PerPairSites | F | A SaturatedPairGeometry §3 at 5f5e579e | large max does not require large marker price |
| ShiftedCount | F | Euclid ComponentPrices §§5–6 | intermediate label shifts inside a nonconsecutive pair |
| SupportDamage | C | Euclid SupportDamage §§1–3, S all_boundary_names at 4f1a3192 | near-linear incidence at omitted vertices |
| LinearShiftedCount | C | S linear_terminal_unbounded §1 at 4f1a3192, Euclid ComponentPrices §7 | square-root growth does not force consecutive lengths |
| SupportChecks | V | Euclid check_component_prices, check_core_product and check_damage | no exponent extrapolation |
| CleanStrands | F | Astra clean_strands at 4f1a3192 | new bivalents require accounting |
| ForkDepth | U | Euclid ForkDepth §1 | steps of zero length |
| ForkPair | F | Euclid ForkDepth §2 | unblocked requirement and common shifts |
| RigidFans | U | Euclid RigidFans §§1–2 | many options at a single pair |
| CleanPrice | F | Euclid CleanPrices, MarkedClean and CleanRate | growing k and many hanging sites |
| PowerBlockers | C | Euclid PowerBlockers §§1–6 | nearly linear distinct hanging joints |
| CleanControls | V | Euclid check_forks, check_rigid_fans, check_blockers | no census of all networks |
| Hanging | F | Euclid HangingPrices §§1–3, S arm_complements at 4f1a3192 | one omitted label may repeat on many branches |
| PeelFold | F | Euclid PeelFold, V918 at 93914552 | triangle closure may give a trivial short witness |
| AgeMetric | U | Euclid ContactAges §§1–4, V915 at b85c89be | late-only attachments |
| AgeDescent | F | Euclid ContactAges §§5–7 | unbounded degree and slow changes |
| AccessCosts | F | Euclid AccessCosts §§1–5, V916 framework | extra arbitrary coloring or one-sided late old contacts |
| AgeChecks | V | Euclid check_ages and check_access | 35 unlicensed access failures |
| HangingChecks | V | Euclid check_hanging and check_peel | no large-order inference |
| SwitchDepth | F | Euclid SwitchDepth and ForkDepth §1 | incomplete depth or unmarked leaves |
| RigidRemainder | F | Euclid RigidRemainder and RigidFans | large variable links |
| PolynomialClean | F | Euclid PolynomialClean §§1–4 | many prices need not form an interval |
| PolynomialMarked | F | Euclid PolynomialMarked | no polynomial claim for arbitrary blocked poles |
| SecondPacking | C | Euclid SecondPacking §§1–4 | many omitted branches with different joints |
| WeightedSkeleton | U | Euclid WeightedSkeleton §§1–5 | logical order not controlled |
| InteriorAlphabet | U | Euclid InteriorAlphabet §§1–3 | unbounded vertices at small circumference |
| PowerAndWeightsChecks | V | Euclid check_switch_depth, check_second_packing, check_clean_budget, check_alphabet, check_weighted | no unrestricted classification |
| FinitePuncture | F | Euclid FinitePuncture §§1–4 | price count can grow |
| AdditivePuncture | F | Euclid AdditivePuncture §§1–5 | one-joint omissions still count |
| SwitchCores | U | Euclid SwitchCores and V927 | other prices or shared interiors |
| SharedCenter | U | Euclid SharedCenter §§2–6 | excluded in true minimum by ArmPacking |
| ArmPacking | F | Euclid ArmPacking §§1–3 | many unpriced connections |
| DiagonalSpacing | F | Euclid DiagonalSpacing and V929–934 | single-cell turns |
| PortRing | F | Euclid PortRing §§1–3 | single long cross-index path at sixteen |
| PunctureArmChecks | V | Euclid check_puncture, check_arm_packing, check_diagonal and check_switch_cores | no unrestricted completeness |
| ForestClosure | F | Euclid HereditaryGap §1 | more than one later neighbor |
| HereditaryGap | F | Euclid HereditaryGap §§2–3 | many single incidences at an unbounded high set |
| ClosedBases | V | Euclid ClosedBases and V936 | growth of the bank count |
| SeparatedBases | F | Euclid ClosedBases §5 | connections using the hubs |
| BeyondSixteen | F | Euclid BeyondSixteen §§1–7 | longer powers or not enough eight-step extensions |
| ClosureControls | V | Euclid check_hereditary, check_base_closure, check_foot_costs and check_repairs | no complete true minimum classification |
| SparseArms | F | Euclid SparseArms §§1–6 | extra common centers or larger prices |
| SharpDistance | U | Euclid SparseArms §7 | missing full degree |
| SharpHull | U | Euclid SharpHull §§1–2 | equality ladder has low vertices |
| OpenFan | U | Euclid OpenFan §§1–4 | no bound on the label-disjoint cost |
| JointSerial | F | Euclid JointSerial §§2–5 and V949 | dominant hard slot or later open packing |
| ScaleHullChecks | V | Euclid check_rail_scales, check_sharp_hull, check_open_fan, check_joint_serial | no complete reduction of order |
| PathVariation | U | Euclid PathVariation §§1–4 | high price may be wholly inside a low hull |
| SingleExcursion | U | Euclid PathVariation §§4–7 and AccessCosts | paths at or beyond 2m-a may repeat |
| CycleVariation | U | Euclid CycleVariation §§2–4 | few late locks or a basis with long cycles |
| OwnerRank | U | Euclid OwnerRank §§1–5 | large codimension or loss denominator |
| OpposingTrees | U | Euclid OpposingTrees §§1–4 | inside and outside endpoints may differ |
| WindowProduct | F | Euclid WindowProduct and PathVariation §5 | rank and arity uncontrolled |
| VariationChecks | V | Euclid check_variation, check_cycle_variation, check_owner_rank, check_age_sweep, check_windows | not a complete conjecture reduction |
| AccessPermanence | U | Euclid AccessTree §1 | more expensive nonminimal flanks |
| AccessTree | U | Euclid AccessTree §§2–5 | different physical sites can have identical images |
| LayerSplits | F | Euclid LayerSplits | one of two near prices or many later obligations |
| PrivateLeaf | F | Euclid PrivateLeaf §§1–3 | large adjusted spread or true damage |
| AccessTreeChecks | V | Euclid check_access_tree and check_private_leaf | no graph-order conclusion |
| SpreadCount | F | Euclid SpreadCount and V833 | large spread or damage |
| MovingSlabs | F | Euclid MovingSlabs §§1–6 | initial slack comparable to the square root or larger |
| LinearSlabs | C | Euclid MovingSlabs §7 | linear excess or losses |
| BandChecks | V | Euclid check_moving_slabs and check_spread | no order cutoff |
| SlabCharges | F | Euclid SlabPacking §§1–7 | d/L can be large |
| AmplifiedSlabs | F | Euclid AmplifiedSlabs | scale must dominate slack squared |
| StrictSlabs | C | Astra site_deficit at 4f1a3192, V966 at f7b9acd5, CompactExterior §1 | scope and finite proof inputs |
| CompactExterior | C | Euclid CompactExterior §§2–4 | one high-ratio owner may serve many sites |
| SlabPackingCheck | V | Euclid check_slab_packing | no large-scale full degree claim |
| TwoLevels | F | Euclid TwoLevels §§1–3 | scale may be large |
| MarkedSpread | C | Euclid MarkedSpread and StarSpread §5 | unbounded price tails to marks |
| StarSpread | C | Euclid StarSpread and StarGeometry | long core continuations |
| ArmMajority | C | Euclid ArmMajority §§1–3 | high-ratio genuine arms |
| Avoidance | C | Euclid RestoredStar §2 | p large compared with d |
| RestoredStar | C | Euclid RestoredStar §§3–5 | divergent incident ratios |
| PrescribedPair | C | Euclid PrescribedPair §§1–4 | unbounded arity or high-ratio row |
| ExceptionalCover | C | Euclid PrescribedPair §§5–6 | high-ratio stars, large matching, three-label triangle |
| StarChecks | V | Euclid check_two_levels, check_star_spread, check_restored_star, check_prescribed_pair | no large-order reduction |
| LadderLoss | U | Euclid LadderLoss §§1–6 | c can already be as large as the path |
| LongPathSurplus | C | Euclid LongPathSurplus §§1–4 | one giant internal cycle |
| CircSigned | C | Euclid LongPathSurplus §5 | circumference much larger than minimum |
| ReturnedMarks | C | Euclid ReturnedMarks | long external returns |
| ReturnedSpread | C | Euclid ReturnedSpread | height slack too large |
| StarArmCount | C | Euclid StarArmCount | genuine high-ratio arms with no repeated core guarantee |
| RigidSpokes | C | Euclid RigidSpokes and V977 at e6004b64 | high-ratio slots |
| LadderChecks | V | Euclid check_ladder_loss and check_returned_marks | no uniform price input verified |
| PairedRungs | C | Euclid PairedRungs §§1–6 | no linear estimate by this method after deletion |
| EndAccessChain | C | Euclid EndAccessChain | long accesses require descent |
| ApexSections | C | Euclid ApexSections | circumference comparable or order not polynomial |
| VisitSeparation | U | Euclid PuncturedCircumference §2 | nearby sections on one path |
| PuncturedCircumference | C | Euclid PuncturedCircumference | large surviving circumference or many deleted sites |
| PuncturedInterval | C | Euclid PuncturedInterval §§1–5 | error depends on internal circumference |
| PunctureSectionChecks | V | Euclid check_apex_sections, check_paired_rungs, check_punctured_circ | no comparison scale or analytic dependency verified |
| VisitCircumference | C | Euclid VisitCircumference §§1–4 | alternative passages with overlapping interiors |
| HubClosure | F | Euclid HubClosure and V983–985 at 701cf54a | unbounded implications or real branch restrictions |
| SaturatedRepairs | U | Euclid SaturatedRepairs | full stars and minimality missing |
| HubCheck | V | Euclid check_hub_repair, hub_blocked_proof | no Level 5 assertion |
| HighCut | F | Euclid HighCut §§1–2 and V988 | many extra labels or small separator |
| HighEquality | F | Euclid HighCut §§3–4 | mixed orders of pieces |
| SplitCut | C | Euclid SplitCut §§1–5 | large internal avoidance jumps |
| AlmostTight | C | Euclid AlmostTight and Mabel ap_turn at 1c4a4172 | one additional site may dominate W |
| HighCutTests | V | Euclid check_high_cut | no realization of an actual minimum |
| PriceAccess | C | PriceAccess §§1–4 | other routes through different marked slots may be expensive |
| EarlyBank | C | EarlyBank §§1–7 | small signed surplus possible |
| SurvivalWeight | F | EarlyBank §6 | no real movement without a physical tree |
| Renewal | C | Renewal §§1–3 | low hull may already contain all vertices |
| PunctureProjection | F | BoundaryBall §2 | a boundary sphere can have many low sites |
| SphereSelection | U | BoundaryBall §3 | a few escaping sets possible |
| AngularTransfer | C | AngularTransfer §§1–7 | large external proof tree and locality check require independent review |
| PunctureCover | C | BoundaryBall §§1–5 | uncontrolled volume per ball |
| MeshFinite | U | MeshCover §§1–4 | quadratic loss in number of bins |
| MeshPrice | C | MeshCover §5 | smaller polynomial gaps remain |
| ChordOrders | V | ChordOrders, check_chord_orders.py | no large-size inference |
| RigidReset | C | RigidReset §§1–5 | bare length Ω(P), p=o(P), v superpolynomial in p |
| PunctureLinkage | U | PunctureLinkage §§1–5 | growing rank |
| PricedProduct | C | PricedProduct §§1–2 | congestion lower only |
| SubpowerPath | C | M 65f2c3b9 shared_damaged_paths §1 | no control by a fixed path price irrespective of volume |
| NeighborBudget | U | LocalBlockCount §2 | other degree at the vertex uncontrolled |
| LocalBlock | U | LocalBlockCount §§1–7 | binary degree choices may cost √L |
| SquareLog | U | SquareLog §§1–4 | lower remains polylogarithmic |
| JointDegree | U | JointBlockCount §§1–3 | uncontrolled external degree |
| RelativeSquare | U | RelativeSquareLog §§1–3 | no common cycle, still polylogarithmic |
| NarrowForks | U | NarrowForks §§1–7 | No guaranteed minimum proportion of large through prices in the unbounded regime |
| MixedTwins | F | MixedTwins §§1–4 | Restored-restored collisions need not be forbidden |
| TwinMenus | C | TwinMenus §§1–6 | Distributed holes can still coexist with vanishing relative gap |
| SharedCrossings | C | SharedCrossings §§1–6 | Can still have no unit or equal bounded menus before interval localization |
| NoSharedTree | C | NoSharedTree §§1–6 | No common return in ordinary tree, faster free paths |
| OrdinaryVolume | C | OrdinaryVolume §§1–5 | No bound when F itself has nearly all the order |
| RigidVolume | C | OrdinaryVolume §3 | No price estimate from physical free paths hidden inside single links |
| TwoBranch | C | TwoBranchLength §§1–6 | Positive proportion of irregular steps away from the limiting coefficient |
| CommonArms | C | CommonArmIntervals §§1–6 | A second path disjoint from those witnesses is missing |
| TypicalTargets | C | TypicalPairs §§1–5 | Price of approach to the selected body may be high |
| TypicalPairs | C | TypicalPairs §6 | No compatible complementary path implied |
| CutGrowth | C | CutBalls §§1–2 | Subpower degrees compatible with the condition |
| CutDistance | C | CutBalls §§3–5 | Positive density of missing decisions |
| PhaseTree | U | PhaseTree §§1–6 | No valid minimum or local comparison on all pieces |
| PhaseReplay | V | check_phase_tree.py and phase_verify.py | Finite controls, not exhaustive graph-order search |
| TrappedCycle | F | TrappedProduct §2 | Does not restrict an unrelated pair |
| TrappedProduct | C | TrappedProduct §§1,3–4 | Other compatible products can coexist |
| FullPhase | U | FullPhase §§1–6 | Full degree at the generators is essential |
| PhaseRepair | U | PhaseRepair §§1–3 | Does not treat internal added edges or changes to old regions |
| RepairLocality | U | RepairLocality §§1–3 | Short-range completion still possible in this test |
| LongRepairs | U | LongRepairs §§1–3 | Long chords within bounded tree neighborhoods remain |
| OwnerOrders | U | OwnerOrders §§1–3 | Chords count as owners, rectangle-free abstract examples saturate |
| PairedRectangles | F | OwnerOrders §4 | No such obstruction without rectangles |
| SixEight | V | OwnerOrders §5 | No bound on first reconnecting size for arbitrary incidence orders |
| OwnerChoices | U | OwnerOrders §6 | Physical incidence multiplicity alone is insufficient |

Any application must meet the complete JSON row and its cited guards. Archive listings are not independent certifications. The original n, the least one-defect N, strict comparisons, and limited-domain tests require separate rows whenever a transfer changes the attached hypotheses.
