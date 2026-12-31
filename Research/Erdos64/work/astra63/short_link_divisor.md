# A common odd divisor on all short links at robust sites

31 December 2026 UTC. This strengthens [the two-step test](robust_two_step.md) on a fixed bounded palette by selecting different increments before applying its modular closure. No upper degree or minimum-order comparison is needed.

## 1. Statement

Let G be a finite simple dyadic-free graph of order n and vertex expansion at least \(1/t\) on sets of size at most \(n/2\), with \(t=n^{1/1000}\). One arbitrary prescribed site a may be set aside. For all sufficiently large n there is an induced
\[
             J\subseteq G-a,\qquad |G|-|J|\le t^{83}
\]
of expansion at least \(1/(2t)\), with the following property. A site of J is robust if after any at most two other sites are removed it still belongs to the component larger than half of J. A link joins two different robust sites x,y. It is an edge, or a simple path with nonempty interior in some connected set W of at most \(4t\) sites of J, missing x,y and having no other exterior neighbors there.

There is **one common odd prime dividing the lengths of all links of length at most 20**. If there are none, take 3. In particular this is not just the separate claim that each such length has its own odd factor.

## 2. Support selection

Assume the contrary. At every stage the set of attainable link lengths \(1\le p\le20\) is nonempty and has gcd a power of two. Use [the three-port construction](three_port_buffer.md#2-three-short-escapes-with-multiplicity-at-a-pole) with
\[
 Q=\lceil t^{13}\rceil,\qquad
 P=\text{first power of two above }10^9 Q^2 .
\]
The terminal joining step will use a fixed number k of chains, sufficiently large to obtain \(2d\) homogeneous indices for \(d^2\) colors at each \(d=2,4,8,16,32\). This is an ordinary finite Ramsey bound, or use the successive-choice construction of [the two-step proof](robust_two_step.md#2-preparing-a-fixed-number-of-chains) at the largest of these constants. Use \(kP\) supports, hence \(5kP\le t^{29}\) buffers for large n. Forbid a as well as all the buffers and previous supports when making the working J by [pruning](expander_entrances.md#2-two-elementary-expansion-facts) at each step. The extra one site does not affect \(t^{83}\) for the total omissions, since the original forbidden count is at most \(t^{80}+t^{42}+1\). The connections *outside* the working J may still use a subject to the ordinary privacy rules.

At any chosen link length p use the path as the passage in the three-port construction, taking \(U=W\) there, or the empty interior for an edge. We obtain a support with six real through prices at most Q at the same two ends. The signed sum of the three indicated differences is \(2p\). This calculation requires neither a single predetermined difference nor a cycle traversing multiple passages of W.

Use the first \(20000Q\) supports to form a list with adaptively chosen p. Call a value frequent once it has \(1000Q\) occurrences. If there is none choose any available p. Otherwise, until the gcd of the frequent values is a power of two, fix any odd prime dividing that gcd and choose a currently available p not divisible by that prime. Such a p is not yet frequent. Each nonfrequent choice can therefore be made at most \(1000Q\) times per value before the target is reached. This reaches the target within the budget: if all twenty values have reached that count their gcd is one. Fill unused places arbitrarily. Repeat the same rule **separately for each chain**. Use arbitrary available choices in the rest of its P allocated positions.

For each frequent p in a chain, before the target was reached, [the triple selection](three_port_buffer.md#5-matching-at-linear-cost) gives at least \(300Q\) independent increments of \(2p\) apiece. Here one can use exactly the first \(1000Q\) appearances. The residual required to continue pairing is only \(4(2Q+1)+1\) supports. Use the first successful frequent list for the chain and let \(d_i\) be the gcd of its increments. It is a power of two between 2 and 32. The maximum d of the \(d_i\)'s is a common multiple of them all.

## 3. Phase and a single actual cycle

In each chain let h be any of its frequent increments, in \([2,40]\). Reserve h copies of each increment. Their subset sums represent every residue multiple of \(d_i\) modulo h: use the subgroup they generate, reducing each integer coefficient modulo h independently. The representatives are nonnegative and at most \(20\cdot40^2\). Using the rest of the h increments, one has every multiple of \(d_i\) between \(20\cdot40^2\) and \(200Qh\) for large n. Start with the first multiple of \(d_i\) in this range. Thus all changes that are multiples of d through \(16dQ\) are possible: \(d/h\le16\), and more precisely at least \(300Q-h\) copies of h were left, so the upper limit can be increased from \(200Qh\) to \(290Qh\), exceeding the required starting point plus \(256Qh\).

Make each of the k chains with the indicated starting choice in its initial \(20000Q\) supports, including the fixed support joins. Its initial length is at most \(20000Q(2Q+2)\). Continue to the first length at least \(P/(2d)-8Q\), obtaining a length below \(P/(2d)-5Q\). The initial length bound and the gap check hold for large Q by the choice of P. Use the [directed transition construction](robust_two_step.md#3-reserve-a-connector-for-every-possible-directed-transition) to reserve a connector of length at most \(Q+2\) for each ordered pair of different chains. The forbidden count remains below \(t^{43}\), even with all \(k^2\) candidates.

Color unordered pairs by the two directed residues of chain plus outgoing connector modulo d. Use \(2d\) homogeneous indices in the alternating cyclic order \(1,d+1,2,d+2,\ldots,d,2d\), after renumbering increasingly. Exactly d transitions go in each order. Their baseline cycle has length divisible by d and below P with gap less than \(16dQ\). Its simultaneously used connectors have disjoint pairs of buffers. Thus the changes on just one of the selected chains give a simple cycle of length P. This is the contradiction. No prescribed divisibility test was applied to the prices of a non-simple walk.
