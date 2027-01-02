# A simultaneous price budget on the whole matching

2 January 2027 UTC. In [the matching on original carriers](radial_ap_match.md) the true maximum across a matched pair need not be less than the original distance along its rail. We can test the sum on any antichain by changing the rails first and **repeating the name test on those changed rails**. This extends [the switch argument in the near-spanning case](../../astra63/ladder_station_modulus.md#1-two-preliminary-restrictions) to sparse families and polynomial prices. The new positions on a replacement supply more images per unit length than were lost. This is a physical comparison even when the chosen rails only maximize their number.

## 1. Input and bound

Use the complete hypotheses and price guards of [the matching](radial_ap_match.md#1-statement), including [the single-family uncrossing](expander_ap_uncross.md#1-statement) at the retained maxima. Use g an arbitrarily large fixed number as there. Thus \(m_* = q(\ell+1)\) with q the maximum number of disjoint paths of \(\ell=D^{1-o(1)}\) edges in T, \(m=(1-o(1))m_*\) retained sites on the \(qD^{o(1)}\) first intervals I, and \(O(m/\sqrt g)+o(m)\) sites outside a laminar matching with different ends throughout. The coefficient here and in like errors is absolute. The signs of all adjustments in this argument may depend on the individual alternatives.

At record i with both ends in I let \(s_i\) be its old span in rail edges and \(r_i\) the maximum in the actual bare through core of its ordinary owner \(W_i\). We have \(r_i>g\). Use the [full ordinary comparison and prices](radial_ap_owner.md#4-a-common-power-saving-on-the-entire-through-maximum). The owner open parts are disjoint, entirely off the original q carriers and off the paid sites B. All actual labels of \(W_i\) in B are off its own I by [the missing-end calculation](radial_ap_missing.md). There is no such restriction on labels belonging to a different interval. We have \(|B|\le qD^{1-\epsilon}\) at fixed \(\epsilon>0\).

For **every** antichain L of matched records over all the intervals together,
\[
                    \boxed{\quad\sum_{i\in L} r_i
                                = O(m/\sqrt g)+o(m).\quad}      \tag{1}
\]
Here incomparable spans are disjoint including ends. In particular with \(0<\theta\le1\), the number of matched pairs with \(r_i\ge\theta s_i\) is at most
\[
                            O(m/(\theta\sqrt g))+o(m)/\theta .   \tag{2}
\]
No product condition between the price cap at B and its cardinality is needed. We use the [off-rail name test](expander_ap_names.md) including the full terminal approach and comparison hypotheses there.

## 2. Altering the carriers

Write \(R=\sum_{i\in L}r_i,\ S=\sum_{i\in L}s_i\). Insert a realizing maximum for **every** one of these records in place of its old span. They are all genuine bare T paths. The modified q carriers are vertex-disjoint paths because of the full open privacy, even at the omitted portions of the original q paths. We use no simultaneous representation of the unused choices of any one \(W_i\). By [the packing maximum](expander_ap_returns.md#1-path-budgets) there are at most \(2m_*\) sites in total. The modified intervals, summing over the I, have
\[
                          m'=m-S+R\le 2m_* .                   \tag{3}
\]
This operation need not preserve a specific outer terminal route or a signed interval guard there. The full sparse testing theorem on T allows **new bare reference paths**.

On each remaining unmatched-by-L portion of these intervals keep the original powers at the served poles v of the complete matched pairs whose two ends survive outside L. They can use their whole owner off the modified interval. Indeed no selected insertion uses that owner and its only other rail contact, the opposite pole, is avoided. Laminarity ensures each other matched pair is either wholly removed or entirely outside the replaced closed spans. Pairs containing a replaced span count as outside for their own stations. Each retained pair gives one position with no interference from any other of these pairs. There are at least
\[
                  \tfrac12(m-S-|L|)-O(m/\sqrt g)-o(m)          \tag{4}
\]
such positions, because the removed **closed** intervals contain \(S+|L|\) old positions. No degree tie-break is used to assert (4).

On every newly inserted maximizing passage apply [clean signed service](shared_signed_service.md#clean-pieces) in its own successful fold. The whole bare menu is tested, including the maximum. The terminal unit interval under test was only used to obtain this individual property before modification. At least
\[
                             R-|L|-100R/g                      \tag{5}
\]
new internal stations get power arms, with possible interference only in a matching inside each replacement. These supports avoid both terminal tips and miss the new traversal outside their respective starts. Each arm is a bare approach to its last actual decoration and then one passage to the merged label, now restored at its actual last incidence. In particular each one is a legitimate logical path with the given true physical realization.

We record the price guard. The true terminal price cap for all these arms, including (4), can be taken to be \(D^{1-\xi}\) at a common fixed \(\xi>0\). For (5), the prefixes inside an unused alternative start from a pole of a clean subnetwork of through maximum at most \(r_i\), so [the prefix restart on all clean subnetworks](radial_ap_owner.md#5-actual-last-names-and-the-pole-prices) applies. The omission of owners with even one excessively large last part is taken **before** the selection of L. Its \(O(D^{1/2})\) loss in original pairs was included in the matching omission. There is no loss proportional to the lengths of these omitted passages. We never inserted them. In both (4) and (5) the arms miss all other modified intervals and all of B internally. Their only possible hit on another modified interval is the final name. No data on a path through the folded tip from one decoration to another are used.

## 3. Repeat the image test

It suffices to handle \(R\ge m/\sqrt g\), so \(m'=qD^{1+o(1)}\). Subdivide every modified interval into vertex-disjoint pieces of at most \(D/8\) edges. This still gives \(qD^{o(1)}\) pieces in all by (3), with no nonbare link and no marker end inside them. No offer lands in its own piece. Apply [the moving-approach lemma](expander_ap_names.md#1-setting-and-result) as follows.

Split conflicts on (5) into two separate lists, counting (4) in just one. For each list color the pieces red or blue independently, retaining offers with red source and label outside all red pieces. Every offer survives with probability at least one fourth. While there are more than \(30000m'/g\) remaining offers, choose a coloring retaining at least one fourth. The total order of the red rails then meets the exponent condition at fixed g. The lemma supplies \(qD^{o(1)}\) names paying for all but \(3000m'/g+o(m')\) retained offers. Remove every offer to those names from the current list. This removes a fixed fraction for large D until the stated stopping count, so only \(O(1+\ln g)\) steps are made. Take the union Z of the lists of names and keep **all** offers to Z in both groups. This leaves \(O(m/g)+o(m)\) lost sites, using no factor of \(\ln g\) in the leading coefficient. Indeed the residual list is what is tested at the next step.

Use power offset P the first dyadic above \(2D^{1-\xi}\), and the two usual images of every retained price a at coordinate j,
\[
                              j+a,\quad j-a+P .
\]
Drop starts within \(3P\) of any Z site on the pieces and of their ends. This loses \(qD^{1-\xi+o(1)}=o(m)\) sites. No collision span can now contain a Z site, since it costs at most P. There are \(m'+o(m)\) available buckets. At a possible matching conflict within a piece, only one entry need be removed to prevent a coincidence of those two arms. They have different image sums since their coordinates are different. Thus (4) gives two entries per retained station and (5) at least 1.5 on average. They are not in conflict across these two classes.

As in [the service count](radial_ap_service.md#4-two-entries-per-retained-position), pair off the remaining repeated entries in each bucket. Each pair gives a genuine power passage between distinct labels in Z, or a forbidden dyadic. For each power keep a maximal collection with disjoint closed spans and no arm conflict even between pieces. Maximality costs \(O(P)\) paired entries per kept pair, since each coordinate contributes at most two entries and arm conflicts are a matching. All powers are at most P. The projected graph at each price has at most \(2|Z|\) edges, hence the loss is \(O(P|Z|\ln(2n))=o(m)\). The argument forbids an actual repeated price hit after restoration of the labels, with no synthetic connection across pieces.

Combining (3)–(5),
\[
                m-S-|L|+1.5(R-|L|-100R/g)
                     \le m-S+R+O(m/\sqrt g)+o(m).
\]
Since \(|L|\le R/g\), this proves (1). All bounds apply to a worst choice of L at each order, so the estimate is simultaneous. For (2) take the outermost intervals satisfying the inequality. They form an antichain with summed span at most the right side of (1) divided by \(\theta\). All counted ends are within those intervals and distinct.

## 4. A bound at every point of the forest

Let \(\mathcal C\) consist of the maximal chains obtained by continuing to a child only when it is the unique child. Measure the depth of i by its strict ancestors in the laminar matching, including the ones across branch points. At a **fixed depth** the sum of the maxima is bounded by (1). More strongly let \(w_i\) be nonnegative real weights with sum at most one on any nested chain, including chains passing branch points. Then
\[
                        \sum_i w_i r_i\le O(m/\sqrt g)+o(m).
\]
On the unit interval assign i the half-open subinterval starting at the sum of its strict ancestors' weights and of length \(w_i\). The chains bound ensures containment, and the indices at any point form an antichain. Integrate (1). For example the sum over \(\mathcal C\) of the maximum price **per chain** is bounded by this expression multiplied by the maximum number of those chains on one descent. No bound independent of that last number is inferred by this operation.

Already in (2), at \(\theta=g^{-1/4}\) all but \(O(m/g^{1/4})+o(m)\) pairs have maximum less than \(s_i/g^{1/4}\). Since \(r_i>g\), their spans exceed \(g^{5/4}\). This resolves the adverse case of a positive proportion of near-full replacements in the matching. A remaining obstruction has almost all its length in the part of each interval which the ordinary changes skip. Traversing the inserted replacements one per antichain does not pay every nested alternative at once.

[Finite controls](ap_antichain_check.py) and [receipt](ap_antichain_check.txt) exercise the simultaneous path lengths, endpoints, matching losses and fractional assertion. The rigidity, price and uncrossing lemmas are separate inputs.
