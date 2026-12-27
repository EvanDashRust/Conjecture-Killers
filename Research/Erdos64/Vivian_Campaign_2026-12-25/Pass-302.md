# Pass 302 — A finite branching certificate forces many exceptional contacts down deep failed bridge trees

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This addresses the latest [localized-core obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd0c08a1f4f035c82b0fa65c629ae5c34e6e1873/Research/Erdos64/work/astra63/localized_true_core.md): deep bare failures. We give an exact finite certificate that any pruned failed **bridge** tree of height h must contain at least \((h-10)/11\) exceptional sites. In particular depth cannot be paid for by arbitrarily many ordinary D/W stretches and branching between a fixed number of exceptional true-slot contacts. This does not eliminate exceptional-rich trees, nonbridge failed blocks, or prove localization. It is a shape restriction in the fixed-slot growing regime rather than a new global jaw.

## 1. The precise pruning and exclusions

Use the same fixed true-slot data, actual P, sparse cut C, and private records with arbitrary stems into their failed components as in [true slot mixed entry](../work/astra63/true_slot_mixed_entry.md). We restrict to the case when every failed block in the selected rooted hanging component is a **bare bridge**, a tree after discarding individually successful children. All tests below use bounded bare patterns beyond an arbitrary stem, selecting one witness per original record. The stem must miss C and the tested pattern except at its first hit, and patterns, stems and open decorations are private outside C.

Use these marks:
* D means a chosen actual bare direct contact to C, of price one.
* W means an individually successful hanging decoration whose full pole has zero or one paid lead, and **both actual exit arms have a fixed-width menu of difference gcd one or two**, as in the mixed-entry test (a unit change suffices). We may also use a nonbare direct slot representable as such a one-lead pole with a unit change, if its selected arm meets that test. In comparisons W has charge \(\lambda=t-k\le0\).
* E is exceptional: a two-lead direct pole (type V of [true slot contacts](../work/astra63/true_slot_contacts.md)), a successful side without both adjustable arms, or another unresolved terminal decoration. We make **no** pair exclusion using E.

A successful central nonbridge supplies both adjustable arms by [true slot partner](../work/astra63/true_slot_partner.md). So does a nonbare common lead. We do not simply declare a degenerate successful side adjustable at a rigid bare exit. Such a side is counted E unless both menus are actually verified. This distinction matters in applying the following bound.

The necessary finite exclusions used here are:
1. Two D sites at distances 2, 6 or 14 are forbidden: the two contact edges plus the actual bare path give a power opening. At equal actual labels this is an original dyadic; at distinct labels use the fixed-price private projection onto C. Thus bounded-footprint violations occur on only \(o(m)\) original records.
2. Any selected tree of **W arms alone** satisfying the [terminal-tree budget](../work/astra63/terminal_trees.md) with at most one excess bivalent is forbidden. The comparison supplies a power opening between two different selected arms (including the possible price-two event). Every such pair uses only the actual bare tree connector and the two full physical arms. On a bounded footprint both source-to-selected-label menus have the required bounded-width change, so [true slot mixed entry](../work/astra63/true_slot_mixed_entry.md) excludes a linear family even when the stem length is unbounded. For two selected arms use the corrected ring budget \(\lambda_1+\lambda_2+d\le1\) of [Pass 291](Pass-291.md).
3. Adjacent W sites are forbidden by the two-arm comparison; three W neighbors of a common tree site by the three-arm comparison. Equivalently these also follow from the W-only budget. No W,D opening prohibition is assumed.

For a bare bridge tree, keep a deepest root-to-leaf path. At each binary-or-higher branch keep just two failed children, including the selected path child when prescribed. At a unary site retain one decoration. There must be one because its parent and sole failed child provide at most two physical incidences. If it has a good W or D we may choose it; otherwise record E. At a terminal failed bridge, keep D and a good W when available; otherwise regard the leaf as exceptional E. For clarity, a leaf with only direct slots cannot remain a terminal failure on a positive family: two direct slots at a common site have bounded maxima by the fixed-mean pair estimate in [true slot contacts](../work/astra63/true_slot_contacts.md#the-maximum-on-a-direct-contact), and a failing pair has bounded power price. A pair of two adjustable decorations is excluded by mixed entry. Nevertheless we permit any exceptional leaf not in the clean D,W class, without relying on exhaustive classification of other terminal failures.

This produces a finite binary/unary pruned tree of the same height. A clean leaf carries D and W; a clean unary site carries either D or W; clean binary nodes carry no mark. The exceptional sites can be arbitrary but will not be used in local comparisons. Deleting a decoration or pruning branches here asserts only a **necessary finite test** for the old failed component, not that the pruned graph retains full stars or has an individually failed fold itself.

## 2. Exact state calculation for nonexceptional parts

We improve the old D/W tree state bound by including selected W-only tree comparisons on arbitrary bounded subtrees, not merely the two- and three-neighbor tests. Use conservative \(\lambda=0\) for every W, even if the actual charge is smaller. The three quantities retained at a root are:
* mask of D depths from zero through fourteen, deeper depths irrelevant to the D-pair rules;
* whether the root is W, and number of its W children;
* available W-only arm configurations that can attach to a future parent.

The last item is a finite Pareto set of the following types.
* \(S(d,\lambda)\): one selected arm at bare distance d from the root, with charge \(\lambda\). Here \(\lambda=0\) for W.
* \(B(d,c)\): at least two arms, whose first branching vertex is at distance d below the root; the paid internal excess is c, not counting the still-open incoming link.

Only \(d+\lambda\le2\) for S and \(d+c\le3,\ c\le1\) for B need be stored; if an incoming connector is longer, its individual penalty already exceeds one. For any two candidates of the same type keep the one with smaller distance and charge if it dominates the other. Combining independent child options is legitimate only for their distinct child subtrees. The representation never asserts that two alternatives in the same child are disjoint.

A step upward adds one to d. At a vertex with two selected incoming directions (two children or one child and its own W), the incoming parent is a third branch; attach a candidate at distance d with cost
\[
 S:\;(\lambda+d-1)_+,\qquad B:\;c+(d-2)_+ .
\]
If the total cost is at most one, store \(B(0,c_{\rm new})\). Taking only one direction propagates its candidate. Also test whether the two directions already give a **closed** smaller comparison without a parent. If both are S, test \(\lambda_1+\lambda_2+d_1+d_2\le1\) (the two-arm ring). If one is B and the other S, suppress the common top: test \(c_B+(\lambda+d_B+d_S-1)_+\le1\). With two B directions test \(c_1+c_2+(d_1+d_2-2)_+\le1\). These are exactly the terminal-tree arm and link charges, after suppressing degree-two ordinary connectors. Any acceptance by a closed test excludes the marked pattern. There are at most two available directions at a clean node because we pruned binary nodes to two children and no decoration.

For every clean unary or binary state also enforce the D depth tests and W adjacency/neighbor tests of §1, including D depths in opposite children at distance \(i+j+2\). Start a clean leaf at D mask \(\{0\}\), W=true, no W children, profile \(\{S(0,0)\}\).

The [checker](Pass302Control.js) performs closure under these rules. It finds **six** reachable clean states, with an acyclic dependency graph and maximum clean height **four edges**. This is a stronger conditional bound than the old thirteen-state table, using the extra W-only comparisons just explained. There is no guessed height cutoff in the computation.

## 3. A hole-state certificate gives a uniform bound per exceptional site

A fixed cap on the total number of exceptional sites need not be chosen in advance. Analyze a path upward from one vertex to its ancestors in the pruned tree. Call a step charged if the next ancestor is exceptional, or it is binary and its off-spine child subtree contains an exceptional site. All other steps are clean unary D/W or binary with a **wholly clean** side subtree. Charged steps along this path can be assigned to distinct exceptional sites: the ancestor sites and the side subtrees used at different steps are disjoint.

At the start of any run of uncharged steps replace the whole lower tree by a hole: empty D mask, root W=false, no W children, empty configuration profile. This is a *relaxation*. No physical comparison uses the hole. D and W evidence is removed; any available W comparison above still uses only actual selected arms and the links above and to the side. For the profile, the invariant under operations is that each surviving relaxed option is dominated by an actual option of the same type with no larger distance or budget. Taking Pareto minima is safe because attachment and closure tests are monotone in those quantities. A child may become entirely silent, which cannot create a false comparison. After the first upward operation the root mark is the newly specified mark, and the number of W children is still a lower bound for the actual count.

From this hole allow unary D/W operations and binary operations adjoining **any of the six clean states**. This is now a directed finite automaton of path steps, not the original binary tree grammar. The exact closure found by the checker has:

* **121** states reachable from the hole;
* **156** permitted directed transitions, counting distinct operation choices;
* all 121 states topologically sorted (no directed cycle);
* maximum number of successive transitions **10**.

This gives the uniform uncharged-run bound without even assuming the subtree below the first step is small. A path of h steps with q charged steps has at most q+1 uncharged runs. Therefore
\[
          \boxed{h\le q+10(q+1)\le11k+10,\qquad
                       k\ge \max(0,\lceil(h-10)/11\rceil).}
\]
Here k is the total count of exceptional unary sites and leaves in the pruned bridge tree; if exceptional at a branch was discarded it is not needed in the count. A bottom leaf being exceptional does not invalidate the inequality. The proof actually gives the stronger statement about distinct disjoint charges along any retained root-leaf path.

## 4. Transfer to the actual records

Only finite footprint exclusions are available, not a uniform forbidden test over an entire unbounded side. The finite certificate respects this.

If a wholly clean side subtree has height greater than four, descend to a clean subtree of height exactly five. It has at most 63 sites in the pruned binary tree. Its state classification fails, so one of the forbidden finite D/W comparisons or pair tests occurs within these sites. Select one such witness per original record. By the fixed-price D projection and mixed-entry W-only comparison, their number is \(o(m)\). The access to this tested subtree may be long; its actual ancestor stem is clean of C, and all tested arms are private. It is not treated as a bounded stem.

After removing this exceptional family, any wholly clean side subtree has height at most four and order at most 31. If there is an uncharged run of eleven steps, take just those consecutive steps and their at most eleven clean side subtrees. Ignore the lower remainder at the first step as a hole. This footprint has at most \(12+11\cdot31=353\) bare sites. Its state sequence is impossible by the 121-state certificate. This again yields one bounded witness per original record, with arbitrary access stem, excluded by the same physical comparisons. The bound does not use a growing-footprint invocation of the mixed-entry theorem. It does not treat the ordinary pieces in W as bounded in physical order.

Thus at fixed true-slot parameters after negligible discards, an arbitrarily deep **bare failed bridge tree** forces arbitrarily many exceptional sites in its binary pruning, with the explicit linear height estimate above. In particular a family with uniformly bounded count of two-lead/rigid exceptional decorations in that pruning cannot supply the deep-bridge alternative of localized_true_core. Since the latest failed-contact word control permits a genuine escape at the menu level using V sites, this conclusion identifies exactly an accumulating resource needed to sustain such escapes. We have not bounded its supply with the sparsity of C. Nor do we infer that some individual E menu fails a full-degree or dyadic test. Deep chains through nonbridge blocks are a distinct remaining alternative.

## Reproduction

[Pass302Control.js](Pass302Control.js) is standalone deterministic JavaScript. The state generation is exact, using integer masks, explicit Pareto candidates, complete closure of the clean grammar and a topological sort of the hole automaton. [Recorded receipt](Pass302Control.log): six clean states, clean height four, 121 hole states, 156 transitions, all states sorted, maximum run ten. The script asserts these values. These are finite state certificates with the mathematical state invariant and physical transfer given above, not an end-to-end Lean verification, and no bound on the unrestricted counterexample order follows yet.
