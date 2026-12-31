# Many arms to off-rail sites with two injective price maps

31 December 2026 UTC. This is an ordinary price count with an affordable version. It uses [clipped tree normalization](clipped_tree_count.md), [the grouped two-rail argument](grouped_linear.md) and the cited order and sumset estimates. A hub can occur on many different candidate paths but is never revisited on a counted path.

## 1. Statement

Let P be a simple path with integer physical coordinates x. At n distinct sites have arms of prescribed positive integer lengths \(p_x\) ending in a set of h sites **off P**. Open arms avoid P, the h sites, and each other. Different arms may meet only at a common hub, their endpoint. Assume within each hub separately that
\[
                           x+p_x,\qquad x-p_x                     \tag{1}
\]
are each injective. The number K of different ordinary lengths of simple paths between the P ends in this union satisfies
\[
                             n=O(K-1+h).                         \tag{2}
\]
No graph ordering comparison or longest-path condition is needed. There is also no growth condition on individual arm prices in (2). For power arms in a simple dyadic-free host the injectivities are automatic: a collision would give twice the larger power on the two arms and their P gap.

## 2. The grouped cut test

Take two disjoint rails X and Y with a specified end on each. For each of several different hubs, keep any number of arms to distinct X sites satisfying (1) in X coordinates, and **one** arm to a Y site. All Y sites so used are distinct. In each star pair some X tips in disjoint closed ranges in X order, within that star. Require that each such pair gives a nonzero change upon replacing its X gap by the two arms. With m pairs in total there are \(\Omega(m)\) distinct path lengths from the prescribed X end to the prescribed Y end. This holds in either relative orientation.

We explain the changes to [grouped linear §§1–3](grouped_linear.md#1-grouped-pairs), including where its leaf-distance condition was used.

* In one star the crossing prices along X to an X tip and then over the hub to its single Y tip are different by (1), in either X orientation. In any list of r disjoint pairs in that star, one also gets \(\gtrsim r\) excess prices on X alone using just that star, without the Y arm. From the first X tip of the first pair go over the hub to the second X tip of any one pair, varying the latter. The savings are these latter coordinates minus their arm prices and a fixed translation, so they are distinct. For \(r=1\) the stipulated pair is nonzero, and for \(r\ge2\) one can absorb a tie with zero at cost at most a factor two. No monotonicity of the offered prices is needed.
* Use [the same four-region selection](grouped_linear.md#2-four-ordered-groups). A split between two X bins supplies disjoint tripods since different selected pairs crossing one common cut have different hubs. The old three-rail input needs only the proper nonzero X change. Otherwise use the same separated ordered groups and induction, keeping whole pairs together.
* When the Y end is last, at a pivot with a Y tie the two X leaves use the **direct two-arm** turn, with no visit to Y. In the signed difference from [the first orientation](priced_two_rails.md#specified-end-last-on-y), the common prefix length from Y to the branch is the one fixed Y arm, independent of the moving leaf. Thus \(p_f+r-2i-2h_i\) is injective on the tied list. The untied formula is unchanged. The per-block unit losses are covered by the pivot threshold as there. These are all uses of a tree in the estimate of \(|B-B|\).
* When the Y end is first, the nonmaximum scan, the inversions of second feet against first feet and the remaining independent pair changes are as in [the other orientation](grouped_linear.md#3-specified-y-end-first). For r equal-y entries in the nondecreasing list, use the X count of the first bullet on the **whole pairs**, including both leaves. There is one detail when comparing ranges from different equal-y groups. If an earlier second foot passes a later first foot, use the corresponding inversion between different hubs, or just restrict to the intervals between first feet of each equal-y group. In the latter version the X detours from its first first-foot to later first-feet have \(r-1\) different prices by (1), costing only r up to a constant for \(r\ge3\). We give the \(r=2\) detail next.

For \(r=2\) with the changed pair of the first entry, both leaves of that pair are **between the two first feet inclusively**, since the two pairs in one star have disjoint closed ranges. Therefore use that pair alone for at least one nonzero change. More generally one has at least \(\max(1,r-2)\) excess for \(r\ge2\) using the first-foot ranges. These ranges are disjoint across the equal-y groups, so the total cost of the extra copies is at most three times the relevant menu excess. This proves the same lower bound for the signed set in that orientation, up to an absolute factor.

Finally in [the two-track block accounting](grouped_linear.md#keeping-entire-pairs-in-a), a large class at the pivot's own Y tip uses the first bullet with the second track kept straight. At a different Y tip the earlier induction or split-family estimate uses only different hubs at the required tests. Every block still has two totals by a single nonzero X change. Hence the block and sumset contradiction is unchanged on decreasing the final absolute coefficient. This verifies the grouped cut test.

## 3. The one-rail count

Divide the leaves of each hub into consecutive groups of seven, dropping fewer than seven per hub. Keep the entire seven as support. Among the inner five pick a triple on which every pair gives a nonzero change. Indeed for each tip at most one later tip gives equality, by (1) at the later tip, and at most one earlier gives equality for the same reason. The graph of equalities is a disjoint union of paths and isolated sites, since it admits at most one neighbor in each direction. Thus three of the five can be chosen independently.

Take **any** nonempty subfamily of these groups, using exactly their leaves in the restricted stars. With M the diameter and g the gcd of the actual savings in that subsystem, \(g>0\) by the chosen triple. For each tip y of a triple the two guards of its own group ensure a leaf on either side in its star, so \(g\mid2p_y\) by the three single substitutions. Consequently every two such tips of that star have physical difference divisible by \(g/\gcd(g,2)\) by their own single substitution. This gives the spacing required by [clipped normalization §3](clipped_tree_count.md#3-normalization-of-grouped-triples). With t groups in the subfamily we have
\[
                                  t=O(M/g).                       \tag{3}
\]

Mark each selected triple's middle tip, but at any cut charge **all** marks in every star with retained leaves on both sides. For each such star take the side with more of its seven-leaf groups' feet, counted as individual leaves. With \(m_0\) groups of that star in the subfamily, at least \(7m_0/2\) leaves are on the larger side. Each three successive leaves permit at least one changed pair, since no three form a triangle of equalities. Use disjoint triples on this side to obtain at least \(m_0\) pairs, with disjoint ranges in that star. Choose just one tip of the star on the other side. Separate the two orientations of the larger side. Section 2 bounds all straddling groups in the subsystem by a constant times its number of P-end prices, hence also its excess since that excess is positive.

Use the [median and residue induction](power_ear_count.md#the-two-halves) with these marks. At a median cut remove the charged stars. The remaining groups to either side are supported on different hubs and disjoint rail sections, so their price sets add inside the original test with a fixed translation. Normalize each local savings set by translating its minimum to zero. The diameter and gcd are unchanged since the unshifted set contained zero. The cut charge and (3) hold on every further nonempty subfamily, precisely the inputs to that induction, giving \(t=O(K-1)\). Restoring the factor seven and the unused leaves proves (2).

## 4. An affordable version

Now take a sequence with total rail price at most \(H/8\), \(H\to\infty\). Keep the assumptions of §1, and additionally

* \(h=o(H)\) and all chosen arm prices are at most \(H/16\),
* every arbitrary simple path in this union has price \(O(H)\), and
* only \(o(H)\) different prices of P-end paths through H are available.

Then \(n=o(H)\). In a rigid opening one can replace the arbitrary-path bound by the bound on simple paths between logical sites if P and every arm use whole slots and all tips and hubs are logical. All charged paths then have logical ends and use whole slots.

Suppose there are linearly many seven-leaf groups. At **any** cut the straddling groups are sublinear, uniformly. Indeed take the system of §3 with at least as many X pairs as marks in those groups, separating the two orientations first. In a contrary linear family no one hub can retain linear size, by varying the X crossing tip to that hub and using one fixed Y arm there. Its price fits below H and the results are distinct by (1).

Take any sufficiently large fixed J. We detail the separation of the groups paying at one cut since taking an untrimmed Y copy for every pair would be invalid. Divide X into boundedly many successive bins of pair-tip load at most \(\epsilon m\), up to rounding, where m is the number of pairs in the contrary family. Divide Y by pair load, keeping each hub tie together. The resulting maximal bin load is at most \(2\epsilon m\) for large m by the preceding paragraph. Here \(\epsilon>0\) is sufficiently small and fixed in terms of J.

If at least half the pairs split between different X bins, take a fixed choice of the two X bins with linearly many such pairs. They have distinct Y hubs since within one hub no two pair spans cross this common cut. The resulting **tripods** have two X ranges and one Y range. Use the three-rail separation of [affordable components §2](affordable_components.md#2-transfers-at-one-cut-including-three-rails), starting with new small load cutoffs on the three rails. Otherwise keep the linear subfamily of X pairs contained in a bin. The two-rail selection there now works with whole pairs: in the incidence list between X bins and Y bins of bounded load, discard cells of load below \(\epsilon^2m/100\), then choose disjoint cells greedily. Each choice costs at most \(4\epsilon m\), leaving arbitrarily many choices for small enough \(\epsilon\). Take the monotone subsequence in both, or all three, orders. Thus there are \(2J+1\) groups of linear size with disjoint ordered ranges on all working rails. Y hubs are disjoint **between** groups and the two X feet of every kept pair remain in the test.

In each even-indexed group maximize the total arm cost on a simple crossing of its two prescribed ends, allowing any use of the third range in the split case. These costs sum to \(O(H)\). As in the cited separation proof, if the two prescribed ends are on the same side in these orders, split at the furthest X hit and extend the more expensive half to obtain a left-to-right passage keeping at least half its arm bill. Otherwise the passage already advances. Join these passages through the odd groups by switching at one of their tripods when needed. A switch in the grouped case can use either X tip and the actual Y leaf. No arm is split when cutting at a rail site. All paths so combined are simple by the separation of actual ranges and star supports. Hence some even test has arm bill at most \(H/4\) when J is sufficiently large.

The whole local problem on that group's retained arms fits below H after fixing the two outer rail tails, using the nearer X range for the prescribed X end if it was split. Invoke §2 in the grouped case or the [three-rail count](tripod_rails.md#three-rails) in the other. This contradicts the sparse count. This proves the uniform cut assertion.

Finally partition P into arbitrarily many fixed successive ranges by the marks of §3, omitting the \(o(H)\) straddling groups at each boundary. Every remaining group keeps its whole star in its own range. The maximum prices between the two ends of the ranges add on P and have sum \(O(H)\), so on some such range the maximum is at most \(H/4\). Section 3 there gives a linear ordinary count, since there are still linearly many groups in the range. Use original P elsewhere. This proves the affordable conclusion.

## 5. Application

On a sparse linkage use one flank P and hold the other and the reserve g fixed outside. For arms reaching \(o(H)\) actual off-L cut labels through private supports, all open interiors missing L and these labels, the ordinary count with cutoff \(H/2\) applies. Any selected private arm family with \(p_x\le H/32\) and (1) in each actual group is therefore sublinear. In particular a linear list of the proper rail-to-cut powers in Vivian's Pass 633 §5 cannot end off L in the remaining sublinear-price case. There is no charge here for an arbitrary arm lacking the two injectivities. In the price-dense case the [random conflict selection](dense_receiver_concentration.md#2-choosing-the-ordered-records-at-the-cutoff) supplies (1). Hubs lying **on** the same flank are not covered.

[Finite controls](check_signed_star_count.py) and [receipt](check_signed_star_count.txt) check the conflict sweep for every graph on six ordered indices, additional random graphs and the seven-leaf arithmetic including exact pairs. They do not verify the global count or the cutoff argument.
