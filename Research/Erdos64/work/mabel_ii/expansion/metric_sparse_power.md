# A smaller gap by separating the two contact thresholds

2 January 2027 UTC. Retain the [ambient bisection hypotheses and edge-loss convention](metric_price_power.md#1-statement), including either an ordinary pair at distance s, or a prescribed return of cost at most T. For every fixed \(\epsilon>0\) there is a constant \(C_\epsilon\) such that one may use
\[
              \boxed{\displaystyle
                G=C_\epsilon\, m^{5/7+\epsilon} T^{6/7}}        \tag{1}
\]
there. The proof uses [the count of distinct bin pairs](metric_channel_count.md) and an additional radius for grouping links. The simpler consequence \(G=O(m^{3/4}T^{3/4})\) needs only the latter grouping. For bounded original damage on a polynomial price m the estimate (1) gives gap at most \(m^{5/7+o(1)}\). It also applies to the [compressed tests](shared_power_cut.md#2-proper-passages-with-chosen-endpoint-colors) with their respective metric factors.

## 1. Which pairs need to be retained?

Suppose to the contrary we have the [denial at loss g](metric_price_power.md#2-the-initial-domain). Write \(r=\lceil100(T+1)\rceil,\ k=1+\lceil m/g\rceil\). We will get a contradiction whenever for some fixed \(0<\delta\le1/2\),
\[
                       k^{7/2+\delta}r^3=o(m).                  \tag{2}
\]
For (1), if not trivial, take \(\delta\le\epsilon\) sufficiently small. Indeed an unbounded violation gives \(k=O(m^{2/7-\epsilon} T^{-6/7})\), so (2) holds. The \(3/4\) estimate corresponds to \(\delta=1/2\). Condition (2) implies \(r=o(g)\) and \(mT/g=o(g)\), sufficient for the ordinary projection and coverage proofs. Make the same choice of I using only links through r, called the short links. Use the same bins of diameter at most \(g/50\).

Now form a second list of **all** allowed P ears of cost at most \(2r\) with both tips in I and span larger than cost. Again every span is at least g. Take an inclusion-maximal family subject to all of these restrictions.

* The open interiors are pairwise disjoint.
* All tips are mutually separated along P by more than \(20r\).
* No pair of bins occurs twice.

Let \(\mathcal C\) be the set of unordered bin pairs represented by the selected family. Then
\[
                       |\mathcal C|\le O_\delta(J),
                    \qquad J=k^{3/2+\delta}
\]
by [the ordered count](metric_channel_count.md#1-statement), or trivially when \(\delta=1/2\). Put all the selected tips into the initial center list, along with the ends of the bins and I, and the earlier a,c.

Use [the center construction](metric_price_power.md#3-centers-and-ordered-lists) at threshold \(2r\), only on the pairs in \(\mathcal C\). Use all second-list links between those bin pairs. The same four-link proof applies. There are \(O_\delta(J)\) centers. Call the region within \(1000r\) of any center the center neighborhoods. Here are two consequences.

1. For a site outside the center neighborhoods, the second-list links from it **between represented bins and with their other tip outside the neighborhoods** can go to at most one destination bin. Indeed the same disjoint witness ranges apply at the doubled threshold.
2. For a second-list link whose bin pair is unrepresented, either a tip is within \(20r\) of a selected tip or the link meets the open part of a selected link internally. In particular from a start outside the center neighborhoods we have a passage otherwise off P to a center neighborhood of cost at most \(4r\). In the meeting case follow the new link to the meeting and the old one to one of its tips, simplifying. If a tip so reached equaled the original start, that start was itself a center. Maximality is used only on an unrepresented bin pair.

Build the actual rectangles with just the short links of represented pairs **outside the center neighborhoods at both ends**. Call these paired. All other short links starting outside the neighborhoods allow the ordinary move of item 2 or go directly into a center neighborhood. In applying the rectangle construction the running maxima still have error at most \(2r\), since these records are short. Their separation into destination ranges uses the larger margin of item 1. The number of rectangles after splitting is \(O_\delta(J)\): there are at most \(|\mathcal C|\) initial lists and at most one split per center.

## 2. The smaller steps

Use
\[
      b=10^4 r,\quad R=10^9r,\quad
          U=\lceil\sqrt{mR/J}\rceil,\quad
                    q=\lceil10^5 r\rceil,\quad Q_0=q+10 .
\]
Now \(R=o(U)\), and
\[
             q(J+m/U)R+qJU=O(\sqrt{m J r^3})=o(g)              \tag{3}
\]
by (2). Run [the anchor proof](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run) on these short paired links. The robust crossing used there is still through r, and the position projected to either rail with budget r still gives an exit through r. Only the final conclusion changes to an ordinary departure to a center neighborhood through \(4r\). Indeed the departure is far from every center since it lies between widely separated successive groups in the open projection. The only possible represented destination off all center neighborhoods would be the original opposite bin. This proves the required ordinary departure in every q-step run.

Use the [same peeling and grouping](metric_price_power.md#5-exposed-parts-and-the-number-of-offers), now including \(1200r\)-neighborhoods of all centers in the hubs before thickening by b. There are \(O_\delta(J)\) central pairs and \(O_\delta(q(J+m/U))\) peeled projections. All hub and end loss bounds hold by (3), since the thickness \(b+1200r\) still leaves all required margins. The ordinary choices on noncentral segments cost at most \(4r\) using the two consequences of §1 and the same paired-step rule as before.

On a central pair the X end gets the ordinary departure through \(4r\) in the indicated run. On the other side Y we need **one** start only. Choose it by coverage with its actual position more than \(100r\) inside the second Y step. If there is a P ear from this start to a center neighborhood, otherwise off P and of cost at most \(4r\), take it as the ordinary departure. This includes the outcome of item 2. Otherwise the original short link is paired. Use it as the mixed rung exactly as in [the end assignment](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost).

## 3. No two of these mixed rungs meet

For the chosen mixed rung on Y both actual tips are farther than \(1000r\) from every center. Any two proposed mixed moves have tips separated by more than \(10r\) along P. Indeed the tips are in the second steps of their own pairs up to \(2r\) errors. There is at least one full step before them from their own ends, ample remaining steps to the other end, and different projection interiors are disjoint.

If two such rungs meet internally, join the Y start on the first to **each** of the two tips of the second through this meeting in two separate tests. These are P ears of cost at most \(2r\) after simplification, since all four original tips are distinct and the open parts miss P. They are cheaper than their spans, so lie in the second list. Both bin pairs must be represented by §1 item 2, since the Y start has no ordinary offer to a center neighborhood at cost through \(4r\). But the two tips of the second lie in different bins, contradicting item 1. Thus no such meeting occurs.

Convert mixed links meeting the original ordinary choices into ordinary moves as in [the forest proof](metric_price_power.md#6-conflicts-and-real-landings), now at cost through \(5r\). Use the shortest-path forest, preserving disjointness from every remaining mixed rung. The conversions may end in a hub away from the center neighborhoods, which does not affect this last step. All displacement margins still give a strict saving when changed. In particular a noncentral end starts at least \(2b\) inward and a mixed X star has offset greater than its rung offset by at least \(R-4r\). A self-target after forest assignment is still excluded by direct shortening. Apply [the same parity and physical realization](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost). Its total loss of old edges is \(o(g)\) by (3), a contradiction.

## 4. Consequences

Condition (2) gives a relative bound of order \((T^3/m)^{1/(7/2+\delta)}\). Thus (1) can also be used with this sharper dependence on T. In particular for an edge or a two-contact passage with a given short return, the smallest qualifying price is \(O(T^3)\) if one exists. For proper color cuts in a connected exterior use [the projection](shared_power_cut.md) with \(O(T)\) metric allowance. At polynomial prices with subpower T, every fixed \(1<\lambda<7/5\) is now allowed as a width-growth exponent in [the interval propagation](shared_power_regions.md#2-an-opening-either-pays-its-entire-maximum-or-raises-the-exponent) with its other hypotheses unchanged. A reserved polynomial width W can handle an additional crossing maximum through \(W^\lambda\), since the gap is \(o(W)\) and the allowed connector variation is subpower. The number of openings which could need truncation before reaching the global scale decreases accordingly. This uses an existing independent width. The [square-root obstruction](shared_power_obstruction.md) explains why one cannot expect constant gaps from the metric hypothesis alone.

[The checks](metric_channel_check.py) and [receipt](metric_channel_check.txt) include the finite channel table and estimates for the doubled and original thresholds. A power bound on the distance to a price does not certify that price.
