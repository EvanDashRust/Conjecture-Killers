# How many distinct rigid labels a binary cluster forces

Use the pure bridge setting of [failed depth projection](failed_depth_projection.md), the partial common fold of [retained labels](retained_labels.md) and the distance conclusions of [retained distances](retained_distances.md). Let U bound the length of a unary run. Prune each branching failed site to exactly two failed children, with no decoration required at a pruned branching site. At each unary site retain one suitable decoration. At a terminal failed site retain its chosen W and its rigid D or R end. Represent R with the extra bare site and both its incidences. Apply promotion to this finite footprint including every such chosen decoration. In particular each high terminal leaf keeps its actual rigid label.

## A full binary subtree

Use a fresh terminal copy for every occurrence of every retained label, joining it by its final bare edge. In the bare tree thus obtained any two different occurrences of a label d have the same absolute depth. Let v be their last common ancestor. If a different retained label e occurs under v, it lies on one of the two sides of v. The distance from this occurrence of e to the d occurrence on the same side is strictly smaller than to the other d. Indeed the corresponding last common ancestor is strictly deeper on that side. This contradicts the fixed pair-distance assertion. This proof needs the binary choice of bare children at v. At a unary site an activated rigid decoration can be the second bare direction, and the extra R site has just one rigid endpoint.

Consequently a **full** selected descendant subtree whose two directions contain d has no other retained label. If there are at least three failed leaves in that subtree, keep d as a single actual vertex and the remaining fold at its fresh apex z. All chosen tree sites have full degree except possibly the root, which has at least two. The actual d has degree at least three from the failed leaves. The apex has full degree from their W decorations, which have no retained incidences. The R sites have their V incidences as well. All other decoration interiors have full degree. Simplicity and dyadic avoidance follow by restriction of the partial fold. This contradicts the available one-defect comparison. Thus among failed leaves of a fully exposed subtree each label occurs at most twice, and \(2r-1\) leaves suffice to force r distinct retained labels.

## A cluster without a fully exposed continuing branch

Fix \(r\ge 2\). Put
\[
        b=(2U+3)(r-1)+1,\qquad c=1/[4b(U+1)].
\]
In the suppressed binary tree mark leaves high when \(Q>2^{2^{ch}}\), using their original depths h. The tall-node argument in [failed depth projection](failed_depth_projection.md) gives, outside negligible records, a node with a path of b binary steps from it whose **entire b side subtrees** are exposed through level \(2b\) from that node and have only high leaves.

Indeed call a node tall at remaining height at least b. If it has at most one tall descendant exactly b steps below it, follow a path to that one if present, or to any descendant at level b otherwise. No side subtree has a tall descendant at level b. Each side ends by level \(2b\). On trees with no required configuration, each such tall node therefore has a low leaf in the next \(2b\) levels. At binary depth ib the count \(n_i\) of tall nodes satisfies
\[
                 n_{i+1}\ge 2n_i-O_b(|C|2^{i/4}).
\]
Here the price projection of all low leaves uses \(h\le(ib+2b+1)(U+1)\). Dividing by \(2^{i+1}\) and summing gives \(n_0=O_b(|C|)\). The minimum leaf depth tends to infinity, so all remaining trees have tall roots.

The finite footprint now includes the chosen spine and all the indicated side subtrees, with no continuation needed at the final spine site. Its order is bounded as a function of b and U. Apply the partial fold and distances to it. Choose one leaf in each side subtree. If d occurs in more than one such chosen leaf, the last common ancestor argument forces every participating side subtree to have no other retained label. Each then has at most two failed leaves by the full-subtree comparison. It has at most one branching site, and at most U unary sites on each of its at most two successive unary stretches along a root-to-leaf path.

The true distance from a spine departure to its chosen d, including the step into its side subtree and the final rigid cost one or two, belongs to \([2,2U+4]\). The absolute d depth is fixed and the spine departure depths strictly increase. Thus d occurs on at most \(2U+3\) departures. The b choices supply at least r distinct actual rigid labels even when the continuing branch was not exposed. No bound on the order of a W decoration enters this argument.

More generally the same counting works with any fixed upper bound H on the number of failed leaves in a full monochromatic subtree and any integer range \([d_-,d_+]\) for a chosen terminal's distance from the departure into such a subtree. Replace \(2U+3\) by \(d_+-d_-+1\) in b. If a bare step between distinct selected branch sites has length between one and E, H is finite and unary stretches have length at most U steps, then the crude upper bound \(d_+\le E H(U+1)+2\) suffices for rigid ends of cost at most two. One must still justify binary geometry at branching sites and the full-degree comparison for the new objects.
