# Small price width forces disjoint paths to actual losses after removing a sparse boundary

2 January 2027 UTC. We sharpen [the neighborhood obstruction](expander_width_diameter.md) on a path with a genuine exterior. The new count is in **distinct sites of degree below three in the remaining graph**. Moreover the sites can be linked by separate actual paths to the surviving price path. One high label can still account for many losses.

## 1. Setting and conclusion

Let X be simple dyadic-free, of order \(n\le2N\) under strict numerical comparison, with a true m-edge path P at \(m\ge n^a\), fixed \(a>0\). Use any of these tests.

* Keep a specified closing edge between the ends and test paths avoiding it.
* Take proper paths inside a full open region U with exactly two different exterior neighbors, and a true exterior bypass disjoint from U.
* Take ordinary paths between the ends when a path of length at most r otherwise off P joining those ends is available.

In each case fix the stated return exterior to P. Let \(t\ge2\) be a proposed number of simultaneous unit changes through total price at most \(2m\) on one path of the same test. We require actual simple paths, with every price option using the same exterior of the independent changes. Put \(d=\operatorname{diam}_X(V(P))\).

Use [the bounded private network](finite_private.md#1-local-lemma) at one change and the [global short-rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), with the separate [unweighted route](restart_unweighted.md) if desired. There is a constant \(c_0>0\) such that the following holds. Choose \(s\) at least a sufficiently small fixed positive power of n, or use the [uniform global-log rank estimate](restart_rate.md#6-the-single-test-scale) at and above its stated scale. Write \(r=\lceil Cs\ln(2n)\rceil\) with sufficiently large C. Require
\[
                            t^3 d\,r^2=o(m).
\]
If there is no such path with t changes, there is a set Y of
\[
                           h=O(t^3 d\,r^2)=o(m)
\]
actual sites such that \(H=X-Y\) has \(z_H\ge c_0 m\) sites below degree three. In fact either
\[
                           z_H\gtrsim ms/\ln^2(2n)                \tag{1}
\]
or at least \(c_0m\) **vertex-disjoint paths in H** join distinct sites of \(P-Y\) to distinct sites below degree three in H. A zero-length path is allowed. For a fixed-power s one can replace the two logarithms in (1) by one under the fixed-Q rank estimate.

In particular for a host with \(z_X=o(m)\), the paid vertices can be required to be **newly** low, dropping \(o(m)\) requests. Each has an actual incidence into Y. More generally take any already designated \(o(m)\)-site transversal of all short physical active ears defined just below. The same conclusions follow with that set as Y. This form needs only \(tr^2=o(m)\), and will first use the larger ear price \(4r^2\). In the third test include the interior of the chosen short auxiliary return in the deletion.

## 2. Physical choices before making a deletion

Use ordinary P ears of price and open support order at most \(4r^2\), each offering two prices one apart at the same different P tips, avoiding all of P internally and using no P edge. Both paths lie in the actual working region, and their union is counted in the open support off P. It suffices to hit all such ears allowed in the original graph. We ask only for the pair of paths. Their ability to vary does not have to result from a two-contact network with full stars in X.

By the hypothesis on t, a maximal packing of these active ears with disjoint closed supports including tips has size \(O(t^3 d)\) when \(t r^2=o(m)\). Indeed [the physical rank proof](expander_width_diameter.md#3-rank-in-the-original-x) needs only their private open options and the ability to substitute at most \(2t+1\) of them. A disjoint list of at least \(4t^2\) gives a strictly nested sublist of size at least the original size divided by \(4t^2\), by interval stabbing and the longest-increasing-subsequence ranks. A shortest X walk from an end of P to their common interior hit can gain at most \(2t+2\) ranks per step by [the even zigzag](radial_nested_volume.md#1-rank-on-any-nested-matching), counting also any touches on unused options against its length. At a proper opening a nonworking portion of this walk between P sites can only join the two ends, of equal rank.

Take Y meeting every such ear on its closed support. In the constructed version take the union over the maximal packing, adding the interior of the short auxiliary return in the ordinary case.

Also choose a maximal list of local unit changes already available **directly on P**, each replacing a nonempty P portion between two different ends, of length at most \(D_1\), by one of two options on a total support of at most \(D_1\) sites off that portion, including any old sites of that portion needed. Use a fixed \(D_1\) large enough for the whole private network at one unit. Each option has to miss the rest of P except at the indicated ends. Require disjoint closed supports including tips across the list and work with actual permitted edges. There are fewer than t since the summed extra price would be \(O(t)\). Put their full supports and the \(2D_1\)-collars on P of their used P sites in a set D, of size \(O(t)\). No bounded private network of the lemma having its **open part** off D and the original poles can meet P on an open site and supply another immediate change. Otherwise both new contacts are on P since P traverses that network, and within \(D_1\) of that open P hit. Thus the contacts also miss all previously used closed supports by the collars. Its whole open part is disjoint from the old supports, violating maximality.

## 3. Keep the actual cycle but only the surviving stars

Take H with the edges and vertices of P and its return restored and no other restoration. Use the actual nonbridge block B containing that cycle. At most \(z_H+h\) sites were low before the block restriction, and
\[
                           z_B\le 2(z_H+h)+O(1)
\]
by the [single-block charge](radial_terminal_tree.md#2-one-actual-block). A new low joint has a private hanging component with a low site or of order at least \(N-1\). A bounded number of such large parts is allowed.

Keep as the working graph just the B sites of the original open test with its poles and actual incident edges, with the marker excluded. For an ordinary test use B with the auxiliary return interior removed and the return edge unavailable if it had length one. In this last convention the return interiors have degree two in B since they were included in Y. Every internal working site has all its **B** incidences in the working graph. Every permitted ear in this smaller test misses Y. Indeed the only Y sites with working edges are on P and they have only their P incidences there. No other edge can start or end an ear at them. In a two-contact test the exterior of the original opening cannot be visited internally. Hence there is no short active ear in this smaller test, by the original transversal. This applies even if an underlying private body in B would lack a true X star. Its actual paths are all that is needed.

Assume (1) does not hold even with arbitrarily small fixed coefficients, so \(z_H=o(ms/\ln^2(2n))\) along the contrary sequence. Then
\[
                             \tau_s(B)=o(m).
\]
Use [the fixed global hierarchy](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) at a large fixed Q when \(s\ge n^b\) for a fixed \(b>0\), or [the global threshold calculation](restart_rate.md#6-the-single-test-scale) above its quantitative scale, with its improved logarithm on [the forward-spacing inputs](expander_forward_spacing.md#5-a-quantitative-consequence). In the latter bound the low coefficient is \(O(\ln^2(2n)/s)\) and the remaining term is \(O(1)\). The thresholds may be taken in terms of n since \(|B|\le n\), \(|B|\ge m\), and \(s<m\). The fixed-Q bound actually uses only one logarithm on the low term.

## 4. A linear cut to the low sites

Use all paths in the working part of B from internal P sites off Y to sites low in B, with at most r edges and no P visits after the start. Allow trivial paths. We claim every transversal has order \(\Omega(m)\). Assume otherwise and take one of order \(o(m)\). Block the true ends, the Y sites on P and all P sites in the transversal, including any eligible low starts. For every other transversal vertex reachable by such an initial approach from P, not requiring the low endpoint, use [the first common point](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut). Block its sole possible start or put the common point off P into a further set Q if there are two disjoint continuations from that point to two different P starts with total cost at most \(r(r+1)\). The choices here refer to all eligible approaches to the particular vertex within r. The two lists have total size \(o(m)\). The paths used in these tests lie in the actual working graph of B, without the closing path.

From an unblocked start, an approach within r, stopping on first reaching P again or Q, cannot reach a low site **before** stopping. Otherwise it contains a transversal site, which either forced its start to be blocked or required an earlier Q hit. It follows also that all internal B-low sites reached by these approaches up to the stop are counted among the blocked P sites or Q. An adjustable arm stopping at Q with a private open network off P and Q would yield an active P ear through \(4r^2\) by the [fan transfer](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut), contrary to §3. This test allows the two original contacts of a network to be on P or Q.

Now grow [the localized wave](shared_anchor_local.md#2-the-localized-wave) from all unblocked internal P sites, stopping at P or Q. In the growth proof the actual B-low sites in the test are only the blocked P sites and the Q sites just counted, since every new edge has a witness as above. Their number is \(o(m)\). Mark D also for the private extraction, at cost \(O(t)=o(m)\). All other charges in the wave are sublinear: the initial components cost at most one plus the number of blocked starts, and the missing short rank of B is \(o(m)\). The same growth then gives either an immediate change off D, excluded in §2, or an adjustable arm to P or Q, excluded in §§3–4. For a private extraction directly meeting P both contacts and the network indeed stay in the working test. Its open sites are connected to that meeting through unmarked ordinary sites and cannot pass a marked pole. This proves the asserted cut. In particular \(z_B\gtrsim m\).

By ordinary vertex Menger, there are \(\Omega(m)\) disjoint paths in this working graph from the allowed starts to different B-low sites, without the price restriction. Use the graph without Y, since the tested short paths never needed Y. A path ending at a P site can use that site as a trivial start if eligible; the initial exclusion of both poles costs at most two paths. If an endpoint is not low in H, its missing star in B gives a private hanging part in the restored graph. Every vertex of Y used in the restoration lies in B on the original cycle, so these parts are off Y and usable in H. Drop the bounded number of excessive parts, and continue each path inside its own part to a true H low site. Paths already ending at a genuine H low site are untouched. This proves the disjointness conclusion.

## 5. Short paths with only a logarithmic loss in their number

In the second case, at least \(\Omega(m/\ln^2(2n))\) paths to B-low sites can be required to have length at most \(2r+2\), still disjoint. We give the details because rounding an arbitrary length-bounded transversal this way is not assumed.

First restrict the family in §4 to a fixed list of size at most
\[
                               n^{O(\ln(2n))}.                   \tag{2}
\]
For each actual ordered pair of distinct edges at one site choose once a single short generator realizing this turn whenever one exists. At a mixed turn of the wave the chosen generator for those **two** edges can always be used: the first incidence is already present and the other is missing. Stop at the first required hit as in the localized wave. Do not use any other generators. Include in the list every possible resulting arm prefix from a P start to a B-low site, including the trivial paths. This list need not know the future transversal or the future stop set Q.

Indeed each edge witness is obtained from one earlier witness or an initial P edge, one of the fixed generators, and a choice of direction and stop. The choice of portion and of the retained old end, as well as the locations of the old and new edges, have at most a fixed power of n possibilities per round. A witness has at most \(O(\ln(2n))\) such predecessors along its construction, and taking all prefixes costs at most another n. This proves (2), even allowing all possible earlier hits and ignoring when they are required. Filter to actual eligible paths in the working graph of B through r. No final private option or extra fan extension is needed in this list. An encountered low site either belongs to the initial P portion, is a blocked terminal, or is reached on a prefix before the extraction.

The proof in §4 works if the assumed small transversal hits just this list. Indeed retain the common-point test against **all** eligible short ways of reaching a transversal point. It is only the implication that an ordinary low site detected by a wave witness must already have paid for a block which requires the transversal. Every such detection is on the fixed list. All fan arguments for activated arms remain unchanged.

By fractional packing duality on this list with unit vertex capacities, there is a packing of value \(b\gtrsim m/\ln^2(2n)\). Indeed a fractional transversal of weight b gives a greedy integral hitting set of size \(O(b\ln(2+\#\text{list}))\), since at each step some vertex hits at least a \(1/b\) fraction of the remaining paths. Send the fractional packing in the ordinary vertex-capacity network from the allowed P sites to low sites, in the working graph without Y. This uses total vertex cost at most \((r+1)b\). After scaling to value \(\lfloor b\rfloor\), minimum-cost flow gives the same upper bound at integral value, by [cycle rounding](ear_residual_cover.md#4-charge-a-fractional-packing-by-integral-physical-ears). The resulting paths need not be on the list. At least a fixed positive fraction have cost at most \(2r+2\) for large m, proving the claim.

Here is a useful direct extension for the **constructed** Y when X is 2-connected, \(\tau_s(X)=0\) and its original low count is \(o(m/\ln^2(2n))\). The set \(V(P)\cup Y\) is connected in X since all open supports in Y are connected to their original P tips. Take the short paths in B just proved, dropping endpoints already low in X. A retained B-low site that has lost an edge directly into Y can use that edge. Otherwise it has a private hanging component off B in the restored graph. Such a component misses \(P\cup Y\), and all its X exits are to its B joint and Y. Indeed the restored graph kept all H edges, and all restored Y sites are on the original cycle. By 2-connectivity the component sees Y as well. The incidence parity into this component at its joint is nonzero on the X cycle space. Thus an s-short generator supplies a path from that joint through the component to a Y site. Its original exit edge at the joint and the other terminal occur on that same path by stopping at the next contact. Append the short paths inside the separate components. We obtain \(\Omega(m/\ln^2(2n))\) true approaches to Y of cost \(O(r)\), disjoint off their final sites, with different initial P sites after trimming at the last P hit. This last extension need not terminate at a site that was low in H before entering Y.

## 6. Many separate openings, including common exterior poles

Suppose now there are true full open regions \(U_i\) as in the second test, with disjoint ordinary interiors, no exterior pole in another open interior, and a true bypass at each. Take X 2-connected at \(\tau_s(X)=0\) for subpower \(s\), with the same quantitative or fixed-power rank transfer at every new block. The generator test supplies an actual exterior bypass through s at each opening. Under the fixed-power inputs one can use successively smaller fixed exponents whenever a fixed power margin is available. Under the quantitative inputs take s at or above the stated global threshold.

Take \(m_i\ge n^a\) on all paths, for one \(a>0\), and use \(M=\sum_i m_i\). Suppose no path of test i has \(t_i\) simultaneous changes through \(2m_i\), where \(t_i r^2=o(m_i)\) uniformly. Let one set S meet every short active P ear in every test, with \(|S|=o(M)\). Then
\[
                \boxed{\displaystyle
               \sum_i \#\{v\in U_i-S:\deg_{X-S}v<3\}
                                      \ \gtrsim\ M .}             \tag{3}
\]
Indeed use the actual subgraph of that one opening and its chosen bypass. It is enough that it be simple, dyadic-free and of order at most \(2N\). Its subpower s extra vertices are negligible. For the local transversal take just \(S\cap U_i\) together with the poles in S. Its summed cost is \(o(M)\) even when the same high-degree pole occurs in every test. All internal degrees after that local deletion agree with the original degrees in \(X-S\); the poles and the bypass may be paid directly. If (3) failed, one could choose a sequence of indices with both local charges \(o(m_i)\) by the weighted average. This contradicts §1. This proof uses the short rank for the **restored block** at each occurrence under the general rank estimate with damage, without asserting that all short cycles of the old host remain.

In particular suppose \(d_i=\operatorname{diam}_X V(P_i)\) and \(t_i^3d_i r^2=o(m_i)\) uniformly. The union of the maximal packing supports of §2 gives such an S with
\[
                          |S|\ll r^2\sum_i t_i^3d_i .
\]
Thus (3) is a necessary concentration of **actual degree losses** at one sparse deletion. Conversely, if every deletion of order below \(m_i^{\lambda}\) in one growing opening leaves \(o(m_i)\) such losses, and \(d_i\le m_i^\sigma\) with \(\sigma<\lambda\le1\), every exponent strictly below \((\lambda-\sigma)/3\) is achieved as a width exponent through \(2m_i\). Use smaller fixed powers for s than the available margin, if needed.

In [the rigid test](radial_geodesic_marks.md#5-the-price-is-paid-inside-the-occurrence) the small-width premise also bounds the lifted diameter by \(D^{o(1)}(1+vD^{-\chi})\), at actual physical occurrence order v. Whenever that quantity is below the exhibited length by a fixed power, a width denial with subpower t therefore requires a deletion on
\[
                     D^{o(1)}(1+vD^{-\chi})
\]
sites actually making a positive proportion of the exhibited length low in that occurrence. This is stronger than covering a large neighborhood. It still allows many losses at one site.

[The deletion checks](radial_width_damage_check.py) and [receipt](radial_width_damage_check.txt) verify the restored incidences, survival of disjoint off-block witnesses and the integral gate flow on finite synthetic fixtures. The [portal tests](shared_anchor_portal_check.py) separately exercise the two-fan transfer.

## 7. Saving one factor of r for the low count alone

If only the lower bound \(z_H\gtrsim m\) is required, then
\[
                  t^3 d\,r=o(m),\qquad
                        |Y|=O(t^3d\,r)
\]
suffice. Use the maximal packing in §2 at r instead of \(4r^2\). The same rank proof applies. If \(z_H=o(m)\), the restored block in §3 satisfies \(z_B=o(m)\), and its short rank has the required sublinear loss. Apply the wave at all internal P starts, with D marked in the private extraction but **no added portals**. Its whole low list now fits. An immediate change violates §2 and every final active P ear has cost and support order at most r, contrary to the smaller transversal. This proves the lower bound with the stated support size. Exactly this short version suffices for (3) and the constructed common S with \(r\sum_i t_i^3 d_i\) in place of the earlier cost.
