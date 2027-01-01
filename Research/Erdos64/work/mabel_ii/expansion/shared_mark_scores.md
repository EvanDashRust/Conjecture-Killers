# A finite bound for the number of physical sites at given leaf score

1 January 2027 UTC. This proves the full-body assertion of [leaf choices §1](../leaf_choices.md#1-counting-physical-leaves) by the [rooted physical path induction](shared_mark_effective.md) and the [bounded skeleton procedure](../../astra63/general_pole_bound.md#a-terminating-finite-search). No fixed-slot or marked-slot order theorem is used. The resulting bound is computable under the indicated effective procedures. The application below makes the true two-contact bound \(B_h\) of [the group proof](shared_mark_groups.md#2-one-component-and-its-true-two-contact-sets) computable without using an ineffective cutoff for terminal runs.

## 1. The score

Use the [ordinary physical derivation](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), with actual full two-port bodies of order strictly below N. A body is simple, dyadic-free and 2-connected, its two ports are bivalent and all other sites have degree at least three. A leaf, with no children, has score one. Otherwise its score is the maximum over single simple terminal routes in its opening of the sum of the scores of all immediate bodies on the used slots, including all serial members and only one chosen alternative at a parallel node.

A child's score is at most its parent's, since every slot lies on a terminal route. The realizing choice yields as many independently variable leaf passages as the score. At each leaf use the [unit change](../../astra63/spare_unit.md). Restoring the fixed joins and all chosen routes gives one actual terminal path for every tuple of choices. Consecutive passages may share one port and use it only once. In particular a score of at least \(h-1\) gives every residue modulo h.

## 2. A recurrence using the whole-graph path bound

Write \(A_j\) for a nondecreasing integer choice in [the effective path bound §3](shared_mark_effective.md#3-recurrence-and-growing-count). For \(s\ge4\), let \(J(s)\) be a nondecreasing upper bound for the order of a body with every skeleton in its derivation of order at most s, using [the terminating finite-height search](../../astra63/general_pole_bound.md#a-terminating-finite-search). Take \(b_0=4\). For \(k\ge1\) set
\[
 \begin{aligned}
    P_k &= k b_{k-1}+2,\qquad T_k=(5k+2)P_k,\\
    S_k &= \max(4,8A_0,4A_{T_k}),\\
    b_k &= \max\{b_{k-1},J(S_k)\}.
 \end{aligned}
\]
Then **every body of score at most k has order at most \(b_k\)**.

Induct on k. At every rigid opening in the chosen derivation let R be the 3-connected skeleton and e its incoming marker. All descendants have score at most k. There are two cases.

* Some immediate child has score k. No further child can occur on its slot, and no other nonbare slot can be used with it on a terminal route. By [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact) there is at most one incompatible slot. Indeed for independent e and the selected slot, two distinct failing triples would be two three-edge cuts sharing two edges, contrary to three-edge-connectivity by symmetric difference. If they meet, the shared site is a marker end of degree three, hence the concurrent third edge is unique. Delete the at most two nonbare slots and e, mark their endpoints and pad to three sites if needed. The result is a literal bare graph whose unmarked stars are unchanged from the skeleton. The three-neighbor condition holds by 3-connectivity of R, so [embedded loss](../../astra63/effective_embedded_loss.md) gives order at most \(8A_0\).
* Otherwise all child scores are below k. A slot has at most k children, with physical order of each at most \(b_{k-1}\). Thus a slot has at most \(P_k\) physical sites. Every simple logical cycle of R through e has at most k nonbare edges, by the score bound. A cycle missing e has at most \(2k\), by disjoint approaches from the two ends of e to distinct sites of that cycle and using each arc separately. By [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) applied to the **original** 3-connected R, any simple logical path has at most \(5k\) nonbare edges. The ten covering cycles use each path edge at least four times.

  Work in the entire actual physical body of this opening. Mark its two ports and one other skeleton site as Z. Use **all** open slot sites as M, excluding the anchors. Every nonempty U off \(Z\cup M\) has at least three distinct outside neighbors. Indeed it consists of anchors, its complement contains three anchors, and each outside logical neighbor yields a distinct physical neighbor outside U by the first real incidence on a corresponding slot. Only the two marker ends can be affected by omitting e and neither belongs to U. Interiors on different slots are disjoint. Every physical simple path projects to a simple logical path after trimming at most the initial and final partial slots. Thus it visits at most \(T_k\) members of M, even when it lies entirely in one slot. The whole-graph rooted bound gives physical order at most \(4A_{T_k}\), also bounding the skeleton order.

This bounds each rigid skeleton by \(S_k\), including at the initial score k. Parallel nodes have order two. Apply the independent bounded-skeleton procedure to the full derivation. No bound on the number of consecutive nodes retaining the same score was assumed.

## 3. Actual open shores

Let U be a connected full two-contact open set of order \(|U|+2<N\), with its two different exterior neighbors retained and the direct contact edge omitted. It has the ordinary chain decomposition as in [the group argument](shared_mark_groups.md#2-one-component-and-its-true-two-contact-sets). Sum the body scores over all the nonbridge blocks. They are simultaneously available because successive blocks have just the required series interface. If a residue modulo \(h\ge2\) is missing then the sum is at most \(h-2\). There are at most \(h-2\) bodies, all of order at most \(b_{h-2}\), and all open sites belong to one of them since no two bridges can be successive. In particular
\[
                         B_h=(h-2)b_{h-2}
\]
suffices in the component grouping proof. At \(h=2\) no such shore exists. The same bound with \(h-2\) replaced by k holds under a direct score cap k.

This calculation gives a computable inverse order threshold for forcing many simultaneous changes in any actual two-contact body. It does not itself assert that some such large body must occur in a large graph with several marked sites.
