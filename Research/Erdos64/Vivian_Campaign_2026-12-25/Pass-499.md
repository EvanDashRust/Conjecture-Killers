# Pass 499 — Actual direction-flexible power arms on unused rigid links

29 December 2026 UTC. Follow [Pass 498](Pass-498.md), whose variable-seam density theorem leaves genuine nonbivalent junctions outside the selected exact forest. We identify an actual smaller comparison that supplies a power-length arm at one of an unused slot's two poles, **avoiding its opposite pole**. The alternative, when neither pole supplies such an arm, is much more constrained than a general nonexact slot: true dyadic terminal passages must cover its real boundary edges. The result is especially clean at moduli having odd divisors. We then give an arbitrary-congruence polynomial local arm-price bound and integrate genuine unused chord arms into the forest score.

## 1. Setting: a genuine internal-band slot

Use the original physical one-apex comparison U+ of order strictly below N, apex v, and genuine return core F. A rooted child slot W has poles a,b and its completion by the parent cap is 2-connected. All actual a,b paths agree modulo some integer g>2. For an internal link of a rigid band, [Pass 483](Pass-483.md) gives 2r=0 mod g for its common true price residue r. Thus no real direct a-b edge exists at such a link (weight one would violate the doubled congruence).

In this pass a **nonshort** internal slot means neither a bare unit link nor the literal two-edge path. Such a slot has at least two distinct original internal bivalent sites, with all needed full exception-free private restorations to v; all other interior degrees full. In a path of length at least three there are at least two. In a nonpath the two-spare congruence theorem gives at least three, as in Pass 494, so its two poles have physical slot degree at most two: after restoring at v, the apex is full and a full pole would leave at most one low pole, which can be pruned if a leaf, contrary to the minimum. In the path case both poles have degree one. Retain the complete slot and selected groups, omitting extra incidences at the poles. In particular neither pole is directly attached to v in this retained graph, and the distinct groups supply at least two apex incidences.

We call an arm at a **proper** if it is a real a-to-v power-length path in that retained support, avoiding b. Define a proper arm at b symmetrically. The power costs include two (a length-two arm is not itself a forbidden cycle). Both proper-arm options are actual paths, not assertions of a whole interval or a formal marker traversal. The issue in the earlier full-fold comparison was that the resulting arm could visit the opposite pole, making it unsuitable for a chord whose endpoints are both on the selected route.

## 2. A deletion, single-edge repair and fold

**The alternative.** A nonshort internal slot as above either has a proper power arm at at least one pole, or has a genuine a-b path of dyadic length D>=4. Furthermore if neither pole has a proper power arm, both pole degrees are two, each of the four distinct real pole incidences occurs on an actual dyadic terminal path, and the original W is itself 2-connected.

Here is the comparison, including the provenance of its new edge.

### A leaf pole

If b has degree one within W, delete b and fuse a with v. The sole internal neighbor of b loses one incidence (b is not adjacent to a, since W is an internal band link). The fused site has at least three incidences, from a and from distinct selected restorations at v. An original common neighbor of a and v would already give an actual two-edge a-v path avoiding b. Otherwise the merger is simple. All sites away from the fused site are full except possibly the former neighbor of b, which stays of degree at least two. This graph is a smaller one-defect comparison. Its forced dyadic must use the fused vertex and open to a genuine a-v path: if it used two incidences of the same old vertex, it would already have been a real forbidden cycle. Since b was deleted the arm is proper. The same proof with the poles reversed proves that in the no-arm case both degrees are two.

### The two-neighbor repair

Suppose b has degree two in W, with distinct actual interior neighbors c,d. A real adjacency of either b-neighbor to v immediately gives a proper b-v arm of length two, avoiding a. So in a no-arm search neither neighbor is adjacent to v. At least one of them, say d, is not adjacent to a: otherwise a-c-b-d-a is an actual square. Use that choice. If a and v have any original common neighbor, there is already a proper length-two a-v arm; the neighbor is interior, not b. Otherwise do precisely the following in the selected support:

1. Delete b and its two incident edges; c,d each lose one incidence.
2. Add the single fresh edge vd. By the above check it is absent from the original selected graph.
3. Fuse a with v. There is no loop, no original duplicate, and the new vd incidence does not duplicate an old ad edge by choice of d.

The last operation does not add a vertex. The fused site is full (it has at least one original a incidence and at least two original v incidences, even before counting the repair edge). Every original interior vertex is full except possibly c, which retains degree at least two. Vertex d regained its lost incidence. The graph is therefore simple, nonempty and of order below N with at most one bivalent. It contains a forced dyadic cycle of length D>=4.

If the dyadic avoids the merged vertex, every edge on it is original, since the repair meets that vertex. This is impossible. If it uses the merged vertex but not the fresh repair, it opens to a genuine proper a-v arm by the same original-incidence argument as in the leaf case.

The remaining case uses the fresh vd incidence. Delete that edge from the dyadic and lift the surviving path from d to the merged vertex according to its last incidence. The lifted physical path has length D-1 and avoids b and the other old merged pole. There are exactly two possibilities:

* If its old endpoint is v, add the ORIGINAL edge db. This is a genuine b-v path of length D avoiding a, a proper arm.
* If its old endpoint is a, add that same original edge db. This is a genuine a-b path of length D.

Both lifts replace the artificial edge by one original edge, so the prices are unchanged. Both paths avoid their respective unused terminal; in the second case all its interior lies in the original core W, since any private side entered at an interior w could only exit via its same w or v, neither of which is possible along this simple d-to-a path. The proof does not assert that the fresh repair edge is itself allowed in a reported arm. This completes the first alternative.

## 3. What it takes for BOTH proper arms to fail

Assume neither pole has a proper power arm. We already saw degree two at each pole, and neither b-neighbor can be adjacent to v (similarly for a-neighbors). If some b-neighbor is adjacent to a, there is a real a-b path of length two. Since we are on an internal band link with 2r=0 and g>2, this implies r=2 and g divides 4, hence g=4. But then every true a-b path is 2 modulo four, so the preceding alternative cannot return any D>=4 power as its terminal path. One proper arm would exist, a contradiction. Interchanging a,b gives the same exclusion at the other end.

Consequently **both** b-neighbors can serve individually as d in the repaired comparison above. In the no-arm case each such repair must return an actual dyadic a-b path ending through its corresponding edge db. Using the symmetric repairs at a shows that the other two actual pole incidences also belong to true dyadic terminal paths. These paths need not all be the same or mutually disjoint.

We can also exclude a nontrivial serial root in the no-arm case. If W has a cut along its terminal block chain, its first block at a is nonbridge since a has physical degree two. Its ports are a and a true intervening cut site x distinct from b. Congruence passes to this block by substitution, and its nonpole bivalent marks are original W-bivalents. The fixed-two-spare-step theorem gives at least three such marks in a nonbridge block; retain their entire selected restorations. Merge a with v in this smaller block comparison, keeping x as the only possible low site. The apex is full from distinct restoration incidences, and the usual duplicate or forced dyadic opening gives a genuine a-v power arm lying entirely in this block and its private restorations. It avoids b because b is beyond the block. This is a contradiction. Since W is made of its entire terminal block chain, W is genuinely 2-connected in the no-arm case, not merely connected after adding its virtual cap.

### Modulus consequences, including the short geodesic case

For an internal band link with common residue r and 2r=0 mod g:

* If g has any odd divisor q>1, q divides every actual terminal price. No power of two can be such a price, so every nonshort link has a proper power arm at some pole. This also removes the literal-two-edge exception at this modulus: two does not satisfy the doubled-residue law.
* For g=4 and r=2, there is again no eligible dyadic terminal price. Every nonshort phase-changing link has a proper arm.
* If g=2^k and r=g/2 is nonzero, the only possible dyadic terminal price is D=g/2 (and it must be at least four). In a no-arm slot all four pole incidences are on geodesics of exactly this length. Indeed every positive price in this residue is >=D, and the repairs certify those D-paths.

In the last case consider the directed geodesic graph: vertices and edges on a true shortest a-b path, edges oriented by distance from a. A directed a-b path there is a genuine D-edge geodesic. Two internally disjoint such paths would close an actual cycle of length 2D, dyadic. Thus directed vertex Menger gives a common interior vertex x on all these paths. Its distance t from a is at least three: t=1 would contradict the presence of both distinct first incidences on geodesics; t=2 gives a real square using the two distinct first neighbors and their respective two-edge prefixes to x. The symmetric argument gives D-t>=3. In particular D>=6; for a power D this means D>=8. Therefore the g=8, r=4 nonshort case also always has a proper power arm at one pole. When k>=4, the no-arm residual has a true shortest-path bottleneck at least three edges from both poles, but the full W is 2-connected by the preceding argument. Some true a-b path avoids that vertex (apply 2-connectivity of the completion after deleting x; a bare cap path would not count, so use 2-connectivity of the actual W). It cannot be a geodesic, and by congruence its length is at least D+g=3D.

We do not claim two internally disjoint geodesics merely because all four pole incidences appear on shortest paths. The bottleneck alternative is retained precisely for that reason. Phase zero at a pure power-of-two modulus, and surviving longer nonzero-phase slots with such detours, can still fail the proper-arm test.

## 4. Polynomial arm-price bound for arbitrary true bounded through lengths

There is a useful strengthening of the local cap of Pass 496 §4: exactness is not required in this step. Suppose the actual entire true maximum through length of the internal slot is P, and all its selected restorations meet the fixed affine controlled condition

    E_w >= delta p_w - C

with delta>0 and C>=1 constant. There are at least two original internal bivalents. Each is on a true terminal path of length at most P, because the completed slot is 2-connected. For each mark choose a different one. Their real distance in W is at most 2P via the same pole. The pair-cycle test of Pass 495 gives E_w<=2P+C-3, and therefore

    p_w <= (2P+2C)/delta                                      (1)

for every selected side. The full order of those sides might be much greater than their maxima; we only need their actual maximum terminal path prices.

Consider the cap-completed core W. Its circumference is at most 2P: if a cycle uses the extra cap its remainder is a true a-b path of length <=P. For any other cycle, take disjoint actual approaches from the two terminal sites to distinct cycle sites, allowing trivial approaches; these exist by 2-connectivity of the completion and do not use the cap, since that would hit the other occupied root. Following the longer of the two cycle arcs gives a true a-b route of length at least half the cycle's length. This establishes the circumference cap. Now the elementary [vine bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits) for a simple path in a 2-connected block bounds every simple core path by the square of that circumference, at most 4P^2 (a bare single-edge core is handled trivially and is not the present case). The comparison graph for that theorem may include the cap, but a path in the original W is still a path in it and the stated bound only uses the circumference; no reported arm uses the cap.

Any genuine arm from a pole to v in the selected slot stays in the core up to its final internal bivalent and enters exactly one private restoration, because it cannot leave such a side except at its joint or v. From (1) every such arm, whether the comparison chose an ordinary power at one pole or a proper arm under §2, has actual cost at most

    U(P) = 4P^2 + (2P+2C)/delta.                              (2)

This is a local polynomial price cap for an arbitrary varying congruent link satisfying the control condition, without bounding its whole support order and without any raw W/V interval hypothesis. It supersedes a merely finite unknown-order bound for these arm costs. An arbitrary literal-two-edge slot is not part of this estimate: it needs its distinct short-side analysis from Pass 492 or an external second controlled mark.

## 5. Additional independent chord marks in a varying-core scaffold

Return to Pass 498's real fixed scaffold with independent choices inside pairwise disjoint exact pieces. At unmarked fixed route positions select a bank of genuinely unused nonshort internal-band chord slots, with the following physical requirements:

* Each selected slot has both real poles on the fixed route at positions not yet marked, or a certified proper-arm pole there and an opposite pole off the full substituted route. Its interiors are unused by the scaffold and disjoint from the selected exact pieces and their chosen restorations.
* The slots have distinct interior supports and private restoring groups, and choose a matching of their real endpoints so that all selected proper-arm bases are distinct.
* Each slot has a genuine proper arm at at least one of its two real poles, with a certified common cost bound U. For a chord with both poles on the fixed route, the direction-flexible alternative is sufficient when its terminal menu avoids dyadics. In particular it is automatic for the nonshort links of the modulus classes in §3. The common bound follows from (2) if true maxima <=T and the respective sides are controlled, by taking U=U(T). Alternatively use any independently verified proper-arm prices.

If both ends are unmarked route anchors, choose whichever endpoint the smaller comparison licenses. Every selected arm misses all other route positions, including the opposite pole; it lies in its own unused physical link until its final actual restoration. These are genuine extra marks in the complete substituted route, pairwise private off v. They also miss the chosen arms of the exact forest, which lie in its distinct actual supports, and the exterior direct arms at different joints. Thus they create **no new matched conflicts**. No chord is actually traversed as a route edge or assigned an artificial marker price.

Write q for the number of these extra marks. As in Pass 498 let d be the invariant substituted route length, n_0=d-1, p its former mark count, r_bar the expected endpoint-pair conflict count; M_Q is the same parallel-occurrence forest depth budget. For a power threshold K>=U satisfying the old local inequalities and L=floor(sqrt(K/2)), the extra arms cannot be high-cost arms. The matched-pair tail count now uses p+q marks on the same n_0 positions with r(R) conflicts unchanged. Exactly the old mixed charge inequality controls all high arms in the old bank. Taking expectations as before gives the enlarged coverage score

    (2p+2q-r_bar-n_0)/2 + 1 - 2K
       <= A_0 + 2 W_K + 2 d M_Q/(L+1).                       (3)

Here A_0 and W_K pertain to the OLD direct and exact-forest bank; the new proper arms were capped below the high threshold. In particular, if the old groups are controlled, the added chord arms have fixed price cap U and d grows, optimize K as in Pass 498, including U in the lower threshold. Then

    2p+2q-r_bar <= n_0 + O_(delta,C,U)([d(M_Q+1)]^(2/3)).

In a polynomial-size core, or more generally log n_F=o(sqrt d), the error is o(d). For example, if an unused eligible matching covers all but o(d) of the remaining unmarked anchors (q >= (n_0-p)/2-o(d)), and the old selected exact/direct marks have a positive density, then the actual augmented score exceeds n_0 by at least p-r_bar-o(d)>=p/2-o(d), a contradiction in this controlled regime. The mixed version with W_K retains a precise price-weighted alternative. If the chord prices are not uniformly bounded, the same count can include the number of extra arms actually exceeding the threshold on the right, rather than discarding them.

This does not establish the needed unused chord matching on every large variable route. Failure can involve many links with a genuine dyadic terminal passage and neither proper arm, literal short-strand residuals, concentrated chord endpoints, or links to off-route anchors with only the outward proper direction. The proof now precisely separates those issues from the missing endpoint-power comparison. It closes the latter for all nonshort internal links at moduli containing an odd factor and the listed nonzero phases.

## Verification scope

[Controls](Pass-499-controls.js) generate physical repair-and-fold geometry fixtures, trace the four possible lifts of a forced dyadic through the repaired merger, verify the finite length-four full-boundary geodesic relation, and check disjoint real chord-arm support bookkeeping. [Receipt](Pass-499-controls.txt). These are synthetic geometry tests, not dyadic-free graph witnesses or an exhaustive minimality simulation. The earlier congruence, radius, vine and matched-arm theorems are cited written inputs, not a full Lean replay. No unrestricted absolute vertex ceiling, counterexample, or final solution has been established.
