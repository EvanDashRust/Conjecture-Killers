# Pass 500 — Every nonzero rigid-band phase supplies a proper power arm

29 December 2026 UTC. This strengthens [Pass 499](Pass-499.md) from the small nonzero pure-power phases to **all** nonzero phases of the internal rigid bands, at every modulus g>2. The decisive point is the actual root decomposition of a slot that refuses a proper power arm: its root must be rigid, with only short terminal leads. A putative shortest dyadic passage at the nonzero phase cannot traverse even one internal band link, and the two real root incidences then force two disjoint physical rails. The same geometry restricts the phase-zero residual to a genuinely expensive dyadic passage on at least one specified pole incidence. No unrestricted global vertex ceiling is obtained.

## 1. Scope and the previous alternative

Keep the actual one-apex comparison U+ below the one-defect minimum N. A nonshort internal-band child W has distinct physical poles a,b, fixed true terminal residue r modulo g>2, with 2r=0 mod g from the [internal-link phase law](Pass-483.md), and the full private restorations of its original internal bivalent sites to v. Here nonshort excludes both a real unit link and the literal path of length two. The core has at least two original internal bivalents, and the two poles of the selected fully restored comparison have physical core degrees at most two as in Pass 499. In particular there is no direct real a-b edge in W because its price one cannot satisfy the doubled congruence.

A proper arm at either pole is an actual power-length route to v inside W and its chosen restorations, avoiding the opposite pole. Its cost may be two. By [Pass 499 §§2–3](Pass-499.md), if neither proper arm exists then:

* both pole degrees in W are exactly two;
* each of their four distinct actual incident edges is on a genuine dyadic a-b terminal path of length at least four;
* W itself is 2-connected, not just 2-connected on adding the virtual cap.

In particular an odd factor of g would divide every terminal price, so the no-arm case cannot occur at any modulus with an odd factor. We press the remaining pure-power-of-two moduli.

## 2. The no-arm root is R, with terminal slots of length one or two

Use the actual reduced SPQR tree of the cap-completed W, rooted at the distinguished additional cap edge ab. Actual expansion interiors are private between their real poles. Congruence passes to every child by independent substitution into a terminal route. Since W is 2-connected, the root is not a series root; the bare real link was excluded from the beginning.

Nor can its root be parallel (P). There are at least two actual alternatives, and both actual pole degrees are two, so exactly two alternatives meet each pole, each supplying exactly one real incidence there. There is no bare terminal edge. If both alternatives were literal two-edge paths they would make an original square. Thus at least one alternative is nonshort. Its entire true menu inherits the fixed congruence. It has at least two original internal bivalent sites (a path of length >=3 has two; a nonbridge block with at most two extra bivalents would contradict the fixed-two-spare step). Keep that whole alternative and all of its licensed full interior restorations. In this smaller selected comparison remove the opposite pole b, which has degree one there, and fuse a with v. The fused site is full from its original incidence at a and at least two independent original incidences at v. The former neighbor of b is the only possible remaining bivalent. A duplicate from a real common neighbor gives a two-edge proper arm; otherwise the forced dyadic opens to an actual a-v power route avoiding b, as in Pass 499's leaf-pole case. This contradicts the no-arm premise. Thus the root is a genuine rigid R skeleton.

At a, the root R skeleton has degree at least three including its virtual parent marker. Since its actual physical W-degree is two, there are exactly two nonmarker child links incident with a, each supplying one physical incidence at a. The same holds for b. The R skeleton is simple, so these two links at a do not lead directly to b (the unique root a-b edge is the parent marker).

If either actual incident link at a were nonshort, it would have at least two internal original bivalent sites, with chosen full restorations at v. Retain that slot alone, with its two poles a,c distinct from b. Fuse a with v. The merged site is full from one real a incidence and two independent v incidences. The opposite slot pole c is the only possible low vertex. If c is a leaf, prune it, leaving at most its neighbor bivalent. Its neighbor cannot be the merged pole in a nonshort complete slot (c of degree one adjacent directly to a would leave no other site on a-c passages). If duplicate incidences occur, the common real neighbor gives a length-two arm. Otherwise the smaller one-defect comparison forces a dyadic that opens to a true a-v power. It may visit the OTHER slot pole c, but it cannot visit the original W pole b because b is outside this incident slot and its private restorations. It is therefore a proper arm for W. This is impossible.

We have proved that each of the four root terminal links is bare unit or a literal two-edge path. Furthermore any two-edge terminal lead a-w-c must have a both-leaf selected restoration at w and v and lack an actual w-v price P-1 for every power P: otherwise the direct, two-incidence, or one-leaf repair of [Pass 492 §2](Pass-492.md) returns a true a-v power within that short slot, again missing W's other pole b. The both-leaf short type has the genuine P-2 and P_0 tickets there, but is not promoted to a proper power without an actual P-1 price.

This is a stronger root classification than merely saying W itself is 2-connected. It requires no true through-price ceiling, no control hypothesis on restorer menus and no assertion that a power-opening arm never reaches the opposite pole of its OWN incident slot.

## 3. The actual ordered bands and their external rails

Apply the genuine band decomposition of [clean_strands.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/clean_strands.md#decomposition-and-clean-pieces) to this no-arm root R skeleton, with marker ab. Its interior skeleton vertices fall into ordered connected bands. Between consecutive bands are exactly two real seam links, with distinct actual feet on each side. The real terminal incidences of a go into the first band, and the incidences of b enter the last. There are no skipping links or nonmarker links directly between a and b. These properties follow from the nested proper three-edge cuts containing the marker: consecutive cuts share only that marker, their three feet are distinct, no other edge can cross two such cuts, and contracting the shores yields the stated connected band interiors. In the single-band case both terminals keep their real incident links into that band.

For every internal link inside a band, each true representative price w satisfies 2w=0 modulo g, by the internal-edge two-monitor congruence theorem as in Pass 483. This w is the price of an entire actual child path, not a unit logical edge. Now for g=2^k put h=g/2. Every positive true price along any internal band link is a positive multiple of h, so at least h:

    internal-band physical passage price >= h.                (1)

Delete the INTERNAL links of all bands from the logical root skeleton, leaving just the actual terminal leads and the two seam links per consecutive band pair. We call this the rail skeleton, not an extra comparison graph. At each interior anchor there is at most one incoming seam incidence from the preceding band (including the first terminal arm at an end) and at most one outgoing seam incidence to the following band (or to the last terminal). This follows from distinct seam feet and the fact that the endpoint terminal links enter distinct vertices in the simple root skeleton. All remaining links advance in the band order. A directed rail chain can stop at a missing incidence, but cannot branch or merge at an interior anchor. In particular two chains starting via distinct a-arms cannot meet again at any interior anchor; two reverse chains from distinct b-arms have the same property.

Every simple physical a-b route in W projects to a simple root skeleton route with complete actual child traversals. Its visits across each seam cut occur exactly once: after excluding the parent marker, that cut has exactly two links and is crossed an odd number of times by a route between opposite shores, so the simple route crosses exactly one. Thus it advances through the bands in order, possibly using actual internal links of a band. In particular a route using no internal band link at all follows one of the rail chains. All its returned physical passages are still private inside distinct actual child supports.

## 4. All nonzero phases are resolved

**Theorem.** If an internal rigid-band slot is nonshort and its residue is nonzero in the order-two subgroup, then at least one pole has a genuine proper power arm avoiding its opposite pole. This holds for every g>2.

The odd-factor case follows already from Pass 499, and for g=4,r=2 there is no terminal dyadic price. It remains to handle g=2^k>=8 with r=h=g/2>=4. Suppose no proper arm exists. By Pass 499 all four terminal incidences occur on true dyadic terminal paths. The only dyadic length congruent to h mod g is h itself: smaller positive powers do not equal that residue and all larger powers are divisible by g. Therefore each of these certifying paths has exactly h physical edges.

By the no-arm root theorem above and (1), NONE of these paths can traverse an internal band link: one such traversal would already cost at least h, and it must still use the two positive terminal leads. They therefore follow the external rail chains. Choose two certified h-edge terminal routes, starting via the two distinct real a-incidences. Their projections follow different rails and have disjoint interior skeleton anchors and links, because distinct chains cannot merge before b. Expanding back to their actual unit paths gives two internally vertex-disjoint a-b routes of length h each; their distinct real child interiors are private. They close to an original simple cycle of length 2h=g, a power of two at least eight. This contradicts the dyadic-free hypothesis.

This eliminates the entire nonzero phase escape of Pass 499, including g>=16 where the shortest-path bottleneck was previously left alive. We did not assume either root path was given by a uniform representative, and no cap edge or contracted shore vertex appears in the cycle.

## 5. The remaining phase-zero no-arm slot must pay an expensive terminal incidence

Let g=2^k>=4 and r=0. Every positive true terminal price is a multiple of g. Pass 499 says that in a no-arm slot all four real pole incidences lie on actual dyadic terminal paths. We show:

    At least one real pole incidence belongs to no actual g-edge pole path.
    That incidence does belong to a dyadic pole path of length >=2g.       (2)

This yields a strictly useful cutoff: every nonshort internal slot with true maximum terminal price <2g has a proper power arm, even in the phase-zero case.

Suppose, to the contrary, that every one of the four actual pole incidences occurs on some true a-b route of length g. Since all positive prices are multiples of g, these routes are geodesics, and the actual shortest a-b distance is exactly g. In the directed graph of shortest-path edges, orient edges by actual distance from a, taking only vertices and edges on some shortest a-b route. Every directed a-b path in it is a real g-edge geodesic. If there were two internally disjoint such paths, they would close to a forbidden real cycle of length 2g. By directed vertex Menger there is therefore a common interior physical vertex x on all these geodesics.

We can use a common INTERIOR SKELETON anchor z instead of x. If x already is such an anchor, use it. Otherwise it is in the private interior of a single actual child expansion of the root; any full terminal route containing x traverses that child completely between its actual poles (the root poles lie outside its interior). Thus both child poles are common to every geodesic, and at least one is an interior skeleton anchor because the root is simple R and the parent marker is the sole a-b edge. Choose such an anchor z. This argument does not assume all routes have the same orientation through the child.

Choose two geodesics starting through distinct a-incidences. If neither of their prefixes up to z used an internal band link, both would follow their different rail chains and reach the same z, impossible. Thus at least one shortest prefix from a to z contains a true traversal of an internal link. By the same argument with two geodesics ending through the two distinct b-incidences, at least one shortest suffix from z to b contains a traversal of an internal link.

Concatenate that actual prefix and that actual suffix at z. Their interiors are disjoint because they are prefixes and suffixes of true shortest routes: the physical distance-from-a labels strictly increase by one along each, the prefix ending at the distance layer of z and the suffix starting there. This is again a real g-edge geodesic. It uses at least two DISTINCT internal band links, since a single physical child traversed completely twice would repeat its actual endpoints and violate simplicity. Each of these prices is at least h by (1), and the path also uses both positive original terminal leads. Its length is therefore at least 2h+2>g, a contradiction.

This proves (2): some actual terminal incidence misses every g-path. By Pass 499 the incidence is nevertheless on a dyadic terminal route, necessarily of length >=2g. If there is no g-path at all, then every one of the four incidences has this stronger expensive-path property. We have not inferred a dyadic path via a particular fixed interior vertex or that all no-arm prices are equal.

Together with §4 and the odd-factor case, the only possible nonshort internal-band links lacking proper arms are **phase-preserving links at a pure-power-of-two modulus, with an actual terminal maximum at least 2g**, and satisfying the rigid-root and short-terminal-lead restrictions. This is a narrower residual than merely “contains a power” from Pass 499.

## 6. A quotient phase debt in the rigid no-arm root

There is additional geometric information about the remaining no-arm root, independent of its maximum through price. In the two-element internal phase law, quotient the residues by the subgroup {0,h} (i.e. reduce modulo h). Every internal band link vanishes in this quotient.

The two terminal arms at a have lengths 1 or 2. From either one we can form a true terminal route choosing the same specified seam link at every successive cut and the same b-arm. To do this connect the corresponding entry and exit sites within each connected band by any simple internal path, allowing a zero path at coincident sites. The band interiors are disjoint, and the ordered seam links and actual end links complete a simple skeleton path; substitution gives an actual physical route. Its internal band contributions vanish modulo h. Therefore comparing the two a-choices shows they have equal residue modulo h. As h>=2 and both are lengths 1 or 2, their literal lengths coincide. Similarly the two b-arms have equal length. Write A,B in {1,2} for these two common end lengths.

The same comparison, switching only the chosen seam link between any consecutive bands, proves that the two links across each seam have the same price modulo h. Denote their common quotient residue by sigma_j. Because the whole internal slot residue r is in {0,h}, every complete terminal path gives the quotient bill

    A+B + sum_j sigma_j = 0 mod h.                           (3)

This uses actual independent path choices through the ordered connected bands; no simultaneity of two seam choices is asserted. In particular for the remaining phase-zero no-arm root:

* If g>=16 (h>=8), the root cannot consist of a single band, because 2<=A+B<=4<h. There is at least one genuine proper three-edge cut through the root marker, hence at least two ordered bands with an actual two-link seam.
* If there is a single band at g=8 (h=4), both terminal arms at both ends must be the literal two-edge type, hence retain the critical both-leaf restoration condition in §2. At g=4 (h=2), the two end lengths A,B must be equal.
* If all actual seam maxima are at most T, choose one actual positive representative through price on each seam. Their sum plus A+B is a positive integer multiple of h by (3), so the number of seams is at least (h-4)/T when h>4. If there are only q seams instead, at least one seam has a true passage of price >=(h-4)/q for q>0. This is a payment on true seam prices, not a bound on the entire slot through price.

Notice that this seam congruence is a quotient statement: it does not declare the seam links internal-band links or impose 2w=0 on them. The missing escape is now strictly phase zero and, at large g, genuine multi-band geometry or the appropriate high seam price.

## 7. Interface to the actual chord/scaffold bound

The [Pass 499 proper-arm score extension](Pass-499.md) applies on unused actual internal-band chord slots whose relevant poles are on fixed unmarked route positions, with private unused interiors. In light of this pass, we may count **every nonshort phase-changing link**, at any g>2, as supplying a direction-flexible proper power arm at its actual endpoints. The same is true of every nonshort link at an odd-factor modulus and every nonshort link of true maximum <2g at a pure-power modulus. At the remaining slots which fail to supply such an arm, both endpoints have the same phase, the actual maximum is >=2g, and the internal root and designated expensive terminal incidence of §§2,5,6 are compulsory.

For controlled selected restorers with fixed delta,C and actual through maximum P, the Pass 499 polynomial cost U(P)=4P^2+(2P+2C)/delta still bounds the open real arm. Thus a true bounded-through-price chord matching in these newly eligible phase-changing families enters the Pass 498–499 coverage score without any matched-pair loss and without giving a pseudo-arm that visits the opposite pole. This is an orientation-flexible result: it does not assert that each pole individually has the arm, nor that the chosen path's base matches an arbitrarily prescribed route side. Chord supply, literal two-edge exceptions and expensive phase-preserving slots remain physical targets.

## Controls and scope

[Controls](Pass-500-controls.js) enumerate actual synthetic ordered-band link graphs with positive physical weights, verify distinct seam crossing and nonmerging rails, track shortest-route common anchors and the two-detour concatenation, test full-boundary small-geodesic cases, quotient phase debts, and privately unit-expand the two rail paths in finite equal-price examples. [Receipt](Pass-500-controls.txt). These are geometry and arithmetic checks, not dyadic-free witness constructions. The congruence, band, one-defect and earlier repair inputs remain written dependencies rather than a whole-proof Lean replay. The nonzero-phase conclusion proved here is not an absolute vertex ceiling or a solution of Erdős #64.
