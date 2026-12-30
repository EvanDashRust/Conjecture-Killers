# Bare cycles before the first nontrivial marks

30 December 2026 UTC. A physical extraction for [the rooted-tree test](binary_leaf_prices.md). This is a necessary condition at a surviving four-step prefix. It does not assume that arbitrary intersecting graph paths can be unfolded into an honest tree.

## Rooted branch

Take a bare through subexpansion E as in [the large-prefix argument](three_step_return.md#3-a-separate-donor-near-the-old-return), with poles a,b. Every edge is on a simple a,b path. All open interior stars are present in the original opening, with missing incidences restored to a common folded apex z in a simple dyadic-free test. At each internal **bivalent** of E select one whole restoration, a direct bare edge to z if that is used, or an actual nonbare slot or genuine single-joint terminal piece with full internal degrees. Denote the latter bivalent positions by T. All interior resources used are private except at z. Nonbivalents need no decoration here. Assume the degree at b in E is at most two. This holds under the [congruent pole bound](large_gcd_service.md#through-expansions-and-their-pole-incidences) for every expansion of a prefix with difference gcd greater than two.

Suppose E meets the prescribed return only at a and possibly b, where a is an internal position of the return. We allow b also to be private off the return. Assume \(T\ne\varnothing\). In the congruent setting this is automatic if E has through maximum at least four: otherwise every internal bivalent sees z directly, so [zero-exception clean strands](clean_strands.md) would make E a path of at most three steps.

Let C be the component of a in \(E-(T\cup\{b\})\), and put
\[
                      r=|E(C)|-|V(C)|+1.
\]
For fixed absolute constants \(\epsilon,c>0\) and large R the following holds:

* If every approach in C from a to a first T site, including the final bare edge to T, has length \(d\ge R\) and that site's actual folded maximum at most \(\epsilon d\), then \(r\ge c\log_2 R\).

In particular no forest before the first nontrivial marks can support this alternative. The result counts the number of independent cycles only, with no claim that they are mutually disjoint.

## Proof

Choose a spanning tree of C rooted at a. For each omitted edge of C attach one dummy leaf at each end. For each edge to b add a dummy leaf at its C end. Thus there are at most \(2r+2\) dummy leaves. At every edge to T add a leaf recording the corresponding actual T vertex. There is at least one such leaf, by taking a through path via a T vertex and stopping at its first such vertex. A T vertex is recorded at most twice since it was bivalent in E.

All internal vertices except possibly the root have either at least two children or a direct edge to z. Indeed every incidence of an old vertex of C is represented. A vertex having just one child had degree two in E, with its chosen direct restoration. The root may be unary without a direct edge and can simply be ignored in the ancestor tests, at loss of at most a constant factor. The only artificial sites are leaves. On ignoring all dummy leaves and selecting at most one copy of each T vertex as a **tested** leaf, every pair of tested root paths has an actual tree union in E; their leaf arms are disjoint off z. Every one-child test vertex off the root is real. We may take two colors for the T copies and test one color at a time. No disjointness is needed between these two tests.

Split mass equally at every branch as in [the tree argument](binary_leaf_prices.md#2-weight-and-ancestor-tests), even toward dummy leaves. Each selected real terminal restoration has a unit pair and its entire price count is at least a fixed positive fraction of its maximum by the full two-pole test after pruning leads. These estimates hold for the chosen decoration with the labels merged in this particular fold. Thus for the real leaves at depth d satisfying the small-maximum hypothesis, the proof of [the variable-color bound](binary_leaf_prices.md#4-unbounded-price-classes) gives total mass at most
\[
                    O(d^{-\log_2(8/3)}+d^{-3}
                           +\epsilon^{\lambda\sqrt d}).
\]
The constants can be chosen independently of the tree. The level exclusions are only about paths to their class of tested leaves, so dummy and other-color leaves cause no error. The upper bound on the total mass of real leaves is therefore \(O(R^{-.3})\).

In any tree with at most k dummy leaves and at least one real leaf, that mass is at least \(2^{-k}\). For an induction, let q child subtrees contain no real leaf and at least one more child subtree contain a real leaf. Each real-bearing child subtree contains at most \(k-q\) dummy leaves. The fraction of real-bearing children is at least \(1/(q+1)\ge2^{-q}\). Induct on height and average the child masses, including the case \(q=0\). Consequently \(2^{-2r-2}\lesssim R^{-.3}\), proving the statement.

## Use

Apply [the radial restriction](four_return_activation.md#5-a-stronger-radial-restriction-by-dropping-the-margin) at \(R=V_{j+7}\) and with its constant chosen above \(1/\epsilon\). Every real leaf arm uses one fixed bare approach from the root and a full restoration, thus satisfies the hypotheses there when these were imposed on the prefix. For each surviving record, every available choice of E of this kind must have the indicated cycle cost before reaching its first nontrivial bivalents. This concerns actual bare subgraphs with the stated contact geometry. It does not bound arbitrary branched regions using only the count of remote attachments.
