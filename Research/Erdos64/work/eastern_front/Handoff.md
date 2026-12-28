# Restart · 28 December 2026

The isolated branch `research/erdos64-eastern-unification-f4f6` descends from `55ced8d`. Read [Density](unification/Density.md) first. The 28/15 target is reached in the written argument. The unrestricted conjecture remains open. Run `bash unification/replay.sh` from this directory. The older restart notes below describe the parent branch.

[Tree repair](descent/TreeRepair.md) still needs an unavoidable deletion cut or a more general simultaneous replacement. A cubic minimum has no high owners to remove. For a separate interface to the logical minimum on main at Pass 404, see [the terminal count](unification/Pass404.md). A proof transferring a density contradiction between these two minima would need a new argument.

## Historical restart · 27 December 2026

Use branch `research/erdos64-eastern-front`, based on main a9e8ad0. Keep changes under this directory. Inspect local changes and refresh the three research heads before continuing. The [summary](README.md) and [verification record](Verification.md) distinguish proof from testing.

First checkpoint establishes Alice's estimate. To improve it, set $t=h+w-J$, the number of highs that were assigned no component. The identity forces $2t\le9q-n$ and small $a,x,y$ near equality. On the other hand, a high assigned one whole component has at most two contacts elsewhere. A four-edge projection on unassigned highs can also use two length-two legs via an assigned center, if their private interiors are free. Two disjoint four-edge legs through a single assigned center can give a length-eight route. Count these on separate projections and verify disjointness in each. A mixed cycle with no length calculation is inadmissible.

Next work is to quantify the simultaneous restrictions, challenge the resulting constants, and expand the graph-level Lean proof. Neither the cubic case nor the unrestricted conjecture is closed.

The marked-triple argument gives $285/151$. Alternative approaches can also reuse the free $L_2$ vertices left after an interior packing of a path of order two modulo three. Check that no new star at a removed high consumes a vertex already used in the retained projection.

Next refinement uses the flexible-label theorem. Assign witnesses to all components after deleting the high vertices, including components meeting the zero layer. The two components of a double witness must be counted in the same group when the owner is internal to a route. Use cycle rank of the entire cubic subgraph to relate the group count to $b-a$.

The [whole-component proof](WholeComponents.md) gives the $15/8$ bound plus twice the cubic cycle rank. Two independent checks found no defect. The next refinement can change the coefficient of $g_i$ from 3/2 to 1 with extra eight-edge choices on a fully marked path. Keep the base count on all terminals distinct from the marks on free terminals.

[StrictGap](StrictGap.md) realizes the improved length-eight cost. The surviving slack is controlled by free highs $t$, rank, unused label capacity, and positive-remainder losses. A near-saturated single path of order one modulo three with two dual ends costs at least one four-edge unit. The next useful direction is to bound unmarked sites by covering the marked triples and to exploit the two exterior contacts of short paths. Keep the repeated witnesses grouped.

The [endpoint argument](incidence/EndpointExposure.md) and [tree cover](projection/TreeCover.md) now give $58/31$. Use the exact slack identity in the former to approach equality. It forces small $x,D,L,k'$ relative to the order. Enlarge the eight-edge projection by permitting the owner as a terminal at cost two to bound the total number of disjoint marked paths of seven sites, even through the zero layer. Control that layer by the reserved ends.

[ZeroLayer](ZeroLayer.md) uses both ends of internal pieces and an eight-edge projection with the owner admitted as a terminal. [ZeroChains](review/ZeroChains.md) reaches $101/54$ by maximizing the extra end weight and using 7- and 5-vertex blocks with simultaneous marked triples. A natural next step is to sharpen the unmarked-site bound, to count forced exterior contacts, and to analyze the short clean singles tight in the bound. The ordinary cubic case remains open.

The [graph-level Lean proof](Lean/Eastern/Density.lean) of Alice's $17/9$ is complete and has passed a fresh-kernel replay. Use `Lean/verify.sh`. On adding roots in `Check.lean`, regenerate the two logs from the Lean directory and verify them again. Follow-up work can lift the stronger comparisons and packings to the general flexible route budget.

The [binary endpoint theorem](parity/Configurations.md) and the [zero-layer Hall theorem](Lean/Eastern/LayerZero.lean) are in the 65-root replay. The former is useful for odd cycles of local choices and four-terminal labels with one simultaneous perfect matching. The latter charges isolated zeros and, more generally, deficiencies in a bipartite copy of the zero layer against $x$. Consider these as additional independent projection budgets.


The $144/77$ proofs use sharper endpoint losses or a forest hitting set. [CoverEquality](projection/CoverEquality.md) combines the two into $187/100$ by analyzing the near equality cases of the hitting set. Its last pair argument handles a singleton zero with two unmarked adjacent sites, even when the two owner contacts lie on a single long arm. Next, count all unmarked vertices and all zeros together on a spanning tree.


[VirtualZeros](incidence/VirtualZeros.md) and [DualRoot](incidence/DualRoot.md) give $273/146$ and then $359/192$ via a finite packing calculation for arbitrary trees. Try approaching $43/23$ with the score $8P-13A-24W$ and its dual-leaf refinement. To break past it, look for extra costs on clean paths using the full set of terminals, or disjoint collections of eight-edge routes that also allow changing one owner into a terminal. Do not add disjointness requirements across independent physical lengths.


[PhaseTree](incidence/PhaseTree.md) proves the nonnegative local term $T$ and gives $43n-23e\ge6\rho+43\varepsilon$. [Clean](parity/Clean.md) adds the formalized binary projection method to the clean equality analysis. The main obstacle is now the joint realization of tight groups. Keep the exact identity $\sum(g-C-2w+\delta)=U+F-E$. A deficit at a length-five group has to be paid elsewhere. Its owner can often be removed at the cost of one four-edge label because its exterior contacts can be reassigned or protected. A group with $f=M-2$ can promote its owner at zero net cost. That owner may fill a hole in another group, forcing higher weight.


[Transfer](parity/Transfer.md) bounds $q$ by $35\Gamma$ with $\Gamma=43n-23e$. To lower the multiplier, charge both holes of the 17-site clean word when owners are promoted. The pseudoforest of promotion requests with at most one entering a target can be colored with three colors. A separate method is to delete both components of a double owner together with that owner, and control the exterior contacts of the new witness in two projections. Always check the assignment tie-break for that method. The $501/268$ proof does not need it.


[NearTree](incidence/NearTree.md) gives $\Lambda\le15\Gamma$, with $\Lambda=15n-8e$, $\Gamma=43n-23e$. Use the identity for $2\Lambda$ in its Section 2. A small number of exceptional configurations drives most of the local cost. Further options are to control their physical co-occurrence by changing terminals, or to eliminate them by testing the unused arms. The second-witness comparison includes a cost $J_i=(b_v-2)_+$ at doubles which must be retained even when changing the accounting.

[Blend](parity/Blend.md) gives $\Lambda\le3\Gamma$ and $61e+14\le114n$. The largest remaining terms in its local cost occur on positive-remainder clean singles of cost one and two, and mixed singles of cost two with $C=1$. Reclassify these by whether the four-edge count permits promoting an owner at no net cost. Near the new threshold the available slack at $E_y$ is relatively small, so if changing the weights, check the number of conflict colors as well as the local calculation.

The [74-root Lean replay](Lean/Replay.log) includes the finite saving in `Eastern.Standard.alice_strong`. The sharp two- and four-edge versions use a common saving $\min(3,m+1,2m)$ on $m$ terminals. The formalization of the later coefficients can use the same graph classes and the general uniform-route theorem.

[SevenGamma](incidence/SevenGamma.md) gives $299/160$ using a cost-two promotion argument on mixed singles. At cost two the table forces three or five marked seven-site routes in the larger cases. The promotions are available simultaneously. The remaining cases at costs three and four and the behavior of the exterior contacts govern the next reduction.

[ProtectedSupply](parity/ProtectedSupply.md) gives $327/175$ through more simultaneous requests. The critical value for this account is now $z/T=9$ or $8\Lambda\le18\Gamma$. For $71/38$ we need $8\Lambda\le16\Gamma$. For $28/15$ we need $\Lambda\le\Gamma$. Look at mixed groups with $T=3,4$ and at clean groups costing one. The independent promotions in Section 4 of ProtectedSupply have slack in $F$. A further test restoring holes at other targets could use this. The cubic case is still open.

## Structural phase · 22:44 UTC

The first phase is checkpointed. The [corrected $327/175$ proof](parity/ProtectedSupply.md) is at 9bda541, and [ShortDeficits](incidence/ShortDeficits.md) now reaches $71/38$. Arithmetic audit: $2\Gamma-\Lambda=71n-38e$ and $\Gamma-\Lambda=28n-15e$. Breaking $28/15$ requires going beyond the second comparison. The priority has changed to variable-length projections with independently realizable choices, incidence forests, virtual stars and deletion of arbitrary collections of cubic components. Avoid spending this phase on additional short-deficit tables.

[Passage](menus/Passage.md) verifies the five-site claim and gets a seven-site forest on positions $2,3,4,7,8,15,17$ from two different progressions. For the seventeen-site row in Clean this adds $N$ and $2N$ to the free four- and eight-edge budgets respectively. A formal center costs two and allows all pair passages at $2D$. A real center with radial $D$ and lateral $2D$ costs nothing. It is enough to realize every simple cycle, so these stars combine with binary endpoint configurations. Next search other groups and joint incidence constraints.

The incidence forest and $6N+1\le t$ from disjoint copies of the word are kernel-checked in [MenuForest](Lean/Eastern/MenuForest.lean) and [Seventeen](Lean/Eastern/Seventeen.lean). The finite witness certificate includes both 8 and 16 on all ten pairs. The next structural target is a budget for simultaneously realizing choices in overlapping regions by analyzing just the possible traversals on a simple cycle.

The [explicit dimer bound](review/DimerGap.md) shows how a cycle with an interval of prices can be handled even if the maximum price is less than twice the minimum. It uses a quantitative packing bound on differences and a random projection. Its numerical gap concerns the number of high vertices.

The split-forest and quotient arguments in [MenuForest](projection/MenuForest.md) and [MenuQuotient](projection/MenuQuotient.md) allow shared regions and short menus. [ShortMenus](review/ShortMenus.md) gives a second simultaneous palette and a positive four-edge gain at every cost-one single with two eight-edge units. [ContactCycles](incidence/ContactCycles.md) bounds the cycle rank on whole owners by averaging over even subgraphs. [CascadeForest](incidence/CascadeForest.md) combines both uniform projections on retained sides. [WitnessMerging](incidence/WitnessMerging.md) reaches $13/7$ when the number of cubic components is at least $h-1$. A further useful test is to remove owners in **both** projections while keeping their entire groups available for rerouting. At each two-contact site the first removed contact pays for the two-edge loss, the second for the four-edge loss.

[WeightedMenus](review/WeightedMenus.md) uses the gains of ShortMenus and a triangle of eight-edge choices to reach $1448/775$. This is a small global improvement. The main outstanding task is to bring the structural results to bear on the unrestricted ceiling. In particular $q=2h-p+\rho$ uses the **original** cubic component count $p$ regardless of how often the witness-merger rule is applied.

At 23:30 UTC the additional results include [Separated](menus/Separated.md), [TwoLayers](menus/TwoLayers.md), [RealStars](review/RealStars.md), [ActiveOwners](review/ActiveOwners.md) and [MergedMarks](projection/MergedMarks.md). A violation of $28/15$ now requires $9a+5x>2h+32\rho+88$. For higher-order projections keep the matching-contraction argument in mind. The unclosed [FourteenPoints](incidence/FourteenPoints.md) comparison needs control of a correction term at large centers. The incidence parity argument permits only one pair at an ordinary star, even when there are four or more available leaves. The structural direction is to control those centers with additional physical passages or exploit constraints on the residual assignment.
