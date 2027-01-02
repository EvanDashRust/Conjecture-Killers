# A common signed test on every proper return after one cut

2 January 2027 UTC. The [arbitrary path charge](radial_ap_path.md) permits damage at the scale of the entire compact protector. We choose its sites **before** fixing any passage through a witness. This makes it possible to alter even a highly obstructed rail interval while retaining all the changes on the altered interval. A further selection gives a signed test between any two rail sites across a family of paths. The number of pairs is not charged.

## 1. Statement

Use the second outcome of [the rigid test](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs) with its numerical comparisons and price guards. Let D be the working price scale, polynomial in n in the usual sense, k the subpower width threshold, and g the fixed prohibited step. Decrease D by a fixed factor if needed to license genuine paths in the physical opening F through \(D/4\) with the given actual last-incidence convention. In particular changes fixing the last edge at a colored pole preserve its color. T is the simple 3-connected skeleton with marker e. Work on pairwise vertex-disjoint bare rails in \(T-e\), missing both ends of e, with at most \(q n^{o(1)}\) rails of at most \(D/8\) edges each. Here \(1\le q\le n\). Let A be their set of sites.

For any fixed \(\nu>0\) and integer \(1\le t=n^{o(1)}\), in particular **\(t=10\)**, there is a set Z of at most
\[
                               qD^{1-\delta}                    \tag{1}
\]
**actual logical vertices**, including both marker ends, for some fixed \(\delta>0\), with the following property. At any two different sites \(x,y\in A-Z\) let S be the prices of all simple x,y paths in F of length through \(D^{1-\nu}\), missing Z, and with no A site internally. Then
\[
                              t(S-S)\cap[1,g]=\varnothing.       \tag{2}
\]

There is a simultaneous local version. For two sites x,y in one uncut subpath of an original rail \(P-Z\), (2) holds even for **all** paths in F at that cap missing Z and missing \(P-P[x,y]\). They may visit arbitrary other rails, use the old interval in a different order, or leave P several times. In particular when the uncut interval itself fits under the cap it belongs to this test. Here uncut means that the whole old interval avoids Z. In contrast, the proper-return assertion permits the old interval to use any number of Z sites, and also permits different rails.

The bounds are uniform in q. Neither the physical graph nor a surviving part is asserted to be 3-connected after deletion. A different price pair is tested separately at each x,y.

## 2. Protecting the ends before choosing windows

Choose four fixed roots in T including the ends of e. For each rail P choose a support protecting its two ends and the four roots, including e. By [the small-list protection](radial_ap_rigid.md#2-first-force-the-diameter) this costs at most \(D^{1-\eta}\) for a fixed \(\eta>0\) at minima, decreasing \(\eta\) for bounded constants. The surviving indicated sites stay connected in that support after any two vertex losses. The union of two chosen supports has the same protection for all their indicated sites, since at least two roots survive. These are **constraints for the subsequent choices**. Put all their logical vertices in Z. The support is not priced as one large union over all rails in any single terminal test.

We give the transfer explicitly. Write
\[
             F_0=\lceil20t\log_2(2+tD)\rceil,\qquad
             K=10\lceil k F_0+1\rceil .
\]
Suppose P' is a simple path between the two protected ends of a rail, or between a protected end of one rail and one of a different rail. It misses both marker ends. Choose one real realization of P' of price at most \(D/8+o(D)\).

On P' suppose there are K vertex-disjoint nonempty windows, each with at most \(2t\) alternative physical passages including the baseline choice, all through \(D^{1-\nu}\), giving failure of (2). Require their supports, including the baseline windows, to be disjoint, to miss the rest of P' except at their own ends, and to avoid all logical vertices of the one or two chosen protecting supports. This is impossible.

Indeed take the union of the relevant protection with P', retaining the realized P' in preference to any duplicate links. It preserves both path ends and the marker ends after two losses. Reduce to a simple 3-connected torso as in [the preserved-path proof](radial_ap_path.md#2-lifting-a-fixed-part-of-the-path). The projected P' is a simple path. At a suppressed side it had at most one passage and one retains that passage as the edge whenever needed, even over a parallel substitute. It cannot displace the marker since it misses the marker ends. Weight the projection by giving one edge per original window a unit, summed onto its representative. The ten-cycle cover gives a cycle with at least two fifths of the weight. Open at the marker if present, or approach from the two marker ends disjointly and retain the better side of the cycle. Lifting gives a simple terminal route in \(T-e\) carrying at least \(K/5\) designated edges.

Use actual minima off the portions of P', keeping its chosen routes where used. A simple physical path between T sites projects to a logical path, with passages through different link interiors separated by their actual poles. Thus avoidance of the **logical sites** of a protecting support prevents every hit on its true link interiors. It also suffices for later witnesses to avoid the logical sites on each earlier witness. A retained designated edge therefore entails traversal of its entire window, in one orientation. No other part of the terminal lift can meet its alternatives. This conclusion would not follow by protecting the path ends afresh after choosing the alternatives.

We can install choices at all retained windows on the **one** terminal route. The terms outside those windows cost at most \(D/8+o(D)\) by the path and protection bounds. The added cost is bounded by \(K D^{1-\nu}=o(D)\). No terminal incidence changes, since the windows avoid both poles. At least \(k F_0\) failures are now simultaneously available. This contradicts [the true signed accumulation bound](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route).

## 3. A first list of intervals to cut

Process the original rails separately, growing Z globally. On P orient the rail and consider all closed intervals \([x,y]\) with \(x<y\) for which the price set in the local version fails (2) **without** requiring the old interval to avoid the current Z. Thus a witness uses at most \(2t\) paths through the cap, entirely avoiding Z, with no visit to P outside this interval. In particular neither endpoint is in Z. Their alternatives can freely intersect one another.

Choose a qualifying interval with **earliest right end**. Put all T sites of its witness into Z and remember its right end as a cut site on this rail. Next consider only intervals strictly beyond this right end in rail order. Repeat until none qualify.

At most \(K-1\) choices are possible on this one rail. Otherwise use the first K closed disjoint intervals and replace each by one of its choices. The baseline P' is simple since all the supports are disjoint, even if some of the previous intervals had been crossed off the rail by the original compact support. One can follow P over each untouched gap, at cost at most \(D/8\) in all. Now apply §2 to P' and the K new windows. Earlier contacts of the protector inside a **discarded** part of the old P are immaterial.

Every surviving failed interval would have qualified at each earlier test including it in the search, since Z only grows. If it misses all the remembered right ends, its two ends must first be to the right of the first one by earliest choice, then to the right of the second one, and so on. This contradicts stopping. This proves the local part and in fact allows arbitrary old Z sites strictly between x and y unless they are remembered cut sites. The witnesses themselves must miss Z.

Cut the original rails only at the remembered sites, omitting those sites. Divide the resulting paths further so that each has at most \(\lfloor D/(100K)\rfloor\) edges, using disjoint consecutive groups of vertices. There are still \(q n^{o(1)}\) paths, called pieces. Protect their endpoints and the fixed roots anew as in §2 and put the added support vertices in Z. A singleton piece can simply be put in Z. The conclusion of §3 remains true under enlargement of Z. Connectors used in P' may go along surviving or earlier blocked portions of pieces. The **witnesses**, including their endpoints, still must avoid the full Z.

## 4. Different pieces

Consider all failures of (2) for prices of paths between different pieces, now requiring the open part of each witness path to miss **all** the original A. Select one witness at a time, putting all its logical sites in Z before choosing the next. We claim at most \(q n^{o(1)}\) selections occur. Their supports are disjoint and their endpoints are distinct. Use \(K_1\) the smallest even integer at least K.

If a pair of pieces has at least \(K_1^2\) selections, order the two lists of tips and take \(K_1\) selections monotone in both orders, allowing either order on the second. Take one realization per selection and traverse alternately, beginning on the first piece, ending back there. Connect successive arrivals to departures along the respective pieces. These connections are disjoint, and extend to the two ends of the first piece by its two unused tails.

The price is at most \(2D/(100K)+K_1D^{1-\nu}\). The alternatives miss the entire rest of this path. Section 2, applied to K of the new passages with the protection of the first piece, is a contradiction.

Otherwise the simple incidence graph on the pieces has fewer than K times its number of vertices in edges. If not, prune degrees below K and take a simple path of K edges. At every step use one corresponding selected witness and its alternatives, joining adjacent tips on the intervening piece and extending through the first and last piece to a chosen protected endpoint of each. The result has at most
\[
                        (K+1)D/(100K)+K D^{1-\nu}
\]
edges at its chosen physical realization. Each visited piece is different. All alternative supports miss A internally and are mutually disjoint, so the new route and all the windows satisfy §2 with the supports of just the first and last pieces. This is again impossible. Multiplying the edge and multiplicity bounds proves the claim.

The final Z has cost at most
\[
              q n^{o(1)}\big(1+D^{1-\eta}+D^{1-\nu}\big),
\]
fitting (1) at any fixed \(0<\delta<\min(1,\eta,\nu)\). A remaining pair on the same piece has (2) by §3, and one on different pieces by §4. Approaches through a deleted label are not included. The paths in the proofs are genuine individual options on a path, with each substitution made once. The result is a signed price restriction, not a requirement that an arbitrary collection of such paths can itself be used simultaneously.

[Finite checks](expander_ap_free_check.py) and [receipt](expander_ap_free_check.txt) test whole-gap coverage on the graph atlas, two orderings at switches, interval selection with growing losses, and changes that remove original protected sites.
