# Small rank between the matched rails

Use the strengthened [matched rectangle](matched_rectangle.md) with genuine returns. Orient I and J from their outer to their inner corners, the same through direction. Write coordinates in the physical minimum metric. Let
\[
    \lambda=\chi(\min(\delta,\Xi(b/3))),\quad S=B^{1-\lambda}.
\]
Decrease \(\alpha\) before the construction so that \(\alpha\ll\lambda\). There is a simple path Q in F joining the two ends of I of physical price at most S. Every simple path in F joining the same two ends has physical price at most B, by the outside return. No two disjoint through paths between the two pairs of corners have total price less than the sum of rail lengths.

A rung is a path between I and J otherwise off both rails. Consider **any** disjoint family, including distinct ends, giving each rung one chosen actual price. For two rungs reversed in the indicated common orientation, let x and y denote the nonnegative separations of their respective ends on I and J. Then
\[
                       x+y\le p_1+p_2.                            \tag{1}
\]
Indeed exchange the two tails at the rungs and use the crossed matching. Its saving is \(x+y-p_1-p_2\). Rungs and substitutions here are complete logical paths with independent physical choices.

## The short rungs

Among rungs of price at most H, \(H\ge1\), discard those meeting Q, at most \(S+1\). On the rest retain every \(\lceil 3H\rceil+2\)-nd in I order, starting with the first. Their I tips are separated by more than \(2H\). Thus by (1) they occur in the same order on J. On each rail use the rank counting the selected tips strictly before a given vertex. No vertex of Q is a selected tip.

Break Q at successive visits to the two rails. For a segment of price t whose ends are on the same rail, the rank difference in absolute value is at most t. If the segment is a rail edge this follows by integrality. Otherwise the separation on the rail is at most t by the through-pair test using the unchanged opposite rail. A segment crossing from one rail to the other can have only \(O(1+t/H)\) rank difference. Indeed every rank it crosses corresponds to a selected rung inverted with this segment, disjoint from it. By (1) each such I tip is within \(t+H\) of the segment's I end, and the selected I tips are spaced by more than \(2H\). The proof works in either direction. Since Q has at most S segments of total physical price at most S, the number of selected rungs, the difference between the ranks at its ends, is \(O(S)\). There were \(O(HS)\) short rungs in all.

## The long rungs

For \(D\le p_i<2D\) dyadic-scale prices, divide I into physical intervals of width D, assigning boundary sites consistently. Retain a residue modulo six of the block indices with at least a sixth of the rungs. Two used blocks are separated by more than \(4D\), so by (1) their J ranges are disjoint in the same order. Each contains at most \(D+1\) rungs.

Unless the retained list has just one rung, merge consecutive nonempty retained blocks in pairs, putting a final lone block with the preceding pair. If there is only one nonempty block with at least two tips use it on its own. Each resulting group has \(2\le k\le3(D+1)\) rungs, and its two rail intervals are disjoint from those of every other group. Apply [permutation rungs](permutation_rungs.md) in its own two rail intervals. Between the two extreme I tips of a group the resulting simple path traverses at least \(k^{3/4}/4096\) whole rungs. This is a path through the **first** rail's two ends, irrespective of the two tip orders inside the group.

Concatenate on I using unchanged intervening segments. All the paths are compatible, giving one simple traversal between the ends of I. Its cost is at most B by the genuine outside return, and at least a fixed positive constant times
\[
                   D\sum k^{3/4}\ \gtrsim\ D^{3/4}\sum k.
\]
Thus each bin has \(O(1+B/D^{3/4})\) rungs. Every individual rung has price at most B by using a pair of opposite corners with a genuine outside return. Summing over bins above H gives \(O(\log(2B)+B/H^{3/4})\) long rungs.

Taking \(H=B^{\lambda/2}\), the resulting size of the entire linkage is \(O(B^{1-3\lambda/8})\). The conclusion also applies to the order of a vertex separator of I and J by Menger, since linkage paths trim to rungs at successive rail visits. This separates **distinct** endpoints. An endpoint of the cut on the opposite rail can still be an exterior label with many arrivals, so no degree charge for that cut is implicit.


## Local order of repeated approaches

Here is one difference between repeated and genuinely multiple short contacts. Consider records at distinct actual sites of I, each with one or more passages to sites of J of cost at most H, otherwise off both rails, with interiors disjoint between different records. Choices within one record can intersect arbitrarily. Require different records also to miss each other's starts. Allow equal landing sites. The records with at least two different landings are \(O(H^2 S)\) in number. Indeed retain every \(\lceil3H\rceil+2\)-nd of these records in I order. Their sets of J positions are weakly ordered by (1), so the earliest choice from each retained set has a distinct target. Apply the \(O(HS)\) short-rung bound. Equivalently if there are m target sites available, the count is \(O(Hm)\) before using the short-rung bound.

In particular take \(H=B^{\lambda/8}\). Only \(O(B^{1-3\lambda/4})\) such records can offer two different simultaneous short landing options. This estimate makes no assertion about an unbounded hanging piece whose prescribed exit may require a much larger price. At a repeated single hub the count of starts alone is not bounded by the rank argument.

There is a further formulation for the individual single-target records at this threshold. Choose a single passage per start. List the records in I order. If the target coordinate drops, the dropping pair of records are within \(2H\) in I and J by (1). At one target y, all records from its first to its last occurrence except within \(2H\) of those two starts must therefore go to y. In fact any other such record strictly in between is inverted with the first or the last y record. The number of different targets is \(O(HS)\) by retaining one record per target. In total, removing \(O(H^2S)\) starts near first and last occurrences leaves disjoint runs in nondecreasing order, each using just one target. There is no estimate here on how many I sites bear such a record.
