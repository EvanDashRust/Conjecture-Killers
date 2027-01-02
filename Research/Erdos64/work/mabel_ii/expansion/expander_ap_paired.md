# Count a complementary pair at a station, even without an individual power

2 January 2027 UTC. This strengthens [the unused-pole count](expander_ap_poles.md). It changes only the image calculation. The choices in one menu need not be disjoint from each other. In particular their actual last labels can be different.

## 1. The two images

Keep one rail with integer positions i. At i let a record be two actual prices \(a,b\le H\) to labels in Y, with \(a+b\) a power of two. The two paths avoid the rail except at i, and meet Y only at their individual last sites. They can come from the same unused alternative. Use the two images
\[
                           i+a,\qquad i-b+U
\]
with U the first dyadic strictly above \(2H\).

For different sites \(i<j\) with equal first images, take b at i and \(a'\) at j. Together with the intervening rail they cost
\[
                    b+(j-i)+a'=b+a .
\]
Equal second images give \(a'+b'\) on these very choices. At a cross-image collision it must be the earlier second image against the later first one, by the choice of U. These two choices then give U. All the comparisons yield honest powers under the same disjointness assumptions. Each uses only one choice at a site. Whether \(a\) or b is the larger was irrelevant.

Thus a pair of **different** prices with power sum gives two records by reversal, with their first images distinct and second images distinct. Individual power choices are records with \(a=b\). The latter are still useful when one offers nothing else.

## 2. Apply to the matching of failed sites

In [the pole test §§4–7](expander_ap_poles.md#4-a-single-successful-alternative) permit a price pair in deciding whether x is served. At any failed x in this stronger sense the test at v still gives at least one genuine power. Give its alternative two records if there are two distinct powers **or** an unequal pair of complementary prices in that same eligible menu. In the latter case use both orders. We assume H bounds all prices selected by these rules, including the individual power whenever used for the count.

First pay v sites with a repeated individual power from different assigned alternatives as in that proof. Also pay a v when a selected first coordinate price a repeats across two assigned alternatives, or a second coordinate price b does. If the first price a repeats, take a from one and the complementary price from the other. This gives a true power passage through v between Y sites, or a forbidden cycle at one label, since the two alternatives are private. The argument for a repeated b is the same. There are still at most \(O(|Y|\ln(2n))\) such v by selecting one passage per affected site, and the repeated-pole argument pays **all** x assigned to them within the previous error. The count of choices at an uncharged v is \(O(\ln(2n))\) even when the selected records use nonpower prices, since each contributing alternative had its own different individual power as well.

At each of the other good sites use a single record, choosing its order if necessary. For two possibly conflicting sites each has two different entries. We can make their sums \(2i+U+a-b\) and \(2j+U+a'-b'\) different. Indeed a nonsymmetric record has two different sums under reversal and if both are symmetric their sums already differ. Make this choice separately per potential conflict pair, which form a matching. This keeps the deletion cost of at most one entry per pair.

The same geometric summation therefore proves [the image inequality](expander_ap_poles.md#6-paying-several-failures-at-one-pole) with this stronger interpretation of e and l. The consequences in §7 apply. At every matched pair in the residual obstruction, the failed x menu has **no** pair of prices summing to a power, including repetition. At the served v the **only** such pair repeats its unique power p.

## 3. An alignment and a supplementary price

In such a matched alternative the v-to-label power p can be attained through either of its two initial incidences. Work in its successful individual fold with label z. All p paths meet one another internally, since disjoint interiors would give a cycle of length \(2p\). Suppose two have a common internal site w where one can interchange the initial and final parts in **both** directions to obtain simple v,z paths. They must have equal price to w. Otherwise the new paths have different lengths summing to \(2p\), supplying the excluded pair. This applies, for example, at every common site if their common visits occur in the same order. With inverted visits such a switch is not presumed to be simple.

For the residual case with x a leaf and \(d(v)=2\), there is in addition a v,z passage of price \(P-1\) at some dyadic \(P\ge4\), avoiding x. Indeed delete x and insert the edge vz. This is simple since v is a pole and no decoration there was included. Both v and z are full and at most one neighbor of x is deficient. A forced dyadic must use the new edge by the successful old fold. Remove that edge. The resulting passage uses the actual last label and is additional to the power p since \(P-1\) is odd and at least three. It is not automatically a complementary price at p.

## 4. A second comparison on the residual arm

At that last configuration delete v and merge x into z. There is no duplicate since it would give x an eligible price two, and no dyadic since one using the merger would have to supply a power between x and z avoiding v. Thus the result G is a genuine simple dyadic-free graph of strict order. It has two possible deficient sites, the two different neighbors a,b of v, and both must be bivalent there by strict comparison. Neither is the merger, say r. In particular the two-edge prefix costs here have not been assigned at abstract terminals of degree one.

The unique power p at v cannot be two. Both its initial edges are available, and two two-step approaches with different first edges would give a square in the successful fold. It cannot be one since there is no incident terminal edge. Neither a nor b can be adjacent to r. Indeed before merging, such an adjacency would give the excluded two-step power v to x or a two-step power from v to z avoiding x.

Consequently from either a or b to r in G there is a passage of power price Q. Use a common neighbor or identify these two nonadjacent vertices, preserving at most the other low site. A dyadic would have to use the merger and open as asserted. The corresponding path in the original alternative, with the first edge at v restored, costs \(Q+1\). It either reaches x off z and is an ordinary through price, or reaches z off x and is an actual arm price at v. In the former case the passage between the ordinary poles uses no decoration since one could only leave the decoration at its own base or at z.

There is no conclusion that Q equals the dyadic P of §3. A power-price inference for one of these two supplementary lists should not assume that equality.

[Finite controls](expander_ap_poles_check.py) and [receipt](expander_ap_poles_check.txt) test pair orientations and price coincidences, recursive size excess, and unrolling after one missing pole incidence.
