# Activation on interior height windows of an isolated ear

31 December 2026 UTC. We adapt [distant loss windows](distant_loss_window.md) to a successful two-entrance region. There need not be a gap in the heights of the exterior labels. A longest unrestricted passage need not visit a deep site.

## 1. Setup

Use an intact two-entrance side D from [far-ear isolation](far_ear_isolation.md#2-a-fixed-height-witness-and-two-entrances). Its ordinary contacts are a,b. Other contacts lie in S. All real incidences are retained, and the merger of the S ends, **including when a,b are retained**, is simple and dyadic-free, of order strictly below N. Call the merged vertex y.

In the graph with all S contacts and their incidence slots removed take a longest physical a,b path Q subject to visiting a prescribed internal logical site v. Assume such a path exists. All interior stars are full on restoration of S. Write K for the ordinary menu between a and b with S absent, **without** requiring v. Let f on the logical sites, including the actual S labels, change by at most one along each original edge. Require the logical length, slot and label bounds
\[
   L\le H^{2-\epsilon},\qquad \log(2+B)=H^{o(1)},\qquad
   |S|\le H^{1-\epsilon/3}
\]
of [distant loss windows](distant_loss_window.md#1-statement), and (1) there for this K at scale H. We assume \(H\to\infty\).


Divide Q in physical coordinates into consecutive bins of H sites, with possibly a shorter last bin. Take n full bins of sources, in which every logical site has f-distance at least \(50H\) from a,b and v. Require that the number of bins with some logical site within \(20H\) in height of some source logical site is \(O(n)\). Call these destination bins, including the source bins themselves. Let Y be any allowed subset of S such that each label of \(S-Y\) has f-distance at least \(100H\) from every source site.

## 2. Local conclusion

At least one of the following holds on a subsequence, with fixed positive coefficients.

* A single joint u, reached from a source at logical distance at most \(4H\), has a nonempty private open side whose only exterior neighbors are u and two distinct actual labels in \(S-Y\). The incidences are at most two at u and one at each other contact, with the true full stars of the [one-joint test](width_distance_power.md#4-both-real-exit-choices). The joint is internal to D, reachable from a in D without visiting b or any S label.
* A positive fraction of the destination bins supply prices from a to actual Y labels **without visiting b or any other S label**. At a supplying bin of first coordinate j either
    1. there are \(\Omega(H)\) different such prices in \([j,j+C H]\), or
    2. there is \(p\ge H\) and a set of \(\Omega(p)\) such prices in \([j,j+CH+p]\), all to one label in Y.

Here C is fixed. Price sets at different bins need not be taken together. In particular the source construction concerns a **union** over actual destinations, not the sum of the numbers of prices with their tags. We can require absolute coefficients in the second alternative once the fixed ratio bound for destination bins to source bins is specified.


## 3. Reduction through the low-contact core

Follow [the bin argument §§2–4](distant_loss_window.md#2-per-bin-bookkeeping). We give the checks and changes. Nonbare maxima on Q together cost \(o(H)\), as do those on any one proper Q-ear. For this use ordinary density of a whole nonbare slot, addition of excess cardinalities, substitution into Q, and local sparsity of K as there. Even a substitution skipping v is a price in K. Thus a logical label on Q has physical coordinate differing from its logical index by \(o(H)\), and a high price \(>4H\) on a Q-ear requires more than \(3H\) logical steps.

Select one extra incident edge at each interior bare-bare logical station in the source bins. At a direct T incidence, where T here means the original set S, use the following rule. Its actual destination belongs to Y by height. If the slot has maximum at least H use the whole slot after the Q prefix, giving §2, item 2. Otherwise it offers a power of cost at most H, allowing one and two, to the merged y. Equality of two resulting terminal prices in one bin would close a dyadic in the comparison, by doubling the larger power along the intervening Q section. Thus a linear-in-H number of such direct incidences gives item 1. This power comparison uses the simultaneous S merger, not separate label projections.

As usual chords pay by [short-price localization §§2–3](short_price_localization.md#2-few-destination-bins). At off-Q components select one representative per component per bin using the \(4a+o(H)\) tree charge there. Thus if §2 fails the remaining component representatives number \(\Omega(nH)\). Concretely, in a contrary sequence we may require no indicated one-joint side and only \(o(n)\) supplying bins for every fixed coefficient and C. Such a sequence suffices by diagonalization. Omit those bins at any fixed test whenever used below. A vanishing fraction of source bins or \(o(H)\) records uniformly per bin is negligible.


Within a source bin use a set J of \(O(H^{1-\epsilon/2})\) Q sites covering all large destinations of the remaining representatives x, after omitting as many representatives. A destination is large for x if the maximum price of a proper turn to that Q site exceeds \(4H\). The matching bound in [the bin proof](distant_loss_window.md#2-per-bin-bookkeeping) still applies. When the turn spans v on Q, separation of its ends from the source is automatic from the position of v. Otherwise a substitution preserves v, so the span is at least the price by conditional longestness. All matched long returns thus run between separated tracks as required. The bound on longest arbitrary paths uses true **logical** steps.

In a representative component U keep x and its other low Q contacts, and their through core F, omitting all S incidences and the large destinations. Keep the singleton x if there is no other low contact. The proof of [the one-joint comparison](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons) works with the actual labels in \(J\cup S\). A component hanging at a joint u has exactly two other actual contacts with the claimed incidence bounds, after discarding representatives with a failed individual fold. The latter cost \(o(H)\) per bin, by the same fixed-power projection and \(\log(2+B)=H^{o(1)}\). Access from x within F costs at most \(4H\) and avoids the other Q contacts.

When one other contact is on Q, the proper joint-to-that-contact maximum is \(o(H)\), by actual density and substitution in Q as there. Such a piece has all its internal sites at height within \(o(H)\) of u by 2-connectivity with the temporary marker. Thus if it has another contact in S, that contact is in Y. If an ordinary incidence from F reaches a Q destination, its maximum is also one or \(o(H)\) by the nonbare test. This puts **every** Q contact in one of the destination bins, since each can now be reached from x within \(5H\). A direct incidence from F into S reaches Y by height.


If both additional labels of a hanging piece are in \(S-Y\), we have exactly the first outcome of §2. If one is there and the other is in Y, use the neighbor of the excluded one. It is at f-distance at least \(95H\) from u and lies on a proper passage to the Y label. This gives a maximum at least H for that passage. In fact **any** maximum \(p\ge H\) for a joint-to-Y passage, or on a direct slot from F to Y, supplies item 2 of §2. Delete just the opposite exit slot in the joint test, leaving at most three low sites, and use its dense actual menu. Prepend the Q prefix up to x and the fixed x-to-joint approach. The resulting prices lie between j and \(j+5H+p\). A direct slot works with its ordinary dense count. All of these proper passages avoid b. We can consequently suppose all U contacts in S are in Y and all last exits to them from F, either a direct slot or a single-joint passage, have maximum less than H.

## 4. Bounded actual prices, even to repeated far labels

Apply [noncrossing projection](short_price_localization.md#2-few-destination-bins) to the Q contacts of the representative components. It requires no price bound. Retain a linear total \(\Omega(nH)\) in source bins each having a bounded number of possible destination bins, by discarding bins with too many projected neighbors. On each of these source bins, [the two-direction and decreasing-list scans](short_price_localization.md#4-allowing-long-powers-with-few-large-destinations) leave at most one large Q destination per assignment, outside negligible losses. Both steps use signatures of actual paths in K, not the requirement that v survive.


In U identify just the large Q destination (if present) and its S labels together for the [terminal prefix comparison](terminal_cap_prefix.md#1-scope), using x as entrance and dropping the other low contacts and their final slots. Each failure would open at a power between different sites of \(J\cup S\) with a possible visit to x. Thus \(o(H)\) losses per bin suffice for all these tests. If there is no other low destination, the singleton-core comparison of §3 already puts all x prices in \(O(H)\). If there is none of the proposed merged ends, all x prices already satisfy this as well.

Otherwise the low maximum is at most \(4H\), and the final cost of the longest passage to the new merger is at most H by §3. The hypotheses of the prefix test hold since the entire open U is full on restoring all contacts, and only the stated comparison drops low contacts. Thus if some x maximum to the merged ends exceeds \(C_0H\), for a sufficiently large fixed \(C_0\), there are \(\Omega(H)\) actual x prices up to \(C_0H\) at these ends together. If a positive fraction occur at the single large Q destination, substitution in Q violates (1) of the distant-loss theorem. Otherwise append the Q prefix to x and obtain item 1 of §2 in the source bin, with all actual destinations restored in Y. We may thus require **all** proper prices from x, and hence by first hit between any two contacts of U, to be \(O(H)\).

## 5. Power offers over the whole list of bins

Work now with just the original S merger. If some Q station has a powered arm to y through U, choose such a witness. A single U has at most **three** representative assignments left over the whole source list. Indeed any two bins in which it is used have projected edges both ways, since the resource connects both starts properly. All rightward projections remaining after the losses in §4 are noncrossing, which precludes four such bins.


Use one such arm per resource. The actual terminal prices formed by the Q prefix followed by that arm are all different. Indeed at different feet equality gives a cycle at twice the larger power. At identical feet equality would give that same contradiction or two copies of one unit edge. Arms of different resources have disjoint open parts and no repeated edge, and the whole S merger is valid along Q too. All these feet are in the destination bins and miss both endpoints of Q. In each such bin these prices lie in a fixed \(O(H)\) interval after the bin's initial coordinate. A linear total \(\Omega(nH)\) would give \(\Omega(n)\) supplying bins. Thus we may omit all U having such a power offer at any foot.

The remaining owners have no powered pair involving the exterior y, with y considered as one site. Apply [the localized full-component proof](short_price_localization.md#5-when-a-powered-pair-reaches-outside-a) with this one further exterior label. We specify all changes.

* A power exists by restoring all incidences in the successful S merger. Both its tips are on Q. Any matched substitutions of (3) there give prices in K. For longestness in an individual bin the condition at v is automatically preserved. The mixed tripod total test also retains v, since it uses through paths in the two indicated bins, joined by the **original** middle and extended by the original outer paths. The bins miss v, as do the open components. Thus the same proof discards every assignment having a power to a different bin, at \(o(H)\) cost per source.
* In the remaining proof on a single source bin include y as an extra exterior contact as in [prescribed entrance counting](proper_terminal_count.md#3-the-last-class). The restricted merger is safe since no power in the open component involves y. The wide count and the narrow replacements therefore have the same hypotheses. For new powers landing on the original Q, the localized argument is unchanged: the price is \(O(H)\) since it can follow a prefix of one proper through passage between the old two extreme contacts to give a proper passage of that owner. The new rail need not be longest for the remote count.


* A new power ending at y has the same bound \(O(H)\) by that prefix argument and §4 of **this** note. It opens at an actual label in Y. Each new spoke has a different start on the actual edited bin. They are private except at y. Thus a linear number yield \(\Omega(H)\) distinct a-to-Y prices by the earlier two-power comparison on this edited path. The unchanged Q prefix up to the bin ensures the location required in item 1 of §2. Excluding a possible \(o(n)\) bins with this property, repeat the localized contradiction on any bin with a linear number of assignments. This proves §2.

For clarity, (1) for the signed prices of the whole Q menu was imposed on arbitrary replacements, whereas fixing v was used only for the maximizing comparisons. A longest path forced through a deep vertex is sufficient, but an arbitrary long path is not.

## 6. A weighted consequence on a height strip

Assume \(H\log^2(2d)\le R\) with the logical path bound polynomial in d, and that Q traverses the level c in height up to one unit, with \([c-2R,c+2R]\) missing the heights of a,b and v. Assume all labels of \(S-Y\) miss this same interval. Write \(W=R/(C\log(2d))\) with C a sufficiently large fixed constant. Then either one of the one-joint pieces of §2 occurs at a joint of height in \([c-2R,c+2R]\), or some interval of length \(O(W)\) contains \(\Omega(W)\) different proper a-to-Y prices.


For a proof count full bins having a logical site within radius r of c, obtaining \(N(r)\). We have \(N(W)\gtrsim W/H\) by Lipschitz traversal and \(N(r)\) polynomially bounded, since the nonbare charge on Q is \(o(H)\). At some r in \([W,R]\) the count at \(r+4W\) is at most twice that at r; otherwise iterating in increments \(4W\) contradicts this polynomial bound, taking C sufficiently large. Use the n bins at r as sources. All of them are at the required height separations. There are at most \(2n\) destination bins, since H is \(o(W)\); a final truncated bin near b cannot be among them. The one-joint alternative is excluded by hypothesis.

We have \(\Omega(n)\) supplying bins. Group them by temporal windows of \(\lfloor W\rfloor\) successive Q sites covering their initial coordinates. There are \(O(nH/W)\) occupied windows. Indeed every full bin touching one such window has a logical site within \(r+4W\) of c, by the unit bound along logical steps and the total \(o(H)\) nonbare charge. Such a window is away from the terminal ends. Distinct full windows each account for \(\Omega(W/H)\) different complete bins. Thus there is a temporal window containing \(\Omega(W/H)\) supplying bins.


In item 2 of §2, if any \(p\ge W\), partition its price range into intervals of width W to finish. Otherwise all offered prices within the selected temporal window are in a common interval of length \(O(W)\). For each supplying bin with coordinate j take its indicated price interval beginning there. Select disjoint such intervals greedily by decreasing length. Each selected interval of length w covers in its triple enlargement at most \(O(w/H)\) bin origins, since \(w\gtrsim H\). It supplies \(\Omega(w)\) prices. Hence together they supply \(\Omega(W)\) different prices. This proves the stated consequence.

More generally the last argument works at any \(W\gg H\) when n full source bins have \(O(n)\) full bins within height distance \(3W\) of their logical sites, and the sources are at height distance at least \(10W\) from a,b,v and all excluded labels. In particular a height range whose middle carries a fixed fraction of the count of bins in its enlargement gives such a conclusion directly, with W a suitable fixed fraction of its radius.


[Finite checks](check_interior_activation.py) and [receipt](check_interior_activation.txt) test 500 temporal interval covers, 500 radius matchings and the elementary prefix and power-signature calculations. They do not check the existence of the required graph pieces or verify any limiting statement.
