# Dependencies and comparison licenses

The elementary density proof is self-contained. The starting snapshots are [main a9e8ad0](https://github.com/EvanDashRust/Conjecture-Killers/commit/a9e8ad0ea2b1dd081baea2ebb555951ff53b8881), [Astra 048d3dd](https://github.com/EvanDashRust/Conjecture-Killers/commit/048d3dd7f4de8e7aad1758f031ca18044f4772fb), and [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

## Proof chain

1. Edge minimality at fixed order gives independence of the highs. Vertex deletion gives at most two high neighbors of each cubic vertex. Handshaking gives $2q=2h+a+x$ with $q=2n-e$, $x=2h-|L_2|$, $a=|L_0|$.
2. Global order minimality applies to any smaller nonempty graph of minimum degree at least three. Uniform private routes of length two or four therefore give two separate 2-degenerate projections. The conclusion uses all forbidden powers. Square and octagon exclusion suffice for simplicity.
3. Whole cubic components with positive remainder need witnesses by vertex deletion. A double witness spends its entire degree on the two components assigned to it. Only now choose the triples and their high endpoints. Remainders in the other components can be combined across an intervening vertex of $L_0$.
4. Counting the loss on deleting the double witnesses in both projections gives the bound. No analytic limit, finite-order search, core existence or defect comparison enters this chain.

## Other axes

* An unrestricted order minimum $n$ differs in definition from the at-most-one-bivalent minimum $N$. A one-bivalent graph of order $s$ with all other degrees at least three gives an unrestricted example of order $2s-1$ by identifying the bivalents of two copies. Every simple cycle lies in one copy. Thus $N\le n\le 2N-1$. A comparison at order $s<n$ with a bivalent needs an additional size or construction argument.
* The at-most-two-bivalent minimum $M$ satisfies $M\le N$ and $M\le M_3$, where the latter comparison is subcubic. A rank minimum allows extra vertices under a separate rank decrease. None gives an unrestricted order-minimality license by itself. See [Astra's comparison map](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd/Research/Erdos64/work/astra63/ViseClosure.md) and [handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd/Research/Erdos64/work/astra63/ViseHandoff.md).
* [Vivian 259](../../Vivian_Campaign_2026-12-25/Pass-259.md) concerns a sufficiently large **minimum-cardinality qualifying core** in a cubic 2-edge-connected graph. [260](../../Vivian_Campaign_2026-12-25/Pass-260.md) yields internal high incidence for sufficiently large such cores in a general least example. A small core can lie in a much larger graph. [266](../../Vivian_Campaign_2026-12-25/Pass-266.md) supplies simultaneous allocation of neighbors, without guaranteed onward paths.
* [Astra's incidence inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd/Research/Erdos64/work/astra63/linear_pocket.md) bounds $m_2+2m_{\ge3}$ by $2u-2$ on $u>0$ branch vertices using actual exterior labels. See the [replay notes](https://github.com/EvanDashRust/Conjecture-Killers/blob/048d3dd/Research/Erdos64/work/astra63/IncidenceReplay.md). [Clarence's refinements](https://github.com/EvanDashRust/Conjecture-Killers/blob/83e9975/Research/Erdos64/work/clarence/small_core_closures.md) require the comparison conditions in their statements. The arbitrary-degree $M$ search in [Clarence's directory](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e9975/Research/Erdos64/work/clarence/M32_cert) is independent of the present bound.
* The [dimer](../shore_push/DimerDensityGap.md) and [four-valent](../shore_push/FourValentDegeneracyGap.md) gap arguments use further written analytic inputs. The former concerns the **fraction of cubic vertices**. An auxiliary density gap from the latter requires a maximum-degree or aggregate excess hypothesis. No such hypothesis is needed here.
* Later work through Vivian [294](../../Vivian_Campaign_2026-12-25/Pass-294.md) and the Astra snapshot studies restrictions on separators, repeated labels, rigid skeletons and exact path lengths. A bounded skeleton in a particular class or a bound on the smallest core gives no general host-order estimate without a transfer.

## Literature scan

[Andrew Bisch, July 2026](https://ajbisch.github.io/papers/two_thirds_Erdos.pdf) obtains the two-thirds cubic proportion and the common degree-four neighbor of a cubic pair with only high neighbors outside the pair. [Ducoffe and Dumitru, arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594) prove $e\le 2n-2$ (Theorem 3.3), the two-edge projection, at least $2n/3+1$ cubic vertices, and the uniform subdivision test (Theorem 3.8). Their Section 6 asks about $3n/2+o(n)$ and a separate upper bound on the number of high vertices. The present estimate leaves that first question open. [Garcia](https://arxiv.org/abs/2609.04686), [Tranquilli](https://arxiv.org/abs/2608.02675) and [Burkhart](https://arxiv.org/abs/2611.05060) concern small orders or special classes. No stronger universal explicit upper coefficient was located in the starting snapshots or this scan. This is a search report, without a claim about priority.

## Updates at 20:53 UTC

The latest heads reviewed are [Vivian 297](https://github.com/EvanDashRust/Conjecture-Killers/blob/caa25d8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-297.md), [Astra eb24e45](https://github.com/EvanDashRust/Conjecture-Killers/blob/eb24e45/Research/Erdos64/work/astra63/ViseClosure.md) and Clarence 83e9975. The hereditary deficit in 297 belongs to the marker-critical **second quotient**, with exterior-label and mean-cost terms. The corner returns in the new Astra reduction require compatible paths for the remaining length step. Neither is treated as a bound on the order of the unrestricted graph.

For the right axis the chain is the binary projection on high vertices, then the two-component grouping of [WholeComponents](WholeComponents.md), then the seven-site interval in [FifteenEighths](projection/FifteenEighths.md) and the two sums in [StrictGap](StrictGap.md). The binary proof leaving one terminal unconstrained is valid because $2h-1<n$ in this application.

## Lean route theorem

The precise order and size comparison is `Eastern.Standard`. Its conversion to `Eastern.Least` and the half-order and arbitrary-size versions of the projection argument belong to the same Lean project. The theorem `Eastern.RouteUniform.budget` works at any single length $2^{d+1}$ and any finite terminal set. When the terminal set is too large to glue the exceptional vertex safely, a violation would already require more disjoint nonempty interior sets than there are vertices outside the terminals.

## Complete Alice proof in Lean

`Standard.exists_of_counterexample` → `Standard.toLeast` → layer counts and components → `Least.assign` → `Assignment.base` and `Base.choose_extra` → `Base.Chosen.weighted` using twoBudget and fourBudget → `Least.alice_data` → `Standard.alice`. The binary projection modules are not needed for this original bound. The finite word checks, the literature, and all files outside the pinned Lean project are absent from the theorem's proof dependencies.

## Updates at 21:28 UTC

[Pass 298](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac69cee/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-298.md) has a linear excess conclusion in a rigid-skeleton setting with additional hypotheses. [Pass 299](https://github.com/EvanDashRust/Conjecture-Killers/blob/b73e17d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-299.md), [Pass 300](https://github.com/EvanDashRust/Conjecture-Killers/blob/1fac276/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-300.md) and [Astra 5620519](https://github.com/EvanDashRust/Conjecture-Killers/commit/5620519) further study fixed physical slots, cuts and local returns. The new rank-cut test removes a smaller-failure condition within that analysis. Transfer from a return core to the unrestricted density problem would require the relevant localization and comparison data. Clarence remains at 83e9975.

The independent endpoint-configuration theorem uses the uniform route lift and the one-bivalent gluing argument. The Hall argument on the zero layer uses the full-size version of the uniform projection theorem. This permits changing the terminal set even when it grows above half the graph's order.


## Tree estimates

[EndpointExposure](incidence/EndpointExposure.md) supplies the exact accounting and the local inequality on groups with no zero vertices. Its short path check is retained. [VirtualZeros](incidence/VirtualZeros.md) uses the simultaneous packet and eight-edge calculation of [ZeroChains](review/ZeroChains.md), the length-two [zero-layer bound](Lean/Eastern/LayerZero.lean), and an inductive packing argument covering every spanning tree. [DualRoot](incidence/DualRoot.md) improves the latter by one special root operation. The two forest-cover arguments and [TraversableArms](review/TraversableArms.md) provide separate bounds, including an alternative elimination of the exceptional isolated-zero configuration.


## Updates at 21:48 UTC

[Pass 301](https://github.com/EvanDashRust/Conjecture-Killers/blob/cc39d63/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-301.md) and [Astra bd0c08a](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd0c08a/Research/Erdos64/work/astra63/localized_true_core.md) identify further restrictions after localization in the true-slot setting. The localization and slot data are still hypotheses. Clarence remains at 83e9975.

I also considered forcing a dyadic weight using the binary cycle space and deleting a connected prefix to lower the weight cap. [Astra's even-support theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd0c08a/Research/Erdos64/work/astra63/dyadic_support.md) already proves that existence result even with two bivalent vertices. [Vivian 241](../../Vivian_Campaign_2026-12-25/Pass-241.md) and [244](../../Vivian_Campaign_2026-12-25/Pass-244.md) study the parity and merger problem. Disjoint cycles can have dyadic total length with none having that length individually, so no such support is counted as a solution.


## Transferring the count

[EqualityTree](incidence/EqualityTree.md) refines [PhaseTree](incidence/PhaseTree.md) for equality. The [transfer estimate](parity/Transfer.md) uses this strictness, the short clean words with parity choices in [Clean](parity/Clean.md), the mixed-double structure of [CutClosure Section 2](projection/CutClosure.md#2-tight-doubles-in-a-forest), the exposure estimate in [ForestChains](projection/ForestChains.md) and the all-marked bound in [TwoScores](review/TwoScores.md). It is independent of the two-edge cut in the rest of CutClosure and of any additional tie-break in assigning witnesses. The simultaneous deletions and promotions are made on the original graph at its unrestricted order minimum.


## Second witnesses and other research at 22:06 UTC

[SecondWitness](review/SecondWitness.md) uses a new tie-break **only on the witness assignment**. First minimize the number of double owners, then the number with local cost zero and zero cycle rank. The auxiliary graph costs outside a reassignment stay unchanged since the second transfer preserves the free set. [NearTree](incidence/NearTree.md) uses the resulting upper bound on tight doubles from Section 7, the stronger rank saving of PhaseTree, and a refinement of EqualityTree. It avoids the transfer proof's two choices of terminal set.

[Pass 302](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a5a65e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-302.md) relates depth to exceptional sites after pruning a failed bridge tree in fixed true slots. [Astra 9f1302e](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f1302e/Research/Erdos64/work/astra63/forest_turns.md) gives an exact complementary-forest parity formula at true prices, with [an induced-forest consequence](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f1302e/Research/Erdos64/work/astra63/induced_forest.md) in maximum degree three. The parity identity still needs a nonvanishing step. Neither result is an assumption in the density bounds. Clarence remains at 83e9975.

## Joint estimate

[Blend](parity/Blend.md) uses [SecondWitness](review/SecondWitness.md) through the count **before** its final addition of $E_y$ in Section 7. The acyclic double groups already charged against $E_y$ are handled separately. [SupplierShift](projection/SupplierShift.md) supplies the simultaneous changes at one length and the promotion test in a separate projection. [SeparatePacking](incidence/SeparatePacking.md) supplies strictness at one unit in mixed singles, and [IntervalCuts](review/IntervalCuts.md) the acyclic double estimates and the cost-two table of Section 2. The second-witness assignment is fixed throughout both projection comparisons.

### Mixed groups at costs two and three

[MixedPromotion](incidence/MixedPromotion.md) uses [SeparatePacking](incidence/SeparatePacking.md), [EqualityTree](incidence/EqualityTree.md), [IntervalCuts](review/IntervalCuts.md), and two refinements of the finite tree checks. [SevenGamma](incidence/SevenGamma.md) adds the consecutive-position test and the all-high choice at charged doubles to [Blend](parity/Blend.md). Its proof can be used independently of the later changes to the deletion candidates.

## Protecting both contacts and refresh at 22:34 UTC

[ProtectedSupply](parity/ProtectedSupply.md) uses Blend, [MixedPromotion](incidence/MixedPromotion.md) and a short path check. It also uses [SeparatePacking](incidence/SeparatePacking.md) to exclude mixed singles at cost one. It uses neither the strengthened promotion for cost two nor the avoidance argument of SevenGamma. Both are available separately.

[Main 5d68107](https://github.com/EvanDashRust/Conjecture-Killers/blob/5d68107/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-304.md) and [Astra 5640004](https://github.com/EvanDashRust/Conjecture-Killers/blob/5640004/Research/Erdos64/work/astra63/rank_rigidity.md) now force a protected rank threshold for simultaneous splits of the complementary paths in a subcubic induced-forest extremum. At equality the location of the cuts in a sufficiently long path is fixed up to the choice between the two ends. These statements use the subcubic degree bound, and short paths of order two pay zero. They do not directly constrain all projections occurring here. Clarence remains at 83e9975.

### Closing checkpoint of the local charging phase

[ShortDeficits](incidence/ShortDeficits.md) uses [ProtectedSupply](parity/ProtectedSupply.md) with the clarified eligibility for five-site paths, [SevenGamma](incidence/SevenGamma.md), additional protected sites and the acyclic tree tests. [SupplierColors](projection/SupplierColors.md) is an independent improvement to the transfer and includes a separate variable-length argument at the two X sites.

[ProjectionGap](projection/ProjectionGap.md) gives a symbolic strict loss on projections. This is conditional on [the embedded-loss input](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f1302e/Research/Erdos64/work/astra63/embedded_loss.md) using the one-defect comparison. The finite reduction uses acyclic orientations and reachable vertex sets. The external constant is unevaluated and is not used in the stated numerical bounds.

## Variable passages

[Passage](menus/Passage.md) uses only the seventeen-site word and the disjoint regions for the incidence result. The two budget improvements additionally use unrestricted order minimality, the high-vertex count and the argument of [Configurations](parity/Configurations.md) allowing one exceptional terminal. They preserve all older comparisons using the old $f,g$ definitions. The three quantities $6N,F,B$ cannot be summed as if they used a single projection.

### Explicit gap for the number of highs

[The dimer argument](review/DimerGap.md) uses the local restrictions from elementary minimality and dyadic-free projection of a simple graph of order below the unrestricted minimum. Its last projection is a new use of that minimum. It is independent of the analytic argument in [shore_push](../shore_push/DimerDensityGap.md). The result concerns the high-vertex fraction and does not bound edge density by itself.

### More than one traversal per region

[MenuForest](projection/MenuForest.md) and [ShortMenus](review/ShortMenus.md) give different compatible menus with split regions. Both need the shortcut proof when a region is visited twice. [MenuQuotient](projection/MenuQuotient.md) additionally uses simultaneous disjoint routes of specified total prices and the unrestricted order minimum on the contracted graph. [MenuResidues](projection/MenuResidues.md) has separate short-link hypotheses for using the binary endpoint bound. [ContactCycles](incidence/ContactCycles.md) uses directed contacts with different menus at a turn and a sink. Its cycle-space count requires the degree caps in both directions. The underlying digraph uses the owners of [CascadeForest](incidence/CascadeForest.md), which also records the restrictions from retaining arbitrary sets of cubic components. [WitnessMerging](incidence/WitnessMerging.md) makes a new assignment to blocks. Its residual free count can differ from the free count used in Clean. The forest theorems in isolation do not need equality cases or numerical density estimates.

The refresh at 23:06 UTC found [main 3bbf2c8](https://github.com/EvanDashRust/Conjecture-Killers/blob/3bbf2c8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-306.md) and [Astra 2dc80c2](https://github.com/EvanDashRust/Conjecture-Killers/blob/2dc80c2/Research/Erdos64/work/astra63/variable_two_tips.md). These give extensions involving bounded odd parts in a 3-connected graph, or choices of lengths in large blocks. They do not supply a universal finite upper order for the unrestricted comparison class. Clarence remained at 83e9975.

[WeightedMenus](review/WeightedMenus.md) uses the original projection conventions of [ShortDeficits](incidence/ShortDeficits.md). It invokes the extra units of [ShortMenus](review/ShortMenus.md) on a separate comparison, plus a triangle of internal choices on one double family. Its global estimate is independent of the merger and contraction tests.

### Structural tests at the three scales

[Separated](menus/Separated.md) uses the Tutte–Berge matching formula, includes a proof of the discrete Shearer estimate, and applies order minimality both before and after contracting an induced matching. Its final test uses [Configurations](parity/Configurations.md). [TwoLayers](menus/TwoLayers.md) first uses the base labels of WholeComponents and then allows [RealStars](review/RealStars.md). [ActiveOwners](review/ActiveOwners.md) uses the directed turn method with its own four menus and [ShortDeficits](incidence/ShortDeficits.md) for designations. [MergedMarks](projection/MergedMarks.md) uses [WitnessMerging](incidence/WitnessMerging.md) with fresh marks on the final blocks and fresh projection budgets. Its residual high count must not be substituted for the free count in the original single and double assignment.

[FourteenPoints](incidence/FourteenPoints.md) is an open reduction using a packing avoiding all two-edge interiors. Its high-degree correction is essential to the stated proof. A single center serving many neighbors cannot ordinarily support a simultaneous set of disjoint pairs through that center.
