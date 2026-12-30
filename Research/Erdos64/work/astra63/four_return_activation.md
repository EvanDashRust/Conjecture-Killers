# Four-step returns require long approaches to nontrivial outlets

30 December 2026 UTC. Written consequence of [short station prices](station_price_gcd.md), [both activation ranges](short_span_activation.md), [ordinary runs](terminal_runs.md) and [runs with a spare](spare_progressions.md).

## 1. Wire criterion

Use the narrow stopping domain with parameter m and \(d=2^{(\log_2 m)^a}\), \(0<a<1\) fixed. Write \(V_j=2^{(\log_2 d)^{10^{-j}}}\). Fix j and let \(H\) have order \(O(m/V_j)\), on or off A. Take a matching of proper bare four-edge returns of span at least d, avoiding protected ends and H,
\[
                           x,u,v,w,y .
\]
A wire attaches at one internal position of this return. It misses the return apart from that position, and meets neither A nor H except at its final H site. It stays inside the allowed domain. For different records all supports are private off H, including the old crossings. Options within a record can overlap.

Except for \(o(m/V_{j+7})\) records, no record has either of these types of wire.

1. A wire of price at most \(V_{j+3}/2\), with cost not congruent to two modulo four when attached at u or w, or with even cost when attached at v. Two consecutive wire prices at one position in this range always suffice.
2. An approach of length at most \(V_{j+7}\) followed by a complete **nontrivial** outlet at its last site r. This is a genuine nonbare slot to H, or a whole single-joint hanging region with logical interior and the degree and privacy conditions for [the three-contact stopping estimate](three_contact_descent.md#5-application-to-sparse-label-restorations). For the latter require its individual H fold simple and dyadic-free and its base to have two other logical neighbors. All paths in the indicated outlet to H must be available after the same approach.

At price four the modulus of [the station test](station_price_gcd.md#1-statement) is eight. At position i, \(1\le i\le3\), a wire of cost c gives tip prices \(c+i,c+4-i\) and signed residues
\[
                                c+i,\ c-i\pmod8 .
\]
We need two signed residues, repetition allowed, summing to zero modulo eight. If c is zero modulo four, take both. For odd i and odd c, one residue is a multiple of four and can be doubled. For even i and c equal to two modulo four, the same doubling works. Thus in the first case the cited result at span \(V_{j+1}\), whose price cutoff is \(V_{j+3}\) and whose label allowance exceeds ours, pays \(O(m/V_{j+3})\) records. These two options are never needed together on the same record.

## 2. The high price test

Use \(U=V_{j+4}, F=V_{j+6}\) in [the activation theorem](short_span_activation.md#1-data-and-result). Thus \(V_{j+7}=o(F)\) and every fixed power of F is \(o(V_{j+3})\). For a selected nontrivial outlet let b be the maximum in its terminal fold from r, excluding the approach. The hanging case has exactly two physical H incidences at different labels and at most two incidences at r by [the fixed-label calculation](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece).

A complete outlet has a unit pair, including when it is a single hanging side. Indeed a component off its through core would yield a one-defect contradiction at its one joint, pruning that site if a leaf. The through block chain has a nonbridge block since the interior is full and this is not a single edge. Both block contacts are bivalent by the same comparison, and its unit pair extends with the other passages fixed. When \(b\le 2F^5\), the prefix and those two prices fit §1. In a fold this use permits different actual final H sites for the two prices; just one is needed to meet the arithmetic test.

For \(b>2F^5\) prescribe the actual final label of a maximizing passage. For a hanging side omit the other final edge and label, keeping its slot interior. This costs at most one further deficient vertex. By [the terminal and fixed-label tests](three_step_wires.md#5-a-source-of-both-wires) the resulting menu, at this **same actual label**, has a unit change, linear cardinality and positive relative maximum minus twice minimum, and covers all residues modulo eight. Take four terms in each parity of the cited runs with a spare rather than three. Pruning both terminal leaves can consume the one spare at most once, and a meeting of pruned ends would bound the maximum. Direct slots use the ordinary versions of these results. In both cases b is still available.

Prepend the fixed approach and the corresponding steps from one crossing tip on A. This adds \(o(b)\) and translates all residues by a common constant. In the direct case the true maximum and number of simultaneous uses on one path are controlled by the nonbare bill off the exceptional slots. In the hanging case discard \(O(1+|H|)\) regions at the next threshold by the three-contact stopping estimate, and use [the actual path charge](three_contact_bill.md#3-the-path-bound) on the remaining regions. At a nonzero stop remove any unavailable boundary incidence at the usual bounded cost. The used terminal part has maximum b comparable with the total arm price. These are the activation hypotheses, with a smaller fixed exponent if necessary.

Group the resulting arm maxima by dyadic floor \(P\ge F^5\). The labels can be occupied, and the approach prices can be much larger than the original span. Both ranges of the activation theorem together pay \(O(m\log m/F)=o(m/V_{j+7})\) records. This proves §1.

## 3. First prefix consequence

Take the actual successful inactive first regions of [far prefixes](far_prefixes.md) on these four-step records. Fix one end x. Write t for the forward separator, one of v,w,y. In the bare through core E between x,t let s be the maximum. The common H includes the preliminary damage, the protected ends and the unavailable contacts at a nonzero stop. Use only the simultaneous private regions and old suffixes as in that argument, dropping the bounded number reaching an excluded boundary and the bounded exceptional slots. In particular \(j=26\) works with the first test there, allowing its earlier loss \(o(m/V_{36})\).

If any interior E vertex with a nontrivial restoration is reachable from **some internal site of the original x,t prefix** by at most \(V_{j+7}\) bare steps inside the open E, we have the wire of §1. Indeed truncate at the last old return site on this approach. Its predecessor portion is unnecessary. Include the whole direct slot or whole hanging side to H at the final joint; these are disjoint from the remaining approach. A hanging side sees at least two real H sites and has its through neighbors at the base. The required restoration assumptions follow in the original setup.

This eliminates all \(s\le V_{j+7}/3\). For any internal site of E take a simple through passage containing it. Inside the open E approach that passage from u to first hit; its cost is at most s since prepending xu and continuing to t gives another through passage. The remaining travel on the passage costs at most s. This uses the connectivity of the open E, proved as in [the three-step case](three_step_return.md#2-one-wire-with-all-six-residues). Consequently every restoration must now be direct and bare.

If there is just one physical incidence to H, then E is the two-step path by inactivity and [the two-spare calculation](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label). Its inner site u gives a price-one wire. Otherwise [the individual fold](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label) gives an x-to-H power Q, allowing t, and hence possibly the opposite tip when \(t=y\). Here \(Q=O(1+s^2)\) by [the bare-prefix bound](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece). All the following prices are therefore within \(V_{j+3}\). When \(Q\ge4\), twice Q is zero modulo eight, so [the station test](station_price_gcd.md#1-statement) applies. For \(Q=2\), write the arm \(x,r,h\). Its first edge lies in E. Extend a through passage via this edge by the old suffix to get a proper x,y price \(p'\le s+2\). At y there is an h-arm of price \(p'\) by following this passage back to r, then taking the edge to h instead of rx. The crossing menu \(\{4,p'\}\) gives modulus \(\gcd(8,p'-4)\), a power of two dividing \(2p'\). Thus the price at y qualifies using the same-side test. All options are private across records as required. This costs \(O(m/V_{j+3})\) more records.

When \(s>V_{j+7}/3\), all records with difference gcd one or two on E together cost \(o(m/V_{j+8})\) by appending the old suffix and using [the true menu tail](menu_projection.md#2-a-tail-for-arbitrary-low-gcd-menus). Thus after these losses any further four-step records need a large congruent E, with **no nontrivial outlet within bare distance \(V_{j+7}\)** of the internal sites of the old prefix in the open E. A bounded uncharged order for one of its individual direct slots is no exception to §1.

In particular each surviving open E has some more distant nontrivial outlet, by [the bounded-decoration theorem](finite_bounded_groups.md). This does not bound the distance to such an outlet.

## 4. The local residues still needed at bare contacts

At u or w an approach of length l to a direct bare H edge must satisfy \(l\equiv1\bmod4\) if \(l\le V_{j+7}\). At v it must have l even. This follows from the first wire criterion since the cost of the edge is one. More generally the allowed total wire costs c at the three positions must be compatible **jointly**: no two of their signed pairs in §1 can contain opposite residues modulo eight. If they did the station argument would use these two finite prices on distinct records after the required thinnings. For this last statement keep common test roles, costs and the two residues as in that argument.

For example a price-two wire at u contributes \(\{1,3\}\), and a price-two wire at w contributes \(\{5,7\}\). They cannot occur together on a surviving record, as the sum of one chosen residue from each can be zero. Neither assertion individually follows just by demanding a power above two. The remaining long-approach alternative in §3 is open here.

## 5. A stronger radial restriction by dropping the margin

Use the improved [projection without a margin](activation_without_margin.md). Fix any constant C. Then in §1 case 2 the approach length l may instead satisfy **either** \(l\le V_{j+7}\) **or** \(l\le C b\) where b is the folded outlet maximum of §2. In the latter case a bounded b allows the same short unit choice. For \(b\le 2F^5\) the short test still applies because \(2(C+1)F^5=o(V_{j+3})\). For larger b the actual menu after prefixing has a unit, full residue coverage and linear cardinality at maximum between b and \((C+1)b+4\), on the same label. The path bill remains valid at this scale by paying just the last terminal piece. Only the margin could fail; the cited projection no longer needs it.

Consequently for any fixed C, outside the indicated losses **every** nontrivial outlet at an internal site of E in §3 satisfies
\[
               \operatorname{dist}_{E^\circ}
                   (\{\text{old internal prefix sites}\},r)
                        >\max(V_{j+7}, C b).
\]
Here the distance is in the open E, and one chooses the best initial site, so the approach has no other old prefix visit. To justify the universal quantifier, select one failing outlet arbitrarily per affected record. This gives exactly the simultaneous family under test by the disjointness of the first regions. One does not need to use all available outlets on that record at once.

In particular these surviving regions cannot contain a rooted system of [the binary leaf test](binary_leaf_prices.md#1-result) based on a permitted inner position and avoiding the remaining old return, with all leaves giving nontrivial outlets and the unary sites seeing the common folded apex directly. The test gives either a leaf at bounded distance or one of price comparable to or greater than the length of the actual approach, both excluded by taking C sufficiently large. The existence of such a tree in an arbitrary region with many merging branches is not asserted.
