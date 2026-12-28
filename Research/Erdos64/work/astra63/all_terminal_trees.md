# A gap forces a central block, at every contact count

**Finite theorem.** Let X be a finite simple 2-connected dyadic-free graph of order strictly below the [one-defect minimum](terminal_comparison.md#exact-reduction) N. Two specified sites s,t are bivalent and all others have degree at least three. Suppose the simple s,t path lengths have a gap with some value at most L, some value at least \(L+G\), no value strictly between, and
\[
                                   G\ge2L
\]
for positive integers L,G. Let S be the union of all simple s,t paths of length at most L. In a component Y outside S use the graph on Y and its contacts in S containing just the edges incident to Y. In its vertex-block incidence tree take the minimal subtree joining the contact sites.

Then at least one of the following occurs.

1. Some **nonbridge block node** has at least three incident directions in such a subtree. We call this a central block. Each direction leads to a contact, possibly one which is a vertex of the block itself.
2. Some ordinary two-terminal block P in these subtrees has no full interval \([\ell,2\ell+1]\) in \(2+A(P)\), where \(A(P)\) is the true through menu between its two indicated terminals. Such a P is a strictly smaller ordinary body than X.

Thus under the smaller-singleton hypothesis of [Vivian 354](https://github.com/EvanDashRust/Conjecture-Killers/blob/a22c2f81b0b85655ca0e5a4aa5c86aa3a47fe92a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-354.md), **no entirely tree-decomposable exterior can produce the gap**, irrespective of the number of contacts. This also applies at a least-order failure of the singleton test. The hypothesis concerns every smaller constituent used. It is not licensed by availability only on an aggregate of several of them.

The proof uses the [contact budget with missing stars](damaged_pair_cover.md), including its cited site-deficit estimates. It keeps a disjoint family of *short* portions of the actual trees. Some contacts may be discarded, and the chosen portions need not reconnect the core after a vertex deletion. No positive proportional excess or hypothesis on relative sizes of contact sets is needed.

## The real trees

The [low-core proof](proper_pair_trees.md#applying-the-obstruction-to-the-actual-core) shows that S is induced and connected, has diameter at most L and circumference at most \(2L\), and contains no high s,t path. Thus the exterior is nonempty. Every component Y has at least two distinct contacts, and every path between distinct contacts with nonempty interior entirely in Y has length at least G. Every vertex and edge of S belongs to a low s,t path.

Suppose neither outcome holds. We detail the [terminal-tree reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/a22c2f81b0b85655ca0e5a4aa5c86aa3a47fe92a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-354.md). In the contact subtree each contact is a leaf. Deleting that contact leaves the remaining contacts joined through the connected Y. Every block node lies in the subtree. Otherwise the portion hanging away at a single site, with that site included, is dyadic-free below N and full except possibly at the attachment. If it is a leaf, prune it, leaving only its neighbor possibly deficient and then still of degree at least two. This is a forbidden one-defect graph. A leaf on the incidence tree representing a site internal to a retained block is of course kept inside that block.

A nonbridge block P has exactly two route sites in the subtree. All its other sites have their full degrees, since a further contact or branch there gives a third direction. Both route sites have degree at least two in P. If either degree were larger, P would violate the comparison below N. Thus P is an ordinary body. It is strictly smaller than X, since it includes at most two core sites. If S has just two sites, its edge st already uses one incidence at each of the two bivalent ends, so neither can belong to a nonbridge block outside S. The assumed passing test on P gives a raw through interval of excess at least three, where excess means upper endpoint minus twice lower endpoint. This follows by subtracting the two ordinary leads from both endpoints.

Represent each such block by a single edge between its two route sites and each bridge by its real edge. Suppress maximal chains of bivalent internal sites in the resulting tree. The new tree has exactly the contacts as leaves and every internal degree at least three. An edge is now either bare of cost one or supplies an interval of excess at least one. Indeed, in a chain with k nonbridge blocks the number of real bridges is at most \(k+1\), since two consecutive bridges at a suppressed site would give an original bivalent off S. The combined excess is therefore at least \(3k-(k+1)=2k-1\) when \(k\ge1\). All shared vertices within a chain cost zero. All sums on a tree path use independent actual choices in private blocks, with no contact in the interior of a leaf-to-leaf path.

A two-leaf tree gives a single nonbare edge, since Y is nonempty and a proper passage has an interior site. Keep this resource with its two contacts. Its through interval has excess at least one.

For \(L=1,2\) the core has at most three sites by square exclusion: there is at most one length-two path in addition to the possible direct edge. If \(L=1\) only two contacts are possible. If \(L=2\), three contacts form a star in the reduced tree, and no pair can have two bare arms since \(G\ge4\). The true pair intervals then all have nonnegative excess, as does the two-contact case. Keeping all these resources passes the three tests of [the proper-pair theorem](proper_pair_trees.md#a-more-general-covering-obstruction), by projecting paths after a core deletion as in that proof. This is impossible.

Hence take \(L\ge3\). In particular a leaf-to-leaf path of at most four tree edges is never all bare, since its actual minimum is at least \(G\ge6\).

## A packing of short stars

Use weight \(+1\) on each nonbare edge and \(-1\) on each bare edge as a lower bound for its excess. In a reduced tree with at least three leaves we choose vertex-disjoint subtrees. Each is a star with arms of one or two edges leading to original leaves. Extra unused edges at any site are ignored. Each chosen star must have at least two such leaves. For an arm to i write \(A_i\) for the sum of its edge weights. A star is one resource and its value is
\[
                             w=1+\sum_i A_i .
\]
Each arm which is not all bare has \(A_i\ge0\), and a nonbare direct arm has \(A_i=1\). At most one arm in any star is all bare, since two would give a short bare leaf-to-leaf path. We prove that, if u leaves are omitted,
\[
                             \sum w>2u.                         \tag{1}
\]

Let I be the tree induced by internal sites and let \(k_v\) count the leaf neighbors of v. Divide I into B with \(k_v\ge2\), U with \(k_v=1\), and D with \(k_v=0\). If I has one site, keep the entire star. It has weight at least \(k_v-1>0\). Otherwise
\[
                                |B|\ge |D|+2                   \tag{2}
\]
because every leaf of I is in B and every site of D has degree at least three within I.

* On each component of \(I[U]\) of order at least two, take an inclusion-minimal edge set meeting every site of the component. Such a set exists, since there are no isolated sites. Each of its edges has a degree-one end in that set by minimality, so it partitions the sites into stars, allowing a single edge. At each of these centers retain its own leaf and all the leaves of the spokes, via their intermediate sites. The value is at least zero. A bare direct arm gives minus one and all other arms are nonnegative. A nonbare direct arm gives one and at worst a single two-step arm gives minus two.
* Assign each remaining singleton of U that has a neighbor in B to one such neighbor. At every site of B retain all its direct leaves and all those of its assigned singletons. Its value is at least \(k_v-1\). Indeed a bare direct arm loses two compared with all direct arms positive. If instead a two-step arm is all bare it costs two, with all the direct arms positive.
* Each still unassigned singleton of U has at least two neighbors, all in D. While some D site has at least two such unassigned neighbors, form a star centered there using **all** of their leaves via those neighbors. Its value is at least minus one. Mark those neighbors assigned. If this takes j centers, each of the u remaining singletons has at least two **unused** D neighbors, and no two singletons still left share any such neighbor. Hence \(j+2u\le |D|\).

All resources are vertex-disjoint inside this tree. Their values sum to at least \(|B|-j\ge2u+2\), proving (1). No upper degree or bound on the number of leaves appears.

## Closing with the core

For a chosen star the price between contacts i,j includes an interval with lower endpoint \(\ell_{ij}\ge G\) and excess at least \(a_{ij}=A_i+A_j\). This is at least minus two, because at most one arm is all bare and every arm has at most two edges. Take exactly this excess by truncating the upper endpoint. The interval is nonempty since its lower endpoint is at least six. For a two-leaf tree take \(a=1\), so its contribution to the budget is two.

Each resource uses a set of physical blocks and bridges disjoint from those of every other resource in that component. In particular different retained sites in the reduced tree represent different original sites, and an internal site of a kept chain meets no different kept chain except at an indicated pole. Across original components, only core contacts may be shared. Thus a simple listed circuit using at most one pair per resource realizes **every** tested sum as a simple physical cycle, including a pair of parallel passages if those are tested. No path is asked to use two different turns at a common tree center.

Each bivalent of S other than s,t had an exterior incidence by fullness in X. If unlisted now it costs at least one omitted leaf in some component. Thus \(z\le\sum_Y u_Y\), where Y here ranges over the original components. The positive two-leaf contributions and (1) give a total value strictly greater than \(2z\), since the exterior is nonempty. This contradicts [the damaged contact budget](damaged_pair_cover.md#hypotheses). It proves the theorem.

## Remaining implication

For any specified large-gap body in which the smaller two-lead tests are justified, the target is now a genuine 2-connected block with at least three contact directions. Arbitrary branching by shared sites, however large, cannot substitute for that block. This theorem neither supplies the required prices through such a block nor forces a wide gap in every first failing singleton. The order test on X and the simple-cycle realization of the chosen passages are both necessary to this proof.

## Reproduction and review

Run the [star checker](check_tree_stars.py) and [circuit checker](check_damaged_pair_cover.py) with Python 3.10 or later and assertions enabled. The [star receipt](check_tree_stars.txt) records 7,006,799 tests on reduced trees with two through eight internal sites. These clip each direct leaf count to two and record whether one such arm is bare. Further arms in B must be nonbare and increase its value. In 17,148 tests at least one leaf is unassigned, and 174,321 tests use the two-unit shortfall. The minimum surplus over twice the omitted count is two. A separate test covers a single center. The [circuit receipt](check_damaged_pair_cover.txt) tests the actual budget inequality in synthetic cases. The [independent read](damaged_pair_audit.md) checks the tree and cut arguments, which remain written mathematics under earlier inputs.
