# When all the low choices have one parity

1 January 2027 UTC. The missing parity of an individual menu can be arbitrarily expensive. Here it is handled by the parity of **the entire selected circuit**, with no use of that other price. Use this with [the growth selection](balanced_support.md).

## 1. Physical lemma

Take the physical support L of [rail systems §1](rail_system.md#1-a-physical-statement), total realized length \(O(m)\), cycle rank \(O(m/P)\), \(P\to\infty\), no bridges or isolated sites. Assume every cycle of L is even in the fixed realization. Take private arms with distinct starts, separate start and destination roles, interiors off L and all labels, meeting only at shared destinations, and no L edges. Destinations are on L or at z external labels. The whole physical union is dyadic-free. Use one of the following types uniformly across a list. Fix \(\gamma>0\).

* **Bounded relative maxima.** Arm i has one parity on an interval \([l_i,u_i]\) with \(u_i\to\infty,\ u_i\le CP,\ u_i-2l_i\ge\gamma u_i\). It offers every integer of that parity in the interval up to \(o(u_i)\) omissions. Set \(t_i=u_i\).
* **Long exact progressions.** Arm i offers every integer of one parity in \([l_i,u_i]\), with \(u_i\ge P,\ u_i-2l_i\ge\gamma u_i\). Set \(t_i=P\). There is no upper bound on \(u_i\) in this case.

Then the number of arms is at most \(z+o(m)\). In the first case one may also use a single initial cycle of either parity if its logical projections admit the clipping check in §5. Extra prices outside the tests need not have a specified parity.

## 2. Reduction to contacts on fixed rails

As in [rail systems §2](rail_system.md#2-choosing-active-circuits) set aside **one** mate of smallest \(t_i\) at each external label. Junction starts cost \(O(m/P)\). The unweighted graph indicators of two degree-two sites in a uniform even subset either agree identically, or the first occurs and the second is absent with probability one quarter. In the first case every selected circuit through the first includes the second. For an external label, take the second site to be its mate's start. Use the **whole tested menu** on that stem when it is traversed. In the first case of §1 it has upper end at most \(t_i\) for each retained arrival there. If two arms turn directly at one label omit its stem altogether.

This gives the following cases after taking an even subset and decomposing it into simple cycles. They suffice by the same expectation argument as there.

1. Arms with a destination or a stem anchor on their own selected cycle D.
2. Arms from selected cycles to unused degree-two portions, directly or by a reserved stem.
3. Arms to actual external labels or junctions from a list of \(O(m/P)\) sites, off their respective cycles. This includes the labels with mates at junctions.

Here and below the last case can use the actual label without its mate. In case 1 one can treat a junction destination as an ordinary repeated contact on D. In cases 2–3 cut all selected and unused rails at junctions, discarding junction vertices from these rail pieces, so that the rails are disjoint from each other and from the target labels. Also open any uncut cycle components. There are \(O(m/P)\) such pieces. Each remains at its physical length. Case 1 can work separately on each D without these cuts. Each cycle rank contribution permits at most one cycle in the decomposition, so the number of those cycles is \(O(m/P)\).

## 3. A signed bin count with parallel links

Work at \(s\le t_i<2s\) with s dyadic in the first case of §1, and \(s=P\) in the second. Use disjoint rail bins of physical diameter at most \(\eta s\), \(0<\eta<\gamma/20\), and singleton labels as bins. For a link between two different bins assign a bit equal modulo two to
\[
         \text{arm parity}+\text{stem parity if used}
                    +\text{two rail coordinates within the bins}.
\]
A singleton outside label uses coordinate zero. On a simple projected cycle, including a parallel pair, use the genuine rail turns. A repeated anchor at a meeting of two links of the same label is replaced by their direct turn at that label. This deletes **two copies of the same stem parity**, leaving the total bit unchanged. No third use of that label occurs since all its links have their anchors at the same site, and each bin is visited just once. The realization is one simple physical circuit for all choices on the used arms.

The projected cycle cannot have bit sum zero. In that case all resulting prices are even. In the long-progression case the actual progressions add to a full progression of difference two. The excess from the arms is at least \(\gamma s\) per projected edge up to bounded rounding, and the stems that are present add their own positive excess. The turns cost at most \(\eta s\) per projected edge. This forces a power of two.

In the first case the same calculation applies after trimming \(o(s)\) per used link. Here are the details. The sum on one link, including its stem when present, has \(o(s)\) missing prices in the indicated parity on its nominal sum interval, by ordinary integer sumset addition after division by two and rounding the endpoints. This remains true for a much smaller stem. Each link has span at least \(\gamma s\), upper endpoint at most \(4s\). Take two links first. At target prices of the proper parity separated from both outer endpoints by more than twice the combined holes plus a constant, the number of representations in the two complete progressions exceeds the hole count. Hence the sum includes a progression of step two with endpoint losses \(o(s)\). Every other link adds its nominal range up to \(o(s)\) endpoint loss by overlap in the correct residue, since its internal gaps are \(o(s)\). The resulting positive excess again forces a power of two. All prices are large here.

Consequently a multigraph of these links on b bins has at most \(4b\) edges. There are at most two links per pair, since two equal bits would give a forbidden parallel pair. The underlying simple graph is 2-degenerate. At an endpoint of a longest path, three different neighbors on that path would include two whose incident-edge bits plus the path bits from the endpoint agree. Their two incident edges and the path between them give a zero-bit simple cycle. Apply this in every subgraph. This proof uses no stronger restriction than even projected cycles of length at least two **in bit sum**, allowing odd numbers of edges.

## 4. Summing and treating returns in one bin

For cases 2–3 of §2 all links are between different bins. In case 1 open D at one original logical edge for the ordering. Use all remaining vertices of the ordering as sites, with their actual coordinates. Count also any links in case 1 with anchor separation at least \(\eta s\), reducing bin diameter strictly below that threshold. The number of bins summed over the relevant pieces or cycles is \(O_\eta(m/s+m/P)=O_{\eta,C}(m/s)\). Thus §3 pays \(o(m)\) links over all bands by a geometric sum from \(\min t_i\to\infty\). At every smaller fixed \(\eta\) the conclusion persists. Only case 1 with ordered spans \(o(t_i)\) uniformly could have a positive fraction, by diagonal choice.

Remove selected cycles shorter than \(aP\) at a cost \(O(am)\) starts. In a contrary linear list choose a sufficiently small fixed a. Some one D of length L at least \(aP\) has a fixed positive density of these starts. Greedily take disjoint closed spans in decreasing \(t_i\). Each selected span blocks \(o(t_i)\) starts, since the blocked spans are \(o(t_i)\) long as well and the coordinates of starts are distinct integers. Thus \(\sum t_i/L\to\infty\) on the selection. Keep the ordering edge of D and replace the disjoint spans. Distinct selected spans use different anchors, hence different stems. No other rail visit occurs.

The baseline D is even. If the resulting circuit is odd, omit just one change whose parity differed from that of its old span. Such a change exists. The cost lost in t is \(O(P)=O_a(L)\), so the retained sum is still superlinear in L. The long exact progressions now add directly. In the other case each used term on the entire closed replacement is dense in its parity, with diameter at most \(O(P)\) and largest endpoint at least h tending to infinity uniformly. After translating and dividing by two, difference gcd is one by near-full density. The [uneven sumset estimate](../astra63/uneven_sumsets.md) fills the required parity up to endpoint losses \(O(P)\), since the summed excess cardinality is at least a fixed fraction of summed diameter. Aggregate excess dominates these losses and the uncovered L portion. Either way the even progression contains a power of two, impossible. Sending a small, or arguing from a proposed positive density, proves §1.

## 5. The one initial cycle

When L is the initial real cycle C of a macroscopic rigid opening below N, its physical length is \(O(M)\) and at least \(cM\). Use \(P=M\) up to fixed factors for the first type. No parity of C is required in §§2–3. At the last disjoint replacements in §4 use **all** selected changes and their actual logical paths. Each gives the entire indicated test, so its upper endpoint up to \(o(t_i)\) is no larger than the sum of its true slot maxima. The resulting logical circuit is real and simple. By [clipping](../astra63/clipped_routes.md#1-scope) all but a fixed number of slots cost \(O(M)\) in total true maxima. The few changes meeting any such exceptional slot each have \(t_i=O(M)\) and thus also total \(O(M)\) in t. This contradicts the greedy lower bound without assuming the altered circuit has even parity. This version uses genuine whole logical paths off C, with the given private physical realizations. It is not a claim for arbitrary odd numerical cycles.
