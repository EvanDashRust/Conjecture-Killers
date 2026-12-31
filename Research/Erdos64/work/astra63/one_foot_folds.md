# No linear bank of successful one-foot folds at the extremal sparse ratio

31 December 2026 UTC. This removes the bounded-degree and small-price requirements from the one-foot alternative in [Vivian 631 §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/dd7367fc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-631.md) after passing to the [extremal sparse ratio](extremal_sparse_root.md). We count only the failures of a **single** fold of the cut labels, allowing the original rail foot as an interior site of the opening. A dyadic from that comparison is not necessarily a dyadic in X.

## 1. Statement

Suppose a comparable-scale sparse parity is possible. Choose an extremizing sequence of actual ordinary raws X below N, with \(p_X/H\to\rho\), sparse in one prescribed parity up to H. Use the actual rigid occurrence Y of [the extremal argument](extremal_sparse_root.md#2-a-rigid-occurrence-without-macroscopic-exterior-cost), with completed skeleton R, absent marker e, translation to X of cost \(o(H)\), and the changed terminal path \(L=P+g+Q\) including an independent cheap unit pair in g. Orient P and Q from their respective e ends towards g. Their total reference cost is at most \(H/128+o(H)\). In particular **all ordinary linkage totals through \(0.95H\) have count \(o(H)\)**, by inserting either g price \(o(H)\) in the same pairing and selecting the prescribed parity. Every logical path has total true maximum \(O(H)\) and every \(o(H)\) logical steps on a simple path have true minimum \(o(H)\).

Take any set Z of \(o(H)\) actual logical sites containing the ends of e,g. In different components W off \(L\cup Z\) require

* exactly one surviving rail contact \(x\in L-Z\), with these contacts all different,
* simple logical paths of uniformly diverging lengths in the W's.

Restore W with all its incident slots and actual contacts and no other edges. **All but \(o(H)\) of the W's supply a power path between different actual labels of Z**, price at least two, internal to the restored W with x also permitted. Different witnesses are disjoint off Z.

Fold just the Z contacts of each W to one new vertex. A duplicate or dyadic opens to the stated path. Suppose a linear family of successes remains. At least two distinct Z contacts are required by 3-connectivity. As in [the folded chambers](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening), success implies

* exactly two actual labels y,z, with one physical incidence each into the region,
* one or two physical incidences at x,
* a true folded menu \(A_{xy}\cup A_{xz}\), using the two proper menus on the unfused region.

Keep a linear family with x on P. Each of the two proper choices to y,z has a price \(o(H)\) uniformly. Indeed when obtaining a route to y, drop z and its single logical incidence. Retain W with x,y. Only x,y and at most one more site have lost stars, so [sparse logical detour](sparse_logical_detour.md) supplies distance \(o(H)\). The short-minimum estimate prices such a route. Interchange the contacts for the other choice.

## 2. Making the two sparse tests agree

We claim that, apart from \(o(H)\) records, both menus on each success are sparse through \(0.9H\) in **the same parity**. One parity test per record is enough. Here are the actual extensions.

* If a label lies on P, replacement of the P interval fixes Q and gives ordinary sparse prices through \(0.9H\).
* For a label off L seen by two records, use one with its chosen cheap price and the other at the tested price through that common label. This is a P replacement too, with distinct starts and private supports. Omit records with any singleton off-L label at cost at most \(|Z|\). The earlier witnesses remain usable, even if a record furnishing one was set aside for another reason.
* At a Q label use just the terminal prefixes of P,Q and the one crossing, omitting g. These give sparse prices of a prescribed parity through \(0.9H\) with the parity adjusted for the two prefixes and the exterior. If a crossing in another record is **strictly inverted** against this one, use it at its cheap price. Exchange rail suffixes at this pair, giving sparse **ordinary** prices through the same range.

The fixed shifts in ordinary linkage tests cost at most the original rail total and one further \(o(H)\) price, so all tests fit. Only two labels on Q with no inversion for either could leave incompatible parities. List just those records in increasing P order. The later record's earlier Q label cannot precede the earlier record's later Q label. Thus the intervals determined by these pairs in the ordered set \(Z\cap Q\) have disjoint open interiors. Each has distinct ends. They cost at most \(|Z|\) records. This proves the claim, including when one flank is a singleton.

## 3. All large successful folds together

Write \(M_W=\max(A_{xy}\cup A_{xz})\) and b for the maximum proper price between any two contacts. Then \(M_W\ge b/2\), by joining x to a first hit on a maximizing y,z path through W when needed. We have \(b=O(H)\). On any linear family with \(b\gtrsim H\), [the ratio test](extremal_folded_apices.md#1-minimum-ratio-and-the-threshold-loss) on the **successful** fold gives \(M_W\ge(0.9\rho-o(1))H\). This test uses the ordinary block chain of the folded comparison, retaining real prices at its two ends. The \(0.9\) comes from §2 and is not replaced by one.

Designate the label attaining this bound on each such record. A designated label off L cannot repeat. Two corresponding paths together would replace a P interval by a passage longer than \(p_X\). Thus off-L designations cost at most \(|Z|\).

There are only boundedly many different designated labels on L. Taking one passage per such label gives disjoint proper L-ears of cost \(\Omega(H)\), since all starts are outside Z. Disjoint closed spans pay on one path, and a monotone list across any one stabbing point pays by a zigzag in either order. Thus [the bounded matching argument](deep_stem_cut.md#1-two-packing-facts) applies with the actual passage costs and \(O(H)\) arbitrary-path bound. There are consequently only \(O(|Z|)\) possible **pairs** of labels among the remaining records. For each pair [the simultaneous-turn bound](extremal_folded_apices.md#3-two-simultaneous-turns) permits at most eight records. All its hypotheses hold, including the sparseness of one common parity within each individual fold. The thresholds are uniform over the pairs by the countersequence argument. This rules out a linear list with macroscopic b, and we can keep a linear family with \(b=o(H)\) uniformly.

## 4. No degree cost on the small successes

The longest paths in W imply \(b\to\infty\) by [the local triangle cover](boundary_depth.md#2-a-bound-independent-of-the-number-of-contacts). The physical open interiors with the three contacts are connected off the contacts, since every incident slot remains attached to its inner pole. Thus the [proper-terminal count](proper_terminal_count.md#1-statement) at x supplies a single contact with \(\Omega(b)\) different proper prices. There is no maximum degree factor here. They need not supply a prescribed parity by themselves.

A linear list of destinations on P or off L is impossible by [the ordinary dense test](bounded_labels_prefix.md#2-ordinary-dense-systems), pairing records at a shared off-L label, with only \(o(H)\) singleton losses. For the other destinations take a linear list going to one actual Q site by [dense receiver concentration](dense_receiver_concentration.md) at linkage threshold \(H/2\). A trivial receiving rail is impossible because its sole site is a trivalent marker end.

By [the parity-bypass argument](receiver_bipartite_core.md#2-an-odd-bypass-would-change-many-individual-parities), keep a linear list on which every slot inside W and every incident slot except those to that fixed receiver is **bare**. This uses actual prices at most \(b=o(H)\), and selects one designated sign-injective price per record by the cited density argument. The single physical incidence at the receiving site means just **one** logical slot to this receiver. Drop it. Mark the other two contacts and this slot's internal pole in W. All other logical sites retain their entire stars as genuine bare edges. [Embedded loss](embedded_loss.md) now bounds \(|W|\) by an absolute constant. This contradicts the original uniformly long logical paths.

Therefore even at unrestricted internal degree and unrestricted proper maximum a linear bank of these successful folds is impossible. This closes only the successful one-foot alternative at the least finite sparse ratio. The labels of an unsuccessful fold can vary and its power passage may use x. Neither the existence of that passage nor the exponential price bound of [Vivian 631 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/dd7367fc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-631.md) yields an actual dyadic in X by itself.

[Finite checks](check_one_foot_folds.py) and [receipt](check_one_foot_folds.txt) cover the two-label order rule and the paths through the common label. The giant comparison has [separate controls](check_extremal_folded_apices.txt).
