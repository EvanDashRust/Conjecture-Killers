# Pass 423 — Repeated leaf labels: linear active bound, cubic bare bound, and shorter finite-depth ceiling

29 December 2026 UTC. Written strengthening of Mabel's [uniform leaf size](https://github.com/EvanDashRust/Conjecture-Killers/blob/71dd264b927b2f417fb901e686d0109d0efa6cca/Research/Erdos64/work/astra63/uniform_leaf_size.md), continuing the separate repeated-name obstruction while the hierarchy descent of Pass 422 remains open. The new ingredient is a short two-link lemma for a whole cycle, which controls weighted cycles by a **linear** rather than quadratic logical length test. It also gives a special strong label count on active blocks. The all-bare case uses short initial price differences to cut the additive interpolation reserve. No unrestricted logical circumference bound is claimed.

## 1. A short pair of links to a specified cycle

Let B be any finite simple 2-connected logical graph of circumference at most b>=3. For distinct sites u,v and a simple cycle C, there are two disjoint links from u,v to distinct contacts of C, with open interiors avoiding C, satisfying the following: joining the links along either of the two C arcs gives a simple u-v path of at most 3b logical steps. For any positive edge cost in B, if every simple cycle has cost <=Q, each of these paths has cost <=3Q.

Choose a common simple cycle C0 through u,v (2-connectivity). We give the construction in three cases.

* If C0 and C are disjoint, Menger's two-path theorem supplies disjoint links between the two cycles, with distinct endpoints on each and open interiors off both. Their union with one arc of C0 and one arc of C is a simple cycle; hence the **sum** of the two link lengths is at most b, and the sum of their weights is at most Q under the cost hypothesis. Within C0 choose disjoint arcs joining u,v to the two link starts, in either assignment. This follows by the same two-disjoint-path test in a cycle, with trivial paths at common contacts. Their combined length is at most b and cost at most Q. Concatenate with either C arc, of length <=b and cost <=Q.
* If C0 and C intersect at two or more sites, find two disjoint links from u,v inside C0 to distinct sites of their intersection, ending at first hits and permitting trivial links. This uses at most C0's length and cost. The chosen C arc then gives the result. The links do not visit C elsewhere.
* If their intersection is exactly z, connectivity of B-z gives a link from C0-z to C-z, with interior off both cycles (take the segment between a last C0 hit and a first subsequent C hit). This link and arcs on the two cycles to z form a simple cycle. The real link therefore has length <=b and weight <=Q. Match u,v disjointly along C0 to z and to the link's C0 endpoint; either C arc from z to the link's other end closes the intended u-v passage.

In every case the same two links can use either C arc. We will choose the longer arc in low-price weight, or one containing a designated active edge. This is a path through a cycle in the original logical block; there is no contracting of a physically repeated vertex.

A related unweighted consequence useful for the finite depth count: two sites in B have a shortest logical path R of length at most floor(b/2), since they are on a common cycle. Any simple path P between these sites, split at successive R-hits, has at most |E(R)| sections. Each section either is one common edge of R or, with the appropriate R subarc, makes a simple cycle. Its length is at most b-1. Thus

    max simple logical path length <= floor(b/2)(b-1).       (1)

Likewise if all simple cycles have low-price weight at most Q, this splitting shows that **every simple path** has low-price weight at most floor(b/2)Q (each common edge is also on a cycle). The ordering of the R-hits on P need not agree with their order on R. The individual section and its intervening R subarc have disjoint open interiors; no simultaneous cycle packing is asserted.

## 2. Linear control of chosen-low cycle mass on repeated blocks

Use the actual hypotheses of uniform_leaf_size.md: B is a finite leaf block off a set of exterior labels, with one possible joint x, all other stars full counting arms to the labels, at most one spoke label per interior site. Let H be the actual label set at interior spokes, excluding any joint spokes. Use a family of sufficiently many actual disjoint replicas off the labels, with the same chosen interval data and actual label assignment. As in the cited theorem, at least max(1, binom(h,2)) copies suffice for h=|H|, or it suffices to select that many copies for the number of labels being excluded. The copies need not have identical full menus. Use one representative spoke per label, at distinct sites of B. A bare slot costs one; an active slot offers its actual chosen [l,2l+1] at lower price l. In the block give each slot its chosen lower price as its weight.

Put s0=3b+2, Q=4s0. Assume h>=4 (otherwise the label bound below is trivial; the cycle-weight claim need not hold). Then

    every simple logical cycle in B has sum of chosen lows < Q.   (2)

If some C had low weight >=4s0, any prescribed pair of representative label sites can be linked to C by Section 1. Choose the arc of C of low weight at least half the whole. The resulting label-to-label path, including the two representative spokes, has at most 3b+2=s0 logical slots, lower price >=2s0, signed cost <=s0. It supplies the entire independent sum of chosen weak intervals and units, not just a high scalar cost. For four distinct labels take six copies of B, one for each pair; all interiors are private from the other copies and all labels are actual. This gives the [seven-interval obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/71dd264b927b2f417fb901e686d0109d0efa6cca/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals), contradiction. The target cycle and its low data are the same in each chosen actual replica.

Also at most three representative spokes have chosen low >=s0: if there were four, choose a simple internal path on a common cycle for each pair of their different sites, again in six copies. Their lower prices are >=2s0 and their signed costs <=b+2<=s0. The same seven-interval contradiction applies. Discard these at most three labels in all subsequent counts.

These two conclusions are independent of the full true price cap of the actual private slots. They are statements about the identical chosen interval pattern being replicated. They do not bound the true menus when the copies agree only on weak data. In particular (2) gives a linear bound on every chosen lower price inside the block, since every slot lies on a cycle. Via the final observation of Section 1 all simple paths in B have chosen-low weight at most floor(b/2)Q. This is stronger than a bound confined to a Ramsey blue subset of the label pairs.

## 3. Active case: O(b) labels

Suppose B has at least one active slot. Take any actual internal cycle C through it. By Section 1 the two representative sites of every remaining label pair admit a simple passage using the C arc that contains that slot. Its logical length is <=3b, and by (2) its low price is <=3Q. Adding the two remaining representative spokes (lows <s0 each) gives a lower price a_{ij}<=U_a=14s0. The path permits both a_{ij} and a_{ij}+1 by varying the active slot at its chosen weak interval. It does not need to have bounded true maximum. For each unordered pair choose one such path in a designated private replica. On any simple projected cycle of j distinct actual labels the lower total L_j=sum a_{ij} and every integer in [L_j,L_j+j] are realized, by independent unit increases.

For completeness take j0=8U_a+8, k=4j0. If at least k undiscarded labels are available, order k cyclically in any order and rotate so the first j0-1 consecutive edges have sum at most (j0-1)L_k/k, by averaging. Close that prefix with one more label edge. Its total satisfies

    L_{j0} <= L_k/4 + U_a < L_k/2,

since L_k>=k. Insert successive labels in that fixed order, each time replacing the closing edge by two edges. The absolute change of lower total is at most 2U_a; the intervals [L_j,L_j+j] overlap throughout j0..k. They cover more than a factor two and hence include a dyadic >=4. Every such interval corresponds to a simple cycle over distinct actual labels with paths in disjoint replicas. Contradiction. Thus

    h < 3 + 4(8*14*(3b+2)+8) = O(b)                         (3)

in an active block.

The identical argument applies when B is bare but one restricts to remaining labels whose representative spokes are active: join each such pair by an internal shortest logical path of length <=b/2, vary an active spoke, and its chosen lower is <=2s0+b<=U_a. Hence there are fewer than k such labels even if the block is all bare. Only bare-spoke labels of a bare block need the generic interpolation below.

## 4. Bare case: bounded *initial* change and cubic label count

Assume B and the retained representative spokes are all bare. Fix those labels. By the [one-exception terminal lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/71dd264b927b2f417fb901e686d0109d0efa6cca/Research/Erdos64/work/astra63/leaf_gcd.md), each pair of representative interior sites has nonconstant available simple through prices with difference gcd one or two. This uses the finite-side hypotheses of Section 2 (armed bivalents, no forbidden dyadic tests). Append the two unit spokes, which merely translate those lengths. Let S_{ij} be the resulting menu of all such paths, and U=b^2+2 its uniform bound, by (1). The normalized menu T_{ij}=(S_{ij}-min S_{ij})/d is integral, with gcd one, after a common d choice as follows.

If B is nonbipartite, apply Section 1 to an odd cycle: both arcs on the two disjoint links give opposite path parities, so every pair has difference gcd one. Use d=1. Otherwise B is bipartite and all paths of a pair have its fixed parity, hence the gcd is two. Use d=2. The sum of the pair minima on any projected cycle of labels is even in the bipartite case: the internal endpoint colors are consistent across identical named replicas and the two unit spokes contribute even cost on each edge.

**Small difference at the minimum.** In addition to containing zero and generating all residues, every T_{ij} contains a positive integer w<=b. Indeed take a shortest internal path and any longer one (nonconstancy suffices). Join the two simple paths by first-hit single-ear exchanges: keep their common prefix, follow the target path to its next hit of the current path, and replace the previous segment, increasing the common prefix. Each change is supported on a genuine simple cycle, so the absolute change of length is at most b. At the first step at which the length changes, it has remained the shortest length until then. The new length must be larger, by at most b. Thus a difference from the **minimum**, not just a pair of arbitrary prices, belongs to [1,b]. The two bare spokes and division by d preserve the upper bound. No assertion is needed about a unit change on the bare logical graph itself.

**Interpolation with smaller reserve.** Consider j of these finite normalized menus, where j>=2bU+b and j>=bU. Each contains zero, generates gcd one, lies in [0,U], and includes a specified w_i in [1,b]. By pigeonhole choose 2U menus with the same w. From these one can get every multiple of w from zero through 2Uw, using just the specified w and zero in each. Take another w-1 menus (none if w=1). Their sum represents every residue modulo w: adding a menu containing zero whose residues generate the cyclic group increases every nonempty proper residue set by at least one, since invariance under all its residues would give the whole group. Each residue has a representative of cost at most (w-1)U. Add the first reserve's multiples to these representatives. The integer interval

    [(w-1)U, 2Uw]

is attained, since any value in it can subtract a representative of its residue and leave a nonnegative multiple <=2Uw. Its width is at least U. Now add each unused menu by zero and its maximum; since each maximum is <=U the translated intervals overlap or abut and extend the upper endpoint by at least one. The final normalized upper endpoint is at least 2Uw+j-2U-(w-1)>=j. Its lower endpoint is at most bU. Thus

    [bU,j] is contained in the independent sum of the normalized menus. (4)

Compare the older interpolation requiring Theta(U^2) menus at the start, which reserved common **whole widths**, not the short increments from a minimum. Here the 2U equal small increments require only O(bU) menus. All these sums use one choice per private pair copy, not repetition of an individual path.

Set j1=8bU+8U+16, k1=4j1. If k1 remaining bare labels exist, use one designated replica per unordered pair and cycle through prefixes of an order rotated as in Section 3. Write L_j for the sum of actual pair minima on the j-label cycle. Formula (4) gives all even lengths in [L_j+2bU,L_j+j]: for d=1 its actual interval is [L_j+bU,L_j+j], and for d=2 it has even L_j and progressions [L_j+2bU,L_j+2j] of step two. This is why we separated parity cases. Each inserted label changes L by at most 2U in absolute value. Because j>=j1, those even intervals overlap (the common integer range has length at least two). Rotation gives

    L_{j1}+2bU <= L_{k1}/4 + U + 2bU < L_{k1}/2 - 1,

using L_{k1}>=k1=4j1. Their union contains a dyadic, contradiction. Thus fewer than k1 such bare labels survive. Combining heavy spokes, active-spoke labels and this bound gives in every case

    h < 3 + 4(8*14*(3b+2)+8) + 4(8b(b^2+2)+8(b^2+2)+16)
      = O(b^3).                                           (5)

In particular the O(b^12) label bound of uniform_leaf_size.md is replaced by cubic growth, and by linear growth if the block itself contains an active slot. This neither counts label repetitions in a whole tree nor assumes its branches are on one simple cycle.

## 5. Finite order at a fixed circumference

Use the actual full-star hypothesis at interior B sites, the label set H, and the single possible joint x. Start with the boundary H union {x}, and order a depth-first tree of B from x. At each level, distinct unexplored subtrees have no cross edges. Retain them with all original internal slots and incidences to their current boundary, omitting edges internal to the boundary. All off-boundary sites have full stars. If every used boundary site had at least three incidences, restoring the actual private physical slots produces a graph of min degree at least three, below N, forbidden. Peel a boundary site of degree at most two together with all components incident to it; the other remaining components keep full stars. Every component has its tree-parent incidence to the current boundary. Repeating gives at most twice the current boundary size components, so adding their next level of roots multiplies that size by at most three. As the depth of the depth-first tree is at most floor(b/2)(b-1) by (1),

    |B| <= (h+1) 3^[floor(b/2)(b-1)].                       (6)

The same proof applies throughout the finite-side local-limit alternative by the exact-name replica transfer of leaf_label_recurrence.md (finite occurrence first, then countable exhaustion), not by identifying names across a physical circuit. The logarithmic order bound now has essentially half the previous b^2 exponent, and a polynomial cubic or linear prefactor. In particular unbounded order in these repeated finite sides still requires unbounded **own logical circumference** even if their incident chosen prices remain moderate.

This fits Pass 422's descent program by sharply pricing another repeated-label obstruction, but no argument here imposes a uniform maximum b, a uniform bound on distances between copies of one named type, or a universal hierarchy budget. The exact full menus are still separate: (2) bounds chosen lows in the replicated logical block, not arbitrary true through prices of its private slots.

## 6. Controls

[Pass423Control.js](Pass423Control.js) and [receipt](Pass423Control.json) check the additive small-increment reserve by exact bitset sums on 1,200 synthetic menu families (actual interval inclusion, not just hull comparison), and the short-two-link and longest-path bounds on small generated 2-connected graphs. These are finite controls of the new arithmetic/geometry, not a physical leaf census, proof of Mabel's dependency lemmas, or Lean verification. No repository scripts executed. Sources pinned to 71dd264b927b2f417fb901e686d0109d0efa6cca.
