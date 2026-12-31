# Excluding complementary prices at the surviving contacts

31 December 2026 UTC. In any one component let \(A(u,v)\) consist of prices of proper paths between those **fixed** contacts, with open interior inside the component. Say a price a is certified at that pair if \(a+a'\) is a power of two at least four for some \(a'\in A(u,v)\). A power is itself certified. When \(a\ne a'\) both prices are certified. The two witnesses can overlap outside their terminals; every use below takes only one of them at a time.

## 1. Between positions on P

In the [unavoidable failed-fold branch](unavoidable_hub_fold.md) require in addition that
\[
            (A(u,v)+A(u,v))\cap\{4,8,16,\ldots\}=\varnothing    \tag{1}
\]
for **every** two distinct P contacts of each surviving W. Here and below the displayed list is of dyadics only. This strengthening is valid without bounding the logical order.

To prove it, in the preparation of the proper-power hulls take as powered tips all tips of every certified pair between P sites; each member of a pair of equal prices is a power. Use their enlarged hull, including the assigned sites of its component. Here are the precise additional tests.

* For the straddlers at any cut, the [power-rail calculation](power_rail_count.md#1-statement-and-the-only-pair-test) already allows a complementary pair. For the [same-side](repeated_power_tripods.md#1-results) and [mixed](mixed_power_tripods.md#1-statement) tripods, any forbidden equality between two tested prices at different components would say that the absolute price difference equals the sum of the two intervening rail gaps. Closing with the complementary choice for the **larger** price and the original choice for the other gives the specified dyadic, including the tie tests. A price equal to its own same-rail span also closes with the complementary choice. The auxiliary third leg need not survive the change: it is not used in these comparisons. At the formal step, straddlers use the two real portions only. The cut witness is chosen after the cut at a genuine pair of contacts.
* On a real portion every certified price has strictly positive saving, since equality with the span closes via its complement. In [the wide-record argument](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records), the local count for at least three retained feet and the congruent-end count use only the passage geometry. With just two retained feet, the noncongruent laminar charge uses a single certified price per record. If its saving occurred in the sum of its descendant intervals, close **that** route by the complementary choice of the parent. This forces the same contradiction to a physical dyadic. The divided-diameter, crossing and induction calculations therefore still apply.
* The bounded-packing argument for the resulting narrow intervals in [unavoidable hub fold §3](unavoidable_hub_fold.md#3-using-both-extremes-of-each-hull) uses **true** power paths only. Every actual power has both tips in the enlarged interval; that is all this use needs. The two old extrema can again give at most one disjoint power between them.

All these intervals are then covered and replaced as before. Thus (1) can be imposed on the remaining linear family. Any auxiliary fold, two-leaf comparison, or imaging of newly obtained spokes in the replacements still uses the original powers in that argument. The activation of the bounded exact components and the active thinning in [wide unpowered](wide_unpowered.md) are unchanged. The shell argument for the short pair, when used, still requires true power witnesses on the final y offers.

## 2. At the assigned entrance to y when \(n=O(M^2)\)

Under the additional quadratic-order assumption, the x in [two image charges](two_image_charges.md#1-consequences-at-bounded-quadratic-logical-order) can be chosen with
\[
            (A(x,y)+A(x,y))\cap\{4,8,16,\ldots\}=\varnothing.   \tag{2}
\]
In its final two-contact case, the sole price Q from u to y is the only **certified** price in that menu; this does not claim there are no uncertified prices.

Indeed on the surviving active no-proper list all prices are uniformly \(o(M)\) by [the macroscopic-volume argument](macro_hub_volume.md). Use all certified y prices in place of powers in the two separate image counts, still capping each group's selected list at 16 for the witnesses in one test. A same-sign collision in different components at different positions closes to the power attached to the larger price, by taking that price's complement. At one common position and equal prices take either complement. A mixed-sign collision at a shift exceeding twice the largest price uses only the two tested prices themselves. An ordinary offer outside these groups costing a genuine power simply has itself as its complement. Thus the two inequalities in [the separate counts](two_image_charges.md#3-two-separate-counts) hold with these new tests, including after splitting into real portions.

If all h remaining assigned sites in a group have a certificate, one gets at least \(h+1\) positions counted separately over the two signs. When one of those contacts has two different certified prices, keep those two as well as one at the others. The two coordinate counts have product at least \(h+1\) since the coordinate pair recovers both origin and price. Their sum is therefore at least \(h+1\) for \(1\le h\le4\), with five or more when \(h=4\). If none has two such prices, each witness must be a power, so the previous [four-position test](unpowered_assignment.md#2-the-cost-of-four-possible-conflicts) applies directly. The image counts can be made for the same selected pairs at these h sites on each path; splitting between real portions can only add to the corresponding lower bounds. This excludes all such groups from \(A+2B\le3h\), proving (2) at one of the assigned x.

In the fully safe two-local-contact case u already supplies a proper power. A second certified price at u gives four different signed entries on the original path. If \(h=1\) this alone violates \(A+2B\le3h\). If \(h=2\) the same four entries are available on the replacement path as well. This proves the stated single-certificate conclusion. No shift of the certificate price to a different terminal pair has been used.
