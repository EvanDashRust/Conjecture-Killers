# Unclipped prices for arms with any fixed ratio of bare to nonbare cost

31 December 2026 UTC. Combine [giant slot access](giant_slot_access.md) with [the long-arm budget](long_arm_budget.md). These statements are in the lowest macroscopic opening of a width failure, at the original one-defect comparison. The individual term in the access lemma was crucial.

## 1. Uniformly small nonbare bills

Let P be any simple logical path in this opening, even one that does not extend to the actual marker ends. Take simple logical arms from distinct sites of P, internally off P and disjoint including tips except for possible repeated final sites. The starts are disjoint from the final sites. Write \(b_i\) for the total of **true slot maxima** on the nonbare steps of arm i. Outside \(o(M)\) arms,
\[
                            b_i=o(M)                             \tag{1}
\]
uniformly. This conclusion needs no bound on the number, degrees or order of the final sites, or on the number of additional bare steps on an arm.

In fact on any single arm, [the arbitrary-path charge](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root) pays \(O(w)\) for slots up to w and bounds the number of others absolutely. Thus \(b_i\ge\epsilon M\) for fixed \(\epsilon>0\) would require a particular slot of maximum at least \(c_\epsilon M\). Stop the arm at the near end of the first such edge. These approaches are disjoint even when the original final sites were not distinct. Apply [the access theorem](giant_slot_access.md#1-statement), and let \(\epsilon\) tend to zero sufficiently slowly. This also proves the same assertion with an arm replaced by a collection of possible paths on one common private support, by choosing just one path maximizing the nonbare bill in each support.

One may apply (1) to all but \(o(M)\) different components off the path, with a distinct assigned contact on P per component, when testing the **entire** internal set of slot maxima on one passage per component. More explicitly, if some slot touching or internal to a component exceeds \(cM\), the assigned contact reaches an endpoint of that slot by a path with open part in the component and no other visit to P (trivial at the contact when appropriate). Thus on all but \(o(M)\) components, the largest single such slot maximum is \(o(M)\) uniformly. The same arbitrary-path charge then gives (1) uniformly for every simple passage through each surviving component. One does not have to arrange the assigned contact as one end of the eventual passage being priced.

## 2. Summing per receiver

In the terminal-path setting of [long-arm budgets §2](long_arm_budget.md#2-application-to-station-arms), allow any fixed \(A\ge0\) in the condition
\[
                            \lambda_i\le A b_i ,
\]
where \(\lambda_i\) counts the additional real bare steps. Discarding the exceptional arms of (1) gives \(p_i=\lambda_i+b_i=o(M)\) uniformly. Hence after the further deletions in that theorem the **actual** per-label maxima sum to \(o(M)\). The limitation \(A<1/2\) in the direct three-reflection argument is unnecessary here. This conclusion still requires the terminal-path hypothesis and the sparse number of labels in the budget theorem. No statement of this kind follows if the individual price can be dominated by an uncontrolled number of bare steps.

## 3. Inputs and finite checks

The [geometry controls](check_giant_slot_access.py) and [output](check_giant_slot_access.txt) exercise the three-contact auxiliary completions, the two-entrance construction including a single clean separator, and the cuts for disjoint stems in finite examples. The [formal-track and arithmetic checks](check_formal_track_edge.py) with [receipt](check_formal_track_edge.txt) independently enumerate track pairings versus circuit totals with a dummy price, and test the three unequal-spacer reflection identities and the equal-subdivision interpolation bounds. They use NetworkX. They check only the indicated logical or numerical facts. The written proof of [simultaneous shortening](simultaneous_short_access.md) also needs the existing clipped-distance theorem, and the topology checks do not test that asymptotic result.
