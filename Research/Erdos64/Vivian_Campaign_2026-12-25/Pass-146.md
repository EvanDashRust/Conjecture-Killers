# Pass 146 — All independent old connectors are excluded for the narrow N6 family in a true minimum host

**New restricted minimum-host theorem, not a solution of Erdős #64.** Pass 145 left the mixture of old Q4 connectors with direct and ordinary connectors unresolved. This pass closes that entire mixture for the specific 14-vertex, six-port first-square family with selected turn {5,6}, under the hypothesis that its four remaining ports are completed using direct edges and independent old-catalogue connector modules. It also extends the fixed N6 witness to every first-new-square N6 module with that selected narrow turn. The proof uses minimum-order comparison with a smaller ordinary simple graph of minimum degree three; it makes no assumption that arbitrary unweighted contractions preserve dyadic lengths.

## 1. Exact narrow N6 family, not just one representative

The complete first-square turn projection of Pass 144 shows that the exact menu {5,6} does occur at degree six, but **only at physical order 14**; the corresponding bit mask is hexadecimal 60 in [NewSquareMenus-6.json](NewSquareMenus-6.json). It does not occur in the old degree-six turn list. A degree-six output of a single square must have input degrees summing to 14. Its compatible old degree patterns are 3335 and 3344. The first has physical order at least 13+1+1+1=16. The second reaches physical order 14 only with two ordinary order-one singletons S and two order-six Q4 modules.

The full corrected old Q4 catalogue has precisely one signature of order six. Its actual representative Q is in [Square22PoleWitness.json](Square22PoleWitness.json); direct enumeration of its single-turn and disjoint-pair signature matches the canonical order-six state under a port permutation (two alignments were found, [2,1,3,0] and [2,3,1,0]). This was checked using the full 36-state Q4 replay, not assumed from the module's order. Any one- or two-path system in a literal ring restricts in each constituent to a vertex-disjoint system of paths matching some of its boundary labels. Full Q4 signatures determine those length sets exactly; the physical representative may therefore be used for this calculation.

There are two cyclic placements of the two S and two Q copies, up to cyclic reversal/rotation. Enumerate both and every ordered pair of connector labels on each Q. There are 88 safe ring assignments, and four designated unordered exterior turn pairs of exact menu {5,6}. In all four, the remaining four ports split uniquely into two 2-element sides, relabelled (2,3) and (4,5). The same-side turn in both cases is
```
A = {2,3,4,10,11,12}.
```
There are just two cross-turn profiles, each common to all four cross pairs:
```
B  = {5,6,7,8,9,10,11,12},
B' = {4,6,7,8,9,10,11,12}.
```
For either variant and either matching joining the two sides, the exact possible sums of two vertex-disjoint cross-turn lengths are {10,11,12}. For B the individual length pairs are {5,6} x {5,6}; for B' they are (4,6),(4,7),(4,8),(6,4),(7,4),(8,4). In particular the sum 10 is available even in the B' variant, although (5,5) is not.

See [N6NarrowFamilyReplay.js](N6NarrowFamilyReplay.js) and [N6MergedDoubleContactData.json](N6MergedDoubleContactData.json), including explicit physical representatives of both variants, orientations, and direct simple-path/disjoint-system checks. The subsequent proof is valid with any mixture of these two narrow signatures.

## 2. Setting of the completion theorem

Let G be a true minimum-order finite simple graph of minimum degree at least three with no dyadic cycle. Suppose it contains a nonempty collection of disjoint narrow first-square N6 modules, with their chosen {5,6} turn labels consumed by earlier links. Assume that the other four ports of each N6 are completed by a mixture of:
- direct edges between residual N6 ports;
- independent actual old connector modules, each of degree 3,4,5,6,7,8 or 10 in the corrected old catalogue, with one actual edge from each connector port to a residual N6 port.

All such residual ports are consumed, connector modules are mutually disjoint and disjoint from the N6 modules, and newly added connector modules have no other contacts. The earlier connections through the two consumed narrow-turn ports, and other portions of G outside these modules, are not used in the proof. In particular there may be extra structure in G. We prove no such completed collection can occur in G.

## 3. Absorb every double contact

For a connector route, either a direct edge or the actual turn of an old connector with two interface edges, combine its cost set with one of A,B,B'. The complete old turn scan (Pass 145 plus the B' variant check) again has exactly two individual masks lacking a dyadic: both use A with an old Q4 turn of {1,5,6} or {1,5,6,8,9}. A direct edge joining two residual ports of one N6 is impossible by A containing length3 and B/B' containing length7. Thus the only possible repeated contact of an N6 with an independent connector is two edges to such a special Q4 pair, using one complete same-side A pair of the N6. Three contacts are impossible (some pair is a cross turn).

The full Q4 signature replay has just two states possessing the special turn: the order-eight state and the order-ten state, each with exactly one eligible unordered pair of ports. Hence a Q4 cannot double-contact two distinct N6 modules.

An N6 likewise cannot double-contact two distinct Q4 modules: its two sides would be used up. In either residual variant, choose two disjoint cross paths of total length10, and a path of length1 in each Q4's selected special turn. With the four distinct interface edges this is a physical simple cycle of length 10+1+1+4=16. Thus all double contacts form a matching between actual N6 and Q4 modules.

**Merge each such matched pair into a single expanded module H.** Keep the two previously consumed N6 narrow-turn ports out of consideration. H has exactly four active residual ports: two on the remaining N6 side, two on the remaining Q4 side. Every active port has one physical connector to the outside. The absorbed double pair is now internal. No two different N6 copies are identified. There are two H orders, 22 and 24, depending on the Q4 special state.

The exact four-residual-port menus of H are obtained by the standard two-link composition. For same-side endpoints, take the local single turn union the detour through two disjoint local segments, the opposite module's chosen turn, and two links. For opposite-side endpoints, take the union of the two one-link traversals; no other odd number of the two intermodule links can be used by a simple path. The disjoint local systems are read from the full Q4 signature and the actual narrow N6 two-path sums. The result for the B variant, common across all 16 possible special-state and link-port orientations, is:

| H order | Same N6 side | Same Q4 side | Cross side |
|---|---|---|---|
| 22 | {2,3,4,10,11,12,13,14,15,17,18,19,20} | {2,3,4,6,7,9,10,11,12,17,18,19,20} | [8,20] |
| 24 | {2,3,4,10,11,12,13,14,15,17,18,19,20,21,22,23} | {1,4,5,6,8,9,11,12,13,14,19,20,21,22} | [9,22] |

For B' the same-side turns are identical (the disjoint cross-turn sums remain {10,11,12}), and the cross intervals expand to [7,20] or [8,22]. The displayed B-case sets are therefore *contained* in all corresponding H turns, sufficient for every subsequent physical length witness. This projection uses the full actual Q4 pair-disjoint signature, not the single-turn list alone.

The full Q4 replay and narrow-family orientation computation are preserved in [N6MergedDoubleContactReplay.js](N6MergedDoubleContactReplay.js); the native calculation was run, and the standalone wrapper syntax checked.

## 4. Suppress singleton connectors while preserving minimum degree

Before absorption, consider only N6 vertices and actual ordinary singleton S connector vertices, with the incidence edges between them. This is a forest. Any cycle would use distinct N6 modules and singleton connectors of physical cost2. A cross B or B' turn plus2 provides, respectively, a contiguous interval [7,14] or [8,14], of width at least six and surplus at least -2; every other possible residual turn plus2 has gap at most6 and nonnegative full-extrema surplus. A qualifying interval therefore persists and yields a physical dyadic. If all turns are A, for k occurrences the exact sum is the union [4k+8j,6k+8j] (0<=j<=k); k=1,2,3 directly contains a power, and k>=4 gives a contiguous large interval. Repeated contacts of an S connector with one N6 have already been excluded by the one-turn test.

Absorbing special Q4 double contacts does not identify different N6 vertices, so this singleton-incidence forest remains a forest on ordinary N6 and expanded H vertices.

Root each nontrivial component of the singleton forest at an N6/H vertex. Every S connector has a parent module and two child modules. Select one of its child modules, delete that incidence from the auxiliary graph, and replace the other two incidences and the S node by one virtual direct-like link of physical cost2. Each child module has a unique parent connector in the forest, so each N6/H loses **at most one** active incidence. Every replaced singleton is used in at most one such link. The dropped incidence is not deleted in the physical graph; it is simply not used in the auxiliary comparison graph.

After this step, the real connector vertices that remain are ordinary nonsingletons of degree three or higher, or old degree-four-and-higher connectors not absorbed. Every surviving real connector attaches to N6/H only via one physical edge at each port. Direct-like links between N6/H vertices are of two kinds:
- cost1 (original direct residual edges, or former Q4-to-N6 contact edges whose Q4 has been absorbed);
- cost2 (the virtual links through selected independent singleton connectors).

Every N6/H vertex had four active incidences before singleton suppression and loses at most one. Every surviving real connector retains its degree >=3.

## 5. The smaller comparison graph is simple

There are no self-links: an original direct edge cannot join an N6 to itself; a former Q4 contact joining an expanded H to itself would be a third incidence between the absorbed Q4 and that N6; a suppressed singleton joins distinct N6/H vertices since its original contacts were distinct. No surviving real connector has two edges to the same N6/H: those from its N6 side would have been an absorbed Q4 double contact, and the Q4 side of an H contacts only N6/H vertices, not surviving connector vertices.

Finally consider any two parallel direct-like links between the same two N6/H vertices. The two internal residual turn masks and the two link costs (total 2,3 or4) define a physical simple cycle, since each link is a distinct physical edge or traverses its own independent singleton. An exhaustive exact scan of the nine lower-bound turn types (A,B,B', and the three H types for each of orders22,24), for all 45 unordered pairs and three total costs, finds a dyadic in **all 135 cases**. This uses the actual residual turns for ordinary N6, and the guaranteed contained sets displayed above for H. Therefore no such parallel links exist in a dyadic-free host.

The auxiliary graph J is thus finite, nonempty, simple, and of minimum degree at least three. It has strictly fewer vertices than G: each ordinary N6 or expanded H vertex represents at least 14 physical vertices; the other surviving real connector modules are replaced by one vertex each; the singleton connectors used as virtual links are suppressed. True minimum-order comparison implies that J contains a simple dyadic cycle.

## 6. Exact dyadic scale transfer for the full mixed connector case

The remaining issue in earlier Pass 145 was whether the dyadic auxiliary cycle lifts. The absorption and singleton suppression performed above change the exact attainable weight sets enough to close this issue.

Take a simple dyadic cycle of J of length m=2k>=4. Connector vertices (the surviving independent actual connector modules) are independent, adjacent only to N6/H. Let a be the number of direct-like edges on the cycle and b the number of surviving real connector vertices, so a+2b=m. Thus a is even. For each real connector visit group the preceding N6/H internal turn with the connector's actual chosen turn and its two physical interface edges; this gives one length unit for two graph edges. For every direct-like step take its preceding N6/H turn plus its cost1/2, and pair the a direct-like steps arbitrarily into a/2 units. All choices within units and between units live in distinct N6/H and real connector modules or distinct suppressed singleton copies, so the exact arithmetic sums lift to a physical simple cycle. Pairing for arithmetic need not follow their cyclic order. There are k units, and k is a power of two.

The complete unit pool comprises:
- any of the nine N6/H lower-bound turn types + actual surviving connector turn +2 (all old degrees, excluding the ordinary singleton);
- the sum of any two direct-like step masks, with each of the nine turn types and each cost1 or2.

Its exact inclusion antichain has 21 masks. Exhaustive calculation of *all* distinct sums of two and of four such masks gives 175 and 2,418 masks respectively, with these properties:
1. Each two-mask sum contains a dyadic length.
2. Each four-mask sum is a full contiguous interval of width at least 32.
3. Each single retained mask has max successive gap <=5 and extrema (u,v) satisfying v>=16, u<=25, and 2v>=5u-16.

The scan in [N6FullConnectorScaleReplay.js](N6FullConnectorScaleReplay.js) uses the actual corrected turn data and the merged residual profile table, and verifies all properties by exact integer masks; the exact antichain is also archived in [N6MergedDoubleContactData.json](N6MergedDoubleContactData.json). This calculation was run natively. Inclusion-minimal masks suffice because each physical unit's actual cost set contains one of the retained masks, including where H cross menus were conservatively narrowed to the B-variant subset.

If k=2, property 1 gives an immediate physical dyadic. Otherwise k>=4. Choose a retained subset mask for every actual unit. The first four sum to a contiguous interval of width at least32. Adding all remaining masks preserves contiguity by the gap bound. The resulting interval [L,U] satisfies
```
U >= 16k, L <= 25k, 2U >= 5L-16k.
```
If L<=16k, it contains 16k. If L>16k, the latter inequality gives 2U>64k, i.e. U>32k, and L<=25k<32k. It then contains 32k. Both are powers of two, and the chosen length lifts to a physical simple cycle of G. This contradicts G's dyadic-freeness.

**Conclusion.** No such completed collection of narrow order-14 first-square N6 modules can occur in a true minimum counterexample, regardless of the mixture of direct edges, independent old ordinary connectors and independent old higher-port connectors. This closes the specific mixed-connector obstruction left in Pass 145, including its singleton contacts and repeated Q4 contacts. The result is conditional on true minimum-order comparison and on the fixed narrow-module completion hypothesis. It does not rule out arbitrary new-square signatures, components joined to one another outside this repertoire, arbitrary exterior surgery, or arbitrary cubic graphs that lack this structure. Nor does it prove that a global minimum counterexample must contain such a completed collection. The unrestricted Erdős problem remains open.

## Next structural target

The order-14 weak turn {5,6} was the source of the simplest infinite high-only ring countercontrols. Its full old-connector completion is now impossible in a true minimum host. The remaining challenge is to force a completed narrow family, extend the contraction/scale-transfer method to other first-square high signatures, or use these constraints within a more general actual bounded-core reduction. Do not treat the local control or the excluded host family as a complete proof.
