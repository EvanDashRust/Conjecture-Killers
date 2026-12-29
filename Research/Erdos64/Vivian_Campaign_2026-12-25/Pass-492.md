# Pass 492 — Bounded exact power proxies at genuine expensive boundary labels

29 December 2026 UTC. Continue [Pass 491](Pass-491.md) with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) unchanged. Pass 491 supplied many distinct real dirty-boundary labels reachable through cheap full supports, but the short paths were not certified to have power prices. The new transfer gives **uniformly bounded genuine power paths starting within one physical unit of a fixed fraction of those distinct expensive labels**, together with true near-power paths from the labels themselves. The offset and the proxy are separate exact statements. It also bounds the actual size of each complete cheap slot, at arbitrary degree, so these are finite-price certificates rather than paths merely bounded in radius.

## 1. Entire cheap supports have bounded physical order

Keep the successful folded U+ of order below the one-defect minimum N, its actual apex v, and the actual R slots of a fixed congruent rigid opening as in Passes 483 and 491. Use the fixed integer cheap threshold T of Pass 491 and the inherited physical radius theorem [radius_N.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/radius_N.md), with its unevaluated constants and the earlier effective-certificate approach of Pass 330. Take A_r to bound *total retained order* divided by physical boundary size, and increase it to an integer at least one.

For an individual T-cheap link e=ab, keep its entire real two-terminal core and all its chosen necessary full restorations at internal bivalent sites. Every site in the core is on a genuine a,b passage of length at most T, and every chosen restoration has actual physical distance at most T to v. Mark {a,b,v} as boundary. All other physical degrees are at least three. This is a genuine subgraph of U+, and the finite-order tests in the radius theorem are automatic (a witness with one deleted vertex could have order at most retained order, since the boundary is nonempty). The theorem gives the **absolute individual slot order bound**

    |C_e^+| <= B_T := 3 A_T.                              (1)

A bare link can include the isolated boundary vertex v in this ledger. The bound is on the actual complete retained physical slot plus restoration supports, not just on a terminal path. There is no degree cutoff in (1). Where one uses the relaxed cheap criterion of radius T to the restoring joint or v, rather than to v alone, radius 2T for this comparison suffices and one may replace B_T by 3 A_(2T).

In particular a genuine simple path confined to any fixed cheap restored slot has at most B_T-1 edges. Likewise a full two-ended hanging side of actual radius T to {w,v}, with all its internal degrees full, has order at most 2A_T by using those two real sites as boundary. These finite bounds do not require the original whole graph to attain the minimum, only that the successful comparison and its retained supports have order strictly below N.

Thus cheap slots (including even their multiplicity of vertices or branches) can in principle be listed in a finite physical catalogue of simple graphs with marked terminals and apex, of order at most B_T. One can exactly enumerate each catalogue entry's actual terminal menus and power-access certificates. The constant and any exhaustive catalogue remain **unevaluated**. There is no assumption that bounded radius by itself would bound graph order in an unrestricted graph; (1) is precisely the consequence of the written one-defect radius law.

## 2. Endpoint tickets on every nonbare cheap link

Here we need a statement for actual links incident to expensive anchors, including terminal and seam links: their real terminal path lengths still inherit the congruence modulo g>2 by substitution, even if the representative weight is not in the internal band's order-two subgroup. We do not use the stronger phase law on a terminal or seam.

Take a nonexceptional T-cheap nonbare link between actual poles a,b, with its full selected cheap restorations into v. The following holds at each pole separately:

* either there is a genuine a-to-v path of length a power P;
* or there is a genuine a-to-v path of length P-1 and a separately chosen genuine power path starting at the actual sole interior midpoint w of a literal two-edge link a-w-b, with w a real unit neighbor of a.

All specified paths lie in this one fully retained physical slot support. The power in the second statement can differ from the power defining P-1. Its short structural origin is important; it is not an arbitrary price adjustment to a synthetic interval.

### Nonshort links

A congruent nonbare slot that is not a literal two-edge path has at least two internal bivalents in its physical F-core. In a series of bridges this is immediate. In a nonbridge block of the return chain it follows from the fixed-two-spare-step theorem as in Pass 483: at most two extra internal bivalents would force terminal variation by one or two, contrary to the inherited congruence. Neither the virtual marker nor an assumed full interval is used. Each genuine bivalent supplies a distinct physical restoration incidence at v.

Merge a with v in the retained slot. If duplicate edges occur they give a genuine two-edge a-v path. Otherwise the merger is full from its one or more a-incidences and at least two distinct v-incidences. The opposite pole b is the only possible low site. If it is a leaf, delete it and leave at most its former neighbor bivalent; in this nonbare situation the removed leaf cannot be attached only to the merged pole by a bare unit. All other interior degrees are full. This is the same legal full-fold comparison of Pass 483. Any forced dyadic is new and opens to a genuine a-v path. The path may visit the opposite pole b; we will handle that explicitly when selecting private families. By (1) its price is bounded by B_T-1.

### A literal two-edge link: the short surgery without interval assumptions

Let the actual child be a-w-b. Its chosen restoration at w reaches v and has full interiors. If it is a direct wv edge then a-w-v already has price two, as does b-w-v.

If the selected restoration supplies at least two apex incidences, the same merge a/v works on the whole link: prune b, leaving w at worst bivalent, and the merged pole is full unless the duplicate case already gives a price-two opening. This again supplies a genuine power.

Suppose instead that the chosen full hanging side has one incidence at v and is not the direct unit. Trim the v leaf. Its inward neighbor t is distinct from w and has degree at least two in the trimmed graph. If w had degree three or more in the side, the trimmed graph would already be a forbidden one-defect graph. Thus w has degree one or two in the side.

If w has degree two, the graph trimmed at v has precisely two bivalent ports w,t: the inward t cannot be full, since that would give a one-defect graph again. Add one fresh bivalent joined to w,t. The order of this comparison is no greater than the original retained side (we trimmed one vertex and added one). Its dyadic uses the two-edge cap and a true w-t passage of price P-2. The actual lead tv and actual prefix aw together add exactly two, giving a genuine a-v price P. This uses a cap at actual ports of a connected full two-defect body; no V/W test is required.

If w and v both have just one incidence in the chosen side, trim both leaves. Their inward tips must be distinct: if they met at one site, deleting the two leaves would give at most one low site, which can be pruned if it is a leaf, leaving a forbidden nonempty comparison. The remaining graph has exactly the two inward bivalent ports, both of degree two (if either were full it would be forbidden). Add the same fresh two-edge cap on those ports. The new forced dyadic yields a real passage of price P_0-2. Restore the two genuine leads to see that the original full w-v side has an actual power price P_0. This proves the proxy assertion independently of the terminal price of the other ticket.

Next attach a fresh triangle between w and v to this original full side: the direct edge wv and a two-edge route via one fresh bivalent. It is simple, the two old leaves become full, and the fresh third vertex is the sole bivalent. The order is strictly licensed because the real skeleton endpoints a,b are both outside the retained side, so adding one fresh vertex stays below U+. Its only new cycles have real prices from the original w-v menu with either one or two added edges. A forced dyadic therefore gives an actual arm price P-1 or P-2. In the first case its unit prefix from a supplies a genuine power, and in the second case that prefix supplies P-1. The same choices apply at b. In the near-power case the previously obtained genuine P_0 starts at the actual w within one unit of a or b.

The elementary short-side proof agrees with the residual short type of Pass 483 / Pass 484, but does not require tracking its serial join debt to obtain these two particular tickets. Each actual path stays within the fully retained cheap slot. The triangle and cap edges are **fresh comparisons only**; all returned prices are lengths in the original side and original strand.

Consequently every nonbare cheap link supplies the stated ticket/proxy at either real pole, with P and P_0 bounded by B_T (a path is at most B_T-1, and adding one to a P-1 price cannot exceed B_T). The same assertion holds on actual seam or real-marker incidences whenever the link is nonbare. A bare link is handled differently below.

## 3. A linearly large bank of bounded power proxies at dirty labels

Use the clean-anchor population C, dirty/exception/marker anchor boundary Z, and real matching of Pass 491 equation (5). Let m be the maximum number of distinct cheap links joining distinct clean starts c to distinct boundary labels z. Every selected link is genuinely cheap since it is incident to a clean anchor. If the physical radius parameter there is A=A_(4T), we already have

    m >= max(0, ceil((|C|-A)/(A+1))).

Choose a matching that attains m. Split its links into nonbare links and bare links. We obtain a large subbank with open-private supports to v as follows.

### Nonbare matched links

At the dirty label z of each matched nonbare link, use §2. This gives a true ticket P or P-1 at z, and in the latter case the true bounded power proxy is the actual interior w at physical distance one from z. Both choices use only the one matched slot with its full restores. A path may visit its other anchor c, but every c and every z in the matching is distinct, and the two anchor sets are disjoint. Thus all these selected supports are private off the apex, including other support endpoints. They miss every other dirty label. There is no shared helper lookup and no degree bound on any of the labels.

### Bare matched links

A bare internal band link is impossible by 2w=0 mod g, g>2, because its physical representative length would be one. Thus each actual bare matched link either meets a real marker pole or is on a seam between consecutive genuine bands. There are at most two matched bare links at the real marker poles, by distinct endpoints. Discard these at most two.

For a surviving bare seam match z-c, choose any actual internal band link incident to c in c's own band. Such a link exists (the band interior is connected with at least two sites), is cheap because c is clean, and is nonbare. Apply §2 at c.

* If that helper gives the true power P from c to v, prepend the genuine bare unit z-c. This gives the true price P+1 from z; the already available exact power proxy is c itself, one unit from z.
* If the helper gives P-1 from c, prepend z-c to get a true power P from z. Here the exact proxy is z itself.

No repeated vertex is introduced: the helper's end anchors are in c's own band, and z is in the other band across the seam. All helper arm interiors are private and off the seam.

A helper power path may use its far internal band pole. To guarantee privacy without making any assumption about that pole's degree, select a subfamily of bare seam matches with no shared incident band. Every band is incident to at most two seams, each with two real links, so at most four of the chosen seam matches are incident to one band. A given seam match therefore conflicts with at most six *other* seam matches on its two incident bands. Greedily retain at least a seventh of the bare seam matches. Their chosen helpers live in entirely different band interiors and each z is in its own other unshared band. Hence the returned price paths and their proxy supports are genuinely private off v, even if a helper path visits its opposite pole.

If there are u nonbare matches and b surviving bare seam matches, either the nonbare family has at least (u+b)/8 members or the independent seam family does, because its size is at least b/7. Thus, by selecting the larger of the two families, we obtain at least

    max(0,ceil((m-2)/8))                                  (2)

distinct dirty labels z with the following certificates, at uniformly bounded genuine prices:

    original access z-to-v price P_z+epsilon_z,
             epsilon_z in {-1,0,+1}, P_z power <= B_T;

    an actual proxy site at distance zero or one from z,
             with an actual power path to v of price <= B_T.

The second exponent need not equal P_z in the short negative-one case. The offset path and proxy path for one label can share interior support: they are alternatives, not simultaneous disjoint arms. Supports for distinct selected labels are private off v. In the nonbare family the offset paths miss all other boundary anchors; in the bare seam family a helper can include one extra real anchor in c's band, so any later route using those access paths must protect that anchor if it is a dirty label. Such extra anchors are distinct over the retained seam family. There is no silent assumption that power access paths always avoid the opposite pole.

This strengthens the genuine P491 short-path supply into exact powers at actual nearby sites, for both the controlled long branch and the difficult critical short links. It handles bare seams without treating a virtual contracted terminal as an actual vertex.

## 4. Finite star projection bounds at bounded cheap prices

There is also a useful full-star comparison independent of a matched dirty endpoint. At a clean internal R anchor c, keep **all** incident T-cheap actual slots and their fixed necessary full restores. The original marker is not kept. Fold their opposite actual anchors and v into one common vertex. The selected star degree at c is at least three, since c is clean and all its real R slots are present. Any duplicate edge from a shared interior vertex to two distinct folded labels gives a real power-two path between those original labels. Otherwise the merger is full because at least three distinct incident slots contribute a physical incidence at their far anchor; every other site including c is full. The graph has smaller order than N, so a forced dyadic opens at two distinct original labels. An opening whose endpoints were the same original label would already be a real dyadic in U+ and is impossible.

In this one comparison a simple cycle through the merged site visits c at most once. Apart from those two sites, different slot interiors are disjoint. Consequently a genuine opening uses at most **two** fully retained cheap slot interiors (if c is avoided it stays in one). By (1) its price is bounded by 2B_T (this deliberately allows the end-incidence bookkeeping). It need not be an ordinary interval or a selected short route through the original longest path.

Finally consider the logical graph on clean anchors joined by their T-cheap links. It is 2-degenerate. In fact any logical subgraph of minimum degree three would restore all its selected slot interiors and full necessary sides, leaving every physical anchor full and only the actual v possibly deficient. If v has degree zero, omit it; if it has degree one, prune it, leaving at most one bivalent. If degree at least two the graph is already a witness or has just the allowed v defect. All such graphs would be strictly below N. This contradiction proves the degeneracy assertion even if some physical contact valences exceed one.

Thus any chosen collection of clean anchors contains an independent subcollection of at least a third, for example by a three-coloring. For an independent set I the full-star folds have original label set H=N_R(I) union {v}, and the selected openings have disjoint interiors outside H. No actual anchor in I is an exterior label of another star. At a fixed genuine power price the projected graph of actual label pairs is simple and dyadic-free: a repeated pair would give twice the power as a real cycle, and a projected dyadic cycle lifts with the same multiplier. It is 2-degenerate by the same one-defect order argument (the actual number of original labels is below N). Therefore there are at most 2|H| selected openings at each power. With L_T=floor(log_2(2B_T)), say,

    |I| <= 2 L_T (|N_R(I)|+1).                           (3)

This is a finite-price no-raw projection inequality, not an implicit charging of global degree to the overall ambient logarithm. It applies to independent clean subsets; it is not being misapplied as an expansion bound on every set with large numbers of internal adjacencies. Pass 491 already supplies uniform expansion for the latter via actual radius.

Likewise at an individual internal band anchor all cheap controlled link powers are bounded by B_T. The local distinct-power argument of Pass 483 therefore pays their number by a finite logarithm of B_T independent of the overall size of the minimal graph. The remaining high cheap incidence either arises from the short residual type or contributes through the explicit bounded number of seams and real marker incidences, not from arbitrarily many different cheap controlled power exponents.

## 5. A fixed bound on paths and cycles of the cheap residual graph

Let J_T be the subgraph of the short critical-strand graph J whose complete retained slots are T-cheap. For each such arm, the midpoint w has a real genuine power path, as proved in the short surgery or in Pass 484. Its price is at most B_T because the whole retained slot has order at most B_T.

The actual midpoint paths throughout J_T have the factor-two rail spacing of Pass 489. Apply its strict ticket count with T'=B_T/2, and let K' be the smallest power strictly above B_T. For any simple path of k J_T edges all k tickets have half-prices at most T'; the exact count gives

    2k <= k+K'-2,    k<=K'-2<=2B_T-2.                   (4)

For an actual J_T cycle of k edges, Pass 490's next-scale circular count forces at least one selected half-power p>=K, where K is the greatest power below the nonpower cycle length k. Its physical price 2p is at least 2K>k, so

    k < B_T   or conservatively k <= B_T.              (5)

The strict inequality follows because 2p<=B_T and 2K>k. This is a finite bound on the length of all actual cheap critical corridors, **independent of their degree, overall graph size, or the number of expensive links incident at their endpoints**. It does not bound a high-degree star's number of leaves; those are controlled relative to the actual boundary by Pass 491. Unlike a global ambient price bound, (4) and (5) apply to arbitrarily large components made only of this fixed-price subset.

## 6. Consequent forbidden windows on dirty connectors

Take two dirty labels from the private access bank of §3. Suppose there is an actual simple middle route between them avoiding the two access interiors (and the apex), retaining independent physical choices of an actual path-price menu D. The genuine two accesses have fixed lengths l_1=P_1+epsilon_1,l_2=P_2+epsilon_2 and c=l_1+l_2<=2(B_T+1). The opening then excludes the **whole shifted menu**

    (D+c) intersect {powers of two} = empty.             (6)

This is particularly clean for the nonbare matched subbank: its open paths use only their matched cheap slots and unique clean endpoints, so a simple route through the dirty-slot graph on boundary anchors misses their interiors. For a bare seam subbank one must also protect the possible opposite helper anchors as noted in §3. A route may visit other labels with unused arms, provided the two selected interiors remain free.

There is a useful aligned-progression consequence. Suppose a genuine independent subset of D is an arithmetic progression [l,u] of step h, where h is a positive power of two and h divides l+c. If

    u+c >= 2(l+c)-h,

then dividing the shifted progression by h gives a complete integer interval with top at least twice its positive lower-endpoint minus one, hence containing an exact power. Multiplying back by h closes a physical dyadic via the two actual access paths (total physical length is at least three, so the dyadic is at least four). Thus (6) requires

    u-2l < c-h

for every such genuinely available aligned progression. This works with step one, two, four or larger dyadic steps; we do not infer the presence of such a progression just because a menu is congruent.

For instance in the internal modulus-four band the actual phase of every real internal path is its endpoint phase difference, either zero or two modulo four. The genuine observed access lengths determine the alignment test l+c=0 mod four. It is essential to check this test, since near-power signs can alter it. If the access lengths are both even and in the same residue class modulo four, c is zero modulo four; two equal odd residues instead give c=2 modulo four. A genuine power-step progression of step four and unbounded sufficient excess between aligned selected labels is now excluded with a **fixed endpoint budget** depending only on T. No assertion is made that an arbitrary growing dirty slot supplies such an aligned progression or that its maximum and minimum are comparable.

## Status and controls

[Controls](Pass-492-controls.js) independently check the trimmed two-defect cap, outer triangle cap, nonshort and two-contact merge identities, bounded full-star cycle size, and band-level disjoint selection arithmetic. Arm fixtures deliberately contain forbidden cycles; the checks establish degree, exact path/shift and cycle accounting, not the hypothesis of a successful minimum or a proof by finite test of the claimed topological radius theorem. [Receipt](Pass-492-controls.txt).

This pass converts the previous bounded-radius boundary matching into a genuine finite-price power/near-power bank with exact power proxies at real sites immediately next to the expensive labels. It also gives a finite physical local catalogue and a fixed upper bound on the length of genuine critical corridors wholly inside that catalogue. The unbounded dirty layer still requires a scale-independent argument, in particular a proof of aligned physical route supply or descent at its growing prices. No unrestricted vertex ceiling or Lean closure is claimed.
