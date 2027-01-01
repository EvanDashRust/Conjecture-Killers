# Pass 789 — Close the singleton-terminal prefix by a complete local merger audit

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 788](Pass-788.md) showed that the singleton-terminal escape of a globally least cubic bipartite radius-six candidate requires at least three short mandatory mergers at depth four. We now show that **none** of the possible six-jump singleton terminal intervals can extend even through that shallow merger prefix with three such mergers. The contradiction occurs before forming ordinary outside layer-five sinks; no unknown-order graph census is performed. This is a genuine exclusion of the singleton case, conditional on the established two-defect/three-pole comparison screens used by Pass 788.

## 1. Exact starting intervals

Let a be the cubic bipartite center, with sole layer-six site v. It has three inward neighbors W at depth five. Each W has exactly one outward incidence (to v) and degree three, so has two inward neighbors. The a-to-v actual shortest-path interval therefore belongs to the \(d_Z=3\) rows of [Pass 786](Pass-786.md). Those rows describe the two or three U sites at depth one, the one or two interval X sites below each U at depth two, the central Y sites at depth three, and all six Z sites at depth four below the three doubled W groups. The full interval is downward-closed for every site except a: all its actual inward incidences are within the displayed interval.

We regenerate the **1,500** labelled representatives of precisely these rows by the already proved bounded interval grammar (choosing central Y records and rejecting every actual new C4/C8/C16 via literal paths). This is finite local geometry, not enumeration of arbitrary graphs on up to some guessed order. Every possible actual singleton terminal supplies at least one such representative. The fixed geodesic interval need not be the entire graph.

Complete layers one and two of the full graph deterministically: the cubic root has three distinct U-neighbors, each with two outward X-neighbors, and all six X are distinct since a common X would yield a square through the root. Embed the interval U groups in the first listed root-neighbor slots, and its X labels in the corresponding group slots, permuting root groups and sibling labels if necessary. Add the missing U/X sites and their actual tree edges. This covers all possibilities: no other inward edge to any layer-two vertex is possible (C4), and there are no same-layer edges in a bipartite graph. The new sites are outside the terminal interval by construction; if any had a geodesic continuation to v, it would already belong to the specified interval. The other interval edges stay untouched.

## 2. Exact options for new mergers at layers three and four

We use the actual mandatory jump theorem [Pass 784](Pass-784.md), which forbids a power-of-two jump in any two-or-more-parent vertex. At depth three any actual multiple-parent merger is root-free, jump three, with distinct inward X sites in distinct U branch groups (otherwise C4 through their common U). It has two or three parents. At depth four any actual merger must have jump three and nearest mandatory ancestor one of the U sites, since jumps two and four are forbidden. Since this ancestor is nonroot and the graph cubic, the full jump-three interval theorem of Pass 784 gives exactly two merging parents Y. Both Y have unique inward X, those X are distinct and both belong to the same U group. These are necessary physical conditions even for an exterior merger whose outward edge does not lead to v.

Consequently the new layer-three sites with multiple parents may be enumerated as stars on any two or three available X slots, with distinct U labels. The new layer-four mergers can be enumerated as two-parent stars on any two available unique-inward Y's whose own X are distinct but in the same U group. No pure-three layer-four merger is possible. In either layer, each proposed group uses a fresh actual new vertex, and we enforce full maximum degree three throughout. When a new star is added, any newly formed simple cycle uses two edges incident to that new vertex; it is forbidden exactly if an actual old path between these two parents has length 2,6 or14. The check for C4/C8/C16 therefore uses literal paths rather than a surrogate label or truncated distance.

Two distinct new multiple-parent stars cannot have the same parent set (two shared parents would make C4). Thus the multiple-parent stars can be selected from the finite candidate list in increasing fixed order, including the option to stop. Every possible actual set of them is retained regardless of the order in which its real vertices were originally named. Ordinary one-parent stars are then simply fresh separate children using remaining outgoing capacity; at that step they cannot create any cycles.

## 3. Independent merge-only prefix audit

For each of the 1,500 starting profiles:
1. Enumerate all possible new two-parent and three-parent layer-three stars whose actual X capacity and U branch conditions permit them. Test literal C4/C8/C16 on addition. **Do not use the Pass 788 layer-three excess bound \(e\le2\)** in this audit.
2. At every surviving possibility, complete all remaining X incidences with private unique-parent Y sites, one fresh site per remaining slot, giving the entire actual layer three.
3. Using the actual inward structure of those Y sites, enumerate every possible set of new layer-four two-parent stars outside the known interval. Test literal C4/C8/C16 for every addition. Track the exact number of layer-four mergers, including those already in the interval. There is no need to complete one-parent layer-four children or farther sinks: the third-merger condition must already be satisfied here in any parent graph, and deleting unconstructed sites cannot manufacture a forbidden cycle in the constructed prefix.

This is a **bounded physical prefix audit on the fixed interval**, not a census of every complete graph of radius six. In particular no full unknown-order graph enumeration is used. All candidate stars have explicitly existing parents in completed preceding layers. The completeness of the local augmentation follows from the inward closure of the geodesic interval: no new outward incidence from an exterior site can enter the interval at a deeper layer, and every new deeper site must be outside the interval and be grouped by its actual set of parents.

The independent audit gives a stronger result than anticipated. In **every** one of the 1,500 initial profiles, no new exterior multiple-parent star at layer three survives; every missing X slot must lead to a fresh unique-parent site. At layer four no set of new mergers reaches three total. The per-profile maximum merger counts from the complete prefix audit are:

| U sites | doubled X groups | profiles | max mergers 0 | max mergers 1 | max mergers 2 | max mergers ≥3 |
|---:|---:|---:|---:|---:|---:|---:|
|2|1|6|0|0|6|0|
|2|2|144|0|0|144|0|
|3|0|6|6|0|0|0|
|3|1|84|24|48|12|0|
|3|2|264|0|240|24|0|
|3|3|996|384|576|36|0|
|**Total**||**1500**|**414**|**864**|**222**|**0**|

The maxima zero/one/two here concern the permitted prefixes only, not existence of any complete cubic graph. Across all profiles there are 30,000 initial layer-three star proposals (counting capacity refusals), zero accepted new multiple-parent stars, 21,294 layer-four pair proposals, and 1,824 accepted individual pair additions in the explored subset trees. None reaches a third merger.

Separately, replay the full sequential layer-slot grouping (including explicit one-parent stars as options rather than adding them only after multiple-parent choices). This traversal uses the already proved singleton requirements \(e\le2\), \(m_4\ge3\) of Pass 788, and prunes only when not enough remaining parent slots could bring the layer-four total to three. Group the available outgoing stubs by taking the least unfinished parent, and trying all possible additional distinct parents of its new child. For multiple children of the same least parent use nondecreasing additional-parent keys; this is a naming convention only and covers every actual incidence partition up to renaming new sites. At layer four attempt only the physically licensed two-parent groups above. If the prefix could complete with at least three mergers, layer-five sites would be pure-three sinks in the singleton case; the code retains that completion step but never reaches it. The independent traversal uses 40,104 recursion calls and 79,602 candidate groups, of which 1,320 close C4, 14,514 close C8 and 26,664 close C16. No initial profile is aborted and **no layer-four completion satisfies \(m_4\ge3\)**. This confirms the merge-only audit by a different layer grouping and literal path implementation.

The [deterministic native replay](check_pass_789.js) regenerates the 1,500 exact interval seeds, performs both independent prefix traversals, and prints the [receipt](check_pass_789.txt). Local label symmetry among root-neighbor groups and their two children is legitimate because the missing sites have no edges until exposed. No pruning approximates a shortest-path crossing by a virtual edge; all refutations inspect actual finite literal graph paths.

## 4. Conclusion and precise limitation

Pass 788 proved the necessary lower bound \(m_4\ge3\) for the singleton terminal branch via the penultimate-layer power-two projection and the three separate legal repairs. That deduction used the archived two-defect circumference-through-40 and connected three-pole through-25 computer-assisted screens as stated there. The independent bounded local prefix audit above gives the incompatible upper bound \(m_4\le2\), even without its later arithmetic bound on layer-three excess. Consequently the singleton terminal case cannot occur under those comparison inputs.

Together with the nonsingleton exclusion in [Pass 787](Pass-787.md), we get:
\[
 \boxed{\text{A globally least cubic bipartite radius-six counterexample
       must contain at least two actual root-free jump-six mergers
       on its terminal sphere.}}
\]
This is an exact removal of the singleton alternative, not an unrestricted radius-floor advance. The surviving multiple-terminal case may have interval W sites with unique inward parents and outgoing neighbors to other terminal sites, so the doubled-W singleton profile restrictions cannot be reused there. In particular its root-free mergers need not have the same geodesic interval, and the interaction of two actual jump-six intervals is the next problem.

This pass connects the previously proved shallow mandatory-merger obstruction to a literal bounded radius prefix. It does not claim that all globally least counterexamples are cubic or bipartite, or that radius six has now been excluded even in that restricted class. The two-defect and three-pole comparison inputs remain separately computer-assisted; no complete Lean proof of the whole deduction is claimed. Native Dot compute only.
