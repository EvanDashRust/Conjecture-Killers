# A polynomial total degree bill even when the terminal matching paths are cheap

2 January 2027 UTC. This addresses the smaller-mass alternative in [the square bound](timed_square.md). We do not assert that all paths avoiding a short support are short. We construct actual link graphs carrying all the needed stars except a sparse set, test their **through** cores by a separate marker wave, and bound the **terminal prices** in the remaining hanging pieces. These two bounds together allow the power-offer calculation. The whole argument takes place in the original 2-connected host.

## 1. Result and inputs

Take X simple, 2-connected and dyadic-free of order \(n\le2N\) with at most one original low site and strict numerical comparison below N. Use the following inputs with their stated hypotheses.

* Use the [balanced matching support](expander_balanced_paths.md), [retained endpoint paths](expander_wired_support.md) and [two moving ends](expander_double_renewal.md), including [the stabilized return](expander_terminal_congruence.md) and [bounded-divisor wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached). Keep the ambient subpower bisection and generator scales as in [the width test](timed_width.md).
* Use [simultaneous long-distance charging](expander_long_turns.md#2-many-private-balls-at-a-common-deletion) from [the time and price calculation](timed_prices.md). Use also [the marker wave](expander_cell_wave.md#3-a-local-unit-change-reached-cheaply), including [the finite private test](finite_private.md).
* Use [the two-color price-width inequality](shared_rank_rate.md#1-inequality) on successful strict-order folds with actual final incidences, and the [damaged service and power-offer argument](radial_terminal_paths.md#5-true-arms-and-the-exceptional-links) with [the original numerical requirements](../../astra63/damaged_gcd_service.md#setting).
Suppose \(h\ge n^\beta\) at fixed \(0<\beta\le1\), with h terminals supporting \(\Omega(h)\) disjoint paths of individual price through \(h^\omega\) at **every** balanced demand of [the matching lemma](expander_balanced_paths.md#1-statement). Take
\[
      J_*=\lceil16/\beta\rceil+5,\qquad
                   0<\omega<1/(16J_*),\qquad 0<\tau\le\omega .
\]
Then on the above inputs
\[
             \boxed{\quad\sum_{\deg_X v\ge h^\tau}\deg_X v
                                \ \ge\ h^{1+1/8-o(1)} .\quad}     \tag{1}
\]
When testing all graphs of width \(w\ge n^\beta\), taking a slightly smaller terminal exponent gives a corresponding degree sum of at least \(w^{1+\lambda-o(1)}\) at every fixed \(0<\tau<\lambda<1/(16(\lceil32/\beta\rceil+5))\), as detailed below. The positive mass exponent is the improvement here. The stronger maximum-degree statement of the square bound is retained separately.

Assume for a contradiction that
\[
                 \sum_{\deg_X v\ge h^\tau}\deg_X v
                          \le h^{1+1/8-\eta}
\]
for fixed \(\eta>0\) along a sequence. We can decrease \(\eta\) as needed. Use [the stabilized support and ranks](expander_double_renewal.md#1-the-short-support-and-the-changed-inequalities) at \(e=2/5,\ r=\lceil h^{2/5}\rceil\) and \(L=\lceil\log_2(2h)\rceil\). All margins there hold since \(\omega+e<1\). Let U be the actual initial support of order \(O(h^{1+\omega}L^2)\) and intrinsic diameter \(O(h^\omega L^3)\). Use P for the fixed cleaned graph, B for its central block and Z for the entire explicit exception list.

The stabilized divisor s and \(g=s/\gcd(2,s)\) satisfy
\[
          |Z|=O(h/L^7),\qquad g\longrightarrow\infty,\qquad
                             s\ll h^\omega L^4.                 \tag{2}
\]
The key aggregate bound under the contradiction assumption is
\[
                      \sum_{z\in Z}\deg_X z\le h^{1+1/8-\eta'}
                                                                        \tag{3}
\]
at some fixed \(\eta'>0\), by counting sites below the threshold separately. The explicit list need not be inside U.

## 2. Short representatives

Use the actual 3-connected skeleton of B. Call its links old. Choose one representative transit per old link in B. Their total price is \(O(|U|)\), by disjoint open parts and the hereditary linear edge bound on the actual support (the strict comparison, or averaging on sets of order below N). Put aside every old link whose chosen price exceeds \(h^{2\omega}\). There are \(o(h/L^3)\) such links. Their poles remain as anchors.

On the other old links e, minimize the total price of representatives \(C_e\) with the following requirements.

* Each is a genuine path in \(X-Z\) between its old poles with price at most its initial one. It must have all internal B visits inside that old opening, and any B edge it uses belongs to the old link.
* Their open parts are disjoint and miss all old anchors.

The initial choice is feasible. As in [the shortest-family argument](radial_terminal_paths.md#2-a-shortest-disjoint-family), write \(\ell_e=|E(C_e)|\). We have \(g\mid\ell_e\) and its price agrees modulo s with the sum of the anchor potentials. Mark zero positions at multiples of g, including both poles. Put T equal to the union of these representatives and all old anchors. Thus \(|T|\le h^{1+\omega+o(1)}\) and
\[
                           \operatorname{diam}_X T
                                      \le h^{2\omega+o(1)}.      \tag{4}
\]

From any nonzero position of \(C_e\), a route in \(X-Z\) through price \(20r\) otherwise missing \(C_e\) cannot meet B outside the open e or another representative. Indeed stop at a first such site. At another representative use either its anchor already reached or its actual flank to a common eligible far pole of the second link. At a B hit elsewhere use the original short route in B. In either case both starting flanks are available by [the two-link test](width_residue.md#3-a-common-exit-with-two-genuine-starts). All prices are below \(rL^2\); the B visits and edges are confined to those links. The comparison gives \(2i\equiv0\bmod s\) for the nonzero position i. This is the cited shortest-family argument, which needs no earlier power parameter for the discarded long links.

## 3. Retaining all components behind nonzero positions

For each e consider the components V of \(X-(Z\cup T)\) with a neighbor at a nonzero position of \(C_e\). Except at \(o(h/L^3)\) links, **no** such V has a neighbor in \(T-V(C_e)\), without any price restriction.

Suppose otherwise, keeping between \(c h/L^3\) and h violating links. Take for each a neighbor in V at the nonzero position and another at a T site outside \(C_e\). Their distance in V is at least r, by §2. Take a geodesic in V between them. In the common deletion \(X-(Z\cup T)\) the initial balls of radius \(\lfloor r/4\rfloor\) about the first sites are disjoint, even if the components were equal. An intersection would yield a passage through price r between nonzero positions of different representatives, contrary to §2. All the endpoints are in one set of X-diameter at most \(h^{3\omega}\) by (4).

Apply [the simultaneous private-ball test](expander_long_turns.md#2-many-private-balls-at-a-common-deletion) at its exponents \(\lambda=3\omega,\mu=1/8,\epsilon=1/4\), and the current \(\tau\). The deletion size allowance in its final paragraph holds since
\[
                  (|Z|+|T|)h^\tau
                          \le h^{1+\omega+\tau+o(1)}
                             =o(h^{1+1/8-\eta''})
\]
for some fixed \(\eta''>0\). This contradicts the assumed degree sum and proves the assertion.

Discard the exceptional links, but **do not erase their sites from T**. For each remaining e take the graph \(F_e\) consisting of \(C_e\), all the indicated whole components and their incidences to \(C_e\), and all chords with at least one nonzero end. Include any direct old link edge if wanted. The graph does not yet include edges to Z. Its interior is private between different links. Indeed no component can be assigned to two different such links, and their representatives are disjoint apart from common poles. At each site other than a zero position all true stars are retained on including the incidences to Z.

No new internal B site outside the old e is used, even at unrestricted prices in \(F_e\). If an included component contained such a site, it would be inside another B opening, since all anchors were kept in T. Follow one of that opening's actual transits through the site to a pole different from both poles of e. This pole exists since the skeleton is simple. This side of the transit avoids the other pole until arrival, so the first T hit cannot lie on \(C_e\), contrary to the contact assertion. The same proof covers old openings for which no \(C_f\) was selected. A B edge on a purchased through path of \(F_e\) must be in e by its B incidences. Consequently
\[
                             d_{F_e}(u_e,v_e)=\ell_e              \tag{5}
\]
at the poles. A shorter path would improve the original joint selection, since \(F_e\) avoids every other selected representative off the two poles, including those later discarded.
## 4. The whole through core is affordable

In \(F_e\) take \(J_e\) to be the union of its proper pole paths. Every remaining component attaches at exactly one site of \(J_e\). This is the usual two-contact core or the block containing the marker after adding the pole edge. None of the hanging components contains a representative site. All its contacts in X are at its one joint and in Z. In particular it has an incidence to Z, since otherwise the joint separates X. Its joint cannot be a pole. Indeed in its component of \(X-(Z\cup T)\) there is a route to a nonzero station without meeting T earlier. It cannot have to go through a pole first.

Mark in \(J_e\) the zero positions, original low sites, sites seeing Z, and all joints of hanging components. Keep every chord internal to \(J_e\) already in \(F_e\), as is also automatic from the pole-path definition. These marks cover every missing X star. Let \(b_e\) count them. A joint charge can be made to a distinct Z incidence at its hanging component, and direct contacts inside the private interiors cost at most the total Z degree. At a common pole use just the zero-position count. Hence by (3) and the original total representative length,
\[
              \sum_e b_e\ll |U|+1+\sum_{z\in Z}\deg_X z
                                  \le h^{1+1/8-\eta_1}           \tag{6}
\]
for some fixed \(\eta_1>0\). Thus all but \(o(h/L^3)\) more links have \(b_e\le h^{1/8}\).

For these links
\[
                           |J_e|=O(1+b_e).                       \tag{7}
\]
To see this use [the marker wave](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions) on the actual \(J_e\), with its two pole sites as the two singleton sets. They are connected off the edges of \(J_e\) by a path in B avoiding all of e, from the old 3-connected skeleton. This path misses \(J_e\) internally by §3. Hence they belong to one inside forest class.

Use **all** open components simultaneously in the marker wave. For clarity, completing by a pole edge gives a 2-connected graph unless the network is a single edge, when (7) is immediate. Every site lies on a pole path, so after any one deletion every surviving component touches one surviving pole. If the edge exists use it as marker. In the generator proof merge the two poles, keep all ordinary vertices with their incidences, then restore the two poles, taking the marker exactly at odd parity. The asserted generation and the count of common zero-cost forest edges are unchanged. The growth proof needs only 2-connectivity after restoring the marker. Its transferred cycle through the marker gives an actual pole passage in one of the components. This verifies the wave also when the open part is disconnected.

Failure of (7) at the fixed size constant therefore gives a unit pair at price
\[
                      O(s_0(1+b_e+\ln(2n)))=o(r)
\]
where \(s_0=n^{o(1)}\) is the ambient generator length. But each of these passages lies in \(X-Z\) and is available between its two poles under the single-link suppression, by §3. The stabilization forces their prices congruent modulo s, impossible. This proves (7). In particular every true through route of \(F_e\) costs \(O(h^{1/8})\) and has the old prescribed residue. Neither the order nor the free-ended path maximum in a hanging component has been bounded.
## 5. Hanging prices, with each actual last label tested separately

For a hanging component V at joint x consider the proper prices \(A_V(y)\) to each true contact \(y\in Z\). For all but \(o(h/L^3)\) of the remaining old links,
\[
                    \max_{V,y}\max A_V(y)<h^{1/4}.                \tag{8}
\]
No lower estimate on any of these maxima will be assumed.

First remove links containing a possible original low in an open site or having total order at least \(N-3\), at bounded cost by interior disjointness. Among components on distinct links the actual joints are distinct by §4. Remove also every link where even one hanging component fails the individual fold identifying all its Z neighbors. Such a failure gives a power path between two different sites in Z with all other sites in V or at its own joint, including power two for a parallel pair. Use one failure per link. At each power these paths give a simple dyadic-free graph on Z, since repeated pairs double to a dyadic and a projected dyadic circuit would lift simply. The graph has strict order below N, so there are at most \(2|Z|\) failures per power, and \(O(|Z|L)=o(h/L^3)\) altogether. Each remaining individual fold has at most two different last labels by strict comparison, as in [the two-color test](shared_rank_colors.md#2-a-single-ordinary-block-and-the-two-ending-colors).

If a particular \(y\in Z\) admits a price at most \(r/100\) via hanging components on only one old link, set that link aside. This costs at most \(|Z|\). In the remaining links, if such a price occurs, there is an affordable partner on a different link in the list before this last exclusion. At each joint fix a through path of its own \(J_e\) visiting the joint. Either flank to its poles costs \(O(h^{1/8})\). Choose a compatible pair of starts on the two old links by [the four-choice test](expander_physical_bags.md#3-two-edge-choices-with-physical-giants). When the links are incident use different starts.

Join the two actual arms through that same y, adding the two fixed flanks. This gives a simple physical path at cost below \(r L^2\), with eligible distinct anchor ends. Its internal B visits are only in the two suppressed openings, no other old anchor occurs, and no unsupported B edge is used. Any touched first-round groups are handled by the [original initial query](expander_terminal_closing.md#1-working-witnesses-and-free-joins). Keep the partner fixed. If \(A_V(y)\cap[1,r/100]\) contained a full residue system modulo s, the corrected residues would include that of a dyadic in the allowed multiplicative target range. Applying the initial query to just that one choice contradicts dyadic exclusion. Thus at **every actual label** this clipped menu has no interval of width s. No combination of two different final-label lists is used as an offer.

Now take one V per remaining link failing (8). Use the [two-color price-width bound](shared_rank_rate.md#1-inequality) at \(D=h^{1/4}\ge n^{\beta/4}\), with the maximum of the separate interval widths through D at most s. Its strict folded-order guard was just checked. The joint has an exterior incidence in the through core. The open stars of V are true and full in X. Consequently each such V has one receiver **inside V** of X-degree at least
\[
                  \frac{h^{1/4}}{(1+s)^{J_*} n^{o(1)}}
                      \ge h^{1/4-J_*\omega-o(1)}
                      > h^{3/16}.
\]
Here \(J_*\) and \(\omega\) were fixed before the order limit. These vertices are different across the selected links and above the threshold in (1). Thus our assumed degree bound permits only \(o(h/L^3)\) such links. This proves (8).
## 6. Power offers on the current graph

Use the preliminary trial stage of [the terminal power proof](radial_terminal_paths.md#4-a-link-of-the-current-skeleton) before the ordinary stabilized corrections. Begin at a true P link query. At each fresh W, for each current skeleton link j take a genuine W transit. Inside the old B it is a string of whole old transits with intervening old anchors. The strings use disjoint old link lists: two different current links cannot share both poles of an old link. Their internal old poles also belong to only one string. These properties follow from the [anchor inheritance and block containment](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms).

Delete the two current poles of any string using an old link discarded above. This costs \(o(h/L^3)\) sites. In every remaining string concatenate the **whole** graphs \(F_e\) in series, using the actual old poles. Let \(F_j^*\) denote this graph, with \(J_j^*\) the series of the through cores \(J_e\). They are assembled in \(X-Z\) for now. Different \(F_j^*\) share at most a common current pole. This includes the newly chosen representatives outside P. We use these graphs as possible additional physical routes, never as though they were already in W.

Put \(l_j=\sum_{e\in j}\ell_e\). By (5) and the series structure this is the true minimum through price of \(J_j^*\). All its through prices have the required residue at s by (7) and the congruences on the old links, since the internal pole potentials double to zero. From (6)–(7),
\[
                     \sum_j |J_j^*|\le h^{1+1/8+o(1)} .
\]
Remove the ends of the \(o(h/L^3)\) links with \(|J_j^*|> h^{1/5}\). Keep the activity exclusions as in [the original test](radial_terminal_paths.md#4-a-link-of-the-current-skeleton), deleting a current pole if occupied and the ends of a string when a private site in its full graph is occupied. Each such site is charged only once. All tree and earlier-commitment lists together have \(o(h/L^3)\) sites by [the double renewal budgets](expander_double_renewal.md#1-the-short-support-and-the-changed-inequalities).

Remove also the ends of strings too large for the strict order test of \(F_j^*\) with one new vertex, at bounded cost by disjoint interiors. Restore all edges to Z except at the old zero positions and fold Z into one vertex **for each string separately**. Use a maximal matching of failures as in [the full-link fold](radial_terminal_paths.md#5-true-arms-and-the-exceptional-links). Even though paths of arbitrary lengths could occur here, there are only \(O(\ln(2n))=O(L)\) distinct powers. The paths on such a matching have disjoint open supports even if they include the current poles. The same argument as in §5 therefore charges \(O(|Z|L)=o(h/L^3)\) matching edges. Delete their ends.

We now have an actual through core \(J_j^*\) with the [damaged service hypotheses](../../astra63/damaged_gcd_service.md#setting). At most \(2l_j/g\) zero positions can cost exceptional bivalents. Every other internal bivalent has a direct edge to the folded label or a full decoration at its joint, since it has a third true incidence and every hanging component reaches Z. Select one such decoration per bivalent. Their interiors are disjoint and full, and the fold was simple, dyadic-free and of strict order. Every through price is at least \(l_j\ge g\). Thus there is a genuine passage of length \(a_j\ge l_j\) with power offers at all but
\[
                           110a_j/s+O(1+l_j/g)=o(a_j)
\]
of its internal stations. The service arms are private off the folded label except for the allowed matching of conflicts.

**Only these costs are needed.** The passage price is through \(h^{1/5}\). Each power offer uses a bare prefix in \(J_j^*\) and one genuine last route to its true Z label in a chosen decoration, or one last edge. Its cost is at most \(h^{1/5}+h^{1/4}+1=o(r)\) by (8). Unfolding a last edge restores precisely its own actual endpoint. No free-ended path cap in a decoration and no bound on the price of an arbitrary failed fold have been used.
## 7. Closing at the actual prices

Apply [the repeated signature and two-image proof](radial_terminal_paths.md#6-repeated-power-signatures-in-the-current-trial), now with the original exterior price allowance \(rL^2\). We record the checks for this application.

* A single visit pairs offers on different current links at the same true label, with either chosen flank from each current pole as licensed by the four-choice test. The price, including both flanks, is \(o(r)\). A visit inside the central block of W can only be in the indicated two openings or at its ends: any W passage through an internal site in one of the old openings in a string uses both old poles, and the internal old anchors of a string were on its original chosen W passage. Hanging groups touched elsewhere can be suppressed as in [the original exit test](expander_terminal_closing.md#1-working-witnesses-and-free-joins). Every actual B visit obeys §3. The paths avoid all earlier commitments by the site exclusions and the use of fresh final labels.
* A repeated signature consists of the same actual label, same power and same corrected station coordinate modulo s on different current links. At least one opposite and one like orientation are usable, giving corrected offers \(2w\) and \(2w\pm2b\) for power w and coordinate b. If at least \(s/100\) coordinates repeat at every step, [the optional batches](optional_batches.md#1-the-offer-lemma) give the desired residue at one dyadic in \(O(L)\) visits, since the subgroup generated by each opposite value contains that target. All visits have a disabled version. The subsequent subgroup and integer phases give one true dyadic cycle. These visits cost only \(O(rL^3)\) and each uses one new pair of trees in its own operation. Renew both ends as before.
* Thus there is a stop at which only \(O(L)\) last labels have already been used and fewer than \(s/100\) fresh coordinates repeat. A repeated coordinate costs at most \(3a_j/s\) stations on link j. Fresh signatures confined to one link number \(O(|Z| L s)\) altogether. Deleting the ends of the \(O(|Z| L)\) links with at least \(0.05a_j\) such positions therefore leaves at least \(0.8a_j\) offers to that used label set per link.

The current skeleton has bag size \(\gtrsim h/L^3\) by the terminal centroid test and all the deletions above cost \(o(h/L^3)\) in **one** such trial. Hence there is one simple skeleton path with \(\gtrsim h/L^3\) links. Lift it with the selected through choices on the private physical strings. Its length a is at least \(c g h/L^3\), and at least \(0.8a\) different positions have the actual power offers to \(O(L)\) true labels, with the stated privacy. Apply [the two-image count](radial_terminal_paths.md#7-counting-on-a-genuine-long-lift) with the first dyadic greater than \(2(h^{1/5}+h^{1/4}+1)\). This gives
\[
                       0.2a\ll h^{1/4} L,
\]
a contradiction. This proves (1).

## 8. Width consequence

Let \(w=1+\operatorname{tw}(X)\ge n^\beta\), fixed \(0<\beta\le1\). Put \(J'=\lceil32/\beta\rceil+5\). For any fixed
\[
                       0<\tau<\lambda<1/(16J')
\]
one has
\[
                \boxed{\qquad
                \sum_{\deg_X v\ge w^\tau}\deg_X v
                         \ge w^{1+\lambda-o(1)}.\qquad}          \tag{9}
\]
Indeed take \(h\asymp w\) terminals in [one metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag), so \(h\ge n^{\beta/2}\) eventually. Test all balanced demands through \(w^\lambda\) as in [the width application](timed_square.md#1-the-two-concentrations). If one fails, the priced linkage proves (9). Otherwise take \(\lambda<\omega<1/(16J')\) and apply §1 with terminal exponent \(\beta/2\) and degree threshold exponent strictly between \(\tau\) and \(\omega\). This gives the stronger bill \(w^{1+1/8-o(1)}\) in this case. Neither result forces polynomial width in an arbitrary growing minimum.
[Finite checks](expander_compact_tail_check.py) and [receipt](expander_compact_tail_check.txt) cover the through-core and one-joint charging identities, disjoint prefixes after common deletion and strict exponent margins. The auxiliary [hanging network test](expander_hanging_arms.md) and [multiple contact estimate](expander_compact_contacts.md) use related geometry but are not inputs to (1) or (9).
