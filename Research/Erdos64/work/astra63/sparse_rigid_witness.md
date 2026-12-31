# A macroscopic parity shortage forces a long cheap rigid traversal

31 December 2026 UTC. Written application of [the binary midpoint argument](binary_midpoints.md). This is a lower-prefix test; it does not assume the terminal maximum is above the logical price scale. The outcome is one rigid path with physically priced supporting routes.

## 1. Statement

Let X be an actual ordinary two-connected raw with two bivalent terminals, all other sites full, no dyadic cycle, and order strictly below the one-defect minimum N. Take \(H\to\infty\). Suppose that for constants \(c,C>0\),
\[
                  c H\le p=\max A_X\le C H,\qquad
                       |A_X\cap[1,H]\cap(\sigma+2\mathbb Z)|=o(H)
                                                                  \tag{1}
\]
for one prescribed parity \(\sigma\). No control is assumed on the other parity.

Some genuine rigid occurrence in the ordinary derivation has a logical terminal path P whose true minimum traversal has length m with
\[
                  m=\Omega(H),\qquad m\le H/64 ,
\]
and all but \(o(H)\) of those physical steps are **bare logical edges of this rigid opening**. There is one actual exterior translation of price at most \(H/16\) inserting every price of the occurrence into \(A_X\). Thus the same parity shortage holds at the prescribed terminals of the opening, with adjusted parity, up to at least \(H/2\). All constants may depend on c,C.

## 2. Steps that cost little at the chosen reference

Fix \(0<\lambda<\min(c/4,1/1000)\). Call a raw live if its maximum is at least \(\lambda H\). Use a tree of actual substitutions with reference prices as specified below, visiting only live raws whose existing reference translation \(F\) into X is at most \(H/16\). The true minimum of every live raw is \(o(H)\) uniformly by [physical detour divergence](physical_detour_diverges.md), since its maximum is between \(\lambda H\) and \(C H\). At any live raw a terminal price in
\[
                          [\lambda H/4,\lambda H/3]
\]
exists by [vanishing gaps](vanishing_gaps.md).

On any one terminal template of cost at most \(H/64\), the sum of maxima of all its nonlive **raw terms** is \(o(H)\), uniformly. If not, take a sublist stopping when its summed maximum reaches \(\delta H\) for sufficiently small fixed \(\delta>0\). The total is at most \((\delta+\lambda)H\). Either one raw supplies at least half the total, in which case use its [linear parity count](linear_raw_parity.md), or reserve any one for a unit pair and add the ordinary counts on all others. Fix all positions outside the sublist at the original prices. This gives \(\Omega(H)\) true prices of parity \(\sigma\) below H in X, impossible. The number of live terms used on any template, expensive or cheap, is at most \(C/\lambda\), since they can all be maximized independently on the chosen traversal. The unit joins inside the nonbare slots of the template cost at most twice the number of raw terms in these slots.

Suppose the asserted rigid conclusion fails. In particular on every rigid node satisfying the reference restriction there are only \(o(H)\) bare edges on any terminal template of cost at most \(H/64\). Otherwise pass to such a subsequence, minimize prices on that template, and obtain the conclusion by the preceding paragraph: nonlive terms cost \(o(H)\), the bounded list of live terms take their \(o(H)\) minima, and the joins cost \(o(H)\). Thus the failure can be taken uniformly by choosing a sequence on which the greatest proportion for these cheaper requested paths vanishes.

At a rigid node take a template realizing the displayed price window. It has a live child, since the nonlive terms and bare and joining edges cost only \(o(H)\). Choose any live occurrence on this template. Its movement outside the chosen child, minimized over templates containing that child, is \(o(H)\) by the same estimate. Keep just that child.

At a parallel node **each** branch has minimum \(o(H)\). One does by the whole raw minimum. If another does not, its true maximum is at most \(CH\). Apply the [signed connected bound](general_signed_distance.md#theorem) with at most two low terminal sites and a fixed sufficiently small tolerance on this branch. It gives an interval of positive linear excess, which closes by the actual first branch at minimum to a dyadic. Thus the nonlive-term bill estimate holds in either branch by using its minimum. A branch with no live child has maximum \(o(H)\) in total by that estimate and the joins. At least one branch must have a live child. In each such branch choose one and retain it, either a unary or binary fork. The minimum outside that child on its branch is \(o(H)\). If the chosen branch is a plain step its movement is two.

## 3. Reference advances and the stopping rule

Use the true movement menu U to each chosen child, consisting of all physical costs outside that child on the corresponding terminal templates. At a parallel fork use the chosen branch. All its choices accept every terminal option of that child regardless of orientation. On any one descent
\[
                           \sum \Delta \le p,\qquad \Delta=\max U,
\]
by independent substitution. This includes the choices at binary forks. Use the arbitrary-child version of [ordinary movements](logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent). Each nonplain step has excess cardinality at least a fixed fraction of \(\Delta\). It either has a unit step or is a bounded thin step with a change of two and a bounded connector, as in [cheap paired runs §2](cheap_paired_runs.md).

Fix as reference the minimum of U at every step with \(\Delta\ge\lambda H\). There are at most \(C/\lambda\) such steps on a ray, and their individual reference costs are \(o(H)\) by §2. At all other nonplain steps take the lower of a unit pair when one exists, or the lower of the change of two at a thin step. This choice is kept attached to the same child along each continued edge of the tree.

Consider an initial part of a ray, up to and including a possible first breach of the reference budget \(H/16\). Before this step every choice above applies. Including the step the budget can be exceeded by at most \(\lambda H+o(H)+2\). On this part the thin steps have total maximum \(o(H)\), as in [the clock use](cheap_paired_runs.md#2-an-upper-bound-on-exceptional-thin-steps). The upper bound \(CH\) on the total movement maxima suffices here, since the other parameters of the clock at the designated thin positions are bounded absolutely.

The summed maxima of nonplain steps with a unit change and \(\Delta<\lambda H\) are also \(o(H)\), allowing removal of **one** such step per ray. Indeed remove a largest one. If a second has maximum at least \(\delta H\) for some fixed \(\delta>0\), use its linear count together with a unit change at the largest. Otherwise, if necessary, use a sublist of the remaining ones of summed maxima between \(\delta H\) and \(2\delta H\), for some small fixed \(\delta>0\), reserving one unit change there. In either case we obtain \(\Omega(H)\) distinct totals of the desired parity within the root prefix. Here all other movements are fixed to reference, and we use the minimum of the final live child. All costs fit strictly below H, including the possible breach step. This contradicts (1).

The removed step requires care: its chosen unit pair might be much more expensive than its minimum. Allow a total reference debit of up to \(\lambda H\) for this one exceptional smaller step. There is no retroactive change of its chosen reference or of subsequent choices.

It follows that every ray continues for at least \(\lfloor H/100\rfloor\) steps. A first breach earlier would cost at most \(2H/100+\lambda H+o(H)\), too little. Each ordinary child decreases physical order, so a node with no successor under the budget would instead have provided the excluded rigid witness or contradicted §2.

## 4. Apply the midpoint obstruction

On any such ray stop at the indicated depth. Split at the bounded list of steps with \(\Delta\ge\lambda H\), and also at the possible one exceptional smaller nonplain step. A longest remaining segment has linear length in H and summed nonplain maximum \(o(H)\), with a change of one or two available upwards on each of those nonplain steps. Their number is \(o(H)\), since the advance toward a proper raw child is positive.

A unary plain step there has an opposing unit or an opposing nonunit branch of maximum \(o(H)\), as shown in §2. It offers a unit price or an even power \(P_i\ge4\) respectively by [the plain comparison](interrupted_alignment.md#4-application-to-actual-nested-steps). The images \(F_i+P_i\) are distinct. As in the ordinary row argument a coincidence gives twice the larger power physically. Every image is a true root price below H. Thus except for \(o(H)\) positions all images have the common parity \(1-\sigma\). These bounds are uniform on all rays, because (1) concerns the entire fixed root menu and all contrary subsequences in the estimates above give the same contradiction.

This is exactly the forbidden hierarchy of [binary midpoints](binary_midpoints.md), proving §1.
