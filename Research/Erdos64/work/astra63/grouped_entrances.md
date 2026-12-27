# Recovering disjoint passages after grouping entrances

This is a finite path-packing lemma. It addresses a problem with assigning an exact pair to one entrance class. A passage through the class may need to use the rest of its patch. Two disjoint paths in the grouped graph therefore need not lift disjointly as they stand.

## Setup

In an undirected graph G with terminal set T take mutually vertex-disjoint connected patches of at most k sites, missing T. Assign the vertices of each patch to classes, at most k per patch. Replace the patch by a star with one leaf per class and a new central vertex. Each original edge not wholly in a patch is retained with its identity, using the appropriate leaf for every endpoint in a patch. Ordinary vertices outside patches and all terminals are unchanged. Parallel edges are harmless. We use paths with distinct T ends and no T interior.

**Lemma.** If the grouped graph has r vertex-disjoint T paths each visiting some star center, G has at least \(r/k\) vertex-disjoint T paths each passing through a patch between two **different** classes. Within each used patch the pair of contact sites can be joined by any chosen simple internal path. Patches used on different output paths are disjoint as entire sets. There is no bound on the lengths of the original paths. We assume \(k\ge2\).

## Proof

Keep just the r paths with every retained exterior edge labeled by its original sites. In their union identify all visits to any one patch to a single node. Discard the star edges. Thus each individual visit now pairs two exterior edges at that node, with their original class labels. In this auxiliary multigraph the \(2r\) terminal ends are leaves, ordinary internal sites have degree two, and patch nodes have degree at most \(2k\). Every class occurs in at most one visit, by the original vertex-disjointness and simplicity. In a visit through the center the two used classes occur just once each. An ordinary bypass without use of the center pairs two incidences of one class.

Every simple path between two terminal leaves in this graph has a visit between different classes. Otherwise each of its steps at a patch must take the unique original continuation through the same leaf, and at an ordinary site it also has to continue on the original path. It would be an entire original path with no visit through a center, impossible. This remains true even if the identification made the original path a walk visiting a patch repeatedly.

Take a spanning tree in each component. There are at least two terminal leaves in it, since each retained component contains an entire original walk. Root at one terminal. Repeatedly take a deepest vertex whose surviving descendant set, including the vertex itself, contains at least two terminals. If this is not the root, each child subtree contains at most one terminal, so at most \(2k-1\) are present there. Join two and remove that descendant set. If it is the root, precisely two remain and we join them and stop. Any final single leftover terminal is charged once to this component's first path. Thus at most \(2k\) terminals are paid per path. This gives the claimed number, counting the \(2r\) original terminal leaves. Each output path visits each used patch just once and no other output path meets it. Restore every exterior incidence and join the two actual sites inside each such patch, doing nothing for a repeated contact at a single site. The output is simple and the variable visit is real.

## Use with exact partners

In the [variable two-tip setting](variable_two_tips.md), take patches in the reference return core off the terminals. Suppose each is 2-connected and carries an original large successful attachment at one of its sites, with maximum tending uniformly to infinity, or a bounded off-core failed connector to such an attachment. Use one class per exact pair of sites, and singleton classes for other sites. This is a partition since a site has at most one exact mate by the [parallel decomposition](finite_side_entry.md#fixed-sites-of-a-finite-block). If a nonbare slot occurs, every pair has two prices by a through path using that slot. Thus distinct classes always have a bounded positive change.

The packing number r in the grouped graph is \(o(m)\). Indeed on each output path designate one variable visit. Its two arrival sites differ. Use the actual intervening choices and all true slots on the two approaches. The bounded difference follows from a nonbare slot if present, and otherwise by two different bare passages at the designated visit. The W base reaches an internal site of a maximizing through passage by a bounded connector inside the patch with the stated off-core continuation. The [preliminary access check](variable_patch_cut.md#a-preliminary-access-check) makes the connector bare outside a negligible family. The other output paths avoid that entire patch. Thus [the two-tip theorem](variable_two_tips.md) applies.

Consequently the grouped graph admits an \(o(m)\) transversal of all such center visits by [the marked-path theorem](long_access_cut.md). One may delete the whole original patch of any hit gadget at bounded cost. The transversal conclusion concerns the **grouped graph**. A path in G can project to a walk and a center visit can be lost when simplifying that walk. A claim about survival in a recomputed core still needs a separator argument.

## Why a separate argument is necessary

Take two disjoint hexagons with sites \(p_i,q_i\) respectively, indices modulo six. Attach leaves a,b at \(p_0,p_3\) and take just these two leaves as terminals. Join \(p_1\) to \(q_0\) by an edge and \(p_2\) to \(q_1\) by a two-edge path with fresh middle. This actual graph is simple and dyadic-free. The original cycles have length six, and every other cycle uses both links and has price
\[
                3+\{1,5\}+\{1,5\}\in\{5,9,13\}.
\]
Every edge is on an a,b path. In particular a simple such path can visit the second patch just once, from \(q_0\) to \(q_1\), with prices 1 and 5 between these sites.

Use both hexagons as patches, pairing the three sets of opposite sites in each. These are precisely the exact classes in those patches. After grouping, both terminal leaves see the **same** class at the first hexagon. The only simple terminal path has two edges and visits no center at all. Thus the issue with the reverse direction exists even for a dyadic-free graph entirely covered by terminal returns. The control has degree defects and no large successful attachments. It is not a counterexample to a stronger geometric claim involving that extra information.

## Control

See [the finite enumeration](check_grouped_entrances.py) and [receipt](check_grouped_entrances.txt). This checks the new recovery step, independently of any graph-price theorem.
