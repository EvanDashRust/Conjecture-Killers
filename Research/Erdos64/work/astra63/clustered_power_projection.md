# Power links with repeated bin pairs and a second rail contact

30 December 2026 UTC. This is a multiplicity extension of [projection with occupied contacts](occupied_power_bins.md), [the second-tip projection](extra_tip_projection.md) and [signed projection](SignedTripodSaving.md). The price used in the modular correction is always that of an entire link. Its shortened part can be of arbitrary price within the link. There is a local multiplicity condition, quantified below, when the link meets a second active site.

## 1. Projection

Take t disjoint physical paths of at most B sites each, called bins. A link goes from a site x on an active bin to a site a on a passive bin. The classes of bins are disjoint. In the basic case its open interior misses all bins. In the second case it meets just one more bin site y, on its own active bin. All indicated x and y sites are distinct across the family and within a link. Link supports are private except that the passive contacts a may be arbitrarily repeated. A link uses no bin edge. Use one actual whole price p per link, a power of two at most B. More generally it suffices that no odd prime at most \(W_0=\lceil z^{.014}\rceil\) divides p.

Allow \(z\to\infty\) with \(\log_2(2Bt)\le z^{.0001}\) and \(z\le B\). Impose the following two bounds.

1. Each pair of bins has at most \(2B/z\) links.
2. In the second case, \(z\le T\le |y-x|\le B z^{-1/4}\) in physical coordinates. For any active and passive bin pair and any interval of at most \(\lfloor T/4\rfloor\) sites of that active bin, at most \(2T/z\) of the pair's links have x in this interval.

Then a dyadic-free union has
\[
                       O(t B z^{-.001}\log(2t))                 \tag{1}
\]
links. Both multiplicity bounds hold if at each pair of bins the x positions have mutual distance at least z. A bound on multiplicity at one actual passive label suffices under a fixed bound on the number of such labels per pair, by keeping a largest group. These hypotheses concern occurrences, not the distinct pairs of bins.

## 2. Arbitrary passive degrees

We first reduce to passive degree at most \(8B\). Active degree is at most B by distinctness. Keep passive bins of degree at most B separately. For a dyadic class \(q\le\deg<2q\), starting at \(q=B\), there are at most \(t B/q\) passive bins. Sample the active bins independently at rate \(B/q\) and discard passive bins whose sampled degree exceeds \(8B\). Conditional on retaining a link's active bin, the expected degree at its passive bin is at most
\[
                              2B/z+2B .
\]
The first term pays the entire pair with that active bin, the other term all other bins. Every link survives with probability at least \(B/(2q)\) for large z. The expected number of retained bins is at most \(2tB/q\). Hence the capped estimate \(O(t B z^{-.001})\) implies that same estimate per original class by taking expectations. There are \(O(\log(2t))\) classes. Sampling retains both multiplicity bounds.

## 3. Parents in the capped case

Use \(B'=8B,\ h=B'/z\), giving every link mass \(1/h\). The total mass at a bin is at most z and at a pair at most one. Thin by orientation at constant loss so \(x<y\) in the second case, and write \(d=y-x\). In the basic case set \(y=x,d=0\). Write \(\ell\) for the actual length from y to a, so \(\ell=p\) in the basic case. Suppose after thinning there are at least \(t h z^{.999}\) links.

Use [signed projection §1](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) at the shortened prices \(\ell\), using only active bins for the long turns. The large-order step is unnecessary because \(\log^3(2t)=o(z^{.004})\). For clarity, until \(t z^{-.001}/100\) bins have been used by disjoint parent cycles, deleting those bins removes at most \(t z^{.999}/100\) mass. The minimum-order construction gives minimum incident mass at least \(z^{.999}/16\) and vertex expansion \(\gtrsim1/\log^2(2t)\). After excluding \(N+1\) further bins, \(N=\lceil z^{.004}\rceil\), the diameter is \(O(\log^3(2t))=o(N)\). These estimates count mass, using the bound one per pair.

Grow a path of N edges on fresh bins in that subsystem, choosing an exit at each internal active bin so at least \(h z^{.999}/100\) other y sites lie strictly inside its turn. The y sites are distinct there. Old bins block at most \(h(N+1)\) links at any step. On a passive bin only a fresh exit is needed, and a turn can be a point. Close by a shortest remaining connection avoiding the internal path bins. This gives a genuine parent cycle on at most \(2N\) bins, of physical length in
\[
          [D,U]=[\lfloor B' z^{.002}\rfloor,\lceil B' z^{.005}\rceil],
\]
since active turns occur on at least \(\lfloor(N-1)/2\rfloor\) internal visits.

Record the intervening y sites, excluding links back into that parent at cost at most \(2Nh\) per active bin by the pair bound. Activate each completed parent independently with probability one half, keeping recorded links from active parents to passive bins off all active parents. Some choice keeps \(\Omega(t h z^{.998})\) links. Each is unused in all active parent constructions. A label is either an active parent or one passive bin off those parents. An active sector is an individual active-bin turn of a parent and a passive sector an entire passive bin. There are \(O(t)\) sectors. The multiplicity between two labels is at most
\[
                                m_0=2Nh.                        \tag{2}
\]
Discard links whose x does not belong to the active sector of its y. This costs \(O(t B z^{-1/4})\) by distinct y sites near sector ends. Repeated passive contacts cause no conflict, since each test visits a given passive label only once.

## 4. Thresholds and end lists

Use [the sector and initial-list construction](extra_tip_projection.md#3-reserving-end-lists-on-a-specified-side) with
\[
 \tau=\lfloor h z^{.990}\rfloor,\quad \pi=z^{-1/4},\quad
 t_0=\lfloor h z^{.65}\rfloor,\quad L=\lceil z^{.120}\rceil .
\]
Give each sector threshold \(\tau\). For each \(2\le W\le W_0\) classify incident links by coordinate (x at the active end, a at the passive end) and \((p,\ell,d)\) modulo W. These data also fix the y residue. Use threshold \(\tau/(20 W_0^6)\) per nonempty class. In the second case split each active sector into consecutive clusters of \(\lfloor T/4\rfloor\) sites with a possible shorter remainder. For each cluster and nonempty class at that cluster by x position, use the **local** threshold
\[
                             \tau_c=\lceil T z^{-1/2}\rceil .
\]
There is no passive cluster threshold.

The sum of the local thresholds is \(O(t(1+B/T)W_0^6 T z^{-1/2})=O(t B z^{-.416})\). The other thresholds total \(O(t h z^{.990})\), so the potential, number of links less all thresholds, starts above \(t h z^{.997}\) by a growing factor. Peel deficient sets, removing all their links and dropping the corresponding threshold. Each peel preserves or increases potential.

Mark passive labels independently with probability \(\pi\). From each surviving active sector class at W ask for \(t_0\) marked links among its first \(F_0=\lceil10 t_0/\pi\rceil\) in y order. This initial length is \(O(B' z^{-.100})\), smaller than the threshold \(\gtrsim B' z^{-.094}\). The mean is at least \(10 t_0\) and the variance at most \(m_0\) times the mean. By (2),
\[
                         m_0/t_0=O(z^{-.646}).
\]
Thus some marking uses \(O(t z^{-.25})\) labels and fails on \(O(t W_0^6 z^{-.646})=O(t z^{-.562})\) active classes by Chebyshev and Markov. Store one list of \(t_0\) links for each successful class. Make marked labels external, deleting incident links from the interior system. Also delete all links at any active sector having a failed class. This costs \(O(Ut(z^{-.25}+z^{-.562}))\), negligible in the potential.

For interior use erase in every active sector class its first \(F_0\) links and every link whose x is no later than the greatest y of that initial list. By distinct y sites the cost is
\[
                  O(tW_0^6(F_0+B z^{-1/4}+1))=O(t B' z^{-.016}).
\]
All these deletions are simultaneous using the classes before this erasure. Peel again. At each surviving active class every y on its stored list precedes every interior x of the class. The list remains reserved for a possible end use even when other links of its class are peeled later.

## 5. Interior paths and modular correction

Use [the variable progression](SignedTripodSaving.md#3-building-the-variable-progression) on L distinct active labels alternating with distinct ordinary passive labels, using only shortened links. Stay in the arriving sector. Excluding all old labels, including the budget for later extensions, costs \(O(m_0(L+W_0))=O(h z^{.124})=o(\tau/W_0^6)\) choices at each visit. This suffices even for sector classes. In an active cluster the loss has a different bound. It is at most
\[
                     O((T/z)(L+W_0))=O(T z^{-.880})=o(\tau_c)    \tag{3}
\]
by the second multiplicity assumption, since the opposite labels are single passive bins. Hence every specified cluster class has enough exits. No estimate using \(m_0\) in place of \(T/z\) is required in (3).

The internal active turns use the y sites at their true coordinates. The available differences from the arrival on one side number at least \(\tau/3\), all at most \(D/128\), so the progression construction there applies with \(C_0=W_0,\ F=\tau,\ N_0=\lceil h z^{1.026}\rceil\). In particular \(C_0 U=o(N_0)\) and \(\lceil(N_0-1)/F\rceil=O(z^{.036})\). Within \(z^{.100}\) internal active turns it supplies a progression of step \(2\le W\le W_0\) and span \(W(N_0-1)\). Group the remaining switches into packets of at most W whose total increments are divisible by W, leaving fewer than W unused. Each adds at most \(WU<W(N_0-1)\), extending the progression. In these tests x need not be avoided, since the shortened links themselves do not use x in the second case.

Use [the whole-link correction](extra_tip_projection.md#4-generating-the-progression-at-y-correcting-it-at-x) with only one extra tip. At the first active end choose a provisional shortened link from the stored list for the first interior class at W. Its sector turn costs zero modulo W. At the final active end of the main chain join the incoming y to a fresh link's x by the parent arc avoiding that new link's y. Use this whole link to a new passive label. Leave there along another **whole** link in the same class at W, to a new active label. The passive turn has zero residue and may be trivial. The terminal active parent of the main chain had not been used for any switch.

On arriving at such a new active label one may stop with any shortened link of the stored list at the arrival class. The sector turn from x to the left reaches the list y without crossing the used arrival y. Including the list link, this last contribution is \(\ell-d\bmod W\), fixed by the class. Alternatively leave on a whole link of the same class and cluster and move through a new passive label to a further new active one, again using the same class at the passive visit. The cluster turn between the two x sites misses both y sites, since both y sites lie at least T farther right than their own x. Both turns cost zero modulo W. Thus the two-link extension adds \(2p\bmod W\), leaving the stopping contribution unchanged. The exits exist by (3) and the sector bound. Each choice uses a fresh link. In the basic case \(x=y\) the same calculation simply uses ordinary sector turns with no avoidance or cluster condition.

Writing u for the odd part of W, at most \(u-1\) extensions make the initial progression residue one modulo u because \(2p\) is coprime to u. This calculation includes the two stored links but excludes turns at their external ends. The fixed transition, early turns and extensions cost \(O(z^{.100}U+W_0 U)=o(LD)\). Remaining short turns cost at most \(D/128\) each and links at most \(B=o(D)\). The same window calculation therefore gives every price in
\[
                                  [LD/8,LD/2]
\]
of the specified residue modulo W, independent of the final choices in the two stored lists.

## 6. Simple end graph

Delete interior labels of this chain with all their incident links. This costs \(O(LU)\) in potential since total incident links at one active or passive label are at most U. Repeat, peeling as needed. We obtain \(\Omega(t z^{-.128})\) chains with disjoint interiors. One passive marked label appears in at most \(B'\) list entries across the final chains by its incidence cap, even if all its physical contacts coincide. Each chain end uses its own active label, so an occurrence cannot be counted at two ends.

Choose an entry independently per end list. By [the simple graph calculation](SignedTripodSaving.md#5-extracting-a-simple-end-graph), loop probability is at most \(m_0/t_0=O(z^{-.646})\) and expected earlier parallel count at most \(2U m_0/t_0^2=O(z^{-.291})\), using (2). Hence retain a simple end graph on a positive fraction of the chains. Thin to a common W and initial residue b modulo W, with \(b\equiv1\bmod u\), and one coordinate residue per external label. This leaves \(\Omega(t z^{-.184})\) edges on \(O(t z^{-.25})\) vertices as in that calculation. An external turn is along its actual passive bin and costs zero modulo W.

Apply the consecutive-even-length closure of that same section to a bipartite subgraph with at least half the edges. Among \(2W\) consecutive even cycle lengths, the last W give lengths k covering all even residues modulo W with ratio less than two. For each k the interval \([kLD/8,kLD/2]\) is available at residue \(bk\bmod W\), using the endpoint slack of the window calculation (the external turns cost at most B each). These intervals have a factor-two intersection. Choose a power P there. It is divisible by the two-part of W since \(P>W\). Choosing \(k\equiv P\bmod W\) gives \(bk\equiv P\bmod W\). This is a simple physical cycle, since the external labels are visited once each, each internal chain avoids the external bins except at the two chosen ends, and the active turns using whole links have the indicated second-site avoidance. The contradiction proves the capped estimate and hence (1).

## 7. Occupied receivers on the stopping rail

Use [occupied incidences](occupied_power_bins.md#2-occupied-incidences) at threshold D, with price cap \(4D\), allowing the upper second-site separation \(4D z^{-1/4}\) in place of \(D^{.9996}\). Take \(B=4D\), \(z\le T\) in the second case, \(z\le D\) in both, and \(\log_2(8Dt)\le z^{.0001}\) for the resulting \(t=O(n/D)\) bins. Use the distinct active x and y and the two private families there. For both the score and physical distances within a bin assume the usual monotone order from its path realization. No claim is needed that the order-test and projection-test families are simultaneous.

Count starts whose own receiver has fewer than k other starts within **physical** distance z in the same source bin. Their number is
\[
                      O\!\left(k\left(|H|+n z^{-.001}\log(2t)\right)\right).       \tag{4}
\]
In the second case start by discarding those with the extra site outside their source bin. These are within \(O(D z^{-1/4})\) of a bin end and cost \(O(n z^{-1/4})\). Use an active-passive coloring of bins losing a factor four. Within each pair and each actual receiver, at most k counted starts fit any interval of length z. The heavy list argument of [the companion bound §2](close_origin_projection.md#2-spacing-and-heavy-bin-pairs) therefore costs \(O(k(|H|+n/z))\), charging the actual disjoint physical start hulls rather than their scores. It uses just the order-test witnesses.

On pairs with at most four receivers keep a largest group and then greedily take its x positions at mutual separation at least z, losing at most a factor k. Apply (1) with the physical power links. This proves (4). Each power may be a single prescribed price with no second price at its own receiver. The estimate still allows many starts crowded close to one another and all using that same receiver.

## 8. Repetitions at the first endpoint of a link with a second visit

In the second case of §1 one may also repeat x sites. Keep the y sites all distinct and disjoint from the x sites, and allow link intersections at common x sites as well as at common passive contacts. Keep both multiplicity conditions of §1 as written, counting every link separately. The conclusion (1) is unchanged.

Here are the collision checks. The active degree cap uses distinct y sites. Parent construction uses the shortened links and their y sites only. Every active sector later in use is an actual interval on a distinct original bin of its parent, so an x site on such a sector belongs to no other sector used on any active parent. In §4 the initial lists are ordered by y and all deletion costs use distinct y sites, including the bound on the number of y positions close to a sector boundary. Cluster thresholds use incidence counts with multiplicity. Equation (3) still uses exactly the stipulated x-cluster bound. Each chosen end uses one active label, so possible repetitions of x do not repeat a record in the final two lists of any chain or across chains.

On a switch of the main progression no whole-link x is used at that active label. At the first whole-link transition the incoming y and outgoing x are distinct, and the chosen arc still avoids the outgoing y. At any later whole-link active turn in a cluster, the two x sites may be identical. The turn is then just that vertex, the two different incident links being private away from it and their passive tips. In particular their distinct y sites are missed by the turn. The last exit still uses a shortened link reaching to the left of the arrival x. No other visit of a chosen chain or any simultaneously used chain can reach that x. These are all uses of the active x sites.

## 9. An opposite tip at arbitrary distance

Use the occupied-rail setting of §7 with site set H and true physical distances in each unprotected section, infinite across breaks. The score span and physical length agree within these sections, and every offered proper path has physical length at most its score in the order tests. Fix \(D=O(n)\) and \(z\to\infty\) with
\[
                   z\le\sqrt D,\qquad \log(2n)=z^{o(1)}.
\]
Give each record a whole power link of price \(D\le p\le4D\) from its distinct start x to \(h\in H\). It may visit one opposite tip t along the way, with **no upper bound** on the rail distance and with distance from x at least \(z^{.0004}\). The opposite tips are distinct and disjoint from the starts and H. Use the privacy of §7. In particular each prefix and suffix after splitting the power link at t is proper and eligible for the order tests. Require a private family of proper order paths from x to the specified h of score at least D, allowed to differ from the power links.

Count the starts having fewer than k other starts assigned to the same h within physical distance z. The count is
\[
                   O\!\left(k\left(z^{.0004}|H|+
                                 n z^{-3\cdot10^{-7}}\right)\right).
                                                                    \tag{5}
\]
Each test can be made on its own subfamily. The loss of companions when dropping records can only increase the number counted within that subfamily.

Put \(q=z^{.0004}\), \(\lambda=z^{-.0001}=q^{-1/4}\). Use coarse bins of joint diameter \(D/128\), cut at all breaks. A tip is called near another if their distance is at most \(4D\lambda\). If t is near x or h discard any such record for which t and its near site are in different coarse bins. These are within \(4D\lambda\) of a coarse bin boundary at their **distinct t sites**, so the total loss is \(O(n\lambda)\). In the near cases the two sites x and h cannot themselves be in the same coarse bin by the order path. The following cases are exhaustive.

* If t is near x, apply §7 with \(z=T=q\) there. Each counted start in this subfamily has fewer than k companions at this smaller radius on its own bin. This costs \(O(k(|H|+n q^{-.001}\log(2n)))\).
* If t is near h, first discard those at distance less than q from h at cost \(O(q|H|)\) by distinct t sites. The suffix from t to h costs at most \(D/128\) by maximality, so the proper prefix from x to t has price at least \(127D/128\). Color the coarse bins as in §7. Apply the heavy list argument there to pairs with at least five different h contacts, paying \(O(k(|H|+n/z))\). Each remaining pair uses at most four different h sites. On pairs with at least five t sites use the heavy list argument a second time with the x-to-t order paths. These have distinct receivers t. There are \(O(n/D)\) such pairs, and after trimming the first and last two t positions per pair their closed start hulls are disjoint. A remaining hull of length l in a pair contains \(O(k(1+l/z))\) counted starts, by applying the short-interval count separately at its at most four h sites. Summation costs \(O(kn/z)\), including the trimmed positions. On the other pairs there are at most four records each, so keep just one at constant loss. Use §8 with the roles reversed, the link going from h through t to x. The shortened active sites are t, the possibly repeated first sites are h. Both multiplicity bounds hold by the one-record choice. The allowed separation is \([q,4D q^{-1/4}]\). Applying (1) at \(B=4D,\ z=T=q\) there costs \(O(n q^{-.001}\log(2n))\) links.
* Otherwise t is absent or far from both other sites. Use fine bins of joint diameter \(D\lambda/128\), also cut at the breaks, numbering \(O(n/(D\lambda))\). If t occurs, the three sites lie in three different bins. Independently color the bins with three colors to keep a fixed fraction with x and h in the first and second colors, and any t in the third. **Omit the third-color bins** from the projection. The whole links have no extra visit to any remaining bin. Apply the previous heavy list count to the x,h pairs, paying \(O(k(|H|+n/z+n/(D\lambda)))\), then use the basic case of (1) on the light pairs as in §7. The number of bins has increased by \(O(1/\lambda)\) in the estimate. The price cap remains \(B=4D\), and the cluster parameter is now the original z. This costs \(O(k n z^{-.001}\lambda^{-1}\log(2n))\).

Together these costs give (5), since the logarithm is \(z^{o(1)}\). In the last case only, an order witness of score \(D\lambda/4\) suffices: both the one-gap test and all heavy rethreadings drop gaps of score at most \(D\lambda/128\).

When an opposite tip t is near x or h and the two open pieces of its power route can be joined within the private off-rail interior, the order witness in that case follows with score at least \(p-8D\lambda\). For t near x this is [the reconnection argument](occupied_power_bins.md#3-a-score-witness-with-a-nearby-extra-tip). For t near h join the two open pieces by a shortest connector in that interior. Omit the short suffix from t to h up to the connector, and the last part of the x-to-t prefix after the connector. The first omission costs at most \(4D\lambda\) by the short span. The second also costs at most \(4D\lambda\), since it can be followed backwards from t and then through the connector and remaining suffix to give a proper t-to-h path. The resulting x-to-h witness is proper. This suffices with the same bin sizes for large z. If an open piece is empty or the reconnection is unavailable, this last deduction does not apply.

For a far t, a high price only on the route x through t to h does not by itself establish the order witness. All near and far tests use the actual receiver on the power link.

The [finite controls](check_clustered_power_projection.py) and [receipt](check_clustered_power_projection.txt) cover conditional degree sampling, the local whole-link turn including repeated first sites, modular arithmetic and exponent budgets. They do not verify the parent construction or its asymptotic assumptions.
