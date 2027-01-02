# Long bare prefixes themselves give serviced rails

2 January 2027 UTC. A power arm can be expensive because of a long approach in an unused parallel branch even when its final two-contact decoration is cheap. We can restart **inside that branch**. A path from a pole to an internal vertex admits near-total service when it is long compared with the full pole-to-pole maximum. The restart shrinks the available order while retaining a fixed positive fraction of the price. No polynomial relation between the local order and the price of a single branch is needed.

## 1. Physical input

Use the [clean signed service hypothesis](shared_signed_service.md#1-a-local-replacement-for-congruence) at \(g\ge10^5\). Thus a bare two-terminal network K is 2-connected on adding its marker, or is a single edge. Every internal bivalent has its own genuine full decoration to the common vertex y. They are disjoint off y and meet K only at their bases. The decorated graph is simple, dyadic-free and strictly below N in the one-defect comparison. For the entire bare terminal menu A,
\[
                   u\in A+A-A-A,\qquad u\ne0
                           \quad\Longrightarrow\quad |u|\ge g.
                                                               \tag{1}
\]
A real expansion strictly inside this network has the same property by fixed exterior translation. The through maximum of K is denoted by M.

Call a rail **served** here if it is one genuine simple path off y, with power arms to y at at least \(0.95\) times its length in different internal positions. Every arm misses the rail except at its start. We use the following support conditions, as in the [clean assignment](../../astra63/large_gcd_service.md#assigning-the-arms).

* Each power arm is either directly through one private decoration, or uses a fixed bare approach from a pole of a clean unused parallel alternative to an internal site there and one final decoration. The approach in the latter case avoids the opposite pole. Prices may include powers one and two.
* The decoration is a direct edge or a connected full two-contact piece with its true incidences to its base and y. All its prices are available at that fixed approach. The whole unused alternative with all its internal decorations in the second case is available as a clean test in its own right, satisfying (1).
* Different offers have disjoint support outside the rail and y, apart from a possible pair of conflicts assigned to the same unused alternative. For different such unused alternatives their entire open sites including decorations are disjoint off y, and their poles are on the rail. Different power offers retain their physical privacy when varying the final decorations.

In the clean theorem a maximizing traversal of price M is served for large M, with these conditions. The clean pieces supplying offers on [a maximum owner traversal](radial_maximum_contact.md) use exactly the same support conditions. When only a private sublist of expensive offers is required, one can retain one per conflict group.

**Conclusion.** Suppose an initial served rail has length \(m\ge n^a\) at fixed \(a>0\), where all relevant sites together belong to a host of order n. For all large n there are \(\Omega_a(m)\) genuine final decorations of maximum at least \(c_a m\) with pairwise disjoint open interiors and different bases, all at the same y. Each comes with a true bare approach in one of the tested rails, ending at its base, such that the least power on that approach plus its menu is at least \(c_a m\). These approaches need not be on the **initial** rail. No upper bound on their cost is asserted. In the angular application §5 a different short access supplies the price guard.

## 2. A service estimate on a path to an internal site

Let a simple path Q in K start at a pole and end at an internal site v, missing the opposite pole. There is such a path with the same endpoints and length \(w\ge |E(Q)|\) with power arms under the support rules above at all but at most
\[
                         110 w/g+20(M+1)                         \tag{2}
\]
internal positions.

Follow the [reduced rooted series, parallel and rigid decomposition](../../astra63/clean_strands.md#decomposition-and-clean-pieces) toward v. At each level the current portion starts at one of the two poles and ends at v. Inside this portion one may visit the other pole before reaching v. Keep all such visits as prescribed by Q. If v belongs to the current skeleton or is a series joint, stop descending. Otherwise it is strictly inside a unique child. Every use of a different child is a full transit, and the final partly visited child is entered just once. Indeed completing an earlier transit of that child would consume both its poles, impossible on a simple path ending inside it. No child expansion can be entered at an interior site from outside.

Replace each complete child passage by a true maximizing passage and apply clean signed service to it. At a series node take the entire consecutive completed portion as one clean piece. It is a series string of ordinary expansions with all its own internal bivalents decorated. A parallel node uses at most one complete child. At a rigid node count the complete links separately. The last level has the same rules, with no partial child. All resulting passages concatenate simply since the skeleton visits are unchanged. Their lengths now sum to w. No occurrence touches the opposite outer pole if Q originally avoided it.

## 3. Counting the completed pieces

At a level write \(M_i\) for the ordinary through maximum of the current occurrence and \(M_{i+1}\) for that of the continuing partial child, using zero when none. They are nonincreasing. Each series or rigid step has \(M_i-M_{i+1}\ge1\), by using a maximizing passage of the continuing child on a true terminal path with at least one further link, or by positivity at a final level. There are no consecutive parallel levels. The number of series or rigid levels together is thus at most M and the total number of levels at most \(2M+1\).

At a rigid level let b count its ordered bands. The through route containing the continuing link at its own maximum uses at least \(b-1\) seam crossings and two terminal incidences, allowing the continuing link to be one of these. Thus
\[
                           b\le M_i-M_{i+1}.
\]
With no continuing link use any through route. Among the completed links along Q there are at most \(2(b-1)\) seams, since each seam has just two links, and at most four links incident to the terminal sites, by simplicity. Every other completed link has maximum at least \(g/2\), by the [internal-band four-price identity](../../astra63/two_differences.md) with maximizing weights and (1). This uses actual through routes for the weight bound, even though Q itself need not extend to a through route. Across all levels the last links cost at least \(g/2\) each on disjoint portions of the new path, so number at most \(2w/g\).

The number of complete pieces is therefore at most \(10(M+1)+2w/g\). The clean signed proof loses at most \(100w/g\) positions inside the complete pieces. Drop their junctions. This proves (2). Every unused parallel alternative supplying an arm is internal to the operation on one of those complete pieces, so its support conditions hold on the new path. In particular the construction does not use simultaneously the two alternatives of one parallel decision.

## 4. Restart on the same price scale

At a served rail of length l, retain the least power on each fixed bare approach plus the offered decoration menu. It exists by the original offer. The [two-image inequality](radial_apex_arms.md#4-least-powers-at-the-same-last-piece) bounds those of price at most \(l/100\) by \(2(1.08l+1)/3\). Its only inputs here are the genuine rail, the private power offers and the matching of possible conflicts. Thus one may choose at least \(l/12\) separate offers of higher price for all sufficiently large l, keeping at most one per conflict group.

If at least \(l/30\) of these have decoration maximum at least \(l/200\), stop. Otherwise at least \(l/30\) use unused alternatives and have bare approaches of length at least \(l/200\). Each such alternative gives a new served rail inside its own test, of length at least \(10^{-7}l\), for large l.

* If its through maximum M is at least \(10^{-7}l\), use a maximizing through passage of the alternative. This uses no exterior visits, and its covered fraction exceeds \(0.95\) by clean signed service.
* Otherwise use (2) at the bare approach from its current pole. The resulting \(w\ge l/200\) satisfies \(110w/g+20(M+1)<0.05w\) for large l. Keep this new rail without requiring the old last power to be preserved.

Choose the next test with fewest open sites, omitting its two poles and y in the count. The sum of these counts is at most the current open order, with the entire n as first bound. Indeed the chosen alternatives have disjoint open sites including the internal decorations, and no earlier pole lies inside one of them. This is unchanged if the new rail stopped inside the current network, since every next branch lies inside a completed subpassage from §2. Each continuing test has positive open order at these lengths. Its order decreases by a factor at least \(l/30\).

Take \(J=\lceil4/a\rceil+3\). At all these finitely many depths,
\[
                           l\ge 10^{-7J}m\ge n^{a/2}
\]
eventually. More than J continuations would leave fewer than one open site. This proves §1, with the conservative \(c_a=10^{-7J}/200\). The proof does not count branches whose prices grow more slowly than all fixed powers of the host order.

The same statement allows a singleton offer reaching y through a private clean p,q network otherwise off the rail, with the bare prefix starting at p on the rail. The final decoration must be at an internal vertex or the far pole, with genuine privacy there, and if the prefix uses q we require q off the rail. This more general kind need only occur at the initial list and the whole supporting networks of different such offers must be disjoint off the rail and y. In §2 allowing the opposite pole to be visited once makes no change to the count, since the decomposition already allowed that on the partial levels. If the prefix ends at q, then M is at least its length. A singleton q that is not used on that first prefix must still be available for any subsequent restart within this test. Distinct tests inside that network still have disjoint open sites. This covers [the unpaired offers of the joint selection](radial_interior_contact.md#4-using-several-contacts-sharing-a-joint), when q is no other support's joint.

## 5. A true full decoration at an angular owner

Take the geodesic P of length D in \(X-y\) from the [large-owner test](radial_angular_square.md), with the same original order, full-star, rank and threshold inputs. Suppose W satisfies [the owner hypotheses](radial_interior_contact.md#1-setup) at that \(B=D^{1-o(1)}=o(D)\) with two or more P contacts, all in one clean J of length at most B. Suppose every proper P-to-P price through W is at most \(T\le B\). Assume one pair p,r has a maximum m with
\[
        m\ge n^a,\qquad
        m\ge 10^6\big(1+(1+\log_2 n)h\big)
\]
for a fixed \(a>0\), where h counts the other contacts strictly between p and r. Then §1 applies to [the serviced maximum](radial_maximum_contact.md#1-result-and-menus). In particular there are \(\Omega_a(m)\) different genuine decorations at y with respective true terminal maxima at least \(c_a m\). Their open sets are private, and all are inside W.

Every resulting last decoration has its base v in the **original through core at p,r**. All subsequent bare networks were in it, whether or not a chosen prefix could have been used on an original terminal route. Thus v lies on some proper p,r transit through W, giving a path from p to v costing at most T and missing the open decoration. Indeed the latter has only v and y as contacts and cannot be entered by a path ending at v in \(X-y\). Its nonempty open part has true full stars in X by the [clean and exceptional selection](radial_maximum_contact.md#2-the-nature-of-the-exceptions). No assertion is made that the *old* least power still occurs at this alternative approach.

Each of these genuine menus has minimum at most the ambient short generator scale s by [the mixed incidence test](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece). A real bypass uses the alternative approach in reverse, the original P and an end edge to y. Moreover it has no interval of width \(10r_*+10\) through \(D/100\) at the thresholds of the angular test. To check the price guard let an interval start at l and take \(\Pi\) a power in \([D/16,D/8)\). If a is the alternative approach length, use a y connector of cost at most \(r_*\) from P at a position within \(r_*\) of
\[
                            p-\Pi+a+l+4r_* .
\]
This position is well inside P since J lies in its middle third and \(a\le B=o(D)\). Its gap before p is above \(D/25\). The connector therefore misses W, whose only P contacts are in J. The price still required beyond l is in \([2r_*,5r_*]\). The connector, the P segment to p, the alternative approach and the corrected through choice now form a forbidden simple dyadic cycle.

In particular the new private openings are available even when \(T^2\gg D\). No square of T was used to pay for the final exterior. One can sum this conclusion over different actual W with the same fixed a, using the [nested test](radial_nested_volume.md#3-returning-to-the-denial-at-one-real-arm) on each resulting piece at a sufficiently small fixed multiple of m. They share y but not open sites. The argument does not treat a component of arbitrarily large unrestricted maximum by truncating its through menu at B.

[The prefix checks](radial_prefix_service_check.py) and [receipt](radial_prefix_service_check.txt) construct genuine long reversal paths in nested synthetic networks, maximize their completed transits independently and test the price and order margins. These samples are for the geometry and need not satisfy signed separation or dyadic exclusion.

## 6. Applying the order of the actual contacts

At the [angular test](radial_angular_square.md#1-statement) write \(T_0=D^{1/2-o(1)}\) for its threshold T. For each large owner let M be its true greatest proper price between different P labels. The following alternatives refine that theorem. Use a fixed lower bound \(D\ge n^{a_0}\), \(a_0>0\).

* At \(\Omega(D)\) sites one may encounter owners with \(M>B/10\). All but \(o(D)\) such starts require
\[
                       z_W+1+(1+k_W)r_*\gtrsim B
\]
in those owners, by the same [few-contact argument](radial_angular_square.md#3-local-owner-comparison-and-priced-blocks) with threshold \(B/100\) in place of \(T_0\). For this application enlarge the excluded windows by another B, still at \(o(D)\) cost. The short unit test then costs at most \(B/10\) and fits the four-price comparison.
* There may be \(\Omega(D)\) true full two-contact decorations of the preceding paragraph, with maximum at least \(c T_0\) and no interval of width \(10r_*+10\) through \(D/100\). Their open sets are disjoint. The original private outcome of the angular test is included.
* Otherwise \(\Omega(D)\) different sites are interior contacts of owners with
\[
                T_0<M\le B/10,\qquad
                       k_W>M/(10^6(1+\log_2 n)).
\]
  Every such selected start has the real branch and joint of [the interior-contact theorem](radial_interior_contact.md), after dropping \(o(D)\) sites. These sites can carry the [joint selection](radial_interior_contact.md#4-using-several-contacts-sharing-a-joint). If at least \(0.9|I|\) positions are so served, including any direct y offers elsewhere, the second alternative already follows with maximum of order D.

Indeed consider starts in I beyond the B-collars of the four-price exceptions and its ends. For each incident large owner of the intermediate sizes \(T_0<M\le B/10\), all its P contacts lie in one clean interval of length at most B, by geodesicity. Ignore owners with an original low site or order too large for \(|W|+3<N\): at most a bounded number of owners, each seeing only \(O(B)\) positions. For one of these M choose its maximizing pair p,r. If \(k_W\le M/(10^6(1+\log_2 n))\), the maximum hypothesis in §5 is satisfied with \(m=M\), since \(h\le k_W-2\). This supplies \(\Omega_{a_0}(M)\) large true decorations there, using \(a=a_0/3\) for large D. Different W are disjoint. Thus if these owners collectively reach a linear number of different starts, the second outcome follows by summing their M values.

For the remaining owners the number of distinct contacts in each is at least \(D^{1/2-o(1)}\). The count in [the interior-contact proof §5](radial_interior_contact.md#5-counting-owners-with-many-different-contacts) still applies across these tests with the common original I, because the multiplicity bound at a station uses only physical disjointness between W. Hence the extreme contacts cost \(o(D)\) starts. The angular alternative now proves the stated list by taking the most numerous class. With the additional \(0.9\) coverage assumption, the [widest-pair rule](radial_interior_contact.md#4-using-several-contacts-sharing-a-joint) gives a served rail after relaxing that fraction in §1 from \(0.95\) to \(0.85\) for this initial rail only. Indeed the unserved positions number at most \(0.1|I|+0.02M'+O(1)\) at its new length \(M'\ge |I|-1\). The lower count of independent expensive offers in §4 becomes \(M'/20\) instead of \(M'/12\). Use \(M'/60\) as the first stopping and continuation threshold, leaving the fixed-depth conclusion unchanged up to constants. The alternative approach from §5 still applies to the interior branches, since any p,q passage there can extend through q to another genuine P label at total price at most \(B/10\).

## 7. Activation on the same decorations

Under [activation at a prescribed price](activation_band.md) and [the ordinary price mesh](metric_jump_mesh.md), the second outcome of §6 gives a common polynomial range of actual adjustable prices. For every fixed \(k\ge1,\ 0<\delta<1/4\), on **each** selected decoration and at every real target v with
\[
                      D^{1/3}\le v\le c T_0/2
\]
there is a simple proper path with k independent unit changes all priced in \([(1-\delta)v,v]\). The paths for different targets are not simultaneous. For one target each the choices can be made in their separate private parts, with their common y used just as an endpoint.

To see this, close one decoration by its least true exterior bypass of length at most s, by the short-generator test. This is a 2-connected genuine subgraph. Every site of the decoration occurs on a proper passage, since otherwise in the original 2-connected X an omitted branch has just one joint. Its union with that bypass is therefore 2-connected by the common cycles through the bypass. The low count is at most \(s+2\), a subpower of D. All simple paths between its two contacts are either the short bypass or proper passages. The ordinary mesh in this subgraph at tolerance \(\delta/8\) and sufficiently small fixed error exponent supplies an attained price between \((1-\delta/2)v\) and \((1-\delta/4)v\), since the maximum exceeds v and the minimum is subpower. That path is proper. In the original host apply the proper version of activation at tolerance \(\delta/8\). The price stays inside the stated interval. All thresholds are uniform by taking a contrary sequence of choices of decorations and targets. The argument gives no numerical growth rate on k sufficient to cross the still unbounded forbidden width.
