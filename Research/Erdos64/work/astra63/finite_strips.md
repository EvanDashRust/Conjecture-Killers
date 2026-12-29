# Finite strips for all vanishing-price contacts

29 December 2026 UTC. This is a purely geometric step from [the four-jump reversal](four_jump_interval.md) to the paired-interval problem. It also locates an actual short crossing for an isolated strip in an extremal gap. The one-pass conversion requires a further argument.

## Statement

Take paths P of length b immediately above gaps g, with \(g\to\infty\) and \(b/g\to B<\infty\). Use a compact relation \(\mathcal E\) of all vanishing-relative-price shortcuts on the normalized interval \([0,B]\) as in [the contact convention](gap_shoulder.md#contacts-and-disjointness). Every such contact is available with errors and prices \(o(g)\) on the whole selected subsequence. Every subsequential limit of proper P-ears with prices \(o(g)\) and tips at positive limiting separation is included. In particular all contacts have span at least one.

**Finite partition.** For any fixed \(0<w<1/10\), all contacts are covered by

* a finite set H of positions, covering the pairs having at least one tip there, and
* finitely many closed monotone relations, each between two closed intervals of lengths at most w. On a relation, increasing one tip in P order can only **decrease** the other, allowing equality.

The interiors of **all** the intervals are disjoint. The number of intervals and the number of positions in H are \(O((1+B/w)^2)\). The positions of H are limiting points. This statement does not require that the approximations to a star use the same physical target.

## Two contacts and four contacts

Partition \([0,B]\) into consecutive bins of length at most w. Put all their boundaries in H and work on open bins. Contact pairs never lie in a single bin or two adjacent bins.

For any two bins all contacts between them are monotone as asserted. Indeed a strict inversion of this assertion would give interlacing with a positive limiting total separation below one in the two bins. At fixed distinct starts the actual ears have disjoint open interiors. Otherwise their meeting would supply a path between these starts, of cost \(o(g)\) internally off P, with saving strictly between zero and g. The physical two-jump reversal gives the same forbidden range.

Fix a source bin I and list its possible target bins in the cyclic P order starting just after I. For each target bin J consider all contacts with one tip in I and the other in J. Call two such contacts independent when the two source tips differ and the two target tips differ. Suppose there are two independent contacts to J and later in I two independent contacts to a different K, with both J sources strictly earlier than both K sources. Then K must occur **before** J in the list. Indeed otherwise the four groups of tips interlace, using the two groups in I and one in each target. The reversed orders within each pair are forced by the two-contact calculation. There are four different source positions in I, so that all four open interiors are disjoint at late indices by the same meeting test. The four-jump reversal saves the sum of the four within-group separations less the prices, strictly between zero and g. All three possible linear orders on P are covered by [the order table](four_jump_interval.md#three-possible-orders-for-four-jumps).

## Isolating one opposite bin

For the contacts from I to J take the cuts
\[
     l_{IJ}=\inf\max(x_1,x_2),\qquad
     r_{IJ}=\sup\min(x_1,x_2)
\]
over independent pairs, where the \(x_i\) are the two sources. When no pair exists, the whole relation is a star. Indeed a nonempty family of edges in a bipartite graph with no disjoint pair shares one vertex. Record a center in H and ignore that family. In every other case put both cuts in H.

All contacts with source strictly below \(l_{IJ}\) and likewise those with source strictly above \(r_{IJ}\) are covered by a single position on each side, for the same reason. Add these to H. The remaining contacts outside H have source in \((l_{IJ},r_{IJ})\), possibly empty. Two such open intervals in I for different J are disjoint. At a common interior point t take an independent pair strictly before t to the earlier target bin, and an independent pair strictly after t to the later one, contrary to the preceding paragraph.

Do this at both ends of every bin pair, so a contact not yet covered has both tips in the appropriate opposite intervals. In each unordered bin pair take the closure of the remaining contacts there and bound it by the closed intervals obtained above. These closures are still subsets of \(\mathcal E\) by compactness. They are monotone by passage to the limit, and interval interiors are disjoint by the cut calculation. This proves the partition and its count.

## The two real templates on an isolated paired region

Take an extremal positive gap in the sense of [the crossing test](gap_collapse.md). Suppose two disjoint closed intervals of positive lengths in one paired rectangle have the following isolation.

1. All limiting contacts meeting either interval go to the opposite interval, in the monotone relation.
2. No interior position of either has a boundary partner.
3. The two corresponding pairs of ends can each be approached by contacts strictly inside both rails.

Orient the first rail A along P and the second B against P, so the relation is nondecreasing in rail coordinates. Here B as a rail name is separate from the normalized total price. Choose a contact with both tips interior. By [the crossing test](gap_collapse.md) a direct contact strictly crosses it. Both tips of the crossing contact lie outside the two **closed** rails. If one were inside, the other would be in the opposite interval and monotonicity would prohibit crossing.

Thus one tip is in the open middle and one on a tail of P outside the two rails. Take the corresponding actual ear E, of price \(o(p)\), where p is the original maximum and \(g=\Theta(p)\). Its tips have positive limiting separation from the closed rails.

* Replacing the span of E by E gives a simple terminal path containing one rail and omitting the other.
* Closing the skipped interval by E gives a simple cycle containing the other rail and omitting the first.

On **either** rail one may install disjoint replacements via the opposite rail, with all other interiors off P and E. Each resulting path or cycle costs at most \(2p\), by the terminal maximum or circumference bound. One may also travel longitudinally with arbitrary alternation of rungs in order. For example with the outer tip of E before A, start on P at the first terminal, travel via E to the middle and approach the inner end of either rail. After switching in decreasing rail coordinates, emerge on B at the outer end and follow P to the last terminal. To emerge instead on A, omit the initial terminal prefix and close at the first tip of E. For the other order reflect P. Each of the four choices is one simple path or one simple cycle. A proper rung of price \(o(p)\) in the strip misses E internally for all large indices, since an interior contact would produce a vanishing-price P-ear from the strip to a tip of E. For longer rungs disjointness must be checked separately.

## A short longitudinal crossing

Suppose also every position is covered, and the original graph distances on P are uniformly \(o(p)\), as follows from [collapse](gap_collapse.md). A simple path of length \(o(p)\) traces the pair from one end to the other in this sense. Its first and last sites are on the closed rails, with respective oriented coordinates within \(o(p)\) of the two corresponding ends, and it hits P only on these rails.

For each site of A take a short path to the fixed middle tip of E. Stop at the **last rail contact** before the first visit to P outside the two rails. This contact must tend uniformly to a rail boundary. Indeed if it stayed a positive normalized distance from all boundaries, the next P contact would give a limiting pair from a rail interior to an exterior point or a boundary, both prohibited. Use rounding along P for the rails. Consequently every site on A has a short passage, avoiding the rest of P outside the rails, either to a point near an inner end or to one near an outer end. Assign sides accordingly, using trivial passages at the two endpoints of A. Two adjacent A sites are assigned different sides. Join their passages by the A edge and erase loops. This gives the asserted short crossing. Each physical site is a tip of at most two rung occurrences.

The same reasoning applies on interior trims specified by strictly increasing cuts of the monotone relation that have no other partner at either endpoint and admit approach by contacts from inside. All contacts, including those at the named star centers, enter conditions 1 and 2.

[Finite checks](check_finite_strips.py) and [receipt](check_finite_strips.txt) concern the ordered partition and the two crossing templates. They do not imply the limiting premises or the near-lossless crossing needed in [the conversion](corridor_conversion.md).
