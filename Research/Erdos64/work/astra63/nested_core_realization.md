# Inner intervals at a sparse ordinary cutoff

31 December 2026 UTC. Alternative ending of [the fixed-fraction proof](fixed_fraction_parity.md), starting at [originating rail §§1–4](originating_rail.md). It uses the deletion estimate of the fixed-fraction proof and [the inner-interval count](nested_core_count.md). The upper bound on individual prices in terms of rail spans, comparable choices at one record, a three-rail theorem and a linear estimate for general two-contact returns are unnecessary in this ending.

## 1. Apply the same cleaning to a smaller interval

Use the favorable sequence and notation of originating rail. In particular there are \(\Omega(H)\) private components W with different starts x outside \(Y=P\cap Z\), \(|Y|=o(H)\). Their open parts are the physical open components with all contacts restored. Write b for the greatest proper price of W and \(a_v=|A_{xv}|\) for each other actual contact v. The inputs, after discarding \(o(H)\) records, are
\[
       b\to\infty,\qquad b=o(H),\qquad
       \max_{v\ne x}a_v=o(b),\qquad
       \sum_{v\ne x}a_v\ge c b,\qquad
       \sum_{v\notin Y\cup\{x\}}a_v=o(b).
\]

Take any prescribed \(o(H)\) forbidden signatures, that is, pairs \((v,x+p)\) and \((v,x-p)\) in separate lists. Call a label in Y available if it has at least one proper x-to-label price p using neither forbidden pair. Keep its full menu, remembering one such choice. The [signature estimate](originating_rail.md#3-a-small-cover-of-actual-signatures) shows that the sum of \(a_v\) at unavailable labels is \(o(b)\) after \(o(H)\) losses. An equal-span choice would be harmless here.

On each side of x with at least four available labels retain them all. Reserve the last three, farthest from x, for the outer strip. Use the remaining labels of this side for the inner interval. On a side with fewer than four available labels retain none. Let D be x together with all the inner labels. Denote by E all original contacts outside D, including the three reserved contacts whenever present. Then
\[
                             \sum_{v\in E}a_v=o(b),                \tag{1}
\]
since the additional omissions affect at most six labels. Thus D contains a diverging number of different contacts. The full record uses D together with all reserved contacts. Its one outermost price in each active direction can be chosen among the remembered choices.

## 2. Width on D

The argument of [fixed fraction §§3–4](fixed_fraction_parity.md#3-a-local-count-with-deletions-at-the-reference-path) applies verbatim to D. In particular those paragraphs require only (1) and the small individual shares, with no use of a changed turn on D or price comparability within a guard pair. Here are the details to make this dependency precise.

Let S be the length of the hull of D on P, s the diameter of its local price set, using only W, its incidences to D and that hull on P. Every proper price between any two sites of D is within s of their physical separation by single substitution. In each record choose a longest proper x-to-u passage R for a specified contact u, of length t greater than one. Drop specified contacts other than x,u by removing them and every component of the open part off R touching such a contact. Keep the open component containing the interior of R with remaining incidences. Any damaged internal site lies on R, having a direct or off-R approach to a dropped contact. A component separated from the interior of R after these removals has no edge to the retained open component. Thus the number d of these damaged sites is bounded by the number of affected internal positions on R.

The [prescribed entrance proof](proper_terminal_count.md#2-counting-all-the-extra-powers) gives
\[
              t\le C\left(1+d+a_u+
                      \sum_{v\text{ still present},\ v\ne x,u}a_v+e_W\right).
\]
R remains longest at its two fixed tips, and the proof charges the sites of this rail itself. Here \(e_W\) counts only the exceptional exterior powers, including at u, in that argument. For any one such choice per W it is \(o(b)\) outside \(o(H)\) records by [the aggregate projection](originating_rail.md#2-an-aggregate-projection-bound). Indeed deleting physical components has not introduced any new passage. All witnesses still have real contacts, avoid other contacts internally and have price at most b. Projection at each fixed power in the common \(O(H)\) contact universe therefore applies in each of the boundedly many disjoint families.

We claim \(s\ge\epsilon S\) for fixed sufficiently small \(\epsilon>0\) outside \(o(H)\) records. Suppose there is a linear list with the contrary inequality. If \(S\le\delta b\), some x-to-u maximum is at least \(b/2\) by joining x at a first hit of a longest proper passage. Thus \(u\notin D\) when \(\delta\) is small. Drop \(D-\{x\}\). Every damaged position i gives an x-to-D turn by the prefix and the approach, so \(i\le S+s\). Consequently \(d\le2\delta b+1\), and (1) contradicts the preceding display for \(\delta\) sufficiently small.

Otherwise choose as u a farthest site of D from x, reflecting so \(u>x\). Write \(T=u-x\ge S/2\). Then \(T-s\le t\le T+s\) and \(S=O(b)\) for small \(\epsilon\). Drop \(D-\{x,u\}\). The approaches from R to sites between x and u are rungs on the two internally disjoint paths R and \(P[x,u]\). Their x-to-u prices are bounded by \(T+s\) since the rest of the hull remains untouched. By [rail spread](rail_spread.md#counting-contacts-without-an-order-assumption) they affect at most \(3(2(T+s)-t-T)\le9s\) internal positions, even if the approaches meet. For a dropped \(v<x\), an approach of price w at i gives
\[
               |i+w-(x-v)|\le s,\qquad |t-i+w-(u-v)|\le s .
\]
Hence \(2i\le3s\). Thus \(d\le11s+1\), and the right hand side of the deletion estimate is at most \(C(11\epsilon S+o(S))\) by (1) and \(a_u=o(b)\). The left hand side is at least \((1/2-\epsilon)S\). This contradiction for sufficiently small fixed \(\epsilon\) proves the claim.

## 3. Only the outermost arms need simultaneous signs

Choose a maximal subfamily with records of §1 satisfying this width condition on their inner intervals and with the two signed lists separately injective over their outermost choices. Records are allowed to choose different retained subsets of their Y contacts, using the three reserved contacts per active side. If the selected subfamily were \(o(H)\), forbid just its outermost signatures, at most two entries of either sign per record. On the untouched linear list, §§1–2 give a new record avoiding these signatures and satisfying the width condition. The two active sides, when both present, have different outermost labels. This contradicts maximality.

On this linear family apply [the cutoff result](nested_core_count.md#5-with-a-cutoff) with threshold \(H/2\). All fixed outermost prices are \(o(H)\), P costs at most \(H/128\), and the ordinary count through \(H/2\) is \(o(H)\) with the other flank and reserve held. The full record unions, including inner-interval menus, are genuine physical subgraphs. Every path between logical rail ends projects to a logical path using whole slots, so their P-end maximum and the bills of outermost-arm traversals are \(O(H)\). This is the required contradiction. The signed sums in the finite proof impose no simultaneous realizability assumption beyond the explicit disjoint substitutions.

Thus the same comparable-scale conclusion follows using only repeated **two** rails in the final count. This is a differently scoped proof of the same conclusion as fixed fraction. It does not give a uniform lower coefficient for \(H/p\to0\).
