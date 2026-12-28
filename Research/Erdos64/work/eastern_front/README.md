# Eastern Front · Erdős–Gyárfás

**Open.** Suppose that a nonempty finite simple graph of minimum degree at least three with no power-of-two simple cycle exists. Minimize its order $n$ first and its size $e$ second, over all such graphs.

**28 December checkpoint.** [Coordinated owner deletions](unification/Density.md) give $15e\le28n$ for the unrestricted minimum above. The argument uses [the direct deficit identity and dual-end classification](unification/FullDuals.md), [random losses on clean paths](unification/RandomLoss.md), conditional sampling at mixed groups, and a choice of which double owners to keep. This is a written proof with finite certificates. Run `bash unification/replay.sh` here for the new receipts. The [verification record](Verification.md) gives the scope.

[Exact tree repairs](descent/TreeRepair.md) strengthen the deletion test and include an example with no triangle in its two-edge projection. [Separator splittings](incidence/StarSplitting.md), the [joint incidence forest](incidence/JointCuts.md) and [cut flips](descent/CutFlips.md) give independent restrictions. The [Pass 404 comparison](unification/Pass404.md) bounds exclusive terminal counts under the logical atom hypotheses. None of these arguments rules out cubic graphs.

**Variable-length projection phase.** [Passage lengths and virtual centers](menus/Passage.md) verifies Alice's ten pairs at lengths eight and sixteen and proves a stronger incidence-forest theorem. For $N>0$ seventeen-site groups with $t$ free high vertices, $6N\le t-1$. The [graph-level Lean proof](Lean/Eastern/Seventeen.lean) includes the contacts, routes, and forest count. Virtual stars yield $F\ge N+2$ and $B\ge2N+2$ for the formerly tight groups. These restrictions are compatible with the density bound below.

**Earlier written theorem.** [Menu gains and reweighting](review/WeightedMenus.md) gives
$$
 2(1448n-775e)\ge210\rho+258j+1672\varepsilon+101L+231D_*,
 \qquad 775e+105\le1448n .
$$
Here $\rho$ is the cycle rank of the subgraph on cubic vertices, $j$ counts certain double owners with an extra deletion saving and $\varepsilon$ records a free high vertex. $L,D_*$ count families permitting extra four- or eight-edge choices. Use the witness tie-break in [SecondWitness](review/SecondWitness.md). This extends [the bound of $71/38$](incidence/ShortDeficits.md) and [the checkpoint at $327/175$](parity/ProtectedSupply.md) using virtual centers. These proofs include finite induction certificates over arbitrary trees. The Lean checks have narrower scope as specified in [the verification record](Verification.md).

**Complete Lean theorem.** [Alice's argument, reviewed and completed](review/AliceAudit.md) gives
$$
 3n+h\le 2e,\qquad 9e+23\le 17n,\qquad 4e+7h\le6n+nh.
$$
The [proof from standard minimality](Lean/Eastern/Density.lean) passed a [fresh-kernel replay](Lean/Replay.log). The [finite saving](Lean/Eastern/Terminal.lean) is now proved for every number of high vertices. Here $h$ counts the vertices of degree at least four. The replay covers all three inequalities from the graph assumptions. The exact identity in that file describes how much slack each of seven quantities contributes. The coefficient improves the [earlier $19/10$ proof](../reviewer/least_density.md), independently checked in the last section. The argument leaves the cubic case open.

* [Dependencies and comparison classes](Dependencies.md)
* [Reproduction and scope of verification](Verification.md)
* [Restart notes](Handoff.md)

Credit for the proposed $17/9$ argument goes to Alice. The underlying two-edge projection is also in Ducoffe–Dumitru, Lemma 3.5. The earlier campaign proof uses a second projection with three consecutive cubic vertices. The new choices assign witnesses to positive remainders, protect a contact at a double witness, and route through unused cubic vertices with no high neighbor.

## Private paths of length eight

The [marked triple proof](projection/MarkedTriples.md) improves the estimate to $151e\le285n$. A near-equality graph for Alice's count needs almost every high vertex to witness a different cubic component. This gives few outside contacts at each witness. Joining two four-edge routes at their common witness forces too many disjoint eight-edge routes on the remaining high vertices. The three uniform path lengths are tested separately.

## Later improvements

* [Changing the projection](incidence/Spokes.md) first gives $61e\le115n$ then $26e\le49n$. [An alternative](review/Flexible.md) accounts for all three choices of a pair in a single label.
* [A finite local check](projection/LocalProjection.md) gives $43e\le81n$. Two separate implementations exclude the residual cases.
* [Flexible local projections](projection/FlexibleProjection.md) give $17e\le32n$ without enumeration. [A separate combination](review/SecondProjection.md) uses shared low-degree charges.

* [Whole cubic components](WholeComponents.md) give $15n-8e\ge 2\rho$. An [independent proof](projection/FifteenEighths.md) pays for the two-edge projection slack and includes a seven-site path argument.
* [Counting positive remainders twice](StrictGap.md) uses these two results to pass $15/8$. Its four-edge labels allow three outer sites at a center in $L_0$.

* Two routes reach $58/31$. [Tree cover](projection/TreeCover.md) uses a packing and a hitting set in a forest. [Endpoint exposure](incidence/EndpointExposure.md) counts the unmarked sites by changing a tiling. Both rely on a small local enumeration. The finite statements have independent replays.

* A [projection through the zero layer](ZeroLayer.md) gives $85e\le159n$ by applying the forest argument to the zero vertices. [Direct chains](review/ZeroChains.md) instead retain marked packets while producing extra eight-edge routes, obtaining $54e\le101n$.

* [Endpoint losses](review/EndpointDeficit.md) and [a forest cover on the mixed components](projection/ForestChains.md) independently give $77e\le144n$, with different local counts. Combining them with the gap structure of a tight hitting set gives [the $187/100$ bound](projection/CoverEquality.md).

* [Traversable arms](review/TraversableArms.md) reach $230/123$ by keeping additional sites available for eight-edge routes. [Counting unmarked and zero-layer vertices together](incidence/VirtualZeros.md) gives $273/146$ by a finite-state packing argument on entire trees. Distinguishing a leaf with both kinds of contact gives [the $359/192$ bound](incidence/DualRoot.md).

* Two independent refinements reach $43/23$. [Two scores](review/TwoScores.md) changes the allowed seven-site paths when there are many unmarked sites. [Preserving the pieces](incidence/PhaseTree.md) instead tracks the original remainder assignments in the tree.
* [The clean paths at the threshold](parity/Clean.md) restricts each acyclic clean single group attaining local equality to 12 words. In the double groups only one pair of words escapes a new charge against the four-edge projection. The four-terminal parity configurations eliminate both residual single words of length thirteen.

* [Excluding local equality in each mixed single](incidence/EqualityTree.md) allows a [two-edge cut](projection/CutClosure.md) to reach $6607/3534$. [Comparing two choices of terminal set](parity/Transfer.md) gives $501/268$. Both improvements charge some groups which contributed zero to the first tree estimate. [Transfer audit](review/TransferAudit.md) reviews the simultaneous choices.

* [Removing both components and the owner](review/SecondWitness.md) gives $613e\le1146n$ and controls the number of double owners. [Refining the induction](incidence/NearTree.md) gives $337e\le630n$ by an incidence identity and a new obstruction for chains of 21 positions.

* [Separate packings at the two lengths](incidence/SeparatePacking.md) excludes cost one at every single group meeting the zero layer. [Intervals between arm sites](review/IntervalCuts.md) then reaches $329/176$. [Restoring the suppliers](projection/SupplierShift.md) extends the transfer argument to $157/84$ without this last exclusion.

* [A parity restriction on the unmarked sites](parity/Blend.md#3-parity-in-the-exposure-estimate) sharpens the tree argument. Together with a count of the exterior contacts used up by blocked requests and a second witness, this gives $114/61$.

* [Promoting the owners of mixed groups](incidence/MixedPromotion.md) and [protecting outer contacts](incidence/SevenGamma.md) give $160e+29\le299n$. The proof includes a rigidity argument for eleven consecutive positions on a path.

* [Protecting both exterior contacts](parity/ProtectedSupply.md) gives $175e+35\le327n$. A supplier at two targets can gain two units on deletion. One extra terminal can restore a triple in each of two groups.

* [An additional protected contact in mixed groups and the short deficits](incidence/ShortDeficits.md) give $38e+6\le71n$. This is the last local charging calculation of the first phase. [Supplier colors](projection/SupplierColors.md) strengthens the slack terms and proves a forest theorem on the two outside suppliers of a long path.

* [A finite high-vertex gap](review/DimerGap.md) yields $(3+2^{-10000000})h\le n$ by giving projected cycles intervals of realizable lengths. This is a separate bound on the population of high vertices.

* [Split regions](projection/MenuForest.md), [contraction](projection/MenuQuotient.md), [mixed residue rules](projection/MenuResidues.md) and [short menus](review/ShortMenus.md) constrain simultaneous realizations of the paths in the tight and cost-one tables. [Directed contacts](incidence/ContactCycles.md) bound the cycle rank of a second graph, on owners. [CascadeForest](incidence/CascadeForest.md) applies minimality to arbitrary nonempty proper collections of cubic components. [Witness merging](incidence/WitnessMerging.md) gives $p\le h+1$ for $p$ cubic components and $h>0$ and yields $7e\le13n$ when $p\ge h-1$.

* [Separated contractions](menus/Separated.md) give at most $23t/12$ independent links with all prices five through eight. [Two-layer deletions](menus/TwoLayers.md), [real stars](review/RealStars.md) and [active owners](review/ActiveOwners.md) constrain entire families of short components. The [merged block bound](projection/MergedMarks.md) shows that violating $28/15$ requires $9(h-p)>h+2x+7\rho+44$ for $p$ cubic components and $x=2h-|L_2|$.

Earlier independent routes and supplementary estimates are in [AllOwners](incidence/AllOwners.md), [DirectedAvailability](review/DirectedAvailability.md), [FortySeven](review/FortySeven.md) and [TightSpokes](projection/TightSpokes.md). They are research notes outside the dependency chain of the strongest estimate.

## New projection tools

* [Binary endpoint configurations](parity/Configurations.md) allow overlapping alternatives whenever every chosen endpoint pattern has a simultaneous realization. A five-cycle of choices pays twice the weight of a single route. A four-terminal pattern can pay three. The general budget and two parity certificates passed Lean kernel replay.
* [Changing the terminals](Lean/Eastern/LayerZero.lean) gives a Hall bound on the zero layer. When $h>0$, all but at most $x-2$ vertices of $L_0$ can choose distinct neighbors within that layer. In particular isolated vertices in that layer cost projection slack. This conclusion is also kernel-checked.

