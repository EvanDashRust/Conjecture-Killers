# Charging a joint whose two exits miss its height window

31 December 2026 UTC. This disposes of the first alternative of [interior activation](interior_activation_windows.md#2-local-conclusion) at the separated intermediate heights of a private ear. Only one height scale is used for the contradiction. The gain is the unbounded detour ratio **at the actual distance to a recipient**, not a count of labels at the nominal window scale.

## 1. Setup and conclusion

Use the extremal terminal test, initial deletions, eligible-center exclusion and separated private ears of [the shell argument §§2–4](escape_shells.md#2-selecting-a-test-that-cannot-pay-for-another-independent-menu). Write S for the cut and retain intact [two-entrance sides](far_ear_isolation.md#2-a-fixed-height-witness-and-two-entrances) avoiding original damage, one in each of \(d^{1-o(1)}\) different connected components off P and S. The additional discarded ears and cut sites in the two-entrance test are allowed. The first cut \(S_0\) already puts the ordinary P contacts in a range of diameter at most \(h_0=d^{1-\epsilon/50}\). Keep \(|S|\le d^{1-\epsilon/3}\). Write x for the chosen original P start of a record. Assume the initial approach and every tested arm inside its region are private off P and S, meet P only at x except for the final S label when occupied, and lie in the original open component of \(G-(P\cup S_0)\) incident to x, apart from the indicated ends. This is the placement in the cited applications.


Take \(d^{1-\epsilon/100}\le T=o(d)\). At a record consider a family of centers c in the f-coordinate, at mutual separations at least T, each at distance at least \(\delta d\) from \(f(x)\), \(\delta>0\) fixed. Suppose the following is available at at least \(\delta d/T\) centers. A joint u satisfies \(|f(u)-c|\le C T\), C fixed. At that joint there is a true one-joint piece with two actual S exits as in [the one-joint lemma](width_distance_power.md#4-both-real-exit-choices), both of f-distance at least \(\delta T\) from u. Its whole menu to either indicated label can be preceded by an approach from x avoiding all other labels and the open piece. There is no independence requirement **within** one record. A fixed constant factor in T or a fixed bounded multiplicity of the centers can be allowed by adjusting constants.

This is impossible on \(d^{1-o(1)}\) records. In particular, if each record offers these systems at one of \(O(\log d)\) candidate scales, selecting the scale on a largest sublist suffices.

## 2. Both labels cannot be distant on the original scale

At a center choose a nearer label h, breaking ties arbitrarily, and put \(r=|f(h)-f(u)|\). Uniformly outside a negligible fraction of records we can require \(r=o(d)\) at **every** considered center. Otherwise for a fixed \(\eta>0\) we have a sublist of \(d^{1-o(1)}\) records, each with a center for which both labels have distance at least \(\eta d\) from its joint. Choose one such center per record. If both labels are separated from their respective **starts** by a fixed multiple of d on a comparable sublist, [the reserved-menu argument](escape_shells.md#2-selecting-a-test-that-cannot-pay-for-another-independent-menu) applies since \(d^{1-o(1)}/|S|\to\infty\).


In the other case select a label a at f-distance \(o(d)\) from its start, uniformly on a sublist of this size, by diagonalization. Its reduced terminal distance is at least \(\eta d\). When a is on P, the actual jump is eligible in [the initial exclusion](escape_shells.md#3-localizing-components-and-excluding-cheap-independent-jumps) at the rounded-up radius
\[
                  \max(10h_0,2|f(a)-f(x)|).
\]
Indeed this is \(o(d)\), and the joint test has bounded damage, a unit step, linear excess cardinality and terminal distance greater than a twentieth of that radius. The true approach may be fixed. For off-P choices take two records sharing one such label. The starts again differ by \(o(d)\). Join their arms at that label, with one menu fixed. Use the analogous radius at the first start, enlarged to four times the larger of the two displacements if necessary. If the label is not in \(S_0\), it belongs to the original off-core component through its incidence to the tested piece. If it is in \(S_0\), its height is within the radius. No other S label is visited. All open components used have ordinary contacts in that same window. Thus this also violates the exclusion, proving the uniform assertion.

## 3. Exposing a common direction of labels

Now
\[
              \delta T\le r=o(d),\qquad
              |f(h)-c|\le r+CT,\qquad
              |f(h)-f(x)|\ge\delta d/2 .                         \tag{1}
\]
Each selected movement has an actual menu at its own joint with maximum \(p\ge q r\) for a **common** \(q\to\infty\), a unit pair and excess cardinality at least a fixed fraction of p. This is the uniform form of [sparse logical detour](sparse_logical_detour.md) and the one-joint test after deleting the unused label, since the distance is at least r, which tends uniformly to infinity, with at most three damaged sites. These estimates use the joint-to-label comparison before prepending the fixed cost of reaching the joint.


By keeping a fixed positive fraction of the centers per record and then a fixed positive fraction of the records, consider just one of the three possibilities for h: off P, to the left, or to the right. Throughout we have at least \(\lambda d/T\) centers per record, \(\lambda>0\) fixed, and \(d^{1-o(1)}\) records. For off-P labels no change of the held path is needed.

In the occupied case reflect if necessary to put the chosen labels to the right. Restrict starts to an interval of diameter less than \(\delta d/4\) at a fixed loss. Thus every chosen label lies to the right of the whole interval. On **each** record there are two groups of at least \(c_\lambda d/T\) centers such that all their labels in the second group are at least \(c_\lambda d\) to the right of every label in the first. Indeed take the bottom and top quarters in center order and use their T separation together with the uniform \(o(d)\) displacement in (1). Round a separating cut to a grid of sufficiently small fixed mesh in units of d. Choose a common cut on a sublist of the same order.

From a start to the right of the rest of that sublist make one jump to one of its second-group labels using any fixed price. Keep the first groups on the other records. The jump has removed all their labels from the path. Every held start is before the jump, every held label after the jump start and strictly before the landing, and no transit for the jump visits any other label. We have reached the off-path situation while retaining all the specified quantitative data up to fixed constants.


## 4. Decreasing-radius matching

Divide the remaining list into \(\lceil d/T\rceil\) consecutive bins of nearly equal numbers of starts. Even the smallest bin has at least \(T d^{-o(1)}\) records, which dominates \(|S|\). In each bin disallow as centers the first occurring record of each label, retaining those records as anchors. Every usable record therefore has an earlier distinct record in the same bin for each of its labels, and we retain records in every bin. The record at that earlier occurrence need not have the same center or r. Its actual transit can be used at any one fixed price.

Each candidate joins its bin to h with radius r. Process the candidates in decreasing r, greedily using one if both its bin and label are still free. We have
\[
                                 \sum_{\rm selected} r\gtrsim d .
\]
If every bin was matched this follows from \(r\ge\delta T\). Otherwise take a retained record in an unmatched bin. Every one of its candidate labels has a selected occurrence with radius at least as large. Thus all its center coordinates are covered by the intervals around the heights of the selected labels of radius \(r+CT\), using their **selected** r values. Each interval covers at most \(1+2(r+CT)/T=O(r/T)\) of the considered centers, proving the bound in this case as well.

Each selected movement and its earlier anchor can be used via the common label as a single replacement in its bin on the held path. Movements of different bins are simultaneous. Indeed their open parts are private, their distinct selected labels are off the held path, and their ordinary tips in different bins lie in disjoint intervals. All the selected variable joint menus therefore add freely inside a true terminal menu up to translation. By [the list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) their maxima sum to \(O(w)=O(d)\) apart from a bounded number of exceptional terms. The latter remove only \(o(d)\) from the radius sum by (1). The remaining maximum sum is at least \(q\cdot\Omega(d)\), a contradiction.

The argument needs no estimate at a specified power for the divergence of q. The simultaneous costs here are those of the real one-joint turns, before any merger.


[Finite checks](check_interior_activation.py) and [receipt](check_interior_activation.txt) test 500 temporal interval covers, 500 radius matchings and the elementary prefix and power-signature calculations. They do not check the existence of the required graph pieces or verify any limiting statement.
