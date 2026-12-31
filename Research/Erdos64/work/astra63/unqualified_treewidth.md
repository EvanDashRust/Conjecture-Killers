# Removing the root qualification in the treewidth theorem

31 December 2026 UTC. The [sublinear opening treewidth](sublinear_opening_treewidth.md) extends to the **whole physical ordinary body**, on the logical scale M of its own derivation. There is no assumption on its terminal interval excess, and no real exterior is required at the root. This comparison uses small separations **inside the marker-free skeleton**, not an unqualified open-path price bound.

## 1. Statement

Consider any actual ordinary derivation strictly below N. Use its maximum marker-free logical circumference M, increased to at least three, or the common M for a family of such derivations. As \(M\to\infty\), the treewidth of every rigid opening, with or without its marker, is \(o(M)\). The treewidth of the entire physical body is likewise \(o(M)\). The estimates are uniform over the occurrences and the chosen members of the family.

The result for opening graphs uses the [terminal rank](short_terminal_rank.md), [active-root argument](short_terminal_carrier.md) and [long extension](short_terminal_extension.md). The proof for an unqualified root differs in the ambient graph and label choices only.

## 2. Stripping the two damaged sides in a torso

Let R be a completed simple 3-connected skeleton, e its incoming marker, \(G=R-e\). Suppose \(\operatorname{tw}(G)\ge aM\) for some fixed positive a. Restoring e changes treewidth by at most one, so this is the only case to exclude. G is 2-connected. Split G repeatedly at vertex pairs, completing the two poles on each shore by an edge if necessary, and continue with a shore of at least the old width. Such a shore exists by gluing decompositions at a bag containing the pole pair. The sides with the pole edge included are 2-connected by replacing excursions through the other shore. Since the width grows, this terminates at a simple 3-connected torso Q of width at least \(aM\).

Each Q edge has an actual logical network in G, with disjoint open interiors off Q, and these networks partition the edges of G. This follows inductively by giving a pole adjacency the union of its old network, when present, and the whole discarded shore with all the networks on its incident edges. An internal G site of the new pole network has no exterior neighbor except through the poles. A simple through route exists, since each discarded component has both pole contacts. In particular every nonempty open interior of a Q edge contains a marker end of G: otherwise deleting its two poles in R would disconnect the interior from the other Q sites. Therefore **at most two Q edges have any open interior in G**. This count groups together parallel discarded parts on the same pole pair.

Drop these at most two edges entirely, including a possible direct G adjacency at that pair. Let F be the remaining graph on Q sites. Mark the four possible affected poles and any marker ends in Q. Every edge of F is a true G edge with its original physical slot. Every unmarked Q vertex has its full original physical star in F's expansion. The order is strictly below N and \(\operatorname{tw}(F)\ge aM-2\). No virtual edge will be available for a physical test in F.

## 3. The three budgets

Choose one true simple logical through route in each of the at most two omitted networks for a covering estimate only. For each edge of Q, measure

* the number of logical steps used in G,
* the sum of the original true minimum prices on them,
* the sum of the original true maximum prices on them.

On an actual F edge use its one original slot. Every simple cycle of Q lifts to a simple marker-free logical circuit in G by these disjoint choices. Its three weights are at most M, K and R' respectively, where K is the maximum true-minimum bill and R' the maximum true-maximum bill on such circuits over the original family. The [minimum bound](cardinality_prices.md) and [near-linear prices](nearly_linear_prices.md) give \(K=O(M)\) and \(R'=O(M\log^C(2M))\), even when the given opening is an unenclosed root.

Use [Locke's cycle covering](https://www.sciencedirect.com/science/article/pii/0095895682900363) in Q. Ten cycles cover every edge of a specified simple path at least four times. Applying it to the nonnegative weights, every simple path in F has at most \(5M/2\) logical steps, true-minimum bill at most \(5K/2\), and true-maximum bill at most \(5R'/2\). This does not assert such a path bound on G in general. In particular no circuit through e has been charged to a marker-free circuit.

## 4. Transfer to the ambient graph F

We can use the proof of [sublinear opening treewidth](sublinear_opening_treewidth.md) with F as the ambient graph, placing all the at most six marked sites into the initial exclusions and Y. Here are the precise uses of the larger graph.

* Its ordinary treewidth and path bounds give a fixed-rate bounded terminal family by [bounded rank versus treewidth](bounded_rank_treewidth.md), or by the direct cluster argument. A finite set of initial exclusions costs \(O(1)\) terminal losses in the first rank pruning. All sparse and dense paths then live in F. The same argument starts the induction at one logical step by [compact exterior](compact_exterior.md) applied with these ambient budgets.
* The weighted tests use the ordinary whole slots and the occupied-scale count following from §3. Long excursions are actual F paths, hence paid by its length bound. Every exposed side in the compact proof is defined using F off the sparse labels, so has no contacts except its own poles and actual Y. Full stars are available after restoring the original F incidences to Y. The lost stars at the old marker ends and at poles of a dropped Q edge are irrelevant, since all these sites were in Y from the outset. All local one-defect tests and omissions of large individual supports are therefore unchanged. No global 3-connectivity condition on F is needed in the sparse tests. The only degree use in the [nested-spoke comparison](nested_power_spokes.md) is full internal degree.
* In the [last-arm comparison](compact_exterior.md#8-unbounded-last-arms-and-the-old-linear-scale), any simple through route of the folded arm ending at the merged label lifts to an F path by its one true last edge. The second and third budgets of §3 give \(d(A)=O(M)\), \(p(A)=O(M\log^C(2M))\). When bounding the logical scale of the new derivation, paths using the merged site internally still split into at most two F paths. All old slots were ordinary with their original pole orientations. Thus the same SPQR and serial comparisons apply. In particular, the root qualification used for the **new** raw constituents of the folded arm comes from their bound on interval excess after the positive-excess test. It is not inherited from the original unqualified raw.
* The [long construction](short_terminal_extension.md) uses just the actual F paths and their agreement with the short block, with all clipped and actual power tests in the original physical graph. The partner count and the final two label applications are the same. This rules out F and proves the opening assertion.

## 5. Physical assembly

For each body include its incoming edge when forming a tree decomposition, irrespective of whether that edge is present in the physical graph. It is used only in the bags. In a rigid piece take a torso decomposition, with a bag containing the two ends of each slot. At a dipole use one bag on its two vertices. For a serial slot consider the chain of actual bridge steps and edge placeholders for its child blocks, identifying only consecutive contacts as prescribed. Together with an extra edge between the slot poles this has width at most two. For example triangulate the path from one end. Glue the child decompositions at the corresponding pairs and glue this decomposition to the parent at the poles. The connectedness condition for each bag occurrence is preserved by the pairwise gluings, including at a shared contact. Discard the placeholders upon completion.

This bounds the width of the physical graph by the maximum of two and the widths of the completed rigid skeletons. The uniform sublinear bound on those widths proves §1. The same gluing applies to a series of ordinary bodies capped by a genuine outside two-edge return, including the bivalent ring at the one-defect minimum. The result concerns treewidth. It supplies no absolute ceiling on the first order, the number of slots, or the circumference.

[Local checks](check_treewidth_extensions.py) and [receipt](check_treewidth_extensions.txt) include two-contact sides after opening one edge of 3-connected graphs through six vertices. These are limited finite controls.
