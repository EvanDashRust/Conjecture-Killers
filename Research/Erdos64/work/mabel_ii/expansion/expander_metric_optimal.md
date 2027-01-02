# Two-thirds up to a logarithm using only ambient bisection

2 January 2027 UTC. We use [the count of interrupted steps](expander_channel_forest.md) with [the two link prices](metric_sparse_power.md). The additional centers are paid at the short scale. Moving the central start up to a known departure also removes one factor of the metric cost in the cubic budget. Only a linear number of groups in the bin count needs the more expensive end treatment. This gives the power of m in [the alternating-fan example](expander_ladder_obstruction.md) without assuming bounded vertex degrees.

## 1. Result

Use the three physical cases of [the bisection shortening theorem](metric_price_power.md#1-statement) on an m-edge path P in a simple graph X. Every site of any X geodesic must have X distance at most \(T\ge1\) to every path with the same ends. For the return cases use the prescribed closing edge or a true return through the connected exterior at price at most T. Then one can use
\[
                 \boxed{\quad G=C\,m^{2/3}T^{2/3}\ln^{1/3}(2m)\quad}         \tag{1}
\]
for an absolute C.

* In the ordinary case, unless the original price exceeds the distance of its poles by at most G, there is a shorter simple path between them omitting at most G old undirected edges.
* With the return and \(m>G\) such a shorter path always exists in the same test, respecting the closing-edge exclusion or proper internal passage rule.

The same transfer gives the corresponding bound on any consecutive price gap with upper price m. A closing edge may be added back at unit cost. The [proper-cut projection](shared_power_cut.md#2-proper-passages-with-chosen-endpoint-colors) can use (1) under its own metric and closure hypotheses. In an ordinary minimum at polynomial prices the [metric estimate](metric_damage.md#4-application-to-damage) supplies subpower T on its inputs, giving exponent \(2/3+o(1)\). In (1) alone the fan example prevents a fixed smaller exponent even if arbitrary fixed powers of T and the logarithm are allowed. No optimality is claimed for low damage.

## 2. Scales and centers

Use [the denial at edge loss g](metric_price_power.md#2-the-initial-domain), with \(g\le m\), and set
\[
          r=\lceil100(T+1)\rceil,\quad k=1+\lceil m/g\rceil,\quad
          H=\lceil10^5\log_2(2k)\rceil .
\]
In an unbounded violation of (1) we have
\[
                g/(m^{2/3}T^{2/3}\ln^{1/3}(2m))\longrightarrow\infty,
                \qquad k^3 r^2 H=o(m).                       \tag{2}
\]
In particular \(rH=o(g)\) and \(mT/g=o(g)\). Use the same interval I and inner span \([a,c]\) as in the denial proof, based only on the short links through r. Every position farther than \(50r\) from the ends of I is within r of a short link tip with its two ends inside I. Each short link strictly inside \([a,c]\) has a robust crossing of price through r. A short link from more than \(20r\) inside \([a,c]\) cannot have an end outside I.

Divide I into coarse bins of \(\lfloor g/200\rfloor\) consecutive sites and one possible shorter final bin. The number \(b'\) is \(O(k)\), with \(H\ge20\log_2(2b'H)\). Use exactly [the two kinds of centers and the rectangles there](expander_channel_forest.md#2-the-ordered-rectangles-built-before-the-additional-centers) with a,c included initially. A center neighborhood means distance at most \(1000r\) from **any** center. There are \(O(k)\) original rectangles and \(O(k^2)\) centers altogether, using just the four representatives per thin pair. In particular the following two rules hold.

1. At a position outside center neighborhoods all second-list links on thick pairs with opposite tip outside the neighborhoods go to **one** possible destination bin. This follows from the initial witness ranges prior to the additional cuts.
2. From such a position with a second-list link on a thin pair there is an ordinary approach to a center neighborhood at cost through \(4r\), otherwise off P. This also holds for a link into the neighborhood itself.

Use the anchors, full steps and tails of the original rectangles, with \(R=10^9r\). Put
\[
       J=kH,\quad U=\lceil\sqrt{mqR/J}\rceil,\quad
               q=\lceil10^5r\rceil,\quad Q_0=q+10,\quad b_0=10^4r .
\]
By (2), \(R=o(U)\), and
\[
  k^2 r + q(J+m/U)R + J U
        =O(k^2r+\sqrt{mJr^2})=o(g).                         \tag{3}
\]
For the first term use \(g\gtrsim m/k\) and \(k^3 r=o(m)\), and for the square root use (2).

## 3. Peeling only where necessary

The [coarse interruption bound](expander_channel_forest.md#7-refinement-only-for-the-girth-test) gives \(O(kH)=O(J)\) covering runs with \(O(kH^2)\) full steps in total. Peel their union and all tails. The extra \(O(kH^2)\) individual steps are absorbed by \(O(k^2)\), since \(H=O(\log(2k))\). Inside each maximal remaining run of full steps call a step small if both projected advances are at most U. Apply [the end-group rule](metric_price_power.md#5-exposed-parts-and-the-number-of-offers) on that run alone. Use the range from the first start to the last finish of \(Q_0\) consecutive small steps as one central pair whenever the range has at least \(2Q_0\) steps. Otherwise keep no such pair. Peel all steps outside the central pairs.

There are \(O(J)\) runs and thus \(O(J)\) central pairs. The number of peeled steps, including tails, is \(O(k^2+q(J+m/U))\). Indeed each former end group costs \(O(q)\), and every other string of peeled small steps has length \(O(q)\) and is bounded by a run endpoint or a nonsmall step. Such nonsmall steps cost at least U each in total disjoint projection lengths. Call these pairs preliminary. Their two projections contain no initial or additional centers, and everywhere on them the additional centers are at distance above \(2000r\).

After the additional peeling in §4 take hub intervals by [the same hub rule](metric_sparse_power.md#2-the-smaller-steps). Include \(1200r\)-neighborhoods of centers, all projection ends of rectangles, peeled portions and central pairs, and the first \(R+10r\) steps of each peeled projection (or all of a shorter one), in its original oriented order. Include the domain ends. Thicken by \(b_0\), clip to I and close gaps shorter than \(10b_0\). Their total length is at most
\[
                 O\big(k^2r+q(J+m/U)R\big)=o(g).
\]
The count of intervals before thickening has the analogous bound with \(r,R\) removed, so the gap closing and integral endpoint rounding fit as well. In particular the ends of I lie in different hubs. Each central projection still supplies one whole segment, trimmed by at most \(b_0+1200r\) per end. This uses the absence of interior designations, the outward location of peeled pieces and the at least \(8R\) length left on each central projection after the next step. Every other remaining segment is between the projection ranges or on a peeled projection outside its absorbed initial portion.

## 4. Departures with the new grouping

Once all final central ranges and hubs have been chosen, at a noncentral segment end take a departure between \(2b_0\) and \(3b_0\) positions inward by short-link coverage. If possible use an approach to a center neighborhood at cost through \(4r\). Otherwise the covering link is on a thick pair and both tips are outside the center neighborhoods. This is a short record of one of the original rectangles. Its recorded source is within \(2r\) of the departure and is therefore in a peeled projection, strictly inside and more than R from the oriented beginning of that step. The record's other coordinate is within R of its opposite initial anchor by the earliest-next-anchor rule, also on a tail. Hence the true landing is in a hub. No paired record is possible outside projection ranges at this clearance.

Before forming the hubs, on each preliminary central end group of \(Q_0\) short steps use [the projection argument](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run) on the q steps starting with the fourth, reading inward. This supplies an ordinary departure on one side X to a center neighborhood at price through \(4r\). To check the transfer, the middle anchor has a robust crossing since its actual tips are far enough inside \([a,c]\) by the initial centers. In the chosen subrun away from that crossing, a walk through r moves at most \(3r\) ranks before leaving the two rail bins, by same-rail displacement and inversion with intervening anchors. If it leaves from the testing interior, its last rail hit is in the required departure range, more than \(100r\) from the indicated end anchors. This hit is more than \(1000r\) from initial centers by the common center chambers and is also clear of the additional centers by the interruption rule. The leaving leg is a short link since its start is farther than r from the bin ends. The destination is in I, and must either yield the required ordinary approach by rule 2 or contradict uniqueness in rule 1. Thus if there is no such departure, no such exit exists. The geodesic projection to the test rail and to the return using the actual crossing then gives the same contradiction as in the cited proof. The proof concerns the original ordered anchors, with a subrun wholly in the uninterrupted end group.

Now start the final central pair near this known departure. In the inward order write the recorded X coordinates of the end group as \(X_0,\ldots,X_{Q_0}\), using distances from its near end. The obtained actual departure at x lies in \([X_j,X_{j+1})\) for some \(j\ge4,\ j+3\le Q_0\), by its subrun margins. Use anchor \(j-3\) as the new beginning on **both** coordinates. Peel the preceding full steps as ordinary steps. Do this independently at the two ends. The number of extra steps is \(O(qJ)\), already allowed in (3). The initial end groups were disjoint in steps. More than four full steps remain in each of them, all small. The actual departure x is at distance at most \(4U\) from the adjusted beginning and has room for at least two further full steps before the old group boundary.

On the other side Y take one covered position more than \(100r\) inside the second step **from this adjusted beginning**, between anchors \(j-2,j-1\). Use any ordinary approach through \(4r\) to a center neighborhood if one exists. Otherwise use the actual short rung supplied by coverage as a mixed link. Its opposite recorded tip is in the second step on X, hence its actual X position precedes the ordinary departure by at least \(R-4r\). This uses monotonicity of the recorded coordinates, not an assumption about a ratio between the two step lengths. The two ends of each central projection use disjoint portions of at most \(4U+2r\) each.

No two proposed mixed links have meeting open parts. Indeed all tips of different such links have separation above \(10r\) since they are in distinct second steps with full steps between their neighborhoods or inside disjoint projections. A meeting would allow the Y start of one to reach both tips of the other at costs through \(2r\). Both contacts are then in the second list. Both must be on thick pairs by rule 2, since Y has no \(4r\) ordinary offer to a center neighborhood. All endpoints are outside center neighborhoods; the two different target bins contradict rule 1. This is the [doubled-threshold test](metric_sparse_power.md#3-no-two-of-these-mixed-rungs-meet) using thickness in place of single representation.

## 5. The actual loss

Use the [ordinary forest and mixed-end realization](metric_price_power.md#6-conflicts-and-real-landings). Convert a mixed link meeting any ordinary option internally into an ordinary Y departure of cost at most \(5r\) via that option. This leaves the X departure ordinary. The remaining mixed links are private and avoid every ordinary option. A shortest-path forest on the ordinary interiors and their target sites, omitting first edges from the departure sites, makes the actual approaches to different sites disjoint while retaining the bound \(5r\). Assign target hubs now. No ordinary approach can reach its own hub: its span would exceed \(5r\) but be below g by (3), a direct shortening. A remaining mixed Y end receives the X hub as alternative, different by the rung span.

Apply the endpoint parity lemma and use the physical mixed rule, with a nonidentity assignment. The cases where Y changes alone or together with X retain the same positive savings by the preceding margins; in particular the star offset exceeds the mixed offset on X by more than both new prices together. Join ordinary approaches at actual hubs, trimming two with a common forest target to their first meeting. No hub is visited twice. Restore the old flanks outside I to get a genuine simple path with the required ends. On every change the lost segment length exceeds the added prices, and an old hub interval is used at most once, so the path is strictly shorter.

Beyond the hub intervals the old edges omitted cost at most
\[
        O\big((k^2+q(J+m/U))b_0+JU\big)=o(g)
\]
by (3). In this count **all** ordinary noncentral segments can be paid for, even when their count exceeds the number of central pairs. The longer end changes are used only on central pairs. We have contradicted the choice of g, proving (1).

The [new finite controls](expander_channel_check.py) test the incidence-graph step and its [receipt](expander_channel_check.txt). The [previous controls](metric_channel_check.py) cover the two thresholds and the [original edge-loss checks](metric_price_power_check.py) cover the projection and joining rules. These controls do not prove the asymptotic estimates.
