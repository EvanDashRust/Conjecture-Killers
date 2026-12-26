# Width survives arbitrary incidences to a sparse set of exterior vertices

Let X be finite, simple and dyadic-free of order at most the [one-defect minimum](terminal_comparison.md) N, infinity allowed. Let F be a connected physical subgraph with distinct terminals, distance d and maximum simple terminal price b. Allow u marked sites in F and a set Y of **actual** exterior vertices. All unmarked sites have every incidence of a finite simple 3-connected host H, counting F and edges to Y in X. Take X inside H. Let M be at least ten, at least \(u+|Y|\) and at least two plus the maximum simple path length in F. Write \(w=b-d\) and \(L=\log_2(2M)\).

**Width theorem.** Under the previous comparison inputs,
\[
                       d=O((1+w+u+|Y|)L^{205}).               \tag{1}
\]
This bound on width counts **vertices of Y**, even when they have unboundedly many incident edges. The conclusion is not an assertion about filling the spectrum. It applies in the [gap region](gap_leaf.md) with \(M=O(b_{\rm ambient}^2)\).

Use a contrary sequence for (1). Its orders are unbounded, so N is infinite and all finite one-defect comparisons hold. This convention gives no numerical test for an individual finite N. We use [the congruence estimate](congruent_section_distance.md), its [finite decorated strand input](unbounded_group_strands.md), [the rung budget](rung_budget.md), and the [nested ladder calculation](nested_exit_ladder.md). These are written results with the dependencies specified there.

## A descent preserving actual terminal paths

At a two-terminal task write n for distance, B for maximum and \(v=B-n\) for width. The task is connected and physical. Every **internal** site has its full host star counting edges to its current exterior labels unless marked. The two terminals need not have full stars. A terminal at any stage cannot be internal to a descendant. We charge endpoint losses separately on reassembly.

Keep a zero-width task unchanged. At positive width stop if \(n\le10v\) or \(B\le 4L^{200}\), replacing the task by a shortest path and marking all its sites. Otherwise do the following in order.

* **Series.** If a vertex separates the terminals, split there into two tasks, keeping components attached only at the separating site aside to restore at that site in the final graph. Use the two components containing the respective ends with all incidences to the joint. The maxima, distances and widths add. Each child has moved at least one terminal inward.
* **Parallel.** Otherwise ignore components hanging only at either terminal. Count the direct edge as a branch if present, and take each open component touching both terminals with all its edges to them as one branch. If there are at least two branches, retain just one, charging both endpoints for the final graph. If possible choose a branch of strictly smaller width. If not, all branches have the same distance and maximum as the task. Call this a **free choice**, to be specified below.
* **Two rails.** Now the terminal block is 2-connected, the terminal edge absent and the open interior connected after omitting the terminal pendants. Take two internally disjoint terminal paths of maximum total length. There is at least one rung. Use [the budget cut](rung_budget.md#a-cut-and-one-retained-rail), keeping its shorter rail task U. At m disjoint rungs in a maximum family, the decrease in width is at least \(m/6\). The cost besides charging the terminals is at most m new marks and labels combined.

In either nonseries step omit the ignored terminal pendants, already covered by the endpoint charges. For the last step write X' for the shorter rail, Y' for the discarded rail, T for the separator off the two terminals. New labels are internal sites of Y' belonging to T. Every newly marked separator site retained in U has a path to the interior of Y' missing U after its start. Indeed of the m disjoint rungs follow the one through that site toward Y'. After the separator site it has no further T site and is on the discarded side.

Each child terminal path extends to a parent terminal path. Connections used for this in series are private to the outside and in other steps the contacts stay fixed. Any chosen connections cost in total at most the parent maximum minus the child maximum. The procedure terminates by decreasing order or size. The final graph has constant terminal spectrum, of distance at least d. Indeed only series pasting and restoration of hanging components remain, with every leaf constant. All dropped incidences are at marked vertices or go to actual exterior labels by the cut construction. In particular a joint where pendants were set aside is still present in the reassembly of both its children. No new label inside one task can meet the retained part of a different task, since the only shared sites are terminals.

Charge each step the decrease of its width against the sum in its children, charging positive stops fully. The charges sum to w. The number of paid nonseries steps, positive stops and series branchings into two positive children is \(O(w)\), using the tree of positive tasks for the branching count. At most \(6w\) new internal marks and labels arise at rail steps. Stops cost \(O(wL^{200})\) marks. Free choices cost just their terminal charges, so they do not increase **internal** mark counts at later steps. Every task has \(O(M)\) internal marks and exterior labels. The key bound is on the number f of free choices,
\[
                    f=O((1+w)L^2)+o(b/L^3).                 \tag{2}
\]

## Choosing a node that can be folded at once

Call a free node clean if it has no internal marks (ignoring terminal pendants), and replacing **all** exterior label incidences of its internal sites by edges to one common fresh apex gives a simple dyadic-free graph. Keep both terminals, without adding exterior edges at them. Internal sites of the node in this paragraph include all of its branch interiors, not just those of the branch that will be chosen.

Consider a run of free steps and series steps with just one positive child. Stop each run and every lookahead at a paid step, a stop, a positive branching or a change in \(\lfloor\log_2 B\rfloor\). These are the events. We describe a policy, with \(H_0=\lceil 30L\rceil\).

* Reach a clean free node or an event within \(H_0\) free choices.
* After a clean node, on this run move the left terminal, then the right terminal, repeating, or reach an event. Each such request can be met within \(H_0+1\) free choices. Stop the lookahead when the requested movement first occurs.

Here terminals are ordered by the original direction, and a zero-width child arising beside the positive child in series is set aside for final assembly. To prove the policy, if all continuations avoid the desired event to depth \(H_0\), use two children per free node and pass through intervening unary series steps. This yields \(2^{H_0}\) free nodes at the frontier, with the same inherited label set S and no new internal marks. Their interiors are disjoint and avoid all frontier poles. Two frontier nodes can share at most one pole. In fact when they first diverge the two chosen branch interiors are disjoint, and at least one pole moves before the next free choice in each. A single selected branch has connected open interior and no direct edge, so another parallel choice at those same ends is impossible. Moved sites cannot return.

Discard nodes with internal marks, at most \(O(M)\). Each remaining node has two nontrivial branches, with internal neighbors at both poles in each branch. Each branch sees S by host connectivity, since it would otherwise have just two outside neighbors and there is another branch. For a specified common pole a, the number of these nodes containing a is \(O((1+|S|)L)\). Fold the external label incidences together with a, retaining the other pole. If there is no double incidence, the merged vertex has degree at least three, all internal sites have their degrees and the other pole has degree at least two. A dyadic is forced. It opens to a power path between different sites of \(S\cup\{a\}\), since equal endpoints would give an actual dyadic. A double incidence already gives a price-two opening. The other poles in these tests are distinct. Thus the openings are internally disjoint, miss the whole label set internally and have price at most \(M+2\). The [projection bound](congruent_section_distance.md#Paying-for-failures-of-individual-folds) proves the claim. This already proves the requested-pole part of the policy.

For the clean-node part, greedily select a family of pairwise site-disjoint frontier nodes, losing at most a factor \(O(ML)\) by the pole count. A failure of the S fold in each selected node gives a disjoint opening on S, again of price at most \(M+2\). The same bound gives \(O(ML)\) failures, far below the family size. This proves the policy. It may be restarted at any event. There are \(O(1+w)\) runs before the cuts at bin boundaries. Since B never increases down a branch and is at most M, the resulting number of runs is \(O((1+w)L)\). Prefixes chosen by the policy realize all the claims even when different continuations would pay their events differently.

## Geometry at one scale

Restrict to the positive tasks at \(D\le B<2D\), for a fixed dyadic D. They form chains since child maxima add or decrease. The number of chains is at most \(b/D\), by taking incomparable highest nodes in the descent. At a step proceeding to its child on the chain, view the connections to the child's two terminals as left and right rails. Use any one actual path for a series connection. Each rail extends only inward, with the two sides disjoint. The maximum bound gives, from a task i to any descendant j on the chain,
\[
                    B_i-B_j\ge l_{ij}+r_{ij},                \tag{3}
\]
the distances along these rails. A free choice supplies a rung between its two poles by any discarded branch, of maximum \(B_i\). Its interior is off both rails and off all later tasks, and contains no earlier rail site. Along the chain, different discarded interiors are disjoint. One pole can stay fixed at a step. To take a physical ladder we separate indices on **both** rails.

Cut the chain into runs at the events above. In each run exempt an initial \(40(H_0+1)\) free choices, or all if shorter. Across all scales this exempts \(O((1+w)L^2)\) steps. In every run with a remainder, the exempt portion has a clean node and, after it, at least ten free nodes ordered strictly on both rails, with both poles moved away from the start of the run. Indeed after reaching a clean node, until any given request is met or an event occurs the policy uses at most \(H_0+1\) free choices. Any \(4(H_0+1)\) consecutive choices after this initial request suffice to move both terminals and see a later free node. For the count of ten use the sharper bound that after the initial \(H_0\) choices, three consecutive **completed** requests, including the possible unfinished one at the beginning of a subinterval, cost at most \(3(H_0+1)\) further free choices. The last two give both moves. Thus one may pick ten at spacings \(3(H_0+1)+1\) inside the exempt portion. We need only three.

Take as common fold the earliest clean node furnished in a run with a remainder in this chain. All remaining choices anywhere in the chain descend from it. Write S for its label set and z for its folded vertex. The fold is taken on the **whole** node before choosing a branch. It is crucial to show that subsequent cuts cannot keep adding fresh missing incidences to the rungs being used.

## Exits created later cannot reach far into a ladder

In each run with a remainder, choose a subsequence of its nonexempt free choices spaced by \(4(H_0+1)\) in number of free choices, starting with the first. Pick one discarded branch at each as its rung. This keeps at least a fraction \(1/(4(H_0+1))\). By the preceding movement rule the selected poles are strictly ordered on both rails, including between runs.

Each selected rung interior has all its original incidences counting its two poles and S. Indeed it was unmarked at the common fold. Besides its contacts, a series or parallel choice cannot cost it any incidence. Suppose a rail cut after the common fold has introduced in this interior a mark or an incidence to a new label. In the graph **just before that cut** there is a path from this interior to the interior of its discarded rail Y' missing the retained task after the start. For a label use the lost edge. For a mark use the path through the separator described above.

From the terminals at that cut follow the left rail into the current run. Before the selected rung, traverse two earlier discarded rungs of that run, first left to right and then right to left, using the intervening right segment. Use the exempt choices after both terminals have moved. Take each at its full maximum, at least D. Continue on the left rail to the selected rung, then through its connected interior up to the start of the exit. Follow that exit and finish toward the **right terminal of the cut** along Y'. This is simple. The two earlier rungs lie in the retained task and the portion using Y' is fresh. The right terminal has not been visited because the earlier right tips were already strictly inward. A current-run rail cut before the selected rung can only be at or before the beginning of this run since cuts are paid events. Thus the two exempt rungs are available after every relevant cut. This gives a terminal path of length at least \(2D\) in a task of maximum less than \(2D\), impossible.

In particular each selected rung interior sees S, by 3-connectivity. There are other sites outside it besides its two poles, even within the earlier clean task. After folding, any two single-incidence contacts among its two poles and z have different inward sites. If both poles use one common inward site as their sole neighbor, their only simple passage through this branch has length two, contrary to its maximum at least D. If a pole and z both use one common inward site as their sole neighbor, the unique z incidence represents just one original edge, since the fold was simple. Deleting the common neighbor and the other pole in H would separate the rest of the interior from the first pole. The interior has other vertices because the maximum is at least D. This contradicts 3-connectivity and verifies the contact conditions.

Every rung has passage difference gcd one or two, for the prices **avoiding z**. In its terminal core, each internal bivalent has either a direct edge to z or an attached component whose only other exits are to z in the fold. In the latter case it had at least two real labels by host connectivity. The fold is simple and dyadic-free and supplies the private decoration of [short strands](unbounded_group_strands.md#Physical-setting), by the one-defect test after a possible leaf pruning. Thus the [finite congruent piece result](unbounded_group_strands.md#A-finite-congruent-piece-is-a-short-path) applies to the terminal core. If it has terminal leaves or joints, apply that result to each nonbridge block in the chain. At an internal site of such a block its bare star in the core is full. A common congruence modulo \(g>2\) transports to each block and would leave only bridges. A chain of just bridges has at most three edges by the three-consecutive rule. This also excludes a constant spectrum. All estimates concern a branch of growing maximum.

If long selected ladders occur along a subsequence, an ordinary two-pole for comparisons exists. Indeed take the common folded clean node including both its terminals, omitting any terminal pendants. Its apex has degree at least three by the distinct rung interiors reaching it. Each terminal has degree at least two by the parallel choice. Every other site has full degree. The one-defect test forces both terminals to be bivalent. The node is a finite dyadic-free ordinary pole. Take **one** such example as a fixed comparison for the sequence.

The selected choices therefore form a [nested exit ladder](nested_exit_ladder.md) in the common fold. Its rail and arm prices satisfy that lemma by (3), by \(B\le M\) and the physical path bound up to a last label edge. Nonstopped tasks give \(D\ge L^{200}\). There are fewer than \(D^{.94}\) selected rungs in each chain eventually. Multiplying by the spacing cost, summing the \(b/D\) chains and using the geometric tail over dyadic D, the total number of nonexempt free choices is
\[
              O\left(b L\sum_{D\ge L^{200}}D^{-.06}\right)
                       =O(b/L^{11}).
\]
With the exemptions this proves (2).

## Closing the width estimate

In the reassembled constant-price graph there are
\[
            O(u+(1+w)L^{200}+f)
\]
marked sites and \(O(|Y|+w)\) exterior labels. Include both terminals among the marks. For use of the [congruence bound](congruent_section_distance.md), drop hanging components containing a mark off the terminal core, transferring that mark to their attachment. Any remaining component hanging at an unmarked site has at least two different exterior labels by host connectivity. Its only other outside site is the joint, and two terminals and the rest of the long core are outside. No internal loss occurs elsewhere. The final terminal distance is at least d. Applying the bound with modulus four gives
\[
            d\le O((1+w+u+|Y|)L^{202}) +o(b).
\]
Here (2) absorbs the cost of the free choices. In the contrary sequence \(w=o(d)\), so \(b\sim d\). This is impossible and proves (1).

The proof uses no upper bound on the number of vertices in terms of M. Nor does a width such as \(d/\log^{205}(2M)\) alone imply that all intermediate prices occur. Transferring this growth to independent physical menus is a separate problem. No new Lean check is asserted.
