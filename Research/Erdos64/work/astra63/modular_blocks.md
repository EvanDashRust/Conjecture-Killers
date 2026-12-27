# The modular completion test already forces a small end block

**Finite theorem, 27 December 2026 UTC.** This is a second route for the setting of [Vivian 262](https://github.com/EvanDashRust/Conjecture-Killers/blob/c5cfad475a7b90d1e4f661f074c6eff17165cab9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-262.md). Her mixed identifications and new edges give sufficient comparisons under a path congruence and a residue matching. The observation here is that for a dyadic-free graph with at least two bivalents the path premise is already restrictive enough, with no matching hypothesis. This argument is written. Her separate Lean ledger is not a formalization of these graph steps.

Let K be a nonempty finite simple graph of minimum degree at least two with no dyadic simple cycle. Let P be **all** its bivalent sites and \(s=|V(K)|\). Call a pair of distinct sites rigid here if all simple paths between them have one residue modulo some integer with an odd factor greater than one. The modulus and residue can both depend on the pair. Include paths through any other port. Disconnected pairs may be declared rigid.

**Claim.** If \(|P|\ge2\) and every pair in P is rigid, then K gives an unrestricted counterexample to #64 on **at most s sites**. Thus in a proper subgraph of an order-minimum unrestricted counterexample the all-pair congruence is impossible, even if the subgraph takes more than half the host order. Here proper for the order comparison means fewer vertices. In a connected K under the same hypotheses there are at least two end blocks, every end block is itself a one-defect witness, and each has at most one original port away from its joint.

When \(|P|=0\) take K itself. When \(|P|=1\), the simple identification of two copies costs \(2s-1\), as in the earlier reduction. No decrease is asserted there unless the comparison is actually smaller.

## The local path input

Use the [movable-end argument with one forbidden target](movable_gcd.md#one-forbidden-target). In a square-free simple 2-connected graph D, let all its bivalents except possibly **one** be allowed. Given an allowed bivalent u with at least one more allowed bivalent available, there is another allowed bivalent w for which the gcd of differences of u,w path lengths divides four. In particular the pair is not rigid.

Here are more details of the elementary part of that argument so the target exclusion is explicit. In a cycle take either of the two near-antipodal choices, of arc difference one in odd order or two in even order. Otherwise retain u and a second allowed bivalent t, suppress all other bivalents, and retain the lengths of the private strands. There are at least two branch sites as D is 2-connected and is not a cycle.

If two strands are parallel, their ends cannot be u or t. In the case of lengths one and two, use a u,t path through the unit edge and substitute the other one. The path exists by disjoint links to the edge ends, or by taking a two-fan after subdividing that edge. Two length-two strands would be a square. For a strand of length at least three, take a two-fan from u to its ends stopping there. Its two arms and the parallel alternative form a cycle through u, disjoint from the strand interior.

If the suppression is simple use the [innermost piece and cross edge](three_port_gcd.md#a-crossing-edge-in-a-simple-3-connected-graph) with the added u,t link regarded as virtual. At each separating pair take a component missing both current ends, cap it by an edge on that pair, and keep the two disjoint approaches from u,t, trivial at coincident sites. The approaches do not use the virtual edge since both ends are occupied. Only the new poles can lose incidences. This ends in a simple 3-connected graph with two internally disjoint paths between the new poles avoiding the virtual edge, and a strand joining their interiors. If that strand has length one or two, use the two paths and the two alternatives crossing in opposite directions. Extend all by the same two approaches. The crossed sum minus the uncrossed sum is twice the strand length, so the gcd for u,t divides four.

In either long-strand case the two strand ends lie on a physical cycle, with an approach from u to a different cycle site, missing the strand interior and meeting that cycle just at arrival. In the parallel case the arrival is u itself. In the innermost case it is the approached pole. Choose a midpoint w on the strand with the lengths a,b to its ends differing by one or two. There are **two** such choices interchanging a,b, so one avoids the forbidden target. For each end take either arc from the arrival to that end, followed by the appropriate strand segment to w. Prepend the approach. The two length sums via the respective ends differ by \(2(a-b)\), giving the claim. No prohibition on visiting the forbidden target internally was used.

## From end blocks to a strictly smaller comparison

Assume K connected. It cannot be 2-connected, by the local input without a forbidden target. In the block tree of K take any leaf block D with joint v. A bridge cannot be a leaf block, since its other end would have degree one. The block D is therefore 2-connected, with at least three sites. It is induced, since any omitted edge on its sites could be added preserving 2-connectivity. Every site except v has the same degree in D as in K. The only possible extra bivalent in D is v itself. By the local input forbidding just v as target, D contains at most one other bivalent. Indeed two such sites would give a nonrigid pair already on paths in D.

If D has one such bivalent u, there is another original bivalent w outside D. The joint v cannot be a bivalent in K, since it has at least two incident edges in D and a further incidence outside D. If v is bivalent in D, the local input applied to u and v yields variation whose difference gcd divides four. Append to each path the **same** simple path from v to w outside D. Such a path exists by connectedness and the end-block property. The resulting u,w paths are simple and retain the differences, contradicting rigidity. Hence v is not bivalent in D in this case. When there is no such u the joint is the only possible bivalent of D. This proves that **each** leaf block is a one-defect witness.

Two such blocks meet in at most one joint. The smaller one has order \(a\le(s+1)/2\). If it has no bivalent keep it. Otherwise identify the unique bivalent in two disjoint copies of this block. The resulting graph is simple, the joint has degree four and all other degrees are at least three. Every simple cycle stays in one copy since a crossing would repeat the joint. Thus its exact length survives and it cannot be dyadic. This yields order \(2a-1\le s\).

For disconnected K, if any component has at least two bivalents apply the connected proof there. Otherwise every component is already a one-defect witness. Use a smallest component, of order at most \(s/2\), and the same construction. This covers all cases.

## Application inside a minimal qualifying core

Let \(K=G[W]\) be [a qualifying core](pass250_review.md#which-order-is-large) with the strict inequalities on proper subsets. It is connected, since summing the failed inequalities on its components would contradict qualification, and has minimum degree at least two. When the claim applies, each induced end block D is a proper subset of W with deficit at most one. Therefore
\[
                      f(|D|)<1,\qquad |D|\le1111.
\]
In particular the unrestricted witness above has order at most \(\min(s,2221)\). This is a direct reduction on the **actual** graph, with no growing core hypothesis and no need for an explicit bound in the asymptotic theorem. If G itself were an unrestricted minimum, any original bivalent in K already implies s is smaller than the host order. This excludes exactly the stated rigid profiles with at least two ports there. With two, three or four ports and a 2-connected square-free K, the [fixed-pair step](fixed_two_spare_step.md) even supplies a change of one or two at **each** prescribed pair.

The modular condition in 262 is stronger than rigidity, since its odd modulus is common and its residues come from one potential. It does not follow from small deficit. Neither proof excludes a general core supplying many different noncongruent passage prices. The [stable modulus](stable_expander.md) on an anchor set is a separate situation. It does not put all the bivalent vertices of a small core into that anchor set.

## Controls

[Finite checker](check_modular_blocks.py) and [receipt](check_modular_blocks.txt). The fixtures check path differences with a forbidden target, also in a cycle, and a situation in which an entry through the joint transfers the obstruction to two nonjoint sites. No finite experiment certifies the general block decomposition.

~~~sh
python -B check_modular_blocks.py
~~~
