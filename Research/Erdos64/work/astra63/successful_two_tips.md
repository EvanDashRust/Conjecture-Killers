# A successful side at a two-ended passage

This uses [the partner at the specified exit](true_slot_partner.md) and the **large-child** argument of [the fixed-slot gate proof](true_slot_gate.md). The latter argument does not require an actual failed fold once the second short tip is private. We give the precise substitution, since absence of a failed ancestor is the main point here.

## Setup

Use the growing fixed true-slot class and actual fixed-end maximum P of [the nesting setup](nested_success.md#hypotheses-and-conclusion). Let A be the logical sites on P, m its physical order and C a logical set of \(o(m)\) sites including the omission ends. Consider disjoint pairs of tips a,b on \(A-C\). Give each pair private through routes meeting P exactly at these tips and avoiding C, not using any edge of P. For that pair assume:

* A through price p is available, together with a translated menu of fixed bounded diameter and difference gcd one or two, with prices at most p. The menu can occur anywhere in this range.
* There is a joint x away from P with a successful hanging side as in [the partner lemma](true_slot_partner.md). Its open interior misses A and all through and access supports, and meets the rest only at x and C. Its two actual labels in C will be denoted by y,z. Require the larger maximum M from x to those labels to tend uniformly to infinity. M includes all leads.
* From each tip one can reach x at physical cost \(O(p)\), missing P elsewhere. Also x can reach an **interior** site of the passage of price p, off P and disjoint from that passage until the hit, for \(O(p)\) further edges. All accesses and the hit path avoid C and use only real slots away from the open side. The hit path can be trivial. Actions inside one record are alternatives.

Across the records the supports including tips, joints and accesses are disjoint except at C. Each specified approach from a tip to x meets C nowhere. All through and access endpoints and joints used to form logical routes are logical. Within a slot we use genuine through passages.

**Conclusion.** There are \(o(m)\) records. No upper bound on M relative to p is assumed. In particular a bounded through maximum does not provide an escape for a growing attachment.

## Up to a little beyond the square

Assume a linear family. The exit maxima are both at least a constant times \(\sqrt M\) and each exit arm has a physical unit change by the partner lemma. The [off-path estimate](on_path_labels.md#long-adjustable-approaches-to-a-cut) applied at either tip thus permits keeping both labels on P. Write z for an exit attaining M. Each of the two spans to z is at least M by longestness, using the two private approaches separately.

If p diverges and \(M\le p^{7/4}\), reach the p passage from z through x and then its interior hit. The two resulting other prices have sum at least p, and are each \(O(p^{7/4})\). In this range the third contact z need not be far from either particular tip on the scale p. Use the [sparse-third-tip test](two_exits_full.md#producing-the-two-scales), with [the enlarged-bin estimate](bounded_difference_gate.md#when-p-is-on-a-polynomial-scale) and [the fixed-end modification](two_path_targets.md#a-fixed-end-version-of-the-private-pair-count). Both main tips are private globally, and z lies in the prescribed sparse set. In the inside-bin test a slowly diverging separation from the sparse set is available by deleting a vanishing fraction of the private tips. This use of the test does not require orienting powers or allowing multiplicity at either main tip. It excludes a linear family.

For
\[
                          p^{7/4}<M\le p^{2+\gamma}
\]
use the a access of cost \(O(p)\) and the entire specified z arm at scale comparable to M. Its access exponent can be taken \(4/5\). The partner argument gives a choice inside this arm costing \(O(M^{1-\xi})\) at fixed \(\xi>0\) off a negligible set. Fix \(0<\gamma<\min(\xi/4,1/100)\). Use this choice from z to the same hit through x. The two other prices now cost \(O(p^{2-\gamma})\), preserving their sum bound. Use the preceding test with enlargement at that exponent. This is again negligible.

## The larger side

It remains that \(M>p^{2+\gamma}\), including bounded p. Fix the a access and the long target z. At the dyadic floor D of the full source-to-z maximum, \(D\asymp M\) and \(p\le D^{1/2-\eta}\) for some fixed \(\eta>0\) eventually. Each label is now reachable from either tip at cost much larger than p: use the **maximum**, not the cheapest passage, for this separation. In particular both labels are outside the two tip bins at the short scale. The prices of approaches to the joint itself stay \(O(p)\).

Use the large-child, two-scale adjustment and neutral short-arm arguments of [the gate proof](true_slot_gate.md) with the following data.

1. The short tip there is b here. No opening orientation, shared main-label matching or off-path reference is needed. The short price family E consists of p and the offered menu, so \(\max E=p\). All such families are already private, and neither of the two long labels is a short tip. For the large-scale bin test one can discard b in the long target bin by the very same constant-run reversal and [second target count](true_slot_partner.md). These tests need only the long accesses and a single short choice, not a short route through the joint.
2. The [physical gap theorem](paired_gap_rate.md) applies at the partner scale by the cited lemma. In each long bin the two adjustment cases of [the two-exit proof](two_exits_full.md) apply to the remaining configurations. This includes bounded p in the very-different-scales case. Neither case needs the arms at a to be simultaneously disjoint from one another. The end arms are taken from different records than the intervening short returns.
3. In the near-neutral case group at the dyadic floor of p. Here \(p\to\infty\), the logarithm of M is at most a fixed multiple of \(\log^3(2p)\), and the ordinary short prices are all within the stated small shortfall of their spans. The proof uses the actual successful side as its module and can approach its spare from either a or b for \(O(p)+1\) edges after pruning a possible first physical leaf. The fixed implied constant in this bound can replace seven in the [weave](neutral_weave.md#giving-both-ends-the-same-power), because \(p=o(p^2/\log^{45}(2p))\). Spare rungs and the filtered six-tip test are used before splitting the ladders at label positions. The labels of each module are precisely its two real contacts. The pricing and grouping proof now needs no extra logarithmic payment for multiplicity at b.

These estimates exclude a linear collection. There was no premise about intervals in the terminal spectra of the newly folded poles. The integer choices used in a closure are made in the original physical system.
