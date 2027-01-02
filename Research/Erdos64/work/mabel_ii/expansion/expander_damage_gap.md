# Power gaps for every power-saving fraction of actual damage

2 January 2027 UTC. The [packing of bisection obstructions](expander_damage_packing.md) lets the short-link proof use a subpower radius at all actual degree losses. A missing coverage point or a failed projection of an ordered list gives a bad geodesic center **near the place being tested**. This matters for charging all the exceptions together.

## 1. Finite price statement

Let X be finite simple and connected. Use \(L\ge1,\ F\ge0\), an absolute coefficient allowed in the following two conditions, and the notion of being bad at L from [the packing assertion](expander_damage_packing.md#1-finite-assertion).

1. Every geodesic has each site within \(O(L+F)\) of every path between its ends.
2. Every family of sites bad at L with pairwise X distances above \(4L\) has size \(O(1+F/L)\).

Take a genuine m-edge path P in [the two-thirds setting](expander_metric_optimal.md#1-result). The ordinary case uses both conditions, with s the true X-distance between the prescribed ends. In the return case keep the prescribed closing edge or use a full induced opening with exactly two exterior neighbors and a genuine bypass outside it. The latter bypass can have **any** length. Put
\[
                \boxed{\quad
    G=C\left(m^{2/3} L^{2/3}\ln^{1/3}(2m)+\sqrt{m L F}\right).
                         \quad}                                  \tag{1}
\]
If \(m-s>G\) in the ordinary test, or \(m>G\) in the return test, there is a shorter allowed path omitting at most G undirected edges of P. Consequently consecutive attained prices with upper price m differ by at most G. One may restore the fixed edge, allowing its unit cost. Use zero below the first price only in the return test.

In the physical application with original low count z and the stated inputs at \(n\le2N\), take \(F=O(1+z)\), \(L=\lceil n^c\rceil\) for any fixed \(c>0\), or \(L=\lceil\exp(C'\ln^{3/4}(3n))\rceil\) at the quantitative inputs. This follows from [metric damage](metric_damage.md#4-application-to-damage) and [the packing version](expander_damage_packing.md#6-physical-scale).

## 2. The first short link

Write r from here on for the short link cutoff \(100(L+1)\) rounded up, with L an integer. It is not the smaller price-test radius in the packing proof. As in the [ordinary denial](metric_price_power.md#2-the-initial-domain), take an integer \(g\le m\) with no permitted shortening omitting fewer than g edges. In the ordinary test require \(m-s\ge g\). Suppose the ratio of g to the expression in parentheses in (1) tends to infinity. In particular
\[
          L+F=o(g),\qquad m(L+F)=o(g^2).
\]
A short link is an allowed P ear through price r strictly cheaper than its P span. All spans of shortening ears are at least g. A closed span of an available shortening link comes with an actual return along that link.

Suppose first there is no short link anywhere. In the ordinary case take \(T_*=O(L+F)\), \(T_*\ge1\), an integer bisection bound from hypothesis 1. There is a shortening link of cost at most \(2T_*+1\). Indeed in its absence project each successive point of a shortest path of length s onto P within \(T_*\), using the exact endpoints. The projections move at most \(2T_*+1\) by splitting the short connections at P visits. The argument on consecutive intervals of length at most \(g/8\) in [the initial domain proof](metric_price_power.md#2-the-initial-domain) gives \(m-s=O(T_*(1+m/g))=o(g)\). For clarity, if on such an interval the displacement of a projection from its initial one first reaches \(g/3\), the shortest approaches to P and the interval up to this crossing give a walk of cost below \(g/4\) all of whose P sites are within a range of length less than g. Every leg pays its displacement, impossible. The same displacement check on each entire interval now proves the bound.

Use this possibly longer link in the ordinary case. In the return case use the original full return and all of P. Work on the enclosed P interval, of length at least g, after trimming \(10r\) at either end. At any remaining position x take the P subarc with \(2L\) steps on either side. This is an X geodesic, since before any first shortcut every short walk pays the P displacements between consecutive visits. No prohibited edge or step outside the working open set could be taken before reaching a P end. The same argument puts x at distance at least L from the complementary flanks of the enclosed interval.

Connect those flanks by the indicated return. For a return exterior to the whole P test, no X walk through L from x can even enter it before reaching an original end. For an ordinary link of price at most \(2T_*+1\), only \(O(L+T_*)\) positions can be within L of that link. Divide it into portions of length at most L. Two such x reaching one portion are joined by a walk of price at most \(3L<r\), so differ by at most \(3L\) in position. This last use needs absence of short links on **all** of P. Every other remaining x is bad at L. A sublist spaced above \(4L\) on P is also spaced above \(4L\) in X by the no-link property. Thus hypothesis 2 leaves at most \(O(L+F)\) such positions, impossible. There must be a short link.

## 3. Missing coverage

Use the same domain I and inner span \([a,c]\) from [the initial selection](metric_price_power.md#2-the-initial-domain). When every short link has a robust crossing, take one component of the union of short link spans also in the return case. This retains \(|I|\ge g\) and ensures that each site well inside lies in a short-link span. When a shortest uncrossed span is selected the inner span itself has that property. As before a short link leaving from more than \(20r\) inside the inner span has its other tip in I.

Consider every site x farther than \(50r\) inside I with no tip of an in-domain short link within r in P coordinates. The first-shortening check from x now applies locally to walks through r, since every prior visit stays close enough that any first shortening leg would be an in-domain link. The \(4L\)-step arc centered at x is again a geodesic. Close its remaining flanks by a short link enclosing x. Both tips are farther than r from x along P. If x were within less than L of a flank, the displacement test fails. For a close point on the link continue along it to a nearer tip at total cost \(L+r/2<r\), also impossible. Thus x is bad at L.

Take a maximal list of these missing sites spaced above \(4L\) along P. The same local test ensures that their X distances are above \(4L\). Hence they cost \(O(1+F/L)\) sites by hypothesis 2, and their \(4L\)-margins cover every missing position. Keep them as extra centers. In particular short-link coverage is available at every place outside the old end margins and farther than r from these centers. Their number need not be bounded by the bin count.

## 4. Missing projections

Use the [two-threshold construction on the coarse bins](expander_metric_optimal.md#2-scales-and-centers), with \(k=1+\lceil m/g\rceil\), \(H=\lceil10^5\log_2(2k)\rceil\), \(R=10^9r,\ q=\lceil10^5r\rceil,\ Q_0=q+10\). Build the rectangles and account for the original interruptions **before** adding the extra centers of §3. In addition, peel all full steps within \(2000r\) on either projection of such an extra center. A center affects only a bounded number of full steps this way: their projection interiors are disjoint and each full projection has length at least R. Make its \(1000r\)-neighborhood a center neighborhood just as for the other centers.

Consider q consecutive unpeeled steps. Test for a departure otherwise off P of price through \(4r\) to any center neighborhood, from one of the two projections between the second and penultimate anchors with the \(100r\) margins of [the projection test](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run). If the test fails we find a site bad at L as follows.

Use the robust crossing of the middle anchor and the subrun of \(\lfloor q/4\rfloor\) steps on the side chosen in that proof. Choose the matched first-rail tips near the quarter and three-quarter subrun ranks. There are two real paths between them: the first rail portion and the return using the two bounding links if needed, the P flanks and the robust crossing. Erase loops before using the latter. As in [the two-thirds proof](expander_metric_optimal.md#4-departures-with-the-new-grouping), a walk through r from a first-rail site on that quarter-to-three-quarter portion cannot leave the two rail bins at any P visit and can move at most \(3r\) ranks. A first exit would give one of the required ordinary departures. In particular the two-threshold test uses only the unaltered destination ranges. Its alternative of reaching an extra center is now also an allowed departure.

On a geodesic between the selected tips there is a first point u at distance at least L from one of the two indicated paths. Otherwise consecutive projections to the first rail move at most \(3(2L+1)\) ranks; one reaches near the middle rank, and from that projection one can reach a listed P visit of the return for \(2L+r/2<r\) by continuing to a nearer tip when necessary. But those visits are exterior or outside the open quarter-to-three-quarter ranks. This contradicts the walk bound. The first such u is bad at L and is within L of a site w on the first rail portion by using its predecessor on the geodesic.

Over any collection of failures with disjoint step ranges these u sites are mutually at distance above \(4L\) in X. Indeed a closer pair joins the corresponding w sites at cost at most \(6L<r\). Apply the walk bound for the first subrun. The other w would be in one of those same bins and deep inside that same subrun in rank. Its coordinate would thus be interior to one of the two group projections by the \(2r\) anchor errors and full advances of at least R. But w for the second group is strictly inside its own projection. The group projection interiors are disjoint even across rectangles.

Take a maximal family of failures with disjoint step ranges. By hypothesis 2 its size is \(O(1+F/L)\). Peel these ranges with q more steps either side within their lists. Every remaining run now has the required ordinary departure in **every** q consecutive steps. In total §§3–4 have used \(O(1+F/L)\) extra breaks or centers and \(O(q(1+F/L))\) additional peeled steps.

## 5. Closing the estimate

Use
\[
                    J=kH+1+F/L,\qquad U=\lceil\sqrt{mqR/J}\rceil .
\]
Then \(k^3 H r^2=o(m)\), \(Jr^2=o(m)\) and
\[
        k^2r+q(J+m/U)R+JU
            =O(k^2r+\sqrt{m k H r^2}+\sqrt{m L F})=o(g).
\]
The first two follow from the denying scale and \(g\le m\). For the square root in k use \(k\asymp m/g\). In particular \(R=o(U)\). The original subinterval cuts in [the grouped interruption proof](expander_channel_forest.md#7-refinement-only-for-the-girth-test) cost \(O(kH)\) runs and \(O(kH^2)=O(k^2)\) full steps. Together with the added costs, this leaves \(O(J)\) runs before the small-step grouping.

Apply [the adjusted ends and physical assignment](expander_metric_optimal.md#3-peeling-only-where-necessary) with this J. The \(O(J)\) preliminary central pairs have ordinary departures by §4. Position their actual ends within four small steps of those departures. Noncentral departures still have coverage since the extra centers carry the same \(1200r\) hub neighborhoods before thickening. For a mixed proposal its Y start also has coverage, by the clearance from the extra centers and all other centers. The doubled-threshold conflict argument remains valid with additional ordinary landing options. Conversions and the forest therefore yield the same actual simple path, with strictly positive saving at loss of \(o(g)\) old edges by the displayed bound. This proves (1).

## 6. Arbitrary exterior cuts

The two finite conditions transfer to [the graph with two compressed color names](shared_power_cut.md#2-proper-passages-with-chosen-endpoint-colors) when the labels of each color are connected off the given open set, allowing the two exterior components to coincide. For condition 1 use the projection lemma there. For condition 2 in the compressed graph use badness at \(L'=4L\). From any packing separated above \(4L'\) discard centers within \(2L\) of a terminal name, at most two. The remaining centers are actual open sites. Their distances in X are at least their compressed distances. Take the \(4L\)-step geodesic arc about each such center in the compressed graph, \(2L\) steps each way. It stays in the open set and is a genuine X geodesic by the nonexpanding projection. To avoid equality at a terminal in this step we discarded distances **at most** \(2L\). The other flanks and the alternate path give a walk between the arc ends avoiding the open \(2L\)-ball. Lift it through the actual exterior as in the projection lemma, at image distance at most one from this walk. After loop erasure this gives an X path at distance at least \(2L-1\ge L\) from the center. Thus condition 2 follows from the one for X.

Use the return case on that graph if the two exterior classes communicate, and the ordinary case otherwise. A lift of the shortened transverse path can keep the same two actual boundary incidences whenever their corresponding old formal edges are retained. The new path has a nonempty open part and two different actual exterior labels as required.

## 7. Consequence for sparse boundary cells

In the [fixed-port price calculation](cell_turns.md#2-the-hypotheses-on-the-physical-cells) the gap step by itself can now use **every** \(\zeta<a\) in place of \(\zeta<a/3\). With the same stated inputs it suffices to choose
\[
                 \max\{2/3,(1+\zeta/a)/2\}<\lambda<1 .
\]
Indeed on each nonbridge block use (1) with the actual \(O(n^\zeta)\) low count, taking a small fixed power in L. A block of bounded order has bounded gaps. Every upper price used is at most the whole turn maximum p, so the two contributions are bounded by a constant times \(p^{2/3}n^{c}\) and \(p^{1/2}n^{(\zeta+c)/2}\), respectively, absorbing the logarithm by a slight increase of c in the first term. Take c small at \(p\ge n^a\). The maximum gap does not increase when combining the separate block lists by independent serial addition. This improvement concerns the mesh condition only. The cardinality, fixed-change and disjointness guards must still be met for any overlap conclusion.

[The finite controls](expander_damage_check.py) test the packing step, including simultaneous feasibility, and [the channel checks](expander_channel_check.py) test the physical merging. No asymptotic conclusion is inferred from those controls.
