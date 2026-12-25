# Pass 147 — Complete repeated-contact reduction for all weak order-14 square poles

**Restricted structural progress, not a resolution of Erdős #64.** Passes 145–146 excluded particular first-square N6 families in a true minimum host if their four residual ports are completed by independent old connectors. This pass broadens the local analysis to *all physical order-14 first-new-square six-port modules whose selected two consumed boundary labels have exact turn S with max(S)-2min(S)<=1*. It proves a complete repeated-contact absorption and obtains a smaller simple minimum-degree-three comparison graph under the independent-connector hypothesis; it does NOT prove all dyadic comparison cycles lift. The latter gap is genuine and an explicit negative control is included.

## 1. Complete active four-port signature family

A first-new-square output of degree6 and order14 must be built by the pattern 3344, with two ordinary order-one S modules and two order-six Q4 modules. The only other compatible degree pattern 3335 has order at least16. The order-six Q4 full signature is unique (verified in Pass 146) and has the explicit physical representative already in the archive. All possible ring choices and path systems are therefore represented by considering two S copies and two such Q4 copies in their two cyclic arrangements, with every ordered choice of the Q4 connector labels.

Enumerating 88 safe assignments, and every unordered exterior pair with turn surplus max-2min<=1, produces **116 designated weak-turn instances, 17 distinct canonical active four-port signatures**. Canonicalization is by all permutations of the remaining four labels and includes all six single-turn menus and all three matchings' exact length-pair menus for vertex-disjoint paths. Port labels of the chosen weak turn are no longer active. This retains joint matching information for the *actual physical residual ports*; it is not obtained solely by pooling all single menus.

The exact signature family, count of each profile and selected turns, and a physical representative for each are in [Weak14ResidualData.json](Weak14ResidualData.json), replay [Weak14ResidualReplay.js](Weak14ResidualReplay.js). The selected turns are precisely the 11 order-14 weak menus from the preceding frontier; the two families previously excluded are among these 17 signatures. The enumeration was executed independently of the earlier first-square single-turn projection.

## 2. Repeated-contact tests: all absorptions form a matching

Assume the four active ports of every such weak module are consumed by direct links between active weak ports, or by contacts to pairwise disjoint independent modules from the OLD corrected connector catalogue, all connector ports consumed, with no connections between the independent connector modules. Previously consumed selected ports can participate in other parts of the physical host, which are not used here.

The following tests were performed on the 17 complete active signatures and the full old degree3/4 connector signatures, using the exact single-turn sets of higher-degree connectors where sufficient:
- Direct edge within one weak module: six apparently safe menu pairs from the condition that turn+1 misses powers, but ALL six contain a length-one internal path. Any such direct edge would repeat an existing edge of the physical simple graph, so no valid direct self-link.
- Repeated contact with a degree>=5 connector: **zero** single-turn combinations of (weak turn)+(connector turn)+2 missing all powers.
- Triple contact of a weak module with one degree3/4 connector: tested all actual selected triples and connector permutations, 62,424 comparisons, zero compatible triple profiles. Thus no connector can attach to the same weak module three times.
- One weak module doubly attached to two different connectors: 24 combinations of compatible separate double turns on disjoint residual pairs. For each, both alternative cross pairings of two disjoint weak-module paths are enumerated. Their length sum plus the two connector turns plus four actual interface edges always contains a dyadic. Zero compatible simultaneous doubles.
- A Q4 connector doubly attached to two weak modules: examine its full actual state, not just pooled single masks. Of 36 old Q4 states, only five have any eligible double-contact turn, and none has two disjoint eligible port pairs. (The one state with two eligible pairs has those pairs meeting at a port.) A degree-three connector cannot have two disjoint pairs either.

All double contacts therefore form a **matching between weak modules and old degree-three/four connectors**. This is stronger than the selected {5,6} family alone and includes the actual simultaneous-path obstruction on the weak-module side. The direct edge argument uses physical simplicity, not the invalid supposition that every arithmetic mask containing length one can be glued by a new simple edge.

## 3. Exact absorption census and smaller simple graph

Merge every such double contact. The old weak active degree was four, the old connector degree is three or four, and two physical interface edges are now internal. The merged active degree is consequently three or four, with two active ports of the original weak module and one or two of the absorbed connector. The two previously consumed selected-turn ports remain outside the active interface.

Apply the exact generic two-link matching-signature composition of the earlier catalogue to every safe oriented combination of a weak signature and old connector state. Output full active signatures, not just single turns. The exact result:

| Absorbed connector degree | Ordered allowed merges | Canonical complete states | Role-labelled states | Single-turn masks | Physical order range | Minimum full-extrema surplus | Maximum gap |
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|360|22|24|24|15–17|1|5|
|4|108|26|30|32|20–30|4|6|

Role-labelled states retain the distinction between the two remaining weak-side ports and the one/two former connector-side ports. All 48 canonical resulting signatures and 54 role-labelled signatures are in [Weak14ContactData.json](Weak14ContactData.json), with one source pair for each role-labelled result. The combined exact replay [Weak14ContactReplay.js](Weak14ContactReplay.js) reruns the old Q4 catalogue, contact tests, and absorption. The native scan and merge were executed, and the standalone wrapper syntax checked.

Now form the auxiliary graph J retaining each unmerged weak module (degree4) or merged weak+connector module (degree3/4), and every remaining independent connector (degree3 or higher). Direct links between the module-class vertices may be original direct links or former single physical links of an absorbed connector; all such links have physical cost one. **Do not suppress singletons at this stage.**

Every module-class vertex retains its stated active degree. No loops can be introduced: original direct self edges were forbidden, and a former connector contact back to its own absorbed weak module would have been a triple contact. Remaining independent connectors attach only to the weak-side residual labels (former connector-side labels attach to another weak module), so any repeated connector contact would already have been absorbed. Finally there are 79 distinct active single-turn masks across the unmerged and merged repertoire. For all 3,160 unordered pairs of these masks, the sum plus two actual direct-link edges contains a dyadic. Thus even parallel direct links created by absorption between two module-class vertices are impossible.

Consequently J is a finite simple graph of minimum degree at least three. If the original physical host is a true minimum-order counterexample, J has fewer vertices (each unmerged or merged module-class vertex represents at least fourteen actual vertices), so minimality forces a dyadic cycle in J. This is a genuine reduction, but not yet a dyadic-lifting theorem for all its cycles.

## 4. New exact direct-edge consequences

For unmerged weak signatures, pool the exact active turn masks plus one direct connector edge and take inclusion-minimal masks. There are nine masks, and **every one of their 45 unordered pair sums contains length sixteen**. Thus if a simple direct-only quotient cycle through unmerged weak modules has length k a power of two, pair up its k physical turn-plus-one masks; choose length16 in each pair, giving 8k, a physical dyadic. Therefore the direct-edge subgraph induced by unmerged weak modules is 2-degenerate in a true minimum host: any subgraph of min degree three would have smaller order than G and thus a dyadic cycle. In particular the entire weak-order-14 family (allowing all seventeen signatures mixed) cannot be completed by direct edges alone in a true minimum counterexample.

For the absorbed module repertoire, the shifted turn masks have nonnegative full-extrema margin and maximum gap <=6. Pooling yields 16 single masks and 13 minimal two-mask sums. Every pair sum has a contiguous run of width at least five and surplus at least zero. Adding all other shifted turns maintains a full qualifying interval. Therefore **any simple direct-edge quotient cycle using only absorbed modules is impossible**, without needing minimum-order comparison. Their direct-edge subgraph is a forest.

These checks are reproduced in [Weak14DirectProjectionScan.js](Weak14DirectProjectionScan.js). They do not say that arbitrary direct cycles mixing absorbed and unmerged modules lift, or that the subgraph with independent connector vertices can be ignored.

## 5. Countercontrol: singleton-only incidence forest does not generalize

The earlier Pass146 singleton suppression rooted a forest and dropped one contact at a distinct child module. It cannot be automatically applied to the seventeen weak profiles. One of the real weak-module representatives has selected formerly consumed turn {3,6,7} and residual turn [7,11]. The actual 14-vertex module has 15 simple cycles with lengths {3,5,6,9,10,12,13,14}, none dyadic. Put two copies and two independent singleton connectors into an alternating square, choosing that residual turn on each weak module. The exact crossing cycle spectrum is
```
4+[7,11]+[7,11]=[18,26].
```
The 30-vertex physical graph has ten exterior labels, four of them the previously consumed selected-turn labels, six left active in this local control. Direct exhaustive physical cycle enumeration confirms 1,054 simple cycles with lengths {3,5,6,9,10,12,13,14,18,19,20,21,22,23,24,25,26}, none dyadic. Its complete actual adjacency, ports, and source signature are in [Weak14SingletonSquareWitness.json](Weak14SingletonSquareWitness.json); the direct projection replay checks the complete cycle spectrum.

Thus unlike the two particular weak families of Pass146, the entire order-14 weak family can admit an actual singleton-incidence C4. Do not silently apply the old singleton-forest or global scale-transfer lemma to these states. The pooled unit arithmetic for all active profiles has genuine dyadic-cycle avoidance masks, so the open obligation is to use the actual incidence structure, select additional absorptions/surgery, or prove more refined cycle-scale conditions. The unrestricted Erdős problem remains open.
