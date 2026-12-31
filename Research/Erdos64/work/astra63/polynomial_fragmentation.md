# Polynomial vertex fragmentation with only small one-defect tests

31 December 2026 UTC. This gives a power bound in the deletion fraction in the setting of [one-defect fragmentation](hyperfinite.md), with a linear scale in the required finite comparisons. The proof uses no order comparison on the host. It uses the [polynomial path estimate](polynomial_nonbare_chains.md), the [mixed robust-link input](marked_dose_tail.md#2-a-finite-expanding-graph-input), the [small-side decomposition](pocket_torso.md#2-separate-all-small-sides-at-once) and the absolute projection bound of [marked girth density](marked_girth_density.md#4-passing-to-arbitrary-degrees). All constants are unevaluated. This is a written argument with separate finite checks.

## 1. Result

Let G be a finite simple dyadic-free graph of order n. Prescribe a set Z of sites including every site of degree below three. For an integer \(R\ge4\), a local witness consists of a subgraph on at most R sites outside Z, possibly with edges added from a set of its sites to one common vertex z. For each added edge its designated site had a G edge to the exterior of the original subgraph. The exterior ends can coincide or differ. Allow z to be new or already in the subgraph and allow no additions. Require at most R sites in the result, simplicity, no dyadic cycle, minimum degree two and at most one bivalent. A disjoint family refers to the original sites of its subgraphs. These witnesses would themselves give unrestricted counterexamples via the [two-copy rule](terminal_comparison.md#exact-reduction).

There is an absolute C with the following property. Let p be the size of any maximal disjoint family of such witnesses. One can delete at most
\[
                 C(n/R+|Z|+Rp)                                \tag{1}
\]
vertices leaving every component of order at most
\[
                              C R^{1000}.                       \tag{2}
\]
The same assertion holds if the original support of a witness is required to be connected. The result retains **vertex** deletion even at unbounded degrees. There is no claim bounding the number of edges meeting the deleted set.

For instance, let N be the one-defect minimum. A dyadic-free graph of any order n with \(N>R\) satisfies this conclusion at \(p=0\). In particular at the order n of an unrestricted minimum, or any order \(n\le N\), one may take \(R=\lfloor n^{1/1001}\rfloor\) for large n. For the unrestricted case this uses \(n\le2N-1\). With \(d=\#\{v:d_G(v)<3\}\), deletion of
\[
                         O(n^{1000/1001}+d)
\]
sites then leaves components of order \(O(n^{1000/1001})\). The same order bound, including the d term, holds for treewidth by taking the deleted set as a central bag and adjoining each remaining component to that set in its own neighboring bag. This still permits unbounded treewidth and does not bound n.

## 2. Recursive data and a sparse cut

Place all sites of the maximal family in Z. Thus no witness remains off Z. Use a budget of **losses** at ordinary sites. Initially take the whole graph, with loss set Z. Each recursive piece has an ordinary set S of m vertices, its entire induced G subgraph, at most two distinct real poles outside S with the actual edges from S to them, and optionally one additional vertex z. The only z edges are from a subset of S, one per such site, representing genuine incidences to G sites outside S and the poles. No edges among the boundary sites are retained. Require this test graph to be simple and dyadic-free. At each ordinary site not in the loss list, the recorded edges including the possible z incidence represent **every** incident G edge, and the site is outside Z. The poles play no role in the ordinary order or loss count. Only S is passed down for ultimate coverage.

Fix \(m_0=C_*R^{1000}\) for a sufficiently large absolute \(C_*\). Stop on \(m\le m_0\). At larger m put \(t=m^{1/1000}\). If some nonempty \(U\subset S\), \(s=|U|\le m/2\), has fewer than \(s/t\) ordinary neighbors outside U in S, let B be this boundary, of size h. Recurse on \(U\cup B\) and \(S-U\). In both retain the boundary data of the parent by restriction. The former z incidences still represent sites outside the child and all its poles. Mark B as losses on both sides and delete it for the final partition. No paths through this deleted separator are used in joining any two final components. The total number of losses in the two new pieces is at most the old count plus \(2h\). The ordinary sites are duplicated just on B.

## 3. An expanding piece and the folds

Otherwise the ordinary graph on S has vertex expansion at least \(1/t\). By [the robust-link input](marked_dose_tail.md#2-a-finite-expanding-graph-input), there is an induced \(I=G[S]-K\), \(|K|\le t^{83}\), with vertex expansion at least \(1/(2t)\), with no edge between robust sites and no link of the following kinds. A site is robust if it remains in the giant after deleting any at most two other sites. A link is a connected nonempty open set of at most \(4t\) sites with precisely two robust outer neighbors, not using a possible edge between the neighbors. The excluded link types are those giving a price two or four or a nonconstant passage menu with difference gcd one or two. This invocation needs only ordinary expansion and dyadic exclusion in the induced graph.

Use the [maximal small sides](pocket_torso.md#2-separate-all-small-sides-at-once) in I. These are the maximal connected nonempty pieces of size at most half the order with at most two exterior neighbors. They are mutually disjoint and nonadjacent, each has at most \(4t\) sites and one or two exterior neighbors, called its poles, all robust. The other sites of I are precisely the robust sites.

Write \(K_0\) for K together with all old poles and the possible old z. Temporarily these are sites of the parent's test graph. At i equal to zero, one and two, at each power \(2\le q\le m^{1/10}\) take a maximal family of q-edge paths between different members of \(K_i\), internally avoiding \(K_i\) and disjoint off their endpoints. There are \(O(|K_i|)\) at each q by [fixed-power projection](marked_girth_density.md#4-passing-to-arbitrary-degrees): parallel projected edges would close a doubled power and a simple dyadic in the projection lifts by multiplication. Apply the order-free edge bound on this projection. Let \(T_i\) be the union of the open interiors, and \(K_{i+1}=K_i\cup T_i\). Thus
\[
           |K_{i+1}|=O(m^{1/10}|K_i|),\qquad
                            |K_3|=O(m^{.383}).
\]
A region of at most \(m^{1/10}-2\) ordinary sites off \(K_{i+1}\) admits a simultaneous fold of all its desired incidences into \(K_i\) to a single site. A duplicate or dyadic would open to one of the paths already hit, unless the dyadic used the same original end twice, which would be an old dyadic. This is a separate test for each desired region. It holds in the parent's dyadic-free test graph, which may already carry one added site.

Discard all sides touching \(K_3\), together with their poles for the partition. The total number of these sites is \(O(m^{.384})\). For any other side W keep its ordinary sites. At stage i keep also its poles not yet in \(K_i\). If any such pole belongs to \(T_i\), try the next stage, costing at least one of the two poles. Therefore at some stage through 2 the remaining poles all avoid \(T_i\). The union with W has size at most \(4t+2\), well within the fold test. Keep the edges from W to its retained real poles. Merge all represented incidences from W into \(K_i\), obtaining the new z if needed. A former edge into the old added site retains its original G incidence, whose other end lies outside W and its new poles. Every other merged edge had its other endpoint in the ordinary graph or at an old pole. Thus the new marked representation again uses just **one** additional site. No extra ordinary loss occurs inside W.

If \(|W|> R-3\), take W with these data as a child and delete its old I poles for partition, without charging their incidences to W. If \(|W|\le R-3\) and W contains a loss, simply delete both I poles if present. This small side is now isolated and can be left whole, or with any sites of Z removed. These deletions at the poles cost at most twice the number of children plus twice the losses in the latter sides. Poles can repeat. Also delete K, the sites of \(K_3\) in S and the ordinary losses at robust sites. The remaining ordinary sites in this step, apart from the children and the already isolated sides, are referred to as the remainder. Further deletions in the remainder are described next.


## 4. What comparisons a short chain really uses

A simple path in the remainder using two successive robust sites connects them through one small side W of size at most \(R-3\) missing all ordinary losses. There is no direct edge. Its two poles have survived the deletions, so they too avoid the losses and \(K_3\). In particular its step-zero test is valid with both poles kept.

In one such side take its two-pole core before the fold, with no edge between the poles. A component off the core has only one joint by the block tree. It attaches at an internal site since W was connected and saw both poles. It reaches the folded exterior, or else keeping the site with its component, pruning the site if a leaf, gives the excluded local one-defect witness. In particular each bivalent interior site of the core can be given one full decoration to the folded z, using a direct incidence when available and otherwise an entire such component with its relevant incidences. These decorations are private outside z and miss the core except at their own bases.

Every link has a bivalent core site. Indeed all its prices agree modulo some integer above two by §3. Otherwise a nonbridge block without any internal bivalent would violate [the two-spare step](fixed_two_spare_step.md), and in a chain of bare bridges the assertion is immediate. Every passage has length at least three.

We specify here why the comparisons in [the polynomial chain bound](polynomial_nonbare_chains.md) can be used without a lower bound on N. They concern a **single** such side with its two retained poles and optionally the common z, thus at most R sites.

* To obtain a power from a decoration, use a direct edge, a common neighbor, or identify its base with z. In the last case keep just the decoration. Its part before adding the z incidences is connected since it is a genuine component attached at its base. The comparison simply adds those incidences at an existing site. The only possible bivalent is the merger.
* For the pole-degree bound keep a two-pole subnetwork with its interior decorations at a fresh z, omitting the opposite leaf pole if needed. The nonpath comparison has at least three incidences at z. For the spare arm keep an unused parallel alternative, remove the far leaf and identify its nearer pole with z. There are at least two incidences at z in this comparison: as explained in [the one-incidence check](nonbare_path.md#decorations-with-just-one-apex-incidence), this use in the exact step is only after equality of the parallel lengths, which then are at least three. In [large-gcd service](large_gcd_service.md#assigning-the-arms) only productive alternatives are used. Each contributes at least two internal bivalents. The near pole and z therefore give a full merger, apart from a duplicate which already supplies a power. The former neighbor of the deleted leaf is the only possible deficiency. In both comparisons the subnetwork or alternative is connected without z, remains so after deleting a leaf, and each decoration has connected interior attached to its base even without z.
* These are the degree comparisons in the service and [valuation](nonbare_path.md#what-a-varying-slot-must-offer) proofs. The other ingredients there are the no-square/no-octagon condition, the unqualified [fixed two-spare theorem](fixed_two_spare_step.md), congruence and placement. In particular no order comparison is required at the far ends of a long run.

Every z incidence in these tests has a true G witness to the exterior of the small support. Indeed the step-zero labels were K, the old poles and possibly an earlier added site. All earlier incidences already have outside witnesses. All real sites in the tests belong to the clean side or its two surviving robust poles. Thus a failed degree comparison is exactly a local witness of §1 outside Z, even under the connected restriction on its real support. We cannot assert a failure if the test graph already has a dyadic. Those tests either give the power arm when a site was identified or are excluded by safety.

Let \(C_0 R^{90}\) bound the number of links in the polynomial chain result. A first violating list uses at most \(2+(R+2)(\lceil C_0R^{90}\rceil+1)\) sites including the poles and choices of decorations. Increase \(C_*\) once so this is less than \(m^{1/10}-2\). All those ordinary sites avoid \(K_1\), so a **common** fold on this list is safe at stage zero. Consecutive steps share just their pole, and different sides do not intersect. We have just checked all the degree comparisons. Hence such a violating list is impossible.

A path in the remainder sees each robust vertex at most once. Its traversals between them are precisely a chain as tested above. The beginning and end of the path can each use one more small side. A path missing all robust sites is inside a single side, since distinct sides have no joining edge. Thus every simple path here has length at most
\[
                        L=(R+2)(\lceil C_0 R^{90}\rceil+3).
\]
There is no assertion that I as a whole has bounded path lengths.

## 5. A depth-first cut in the remainder

Take a depth-first forest, of height at most L, in the remainder. We may reduce its components to order at most \(R(L+1)\) at a further cost at most one vertex per R sites in the remainder, counting this globally. For clarity, keep the forest order fixed, with all graph edges joining comparable vertices. While possible, pick a deepest node with more than \(R(L+1)\) as-yet unprocessed vertices in its subtree. Delete it and its ancestors and set aside all remaining unprocessed vertices of its subtree. They are now in pieces of the required size by the choice of depth. All edges to earlier set-aside pieces have already been cut, and there are no edges from this subtree to other future sites off its ancestor stack. A node on a previously deleted stack can still be used as a location in this test. The sites paying for different selections are disjoint, including newly deleted sites inside a selected subtree. If fewer than this many remain in each root tree, stop. This proves the stated cost. We can and do take \(m_0\ge R(L+1)\).

## 6. Paying the whole recursion

We include the details because simply charging both poles of every side at **every** recursive level could give a factor depending on n. Count the original sites as unit tokens. At a sparse split create another token for each duplicated vertex in the boundary B. Each token thereafter follows a single descending path in the recursion. When its site is duplicated again, one copy continues the given token and one is new. There are no duplications at expanding pieces, since only the open sides, not their poles, become ordinary sites of the new pieces. Write N' for the final number of tokens, including all those created, even if no longer active.

Let H be the sum of the boundary sizes h in §2. Thus \(N'=n+H\). Each such split charges at most \(m^{-1/1000}\) to the s tokens on the chosen smaller side U, not to the duplicated boundary. At every charge the token goes into a child of ordinary order at most \(3m/4\). Orders cannot increase at intervening steps. A geometric series therefore gives
\[
                 H\le C_1 N' m_0^{-1/1000}=O(N'/R).
\]
Taking \(C_*\) large first ensures \(N'\le2n\). Every original loss or duplicated boundary can pay once when it terminates and is no longer passed on. The total of the loss counts over disjoint terminal pieces and all discarded loss sites is at most \(|Z|+2H\). This follows also by summing the inequality at each split and noting that child interiors at expanding steps are disjoint. These charges include all robust losses removed and every small side set aside because of an ordinary loss. Deleting its at most two poles costs at most two per such side.

At an expanding step all newly discarded exceptional sites and their poles cost \(O(m^{.384})\). Sum by giving every token present a cost \(O(m^{-.616})\). At successive expanding steps on one token the order drops by a factor of at least two since the next child had at most \(4t\) sites. Hence these costs sum to \(O(N' m_0^{-.616})\). Each side passed on as an expanding-step child has size \(s>R-3\). Charge its two poles by \(2/s\) per child token. The successive such sizes at a fixed token again at least halve. Their total charge on that token is \(O(1/R)\), even if a child is immediately a terminal piece and even when an old pole occurs repeatedly. Finally the remainders of §5 are terminal at their tokens, costing \(O(N'/R)\) deletions together.

This covers all costs. Opposite children in a sparse split intersect only on removed boundary vertices. The old poles used in the description of any ordinary child are outside that child and already deleted for the partition. At an expanding step the other children are separated by the removed poles, and all members of K are removed. Thus every residual connected component is contained in one stopped piece, one small isolated side, or one of the final depth-first pieces. Taking account of the initial enlargement of Z proves (1)–(2).

[Finite controls](check_polynomial_fragmentation.py) and their [receipt](check_polynomial_fragmentation.txt) test the pole and label accounting, token recursion, disjointness and bounded-depth cut. They do not verify the expander input or the one-defect conjecture.
