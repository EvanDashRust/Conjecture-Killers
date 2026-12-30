# Pass 542 — An absolute logical-circumference bound with sparse high-degree neighborhoods

30 December 2026 UTC. Written extension of Mabel's [bounded logical degree ceiling](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/bounded_degree_ceiling.md), using the same dependencies. All cited collaborator files are at the immutable revision 6c32e6e. Clarence 83e99751 and Eastern 55ced8de were unchanged at the 10:45 review. No constants have been evaluated, and this is not an unrestricted order ceiling or a new Lean certificate.

## 1. Result

Use the qualified rigid opening of an ordinary derivation strictly below N in bounded_degree_ceiling.md: an actual logical circuit of length at least cM for fixed c>0, and a proper, enclosed, or fixed O(K) terminal-excess opening. Let M be the maximum logical circumference across the derivation or family. Write F for this opening with the marker deleted, using its 3-connected marker completion for neighbor tests. Fix an integer Delta>=3. Put

    H = {v in F : deg_F(v)>Delta},
    Z_H = union of the open neighborhoods N_F(v) for v in H,
    z = |Z_H|.

Here z counts distinct sites, NOT incidences, and we impose no bound on the number or degree of high sites. Then for an absolute unevaluated C depending on c, Delta, and the fixed enclosure/excess allowance,

    M <= C(1+z).                                             (1)

Thus in any growing denial sequence at every fixed degree cutoff there must be Omega(M) distinct sites adjacent to high-degree vertices in this one opening. Even extremely high hubs with heavily overlapping neighborhoods cannot defeat the ceiling if their total distinct neighborhood is sublinear in M. This includes the bounded-degree case and the case of sublinear total degree excess above a fixed Delta.

We use throughout

    |partial_F S| <= Delta |S| + z                            (2)

for any S, since all neighbors of high vertices in S lie in the same set Z_H. Deleting high vertices and invoking the original bounded-degree theorem directly would be invalid: the remaining graph need not be an ordinary opening or 3-connected. We retain all comparisons in F and mark the actual losses before applying the local-limit theorem.

## 2. Improved endpoint-only activation cut

Choose the mixed-score maximum circuit C of [mixed_score_ladders.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/mixed_score_ladders.md), m=|C|=Theta_c(M). The score is a fixed per-step charge plus the true maximum clipped at ceil(M^.95). No such score is treated as a physical edge price.

First consider any matching of C-ears of logical length at least h using at least one nonbare slot each. The cut of [mixed_rim_localization.md §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/mixed_rim_localization.md) is independent of degree. After discarding O_c(M h^-1/100) ears it finds a separator S of that order including marker ends; the surviving nonempty ear interiors lie in distinct off-rim components whose surviving contacts are confined to their respective short rail windows. The middle-site argument of §3 uses the original 3-connected completion and score maximality, not a degree bound: each such component must touch S. Otherwise a three-fan from the midpoint gives a same-rail path through it of score at most the window bound h^(1/4). The successive common sites with the ear cannot skip more than this score, by replacing its subpath. The midpoint would then have logical distance O(h^(1/2)) from a tip, a contradiction. Thus count the components by distinct exterior neighbors of S, using (2). We get

    # active long ears <= C_(c,Delta) M h^-1/100 + C z.       (3)

We now remove the dyadic-length summation, and with it a logarithmic degree-tail loss, from the bare-ear argument. Earlier cuts in mixed_rim_localization §3 and [two_rail_tails.md §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/two_rail_tails.md) used **all middle sites** as terminals, requiring subsequent thinning so extensions avoid one another on the old ears. For the bare return-core order bound we need only **two middle endpoints per ear**. This is important; the all-middle variant remains useful for other applications involving local patches.

Take k vertex-disjoint entirely bare C-ears of arbitrary unequal lengths ell_i>=h. Fix a sufficiently small theta>0 depending on Delta and the comparison coefficient, and choose d=floor(theta h). For the ear P_i=(v_0,...,v_ell_i) retain its middle interval [v_d,v_(ell_i-d)]. Delete the whole of C, all old-ear vertices strictly outside these middle intervals, and the marker ends. Call the deletion set Z0, of size <=m+2kd+2. Discard at most two old ears hit by marker ends before the construction if necessary. Take as terminals A only the **two ends** of each retained middle, v_d and v_(ell_i-d).

Let t be the maximum packing of vertex-disjoint paths in F-Z0 between distinct A sites, interiors off A, with at least one nonbare edge. For every packed path extend at each of its endpoints along the corresponding already deleted length-d bare tail of that old ear, toward its original rim tip. These exterior tails are disjoint except at their own named terminal (and all used terminals are distinct). None of their interiors can meet any packed path because the tails were deleted from the testing graph. Thus all extensions are private, even if some packed path crossed arbitrarily many of the **central** original ear segments internally. In particular there is no need to charge a factor proportional to old ear length. The t extensions are actual disjoint C-ears, each active and of length at least 2d. Equation (3) gives

    t <= C_(c,Delta) M (2d)^-1/100 + C z.                    (4)

This works on the entire unequal-length family at once.

Use the [Thomas–Yoo marked-path transversal](https://arxiv.org/pdf/2009.12230v2#page=3), as in the earlier bare-ear arguments, subdividing each nonbare edge just as a marking device. At most 2t sites hit all such terminal paths visiting a nonbare edge. Replace a deleted subdivision vertex by an original endpoint, then add the cut to Z0 to get Z. Take the induced return core U in F-Z on the surviving terminals A-Z. It is bare, since any nonbare edge on a terminal path would occur on a segment between two consecutive terminal visits, forbidden by the cut. It contains the *whole middle interval* of every old ear not touched by the cut, because the two ends are surviving named terminals and the original interval is an actual path. At most 2t old ears meet the cut (they are disjoint). Including the constant marker-end allowance,

    |U| >= (k-2t-O(1))_+ (h-2d+1).                          (5)

Every component off U in F-Z touching it has just one joint, by the return-core property. Such a component must touch Z, since otherwise it would violate the 3-neighbor property of the marker completion, with the rim and marker ends included in Z. At most 2|partial_F Z| sites of U miss an original incidence: direct neighbors of Z and the affected joints, counted via distinct neighbors in their associated disjoint components. All other U sites retain their full star, which is entirely bare. The bare [embedded loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/embedded_loss.md) applies to this actual bare subgraph below N, with exactly that boundary charge. Therefore by (2),

    |U| <= C0(1+2|partial_F Z|)
        <= C0(1+2Delta(m+2kd+2+2t)+2z).                    (6)

Choose theta small relative to the coefficient of kd and absorb that term between (5)–(6). We conclude from (4) that

    k <= C_(c,Delta)(1+M/h+t+z/h)
      <= C_(c,Delta)(M h^-1/100 + z).

Large h can be assumed O(M) by the original clipped-path bound; small h follows from the distinct tips on C. Combining with (3), the improved localization estimate is

    # vertex-disjoint C-ears of logical length >=h
       <= C_(c,Delta)(M h^-1/100 + z).                      (7)

In particular there is NO factor log M on z.

The same endpoint-only construction works on Mabel's two-rail tail theorem. Delete both rails and the exterior strips, keep just the two endpoints of each old long bare rung middle as terminals. Any nonbare marked path extends privately by its own two deleted tails, giving t=O(1+M F(2d)), where F(H)=H^-2/9 log^(14/3)(2H) is the degree-free nonbare tail. Bounds (5)–(6) now use the O(M) logical bill of the two rails instead of m. Thus all entirely bare rungs of length >=h in one disjoint family satisfy

    k <= C_Delta(1+M/h+M F(h)+z/h).                         (8)

The high-neighbor contribution is divided by h and no dyadic-shell summation is necessary. With the nonbare bound this gives the same fixed-price banks at positive density whenever z=o(M). Only (7) is needed for the proof below.

## 3. Make a bounded-degree local graph while keeping C

If (1) fails, there is a sequence with M/(1+z)->infinity. In particular M grows and z=o(M). Keep the original maximum-score C in every example. Remove every high vertex off C and all its incident slots. At a high vertex on C keep just its two original C edges, deleting any others. Call the resulting bounded-degree logical graph G. Mark the retained high sites, all surviving sites missing original incidences, and the retained marker ends, calling this set Z*.

Every site losing an original incidence is either on H intersect C or belongs to Z_H. The high sites on C are at most z in number: inject them into their respective next sites on oriented C, which are distinct neighbors of high sites. Thus

    |Z*| <= 2z+2 = o(M).                                    (9)

There is no assumption on how many high sites off C were removed. Every unmarked G vertex retains its full original star in the 3-connected completion; in particular a finite nonempty set off Z* with at least three other sites has at least three distinct outside neighbors in G. We do NOT infer G is itself 3-connected. The expansion of G uses actual retained complete slots with full interiors, so is simple, dyadic-free and strictly below N. The true price and score comparisons on its C are still licensed in F. This distinction between G for local visibility and F for all graph comparisons is crucial.

## 4. Positive-density macroscopic crossings survive

Use the vertex-hitting version of [circuit_tile_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/circuit_tile_cut.md#unconditional-simultaneous-edge-routing). Partition C into p=O(1) classes of at most B=floor(beta m) sites. Put aside the endpoint strips of width a0=floor(beta' B) of each class and Z*. In the bounded-degree G minus these marks and the rim edges, take the nonzero-terminal-path transversal for paths joining interiors of different classes, open interiors off C. If their packing number is k, there is a hitting set of at most 2k sites. Assign the surviving off-rim components to their unique remaining contact class, keep same-class chords, restore the original rim with only rim edges at deleted rim sites. This gives disjoint permitted logical tiles of the ORIGINAL opening. Their charges, including all original missing incidences (not just missing G incidences), are bounded by O_Delta(p(a0+1)+k+|Z*|). Indeed at unmarked surviving G sites the only new boundary losses come from the hitting set and its G neighbors; at marked sites the original lost incidences are charged once per piece, irrespective of their multiplicity. Endpoints count at most twice. Uncovered rim edges contribute O(p).

Apply [linear_rim_spans.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/linear_rim_spans.md) to the original circumference-scale C. Its logarithmic factor log(2M/m) is bounded as m=Theta(M). Thus

    m <= C_(c,Delta)(B+p(a0+1)+k+|Z*|).

Choose beta small enough and then beta' sufficiently small; p is fixed and |Z*|=o(M). We obtain k=Omega(M). By pigeonhole one pair of separated class interiors carries a linear family of vertex-disjoint actual G-ears. Equation (7) lets us discard ears above a sufficiently large **fixed** logical length L, preserving a positive fraction. (Equation (8) and the degree-free nonbare tail would also give bounded true prices if needed.) Color these two class intervals differently and use finitely many further colors on the rest of the rim. A positive fraction of uniform C roots in G now see another rim color within fixed logical distance L. This is the bounded-radius event needed in the limit proof.

## 5. Transfer of the bounded-degree limit argument

We describe explicitly which arguments are in G and which use F.

**Local regions and no hanging components.** For fixed h, any packing of G paths between distinct C sites, open interiors off C and visiting distance at least h from C measured in G, is a packing of F C-ears of length at least h. Thus (7) holds. The marked-path transversal in mixed_rim_localization §4 gives a cut of O_(c,Delta)(M h^-1/100+z) sites; include Z*. Its return core on surviving C sites lies within logical distance h of C in G and has order O_(Delta,h)(M). Every remainder component touching the core attaches at just one joint; it must touch the cut since it is disjoint from marks and otherwise could be separated by that joint from the original C in the original marker completion. In particular it cannot secretly attach to a discarded high vertex: any surviving neighbor of such a vertex was marked and already included in the cut. The G degree bound now gives both exterior neighbor and missing-star counts O_(c,Delta)(M h^-1/100)+o(M). This is precisely the region-flag estimate in mixed_rim_localization §4. Use h fixed as a function of tolerance and then let M grow. The no-hanging argument and line-site transports of that section apply to G. Every fixed-radius G-neighborhood of a uniform C root misses Z* with probability tending to one, by (9) and bounded degree. Thus finite neighbor tests pass to the limit, and every visible off-line edge lies on a finite ear as in that argument.

**Finite-price mixed component.** Take the local limit rooted uniformly on the oriented C of G, carrying the true maximum marks and slot data at each finite price. The mixed event E of two different rim colors has positive probability by §4. Apply [mixed_price_barrier.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/mixed_price_barrier.md) with its ear witnesses all taken in G. Every high-priced bounded-length ear matching there is also an ear matching in F. Its monochromatic ladder conclusions use solely the original mixed maximum C and the original degree-free ladders and true nonbare tail results. High-ear conflicts, finite-radius counts and the maximal-matching visibility arguments in the barrier proof are now counts in G, of degree <=Delta. Any rethreading uses the retained actual ears and original C and is a legitimate score comparison in F. No deleted high vertex is needed along a witness. The above no-hanging conclusion is in G, as required for its final finite-ear argument. Therefore on E every visible retained slot has finite true price. The original clipped bill on C bounds the mean of the outgoing line maximum, by truncating first, passing to the rooted limit, then letting the truncation grow. No claim that discarded slots are finite is made.

**Fragmentation and physical lifting.** Apply [finite_component_lines.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6c32e6e39cd6e00f8acbf1589ab63235da9f1ec1/Research/Erdos64/work/astra63/finite_component_lines.md) to the finite bounded-degree logical graphs G with their original retained C and marks Z* of size o(m). Its hypotheses have now been checked: three outside neighbors off marks; actual private intact slot interiors with unit variation on nonbare slots and bounded order at finite maximum; simple dyadic-free expansion below N; remote packing controlled at every fixed tolerance by (7); and on invariant E all visible slot maxima finite with finite conditional outgoing line mean. All cuts and fragmentation in that result are applied to G itself. Its conditional physical rerooting and one-/two-ended uniqueness theorems yield exactly one line on E, contradicting its two colors.

This proves (1) by negation of an absolute coefficient. It is a written extension using the same dependencies as Mabel's limit proof, not a full independent formal verification of that proof.

## 6. Consequence for the upper vise

A growing maximal qualified opening at every fixed degree cutoff must have a **linear number of distinct vertices adjacent to higher-degree vertices**. It cannot merely hide the circumference in a sublinear set of distinct neighbors of high hubs, even if their degrees or count are individually huge. In the applicable genuine bivalent minimum branch bounded z at a maximal opening gives an absolute unevaluated M and hence R and physical order by the existing maximum-price and ring conversion. One must still exclude the unrestricted branch where every cutoff has linear high-neighbor population. Nor does this sequence argument give an evaluated number for the remaining fixed-order comparisons, or cover passing unenclosed roots and the cubic no-defect branch by analogy.

The new endpoint-only activation cut is a separate tool: when terminals are the ends of a long retained bare segment, every unhit segment is fully in the induced return core, even though its interior was not marked. The deletion cost is proportional to the true activation packing without an ear-length factor. The [finite controls](Pass-542-controls.js) and [receipt](Pass-542-controls.txt) verify the private endpoint extension with intersected middle segments, the missing-star/degree budget and the scale arithmetic. They do not verify the world-wide structural and graph-limit dependencies or constitute Lean certification.
