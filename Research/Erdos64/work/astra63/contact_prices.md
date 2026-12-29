# A polynomial bound on the prices inside each mixed component of a maximum linkage

29 December 2026 UTC. This uses the physical [terminal counting argument](terminal_length_count.md) with extra contacts. The order comparison is strictly below the one-defect minimum N. No raw interval test is needed. All lengths, including the size of a track interval, count physical edges except when discussing the explicitly named logical skeleton.

## 1. Counting with many contacts

Take a nonempty connected set U of full vertices, with all neighbors outside U in a set B of r distinct contacts. Use the graph of U with all edges touching U, in a finite simple dyadic-free graph of order below N. A proper passage has distinct endpoints in B and nonempty open interior in U. Suppose a family of tested contact pairs has at most k distinct proper prices per pair, with \(k\ge1\). Let \(L\ge1\) bound the number of different powers of two up through the largest proper price, including one and two.

Let \(x,y\in B\) be one tested pair with some proper passage. Assume for every \(z\in B-\{x,y\}\) that at least one of \(xz,yz\) is tested. Then the maximum proper x,y length m satisfies
\[
                     m=O((k+1)(k^3+rk+r^2)L).                \tag{1}
\]
No price test is made through another contact.

In particular, if B is partitioned into two groups and every pair across the groups is tested, (1) holds for **each** such pair. This does not identify all contacts in a group. In another use, two groups have all pairs tested *within* each group and just one tested pair across. We then get (1) for this last pair.

### Proof

Fix a longest proper x,y path T. Consider the components of U off T. Each has at most \(k+1\) distinct neighbors in the open T. Indeed choose one incidence per such neighbor and join them as pendant leaves of a tree within the component. For three of the leaves in order \(a,b,c\), let the saving between two be their separation on T minus their tree distance. All these savings are nonnegative by maximality. The saving from a to c is the sum of the savings from a to b and b to c plus twice the positive distance from b to the tree path a to c. Thus from the first leaf the savings strictly increase, giving the bound. Each path substitution stays inside U between x and y.

From each such component choose one ear of power length between distinct sites in \(B\cup T^\circ\), with interior in that component. Indeed a vertex there seeing two such sites gives a two-edge ear. Otherwise merge all the neighbors outside the component to one vertex, keeping only the component and its incidences. No internal degree is lost. There are at least two exterior incidences by the one-defect test, pruning a possible leaf if needed. The merger has degree at least two and the comparison order is below N. A forced dyadic opens to the required ear since a return to one original site was already impossible. Include also each chord inside the open T and each direct edge between B and the open T outside the path as an ear of price one.

For two internal tips the chosen price is at most their span by maximality. With a single internal tip the bound is by the largest proper price among **all** pairs. Thus L suffices throughout.

* With both tips in B there are at most \(r^2L\) choices. Two different components giving the same pair and power would close a dyadic.
* With a single tip z in B, choose one of x,y different from z whose pair with z is tested. At a fixed power the T distance of the other tip from this chosen end has at most k values. Just add the priced ear to this T prefix or suffix. It is a proper path with distinct endpoints and no internal B site. For fixed z, internal tip and power there cannot be two such ears, by simplicity or the same dyadic test. This costs at most \(rkL\).
* With neither tip in B, the saving from the ear is strictly positive, since equality for a power would close a dyadic or repeat a single edge. Fix the power p and the saving. All spans have the same length and distinct left tips. Fewer than k closed spans can be disjoint by adding their positive savings independently. Stab them at fewer than k points, greedily at the first right endpoint. At any one of these points fix the leftmost span. With a span whose left tip is j positions later we can reverse the overlap, giving saving \(2j-2p\), including zero overlap. This is the [two-ear calculation](terminal_length_count.md#counting-intervals-of-fixed-price-and-fixed-saving) on an actual x,y passage. Thus at most \(k+1\) spans occur at that point. There are at most k savings and L powers.

Every internal T site has at least one more incidence. Each chosen component accounts for at most \(k+1\) such sites and a direct edge at most two. This proves (1).

## 2. All prices from one tested crossing

Suppose the contacts B are separated into two nonempty groups, with all pairs tested within each group and at least one tested pair xy across. Assume \(r\le 2k+2\). Then **every** proper price, even of an untested pair, is
\[
                               O(k^8 L^2).                      \tag{2}
\]

Use T as before, of length \(O(k^4 L)\). Every component D of \(U-T^\circ\) has a nonempty set I of contacts in \(T^\circ\), by connectivity and nonemptiness of \(T^\circ\). Also \(|I|\le k+1\) by the first calculation. Let J be the contacts of D in B. We assert that every proper passage through D from any \(i\in I\) to \(z\in J\) has a length from a list of at most k possibilities **for that pair**. In fact we can extend each passage by the same part of T to a tested pair, as in the single-tip calculation. This even covers \(z=x,y\) by using the other end. No extra sites of I are used in the varying portion.

Apply (1) to D with contact groups I and J and all pairs across tested, when J is nonempty. Its proper prices are bounded by the largest original proper price. For two contacts in I use substitution on T, for two in J this is immediate, and for a mixed pair extend to the chosen end of T. Thus the same L suffices. Every I,J proper passage costs \(O(k^4 L)\).

Now split an arbitrary proper passage through U at all hits of \(T^\circ\). Between successive hits the length is at most m by maximality of T. The at most two end portions are direct incidences or covered by the preceding D estimate. If there is no hit, join an I contact of the relevant D to a first interior hit of the passage through D. This gives two I,J passages on separate tests, together covering the old price. There are at most m hits, proving (2). All degree requirements in (1) are retained inside D since only the *contact sets* have changed.

## 3. Application to the maximum two-track problem

Use a rigid opening in [the local problem](narrow_prices.md#1-the-local-parameter), with disjoint marks e,g. Let F be its physical graph after deleting e and the slot g. Use a **maximum** linkage P,Q in F of total length t, let V be the set of all linkage totals, and set
\[
                          k=|V|,\qquad L=\lceil\log_2(16t)\rceil .
\]
A component W of \(F-V(P\cup Q)\) is mixed if it touches both rails. Here \(V(P\cup Q)\) denotes the vertex set only. Every W has full stars off the two rails, and at most \(k+1\) contacts on each rail by the same pendant-tree argument, since a proper same-rail return replaces its span and preserves the other track. All proper prices between a fixed pair on one rail therefore have cardinality at most k.

**Conclusion.** Apart from at most one mixed component with at most \(2k+2\) contacts, (2) bounds **every** proper price through every mixed component. In fact it holds at each mixed W for which there is any other P-to-Q connection avoiding W. To see the bound on L, close any proper passage by a rail interval if the ends lie on one rail, or use rail portions and a second crossing trimmed to first hits if opposite. This is a simple cycle. Its length is at most \(7t\) by [the open circumference bound](two_track_circumference.md#physical-consequence). It remains to obtain a tested opposite pair.

Project the two tracks to the logical rails. A component in a used slot left off its selected path can meet just that path. A mixed W without an off-rail logical site thus lies inside a single unused slot between the rails. Such a slot is nonbare and, by the compatibility hypothesis, can be used in a linkage. All proper prices through W between its two ends are substitutable there. In every other mixed W the off-rail logical sites form one connected off-rail component W' and all incidences to the rails project to the corresponding logical contacts. Indeed a slot with just one pole on the rails retains every other site connected to its other pole on removing the first, by the ordinary series convention. Slots with both poles off the rails remain connected. The assumed second crossing avoiding W also projects to a connection off W' (one may trim its two rail hits). No exit through the interior of a used slot can meet the opposite rail.

Use [the contraction by contact side](two_track_circumference.md#contracting-by-contact-side) on W'. Indeed \(R-W'\) is 2-connected by the cycle formed by the rails and the marks, with the other components attached even after a deletion. Replace W' by two sites joined by h, each joined to its own contact group, contracting a singleton group as in that proof. The resulting simple graph is 3-connected and stays connected after deleting e,g,h, since the second crossing survives. The three-edge test supplies a linkage using h, giving a traversal between one fixed contact of each group. This is the **only** use of the replacement in that linkage. Substitute any actual proper passage in W between those sites and lift everything else at fixed prices. Thus at most k different proper prices occur on that pair, exactly the additional test needed for Section 2. In particular the argument never assumes every pair between P and Q is traversable.

## 4. Restriction to exact contacts

We can mark \(O(k^{13} L^2+k^4 L)\) sites on P and Q so that every component off the rails with fresh contacts has at most two fresh contacts on each rail and all proper same-rail passages between fresh contacts have price **exactly** their span. Here fresh means not marked. An edge directly joining two sites of one rail outside that path can be required to have both ends marked too.

Indeed one-rail full components and same-rail chords admit a power ear each and cost \(O(k^4 L)\) covered sites, by the argument for two internal tips in Section 1 on each rail, now allowing its two ends as well. Mark all of these contacts and those of the one possible mixed exception. At every remaining mixed W which has a strict saving on a proper same-rail pair, choose one such passage, of integer cost at most \(Ck^8 L^2\) by (2). For fixed cost and fixed positive saving, there can be repeated pairs since the cost need not be a power.

Use the following precise choice to handle this. Select an inclusion-maximal set of positive pairs with disjoint tips, at most one per mixed W, using either rail. At fixed integer cost and fixed saving on a given rail the interval-stabbing and reversal count of Section 1 still applies to this matching, giving at most \(k^2\) pairs. Different components give disjoint open passages. There are at most k savings and the stated number of possible costs. Mark every contact on either rail of the selected components, paying at most \(2k+2\) per component. On any other component a positive pair with both tips fresh could be added, impossible. All remaining same-rail tests therefore have exact lengths. Three fresh contacts on one rail are impossible by the strict increase of the tree savings from the first. This proves the stated bound with slack.

The strict pairing argument controls individual components and positive pairs. It does not say a large collection of opposite-rail pairs is traversable simultaneously. See the [finite checks](check_contact_prices.py) and [receipt](check_contact_prices.txt) for the passage and component calculations. This is a written argument with the indicated mathematical inputs.
